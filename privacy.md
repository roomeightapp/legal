---
layout: doc
title: Privacy Policy
updated: Last updated 17 October 2026.
description: What the Room8 TestFlight beta collects, who processes it, and how long it is kept.
next_title: Terms of Service
next_url: terms.html
---

## 1. What we collect, and why

Every category below corresponds to data the app actually stores.

| Category | Examples | Why |
| --- | --- | --- |
| Account | Name, email, username, date of birth, phone, password handled by Supabase | Create and secure your account; confirm you are old enough |
| Profile | Photo, pronouns, gender, bio, interests, university, major, graduation year, lifestyle answers, links, payment handles | Show you to your household; entirely optional beyond name and email |
| Household | Group name, address or location, membership, roles, host-selected home area and radius | Group people who live together; define the shared home area |
| Home status (optional) | Latest Home, Away, or Unknown status, sharing preference, reporting-device identifier, observation time, and home-area version | Show your household whether you are home when you choose to share |
| Messages | Message text, photos, files, voice notes, reactions, read state | Deliver conversations to your household |
| Calendar & chores | Events, chores, assignments, reminders, swaps, nudges | Run the shared calendar |
| Connected calendar | Feed URL (secret), the next few weeks of events, sync time | Show your household when you are busy |
| Money records | Debts, balances, recurring payments, split acceptances, disputes | Track what roommates owe each other. No payments are processed. |
| Receipts | Receipt photo, store name and address, items, totals, date, payment method string | Turn a photo into an itemised split |
| Shopping & inventory | Items, quantities, categories, costs, who added and who bought | Run the shared list |
| Usage analytics (optional) | Screens viewed, feature interactions, event times, app/device information, analytics identifiers and an internal account ID when signed in | Understand feature adoption and improve usability and reliability |
| Device | Push token, device id, platform, last seen | Send notifications you have enabled |

### Optional Home status

Home status is off by default. If you enable it and grant the device permissions, your device compares its location with the home area selected by the household host. Background location access allows this check when Room8 is not open. Room8 does not upload your device coordinates for this feature or show them to roommates. Your household sees only **Home**, **Away**, or **Unknown**; it does not receive your route, distance from home, or a map of your personal location.

The shared home area is different from your personal location: its center and radius are stored by Room8 and supplied to household devices so they can make the comparison. Room8 also processes the latest status and its observation time. These records are not end-to-end encrypted from Room8; encryption in transit does not prevent the service from processing the shared home area and status. We do not promise that Room8 cannot access those records.

You can turn status sharing off in your household's location settings. Once that change reaches the server, your status becomes Unknown. Revoking location permissions or losing connectivity can delay an update; stale observations become Unknown after 5 minutes. Only one device reports your status for a household at a time. Home status is an estimate, not a safety or attendance service, and mobile operating systems may delay background updates.

We keep one current presence record per household member rather than a movement history. New observations replace the previous status and time. The home-area configuration remains available for the household. Routine backups may retain earlier database records until they age out. Device coordinates and presence details are not sent to usage analytics.

### Optional usage analytics

We use Mixpanel to understand how people use Room8 and improve the app. Usage analytics is on by default, including before you sign in or create an account. You can turn it off using **Share usage analytics** during signup or in Settings. Your choice is separate from accepting the Terms of Service and does not affect access to core features.

The preference is saved on your device and remains in effect across sign-in and sign-out. A different device or a reinstall may start with analytics enabled again. Events that occur while analytics is disabled are discarded and are not replayed if you enable it later.

Analytics may include screen names, feature interactions, event times, app version, operating system, device information, and analytics identifiers. When signed in, events may be associated with your internal Room8 account ID. This is not anonymous data. Like other online services, Mixpanel receives connection information such as an IP address when the app sends requests.

We do not include names, email addresses, message contents, household street addresses, search text, photos, receipts, or financial content in our analytics events. We do not use Mixpanel for targeted advertising. Automatic interaction capture and session replay are not enabled in this integration.

See [Usage Analytics](usage-analytics.html) for more about your choices, retention and deletion requests.

### Sensitive categories, named explicitly

Some laws treat these differently, so they are called out rather than buried: date of birth, your home location, private messages and photos, education details, financial handles and purchase history, and the contents of a connected calendar. We do not sell any of it and we do not use it for advertising.

## 2. Who else processes your data

We do not sell your personal information. We share it with these providers to operate and improve the app:

| Provider | What it handles | Where |
| --- | --- | --- |
| Supabase | Sign-in, and the database holding everything above | United States |
| Amazon S3 | Photos, receipts and message attachments | United States |
| Amazon SES | Account emails — verification codes, address changes | United States |
| Mixpanel | Optional usage events, technical context and analytics identifiers described above | United States (US project region) |
| Expo | Delivering push notifications to your device | United States |
| OpenAI | Receipt images you upload are sent to OpenAI to read the text. Only receipts — never messages, profiles or calendars. | United States |

We may also disclose data where the law requires it, or to protect someone's safety or our rights.

## 3. How long we keep it

Account and household data is kept while your account is open. Messages and household records persist for the household even after an individual leaves, because they belong to the shared history. Connected-calendar events are replaced on every sync and only ever cover the coming weeks.

When you delete your account, the following identifying information in your Room8 profile is erased immediately — name, photo, bio, contact details, links, payment handles, calendar and lifestyle answers — and your devices stop receiving notifications. What stays is an anonymous placeholder, because messages you sent and balances involving other people are also part of their record; you appear to them as a deleted account.

Your sign-in record is removed separately, by an automated weekly cleanup, so it can persist for up to seven days after the rest is gone. It grants access to nothing in the meantime. Routine backups age out on their own cycle.

Optional analytics records are handled separately from account and household records. Turning analytics off stops future optional analytics collection on that device; it does not erase previously collected events. Deleting your Room8 account does not currently trigger automatic deletion of historical Mixpanel records. To request deletion of analytics associated with your account, contact [support@roomeightapp.com](mailto:support@roomeightapp.com) with the subject "Privacy request". Analytics retention depends on the project retention settings and applicable deletion requests; disabling analytics is not a retention or deletion setting.

## 4. Your rights

Depending on where you live, you may have the right to access a copy of your data, correct it, delete it, object to or restrict processing, take it elsewhere in a portable form, and to be free from discrimination for exercising any of these. Residents of California, and of the EU and UK, have these rights by statute; we extend them to everyone.

Delete your account yourself from Settings → Danger Zone → Delete account. For anything else, write to [support@roomeightapp.com](mailto:support@roomeightapp.com), marking the subject "Privacy request" so it is routed correctly. We respond within 45 DAYS — CCPA'S LIMIT.

## 5. Children

Room8 is not for children under 13 and we do not knowingly collect their information. If we learn we have, we delete it. If you believe a child has registered, write to [support@roomeightapp.com](mailto:support@roomeightapp.com).

## 6. Security

Data is encrypted in transit. Files are stored in a private bucket reachable only through time-limited links. Authentication is handled by Supabase and we never store your password. No system is perfectly secure, and we cannot guarantee absolute security.

## 7. Changes and contact

We will notify you in the app before a material change takes effect. The two individuals who operate Room8 are the controllers of your data. Room8 is unincorporated and has no business premises. Contact us at [support@roomeightapp.com](mailto:support@roomeightapp.com).
