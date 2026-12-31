# DigiLekha remote config

Display settings for the DigiLekha app: app icon choice, the downloaded splash and the bottom tabs.
The app fetches `app-config.json` in the background and applies it on the **next** launch.

**Public repo: never put secrets here.**

## Editing

1. Edit `app-config.json` and push to `feature/dev` (the app reads this branch for now; never push to `main` directly).
2. GitHub's raw cache can take ~5 minutes to serve the new file.
3. Open the app (refresh happens in the background), then close and reopen it to see the change.

## How the splash works

```
native launch screen  →  splash  →  app
(plain navy, in the app;    (animated; from this repo once
 can't change from here)     downloaded, else built into the app)
```

| Situation on the phone | Splash shown |
| --- | --- |
| First install / nothing downloaded yet | The app's **built-in** animated splash (same as `splash/default.svg`) |
| Splash from this repo downloaded | **This repo's** splash (`splash.image`) |
| `splash.enabled: false` | **No splash**: launch screen, then the app |

- `nativeSplash` only controls how long the plain launch screen stays (`enabled: false` = as short as possible). iOS / Android always show it briefly while the app starts.
- Changes apply on the **second** launch after GitHub serves the new file (launch 1 downloads, launch 2 shows). GitHub's raw cache can add ~5 minutes.

## How the app icon works

The app ships with three icons: `default` (navy), `dark` and `diwali`. New artwork needs an app release; this file only picks between them.

| `appIcon` in this file | Phone in light mode | Phone in dark mode |
| --- | --- | --- |
| `"active": "default"`, no schedule for today | **default** icon | **dark** icon |
| `"active": "diwali"` (or `"dark"`) | that icon | that icon |
| A `schedule` entry whose dates include today | that entry's icon (wins over `active`) | that entry's icon |

Example: Diwali icon for a week, then back to normal:

```json
"appIcon": {
  "active": "default",
  "schedule": [{ "value": "diwali", "from": "2027-10-25", "to": "2027-11-01" }]
}
```

- The icon changes on the **next launch** after the app has the new file (so usually the 2nd launch after a change here, like the splash).
- **iOS** changes it when the app opens: iOS shows its own short alert (one OK; Apple requires it), then the app shows the old icon → new icon. **Android** changes it when the app goes to the background; no alert, and the app shows old icon → new icon on the next launch.
- Light / dark follows the phone's appearance at that launch.

## Seasonal background effect

A light effect behind the app's main pages (Home, Ledger, Reports, You): never behind forms, entry pages or the lock screen. Built into the app: `snow` and `confetti`. Your own effects come from a picture in this repo (below), with no app release. Apps older than the feature ignore it.

```json
"backgroundEffect": {
  "active": "none",
  "schedule": [
    { "value": "snow", "from": "2026-12-20", "to": "2026-12-26" },
    { "value": "confetti", "from": "2026-12-31", "to": "2027-01-01", "pages": { "profile": "none" } }
  ]
}
```

- A `schedule` entry whose dates include today wins; otherwise `active` (`none` = no effect), on every main page.
- `pages` (optional): give a page its own effect or `none` there; the other pages get `value`.
- `colours`, `amount`, `speed` (optional, on an entry or next to `active`): how it looks. Without them, the effect's own colours at normal amount and speed. One effect can cover many occasions this way, e.g. Independence Day:

```json
{ "value": "confetti", "from": "2027-08-15", "to": "2027-08-15", "colours": ["#FF9933", "#FFFFFF", "#138808"], "amount": "heavy" }
```

  White hardly shows on the light theme: pair it with darker colours.
- Applies on the **second** launch after a change, like the splash. Off when the phone has Reduce Motion on; Developer tools can force or turn it off.

### Your own effects: a picture from this repo

Besides the built-in `snow` and `confetti`, `effects` defines effects made from a picture in this repo (`effects/*.svg` or `.png`). Add a picture, describe how it moves, then name it in `backgroundEffect` like a built-in one. **No app release needed**: new occasions are a picture and a few lines here.

```json
"effects": {
  "diya": {
    "image": "https://raw.githubusercontent.com/crmlogician/digi-lekha-config/refs/heads/feature/dev/effects/diya.svg",
    "direction": "up",
    "size": [18, 30],
    "count": 14,
    "spin": false,
    "sway": 24
  }
},
"backgroundEffect": {
  "schedule": [{ "value": "diya", "from": "2027-10-27", "to": "2027-11-02", "speed": "slow" }]
}
```

