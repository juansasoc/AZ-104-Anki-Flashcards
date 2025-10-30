# AZ-104 Anki Flashcards

![AZ-104 Anki Flashcards](media/banner.svg)

Curated Anki decks for **Microsoft Azure Administrator (AZ-104)**: core, **scenarios**, and **mock exams**. Includes automation scripts and reusable banner template.

> Format: **TSV** — `Front\tBack\tExtra\tTags`

## Repository Overview
| Folder | Purpose |
|--------|---------|
| `decks/core/` | Core domain flashcards |
| `decks/scenarios/` | Scenario decks (with ASCII diagrams) |
| `decks/mock-exams/` | Mock exam decks with explanations |
| `decks/templates/` | Anki TSV template |
| `study-plans/` | 8-week study roadmap |
| `scripts/` | Merge + random mock generator |
| `media/` | Banners (`banner.svg`, `banner_scenarios.svg`, `banner_mock_exams.svg`, `banner_template.svg`) |

## Quick Start (Anki)
1. Anki → File → Import → pick a `.tsv` from `decks/*`.
2. Type: Basic; Separator: Tab; Allow HTML: ✅.
3. Map fields: Front, Back, Extra (Add. Info), Tags.
4. Import into deck **AZ-104**.

## Scripts
- `scripts/merge_decks.py` → Merge decks into a master TSV.
- `scripts/generate_mock_from_core.py` → Create a random MC mock from existing cards.

## Version History
| Version | Date | Notes |
|--------|------|-------|
| v1.0 | 2025-10-29 | Initial: core, scenarios, mock exams (1 & 2). |
| v1.1 | 2025-10-29 | Expanded mocks (~30Q each), richer scenarios, scripts, minimalist banner. |

**License:** MIT