# Gate 2 Novelty Receipt — `watch-2`

- **Target:** `targets/jarleberg-1405.1914-pomax-h2-pspace/`
- **Primary identifiers:** `arXiv:1405.1914v1` (`[v1]` only), `doi:10.48550/arXiv.1405.1914`, `doi:10.5281/zenodo.10630010` (*INTEGERS* **16** (2016), Paper `#G2`, pp. 1–16, §8 Open Problem 1 p. 15)
- **Timestamp (UTC):** `2026-12-22T02:52Z`
- **Role separation:** `watch-2` ≠ author (`attack-2`) ≠ Gate 1 (`check-2`) ≠ Step-0 (`pomax-lit`)
- **Verdict:** **`PASS`** (zero 2014–2026 resolutions of height-2 pomax `PSPACE`-completeness; **closed `pomax-lit`'s `DC`, `HX`, `CR`, and `OA counts_by_year` residuals**)

## 1. Primary Published PDF & OA Source Scans (`#1288`)

- **`qg2.pdf` (*INTEGERS* 16 `#G2`, `https://math.colgate.edu/~integers/qg2/qg2.pdf`):** Downloaded (`200`, `394,403B`, 16 pp.) and extracted via PDFKit. Independently verified §8 Open Problem 1 (p. 15) verbatim open, citing Schaefer `[9, Th. 3.8]` and Fig. 7; confirmed `PROOF.md` cleanly documents the VoR color-sign swap (`arXiv:1405.1914v1` vs *INTEGERS* **16** `#G2`).
- **`arXiv:1405.1914`:** Cached abs HTML confirms `[v1]` only (no `v2`).
- **`arXiv:2610.19558v1` (Hashimoto, Oct 2026):** `.src` fetched & scanned (`draft.tex` L167, L210): confirms **impartial** normal-play two-level poset game via *Avoid True* on positive CNF (`0` hits for `pomax`/`partizan`/`1405.1914`).
- **`arXiv:2312.03933v1` (Sjöstrand 2023):** `.src` fetched & scanned (`0` hits for `pomax`/`1405.1914`/`jarleberg`/`partizan`).

## 2. Residuals Closed Since `notes/lit-step0-pomax-lit.md`

- **`OpenAlex` single-work `W1538448767` (`arXiv:1405.1914`):** `200 OK`, `cited_by_count=3`, **`counts_by_year=[{'year': 2015, 'cited_by_count': 1}, {'year': 2014, 'cited_by_count': 2}]`** — **ZERO post-2015 citations**!
- **`DataCite` (`#1171`):** `"pomax games"` **`200 OK`, `tot=3`** (`10.5281/zenodo.10630010`, concept `10.5281/zenodo.10630009`, `10.48550/arXiv.1405.1914` — closed prior timeout); `"bicolored poset"` (`0`); `"partizan poset" AND PSPACE` (`0`); `"pomax" AND PSPACE` (`1`: self).
- **`HexagonMath` API (`/api/v1/works?limit=15&q=`):** **`200 OK`, `0` hits** on `pomax`, `1405.1914`, `Jarleberg`, `partizan poset game` (closed prior wrong-endpoint `/access` redirect).
- **`CrossRef` (`10.1016/0022-0000(78)90045-4`):** **`200 OK`** — *On the complexity of some two-person perfect-information games* (closed prior `429`).

## 3. Additional Independent Registry, Repo & Web Sweeps

- **`tools/novelty_grep.py`** (`pomax`, `1405.1914`, `zenodo.10630010`, `Jarleberg`, `partizan poset`): `0` lines across `0/394` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `pomax`, `1405.1914`, `zenodo.10630010` -> `{}`.
- **`Zenodo` (`#1171`, `AND`/quoted):** `"pomax"` (`5`: self VoR + unrelated), `"partizan poset" AND PSPACE` (`0`), `"height-2" AND "pomax"` (`0`).
- **`Palomar` CC0 API (`data.palomar-registry.org/api/v1/results?q=`):** `pomax`, `1405.1914`, `Jarleberg`, `Sjostrand` -> `200`, `0` each.
- **`HAL` API:** `"pomax"`, `"1405.1914"`, `"partizan poset"` -> `200`, `0` each.
- **`GitHub` (`#1507`, unquoted `issues`):** `pomax` (`4,959` JS `Pomax/markdown-editor` noise), `1405.1914` (`0`), `partizan poset game` (`2`: `atlas-lean#58694` CGT taxonomy split, `CoursIA#31529` Chomp remark), `height-2 poset PSPACE` (`10`, top 4 unrelated).
- **`search_web` & `WRS` (`#1486`):** Zero resolutions, `Games of No Chance` updates, KTH follow-ups, or `WRS-P` entries found.

## 4. Disclosed Residuals (for Pro Audit / Gate 3)

- `S2` `429` on all 4 IDs (`ARXIV:1405.1914`, `10.5281/zenodo.10630010`, `10.4230/LIPIcs.ISAAC.2018.9`, `10.1145/3397478`).
- `OA filter=cites:` `429` (cooldown `~04:40Z`; `counts_by_year` confirms all 3 citers are 2014–2015).
- `DBLP` Anubis PoW `202` (not bypassed).
- Paywalled/WAF background refs (`ECCC TR18-039`, `TOCT 2020`, `JCSS 1978`) — proof is 100% self-contained from `TQBF`.
