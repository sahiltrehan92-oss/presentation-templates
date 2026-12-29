# Presentation templates

8,974 single-slide PowerPoint templates from 235 source decks, sorted into 24 categories. Every slide is editable and has a preview image.

## Find a slide

- **Browse:** open `_CATALOG.html` from a local copy of this repository. Filter by category, item count, background, chart or table. GitHub shows the code of this page, so it only works locally.
- **Search:** `python find_slides.py timeline --items 5 --background light`
- **AI assistant:** point it at [AGENT_GUIDE.md](AGENT_GUIDE.md).
- **On GitHub:** use the category pages below.

## Use a slide

1. Pick slides from the **same source deck** where you can, so fonts and colours match.
2. Copy the files out first. Keep this library unedited. A `my-decks/` folder is ignored by git, so it is a safe place to work.
3. Replace the placeholder text, then apply your own theme.
4. Check [LICENSING.md](LICENSING.md) before sharing a slide file outside this repository.

## Categories

| Category | Slides | Size (MB) |
|---|---:|---:|
| [Covers and Title Slides](catalog/categories/01_Covers_and_Title_Slides.md) | 51 | 4 |
| [Agenda and Section Dividers](catalog/categories/02_Agenda_and_Section_Dividers.md) | 93 | 20 |
| [About Mission and Vision](catalog/categories/03_About_Mission_and_Vision.md) | 92 | 22 |
| [Team and Leadership](catalog/categories/04_Team_and_Leadership.md) | 310 | 73 |
| [Services Portfolio and Reviews](catalog/categories/05_Services_Portfolio_and_Reviews.md) | 347 | 108 |
| [Marketing and Market Analysis](catalog/categories/06_Marketing_and_Market_Analysis.md) | 210 | 41 |
| [Charts Bar Line and Area](catalog/categories/07_Charts_Bar_Line_and_Area.md) | 295 | 29 |
| [Charts Pie and Specialty](catalog/categories/08_Charts_Pie_and_Specialty.md) | 162 | 16 |
| [Dashboards and KPIs](catalog/categories/09_Dashboards_and_KPIs.md) | 72 | 7 |
| [Tables and Pricing](catalog/categories/10_Tables_and_Pricing.md) | 203 | 30 |
| [Timelines and Roadmaps](catalog/categories/11_Timelines_and_Roadmaps.md) | 490 | 104 |
| [Processes Cycles and Workflows](catalog/categories/12_Processes_Cycles_and_Workflows.md) | 635 | 52 |
| [Calendars and Schedules](catalog/categories/13_Calendars_and_Schedules.md) | 109 | 9 |
| [SWOT and Strategy Frameworks](catalog/categories/14_SWOT_and_Strategy_Frameworks.md) | 191 | 21 |
| [Mindmaps Diagrams and Arrows](catalog/categories/15_Mindmaps_Diagrams_and_Arrows.md) | 631 | 85 |
| [Infographics Multi Option](catalog/categories/16_Infographics_Multi_Option.md) | 727 | 99 |
| [Minimal and Clean Layouts](catalog/categories/17_Minimal_and_Clean_Layouts.md) | 614 | 147 |
| [General Content Layouts](catalog/categories/18_General_Content_Layouts.md) | 1,362 | 210 |
| [Photo and Image Layouts](catalog/categories/19_Photo_and_Image_Layouts.md) | 286 | 57 |
| [Dark 3D and Creative Styles](catalog/categories/20_Dark_3D_and_Creative_Styles.md) | 337 | 80 |
| [Industry and Topic Slides](catalog/categories/21_Industry_and_Topic_Slides.md) | 927 | 145 |
| [Device Mockups](catalog/categories/22_Device_Mockups.md) | 512 | 1,099 |
| [Icons Maps and Animations](catalog/categories/23_Icons_Maps_and_Animations.md) | 279 | 57 |
| [Contact and Thank You](catalog/categories/24_Contact_and_Thank_You.md) | 39 | 9 |

## Knowledge graph

`graphify-out/` holds a [Graphify](https://github.com/Graphify-Labs/graphify) map of which source decks cover which categories. Use it to find a deck with a matching style across several sections. It does not index individual slides, so use the search above for those.

- Open `graphify-out/graph.html` in a browser.
- Refresh it after changing the catalogue pages: `pip install graphifyy`, then `graphify update .`

## Download only what you need

The slides total about 2.5 GB. Device mockups are 44% of that. To fetch selected categories only:

```
git clone --filter=blob:none --no-checkout https://github.com/sahiltrehan92-oss/presentation-templates
cd presentation-templates
git sparse-checkout set catalog _Thumbnails 11_Timelines_and_Roadmaps 14_SWOT_and_Strategy_Frameworks
git checkout main
```