| Field | What it does | Allowed (default) |
| --- | --- | --- |
| name (the key, e.g. `diya`) | What `backgroundEffect` calls it | `a-z`, `0-9`, `-`, up to 24; not `snow`, `confetti` or `none`; at most 10 effects |
| `image` | The picture: square, transparent background, drawn to look right at 15–30 px | `https://` PNG, JPEG, WebP or SVG, max 300 KB |
| `direction` | `down`: falls from the top · `up`: rises from the bottom | `down` |
| `size` | Smallest and largest size on screen, px | 6–64 (`[14, 26]`) |
| `count` | How many at once (`amount` light / heavy makes it ½ / 1.8×) | 1–40 (16) |
| `spin` | Turns as it moves | `true` / `false` (`false`) |
| `sway` | Most it drifts sideways on the way, px | 0–120 (30) |

- `amount` and `speed` on the schedule entry work as for the built-in effects; `colours` don't apply to pictures.
- The app downloads the picture after each launch and keeps it on the phone (it works offline). **Editing the picture at the same address is enough**: phones pick it up on their next launches.
- To try a new effect today: add a schedule entry for today's date, wait ~5 minutes for GitHub, open the app twice. Testers can also pick it in Developer tools → Screen choices → Seasonal effect.

## Splash dates (`splash.schedule`)

A splash for an occasion, between two dates; outside them the normal `splash` shows:

```json
"splash": {
  "enabled": true, "id": "kaagaz-v7", "image": ".../splash/kaagaz.svg", "background": "#0B1F3A", "durationMs": 3200,
  "schedule": [
    { "from": "2026-12-20", "to": "2026-12-26", "id": "kaagaz-v9", "image": ".../splash/kaagaz-v9.svg" }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `from`, `to` | first and last day, `YYYY-MM-DD` (phone's local date) |
| `id`, `image` | that splash (a new `id` makes phones download it) |
| `background`, `durationMs` | optional; missing = the normal splash's |

A phone downloads the day's splash at launch and shows it from the next launch, so on the first day the first
launch still shows the normal one. After `to` it is never shown (the app's built-in kaagaz splash shows until the
normal one has downloaded again). Up to 20 entries; a bad one is left out with a warning. App builds from before
25 Dec 2026 ignore `schedule` and always show the normal splash.

## New Year splash: kaagaz-newyear (31 Dec – 1 Jan)

`splash/kaagaz-newyear.svg`: kaagaz-v7 with fireworks behind the book and phone (rockets rise with a trail and burst
into coloured sparks, in waves, some high around the year), a gold **2027** at the top popping in digit by digit
(0.3–1.3 s), and a greeting below the loading line from 2.5 s ("Happy New Year!" and "नव वर्ष की हार्दिक
शुभकामनाएँ"). Its schedule entry gives it 4.5 s so the greeting can be read. Motion stops with Reduce Motion.

Made with `python3 tools/new-year-splash.py splash/kaagaz.svg splash/kaagaz-newyear.svg`; the year, the greeting
and the fireworks (where, how big, colour, timing) are at the top of the script. For another year, change `YEAR`,
build it again, and give the schedule entry a new `id` (e.g. `kaagaz-newyear-2028`) and new dates.

## Christmas splash: kaagaz-v9

`splash/kaagaz-v9.svg` (the one in use): kaagaz-v7 with the Christmas layer from
`splash/kaagaz-christmas-corner-splash.svg` (garland with baubles, MERRY CHRISTMAS tab, gold brackets round the
phone, Santa hat on the phone, snow, snowflakes), refined: the garland grows in from left to right (the rope
draws across, each leaf and bauble pops in as it reaches them, 0.1–1.4 s); the MERRY CHRISTMAS tab then drops in,
hanging centred just below the garland's gold bauble; a Christmas tree grows behind the book and phone from the bottom up
(trunk, four tiers with tinsel and twinkling lights, then a star just under the banner, 1.3–2.75 s); the hat and brackets arrive with the phone (~2.3 s), not on the open book; the garland sits
below the status bar; more snow. Motion stops with Reduce Motion. `splash.durationMs` is 3200, as for kaagaz-v7.

Made with `python3 tools/refine-christmas-splash.py splash/kaagaz-christmas-corner-splash.svg splash/kaagaz-v9.svg`.
(`splash/kaagaz-v8.svg` is kaagaz-v7 with Santa's sleigh flying round the phone, 7.8 s, made by
`tools/add-santa-to-splash.py`; not in use.)

It runs on dates via `splash.schedule` (20–26 Dec 2026); the rest of the year `kaagaz-v7` shows.


## Festival notifications

A greeting on the phone at a date and time you choose. For two on one day, add two entries with the same date,
different times and their own text.

```json
"festivalNotifications": [
  { "event": "Diwali 2027", "date": "2027-10-29", "time": "09:00", "title": "🪔 Happy Diwali!", "body": "May your home be full of light today." },
  { "event": "Diwali 2027", "date": "2027-10-29", "time": "19:00", "title": "✨ शुभ दीपावली", "body": "The diyas are lit. Wishing you joy and prosperity." }
]
```

| Field | Meaning | Allowed |
| --- | --- | --- |
| `date`, `time` | when it shows, in the **phone's own** local time | `YYYY-MM-DD`, `HH:MM` (24 hours, `09:00` not `9:00`) |
| `title` | first line; an emoji at the start looks good | 1–60 characters |
| `body` | the text under it | 1–180 characters |
| `image` | optional picture at the right (iPhone only), large when the notification is held down | `https://` address of a `.png` or `.jpg`, square, up to 500 KB |
| `countdown` | optional countdown to it (iPhone only), e.g. `{ "style": "card", "title": "New Year in" }` | `style`: `card` or `notifications`; `title`: 1–30 characters |
| `event` | a note for you; the app doesn't use it | anything |

