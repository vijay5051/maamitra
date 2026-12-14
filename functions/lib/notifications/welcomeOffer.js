"use strict";
// Welcome offer: about an hour after a new user finishes onboarding, send
// them one notification about MaaMitra's plans (phone push + an item in the
// in-app notification list), opening the Pricing page on tap.
//
// Sent once per account (users/{uid}.welcomeOfferAt), and only when:
//   - plans are on sale (website checkout or Play Billing switched on),
//   - the account is new (created in the last NEW_ACCOUNT_DAYS days), so an
//     old profile that gets its onboarding flag rewritten never qualifies,
//   - the user has no paid plan and is not in the early-member free period.
//
// The send itself rides the existing scheduled_pushes → processScheduledPushes
// → push_queue → dispatchPush path, so per-user push prefs ('announcements')
// and dead-token cleanup apply as usual.
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
Object.defineProperty(exports, "__esModule", { value: true });
exports.WELCOME_OFFER_BODY = exports.WELCOME_OFFER_TITLE = void 0;
exports.buildWelcomeOfferOnOnboarding = buildWelcomeOfferOnOnboarding;
const admin = __importStar(require("firebase-admin"));
const functions = __importStar(require("firebase-functions/v1"));
const access_1 = require("../billing/access");
const DELAY_MS = 60 * 60 * 1000;
const NEW_ACCOUNT_DAYS = 14;
const DAY_MS = 86400 * 1000;
exports.WELCOME_OFFER_TITLE = 'Welcome to MaaMitra 💜';
exports.WELCOME_OFFER_BODY = 'Try MaaMitra Plus free for 7 days: more AI answers, vaccine reminders and every recipe. Tap to see plans.';
function buildWelcomeOfferOnOnboarding() {
    return functions.firestore.document('users/{uid}').onUpdate(async (change, context) => {
        const before = change.before.data() ?? {};
        const after = change.after.data() ?? {};
        const uid = context.params.uid;
        // Only the moment onboarding flips to complete.
        if (before.onboardingComplete === true || after.onboardingComplete !== true)
            return null;
        if (after.welcomeOfferAt)
            return null;
        const db = admin.firestore();
        const billing = (await db.doc('app_settings/billing').get()).data();
        const onSale = billing?.webCheckoutEnabled === true || billing?.playBilling?.enabled === true;
        if (!onSale)
            return null;
        try {
            const created = Date.parse((await admin.auth().getUser(uid)).metadata.creationTime);
            if (Number.isNaN(created) || Date.now() - created > NEW_ACCOUNT_DAYS * DAY_MS)
                return null;
        }
        catch {
            return null;
        }
        if (await (0, access_1.hasPaidEntitlement)(uid))
            return null;
        if ((await (0, access_1.userEarlyAccessUntil)(uid, billing)) !== null)
            return null;
        // Claim the send first so a second profile write can't queue it twice.
        const claimed = await db.runTransaction(async (tx) => {
            const ref = db.doc(`users/${uid}`);
            const snap = await tx.get(ref);
            if (snap.data()?.welcomeOfferAt)
                return false;
            tx.update(ref, { welcomeOfferAt: admin.firestore.FieldValue.serverTimestamp() });
            return true;
        });
        if (!claimed)
            return null;
        await db.collection('scheduled_pushes').add({
            kind: 'custom',
            source: 'welcome-offer',
            targetUids: [uid],
            title: exports.WELCOME_OFFER_TITLE,
            body: exports.WELCOME_OFFER_BODY,
            data: { url: '/pricing' },
            notifType: 'offer',
            inApp: true,
            createdByUid: null,
            status: 'scheduled',
            scheduledFor: admin.firestore.Timestamp.fromMillis(Date.now() + DELAY_MS),
            createdAt: admin.firestore.FieldValue.serverTimestamp(),
        });
        return null;
    });
}
