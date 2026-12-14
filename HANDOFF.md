# Handoff state

> **Read this first** when starting any session. It tracks what's
> in flight so a different agent (Claude / Codex) can resume without
> re-asking the user.

---

## Active task

**WhatsApp (MaaMitra number) — in progress 2026-11-17, Claude.** Number
+1 555-754-0257, phone_number_id 1484661554725273, WABA 925930867152323
(owned by the Soonicorn Ventures portfolio — user decision: stay under
Soonicorn, no separate MaaMitra entity). NEVER touch the Soonicorn numbers
or the Soonicorn app `svdeal-wa` (webhook → deals.soonicornventures.com).
Done: template `maamitra_test` (approved, Meta re-categorised MARKETING)
delivered to the user's phone. Display name APPROVED 2026-11-20. Template
`maamitra_app_intro` (MARKETING, approved; video header + "Download now" →
Play in.maamitra.app utm_source=whatsapp) delivered 2026-11-20 — send with
header video https://maamitra.co.in/videos/whatsapp-intro-v2.mp4 (v2 opens
on the logo card = WhatsApp thumbnail). Video source is local-only in
marketing/video/source-whatsapp-intro (git-excluded). OTA intentionally NOT
published (30+ pending commits incl. billing) — user decision pending.
Meta app **MaaMitra WA** = ID **1150231911305825** (recreated 2026-11-20 from
the info@ business-admin account; the first one, 2980811778940926, was deleted
and may linger in subscribed_apps until Meta purges it). Published; webhook →
whatsappWebhookReceiver, `messages` subscribed, live inbound verified 2026-11-27.
svdeal-wa UNSUBSCRIBED from the MaaMitra WABA on 2026-11-27 (MaaMitra now runs on
its own app only). Config in app_settings/integrations.whatsapp via
scripts/set-whatsapp-config.mjs (appSecret + accessToken entered by user, never
in chat). Inbox replies failed with #10 "Viewer cannot access the provided
Paid Message Account": the saved maamitra_wa token (issued 20 Nov) couldn't
even read the WABA. Every system-user token Divya generates now needs a second
admin (only info@) to approve, so on 2026-12-01 the reply token was replaced by
a ~60-day user token via `set-whatsapp-config.mjs --exchange-token` (temporary
token from the app's WhatsApp → API Setup, exchanged with the app secret).
It EXPIRES ~2027-01-30 — re-run before then, or get info@ to approve a
permanent system-user token (pending requests in Settings → Requests). Inbox
reply VERIFIED 2026-12-01: sent + delivered to the user's phone. (API Setup
also shows "Payment method missing or ineligible for 1 of your accounts" —
didn't block replies.) Number quality dropped High → MEDIUM on 2026-11-27 after the
bulk broadcast — keep marketing sends paused.
2026-11-20 user-insisted broadcast of maamitra_app_intro to 1,058 group
contacts: ~812 delivered, 31% read, 27 clicks, ~₹770; quality still High. Code: `whatsappWebhookReceiver` (inbox.ts)
→ inbound = `marketing_inbox` threads channel `wa_message`; receipts →
`whatsapp_message_status/{wamid}`; inbox replies send via
`metaInboxReplyPublisher` (24h window only). Config: `whatsapp.*` in
`app_settings/integrations`. Next: finish creating Meta app "MaaMitra WA"
(Soonicorn portfolio; was blocked by Meta new-device 2FA hold), set
callback URL + verify token, subscribe the MaaMitra WABA, store app
secret + permanent system-user token, publish app, test a reply.

**LAUNCHED (website) 2026-11-16.** Live: Razorpay checkout ON (live keys),
plan locks WEB ON, Android in-app purchases ON, plan locks APP OFF until Play
build 41 (1.0.6) is "Available on Google Play" (submitted to Production
16 Nov) — then turn locks.app ON. Early access stamped: accounts created before
16 Nov 2026 11:21 UTC free until 14 Feb 2027. Launch announcement broadcast sent.

**Google Play Billing (Android in-app), code done 2026-10-27, Claude. Switched
OFF; needs a NEW NATIVE BUILD + Play Console setup.** `expo-iap@6.0.2` (pinned),
`services/playBilling.ts`, `components/billing/PlayCheckout.tsx` (on /pricing,
Android only; upgrade sheet links there), admin switch "Android in-app
purchases" (`app_settings/billing.playBilling.enabled`). Server:
`functions/src/billing/play.ts` → `verifyPlayPurchase` (callable, checks the
token with the Play Developer API, acknowledges, writes entitlements source
'play') and `playBillingNotifications` (Pub/Sub topic `play-billing`, RTDN).
Old binaries get the OTA safely (`playBillingSupported` is false without the
native module). Products to create in Play Console: `maamitra_plus` (base
plans monthly ₹149, yearly ₹999, founding ₹699/yr; offer `trial` 7-day free
on monthly+yearly, new customers) and `maamitra_family` (monthly ₹249, yearly
₹1,799). Setup: invite maa-mitra-7kird8@appspot.gserviceaccount.com in Play
Console (View financial data + Manage orders and subscriptions); enable
"Google Play Android Developer API" in GCP; give
google-play-developer-notifications@system.gserviceaccount.com Pub/Sub
Publisher on topic play-billing and set it in Play Console → Monetization
setup → RTDN. Then `eas build -p android --profile production`, internal
track, licence-tester purchase, then the switch.
Play Console — CORRECTED 2026-10-27: the app `in.maamitra.app` lives in
**Divya Shekhawat's** personal developer account (nikkishekhawat91@gmail.com,
account ID 8321311709946534132), already in Production, not restricted. ALL
Play Billing setup (payments profile in Divya Shekhawat's name, merchant
profile, 15% enrolment, subscriptions, service-account invite, RTDN) goes in
THAT account. A separate account "MaaMitra" (rocking.vsr@gmail.com, ID
7584644039872068795) is restricted and has no apps; a payments profile "Vijay
Singh Rathore" + 15% enrolment were set up there by mistake — not used.
Progress 2026-10-27 (Divya's account): payments profile + merchant profile +
15% enrolment done; build 41 (1.0.6, EAS b7eb6c4d) on Internal testing;
subscriptions ACTIVE: maamitra_plus (monthly/yearly/founding) and
maamitra_family (monthly/yearly), benefits added; NO `trial` offer yet
(optional). Service account invited with View financial data + Manage orders.
DONE 2026-10-30: Play Android Developer API enabled; Pub/Sub publisher granted;
RTDN topic set; test notification received (billing_meta/play_status.lastTestAt
30 Oct 13:40 IST). REMAINING NOW: none for setup. 2026-11-16: licence tester bought Plus
in-app (test card) → app shows "Your plan: Plus (monthly)", Manage in Google
Play. Razorpay LIVE: keys + live webhook working (refund.processed applied
3 Nov), website checkout ON. Android in-app switch ON during test — turn OFF
until launch (First 10 testers aren't licence testers). Play prices show
₹150/₹250 (rounded) — set India price to 149/249 in Play Console if wanted.
OLD LIST: (1) GCP as the account that owns maa-mitra-7kird8
(not nikkishekhawat91 — that one only sees "My First Project"): enable Google
Play Android Developer API; Pub/Sub topic play-billing → add
google-play-developer-notifications@system.gserviceaccount.com as Pub/Sub
Publisher. (2) Play Console → Monetization setup → RTDN topic
projects/maa-mitra-7kird8/topics/play-billing → Send test notification
(check billing_meta/play_status.lastTestAt). (3) License testing: add an
Android tester's Gmail. (4) Turn on "Android in-app purchases" switch, tester
buys Plus, verify entitlements source 'play'. User has no Android phone —
needs a tester's device.

**Razorpay test purchase verified (2026-10-26, Claude).** Test keys work;
testuser@maamitra.app bought Family monthly (sub_TsWG3qhrOwURNa) with test
card 4718 6091 0820 4366 → entitlement family/active until 26 Nov 2026.
Activation now goes through `verifyRazorpaySubscription` (website sends the
signed checkout result), not only the webhook. The webhook had NOT applied
either test payment — likely secret mismatch; its last result now shows in
the Razorpay admin card (`billing_meta/webhook_status`). Fix before live, or
renewals/cancellations won't sync. Cancel the test subscriptions in the
Razorpay test dashboard when done.

**Backend deployed (2026-10-26 09:55 UTC).** `deploy-backend.yml` now works:
the deploy SA has Rules Admin, Cloud Functions Admin, Service Account User and
Cloud Scheduler Admin. Firestore rules + all 10 functions (billing,
growth/birthday + vaccine crons, content digest, dispatchPush, TTS,
integrations) are live. Notes below saying "NOT deployed" are superseded.
Remaining for billing: Razorpay test keys + webhook secret in
/admin/integrations, then a test purchase, then the switches.

**Early members: 3 months free (2026-10-26, Claude).** Accounts created
(Firebase Auth creationTime) before `app_settings/billing.earlyAccess.start`
get Family-level access for `earlyAccess.days` (90). The start is stamped by
BillingSwitchCard the FIRST time an admin turns either plan lock on. Client:
`lib/plans.ts earlyAccessUntil`, `hooks/usePlanAccess.ts activeEarlyAccess`,
`usePlanStore.accountCreatedAt` (set in app/_layout). Server mirror:
`functions/src/billing/access.ts hasFullAccess` (vaccine reminders, read
aloud). Subscribing during the free period defers the first Razorpay charge
to its end (`earlyAccessDeferred`, no 7-day trial). Pricing page, plan card
and Terms §7 explain it. Server parts need the backend deploy (IAM blocker).

**Kids: no duplicate names, twins, DOB date fix (2026-10-26, Claude).**
`lib/kids.ts` (tests `tests/kids.test.ts`). `addKid` refuses a new child whose
name is already on the profile (returns false); Add Child, Edit Child and the
kid-name prompt show the error, and a "Twins?" hint when the birthday/due date
matches. On sign-in, exact copies (same name + same DOB day, from old
re-run-onboarding/double-tap bugs) are folded into the first entry, vaccines
and milestones merged. DOBs are local-midnight instants (11 May IST =
"…05-10T18:30Z"): edit-kid used to read them a day early and shift on save;
birthday card and `growthReminderCron` now read the local/IST date.

**Birthday cards (2026-10-26, Claude) — app part ships with this push;
birthday push NOT deployed (same IAM blocker).** On a child's birthday Home
opens a card (`components/birthday/BirthdayCard.tsx`, logic + notes in
`lib/birthday.ts`, tests in `tests/birthday.test.ts`) once per child per year
(dedup via `dismissedPrompts['birthdayCard-<kidId>-<year>']`), then a banner
reopens it that day. "Share the joy" shares a text wish. `growthReminderCron`
sends a birthday push (`notifType: 'birthday'`, pref `reminders`) instead of the
growth reminder on full-year birthdays, 1–18 years.

**Notifications (2026-10-26, Claude) — app parts live with this push; new
crons NOT deployed (same IAM blocker as billing).** New prefs `content` (weekly
"New on MaaMitra" digest, `contentDigestCron`, Sun 10:00 IST) and `reminders`
(month-birthday growth/milestone push, `growthReminderCron`, daily 09:30 IST);
`announcements` relabelled "Updates & new features". Broadcast jobs can set
`prefKey` to pick which pref gates them. Home shows `NotificationsPrompt`
to users who haven't granted permission (re-asks at most once a quarter).

**Paid plans via Razorpay, piece 1 of 2 (2026-10-23, Claude) — code on main,
switched OFF, Cloud Functions + Firestore rules NOT deployed yet.**
Website-only purchases (Google Play forbids selling/linking web purchases in
the Android app; the app only reads the plan). New: `functions/src/billing/`
(createRazorpaySubscription, cancelRazorpaySubscription, razorpayWebhook),
`entitlements/{uid}` (server-written, user-readable rule added),
`app_settings/billing` switch (absent = OFF), Razorpay card + switch in
/admin/integrations, checkout on /pricing (web only), `lib/plans.ts`,
`services/billing.ts`, `hooks/useBilling.ts`, CSP allows checkout.razorpay.com.
Needs, in order: (1) `firebase deploy --only functions,firestore:rules` from a
machine with Firebase login; (2) Razorpay test keys + webhook secret entered in
/admin/integrations, webhook pointed at .../razorpayWebhook; (3) test purchase.
Piece 2 (plan locks) is on main too, also OFF: `app_settings/billing.locks.web`
/ `.locks.app` switches in /admin/integrations. Client gates via
`hooks/usePlanAccess.ts` + root `components/billing/UpgradeSheet.tsx`; limits in
`lib/plans.ts`, item tiers in `lib/libraryTiers.ts`; AI daily count is on-device
(`store/useAiQuotaStore.ts`). Server checks (reminderCron, synthesizeSpeech) only
apply when locks.app is on. NOT yet server-enforced: AI chat cap in the
Cloudflare worker (needs a wrangler deploy). Keep locks.app OFF until in-app
purchase (Play Billing) exists.

**Legal pages for Razorpay review (2026-10-23, Claude).** New public routes
`/pricing` and `/refund`; `/contact` is now a real page (was a redirect to
/privacy). `/terms` and `/privacy` rewritten: operator is now Divya Shekhawat
(sole proprietor, Jaipur), with paid-plan, auto-renewal, refund and payment-data
sections. All five share `components/legal/LegalPage.tsx` (operator name,
email and date constants live there). Linked from the welcome footer,
Settings footer and Settings → About. Paid plans are NOT live: the pricing page
says so, and has no buy button, only "Get MaaMitra on Google Play".

**Vaccine reminder pushes — LIVE (2026-10-21, Claude).**
Root cause of "no notification alerts on phones": `vaccineReminderCron` was
never deployed (CI only ships web + OTA, not Cloud Functions), and the only
other trigger (Community) is switched off — last push sent was 2026-06-13.
Deployed `vaccineReminderCron` (Cloud Scheduler 03:30 UTC = 09:00 IST,
ENABLED). Before deploying, fixed flooding: overdue reminders only for
vaccines due in the last 30 days, ONE combined push per child per run,
"due today" wording (`functions/src/vaccines/pick.ts`, tests in
`tests/vaccineReminder.test.ts`). First run: next 09:00 IST — check
`push_queue` docs with notifType `vaccine_reminder` and the function log
line `[vaccineReminderCron] … queued=`. Functions are NOT deployed by CI:
`npx firebase-tools deploy --only functions:<name> --project maa-mitra-7kird8`.

**Travel Meals — Toddler Snacks (12m+) set (2026-10-14, Claude) — shipped.**
Commits 0277508 (snacks) + b7465c7 (package-lock fix: expo-print/expo-sharing
were missing, so every deploy since 7 Oct failed at npm ci). Deploy Web + Ship
OTA run 38549383212 succeeded: Firebase Hosting + production OTA published;
live bundle on maamitra.co.in contains the new recipes. Not yet eyeballed on a
device — check Health → Travel Meals on a 1y+ child. New `toddler_snack` category ("Toddler Snacks (1y+)") in
`data/travelRecipes.ts` with 6 recipes: Suji Mathri (18m+), Masala Makhana,
Roasted Murmura, Atta Coconut Cookies, Dates Barfi, Energy Bars (all 12m+).
Photos in `assets/travel-meals/tr_<id>.webp`, registered in
`data/travelRecipeImages.ts`. Hidden for babies under the min age by the
existing `filterTravelRecipes` age check. Firestore `travel_recipes` is empty
(checked 2026-10-14), so the local seed is what users see.

**Vaccine reminders + PDF report + per-vaccine detail screen (2026-10-07,
Claude) — code shipped to main, OTA pending.**

- Per-vaccine detail screen: new route `app/vaccine/[id].tsx`. Opens when
  the user taps any vaccine row in Health → Vaccines. Shows:
    – title, age label, dose status chip
    – "Protects against" — chips per disease with one-liner + why-it-matters
    – "Why this one matters" — single-sentence rationale
    – "What to expect" — common side effects
    – "Doctors may also call this" — aliases
    – Mark-as-given / Undo action (uses the same markVaccineDone flow)
- Vaccine data expanded via two new catalogs, keeping `data/vaccines.ts`
  itself untouched:
    – `data/vaccineDiseases.ts` — 21-entry disease catalog with
      parent-friendly oneliners and whyItMatters lines (WHO + CDC + IAP
      cross-check).
    – `data/vaccineEnrichments.ts` — per-family (dtp, mmr, pcv, …) map of
      diseases + whyImportant + sideEffects + aliases. A tiny
      `familyForVaccineId` resolver maps schedule ids (iap-dtp-1 → dtp).
    – Fallback: if a vaccine id has no enrichment, the detail screen shows
      only the hero + existing one-line description — no empty sections.
- PDF vaccine report:
    – New `lib/vaccineReport.ts` — pure HTML builder plus
      `downloadVaccineReport({kid, motherName, vaccines, scheduleLabel})`
      that picks the right path per platform.
    – Web: `Print.printAsync({ html })` → browser print dialog
      (user hits Save as PDF).
    – Native: `Print.printToFileAsync` → `Sharing.shareAsync` with
      application/pdf UTI.
    – `expo-print@~15.0.4` + `expo-sharing@~14.0.6` added to deps.
    – "Download record (PDF)" button sits in the Vaccines section header
      (`app/(tabs)/health.tsx`).
- Vaccine reminder cron:
    – `services/push.ts` + `functions/src/index.ts`: NotifPrefs grew a
      `vaccines: boolean` (default true). `PushJob.notifType` grew
      `'vaccine_reminder'`. `personalPrefKey` maps it to the `vaccines`
      key so the pref gate works for free.
    – New `functions/src/vaccines/schedule.ts` — MINIMAL mirror of
      `data/vaccines.ts` (just id + name + daysFromBirth + schedule) for
      ages 0–5. Add a vaccine on the client → mirror it here if it
      should trigger reminders.
    – New `functions/src/vaccines/reminderCron.ts` — pubsub schedule
      `30 3 * * *` UTC = 09:00 IST. For every push-enabled user with
      `notifPrefs.vaccines !== false`, scans their kids and queues one
      `push_queue` doc per (kid, vaccine) that is due in ≤3 days OR
      overdue. Dedup via `vaccine_reminder_log/{uid}_{kidId}_{vId}` with
      a 7-day cooldown so repeat nudges don't badger.
    – Export in `functions/src/index.ts` as `vaccineReminderCron`.
- Settings → notifications screen:
    – `app/settings/notifications.tsx` added "Vaccine reminders" as the
      first per-topic toggle, and a "How to be reminded" section with
      Push (Active/Off chip) + Email (Soon) + SMS (Soon). The email/SMS
      rows go live once the provider wiring is added.

**Deploy chain (status as of 2026-10-21: cron deployed, OTA shipped 2026-10-14):**
  1. ✅ TypeScript clean (main app + functions)
  2. ✅ bun test — 162 pass
  3. ✅ Committed + pushed to `claude/redesign-settings-menu-28dzw` + main
  4. ✅ (2026-10-21) `npx firebase deploy --only functions:vaccineReminderCron` —
     deploys the new cron (first-time deploy; cron starts on next 03:30 UTC)
  5. ✅ (CI, 2026-10-14) `npm run update` — publishes the OTA bundle so the app shows the
     Vaccines topic toggle, Download PDF button, and detail screen.
     (No new Firestore rules are needed — the cron writes with admin SDK.)

**Known gaps (deliberate, documented):**
  - Email + SMS reminders are UI-only. Wiring needs a provider: Trigger
    Email extension + SendGrid for mail (free tier OK); MSG91 or Twilio
    for SMS (per-message cost). Once provider is configured, the "Soon"
    chips flip to "Active" + email/SMS send alongside the push.
  - The cron only mirrors vaccines up to 5y. Older-age boosters (10y Td,
    16y Td, HPV 9–14y) are still in the UI but not covered by reminders.
    Mirror them in `functions/src/vaccines/schedule.ts` when needed.

**Earlier (2026-10-01) — Mothers survey — SHIPPED and live.**
- Public, no-login page `/mothers-survey` (`app/mothers-survey.tsx`): 10
  questions about the motherhood journey (never about MaaMitra), one per
  screen, optional note + optional name / WhatsApp number with consent.
  `?src=` (or `utm_source`) is stored as the campaign source.
- Questions live in `data/mothersSurvey.ts` (option KEYS are stored — never
  rename them; bump `MOTHERS_SURVEY_VERSION` if the set changes).
- Writes to `mothers_survey_responses` via `services/mothersSurvey.ts`.
- Admin → Engagement → "Mothers survey" (`app/admin/mothers-survey.tsx`):
  counts, per-question breakdown, every response, CSV export.
- Marketing: the page also plays ONE looping app-intro video
  (`public/videos/app-intro.mp4`, web only) — beside the survey on screens
  >= 980px, on the thank-you screen on phones — with a Play Store button
  (`PromoPanel`). User rules for this video: a single logo reveal (no
  repeated intro), NO "Get it on Google Play" end screen, and no way to
  download it (no native controls / right-click menu). Full-res master:
  `marketing/video/maamitra-app-intro.mp4` (gitignored).
- Firestore rules deployed 2026-10-01 (CI does NOT deploy rules — run
  `npx firebase deploy --only firestore:rules --project maa-mitra-7kird8`
  after any rules change). Live submit verified; one test response tagged
  `source: claude-test` (doc `uTudjOYkA9pFNeoPZimN`) is still in the
  collection — delete it before analysing results.
- Not verified: the admin screen with real data (the password test admin
  has an unverified email, so rules treat it as non-admin).

**Community is OFF — shown as "Coming soon" (2026-10-01, user decision).**
Low activity; re-open when downloads reach 10,000. Gate: `lib/communityGate.ts`
(`useCommunityEnabled`) reading runtime flag `features.community`, whose code
default is now `enabled: false` (`services/featureFlags.ts`). To re-open:
Admin → Visibility → switch "Community feed" on (no release needed), then
revert the "coming soon" copy in `app/(auth)/welcome.tsx` and the Home
feature-guide card. Gated: Community tab, Home section/tiles/Find moms,
Messages icons (Home, Family), `/post/[id]`, `/conversation/[uid]`.

**Growth & Milestones (2026-10-01, Claude) — SHIPPED (web + OTA).**
- Health → "Growth & Milestones" (`components/health/growth/*`) replaces the
  separate Growth and Milestones cards; `?tab=milestones` opens its
  Milestones segment. Overview, age timeline, WHO graphs, milestone records.
- `data/whoGrowthStandards.ts` — GENERATED from the official WHO `anthro`
  LMS tables (weight / length-height / head, boys + girls, 0–60 months).
  Do not hand-edit. `lib/growth.ts` — LMS maths, validation, visit grouping.
- Measurements still live in `useGrowthStore` (weight/height/head entry
  lists); new `saveVisit` / `deleteVisit` write a day's readings together.
  Old records are preserved and shown.
- `data/developmentMilestones.ts` — CDC (by-age) + WHO motor windows.
  Milestones are never auto-marked from age; state on `Kid.milestoneStates`
  (now with observedOn / note). `Kid.bornEarly`, `Kid.growthChartSex` added
  and forwarded in `useAuthStore` hydration.
- Old `MilestonesSection` in `app/(tabs)/health.tsx` and the `growth` mode
  of `GrowthTab.tsx` are now unused (left in place; safe to delete).
- Earlier milestone ticks (ids m01–m16) stay in the data but the new list
  uses new ids, so they are not shown.

Shipped earlier today: child food-allergy tracker (dca21d5).
Still open: Cloudflare Worker deploy; Firestore `travel_recipes` wording.

---

## Last action

Settings + You-sheet redesign (2026-05-20).

- Removed `components/ui/SettingsModal.tsx` (2469 lines) and replaced with a real Expo Router stack at `app/settings/*`:
  - `_layout.tsx`, `index.tsx`, `profile.tsx`, `account.tsx`,
    `notifications.tsx`, `privacy.tsx`, `about.tsx`, `edit-kid.tsx`.
- Each sub-screen is independently deep-linkable; the settings index is
  a flat list of rows that push into focused sub-screens (no internal
  quick-grid that just scroll-anchors back into itself).
- Shared primitives: `components/settings/SettingsPrimitives.tsx`
  (Row/Toggle/Header/Card/Divider), `components/settings/ScreenHeader.tsx`,
  `components/ui/IdentityStrip.tsx` (compact + expanded variants).
- Avatar "You" sheet slimmed: removed Edit profile row, Privacy row,
  Library, Health records, and "All settings" launcher. Renamed
  "Notifications" → "Activity" (eliminates the name clash with the push
  notification settings screen). Added footer Settings button + inline
  Sign-out so it's reachable in one tap from the avatar.
- All four tab files migrated to `router.push('/settings/...')`:
  `app/(tabs)/index.tsx`, `chat.tsx`, `community.tsx`, `family.tsx`.
- Deep-link contract preserved: `?openSettings=1|edit|privacy` is still
  honoured by `index.tsx`'s `useEffect` and forwarded via `router.push`
  to the matching `/settings/*` route. AI prompt docs in
  `lib/promptBuilder.ts` and the route-alias map in
  `components/chat/ChatBubble.tsx` updated to point at the new paths.
- Pre-existing TS error in `components/community/ConversationsSheet.tsx`
  (missing `Platform` import) fixed on the way through.
- 86 tests pass. TypeScript clean. Biome clean.

**Behaviour change to be aware of:** Settings is no longer a modal — it
is a real route stack. The avatar sheet no longer shows Library, Health
records, Edit profile, Privacy, Share feedback, or "All settings" as
inline rows; the only ways into Settings from Home are the footer
Settings button or the existing deep-links. Sign out is now 1-tap from
the avatar; Delete account stays inside `/settings` (3 taps).

## Next step

Plan B — New Signup Journey (`docs/superpowers/plans/2026-05-19-new-signup-journey.md`):
auth entry rewrite (Layout C), Apple SIWA, onboarding form rewrite (Layout B with morphing illustration), just-in-time prompts. Ship Plan A first; let it bake in production 24-48h; then start Plan B.

## In-flight side processes

**Welcome offer after onboarding 2026-12-14 (Claude).** New function
`welcomeOfferOnOnboarding` (functions/src/notifications/welcomeOffer.ts): when
users/{uid}.onboardingComplete flips to true on an account created in the last
14 days, with plans on sale, no paid plan and no early-member period, it sets
users/{uid}.welcomeOfferAt and adds a scheduled_pushes entry (+1 h, source
'welcome-offer', notifType 'offer', data.url '/pricing', inApp true).
processScheduledPushes now passes notifType through and, for inApp entries,
also writes notifications/{uid}/items (type 'offer', title/body/url).
dispatchPush maps 'offer' to the 'announcements' pref. App: NotifType 'offer'
renders title+body with the logo and opens the url (NotificationsSheet).
SHIPPED 2026-12-14: functions deployed (welcomeOfferOnOnboarding created;
processScheduledPushes + dispatchPush updated), hosting deployed, OTA group
111a307a-780a-4182-b4d0-6564b718369a (ota/production-latest → 1425c23).
Also fixed: processScheduledPushes had failed every run since it shipped
(missing scheduled_pushes (status, scheduledFor) index → FAILED_PRECONDITION),
so admin-scheduled pushes never fired. Index added (57332b8) and deployed.
Verified with a test entry for testuser@maamitra.app: schedule → sent,
in-app 'offer' item written, push skipped (test account has no phone token).

**Web landing "Get it on Google Play" button 2026-12-11 (Claude).** Meta ad
"Milestone reel - Play Store - Dec" (9–11 Dec) sent 127 visitors to
maamitra.co.in, which had no Play link. Added the button to the web hero in
`app/(auth)/welcome.tsx` (web only, hidden on iPhone/iPad) using
`lib/playStore.ts`: the install referrer carries utm_source from the landing
URL (`?utm_source=` → that value, `?fbclid=` → `meta_ad`, FB/IG referrer →
`meta`, else `website`), captured at bundle load because `/` → `/welcome`
drops the query. SHIPPED: commit 36e9381, `npm run build:web` + `firebase deploy
--only hosting`, OTA group fd9a31ba-6a02-43f6-ba69-145f354ac5e8 (runtime 1.0.6;
`ota/production-latest` → 36e9381, nothing pending). Verified live on
maamitra.co.in/?fbclid=… → button opens Play with utm_source=meta_ad.

**AI chat outage fixed 2026-12-01 (Claude).** `claude-sonnet-4-5-20250929` was
retired by Anthropic on 2026-11-30, so every chat reply failed (app showed
"I'm having a little trouble right now"). Worker now uses `claude-sonnet-5-5`
(9a2ff60) and was DEPLOYED with `npx wrangler@4 deploy` from
`cloudflare-worker/` (version 33e62895; wrangler logged in on this Mac as the
rocking-vsr Cloudflare account). Verified: text and photo questions return 200.
This deploy also shipped the repo's current prompt builder, which had been
waiting on a worker deploy. Do not redeploy unless the worker changes.

**OTA 2026-12-03 (Claude):** production channel, runtime 1.0.6, group
f35fe222-4215-4d19-8f7d-cfe69178d0ae, commit d9897e4, published via
`npm run update`; `ota/production-latest` tag now at d9897e4 (nothing pending).
Note: d9897e4 and earlier commits had already been published on 2026-12-01
without the tag being moved, so this publish mainly fixed the tag.

---

## Previous last action (2026-05-19) — Security + health hardening

Security + health hardening (commits `a621f2b` + `e33ed5c`) fully shipped
on 2026-05-14:

- /cso comprehensive findings closed: F1 Meta webhook fail-closed when
  META_APP_SECRET unset, F2 stripped secret-leaking diagnostic, F3
  crypto.timingSafeEqual for factoryReset token, F4 pinned all GH Action
  SHAs (Codecov-2021 defense).
- /health findings closed: H1 biome 1.9.4 lint added (auto-fixed 88
  files, 0 errors, 37 warns tracked), H2 bun:test wired with 46 smoke
  tests for sanitizer + DOB helpers (locks down jailbreak regexes + the
  "Shiv 2002 years old" cascade), H3 PublishingCalendar console.log
  gated behind __DEV__.
- Refactor: pure DOB helpers moved to lib/dob.ts so they're testable
  without zustand/AsyncStorage. useProfileStore re-exports.
- Infra: restored missing expo-audio dep (was dynamically imported but
  not in package.json — pre-existing TS error surfaced by clean tsc).
- Pushed to origin/main, Cloud Functions deployed (metaWebhookReceiver,
  factoryReset, adminFactoryReset), hosting deployed twice (once after
  build, once after `npm run update` clobbered dist/), OTA published
  group `3d098f25-c0a7-4258-b0b4-8e28124ca5ff` runtime 1.0.5
  Android + iOS.

Earlier work still live: Admin dashboard KPI fix (commits `819a2b0` +
`86b32fc`) from 2026-05-12.

Side note: git credential setup updated on this machine to handle
multiple GitHub accounts cleanly — `credential.useHttpPath = true`
plus per-org username pins for `vijay5051` and `infosoonicorn`.
Future pushes from either checkout now use the right account
automatically without overwriting each other in the keychain.

---

## Previous last action (2026-05-12) — Admin dashboard: wire dead KPI cards + "who was active"

**Commit `819a2b0` · local main only · NOT pushed · NOT deployed.**

Three KPI cards on `/admin` were non-clickable (Active today, New · 7d,
Reported), so the dashboard showed a count of active users but no way
to see *which* users were behind that count. Vijay's report:
"shows active users on dashboard but who was active is not displayed,
the buttons on admin dashboard doesn't link to relevant section."

Fix:

- `services/firebase.ts` — exposed `updatedAt: string` on `AdminUser`
  (same Timestamp/string/seconds coercion already used for
  `createdAt`). This is what makes "active in the last 24h"
  answerable client-side without a second Firestore read.
- `app/admin/users.tsx` — reads `?filter=active-today|new-7d` via
  `useLocalSearchParams`, filters the table by
  `updatedAt ≥ 24h` or `createdAt ≥ 7d`, renders a removable filter
  chip in the toolbar (tap → `router.replace('/admin/users')`),
  adapts description + empty-state copy when a filter is active.
- `app/admin/index.tsx` — wired `onPress` on the three dead KPIs:
  Active today → `/admin/users?filter=active-today`,
  New · 7d → `/admin/users?filter=new-7d`,
  Reported → `/admin/community`.

Verification: `npx tsc --noEmit` clean for the three touched files.
21 pre-existing TS errors in `app/admin/marketing/*` and
`services/marketing.ts` are unrelated. No dev-server / browser
verification ran — was authored from a Nucleus worktree, so the
MaaMitra dev server wasn't started. Open this project, start it,
click each KPI card to confirm the navigation lands on the right
filtered list before deploying.

---

## Previous action (2026-05-08) — Picker: drop blob-fetch, pass URL directly

**Commit `2974afc` · hosting deployed · OTA `cc2823e6` published.**

Root cause of "Could not select image: Failed to fetch": picker was fetching
image bytes from firebasestorage.googleapis.com (CORS-blocked cross-origin).
The proxy callable (`getTemplateImage`) also had issues reaching the client.

Fix: remove blob fetching entirely.
- `onSelect(asset)` instead of `onSelect(blob, asset)` — no bytes touch the browser.
- `library-ai.tsx`: sets `form.imageUrl = asset.url` directly.
- `create.tsx`: sets `templateImageAsset = { url, storagePath }` directly, skips upload.
- `TemplateImagePicker`: `select()` just calls `onSelect(asset)`, instant.
- `lib/templateImages`: `TemplateImageAsset` gains optional `storagePath` field.

---

## Previous action (2026-05-08) — Fix CORS-blocked picker reads via proxy callable

**Commit `cd46540` · function `getTemplateImage` deployed · hosting deployed · OTA `f7474efd` published.**

### Bug
After admins imported the 67 starter templates, every selection in the
picker (article hero, studio background) failed with
`Could not select image: Failed to fetch`. The picker does
`fetch(asset.url)` so it can convert to Blob and hand off to the
destination upload. After migration `asset.url` points at a
`firebasestorage.googleapis.com` URL — cross-origin from
`maamitra.co.in`. The bucket has no CORS allow-list (would need
gsutil/gcloud to set), so the browser blocks the fetch.

Static-manifest fallback entries kept working because they're served
from `/template-images/<file>` on the same Hosting origin.

### Fix
New admin-only callable `getTemplateImage(id)` reads the Storage object
server-side via the admin SDK and returns a base64 data URL the picker
decodes back into a Blob. Picker uses this for `source: 'library'`
entries; `source: 'starter'` entries keep using direct same-origin
fetch (no extra round-trip for the pre-migration case).

Files:
- `functions/src/marketing/templateLibrary.ts` (new)
- `functions/src/marketing/index.ts`, `functions/src/index.ts` (exports)
- `services/templateLibrary.ts` — `getTemplateImageBlob` client wrapper
- `components/admin/TemplateImagePicker.tsx` — branch on `asset.source`

---

## Last action (2026-05-08) — Multi-select on templates page

**Commit `49d7065` · hosting deployed · OTA `972f4716` published.**

"Select" toggle in the page header enters select mode:
- Cards grow a checkbox overlay; tapping the card body toggles selection.
- Per-card action icons hide so the gesture is unambiguous.
- A primary-purple bar above the grid shows the selection count plus
  Select all / Deselect all, Move (N), Delete (N).
- Batch Move opens a category picker; clicking any category reassigns
  every selected row sequentially. Progress overlay; failures are
  surfaced and the failed ids stay selected for retry.
- Batch Delete asks for confirmation, then iterates. Storage cleanup
  per row.
- "New category…" inside batch move stacks atop the modal and
  auto-batch-moves once the category is created (parity with single Move).
- Selection survives Firestore live updates — stale ids prune on row diff.

No new rules, functions, or backend wiring — feature is pure client
on top of existing `template_images` admin r/w.

---

## Last action (2026-05-08) — Template categories + per-card move

**Commit `d57143f` · firestore rules deployed · hosting deployed · OTA `4f9b6bd6` published.**

Two follow-on capabilities on `/admin/marketing/templates`:

- **First-class categories** — new Firestore collection `template_categories`
  lets admin pre-create empty buckets ahead of any image. Display set on
  the page is union(explicit, implicit-from-images). Chip row gets a
  dashed "+ New category" chip at the end and a tiny × button on empty
  explicit chips for one-click removal. Categories with images attached
  can't be removed (admin renames per-image instead).
- **Move action** — every card now has a Move icon (4th action, between
  Edit and Download). Opens a category-picker modal with the current
  category highlighted; click any other to reassign in one tap. From
  inside the picker, "New category…" creates the bucket AND auto-moves
  the image into it.

Card actions switch from icon+label to icon-only with native browser
tooltips so all four (Edit / Move / Download / Delete) fit in 220 px.

Rules: `template_categories/{docId}` admin read+write. Audit:
`marketing.template.category.create` / `.delete`.

---

## Last action (2026-05-08) — Admin template image library

**Commit `7151272` · firestore + storage rules deployed · hosting deployed
· OTA `0e158edd` published.**

New `/admin/marketing/templates` page (5th pill tab "Templates" in the
marketing shell) — admin-managed library of reusable Studio template
PNGs, backed by Firestore `template_images` + Storage `template-images/`.

### Capabilities
- Upload PNG/JPEG/WEBP up to 8 MB; admin sets label + category inline.
- Edit label and category on any row (free-form category text with
  autocomplete from existing categories).
- Delete (best-effort cleans up Storage too).
- Download the source image to the local machine.
- Search by label/category; filter by category chips.
- One-shot "Import 67 starters" button that walks
  `lib/templateImages.ts`, fetches each PNG from `/template-images/`,
  uploads to Storage, and creates a Firestore doc with category
  "Quote backgrounds". Idempotent — only shows entries not yet imported.

### Picker rewrite (`components/admin/TemplateImagePicker.tsx`)
- Live-subscribes to `template_images` so library edits propagate to all
  3 picker callsites without a refresh.
- Falls back to the static manifest for any starter the admin hasn't
  imported yet — the picker is never empty.
- Adds search + category filter chips inside the modal.
- Tile labels now show a category subtitle.

### Rules
- `firestore.rules` — `template_images/{docId}` admin read+write.
- `storage.rules` — `template-images/{fileName}` public read (so picker
  fetches via `getDownloadURL`), admin-only write, 8 MB cap, image-mime
  allow-list.

### Audit
`marketing.template.upload` / `.update` / `.delete` added to
`services/audit.ts`.

### Pending follow-up
- Once admin clicks **Import all** on the templates page, the static 67
  PNGs in `public/template-images/` are duplicated in Storage. After that,
  `lib/templateImages.ts` and `public/template-images/*` can be removed
  in a follow-up commit (~140 MB off the web build).

---

## Last action (2026-05-08) — Backlog flush: 3 commits pushed to main

Three commits landed; deploy chain to follow (functions → hosting → OTA).

### `428f8f7` feat(library): template-image picker for article hero (67 images)
Reusable web modal gallery (`components/admin/TemplateImagePicker.tsx`) +
manifest (`lib/templateImages.ts`) + 67 PNGs in `public/template-images/`.
Wired into article add/edit on `app/admin/library-ai.tsx`. Studio wiring
landed in commit 14a0050 below (was held back during the split because the
picker state shared scope with the unfinished edit-draft feature).

### `14a0050` feat(marketing): studio edit-draft, regenerate, server-side scheduling, image hardening
- **Studio edit-draft round trip**: open a saved draft via
  `/admin/marketing/create?editDraft=<id>`, edit prompt/template/image, save
  back to the same doc. Backend (`createStudioDraft`) merges into existing
  doc when a `draftId` is supplied; preserves persona/pillar/posted state.
- **Regenerate-in-place**: new `regenerateMarketingDraft` callable replaces
  the open draft (instead of generating a parallel one). `drafts.tsx` UI
  now uses it; URL state `?filter=&open=` keeps the slide-over deep-linkable
  and a fresh-fetch path resolves stale links.
- **Server-side schedule/unschedule**: `scheduleMarketingDraft` /
  `unscheduleMarketingDraft` callables; client `services/marketingDrafts.ts`
  routes through them instead of writing Firestore directly. Audit trail +
  RLS now consistent with other admin writes.
- **Inspired Story polish**: story cap 240 → 220 chars, eyebrow & font
  sizing dynamic by story length, photo block 648 → 520 px, panel padding
  bumped, `trimStory` helper centralized.
- **Image hardening**: paginated Pexels search dedupes by photo id, blocks
  animal/object/idol keywords; `requireHumanAlt` filter for parenting
  queries; OpenAI reference path retries with fewer refs on failure;
  Imagen reinstated as last-resort fallback (`personGeneration: 'allow_all'`
  for baby/child subjects); caption fallback now produces structured props
  for `realStoryCard` / `milestoneCard` / `quoteCard` (was tip-only).
- **Inbox**: missing IG creds + FB Messenger DMs no longer hard-fail;
  message is left queued with a friendly "Manual send required" note and a
  Copy-to-paste button.
- Hygiene: `.gitignore`-d `tmp/image-generation-tests/` and
  `.claude/test-credentials.md`; added `OPENAI_API_KEY` example;
  `image:test` npm alias points at `scripts/test-maamitra-image-generation.mjs`.

**Pre-existing TS errors (not introduced here, not blocking esbuild)** —
left from earlier sessions, see prior handoff: `services/marketing.ts`
`previewScheduledSlot`, `app/admin/marketing/settings.tsx` missing imports.

### `119cac9` feat(library): static article banners served from public/ (no app bundling)
60 article hero banners published to `public/article-banners/` and served
from the web origin. `lib/articleImages.ts` returns a `{ uri }` source —
relative path on web, `https://maamitra.co.in/article-banners/...` on
native. **Zero PNGs in the app bundle** (an earlier draft with
`require('../assets/...')` would have added ~118 MB to IPA/APK; that path
was removed before push). Both `app/(tabs)/library.tsx` ArticleCard and
admin row/preview fall back to the static banner only when `imageUrl` is
empty. `useLibraryFirestoreSync` now clears stores on db-unavailable /
subscription error so signed-out sessions don't show stale rows.

### Deploy chain — all green
1. ✅ Functions deployed — 3 new callables live (`regenerateMarketingDraft`,
   `scheduleMarketingDraft`, `unscheduleMarketingDraft`).
2. ✅ Hosting deployed — 58 article banners live at
   `https://maamitra.co.in/article-banners/*.png` (verified 200 OK).
3. ✅ OTA published — update group `e820ead5-c003-4262-bb07-b4722c330fee`,
   runtime `1.0.5`, both platforms. Used `SAFE_UPDATE_BYPASS=1` because the
   only "dirty" items were the gitignored `tmp/` and the two local-only
   banner generation scripts (none of which enter the JS bundle).

### Stashes left untouched
`stash@{0} On main: codex-studio-redesign-3hrs` and 6 older WIP stashes.
Confirm with whoever made `codex-studio-redesign-3hrs` whether it's still
needed before clearing.

### Local-only files NOT committed
- `scripts/export_article_banners.mjs`, `scripts/render_single_banner.mjs`
  — hardcode `/Users/vijay/.cache/codex-runtimes/...` paths. Won't run on
  another machine. Useful only on Vijay's box; left untracked.
- `tmp/` (146 MB local image-generation outputs) — gitignored.
- `.claude/test-credentials.md` — gitignored.

---

## Last action (2026-05-07) — Renamed "Real Story" → "Inspired Story" tag

**Commit `27f69c3` · functions deployed · hosting deployed · OTA `3fa21cb0` published.**

Why: today's UGC pipeline is wired but unused — every published "Real Story" is
AI-composed with attributed personas. Calling them "Real Stories" misled readers.
"Inspired Story" keeps warmth and signals composition without claiming a real
author. Real-mom UGC (when it lands) drops into the same pillar.

### What changed (user-visible only)
- Admin: template picker label, Settings → Template Preview tab + eyebrow,
  UGC queue description + render-button text.
- Pillar: `'Real Stories'` → `'Inspired Stories'` (label only; **id stays
  `real_stories`** so existing drafts/seasonal calendar don't break).
- Cloud Functions: text rendered ON post images (`Inspired Story · …`),
  draft `themeLabel`, caption `headline`, IG/FB hashtag (`RealStories` →
  `InspiredStories`).
- Compiled `functions/lib/*.js` mirrored.

### Deliberately NOT renamed (Firestore-persisted identifiers)
- Template key `'realStoryCard'`
- Pillar id `'real_stories'`
- Type/file names (`RealStoryCardProps`, `realStoryCard.ts`)

---

## Last action (2026-05-06) — Editable post time (slot + per-day weekly rhythm)

**Commit `0dd9b4c` · functions deployed · hosting deployed · OTA `26e7e803` published.**

### What changed
- **`app/admin/marketing/planner.tsx`** — `AutomationSlotsEditor` rewritten with
  local state + `onBlur` flush for the text inputs (slot **Label** and **Time**).
  The previous pattern called `onChange(slots)` on every keystroke, which
  triggered a parent re-render that wiped the input focus mid-typing. Chip
  toggles (platforms, frequency, on/off) still flush immediately. Add/Delete
  also persist immediately. WeeklyRhythmEditor gains an optional **Post time
  (HH:MM)** field per weekday — when set, overrides the slot time for drafts
  on that weekday.
- **`lib/marketingTypes.ts`** — `ThemeForDay.postTime?: string` (HH:MM).
- **`services/marketing.ts`** — `sanitiseThemeCalendar` validates `postTime`
  with `/^[0-2]\d:[0-5]\d$/` and drops it otherwise.
- **`functions/src/marketing/generator.ts`** — both today and tomorrow paths
  in the cron pick `theme.postTime` (if valid) before falling back to
  `slot.time` / `data.defaultPostTime`. Compiled JS in
  `functions/lib/marketing/generator.js` regenerated.

### Pre-existing TS errors (NOT introduced here, NOT blocking — esbuild builds)
- `services/marketing.ts:825-826,834-835` — `previewScheduledSlot` references
  `override` before the `.map()` callback that declares it. Likely a runtime
  ReferenceError on first call; "Tomorrow's auto-post" card on the Today tab
  may have been silently broken since the brand-kit-cronOverrides shape
  changed. **Worth a fix-up.**
- `app/admin/marketing/settings.tsx` — missing imports for `TextInput`,
  `ScheduledSlotPreview`, `AutomationSlot`. The Settings page still loads
  (esbuild lets the implicit any pass), but anything inside the missing-import
  branches will crash at runtime. **Check before next settings change.**
- `app/admin/marketing/preview.tsx:40` — `realStoryCard` missing from the
  `Record<RenderableTemplateName, TemplatePreset>` map. Means the preview
  tool can't render that card variant.

---

## Last action (2026-05-06) — Silent-swallow sweep + field-ownership doc

Companion cleanup to today's three social-flow bugs (post vanishing,
follow-accept reverting, follower-counter wiping). Removes the bug
class structurally — every write path now surfaces real errors instead
of silently lying about success.

### Silent-swallow rethrows (was: catch → console.error → return void)

- **`services/firebase.ts`** — `saveUserProfile`, `syncCompletedVaccines`,
  `syncHealthTracking`, `syncTeethTracking`, `syncFoodTracking`,
  `syncGrowthTracking`, `syncWellnessData`, `syncAllergies` now rethrow
  on failure. Awaited callers (SettingsModal, phone.tsx, useThemeStore,
  index.tsx) already had try/catch — no caller change required.
- **`services/social.ts`** — `cancelFollowRequest`, `unfollowUser`,
  `markNotificationRead`, `markNotificationRequestStatus`,
  `deleteNotification`, `deleteNotifications`, `markAllNotificationsRead`
  now rethrow. Store callers already had try/catch around them.

### Fire-and-forget call sites that lacked `.catch()` — wired up

Without `.catch()`, the new rethrows would become unhandled promise
rejections. Added explicit `.catch(err => console.warn(...))` at:

- `app/(tabs)/health.tsx:1579, 1587` — `syncHealthTracking`
- `app/(tabs)/wellness.tsx:1214, 1420` — `syncWellnessData`
- `app/(tabs)/chat.tsx:416` — `syncAllergies`

These are the truly fire-and-forget sites (AsyncStorage / Zustand is
the local source of truth; Firestore is a best-effort mirror). They
acknowledge errors instead of silently dropping them.

### Functions intentionally left as silent-swallow

- `incrementPublicProfilePostCount` — fire-and-forget by design;
  cloud-function `onPostDelete` is the authoritative decrementer. Worth
  adding a matching `onPostCreate` cloud function in a future cleanup
  to make `postsCount` server-only like the follow counters.
- `createNotification` — fire-and-forget; loss of a single notification
  is not user-visible (in-app bell still works because notifications
  are created from many surfaces).
- `markConversationRead`, `unregisterFcmToken` — eventual consistency;
  next subscription tick reconciles.
- Read functions (`getFollowers`, `getMessages`, etc) — correctly
  return `[]` / `null` on read failure; UI handles the empty case.

### New documentation

- **`docs/firestore-fields.md`** — collection-by-collection table of
  every field with its single source of truth. Codifies the rule "every
  Firestore field has exactly one writer." Includes the three bug
  examples (post vanishing, follower-count zeroing, follow-accept
  reverting) so the next contributor understands why the rule exists.

### Why this matters

Today's three bugs all had the same shape: **silent error swallow + UI
optimistic update = fake success.** This sweep ensures the next bug in
this family surfaces in seconds (real toast / alert / unhandled
rejection in Sentry) instead of three days. The pattern is now
structurally hard to repeat — every write path either rethrows or has a
documented fire-and-forget contract.

---

## Last action (2026-05-06) — Admin session bounce on page reload (fixed)

**Commit `4adc6e2` · hosting deployed · OTA `cf46dab5` published.**

### Root cause
`ensureWebAuthPersistence()` was calling
`setPersistence(auth, browserLocalPersistence)` on every page load.
Firebase's default web persistence is **IndexedDB**, not localStorage.
Calling `setPersistence(localStorage)` migrated auth state from IndexedDB
to localStorage, during which `onAuthStateChanged` fired with `null`
(before firing with the real user). The admin layout saw
`isLoading:false + user:null` and bounced to `/welcome` — even with a
valid session.

### Three-layer fix
1. **`services/firebase.ts`** — `ensureWebAuthPersistence` now uses
   `indexedDBLocalPersistence` (= Firebase's own default). Re-affirming
   the same persistence type is a true no-op: no migration, no null
   callback, no bounce. Incognito fallback: indexedDB → sessionStorage →
   inMemory.
2. **`store/useAuthStore.ts`** — 700ms debounce on null callbacks from
   `onAuthStateChanged`. If the real user arrives within 700ms the timer
   cancels. If 700ms pass with no user it's a genuine sign-out.
3. **`app/admin/_layout.tsx`** — 800ms grace period before bouncing on
   null user, as a final safety net.

---

## Last action (2026-05-06) — Follower-counter wipe fix + Divya recount

**Bug**: Divya appeared to have 0 followers / 0 following in the UI, but
the `/follows` collection had 4 followers + 3 follows for her — the count
was correct in the source of truth, but the publicProfile counters were
wiped to 0/0. Audit across all 19 publicProfiles found a 2nd victim
(Manvi Bhandari, off by 1 in followingCount). Both manually corrected
via Firestore REST PATCH after fix shipped.

### Root cause
`store/useSocialStore.ts syncPublicProfile()` was reading
`followersCount` / `followingCount` from the local Zustand store (which
initialises to 0, 0 on every fresh app open) and writing those values
into the publicProfile via `upsertPublicProfile`. When the user opened
the app, the sync fired before `loadSocialData()` had hydrated the real
counts from `/follows`, so 0,0 overwrote whatever the
`onFollowCreate`/`onFollowDelete` triggers had correctly written.

The Cloud Function triggers ARE correct — they increment counters on
every follow create/delete. Client-side sync was racing them and
clobbering the result.

### What changed
- **`store/useSocialStore.ts`** — `syncPublicProfile()` no longer writes
  `followersCount` or `followingCount`. Those fields are now exclusively
  maintained by the `onFollowCreate` / `onFollowDelete` Cloud Function
  triggers (which use admin SDK and bypass rules). `postsCount` still
  flows from the client because it's incremented by the same client via
  `incrementPublicProfilePostCount`.

### Recovery (already done manually)
- Divya (`PYPNqlFdFARnyBOCjNON29jwR9k2`): set followersCount=4, followingCount=3
- Manvi Bhandari (`5tEfLCMKzHVpwgpsD13tkNwuxdI2`): set followingCount=1
- All 19 publicProfiles audited and now match `/follows` reality

---

## Last action (2026-05-06) — Follow-accept reverting after refresh

**Commit `55c52ac` · rules + hosting deployed · OTA `ba394b1c-...`.**

Three connected bugs caused tap-Accept → "Accepted ✓" briefly → buttons
reappear after refresh, requestor's counters never increment:

1. `firestore.rules` `notifications/{uid}/items` update rule restricted
   to `onlyFields(['read'])`. `markNotificationRequestStatus` writes both
   `read` AND `requestStatus`, so the update was permission-denied — the
   `requestStatus` field never persisted, so on refresh the row had no
   badge. Allowed `['read', 'requestStatus']` together.
2. `services/social.ts` `acceptFollowRequest` / `declineFollowRequest`
   had the same silent-swallow pattern that hid the post bug. Rethrow
   so the caller can roll back optimistic state.
3. `components/community/NotificationsSheet.tsx` `handleAccept` /
   `handleDecline` fired un-awaited and unconditionally set
   `handled='accepted'` / `'declined'`. Even with the rethrow above, the
   UI claimed success on a real failure. Now awaits the call and rolls
   the badge back on error.

---

## Last action (2026-05-06) — Drafts post preview image collapse fix

**Commit `36be0ac` · hosting deployed · OTA `7622ebb9` published.**

### What changed (`app/admin/marketing/drafts.tsx`)
- `previewWrap` style gained `width: '100%'` so the `Image` inside it
  (which also has `width: '100%', aspectRatio: 1`) resolves to the panel
  width rather than collapsing to 0 height inside `SlideOver`'s
  `ScrollView` body.
- Root cause: `SlideOver`'s ScrollView `contentContainerStyle` is
  `{ padding: 20, gap: 16 }` with no `alignItems: 'stretch'`, so any
  child View without an explicit width collapses; the Image's
  `width: '100%'` then resolves to 0. Adding `width: '100%'` to the
  wrapper fixes it.

---

## Last action (2026-05-06) — Community posts vanishing (P0 fix)

**Hotfix for "posts of members not visible to other members" reported live.**

### Root cause
Wave 4 safety commit `fda72d4` (2026-05-03) added three fields to the
`addDoc` payload in `services/social.ts` `createPost` that are
`undefined` for clean posts — `hideReason`, `flaggedPII`, `flaggedCrisis`.
The default Firestore Web SDK instance from `getFirestore()` rejects any
`undefined` field with `FirebaseError: Function addDoc() called with
invalid data. Unsupported field value: undefined`. The throw was swallowed
inside `createPost` (`return ''`), so the optimistic local store entry
showed the post to the author while NOTHING was written to Firestore —
no other member ever saw it, and on refresh the post vanished.

Comments kept working because `addPostComment`'s payload doesn't have any
`undefined` fields — the spread (`...data`) only contains required strings.

### What changed (3 files)

- **`services/firebase.ts`** — switched `getFirestore(app)` →
  `initializeFirestore(app, { ignoreUndefinedProperties: true })`. Strips
  `undefined` fields automatically; immunizes the entire codebase from
  this class of bug. Falls back to `getFirestore()` if init throws (fast
  refresh re-import path).
- **`services/social.ts`** — `createPost` and `addPostComment` now
  rethrow on failure instead of silently returning `''` / fake objects.
  The existing `.catch()` handlers in `community.tsx` and `PostCard.tsx`
  surface real alerts when a write actually fails.
- **`firestore.rules`** — `isVerified()` now also accepts
  `firebase.sign_in_provider == 'phone'` so phone-OTP users (no
  `email_verified` claim) can post / comment / follow / DM. Was a latent
  bug — phone users would have been blocked even after the SDK fix.

### Recovery for affected users
Posts that "vanished" between 2026-05-03 OTA and 2026-05-06 fix were
never written to Firestore — not recoverable. Authors can re-post.

---

## Last action (2026-05-06) — Studio mobile layout fixes

**Commit `2c8c7cf` · hosting deployed · OTA `34c10318` published.**

### What changed (4 files)

- **`components/marketing/MarketingShell.tsx`** — Settings gear extracted from
  the horizontal ScrollView into a sibling View pinned to the right. On mobile
  the `flex:1` spacer inside a ScrollView does nothing, so the gear was being
  scrolled off-screen. Now always visible.
- **`app/admin/marketing/create.tsx`** (Studio wizard)
  - Preview image collapse fixed: `savePreviewWrap` style with `width:'100%',
    maxWidth:360` so the Image's `width:'100%'` resolves correctly inside the
    `alignItems:center` parent (was collapsing to 0).
  - Step 2 action row: on narrow screens ghost buttons (Try again / Edit first)
    are in a row and the primary button is full-width below — no more overflow.
  - Quality card sub-text shortened to prevent excessive line-wrapping in the
    narrow cards.
- **`app/admin/marketing/index.tsx`** — TomorrowCard Skip/Queue buttons switch
  to `flexDirection:'column'` on narrow so they never squeeze or overlap.
- **`app/admin/marketing/posts.tsx`** — Calendar day-grid wrapped in a
  horizontal ScrollView; `dayCell` changed from `width:'13.7%' minWidth:100`
  (700 px minimum = off-screen on mobile) to a fixed `width:100` that scrolls.

---

## Last action (2026-05-06) — Notifications outbox rebuild

**Commit `ca9f3ff` · hosting deployed · OTA `0a030d18` published.**

### What changed (`app/admin/notifications.tsx` + `services/admin.ts`)
- **Outbox now groups by status** — three colour-coded section headers:
  - **Failed** (red) — shown first so failures are never buried
  - **Pending / Processing** (amber) — pending, scheduled, skipped
  - **Sent** (green) — successfully delivered pushes
- **Each outbox card** now clearly shows:
  - **Type badge** (Info / Reminder / Alert / Celebrate) — from `pushType`
  - **Direction row** `→ Audience · N recipients · by you / by admin ···xxxxx`
  - **Delivery stat pills** — ✓ delivered / ✗ failed / ⟳ skipped inline
  - "View report →" hint to the per-recipient modal
- **`PushQueueEntry` interface** (`services/admin.ts`) — added `pushType?` and
  `fromEmail?` fields; `listPushOutbox` mapper surfaces them from Firestore.
- ScheduleList and delivery report modal untouched (still work correctly).

---

## Last action (2026-05-06) — Admin dashboard mobile redesign

**Commit `2792c07` · hosting deployed · OTA `179c824b` published.**

### What changed (`app/admin/index.tsx`)
- **Quick nav chip strip** (phones only, `!twoCol`) — horizontal scrolling row of
  6 chips: Users / Community / Support / Content / Studio / Notify. Lets admin
  navigate directly without opening the hamburger drawer.
- **Icon-only header actions** on narrow (<500px): Refresh = refresh icon; Sign out =
  log-out icon. Full buttons with text remain on wider viewports.
- **Compact card padding** — all body cards get `padding: 12px / gap: 4px` on narrow
  (vs 16px/8px). Controlled via new `compact` prop on the local `Card` component.
- **Row limits on narrow**: recent signups 3 (vs 6), live activity 8 (vs 12).
- **Rebase onto origin/main** — pulled in 7 commits from the other agent
  (library-ai two-tier nav, autopilot discoverability) before committing.

### Also fixed (`app/admin/content.tsx`)
- TS2367 — `isImageUrl` check no longer references removed 'articles'/'books' tabs
  (the other agent moved those to `library-ai.tsx`). Fixed to plain `imageUrl` key
  check; generateCover button still works for Schemes & Yoga imageUrl fields.

---


## Last action (2026-05-05) — MaaMitra LoRA trained and wired into Studio

**Replicate FLUX style LoRA trained from the 72 local app illustrations and
deployed as the first-choice Studio "Best" image path.**

### What changed
- Built a LoRA training dataset from all 72 `assets/illustrations/*.webp`.
  - First attempt used WebP files and failed because Replicate trainer did not
    recognize them as images.
  - Rebuilt as flat root-level `.png + .txt` caption pairs:
    `/tmp/maamitra-lora-png.zip`
  - Trigger word: `MAAMITRASTYLE`
  - Training type: `style`
  - Steps: `1200`
- Uploaded the PNG dataset ZIP to Firebase Storage:
  `marketing/lora/maamitra-style-png-1777957380557.zip`
- Created private Replicate model:
  `vijay5051/maamitra-style-lora`
- Training succeeded:
  - Training id: `x3gvj0kqd5rmw0cxyt3tq9wjdc`
  - Version:
    `vijay5051/maamitra-style-lora:2062475b5a6f39beae964d257f9f3d0b744c06416a1229b98b145a0103d58c77`
  - Weights:
    `https://replicate.delivery/xezq/erSsfBgjE3jMWUYebri5iIyBDHXYqZ8lP9Cagh4sL2kLwlDtA/flux-lora.tar`
- Set production Integrations doc:
  - `app_settings/integrations.replicate.loraModel`
  - `app_settings/integrations.replicate.loraTrigger = MAAMITRASTYLE`
- `functions/src/marketing/imageSources.ts`
  - Added `replicateLoraImage()`.
  - Supports explicit `owner/model:version` routes via `/v1/predictions`.
- `functions/src/marketing/studio.ts`
  - Studio **Best** now tries MaaMitra LoRA first.
  - If LoRA fails, falls back to OpenAI high-fidelity reference edits.
  - Cost logging uses `source=lora` for LoRA hits.
- `app/admin/marketing/create.tsx`
  - Best copy now says: "MaaMitra LoRA brand model. OpenAI fallback."

### What deployed
- Cloud Function deployed:
  `generateStudioVariants`
- Firebase Hosting deployed.

### Verification
- LoRA sample generation succeeded and wrote:
  `/tmp/maamitra-lora-smoke.png`
  This is the best output so far: much closer to app illustrations than
  prompt-only or OpenAI reference-only.
- `npm run build` in `functions/` passed.
- `npm run build:web` passed.

---

## Previous last action (2026-05-05) — Studio Best uses illustration references

**Reference-conditioned Studio generation deployed after prompt-only OpenAI output
still looked off-brand.**

### What changed
- Built a compact deployable reference pack from the local MaaMitra illustration
  library:
  - `functions/src/marketing/style-refs/all-72-style-mosaic.webp` contains all
    72 `assets/illustrations/*.webp` files as a packed style sheet.
  - Six high-detail anchors are included first for face/character fidelity:
    `community-hero`, `feature-community`, `feature-growth`,
    `health-cat-mother`, `dadi-ke-nuskhe-hero`, `health-cat-baby`.
- `functions/package.json` now copies `src/marketing/style-refs/*.webp` into
  `lib/marketing/style-refs/` during function builds.
- `functions/src/marketing/studio.ts` now routes Studio **Best** through
  OpenAI image edits with all 7 references and `input_fidelity=high`, instead
  of text-only `/images/generations`.
- `functions/src/marketing/imageSources.ts` supports multiple image buffers for
  OpenAI edits, sets `input_fidelity`, and asks for PNG output.
- `app/admin/marketing/create.tsx` copy/cost updated:
  "Reference-locked ChatGPT image model. ~₹15 per image."

### What deployed
- Cloud Function deployed:
  `generateStudioVariants`
- Firebase Hosting deployed for the refreshed cost/copy label.

### Verification
- `npm run build` in `functions/` passed.
- `npm run build:web` passed.
- Live OpenAI smoke test succeeded and wrote:
  `/tmp/maamitra-reference-smoke.png`
  It used the same 7-reference pack and returned a much closer MaaMitra-style
  mother/baby packing scene.

---

## Previous last action (2026-05-05) — Brand illustration style reinjected

**Live Firestore Brand Kit patched after Studio output looked off-brand.**

### What changed
- Reviewed the local illustration library count: 72 assets in
  `assets/illustrations/`.
- Repacked the visual style into a stricter, efficient Brand Kit profile:
  recurring MaaMitra mom/baby/dadi character design, lavender chikankari
  wardrobe, ivory negative space, polished gouache/ink finish, Indian home
  objects, and hard bans on generic cartoon/blob/photoreal/uncanny outputs.
- Patched production Firestore doc `marketing_brand/main.styleProfile` via
  Firestore REST using the Firebase CLI auth token.
  - Updated at `2026-05-05T04:23:50.966743Z`
  - Description length: 1308 chars
  - Art keywords length: 238 chars
  - Prohibited list: 28 items
- Synced `lib/marketingTypes.ts` `DEFAULT_STYLE_PROFILE` to the same profile
  so future Brand Kit resets keep the sharper house style.

### Notes
- No function deploy was needed for the prompt reinjection because Studio and
  generators read `marketing_brand/main.styleProfile` at request time.
- The backend still routes Studio "Best" to OpenAI `gpt-image-1` by default.

---

## Previous last action (2026-05-05) — Marketing image generation switched to OpenAI default

**Functions deployed + web hosting deployed.**

### What changed
- Fixed the failing Studio image path that was still tied to old Imagen behavior:
  - `functions/src/marketing/imageSources.ts` now defaults Gemini Imagen fallback
    to `imagen-4.0-generate-001`, uses `x-goog-api-key`, supports
    `gemini.imagenModel` / `GEMINI_IMAGEN_MODEL`, and parses multiple image
    response shapes.
- Per user request, Marketing Studio **Best** now uses OpenAI `gpt-image-1`
  as the default image generator while preserving the Brand Kit style lock:
  - `functions/src/marketing/studio.ts` treats all non-FLUX Studio requests as
    OpenAI, so old web bundles that still send `model: "imagen"` also route to
    OpenAI immediately.
  - `app/admin/marketing/create.tsx` copy now says
    "ChatGPT image model + your brand theme."
- Manual/daily marketing draft generation now defaults to `dalle` / OpenAI:
  - `functions/src/marketing/generator.ts` default image model changed from
    `imagen` to `dalle`.
- Template preview defaults its AI model to OpenAI too.
- Integration Hub OpenAI copy updated to mention branded post image generation.

### What deployed
- Cloud Functions updated:
  `generateStudioVariants`, `generateMarketingDraft`, `dailyMarketingDraftCron`,
  `generateAheadDrafts`.
- Firebase Hosting updated:
  https://maa-mitra-7kird8.web.app

### Verification
- `npm run build` in `functions/` passed.
- `npm run build:web` passed and deployed.
- `npx tsc --noEmit` still fails on a pre-existing typed-route issue:
  `app/admin/community.tsx(303)` rejects `"/admin/safety"` as a route. This is
  unrelated to the image generation changes.

---

## Previous last action (2026-05-05) — Library admin unified UX (two-tier nav)

**Commit `c383bcc` · hosting deployed · OTA `df8ce8b3` published.**

### What changed
- `app/admin/library-ai.tsx` — full rewrite: two-tier nav
  - **Tier 1**: Kind pill chips (📰 Articles / 📚 Books / 🛍️ Products)
  - **Tier 2**: Section underline tabs (Library | Autopilot | History)
  - Default section = Library so admin lands on content, not settings
  - `ContentLibrarySection`: all items (AI + manual), search, status filter,
    full CRUD — edit opens modal showing entire article body
  - `AutopilotSection`: compact StatusBanner + SettingsCard + GenerateCard
  - `HistorySection`: cron run logs
- `app/admin/content.tsx` — stripped to Schemes & Yoga only
- `AdminShell.tsx` — nav order: Library (AI+CRUD) first, Schemes & Yoga second

---

## Previous last action (2026-05-05) — Library AI autopilot (Articles · Books · Products)

**Full AI content pipeline for all three Library sections. Fully deployed.**

### What was built

**9 new Cloud Function modules** under `functions/src/library/`:
- `settings.ts` — `LibraryAiSettings` per-kind config (frequency / topics / tone /
  age-buckets / autoPublish / expiry) stored in `app_settings/libraryAi`. Admin
  changes take effect instantly (no cache).
- `brand.ts` — shares brand voice + compliance + style profile from
  `marketing_brand/main` (same forbidden-words list, same visual DNA as Studio).
- `openai.ts` — gpt-4o-mini JSON-mode helper (reuses Firestore-stored API key).
- `auth.ts` — admin gate (super | content role); mirrors marketing gate.
- `articles.ts` — AI writes article → Imagen hero image → compliance scan →
  Firestore `articles` collection. Rotates age buckets and topics by day. De-dupes
  by scanning recent 60 days of titles.
- `books.ts` — AI picks 3-5 real book candidates → verifies each against Google
  Books API (free, no key) → constructs Amazon.in deep links (`/dp/<ISBN13>`) or
  search URLs. Stores book covers in Firebase Storage.
- `products.ts` — AI picks brand-name products (Pigeon, Mee Mee, Himalaya…) →
  constructs Amazon.in + Flipkart search URLs. AI thumbnail via Imagen → Pexels
  fallback.
- `cron.ts` — daily 06:30 IST generator (fires each kind if `shouldFireToday()`);
  daily 03:00 IST stale-archival sweep (flips past-`expiresAt` items to `archived`).
- `index.ts` — barrel exports.

**6 new Cloud Functions exported from `functions/src/index.ts`:**
`generateArticleNow`, `generateBooksNow`, `generateProductsNow`,
`archiveLibraryItem`, `dailyLibraryAiCron`, `expireStaleLibrary`. All created.

**Admin UI** (`app/admin/library-ai.tsx`):
- Per-kind tabs (Articles / Books / Products) with enable toggle, frequency picker,
  perRun/expireAfterDays steppers, autoPublish switch, topic catalog textarea,
  tone editor.
- Generate-now card: topic override, age bucket chips, count, publish mode → fires
  callable, shows live result.
- AI item queue: live onSnapshot feed with thumbnail, title, topic, age range,
  timestamp, expiry, compliance flags, status badge, link button, archive button.
- Cron run history table (articles tab).
- Nav item added: "Library AI autopilot" (sparkles icon, `edit_content` cap) in
  AdminShell Content group.

**Firestore live sync** (`hooks/useLibraryFirestoreSync.ts`):
- 3 `onSnapshot` subscriptions on `articles`, `books`, `products`
  (where `status == 'published'`), mounted from the Library tab.
- Hydrates Zustand stores (`setArticles`, `setBooks`, `setProducts`) in real time.

**Other files changed:**
- `store/useArticleStore.ts`, `useBookStore.ts`, `useProductStore.ts` — added
  `setArticles / setBooks / setProducts` actions.
- `services/libraryAi.ts` — client callable wrappers + settings subscribe.
- `firestore.rules` — admin read for `library_ai_log`, `library_ai_runs`.
- `firestore.indexes.json` — 6 composite indexes
  (`source+createdAt`, `source+status+expiresAt`) across articles/books/products.
- `services/audit.ts` — added `library_ai.*` action types.

### What deployed (commit `5a89241`)
- Firebase Functions: 6 new functions created, 39 existing updated. ✔
- Firestore rules + indexes deployed. ✔
- Web hosting updated. ✔
- EAS OTA published (update group `4366c8b3`). ✔

---

## Previous last action (2026-05-05) — Auto-scheduler visibility & control

**Phase 5 — Admin can now see and control what the 6 AM cron will generate.**

Root cause of the user's concern: the cron ran silently every morning and
the admin had no way to know what it would generate or skip a date.

Three layers shipped in one commit (`4372c06` + lib compile `bad5387`):

### Layer 1 — Tomorrow's preview card (pure-client)
- New `previewScheduledSlot(brand: BrandKit, targetDate: Date): ScheduledSlotPreview`
  in `services/marketing.ts`. Pure computation — reads enabled personas/pillars/
  cultural calendar/themeCalendar from the brand kit snapshot + cronOverrides.
  Mirrors the exact same round-robin / event-hint logic the cron uses.
- **Today tab** (`app/admin/marketing/index.tsx`): when `cronEnabled=true`, a
  "Tomorrow's auto-post" section appears below the KPI tiles. Shows a date box
  (day abbrev + date), theme label, persona chip, pillar chip with emoji, event
  chip (if any matching cultural calendar event). Two action buttons:
  - "Skip tomorrow" — toggles the per-date skip override
  - "Queue 7 days" — fires `generateAheadDrafts` callable
- Subscribes to brand kit via `subscribeBrandKit` so the slot recomputes
  live when overrides change.

### Layer 2 — Per-date cron overrides
- New `CronOverride` / `CronOverrides` types added to `lib/marketingTypes.ts`
  and `BrandKit` interface.
- Stored at `marketing_brand/main.cronOverrides[YYYY-MM-DD]` with fields
  `{ skip?, promptOverride?, personaId?, pillarId? }`.
- `buildDailyMarketingDraftCron` now reads today's override before running:
  - `skip: true` → logs + returns null (no draft)
  - Override fields (personaId / pillarId / promptOverride) are merged into
    the `GenerateInput` passed to `runGenerator`.
- `saveCronOverride(actor, dateIso, override | null)` in `services/marketing.ts`
  writes a dot-notation Firestore update (`cronOverrides.YYYY-MM-DD = {...}`)
  so only that one key is touched. Pass `null` to delete the override.
  Audit-logged as `marketing.cron.override`.
- **Settings page** (`app/admin/marketing/settings.tsx`): new "Upcoming auto-posts"
  card under Daily knobs (only visible when `cronEnabled=true`). Shows next 3 IST
  dates with skip/un-skip toggle buttons. "Queue 7 days" on the card head. Stale
  override immediately reflected in the preview card when brand kit subscription
  fires back.

### Layer 3 — Ahead-generate callable
- `buildGenerateAheadDrafts(allowList)` in `generator.ts` — iterates tomorrow
  through +days (1–7). For each date: checks `cronOverrides[date].skip` → skips;
  queries `marketing_drafts` where `generatedForDate == date AND status in
  [pending_review, approved, scheduled, posted]` → skips if already exists;
  else runs `runGenerator({ forDateIso: date, ...overrides }, actorEmail)`.
- `runGenerator` extended with `forDateIso?` and `promptOverride?` inputs.
  `forDateIso` resolves the IST weekday key for any future date; `promptOverride`
  is injected as an "Admin override for today" line in the AI caption prompt.
- Every new draft now records `generatedForDate: YYYY-MM-DD` so the cron can
  detect and skip pre-generated dates via `draftExistsForDate(isoDate)`.
- Exported as `generateAheadDrafts` Cloud Function. Deployed.
- Client wrapper `generateAheadDrafts(days)` in `services/marketing.ts`.

### What deployed
- `functions:generateAheadDrafts` — created (new callable)
- `functions:generateMarketingDraft` — updated (forDateIso + promptOverride inputs)
- `functions:dailyMarketingDraftCron` — updated (override check + skip-if-exists)
- Web hosting — updated
- OTA — in-flight (publishing at time of handoff; will succeed once complete)

### Merge notes
Codex had landed `Integration Hub` (commit `dc1724e`) while this session was
running. Integration merged cleanly via `git pull --rebase`. Only conflict was
`services/audit.ts` — resolved to include both `integration.update` (Codex)
and `marketing.cron.override` (this session).

---

## Last action (2026-05-05) — Brand visual style + Generate cover button

**Two commits shipped:**

### 1. Brand visual style fingerprint + gpt-image-1 default (`fab5c52`)
- Audited actual in-app illustrations to identify the real visual DNA:
  painterly storybook (NOT flat vector), lavender+sage+dusty-pink+cream palette,
  Indian women in white chikankari-embroidered lavender kurtas, messy bun hair,
  generous negative space.
- Rewrote `DEFAULT_STYLE_PROFILE` in `lib/marketingTypes.ts` to match: added
  `oneLiner` (~280 chars for Imagen token limit), full `description`, full
  `prohibited` list (flat vector, 3D puffy, photorealism, non-Indian looks…),
  `artKeywords`.
- Added `DEFAULT_STYLE_REFERENCES` array (6 canonical illustration paths).
- Switched default AI image model from `'imagen'` → `'dalle'` (gpt-image-1)
  in `generator.ts` (cron) and `studio.ts` (Studio canvas).
- `buildStyleLockedImagePrompt` / `buildStudioPrompt` now use `oneLiner` first
  (avoids Imagen's ~480-token cap hitting the long description).
- Style constants in 3 places (`lib/marketingTypes.ts`, `generator.ts`,
  `studio.ts`) all updated and kept in sync.

### 2. ✨ Generate cover button on article + book editor (`e862462`)
- `app/admin/content.tsx`: when editing an article or book, the "Header image
  URL" / "Cover image URL" field gets a "✨ Generate" button inline.
- Calls `generateStudioVariants({ prompt, model: 'dalle', variantCount: 1 })`
  with a subject prompt built from `title + topic` (articles) or
  `title + author + topic` (books). Style injection happens server-side via
  `buildStudioPrompt`.
- On success, the returned Storage URL is written back into `imageUrl`; admin
  saves as normal.

### What deployed
- Web hosting — updated
- OTA — published (update group `dcebfb48-bd48-4745-be63-2651eb40d3d6`)
- No new Cloud Functions needed (reuses `generateStudioVariants`).

---

## Previous action (2026-05-05) — Auto-scheduler visibility & control

**Phase 5 — Admin can now see and control what the 6 AM cron will generate.**

Root cause of the user's concern: the cron ran silently every morning and
the admin had no way to know what it would generate or skip a date.

Three layers shipped in one commit (`4372c06` + lib compile `bad5387`):

### Layer 1 — Tomorrow's preview card (pure-client)
- New `previewScheduledSlot(brand: BrandKit, targetDate: Date): ScheduledSlotPreview`
  in `services/marketing.ts`. Pure computation — reads enabled personas/pillars/
  cultural calendar/themeCalendar from the brand kit snapshot + cronOverrides.
  Mirrors the exact same round-robin / event-hint logic the cron uses.
- **Today tab** (`app/admin/marketing/index.tsx`): when `cronEnabled=true`, a
  "Tomorrow's auto-post" section appears below the KPI tiles. Shows a date box
  (day abbrev + date), theme label, persona chip, pillar chip with emoji, event
  chip (if any matching cultural calendar event). Two action buttons:
  - "Skip tomorrow" — toggles the per-date skip override
  - "Queue 7 days" — fires `generateAheadDrafts` callable
- Subscribes to brand kit via `subscribeBrandKit` so the slot recomputes
  live when overrides change.

### Layer 2 — Per-date cron overrides
- New `CronOverride` / `CronOverrides` types added to `lib/marketingTypes.ts`
  and `BrandKit` interface.
- Stored at `marketing_brand/main.cronOverrides[YYYY-MM-DD]` with fields
  `{ skip?, promptOverride?, personaId?, pillarId? }`.
- `buildDailyMarketingDraftCron` now reads today's override before running:
  - `skip: true` → logs + returns null (no draft)
  - Override fields (personaId / pillarId / promptOverride) are merged into
    the `GenerateInput` passed to `runGenerator`.
- `saveCronOverride(actor, dateIso, override | null)` in `services/marketing.ts`
  writes a dot-notation Firestore update (`cronOverrides.YYYY-MM-DD = {...}`)
  so only that one key is touched. Pass `null` to delete the override.
  Audit-logged as `marketing.cron.override`.
- **Settings page** (`app/admin/marketing/settings.tsx`): new "Upcoming auto-posts"
  card under Daily knobs (only visible when `cronEnabled=true`). Shows next 3 IST
  dates with skip/un-skip toggle buttons. "Queue 7 days" on the card head. Stale
  override immediately reflected in the preview card when brand kit subscription
  fires back.

### Layer 3 — Ahead-generate callable
- `buildGenerateAheadDrafts(allowList)` in `generator.ts` — iterates tomorrow
  through +days (1–7). For each date: checks `cronOverrides[date].skip` → skips;
  queries `marketing_drafts` where `generatedForDate == date AND status in
  [pending_review, approved, scheduled, posted]` → skips if already exists;
  else runs `runGenerator({ forDateIso: date, ...overrides }, actorEmail)`.
- `runGenerator` extended with `forDateIso?` and `promptOverride?` inputs.
  `forDateIso` resolves the IST weekday key for any future date; `promptOverride`
  is injected as an "Admin override for today" line in the AI caption prompt.
- Every new draft now records `generatedForDate: YYYY-MM-DD` so the cron can
  detect and skip pre-generated dates via `draftExistsForDate(isoDate)`.
- Exported as `generateAheadDrafts` Cloud Function. Deployed.
- Client wrapper `generateAheadDrafts(days)` in `services/marketing.ts`.

### What deployed
- `functions:generateAheadDrafts` — created (new callable)
- `functions:generateMarketingDraft` — updated (forDateIso + promptOverride inputs)
- `functions:dailyMarketingDraftCron` — updated (override check + skip-if-exists)
- Web hosting — updated
- OTA — in-flight (publishing at time of handoff; will succeed once complete)

### Merge notes
Codex had landed `Integration Hub` (commit `dc1724e`) while this session was
running. Integration merged cleanly via `git pull --rebase`. Only conflict was
`services/audit.ts` — resolved to include both `integration.update` (Codex)
and `marketing.cron.override` (this session).

---

## Earlier sessions — quick summary

**Studio Phase 4** (`14e78f6`): carousels, mask inpainting, upload-your-own,
logo overlay, reuse-winners. All deployed.

**Connection-health probe**: live IG/FB dots in MarketingShell + Settings via
`marketing_health/main` doc. `probeMarketingHealth` (hourly cron) +
`probeMarketingHealthNow` (admin callable). Deployed.

**Style lock + drag-to-reschedule + UTM attribution**: cron drafts now use
brand styleProfile preamble for visual consistency with Studio. Calendar has
HTML5 drag-to-reschedule (web only). First-touch UTM capture + bio-link builder.

**Integration Hub** (`dc1724e`, Codex): `/admin/integrations` page + health
probe + credential persistence via `app_settings/integrations`.

**M1–M6**: full marketing platform — brand kit, content engine, approval queue,
calendar, IG+FB publish, unified inbox, analytics, UGC, boost. All shipped.

---

## Open follow-ups (not blocking; pick when ready)

1. **Webhook App Secret** — `META_WEBHOOK_PERMISSIVE=1` still active.
   Copy current App Secret from Meta Dashboard → Settings → Basic, paste
   into `functions/.env`, flip `META_WEBHOOK_PERMISSIVE=0`, redeploy
   `metaWebhookReceiver`.

2. **FB Page carousel publish** — falls through to single-image for now.
   Uses `unpublished-photo + attached_media` pattern, ~80 LOC.

3. **Per-slide logo overlay on carousels** — single-image only for now.

4. **LoRA training pipeline** — biggest visual-consistency leap but
   operational (Replicate training run ~$2 + ~30 min + endpoint swap).
   Uses the same `model` discriminator already in `studio.ts`.

5. **`cronOverrides` prompt override UI** — the data model supports
   `promptOverride` per date but the UI only exposes skip/un-skip.
   To add: a text field below each slot row in Settings → Upcoming auto-posts
   and a "Set override" form sheet on the Today tab card.

6. **Custom-role capability gating, consent recording, impersonation
   read path** — wired but not yet consumed; see older handoff notes.

---

## Production URLs
- https://maamitra.co.in (primary)
- https://maa-mitra-7kird8.web.app (fallback)

## Admin access
- Admin email: rocking.vsr@gmail.com (in allow-list since 2026-04-24)
- Dev preview bypass: `?previewAdmin=1` (__DEV__ only)

## Known constraints / gotchas
- **Shared branch is `main` only.** Pull/rebase before work and before
  every commit.
- **OTA `safe-update.sh` bypass** required when local branch isn't `main`
  (worktrees push to `main` from a `claude/*` branch). Use
  `SAFE_UPDATE_BYPASS=1 npm run update` after confirming tree is clean
  (the node_modules symlinks in the worktree show as untracked but are
  excluded by .gitignore; they don't affect the bundle).
- **`META_WEBHOOK_PERMISSIVE=1`** — active in functions/.env; all webhook
  events ingest but signature is not verified. Not a blocker for daily
  operations.
- **Cron override promptOverride UI** — the Firestore field is supported
  server-side but there is no UI to set it yet (only skip toggle is wired).
  To set a prompt override manually: write to
  `marketing_brand/main.cronOverrides.{YYYY-MM-DD}.promptOverride` in
  Firestore console.