- **Post it a few days early.** Each phone sets the notification itself when DigiLekha is opened (or comes back after
  6 hours) with internet; after that it shows on time, even with the app closed and offline. A phone where the app
  isn't opened between your change and the time doesn't get it.
- One launch is enough (unlike the splash). Allow ~5 minutes for GitHub's cache.
- Changing or removing an entry reaches a phone the same way: when the app is next opened. Once shown, it can't be
  taken back.
- Only people who allowed notifications get them, and anyone can turn off **Festivals** in Manage notifications.
- Up to 60 entries; a bad one, or a second one at the same minute, is left out. One whose time has passed is never
  shown late. Check: Developer tools → config card → *Festival notifications ahead*, and *Send the next festival
  notification*.
- Pictures are in `notifications/` (`.png` used, `.svg` its source: `rsvg-convert -w 600 -h 600 x.svg -o x.png`).
  A phone downloads one once: for a changed picture use a **new file name**. If it can't be downloaded, the greeting
  shows without it. Android and app builds from before 31 Dec 2026 show the text only.
- `countdown`, `card`: a card on the lock screen that counts down, then shows the greeting's title with 🎉🥳🎊. It starts
  when DigiLekha is opened in the **last 8 hours** before the time, and iOS asks to allow it the first time (iOS 16.2
  and later). `notifications`: ten silent ones, 10 … 1, in the last ten seconds; best with the phone locked.
- App builds from before this feature ignore the list.

## App update (`appUpdate`)

Asks people with an older app to update, as the app opens (after the splash). They can choose **Later** until the end
date; after it the app can't be used without updating. Without `appUpdate` nothing is asked.

```json
"appUpdate": {
  "ios": {
    "version": "1.1",
    "url": "https://apps.apple.com/app/id0000000000",
    "updateBy": "2027-01-15",
    "message": "Refunds can be edited, and trips can be pinned to Home."
  },
  "android": {
    "version": "1.1",
    "url": "https://play.google.com/store/apps/details?id=com.crmlogician.digilekha",
    "updateBy": "2027-01-15"
  }
}
```

