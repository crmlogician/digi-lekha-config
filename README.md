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

## Christmas splash: kaagaz-v9 (live) and kaagaz-v8

`splash/kaagaz-v9.svg` (the one in use): kaagaz-v7 with the Christmas layer from
`splash/kaagaz-christmas-corner-splash.svg` (garland with baubles, MERRY CHRISTMAS tab, gold brackets round the
phone, Santa hat on the phone, snow, snowflakes), refined (hat and brackets arrive with the phone at ~2.3 s, not on
the open book; garland and tab below the status bar; the tab a little smaller, clear of the ₹ coin; more snow), plus
Santa's sleigh gliding in from the left at 0.4 s, once round the phone, out to the right by 7.4 s. Hidden motion
with Reduce Motion. `splash.durationMs` is 7800.

Made with:
```
python3 tools/refine-christmas-splash.py splash/kaagaz-christmas-corner-splash.svg /tmp/refined.svg
python3 tools/add-santa-to-splash.py /tmp/refined.svg effects/santa.svg splash/kaagaz-v9.svg
```
(the circle, size and timing are at the top of `add-santa-to-splash.py`). `splash/kaagaz-v8.svg` is the plain
kaagaz-v7 with only Santa added.

The splash has no dates: after Christmas, set `splash` back to `kaagaz-v7` / `splash/kaagaz.svg` / 3200.
App builds from before 25 Dec 2026 cut a splash at 5 s (Santa would stop part-way round).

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
| `tabs[].id` | `home`, `ledger`, `profile`, `reports` (no duplicates) | Tab skipped |
| `tabs[].icon` | `home`, `swap`, `person`, `stats` | Generic icon |
| number of tabs | 2–5 valid tabs | Default tabs |

## Splash images

- `splash/*.svg`: **animated** splashes (logo builds up, pixels fly out of the corner). Built by `python3 src/make_animated.py`; keep `durationMs` ≥ 1800 so the animation finishes.
- `splash/default.svg` is also built into the app (`src/features/splash/bundled-splash.svg` in digi-lekha). If you change it here, copy it there too so first-install users see the same splash.
- `splash/*.png`: static versions (portrait, 1170×2532). Any splash file: PNG, JPEG, WebP or SVG, max 3 MB.
- `src/*.svg`: their sources. Render with `rsvg-convert -w 1170 -h 2532 src/<name>.svg -o splash/<name>.png`.
- To switch splash: point `splash.image` at the new file **and** change `splash.id` (the app only downloads again when the id changes).
