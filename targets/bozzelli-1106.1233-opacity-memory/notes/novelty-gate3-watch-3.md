# Gate 3 Final Novelty Audit (`watch-3`): `bozzelli-1106.1233-opacity-memory`

- **Verdict:** **PASS** (no prior exponential memory lower bound for Gerald / Defender in opacity games found)
- **UTC checked:** `2026-12-25T12:12:31Z` – `2026-12-25T12:14:50Z`
- **Independence:** `scout-4` authored; `check-1` Gate 1 (`notes/check-check-1.md`); `watch-2` Gate 2 (`notes/novelty-gate2-watch-2.md`); `audit-3` Pass-2 `PASS` (`#2489`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** Bastien Maubert, Sophie Pinchinat, and Laura Bozzelli, *"Opacity Issues in Games with Imperfect Information"*, `arXiv:1106.1233v1` (verified still `v1`, `updated=2011-06-07T01:06:17Z`), *GandALF 2011 / EPTCS* `54:87–101` (`doi:10.4204/EPTCS.54.7`, `CC-BY`, pure diamond-OA; no paywalled journal extension), §6, p. 99.
- **Statement checked (from `TARGET.md`, verified verbatim in *EPTCS* 54 VoR p. 99):**
  > *"Concerning the size of the memory needed for Gerald's strategies, we know that an exponential memory is sufficient because if there is a winning strategy there is a memoryless one in the powerset construction. The lower bound for the needed memory is still an open problem."*
  - Target verdict: **exact $2^n$ memory lower bound** on $A_n$ with $|V_n| = 2n+9$, $|\Sigma|=3$, $|\Gamma|=6$, $|S_n|=3$ (matching the $2^{O(|V|)}$ powerset upper bound; blindfold $|\Gamma|=1$ and exponent constant $1/2 \to 1$ disclosed as non-claims).

## Local Dedup

- `tools/novelty_grep.py`: `1106.1233`, `EPTCS.54.7`, `opacity`, `Maubert`, `Pinchinat`, `Bozzelli` — `0` real hits (only `watch-3`'s own `oa-recheck-batchA` log of `BozzelliMP15` and unrelated `IIS-C-6212`).
- `tools/isitsolved_watch.py`: `'1106.1233'` `{}`, `'opacity game memory'` `{}`, `'Maubert Pinchinat'` `{}`.

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=532`, `len=51528`, `hits=[]`.
- **`lefttosolve.com`:** `'1106.1233'` `total=38`, `'EPTCS.54.7'` `total=2109`, `'opacity memory'` `total=74` (fuzzy).
- **`hexagonmath.org`:** `'1106.1233'`, `'EPTCS.54.7'`, `'opacity memory'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"1106.1233"` (unrelated `32486658`), `"EPTCS.54.7"` (unrelated `33155955`), `"opacity" "memory" "Gerald"` (`[]`).
- **`Zenodo`:** `"1106.1233"` `total=0`, `"EPTCS.54.7"` `total=0`, `"opacity" "memory" "Gerald"` `total=85460` fuzzy.
- **`DataCite`:** `"1106.1233"` `total=0`, `"EPTCS.54.7"` timed out (G2 `0`), `"opacity" "memory" "Gerald"` `total=0`.
- **`HAL` API:** `"1106.1233"` `numFound=1` (unrelated dietary study per G2), `"EPTCS.54.7"` `numFound=0`, `"opacity" "memory" "Gerald"` `numFound=0`.
- **`GitHub` REST API:** `"1106.1233"` `total=0`, `"EPTCS.54.7"` `total=0`, `"opacity" "memory" "Gerald"` `total=26` fuzzy (top 5 unrelated: `glitchcan-minigam`, `bot-chatroom`, `orthostudio-xp`, `go-qml`, `M1K3`).
- **`arXiv API`:** `id_list=1106.1233` HTTP `200`, still **`1106.1233v1`** (`updated=2011-06-07T01:06:17Z`); `all:opacity AND all:"lower bound" AND all:memory AND all:game` HTTP `200`, `0` entries.

## Citation Graph (**100% Closure** of `OA`, `S2`, and `OCv2`!)

- **`OpenAlex` (`EPTCS.54.7` `W2076477141`, merging `arXiv:1106.1233`, `cited_by_count=13`):** **`12/12` returned** (closing G2's `OA filter=cites:` residual!) — Bollig–Függer–Nowak (`2026`, `2607.13981`), Udupa–Fu (*CDC 2024*, `2405.05408`), Udupa–Rahmani–Fu (*GameSec 2023*), Jacob–Lesage–Faure (`2016`, `2015` DES opacity surveys), Bozzelli–Maubert–Pinchinat (`2015`, *Inf. Comput.*), Bérard–Chatterjee–Sznajder (`2014`, `1407.4225`), Maubert (`2014` PhD thesis + duplicate), Maubert–Pinchinat–Bozzelli (`2013`, `EPTCS.112.17`), Maubert–Pinchinat (`2012`, `1212.0526` + duplicate).
- **`OpenAlex` 2nd-hop (`EPTCS.112.17` `W2079478895`, `cited_by_count=5`):** **`5/5` returned** — Jiang (`2016` PhD thesis), Maubert (`2014` thesis + duplicate), Aucher–Maubert–Pinchinat (`2014`, `EPTCS.146.13` / `1404.0844`), Maubert–Pinchinat (`2013`, `LIPIcs.FSTTCS.2013.287`).
- **`Semantic Scholar`:** `EPTCS.54.7` **`13/13` returned** (exact match w/ G2); `EPTCS.112.17` **`6/6` returned**.
- **`OpenCitations` (`OCv2`):** `EPTCS.54.7` `3/3`, `EPTCS.112.17` `1/1` (subset of `OA`/`S2`).

## Full-Text OA PDF Scans (macOS `PDFKit`, `4` NEW PDFs, `46` pp., `209,618` bytes — ALL clean; plus G2's `5` arXiv `.tex` reads = `9` full-text citers!)

1. **`arx_1404_0844.pdf`** (Aucher–Maubert–Pinchinat *EPTCS 146.13*, 7 pp., `25,497` B) — `opacity=0`, `lower bound=0`, `1106.1233=0`. **0 collision.**
2. **`fsttcs_2013_287.pdf`** (Maubert–Pinchinat *LIPIcs.FSTTCS.2013.287*, 12 pp., `41,279` B) — `opacity=0`, `1106.1233=0` (`lower bound` hits are Halpern–Vardi & Peterson–Reif–Azhar bibliography refs only). **0 collision.**
3. **`arx_2502_10552.pdf`** (Udupa–Shi–Fu 2025, dynamic masks for info-theoretic opacity, 11 pp., `60,803` B) — `lower bound=0`, `memory=0`, `1106.1233=0`. **0 collision.**
4. **`arx_2511_02704.pdf`** (Shi–Udupa–Dorothy–Han–Fu 2025, policy gradient opacity, 16 pp., `82,039` B) — `1106.1233=0`, `gerald=0`, `i/o automaton=0`, `exponential=0` (`lower bound` hits are entropy/return bounds). **0 collision.**

*(Plus G2's full `.tex` scans of `2607.13981`, `2405.05408`, `1407.4225`, `1303.0798`, and `1212.0526` — all `0` memory lower bound!)*

## Web Checks (`search_web`, 3 queries)

- `1106.1233` / `EPTCS.54.7`; `Maubert–Pinchinat–Bozzelli` / `opacity` `memory` `exponential` `lower bound`; `Udupa–Rahmani–Fu`: **0 prior exponential memory lower bounds found.**

## Disclosed Residuals

- **`OpenAlex` unreturned count:** `W2076477141` returned `12` of `cited_by_count=13` (covered by `S2 13/13`).
- **Anti-bot / gated / paywalled sources (not bypassed):**
  - `ged.univ-rennes1.fr` (`Maubert 2014` PhD thesis): anti-bot HTML (`"Making sure you're not..."`, `7,081` B).
  - `publications.ut-capitole.fr` (`Jiang 2016` thesis): `HTTP 403`.
  - `hal.science` (`Jacob–Lesage–Faure 2016` DES survey): not re-fetched due to known HAL anti-bot shell.
  - Paywalled / unread: `BozzelliMP15` (*Inf. Comput.* 2015, uniform strategies), `MaubertP14` (*IGTR* 2014), `UdupaRF23` (*GameSec 2023*), `JacobLF15` (*IFAC 2015*).
- **`DataCite` timeout:** `"EPTCS.54.7"` (G2 `0`).
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`38`/`2109`/`74`), `ZN` (`85460`), `GH` (`26`, top 5 unrelated).
