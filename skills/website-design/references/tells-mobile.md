Contents: Mobile apps give themselves away through Expo starter leftovers · Expo's own template strings are the strongest in-app tell · `com.anonymous` bundle IDs and untouched config mark accepted defaults · Style and native-platform tells are weaker but common · Store listings offer thin, mostly anecdotal evidence · Apple's 2026 crackdown targeted builder apps, not apps built with them · A record submission surge with flat downloads explains the suspicion · Mobile security failures mirror the web pattern, with one famous false attribution · Mobile tell strength at a glance

## Mobile apps give themselves away through Expo starter leftovers

Mobile apps need their own test, because most AI app builders converge on one stack.
Rork, Bolt's mobile mode, Replit's mobile builder, Vibecode, a0.dev and Create Anything mostly output **Expo / React Native**, and coding agents such as Cursor and Claude Code usually start from `create-expo-app` too.
But a very large number of professional, hand-built apps use the same stack.
Expo, React Native, Ionicons or Lucide icons, Supabase, Firebase and RevenueCat are therefore **not tells on their own**.
As on the web, only leftover defaults (template text, default icons, default IDs, unedited config) are strong signals.
Axon Build, which audits vibe-coded apps, rates generic styling as the weakest evidence because a designer can change it "in an afternoon" ([Axon Build](https://axonbuild.com/blog/how-to-tell-if-an-app-was-vibe-coded/)).
The strength ratings in this section follow that logic.
**Verified** means the string or value was read in Expo's source or in Apple's guidelines.
**Practitioner heuristic** means a plausible pattern that no source in this research confirms.

### Expo's own template strings are the strongest in-app tell

The `create-expo-app` command offers five templates: **default** (multi-screen, Expo Router and TypeScript), **blank**, **blank-typescript**, **tabs**, and **bare-minimum** ([Expo docs](https://docs.expo.dev/more/create-expo/)).
Each ships recognizable placeholder UI, and all of the strings below were verified against Expo's template source on GitHub.
The **blank** TypeScript template renders a single line, **"Open up App.tsx to start working on your app!"** ([Expo: blank-typescript App.tsx](https://github.com/expo/expo/blob/main/templates/expo-template-blank-typescript/App.tsx)).
The **tabs** template (SDK 52) has two tabs titled **"Tab One"** and **"Tab Two"** with a FontAwesome `code` icon, an `info-circle` header button that opens a screen titled **"Modal"**, and an info component whose text reads **"Tap here if your app doesn't automatically update after making changes"** ([Expo: tabs template, SDK 52](https://github.com/expo/expo/tree/sdk-52/templates/expo-template-tabs)).

The **default** template of the SDK 52/53 era is the one most 2025 AI-built apps started from, and it is the single most recognizable leftover.
It has two bottom tabs, **"Home"** (SF Symbol `house.fill`) and **"Explore"** (`paperplane.fill`).
The Home screen shows **"Welcome!"** with an animated waving-hand component (`HelloWave`) over a parallax-scrolling image header, followed by **"Step 1: Try it," "Step 2: Explore"** and **"Step 3: Get a fresh start."** The Explore screen reads **"This app includes example code to help you get started."** above collapsible sections.
The not-found screen reads **"Oops!"**, **"This screen does not exist."** and **"Go to home screen!"** ([Expo: default template, SDK 53](https://github.com/expo/expo/tree/sdk-53/templates/expo-template-default)).
That 404 is a neat bridge to the web: the cute "Oops!" error that UX-writing guides flag as stock microcopy is literally the starter's default.
The current default template (SDK 55 and later, on Expo's `main` branch) moved to `src/app/` and changed its strings.
The hero now reads **"Welcome to Expo"** with an animated icon, followed by hint rows titled **"Try editing," "Dev tools"** ("shake device or press m in terminal") and **"Fresh start."** Its Explore screen has collapsible sections titled **"File-based routing," "Android, iOS, and web support," "Images," "Light and dark mode components"** and **"Animations,"** and its README opens "Welcome to your Expo app 👋" ([Expo: default template, main](https://github.com/expo/expo/tree/main/templates/expo-template-default)).

The template's `app.json` adds non-visual defaults: `"name": "HelloWorld"`, `"slug": "expo-template-default"`, `"scheme": "helloworld"`, an Android adaptive-icon background of `#E6F4FE`, and a splash `backgroundColor` of **`#208AEF`** with `splash-icon.png` at width 76 ([Expo: default app.json](https://github.com/expo/expo/blob/main/templates/expo-template-default/app.json)).
A shipped app whose display name is "HelloWorld," whose deep links use `helloworld://`, or whose icon and splash are still Expo's blue default has not been finished by anyone.
Strength: **strong** for every string above when it appears in a released app.
Each proves an unedited Expo starter rather than AI as such, since human beginners use the same templates.
In the 2025–2026 builder boom, though, the two usually travel together.

### `com.anonymous` bundle IDs and untouched config mark accepted defaults

The clearest technical fingerprint lives in the app's identifier.
When the Expo CLI generates or suggests an application ID and the developer is not logged in or has set no owner, it builds **`com.anonymous.<slug>`** from a hard-coded `ANONYMOUS_USERNAME = 'anonymous'` ([Expo CLI source](https://github.com/expo/expo/blob/main/packages/@expo/cli/src/utils/getOrPromptApplicationId.ts)).
EAS Build refuses to build without a bundle identifier, so every shipped app has one.
The default survives only when someone clicks through the prompts ([Expo forums](https://forums.expo.dev/t/eas-build-missing-bundleidentifier/52355)).
A Play Store URL, APK or IPA carrying `com.anonymous.*`, worst of all `com.anonymous.expo-template-default`, is a strong "accepted every default" signal.
You can see the package name in a Google Play listing's URL.
No source counts how many store apps carry it.

When a "mobile app" is a wrapped web build, or shares a backend with one, the web fingerprints carry over.
Axon Build lists backend calls to `<project_ref>.supabase.co` or `firestore.googleapis.com`, hosts on `*.lovable.app`, `*.base44.app`, `*.replit.app` or `bolt.host`, a "Vite + React" title, the `@base44/sdk` package and commits by `lovable-dev[bot]`.
It adds two email tells that reach any user who signs up.
One is a welcome email from **`onboarding@resend.dev`**, Resend's sender address meant "for testing only." The other is auth email from **Supabase's default SMTP**, which Supabase says is "not meant for production use" and caps at two messages per hour ([Axon Build](https://axonbuild.com/blog/how-to-tell-if-an-app-was-vibe-coded/)).
Strength: **strong** for the email senders, because they show the builder's defaults were never swapped for production services.

Secrets in the app bundle are a weaker authorship signal but a serious risk.
Cybernews scanned **156,080 iOS apps** (about 8% of the store) and found **815,000+ hard-coded secrets**.
**71% of apps leaked at least one**, at an average of 5.2 per app, and the scan also turned up 2,218 misconfigured Firebase instances leaking 19.8 million records and 19 Stripe secret keys.
Apple's review does not scan for secrets ([Malwarebytes](https://www.malwarebytes.com/pt/blog/news/2025/03/research-on-ios-apps-shows-widespread-exposure-of-secrets); [TechRadar](https://www.techradar.com/pro/security/thousands-of-ios-apps-found-to-expose-user-data-and-leak-stripe-keys)).
Outlets differ slightly on the totals (815k versus 816k secrets).
That baseline predates the vibe-coding boom and covers all iOS apps, so a leaked key points to risk, not to AI.
Store-compliance guides still tell AI builders to keep Claude, ChatGPT or Gemini API keys on a server and never in the app ([MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).
A **practitioner heuristic**, unconfirmed by any source here, is that AI-built Expo apps often put AI-provider keys in `EXPO_PUBLIC_*` variables, which are compiled into the readable JS bundle.
Other unverified heuristics include leftover `console.log` output, two icon libraries bundled side by side, and boilerplate iOS permission-purpose strings that were never rewritten for the app's actual use.

### Style and native-platform tells are weaker but common

The generic vibe-coded look transfers to phones almost unchanged.
Axon Build, citing The Fountain Institute's "7 Signs a UI Has Been Vibe Coded," lists purple gradients, neon palettes, dark mode with decorative glow, **emoji used as icons**, a card around every block of information, and multicolored side tabs and status dots that mean nothing ([Axon Build](https://axonbuild.com/blog/how-to-tell-if-an-app-was-vibe-coded/)).
A DEV Community guide describes "the same font, a purple gradient, three rounded cards and a large centered headline," because AI "fills every gap with the most common choice." It adds the behavioral version: a slightly different button on each screen, **no tap feedback** (a control that does nothing for a second), blank screens with no empty state, and spacing that changes from screen to screen ([DEV Community](https://dev.to/alichherawalla/why-your-vibe-coded-app-looks-generic-and-how-to-fix-it-4c73)).
Strength: **weak to moderate**, exactly as on the web.

Native-platform mistakes are more specific to AI-generated React Native code, though the evidence is thinner.
Several AI-rules and prompting guides call one error common: importing `SafeAreaView` from core `react-native` instead of `react-native-safe-area-context`.
The core component is deprecated and iOS-only, so content collides with the notch, the Dynamic Island or the Android status bar.
This claim comes from search summaries rather than fetched pages ([localskills.sh](https://localskills.sh/blog/ai-rules-mobile-dev); [learntoearnlabs](https://learntoearnlabs.com/react-native-ai-prompts-cross-platform-components/)).
**Keyboards covering inputs** are a well-documented React Native trap.
`KeyboardAvoidingView` behaves differently by platform, Expo recommends `react-native-keyboard-controller` for longer forms, and developers report chat inputs hidden under the keyboard inside tab navigators ([Expo keyboard guide](https://docs.expo.dev/guides/keyboard-handling/); [gifted-chat issue #1424](https://github.com/FaridSafi/react-native-gifted-chat/issues/1424)).
One AI-app-builder vendor warns that haptics should be opt-in for meaningful moments (a timer ending, a swipe-to-delete confirm), not fired on every tap, or users mute them ([RapidNative](https://www.rapidnative.com/blogs/how-we-handle-animations-and-gestures-in-ai-generated-apps)).
That the prompting guides have to tell builders to spell out platforms, keyboard and safe-area handling and accessibility suggests these are left out by default ([learntoearnlabs](https://learntoearnlabs.com/react-native-ai-prompts-cross-platform-components/)).
Strength: **moderate**, since rushed human builds share these bugs.

A longer list of mobile tells circulates as **practitioner heuristics**, unverified by any source in this research.
It includes web-style centered modals instead of native sheets, custom stacks without swipe-back, hamburger drawers on iOS, and four or five identical bottom tabs with line icons.
It also includes fixed font sizes that ignore Dynamic Type and clip at large accessibility sizes, dark mode that inverts only some surfaces, `Alert.alert` used for all feedback, and identical UI on iOS and Android.
The "AI wrapper" arc of onboarding carousel, then hard paywall, then a generic chat screen as the core feature belongs here too.
So does the web wrapper, a WebView, PWA or Capacitor shell around a Lovable or Bolt site, which gives itself away through browser-like scrolling, selectable text and pinch zoom.
Treat these as prompts for closer inspection, not as evidence.

Users have noticed the pattern.
Digital Trends reports that new-app posts on Reddit "almost always" draw the question "Is this vibecoded?" r/iosapps now routes apps without a track record (no App Store reviews, no GitHub repo, no developer flair) into a megathread and requires a **"Vibe Coded" flair** for apps built mainly with AI code.
Common complaints are copycats with "a bit of polish or a different layout," broken or insecure apps, and apps that "didn't need to exist" ([Digital Trends](https://www.digitaltrends.com/phones/vibecoded-apps-are-flooding-apples-app-store-and-users-are-getting-sick-of-them/)).

### Store listings offer thin, mostly anecdotal evidence

There is little primary research on listing-level tells.
A store listing shows only the publishing account, and Axon Build stresses that it cannot prove who or what wrote the code ([Axon Build](https://axonbuild.com/blog/how-to-tell-if-an-app-was-vibe-coded/)).
The best-grounded listing signals come from what Apple's guidelines already target.
Under **4.3(a)**, Apple rejects multiple bundle IDs for the same app and near-duplicate builds from one account, and tells developers to use in-app purchases for variants.
Under **4.3(b)** it rejects apps "indistinguishable from what's already widely available" ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)).
Its forum guidance names dating as a saturated category ([Apple Developer Forums](https://developer.apple.com/forums/thread/743663)).
Compliance guides add flashlights, wallpapers and simple timers, and note that misleading metadata violates **2.3** ([MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).
A cluster of near-identical apps from one new developer in a saturated category is therefore a **moderate** signal of template or AI mass production.
It is also exactly what gets apps rejected.
Google Play reportedly treats apps that "add no real function beyond wrapping a third-party model" as low-value spam and has been removing them retroactively, though that report comes from secondary blogs with inconsistent dates and was not checked against Google's policy text ([AppsOps](https://appsops.store/news/google-play-ai-content-policy-low-value-apps-2026)).

Many listing cues are **practitioner heuristics only**, with no quantitative study behind them.
They include AI-generated icons (a glossy 3D blob, a gradient squircle, a sparkle glyph), descriptions full of emoji bullets and hype words like "revolutionize," "seamless" and "effortlessly," and screenshots that are raw simulator captures or generic mockups.
Others are privacy policies from free generators or a Notion or Google Doc link, a support URL pointing to a Gmail address, and one personal developer name shipping several unrelated apps within weeks.
They mirror the web's copy and proof tells and deserve the same low weight alone.

### Apple's 2026 crackdown targeted builder apps, not apps built with them

The 2026 headlines about Apple "cracking down on vibe coding" are easy to misread.
Apple said it has "no rules specifically against" vibe-coding apps ([MacRumors](https://www.macrumors.com/2026/03/18/apple-blocks-updates-for-vibe-coding-apps/)).
Apple's position is that it accepts apps that help build apps, not ones that generate and run code outside review ([9to5Mac](https://9to5mac.com/2026/03/30/apple-steps-up-crackdown-on-vibe-coding-apps-pulls-anything-from-the-app-store/); [MacRumors](https://www.macrumors.com/2026/03/30/apple-pulls-vibe-coding-app/)).
The same guide says Apple added a **Guideline 2.5.19** on October 16, 2026, banning hidden, dormant or undocumented features.
Only that single secondary source reports the new guideline, so verify it against Apple's text ([MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).
Apple is not hostile to AI-assisted building as such.
Xcode 26.3, released in February 2026, put agentic coding with Anthropic's Claude Agent and OpenAI's Codex inside Xcode itself ([MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).

An app *made with* Vibecode or Rork and shipped as a normal standalone binary is not the target.
It faces the same review as any thin app, and the guidelines most often cited for rejecting AI-built apps are familiar ones.
**2.1** requires a complete app: a demo account, a backend that is live during review, no crashes, and placeholder text "scrubbed before submission." **4.2** requires features that "elevate it beyond a repackaged website," and **4.2.6** covers apps made from templates or app-generation services.
**4.3(b)** catches copies, and **5.1.1** requires a privacy-policy link plus in-app account deletion when the app supports account creation.
**5.1.2(i)** requires disclosure and explicit permission before sharing personal data with third-party AI, and **1.2** requires filtering, reporting and blocking in AI content-creation apps ([Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/); [MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).
In June 2026, Apple tightened the 4.3(b) language so that apps in saturated categories that are not updated or do not attract customers may be removed ([MacRumors](https://macrumors.com/2026/06/09/app-store-guidelines-low-quality-apps/)).
Developers report that 4.3 rejections arrive with vague reviewer language.
One Flutter developer who had bought no templates could not learn whether the UI, the code structure or the metadata triggered the rejection ([Apple Developer Forums](https://developer.apple.com/forums/thread/810743)).
Vendor blogs that publish "rejection rates" for vibe-coded apps offer no verifiable data ([Modall](https://modall.ca/blog/apple-rejecting-vibe-coded-apps)).

Google Play's rules are parallel, though again sourced here through a compliance guide rather than Google's own pages.
Play bans downloading executable code from outside Play (JavaScript in a WebView is allowed), apps with "very little user functionality," apps that crash or freeze, WebView wrappers of other sites, and repetitive content.
It also has an AI-generated-content policy requiring in-app reporting.
Two newer gates slow mass-produced apps.
**Personal accounts created after November 13, 2023 need 12 testers opted in for 14 consecutive days** before production.
**Android developer verification** began on September 30, 2026 in Brazil, Indonesia, Singapore and Thailand, with a global rollout planned for 2027, and requires a $25 fee plus ID and device verification for personal accounts ([MadRobot](https://madrobot.blog/2026/10/30/vibe-coded-apps-app-store-google-play-rules/)).

### A record submission surge with flat downloads explains the suspicion

The volume numbers explain why reviewers and users have grown wary.
Appfigures counted about **557,000 new App Store submissions in 2025, up 24% year on year and the most since 2016**.
TechCrunch, reporting Appfigures data, put Q1 2026 releases up 60% (80% on iOS) and called the vibe-coding link a "working hypothesis." Those figures reached this research through aggregator coverage ([TheNextWeb](https://thenextweb.com/news/vibe-coding-apple-app-store-surge-crackdown); [TweakTown](https://www.tweaktown.com/news/112818/vibe-coding-is-flooding-the-app-store-with-new-apps-on-track-for-record-submissions-in-2026/index.html)).
Sensor Tower data, reported by the New York Times, counts about **600,000 new apps in 2025 (+30%) and about 560,000 in the first half of 2026 alone**.
Over the same period downloads rose only **3% in 2025 and 2% in 2026**.
For context, the count peaked near 890,000 in 2016 and bottomed near 420,000 in 2022.
Some developers reported review waits of weeks, while Apple says 90% of submissions clear in 48 hours ([Digital Trends](https://www.digitaltrends.com/phones/vibecoded-apps-are-flooding-apples-app-store-and-users-are-getting-sick-of-them/)).
The two firms count differently, so their numbers do not match, and **no source counts how many new apps were actually vibe coded**.
What the data does show is supply nearly doubling against flat demand, the condition under which a thin, template-like app gets judged harshly.

### Mobile security failures mirror the web pattern, with one famous false attribution

The most-cited mobile incident is a cautionary tale about attribution.
In July 2025, the **Tea** dating-safety app exposed about 59 GB from a Firebase Storage bucket that required no authentication, including about 13,000 verification selfies and government IDs.
A second leak exposed more than 1.1 million direct messages.
Tea blamed a "legacy" system and **denied AI involvement**.
The vibe-coding label that spread online was speculation, and the root cause was a basic misconfiguration ([SANS ISC](https://isc.sans.edu/diary.html?date=2025-07-30); [Simon Willison](https://simonwillison.net/2025/Jul/26/official-statement-from-tea/); [Not a Hack, Just Bad Defaults](https://akashmenon.substack.com/p/not-a-hack-just-bad-defaults)).
Systematic scans do implicate AI platforms, though mostly for web apps.
Escape.tech's scan of **5,600+ public vibe-coded apps** found 2,000+ high-impact vulnerabilities and 400+ exposed secrets (including 6 GitHub tokens, 7 OpenAI keys and 2 admin payment keys).
It traced the main cause to misconfigured permissions such as unauthenticated Supabase table reads, not to injection ([Escape.tech](https://escape.tech/blog/methodology-how-we-discovered-vulnerabilities-apps-built-with-vibe-coding/)).
Axon Build's audit of 21 self-selected vibe-coded apps confirmed **cross-user or cross-tenant authorization failures in 7**.
Its test is simple: log in as a second account and try to open the first account's records ([Axon Build](https://axonbuild.com/blog/how-to-tell-if-an-app-was-vibe-coded/)).
Run that test only on apps you own or are authorized to assess.
The likely mobile risk pattern combines the two findings: an Expo app with an AI-provider key in its bundle, talking to a Supabase or Firebase backend with no row-level security or security rules.
No published scan targets Rork, Vibecode, a0.dev or Bolt-Expo store apps specifically, so that pattern is an inference.

### Mobile tell strength at a glance

| Mobile tell | What to look for | Status | Strength |
|---|---|---|---|
| Expo default-template screens | "Welcome!" + waving hand; "Home"/"Explore" tabs; "Step 1: Try it"; "This app includes example code to help you get started." | Verified in Expo source (SDK 52/53) | **Strong** |
| Expo SDK 55+ default screens | "Welcome to Expo"; "Try editing" / "Dev tools" / "Fresh start"; "File-based routing" collapsibles | Verified in Expo source | **Strong** |
| Blank / tabs template text | "Open up App.tsx to start working on your app!"; "Tab One" / "Tab Two"; "Modal"; "Tap here if your app doesn't automatically update…" | Verified in Expo source | **Strong** |
| Default 404 | "Oops!" / "This screen does not exist." / "Go to home screen!" | Verified in Expo source | **Strong** |
| Default identity and config | `com.anonymous.*` bundle ID; name "HelloWorld"; `helloworld://` scheme; slug `expo-template-default` | Verified in Expo CLI and template source | **Strong** |
| Default icon and splash | Expo mark on blue `#208AEF` splash; `#E6F4FE` adaptive-icon background | Verified in template `app.json` | **Strong** |
| Test-only email senders | Mail from `onboarding@resend.dev`; Supabase default auth SMTP | Practitioner audit (Axon Build) | **Strong** for "unfinished" |
| Wrapped web build | Builder hosts, "Vite + React" title, browser-like scrolling and pinch zoom | Partly verified (hosts); behavior is heuristic | Strong (hosts) / weak (behavior) |
| Safe-area and keyboard bugs | Content under notch or Dynamic Island; keyboard hiding inputs | Documented RN traps; AI link from search summaries | **Moderate** |
| No tap feedback, missing empty states, inconsistent buttons | Dead-feeling controls; blank data screens | Practitioner guides | **Moderate** |
| Haptics on every tap | Buzz on all interactions | Single vendor opinion | Weak–moderate |
| Purple gradients, emoji icons, cards everywhere | Generic vibe-coded skin | Practitioner guides | **Weak** |
| Near-duplicate apps in saturated categories | Several look-alike apps from one new account | Targeted by Apple 4.3 | **Moderate** |
| AI-looking icon, emoji-laden description, simulator screenshots, generator privacy policy | Listing polish gaps | Unverified heuristics | **Heuristic only** |
| Hard-coded keys in bundle | API keys, Firebase config without rules | 71% of all iOS apps leak a secret (pre-boom baseline) | Weak for AI origin, **high for risk** |
| Expo, React Native, Ionicons/Lucide, Supabase, Firebase, RevenueCat | The stack itself | Used widely by professionals | **Not a tell** |