| Field | Meaning | If missing or wrong |
| --- | --- | --- |
| `ios`, `android` | each platform on its own; leave one out to not ask there | not asked there |
| `version` | the new version, in quotes, as in the store: apps with an older one are asked | not asked |
| `url` | the store page the button opens: `https://`, or `itms-apps://`, `market://`, `altstore://` | not asked |
| `updateBy` | **end date**, `YYYY-MM-DD`: the last day the older app works (the phone's date). Required from the next day | never required |
| `message` | what's new, 1–200 characters | "A new version of DigiLekha is ready." |
| `build` | optional whole number: also ask apps of the same `version` with a lower build number | a wrong one: not asked |

- **Only add it once that version can be downloaded by everyone.** After `updateBy`, people who can't get it are locked
  out of the app. To let them in again, move `updateBy` later or take the entry out: their app picks it up the next
  time it opens with internet.
- The card shows from the second launch after a change (or when the app comes back); a required one as soon as it is
  downloaded. Later closes it for that day.
- Only app builds with this feature (from 31 Dec 2026) can be asked; older ones ignore it.
- Check: Developer tools → config card → *App update*, *Preview update* and *Preview required*.

## Splash overlay (e.g. Santa)

A picture flies over the splash: in from the left, once round the logo, out to the right, before the splash fades.
It uses a picture from `effects` (only `image` is needed, e.g. `effects.santa` → `effects/santa.svg`).

```json
"splashOverlay": {
  "active": "none",
  "schedule": [{ "value": "santa", "from": "2026-12-20", "to": "2026-12-26" }]
}
```

| Field | Meaning |
| --- | --- |
| `value` / `active` | `"none"` or a key of `effects` |
| `around` | optional `[x, y]` loop centre in % of the screen (10–90; default `[50, 42]`, the logo) |
| `radius` | optional loop radius, % of screen width (10–45; default 26) |
| `size` | optional picture width, % of screen width (15–60; default 34) |

These can go on a schedule entry or at the top level. The picture faces right (the app mirrors it going left).
The phone needs one launch to download the change and the picture; it shows from the next launch. Off with Reduce Motion.

## Rules the app enforces

| Field | Allowed | If invalid |
| --- | --- | --- |
| `version` | `1` | Whole file ignored |
| `appIcon.active`, `schedule[].value` | `default`, `diwali`, `dark` | Keeps the current icon / entry dropped |
| `schedule[].from` / `to` | `YYYY-MM-DD`, `from <= to`, inclusive | Entry dropped |
| `splash.enabled` | `true` / `false`; `false` = **no splash at all** (not even the app's built-in one) | Treated as `true` |
| `splash.id` | Any text; change it to make the app download the image again | Keeps the current splash |
| `splash.image` | `https://` URL to a PNG, JPEG, WebP or SVG (e.g. a raw URL to `splash/*.svg` in this repo) | Keeps the current splash |
| `splash.background` | Hex colour, e.g. `#0B1F3A` (shown around the image) | Keeps the current colour |
| `splash.durationMs` | 500–10000 (5000 in app builds before 25 Dec 2026) | Clamped |
| `nativeSplash.enabled` | `true` / `false`; `false` = hide the native launch screen as soon as the splash (or app) is ready | Treated as `true` |
| `nativeSplash.durationMs` | 0–3000: minimum time the native launch screen stays up after the app starts (only when `enabled` is `true`); the splash appears after it | Clamped |
| `backgroundEffect.active`, `schedule[].value` | `snow`, `confetti`, `none` | Keeps the current one / entry dropped |
| `backgroundEffect` `colours` | 1–6 hex colours | Bad ones dropped; extra ones ignored |
| `backgroundEffect` `amount` / `speed` | `light`, `normal`, `heavy` / `slow`, `normal`, `fast` | Normal |
| `effects.<name>` | See *Your own effects* above | Effect dropped (bad name, no https picture); numbers clamped |
| `backgroundEffect.schedule[].pages` | keys `home`, `ledger`, `reports`, `profile` → `snow`, `confetti`, `none` | That page dropped |
| `festivalNotifications[]` | See *Festival notifications* above | Entry dropped |
| `appUpdate.ios` / `.android` | See *App update* above | Not asked, or never required |
| `tabs[].id` | `home`, `ledger`, `profile`, `reports` (no duplicates) | Tab skipped |
| `tabs[].icon` | `home`, `swap`, `person`, `stats` | Generic icon |
| number of tabs | 2–5 valid tabs | Default tabs |

## Splash images

- `splash/*.svg`: **animated** splashes (logo builds up, pixels fly out of the corner). Built by `python3 src/make_animated.py`; keep `durationMs` ≥ 1800 so the animation finishes.
- `splash/default.svg` is also built into the app (`src/features/splash/bundled-splash.svg` in digi-lekha). If you change it here, copy it there too so first-install users see the same splash.
- `splash/*.png`: static versions (portrait, 1170×2532). Any splash file: PNG, JPEG, WebP or SVG, max 3 MB.
- `src/*.svg`: their sources. Render with `rsvg-convert -w 1170 -h 2532 src/<name>.svg -o splash/<name>.png`.
- To switch splash: point `splash.image` at the new file **and** change `splash.id` (the app only downloads again when the id changes).
