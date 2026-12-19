# Poke Amice Docs — English Title & Translation Style Guide

This guide defines the house style for English titles, outlet names, UI strings, and interview translations across `/en/`, `/en/interviews/`, and bilingual interview posts (`english:` blocks written via `tools/add-english.py`).

## 1. English Titles (`/en/`, `/en/interviews/`, and `english.title`)

- **Capitalization**: Standard American Title Case (Chicago/AP). Capitalize the first word, the last word, words after a colon or em-dash, and all major words (including words of four or more letters such as *With*, *From*, *Into*, *About*, *Behind*). Lowercase short articles, coordinating conjunctions, and short prepositions (*a, an, the, and, but, for, nor, or, so, yet, as, at, by, in, of, off, on, per, to, up, via*).
  - Never use ALL CAPS headlines (e.g., rewrite `GAME FREAK: ‘WE’RE TRYING...’` as `Game Freak: “We’re Trying to Create Something More Than Pokémon”`).
  - Never mix sentence case and Title Case across cards in the same list.
- **No redundant card metadata**: Cards already display the outlet, date, and translation status. Omit redundant outlet prefixes, year suffixes, and scraper tags such as `Translation:`, `(Game Informer 2010)`, or `Weekly Famitsu (April 6, 2007) —`.
- **Series interviews (e.g., *Pokémon Visual Art Book*)**:
  - Group the outlet under the book/series name (`Pokémon Visual Art Book`) so filter dropdowns do not fracture by volume.
  - Put the volume label at the start of the title in a parallel structure faithful to each volume’s subtitle:
    - `Book 1: Ken Sugimori on the Roots of Pokémon`
    - `Book 2: Ken Sugimori and Yusuke Ohmura on the Evolution of Pokémon Design`
    - `Book 3: Five Designers and Ken Sugimori on Pokémon Design Today and Beyond`
- **Archival integrity**: Preserve each post’s verbatim `original_title` as published; normalize display titles in `_data/language_home.yml` (`titles:`) so both `/en/` and `/en/interviews/` render consistently while keeping the original record intact.

## 2. Outlet Names (`_data/language_home.yml` `outlets:`)

- Always render outlets in clean English on `/en/` and `/en/interviews/`—never Chinese labels or full article headlines.
- Unify duplicate spellings of the same outlet so the filter dropdown groups them cleanly:
  - `Pokémon.com` (not `Pokemon.com` or `Pokemon.com 官方特辑`)
  - `Eurogamer` (not `Eurogamer.net`)
  - `G4TV` (not `G4tv.com`)
  - `Gamasutra` (not `Gamasutra / Game Developer`)
  - `Game Informer` (not `Game Informer 独家特写`)
  - `Nintendo Power` (not `Nintendo Power 杂志第 265 期`)
  - `Official Nintendo Magazine` / `Official Nintendo Magazine (Spain)`
  - `TIME` (not `《时代周刊》`)
  - `VGC` (for Video Games Chronicle)

## 3. Spelling, Punctuation, and Typography

- **American English** throughout (*color, flavor, humor, modeling, came around*).
- **Oxford (serial) comma** consistently (*Bulbasaur, Charmander, and Squirtle*; *Raikou, Entei, and Suicune*).
- **Official names and accents**:
  - Always spell `Pokémon` and `Pokédex` with `é` (never `Pokemon`).
  - Use `Game Freak` in headlines and prose (`GAME FREAK inc.` only in formal corporate credits).
  - Use official English game titles, italicized in body prose (`*Pokémon Red* and *Green*`, `*Pokémon Sword* and *Shield*`, `*Pokémon Legends: Arceus*`, `*Pokémon Legends: Z-A*`, `*Pokémon Legends: Z-A – Mega Dimension*`, `*Pokémon Winds* and *Pokémon Waves*`).
  - Use official English Pokémon names (`_data/pokemon_en.yml`).
- **Typography**:
  - Curly quotation marks (`“ ”`) and apostrophes (`’`) everywhere; American punctuation inside quotes (commas and periods inside closing quotes; question/exclamation marks inside only when part of the quote).
  - Use true Unicode ellipses (`…`) instead of `...`.
  - Use em-dashes (`—`) without spaces inside prose, or spaced (` — `) only when separating multi-clause subtitles; avoid bare hyphens (` - `) as dashes.

## 4. Translation Tone and Fidelity

- **Natural, restrained, unexaggerated prose**: Match the calm, collegial tone of Japanese developer interviews. Avoid hype, melodramatic idioms, or stiff dictionary calques.
- **Watch Japanese studio terms**:
  - `設定` (*settei*) → *concept*, *brief*, *lore*, *premise*, or *detail*—only use *setting* when referring to a geographic place or world backdrop.
  - `設定画` → *model sheet(s)*.
  - `公式イラスト` → *official artwork*.
  - `フィニッシャー` → *“finisher”* (in quotes on first mention).
  - `モーション` → *animation(s)* or *movement*.
  - `愛嬌` (*aikyō*) → *charm* or *likable charm* (introduce `*aikyō*` once when explicitly discussed as a Japanese term).
- **Honorifics**: Retain `-san` inside spoken roundtable dialogue (`Sugimori-san`, `Ohmura-san`, `Kittaka-san`) to preserve studio rapport; use plain English full names in headers, summaries, and narrative notes (`Ken Sugimori`, `Yusuke Ohmura`).
- **Strict attribution discipline**: Never insert a subject (`I` vs. `we`) that attributes a Pokémon design to a speaker when the original Japanese leaves the subject open.
- **Honest status labeling**: Keep the AI-translation disclaimer accurate until a human editor has signed off on the English text.
