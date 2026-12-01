/**
 * Writes MaaMitra's WhatsApp Cloud API settings to app_settings/integrations
 * (the `whatsapp` map read by whatsappWebhookReceiver + the inbox publisher).
 *
 * Uses the Firebase CLI's stored credentials, like migrate-env-to-firestore.mjs.
 * Only the fields you pass are written; everything else in the doc is kept.
 *
 * Run:
 *   node scripts/set-whatsapp-config.mjs --ids --verify-token <token>
 *       → phoneNumberId + wabaId (MaaMitra number) + webhookVerifyToken
 *   node scripts/set-whatsapp-config.mjs --app-secret
 *       → prompts for the MaaMitra WA app secret (input hidden, never printed)
 *   node scripts/set-whatsapp-config.mjs --access-token
 *       → prompts for a permanent system-user token (input hidden), used to
 *         send inbox replies
 *   node scripts/set-whatsapp-config.mjs --exchange-token
 *       → prompts for the temporary token from the app's WhatsApp → API Setup
 *         page (input hidden), swaps it for a ~60-day token using the saved
 *         app secret, checks it can reach the MaaMitra number, then saves it
 *         as the inbox-reply token. Re-run before it expires.
 */

import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { getAccessToken } = require('../node_modules/firebase-tools/lib/auth');
import { readFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import readline from 'node:readline';

const PROJECT_ID = 'maa-mitra-7kird8';
const DOC = `projects/${PROJECT_ID}/databases/(default)/documents/app_settings/integrations`;
// MaaMitra's number (+1 555-754-0257) and its WhatsApp Business Account.
const PHONE_NUMBER_ID = '1484661554725273';
const WABA_ID = '925930867152323';
const APP_ID = '1150231911305825'; // Meta app "MaaMitra WA"
const GRAPH = 'https://graph.facebook.com/v21.0';

const args = process.argv.slice(2);
const has = (f) => args.includes(f);
const val = (f) => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] : undefined; };

function askHidden(question) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout, terminal: true });
    rl._writeToOutput = (s) => { if (s.includes(question)) rl.output.write(s); };
    rl.question(question, (answer) => { rl.close(); process.stdout.write('\n'); resolve(answer.trim()); });
  });
}

const fields = {};
if (has('--ids')) {
  fields.phoneNumberId = PHONE_NUMBER_ID;
  fields.wabaId = WABA_ID;
}
if (val('--verify-token')) fields.webhookVerifyToken = val('--verify-token');
if (has('--app-secret')) fields.appSecret = await askHidden('MaaMitra WA app secret (hidden): ');
if (has('--access-token')) fields.accessToken = await askHidden('WhatsApp access token (hidden): ');
let shortToken = null;
if (has('--exchange-token')) {
  // Meta tokens start with "EAA"; pick it out of whatever got pasted (stray
  // spaces, quotes or terminal paste markers would otherwise break it).
  const pasted = await askHidden('Temporary token from API Setup (hidden): ');
  shortToken = pasted.match(/EAA[A-Za-z0-9]{50,}/)?.[0] ?? null;
  if (!shortToken) {
    console.error(`❌  That doesn't look like a Meta token (it should start with "EAA"; got ${pasted.length} characters). Copy it again and retry.`);
    process.exit(1);
  }
}

if (!shortToken && (!Object.keys(fields).length || Object.values(fields).some((v) => !v))) {
  console.error('Nothing to write (or an empty value). See the usage at the top of this file.');
  process.exit(1);
}

let refreshToken;
try {
  refreshToken = JSON.parse(readFileSync(join(homedir(), '.config', 'configstore', 'firebase-tools.json'), 'utf8'))?.tokens?.refresh_token;
} catch { /* handled below */ }
if (!refreshToken) {
  console.error('❌  No Firebase CLI login found. Run: npx firebase login');
  process.exit(1);
}
const { access_token } = await getAccessToken(refreshToken, []);

if (shortToken) {
  // Swap the temporary token for a long-lived one with the saved app secret.
  const docRes = await fetch(`https://firestore.googleapis.com/v1/${DOC}`, { headers: { Authorization: `Bearer ${access_token}` } });
  const appSecret = (await docRes.json())?.fields?.whatsapp?.mapValue?.fields?.appSecret?.stringValue;
  if (!appSecret) {
    console.error('❌  No app secret saved yet. Run with --app-secret first.');
    process.exit(1);
  }
  const ex = await (await fetch(`${GRAPH}/oauth/access_token?grant_type=fb_exchange_token&client_id=${APP_ID}&client_secret=${encodeURIComponent(appSecret)}&fb_exchange_token=${encodeURIComponent(shortToken)}`)).json();
  if (!ex.access_token) {
    console.error(`❌  Meta refused the exchange: ${ex.error?.message ?? 'no token returned'}`);
    process.exit(1);
  }
  const check = await (await fetch(`${GRAPH}/${WABA_ID}/phone_numbers?fields=display_phone_number&access_token=${encodeURIComponent(ex.access_token)}`)).json();
  if (!check.data?.some((n) => n.id === PHONE_NUMBER_ID)) {
    console.error(`❌  The new token can't see the MaaMitra number: ${check.error?.message ?? 'not in this account'}. Nothing saved.`);
    process.exit(1);
  }
  const days = ex.expires_in ? Math.round(ex.expires_in / 86400) : null;
  console.log(`✓  Long-lived token reaches the MaaMitra number${days ? `; expires in about ${days} days` : ''}.`);
  fields.accessToken = ex.access_token;
}

const mask = Object.keys(fields).map((k) => `updateMask.fieldPaths=whatsapp.${k}`).join('&');
const body = {
  fields: {
    whatsapp: { mapValue: { fields: Object.fromEntries(Object.entries(fields).map(([k, v]) => [k, { stringValue: v }])) } },
  },
};
const res = await fetch(`https://firestore.googleapis.com/v1/${DOC}?${mask}`, {
  method: 'PATCH',
  headers: { Authorization: `Bearer ${access_token}`, 'Content-Type': 'application/json' },
  body: JSON.stringify(body),
});
if (!res.ok) {
  console.error(`❌  Firestore write failed (${res.status}): ${(await res.text()).slice(0, 300)}`);
  process.exit(1);
}
console.log(`✅  Saved whatsapp.{${Object.keys(fields).join(', ')}} to app_settings/integrations.`);
console.log('    Cloud Functions pick it up within 5 minutes (config cache).');
