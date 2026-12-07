<div align="center">

# Drawable

**Interactive 1–4 Player Classroom Art & Coloring Studio for Android Smart-Boards and Tablets**

[![Platform](https://img.shields.io/badge/Platform-Android%207.0%2B%20(API%2024)-3DDC84?style=for-the-badge&logo=android&logoColor=white)](https://developer.android.com)
[![Kotlin](https://img.shields.io/badge/Kotlin-Jetpack%20Compose-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white)](https://kotlinlang.org)
[![Material 3](https://img.shields.io/badge/Design-Material%203-2563EB?style=for-the-badge&logo=materialdesign&logoColor=white)](https://m3.material.io)
[![Bundles](https://img.shields.io/badge/Drawing%20Bundles-11%20Packs%20%7C%20850%20Pages-F97316?style=for-the-badge)](bundles/catalog.json)
[![Latest Release](https://img.shields.io/github/v/release/andysavegames/Kids-Fun-game?style=for-the-badge&label=Download%20APK&color=10B981)](https://github.com/andysavegames/Kids-Fun-game/releases/latest)

[Screenshots](#screenshots) · [7 Art Games](#7-classroom-art-games) · [Drawing Bundles](#prebuilt-drawing-bundles-11-packs) · [Clip Art Search](#google-images--pinterest-clip-art-search) · [Architecture](#tech-stack--project-structure) · [Build & Release](#building-locally)

</div>

---

## Overview

**Drawable** is a classroom-first Android creative studio built with **Kotlin** and **Jetpack Compose** for interactive flat-panel smart-boards, tablets, and student devices. Designed for **Classes 1–5**, it supports both **Single Player** exploration and **2-to-4 Player Simultaneous Vertical Split-Screen** sessions—so up to four students can color, draw, trace, and compete side-by-side on the same display without waiting turns.

With **11 themed drawing bundles (850 drawings)**, built-in **Google Images & Pinterest B&W clip art search** with interactive cropping, a **configurable classroom countdown timer**, **student name tracking**, and **one-tap GitHub APK updates**, teachers have everything needed for engaging digital art periods—online or completely offline.

---

## Screenshots

<div align="center">
  <img src="docs/screenshots/02_multiplayer_fill.jpg" alt="4-Player Split-Screen Fill the Color Stage" width="96%" />
  <br />
  <sub><b>4-Player Vertical Split-Screen Stage</b> — Simultaneous multi-touch flood-fill coloring with per-player Zoom (+/-), Pan, Undo/Redo, live progress bars, crayon trays, and shared classroom countdown timer.</sub>
</div>

<br />

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/01_home_games.jpg" alt="Home Screen and 7 Classroom Art Games" width="100%" />
      <br />
      <sub><b>7 Art Games Hub</b> — Switch effortlessly between Single Player and 2–4 Player Smart-Board modes.</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/03_packages_bundles.jpg" alt="Drawing Packages and Prebuilt Bundles" width="100%" />
      <br />
      <sub><b>Packages &amp; GitHub Bundles</b> — Browse live previews, download 11 themed packs, or remove installed bundles cleanly.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/04_clipart_search.jpg" alt="Google Images and Pinterest Clip Art Search" width="100%" />
      <br />
      <sub><b>Google Images &amp; Pinterest Search</b> — Auto-filtered B&amp;W line art with long-press Direct Import &amp; interactive Cropper.</sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/05_classroom_games.jpg" alt="Color by Number and Connect the Dots" width="100%" />
      <br />
      <sub><b>Color by Number &amp; Connect the Dots</b> — Class 1–2 / Class 3–5 difficulty toggle and 15-second Peek reference mode.</sub>
    </td>
  </tr>
</table>

---

## 7 Classroom Art Games

Every game works seamlessly in **Single Player (1P)** and **2–4 Player Vertical Split-Screen**:

| Game Mode | Description | Smart-Board Highlights |
| :--- | :--- | :--- |
| **1. Fill the Color** | Precision tap-to-fill coloring book powered by fast native flood-fill line-art segmentation. | Zoom `+`/`-`, dedicated Pan tool, Undo/Redo, 80% automatic background-fill unlock, works with Starters, Packages, Search, & Imports. |
| **2. Color by Number** | Match numbered regions on the drawing to their matching color swatches. | Teacher difficulty toggle (**Class 1–2** vs **Class 3–5**); works with built-in art and installed bundle drawings. |
| **3. Symmetry Draw** | Mirror-axis freehand drawing where strokes reflect live across the center line. | Adjustable brush sizes, vivid palette, Undo/Redo, and instant canvas reset. |
| **4. Connect the Dots** | Tap numbered dots in sequence to reveal and color hidden illustrations. | **Class 1–2** (fewer dots) and **Class 3–5** (higher dot sequences) difficulty toggle. |
| **5. Speed Color Challenge** | Race against the clock to recreate a colorful reference picture accurately. | Choice of **15-Second Memory Peek** or **Always Visible** reference preview + timer leaderboard. |
| **6. Trace Shapes** | Guided dotted-outline tracing to practice motor control and geometry. | Multi-color tracing ink with bundle drawing support and instant replay. |
| **7. Sticker Collage** | Build imaginative scenes with draggable classroom stickers and colorful backgrounds. | Multi-touch friendly sticker placement for collaborative storytelling. |

---

## Classroom & Smart-Board Highlights

- **True 1–4 Player Multi-Touch Split-Screen** — Independent canvas state, palettes, zoom, pan, and Undo/Redo history per student pane.
- **Smart Background Unlock (80% Rule)** — Keeps accidental taps on the outer background locked until a student colors 80% of the subject, then unlocks the background for a polished final touch.
- **Configurable Classroom Countdown Timer** — Set default session duration in Settings (default 1 minute) with optional multiplayer auto-start and automatic highest-progress winner summary when time expires.
- **Student Gallery with Name Tracking** — Save completed drawings directly to the local Room gallery tagged with student names.
- **Material 3 Theme Modes** — Choose **Light** (warm sketchbook default), **Dark**, or **System** theme from Settings.
- **One-Tap Self-Updater** — Checks [`version.json`](version.json) against GitHub Releases and downloads/installs newer APKs right from Settings (supports `REQUEST_INSTALL_PACKAGES`).

---

## Prebuilt Drawing Bundles (11 Packs)

Drawable ships with an extensible GitHub-backed catalog ([`bundles/catalog.json`](bundles/catalog.json)) plus compact offline vector fallbacks so teachers can install any pack even without Wi-Fi. Every drawing is compatible across **Fill the Color**, **Color by Number**, **Speed Color Challenge**, and **Trace Shapes**.

<div align="center">
  <table>
    <tr>
      <td align="center"><img src="bundles/bundle-1/images/b1_001.png" width="110" alt="Bundle 1 Sample" /><br /><sub>Bundle 1</sub></td>
      <td align="center"><img src="bundles/bundle-2/images/b2_001.png" width="110" alt="Bundle 2 Sample" /><br /><sub>Bundle 2</sub></td>
      <td align="center"><img src="bundles/bundle-4/images/b4_001.png" width="110" alt="Bundle 4 Sample" /><br /><sub>Bundle 4</sub></td>
      <td align="center"><img src="bundles/bundle-5/images/b5_001.png" width="110" alt="Bundle 5 Sample" /><br /><sub>Bundle 5</sub></td>
      <td align="center"><img src="bundles/bundle-7/images/b7_001.png" width="110" alt="Bundle 7 Sample" /><br /><sub>Bundle 7</sub></td>
    </tr>
  </table>
</div>

| # | Bundle Title | Drawings | Themes | Asset Status | Folder |
| :-: | :--- | :-: | :--- | :---: | :--- |
| **1** | **Color Fill Bundle 1** | 100 | Animals, Dinosaurs, Vehicles, Space, Ocean, Nature, Castles, Food, Robots, Sports | Ready PNGs + Offline | [`bundles/bundle-1`](bundles/bundle-1/manifest.json) |
| **2** | **Festivals & Holidays** | 50 | Diwali, Christmas, Birthday, Spring & Easter, Halloween | Ready PNGs + Offline | [`bundles/bundle-2`](bundles/bundle-2/manifest.json) |
| **3** | **ABC & 123 Learning** | 50 | Alphabet A–Z, Numbers 0–9, Shape Buddies, Classroom Objects | Ready PNGs + Offline | [`bundles/bundle-3`](bundles/bundle-3/manifest.json) |
| **4** | **Fairy Tales & Fantasy** | 50 | Unicorns, Dragons & Knights, Mermaids, Fairies, Royal Castles | Ready PNGs + Offline | [`bundles/bundle-4`](bundles/bundle-4/manifest.json) |
| **5** | **Animals & Farm Friends** | 50 | Farmyard, Pets, Jungle & Safari, Arctic & Forest, Garden Bugs | Ready PNGs + Offline | [`bundles/bundle-5`](bundles/bundle-5/manifest.json) |
| **6** | **World, Vehicles & Jobs** | 50 | Landmarks, Rescue Vehicles, Air & Sea, Community Helpers, World Houses | Ready PNGs + Offline | [`bundles/bundle-6`](bundles/bundle-6/manifest.json) |
| **7** | **Underwater & Marine Adventures** | 100 | Coral Reef Fish, Whales, Turtles, Sharks, Crabs, Jellyfish, Submarines, Polar Sea | Placeholders + Offline | [`bundles/bundle-7`](bundles/bundle-7/README.md) |
| **8** | **Outer Space & Sci-Fi Explorers** | 100 | Rockets, Planets, Astronauts, Friendly Aliens, UFOs, Rovers, Robots, Moon Bases | Placeholders + Offline | [`bundles/bundle-8`](bundles/bundle-8/README.md) |
| **9** | **Yummy Food, Baking & Kitchen** | 100 | Fruits, Veggies, Cupcakes, Ice Cream, Breakfast, Pizza, World Snacks, Picnic | Placeholders + Offline | [`bundles/bundle-9`](bundles/bundle-9/README.md) |
| **10** | **Mandalas, Patterns & Nature Art** | 100 | Flower & Star Mandalas, Geometric Tiles, Butterfly Symmetry, Rangoli, Stained Glass | Placeholders + Offline | [`bundles/bundle-10`](bundles/bundle-10/README.md) |
| **11** | **Superheroes, Sports & Music Stars** | 100 | Kid Heroes, Shields, Cricket & Football, Basketball, Skating, Guitars, Drums, Trophies | Placeholders + Offline | [`bundles/bundle-11`](bundles/bundle-11/README.md) |

> **Adding or updating artwork:** Drop `600×800` black-and-white closed-outline PNGs (`#111111` strokes `>= 8px` on `#FFFFFF` white background) into `bundles/bundle-N/images/bN_XXX.png` and push to `main`. The app fetches updated catalogs automatically from GitHub Raw!

---

## Google Images & Pinterest Clip Art Search

Teachers can expand any lesson in seconds inside the **Search Image** tab—with **zero API keys required**:

1. **Google Images (SafeSearch B&W Line Art)** — Automatically enriches searches with black-and-white coloring page / clip art keywords and SafeSearch line-art filters.
2. **Pinterest Clip Art (Zero Login Wall)** — Searches Pinterest's massive kids coloring sheet catalog via `site:pinterest.com` without login popups.
3. **Pinterest Web** — Browse Pinterest Pins directly inside the embedded viewer.
4. **Long-Press Import & Interactive Cropper** — Press & hold any preview image (or tap **Import Preview Image**) to **Direct Import** or **Crop & Import** straight into the active game.
5. **Strict HD Quality Gate** — Automatically filters out tiny thumbnails, blurry scans, and full-color photographs.

---

## Tech Stack & Project Structure

- **Language & UI:** Kotlin, Jetpack Compose, Material Design 3
- **Architecture:** MVVM + Unidirectional StateFlow (`ViewModel` + `collectAsStateWithLifecycle`)
- **Local Storage:** Room Database (templates, installed bundles, student artworks) & Jetpack DataStore (classroom settings)
- **Networking & Imaging:** OkHttp, Coil Compose, Android Canvas & native scanline flood-fill + line-art segmentation engine
- **CI/CD:** GitHub Actions automated APK builds & Release publishing ([`.github/workflows/release-apk.yml`](.github/workflows/release-apk.yml))

```text
Kids-Fun-game/
├── .github/workflows/
│   └── release-apk.yml                # Automated v1.x APK build, GitHub Release & version.json sync
├── app/src/main/
│   ├── assets/                        # Compact offline vector recipes (bundle_1..11_recipes.json)
│   └── java/com/example/
│       ├── audio/                     # Sound effects & classroom timer chimes
│       ├── bundles/                   # GitHubBundleManager, BundleOneDrawingEngine, CrossGameAdapter
│       ├── data/                      # Room DB, DAOs, entities & starter templates
│       ├── engine/                    # FloodFillEngine & LineArtProcessor (80% BG unlock)
│       ├── game/                      # 7 classroom art game engines & boards
│       ├── multiplayer/               # DrawableGameContract & 1–4P Vertical Split-Screen Stage
│       ├── search/                    # Google Images & Pinterest clip art query enrichment + HD gate
│       ├── settings/                  # DataStore theme, timer, difficulty & audio preferences
│       ├── ui/                        # Material 3 theme, screens, cropper & reusable components
│       ├── update/                    # GitHub Releases self-updater client
│       └── viewmodel/                 # Main app & session ViewModels
├── bundles/
│   ├── catalog.json                   # Master bundle catalog (v3, Bundles 1–11)
│   └── bundle-1/ .. bundle-11/        # Manifests, contributor checklists & 600×800 line-art PNGs
├── docs/screenshots/                  # Repository showcase screenshots
├── tools/                             # Python + ImageMagick bundle & placeholder generators
└── version.json                       # Latest APK release metadata for in-app updates
```

---

## Building Locally

### Prerequisites
- **Android Studio** (Ladybug or newer) or **JDK 17** + Android SDK (API 36)
- **Gradle** (or `./gradlew`)

### Build & Install
```bash
# Clone the repository
git clone https://github.com/andysavegames/Kids-Fun-game.git
cd Kids-Fun-game

# Build debug APK
./gradlew :app:assembleDebug

# Run local JVM / Robolectric unit tests
./gradlew :app:testDebugUnitTest
```

### Automated Releases (GitHub Actions)
Every push to `main` (excluding `README.md` and `version.json`) triggers **Build and Release Drawable v1.x APK**, which:
1. Increments `versionCode` and `versionName` (`1.0.<run_number>`).
2. Builds a signed release APK (when `KEYSTORE_BASE64`, `STORE_PASSWORD`, and `KEY_PASSWORD` secrets are configured) or debug APK fallback.
3. Publishes a tagged GitHub Release with `Drawable-v1.0.x.apk`.
4. Commits the updated [`version.json`](version.json) so installed devices receive the in-app update prompt immediately.

---

<div align="center">
  <sub>Built for classrooms, teachers, and creative kids everywhere.</sub>
</div>
