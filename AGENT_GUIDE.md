# Agent Guide — Finalized Presentation Designs Slide Library

This guide explains how an AI agent (or human team member) should search, visually inspect, select, and reuse slides from this package.

---

## Start here

`python find_slides.py risk matrix --items 4 --background light --json` returns matching slides with file and preview paths. The same data is in `catalog/slides.jsonl`, one slide per line.

- `items` is an estimate of how many points, steps or options the slide holds. It was right on 19 of 20 slides checked by eye. `null` means unknown, not zero.
- `generic_title: true` means the title is a placeholder such as "Title here". Use `keywords` and the preview instead. 2,326 slides are like this.
- `preview_blank: true` (24 slides) means the preview shows nothing, for example white icons on white. Open the slide itself.
- `aspect` is `4:3` for 75 slides. They need resizing in a widescreen deck.
- `credit_required` names a source to credit. Read LICENSING.md before sharing slide files.

---

## 1. Package Overview

- **Total slides:** **8,974 unique, standalone, editable `.pptx` slides** (2.47 GB)
- **Thumbnails:** **8,974 matching `640×360` PNG previews** in `_Thumbnails\` (210.5 MB)
- **Searchable visual gallery & JSON index:** `_CATALOG.html` (2.32 MB, offline, single file — embeds metadata for all 8,974 slides in `const ITEMS = [...]`)
- **Folder structure:** Strictly **single-level** (**24 category folders** + `_Thumbnails\`; previews mirror the same 24 folders)
- **Rich slide features:**
  - **508 slides** with native editable Excel-backed charts (`.xlsx` embeddings preserved)
  - **128 slides** with native PowerPoint tables *(plus ~77 vector/shape-based tables from `Table Infographics`)*
  - **3,539 slides** with on-slide animations *(the table below also counts slide transitions)*
  - **119 slides** with SmartArt / diagrams
- **Fidelity:** Each `.pptx` preserves its original slide master/theme colors, fonts, icons, vector shapes, native Excel chart workbooks, and animations. Vendor promo/ad slides and exact/color-variant duplicates have already been stripped.
- **Included sources:** Original template library (8,894 slides) + **80 modern infographic slides from PresentationGO** (filenames containing `__PGO_`).

---

## 2. Directory Layout & Naming Conventions

```text
presentation-templates/
├── 01_Covers_and_Title_Slides/          ... through 24_Contact_and_Thank_You/
├── _Thumbnails/                         640x360 PNG previews, one subfolder per category
├── _CATALOG.html                        Offline gallery UI + full JSON metadata index
└── AGENT_GUIDE.md                       This file
```

### Filename Pattern
- **Slide file:** `{Folder}/{TitleSlug}__{SourceDeckSlug}_S{NNN}.pptx`
  - Example: `14_SWOT_and_Strategy_Frameworks/Strengths__SWOT_Infographics_S001.pptx`
  - Note: If two slides share the same slug in a folder, `_2`, `_3`, etc. is appended.
- **Matching thumbnail:** `_Thumbnails/{Folder}/{SlideFileStem}.png`
  - Example: `_Thumbnails/14_SWOT_and_Strategy_Frameworks/Strengths__SWOT_Infographics_S001.png`

---

## 3. Complete 24-Folder Taxonomy

| Folder | Slides | Size | Charts | Tables | Animated | SmartArt | Best Used For |
|---|---:|---:|---:|---:|---:|---:|---|
| `01_Covers_and_Title_Slides` | 51 | 4.5 MB | 0 | 0 | 45 | 0 | Opening deck covers, title slides |
| `02_Agenda_and_Section_Dividers` | 93 | 20.2 MB | 0 | 0 | 62 | 0 | Agenda, TOC, chapter/section breaks, welcome notes |
| `03_About_Mission_and_Vision` | 92 | 22.3 MB | 0 | 0 | 79 | 0 | About Us, Who We Are, Mission/Vision/Values |
| `04_Team_and_Leadership` | 310 | 73.1 MB | 0 | 0 | 143 | 0 | Team intros, executive bios, org/collaboration |
| `05_Services_Portfolio_and_Reviews` | 347 | 107.9 MB | 0 | 0 | 287 | 0 | Services, features, solutions, case studies, portfolios, quotes, testimonials |
| `06_Marketing_and_Market_Analysis` | 210 | 40.5 MB | 0 | 0 | 110 | 0 | Market sizing, audience, personas, competitors, campaigns |
| `07_Charts_Bar_Line_and_Area` | 295 | 28.9 MB | 295 | 0 | 253 | 0 | Native editable bar, column, 3D bar, line, area, combo charts |
| `08_Charts_Pie_and_Specialty` | 162 | 15.5 MB | 162 | 0 | 139 | 0 | Native pie, doughnut, of-pie, radar, scatter, bubble, surface charts |
| `09_Dashboards_and_KPIs` | 72 | 7.1 MB | 28 | 2 | 12 | 1 | Multi-chart KPI dashboards, gauges, battery/progress meters, scorecards *(+30 PresentationGO)* |
| `10_Tables_and_Pricing` | 203 | 29.8 MB | 1 | 123 | 119 | 0 | Comparison matrices, data tables, pricing tiers |
| `11_Timelines_and_Roadmaps` | 490 | 103.7 MB | 0 | 0 | 261 | 2 | Chronologies, company history, product roadmaps, milestones, quarters |
| `12_Processes_Cycles_and_Workflows` | 635 | 51.8 MB | 0 | 0 | 316 | 23 | Step-by-step processes, cycles, loops, gears, project workflows *(+5 PresentationGO)* |
| `13_Calendars_and_Schedules` | 109 | 9.0 MB | 0 | 0 | 7 | 0 | Weekly/monthly calendars and schedules |
| `14_SWOT_and_Strategy_Frameworks` | 191 | 21.4 MB | 0 | 1 | 88 | 1 | SWOT, 2×2 matrices, pyramids, funnels, risk matrices, strategic planning *(+45 PresentationGO)* |
| `15_Mindmaps_Diagrams_and_Arrows` | 631 | 85.3 MB | 0 | 0 | 285 | 92 | Mindmaps, brain/bulb ideation, Venn, fishbone, iceberg, tree, puzzle, arrows, SmartArt |
| `16_Infographics_Multi_Option` | 727 | 99.1 MB | 0 | 0 | 401 | 0 | Multi-option cards, comparisons, numbered lists, general infographics |
| `17_Minimal_and_Clean_Layouts` | 614 | 146.6 MB | 0 | 0 | 406 | 0 | Clean, low-clutter minimal layouts |
| `18_General_Content_Layouts` | 1,362 | 210.4 MB | 0 | 0 | 1,091 | 0 | Versatile corporate text/shape layouts *(inspect thumbnails to pick visual shape)* |
| `19_Photo_and_Image_Layouts` | 286 | 56.8 MB | 0 | 0 | 116 | 0 | Image-placeholder and photo-driven layouts |
| `20_Dark_3D_and_Creative_Styles` | 337 | 80.1 MB | 0 | 0 | 80 | 0 | Dark-background, 3D, watercolor, abstract, banner, alphabet styles |
| `21_Industry_and_Topic_Slides` | 927 | 144.6 MB | 0 | 0 | 161 | 0 | Domain-themed graphics (healthcare, cyber security, VR, ecology, real estate, construction, retail, education, food, seasonal) |
| `22_Device_Mockups` | 512 | 1,099.1 MB | 6 | 0 | 171 | 0 | Phone, tablet, laptop, desktop mockups *(heavy files — load selectively)* |
| `23_Icons_Maps_and_Animations` | 279 | 57.4 MB | 16 | 2 | 116 | 0 | Editable icon packs, world/region maps, parallax & motion effects |
| `24_Contact_and_Thank_You` | 39 | 9.3 MB | 0 | 0 | 29 | 0 | Closing, Q&A, "THE END", contact details |
| **Total** | **8,974** | **2.47 GB** | **508** | **128** | **4,777** | **119** | |

### Native Chart Types Available (Occurrences Across 508 Chart Slides)
`doughnut` (263), `bar` (241), `pie` (82), `bar3D` (76), `line` (55), `pie3D` (19), `area` (19), `bar+line` (19), `radar` (12), `stock` (11), `area3D` (11), `ofPie` (10), `scatter` (7), `bubble` (6), `chart` (4), `bar+stock` (4), `surface` (3), `line3D` (3), `bar+area` (2), `line+area` (2).

---

## 4. Machine-Readable Metadata Schema (Inside `_CATALOG.html`)

`_CATALOG.html` contains one line starting with `const ITEMS = [` holding a JSON array of all 8,974 slides:

| Key | Type | Meaning |
|---|---|---|
| `f` | string | Category folder name (e.g., `"07_Charts_Bar_Line_and_Area"`) |
| `n` | string | Slide filename (e.g., `"EDITABLE_COLUMN_INFOGRAPHIC__Excel_data_charts_S001.pptx"`) |
| `th` | string | Thumbnail path inside `_Thumbnails/` |
| `t` | string | Extracted slide title / heading |
| `d` | string | Original source deck name (useful for picking matching-style slides!) |
| `s` | int | Original 1-based slide number in source deck |
| `kb` | number | File size in KB |
| `c` | int | Number of native charts on the slide |
| `ct` | string | Comma-separated chart types (e.g., `"bar,line"`, `"doughnut"`) |
| `tb` | int | Number of native tables (`1+` if `<a:tbl>` present) |
| `dg` | int | `1` if SmartArt / diagram present, else `0` |
| `an` | int | `1` if on-slide animations present, else `0` |
| `it` | int | Estimated number of items on the slide, `0` if unknown |
| `b` | string | Background: `light`, `mid` or `dark` |
| `k` | string | Extra search words: slide text, colours, aspect ratio |

### Quick Search Snippets

**Python:**
```python
import json, pathlib, re

root = pathlib.Path(".")
html = (root / "_CATALOG.html").read_text(encoding="utf-8")
items = json.loads(re.search(r"^const ITEMS = (\[.*\]);$", html, re.M).group(1))

# Example: find compact bar/line chart slides
hits = [
    i for i in items
    if i["c"] > 0 and ("bar" in i["ct"] or "line" in i["ct"]) and i["kb"] < 200
]
for h in hits[:10]:
    print(f'{h["f"]}/{h["n"]}  |  thumb: _Thumbnails/{h["th"]}  |  {h["ct"]}  |  {h["t"]}')
```

**PowerShell:**
```powershell
$root = "."
$line = Get-Content "$root\_CATALOG.html" -Encoding UTF8 | Where-Object { $_ -like 'const ITEMS = *' } | Select-Object -First 1
$items = ($line -replace '^const ITEMS = ','').TrimEnd(';') | ConvertFrom-Json

# Example: find animated SWOT or strategy slides
$items | Where-Object { $_.f -eq '14_SWOT_and_Strategy_Frameworks' -and $_.an -eq 1 } |
  Select-Object -First 10 t, d, n, th | Format-Table -AutoSize
```

---

## 5. Recommended Agent Workflow

1. **Run `python find_slides.py <words> --json`, or read `catalog/slides.jsonl`** (never recursively scan all 8,974 `.pptx` files blindly — it's slow and ignores metadata).
2. **Prefer slides from the same source deck (`d`)** when assembling a multi-slide presentation so typography, spacing, and visual style naturally match.
3. **Visually inspect candidate thumbnails (`_Thumbnails/{th}`) before selecting.**
   - Many template slides use generic headings (`"INFOGRAPHICS"`, `"TITLE HERE"`, `"YOUR TITLE HERE"`) or placeholder text, so the PNG thumbnail is the fastest, most reliable way to verify exact layout, visual hierarchy, color palette, and light vs. dark background.
4. **Always copy before editing.**
   - Treat this repository as a **read-only library**. Copy selected `.pptx` files into your working directory before modifying text, replacing placeholder images, or merging into a target deck.
5. **Re-theme & clean placeholders:**
   - Replace all `Lorem ipsum` / `"Title Here"` / `"dummy text"` / `"John Doe"` placeholders and align fonts/colors to the user's brand palette when combining slides from different source decks.
   - For chart slides (`c > 0`), update the **embedded Excel data workbook** inside `ppt/embeddings/` (or via PowerPoint COM / `python-pptx` `chart.replace_data()`) rather than editing chart labels as plain text.

---

## 6. Typical Deck Assembly Map

| Deck Section | Primary Folder(s) |
|---|---|
| Cover / Title | `01_Covers_and_Title_Slides` |
| Agenda / Section Breaks | `02_Agenda_and_Section_Dividers` |
| Company Overview / Mission | `03_About_Mission_and_Vision` |
| Problem / Opportunity / Strategy | `14_SWOT_and_Strategy_Frameworks`, `15_Mindmaps_Diagrams_and_Arrows` |
| Market & Audience | `06_Marketing_and_Market_Analysis`, `23_Icons_Maps_and_Animations` (maps) |
| Product / Solution / Services | `05_Services_Portfolio_and_Reviews`, `22_Device_Mockups` |
| Data, Metrics & Financials | `07_Charts_Bar_Line_and_Area`, `08_Charts_Pie_and_Specialty`, `09_Dashboards_and_KPIs` |
| Process / Architecture / Plan | `12_Processes_Cycles_and_Workflows`, `11_Timelines_and_Roadmaps`, `13_Calendars_and_Schedules` |
| Pricing / Feature Matrix | `10_Tables_and_Pricing` |
| Team & Advisors | `04_Team_and_Leadership` |
| Closing / Contact / Q&A | `24_Contact_and_Thank_You` |

---

## 7. Known Caveats

- **Mixed source themes:** Slides come from multiple template packs (different fonts/palettes/aspect metadata; most are 16:9 widescreen). Normalize theme colors and fonts when combining slides across different source decks (`d`).
- **Placeholder text:** Most slides contain dummy/Lorem Ipsum text that must be replaced before delivery.
- **Large mockup files:** `22_Device_Mockups` accounts for ~1.1 GB across 512 slides (average ~2.1 MB/slide, some 5–15 MB). Filter thumbnails first before opening those `.pptx` files.
- **Catch-all folders:** `16_Infographics_Multi_Option` and `18_General_Content_Layouts` contain diverse visual layouts that originally had generic titles — rely on `_Thumbnails\` to pick the right shape (e.g., 3-column, 4-column, card grid, split text/visual).
- **PresentationGO attribution (`__PGO_` files):** 80 slides sourced from [PresentationGO](https://www.presentationgo.com/) (identifiable by `__PGO_` in the filename or `"PresentationGO: ..."` in the `d` metadata field) are free for personal, educational, and commercial presentations **with attribution** — keep the credit to `presentationgo.com` when using those slides, and do not redistribute them standalone as-is.
