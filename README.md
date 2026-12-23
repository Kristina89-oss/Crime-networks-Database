# Crime Networks Database

Open-source profiles of organised crime networks: leadership, sanctions, key figures, incidents, and sourced raw data in CSV.

This database was split out of [Arms-trafficking-Turkiye-Europe](https://github.com/Kristina89-oss/Arms-trafficking-Turkiye-Europe), which documents how Turkish-made firearms move into Europe. These two folders cover the criminal groups themselves rather than the arms-trafficking mechanism, so they live here as a standalone reference that can grow independently.

---

## Contents

| Folder | What is in it |
|---|---|
| **[scandinavian-networks/](scandinavian-networks/)** | Foxtrot and Rumba — Swedish/Norwegian criminal networks whose leadership operates from Türkiye. 1 chart, 9 datasets, plus a full chronological [Foxtrot dossier](scandinavian-networks/foxtrot-dossier.md) and a [network analysis](scandinavian-networks/network-analysis/) (December 2026) |
| **[turkish-groups/](turkish-groups/)** | Daltons, Baygaralar, Redkit — Turkish-origin groups active on the Balkan route (Türkiye, Greece). 1 chart, 6 datasets |

Each folder contains a `README.md` (the analysis), `images/` (charts) and `data/` (raw CSV).

---

## Why these two are kept separate

They are different worlds, and merging them produces false connections:

| | **Scandinavian networks** | **Turkish groups** |
|---|---|---|
| Groups | Foxtrot, Rumba | Daltons, Redkit, Baygaralar and others |
| Market | Sweden, Norway, Denmark | Türkiye, Greece, the Balkans |
| Link to Türkiye | leadership physically resides there | country of origin |
| US/UK sanctions | **yes** (Foxtrot) | none |
| Evidence base | sanctions registers, court filings, police releases | press reporting, often relaying leaks |

Note the asymmetry: the Scandinavian material is anchored in sanctions registers and court filings, while most Turkish material rests on press reporting of leaks. Reliability markers (🟢🟡🔴) inside each file reflect this and should not be flattened.

---

## Reliability markers

Every claim in these files carries one of three markers:

| Marker | Meaning |
|---|---|
| 🟢 | Official document or several independent sources |
| 🟡 | Single source, needs verification |
| 🔴 | One party's claim (prosecution, defence, anonymous) — **not an established fact** |

**Statements marked 🔴 must not be republished as fact.** Some of the people named have been convicted; others are accused or suspected, and an arrest or charge is not a conviction. Any republication of names requires "according to investigators" or equivalent framing.

---

## Related repository

**[Arms-trafficking-Turkiye-Europe](https://github.com/Kristina89-oss/Arms-trafficking-Turkiye-Europe)** — the trafficking route, seizure chronology, economics and weapon models that connect the Turkish origin to these end buyers.

---

## Data format

All datasets are UTF-8 CSV with a header row. Empty cells mean the value is unknown or not published — not zero. Where a figure is an estimate rather than a count, this is stated in the chart caption and in the `note`, `status` or `reliability` column.

---

*Compiled from open sources, August 2026. Independent verification of key figures is recommended before publication.*
