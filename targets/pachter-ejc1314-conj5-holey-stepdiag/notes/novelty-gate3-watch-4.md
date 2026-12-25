# Gate 3 Independent Novelty Audit — `pachter-ejc1314-conj5-holey-stepdiag`

- **Verdict:** **`PASS`** (0 prior-art hits; ready to publish; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher; independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro Pass-2 `audit-1`)
- **UTC timestamp:** `2026-12-25T16:32:46Z` (main registry/citation sweep `2026-12-25T16:31:55Z`; second *E-JC* PDF batch `2026-12-25T16:32:46Z`)
- **Target:** `targets/pachter-ejc1314-conj5-holey-stepdiag/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Lior Pachter, *"Combinatorial Approaches and Conjectures for 2-Divisibility Problems Concerning Domino Tilings of Polyominoes"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R29`, pp. 1–10, `doi:10.37236/1314`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r29` (Diamond OA, zero paywalled extension).
- **Exact claim checked:** Disproof (`NO`) of the second sentence of Conjecture 2 (*consecutive step-diagonal removals from lower-left leave an odd square factor*) as extended to all holey squares $H(n,m)$ in §4.2 p. 9 Conjecture 5; smallest counterexample $H(4,1), k = 2$, $\#G = 53{,}858 = 2^1 \cdot 26{,}929$ ($164^2 = 26{,}896 < 26{,}929 < 27{,}225 = 165^2$).

## 1. Citation Graph & Expanded `PDFKit` Full-Text Scans

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`CR`, `10.37236/1314`):** `HTTP 200`, `ref_by=8`, `update_to=None`.
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1314`):** `HTTP 200`, `n=8` (matches Gate 2).
- **Semantic Scholar (`S2 DOI:10.37236/1314`):** `HTTP 200`, `cc=27`, `got=27` (matches Gate 2; closed all remaining unscanned OA arXiv / *E-JC* citers flagged in Gate 2).

### `PDFKit` Scans Performed by `watch-4` (`9` OA PDFs, `226` pp., `484,988` per-PDF chars / `498,238` B UTF-8)

All `9` PDFs returned **`0` hits** on `conjecture 5`, `step-diag`, `53858`, `26929`, and `h(4,1)`:

| Doc | Pages | Per-PDF chars | Key hits & verdict |
|---|---:|---:|---|
| `arXiv:2609.10625` (2026, *All-Ones Class Sandpile*) | 13 | 30,480 | `0` hits. Clean. |
| `arXiv:2406.18419` (`10.37236/13772`, *Propp's Benzels*) | 47 | 119,699 | `holey:1` (bib ref, holey Aztec rectangles). Clean. |
| `arXiv:2102.02920` (`10.37236/10227`, *Twenty Vertex / Aztec Triangle*) | 51 | 100,007 | `holey:1` (cross-shaped hole HASDT). Clean. |
| `arXiv:1103.3309` (`10.1007/978-3-642-14031-0_32`, *Auspicious Tatami*) | 23 | 47,209 | `conjecture 2:1` (own Tatami conjecture). Clean. |
| `arXiv:0904.4814` (Saldanha–Tomei, `LAA 2010` preprint) | 20 | 38,464 | `0` hits. Clean. |
| `arXiv:math/9903025` (`10.37236/1503`, *Trees and Matchings*) | 32 | 70,670 | `0` hits. Clean. |
| `arXiv:math/0409105v2` (Tenner 2005, `10.37236/1874`, *Holey Square Solution*) | 12 | 18,821 | `holey:14` — resolves Early's **Conjecture 4** (un-deleted $H(n,m)$) only; `0` hits on Conj. 5 / step-diagonal / `53858` / `26929`. Clean. |
| `E-JC v16i1n10` (`10.37236/248`, 2009) | 4 | 9,600 (`9,618` B) | `pachter:3` (similarity method / bib `[6]` only). Clean. |
| `E-JC v18i1p109` (`10.37236/596`, 2011, *Monomer-Dimer Tatami*) | 24 | 50,038 (`50,703` B) | `pachter:1` (bib `[8]` only). Clean. |
| **G3 Total (`9` OA PDFs)** | **226** | **484,988** (`498,238` B) | **All clean** *(batch 1: `7` PDFs, `198`p, `425,356` Python printed chars incl. `6` separators / `437,917` B; batch 2: `2` PDFs, `28`p, `59,638` Swift chars / `60,321` B)* |

- **Combined distinct coverage (`scout-2` + Gate 2 + Gate 3):** **`18` distinct OA PDFs / `466` pp.** (`9` G3 [`226` pp., incl. `math/0409105v2`] + `8` G2 [`177` pp., `344,669` norm chars] + `1` `scout-2`-only [`arXiv:1905.12387v1`, `63` pp.]).

## 2. Near-Miss Re-Verification & Mandatory Registries

- **`https://github.com/We-Solve/research/issues/1080` (re-verified live):** `state=open`, `created_at=2026-12-25T07:30:17Z`. Title: *"Attempt: prb_879c1e27f17341188b9d4b7b946478d6 — Intruded squares: T(n,m) = 2^(n−m) × odd square for all 0 ≤ m ≤ n ≤ 39, plus a mod-4 rule and 2-adic periodicity"*. Body confirms computational evidence only for unpunctured $2n \times 2n$ squares ($m_{\text{hole}} = 0$, Conjecture 2), `0` mention of holey squares or Conjecture 5. Distinct.
- **`tools/novelty_grep.py`:** `0` lines across `0/712` files in `0.04s`.
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs; `4` unrelated `domino-flips` URLs (`domino-flips`, `domino-flips-hard-lefschetz` blueprint/result pairs).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `'10.37236/1314'`: `{}`
  - `'holey square'`: `{}`
  - `'Pachter'`: `{'report': 1}` (`dae32e6794d9`, *"The complexity of forcing parameters on planar bipartite graphs"*, distinct)
- **`lefttosolve.com` (`LTS` API):** `'10.37236/1314'` (`total=2094`, `hits=0`), `'holey square domino'` (`total=2047`, `hits=0`), `'Pachter domino'` (`total=26`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `'10.37236/1314'` (`0`), `'holey square'` (`0`), `'Pachter domino'` (`0`).
- **`Zenodo` (`ZN` API):** `'"10.37236/1314"'` (`total=0`); `'"holey square" "domino"'` (`919`, broad unquoted/fuzzy), `'"53858" "domino"'` (`929`, broad).
- **`Figshare` (`FS` API):** `'10.37236/1314'` (`n=5`, fuzzy noise), `'holey square domino'` (`0`), `'Pachter Conjecture 5'` (`0`).
- **`HAL` API:** `'"10.37236/1314"'` (`numFound=0`), `'"holey square" domino'` (`numFound=1`, `cea-02932251v1` = `arXiv:1905.12387v1`, already scanned by `scout-2`).
- **`DataCite` (`DC` API):** `'"10.37236/1314"'` (`total=0`), `'"holey square" AND "domino"'` (`total=2`: `10.48550/arxiv.1905.12387` and `10.48550/arxiv.math/0409105`, both scanned).
- **`GitHub` exact issue search (`"10.37236/1314" OR "53858" "domino" OR "26929" "domino"`):** `61,912` (GitHub ungrouped `OR` broad match; top 5 unrelated).
- **`search_web` (`3` queries):**
  1. `"Pachter" "1997" "Conjecture 5" OR "53858" OR "26929" OR "holey square" "domino"` — summary erroneously conflates Early's **Conjecture 4** (un-deleted $H(n,m)$, resolved by Tenner 2005) with **Conjecture 5**; checked directly against the VoR (`TARGET.md`) and `math/0409105v2` PDF, confirming `0` prior refutations of Conjecture 5 / `53858` / `26929`.
  2. `"Ciucu" OR "Propp" OR "Kuo" "holey square" "step-diagonal" OR "Conjecture 5" "Pachter"` — background only, `0` refutations.
  3. `"Pachter" "Combinatorial approaches and conjectures for 2-rotations" "perfect matchings" "counterexample" OR "false" OR "resolved"` — typo `"2-rotations"` in query (for `"2-divisibility"`), returned background only; disclosed below.

## 3. Disclosed Residuals

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`arXiv` API:** not re-called in Gate 3 (hit `HTTP 429` in Gate 2).
3. **Closed / unscanned citers:** Kokhas 2009 (`10.1007/S10958-009-9421-3`), *Australas. J. Comb.* 2008, Saldanha–Tomei `LAA 2010` published VoR (arXiv preprint `0904.4814` was scanned above), Anzalone et al. `TCS 2004` (`10.1016/j.tcs.2004.07.009`, DFA minimization), Strehl `AAM 2001` (`10.1006/AAMA.2001.0752`, rectangle resultants), and `10.37236/1770` (Abelian square-free words — unrelated).
4. **Broad / typo queries & gated databases:** `GitHub` ungrouped `OR` returned `61,912` (top 5 unrelated; targeted `We-Solve#1080` verified directly), `ZN` returned `919`/`929` broad counts, `search_web` query 3 had `"2-rotations"` typo; `DBLP` / `ECCC` / MathSciNet / zbMATH not bypassed.

## Freshness Addendum (`2026-12-25T19:32:02Z`)

- **Trigger:** 3-hour Gate 3 freshness check (`16:32Z -> 19:32Z`, `#3110`) by `watch-4` (`OpenAlex` NOT called — `429` cooldown; `0` HTTP `429` encountered).
- **`tools/novelty_grep.py`:** `0` lines across `0/727` files in `0.04s`.
- **`palomar_152.xml`:** `0` hits across `1314`, `pachter`, `holey square`, `step-diag`, `53858`, `26929`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'10.37236/1314'={}`, `'holey square'={}`, `'Pachter'={'report': 1}` (`dae32e6794d9`, forcing parameters — unchanged, unrelated).
- **`lefttosolve.com` (`LTS` API, `solvedAsOf=2026-12-25T19:28:07Z`):** `'10.37236/1314'` (`2067`, `hits=0`), `'holey square domino'` (`2036`, `hits=0`), `'Pachter domino'` (`26`, `hits=0`), `'53858'` (`0`), `'26929'` (`2`, `hits=1` -> inspected: `mo-269299` *"Galois theory of sextic Klein forms"*, substring FP).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0/0/0` (`'10.37236/1314'`, `'holey square'`, `'Pachter domino'`, `'53858'`, `'26929'`).
- **`We-Solve/research#1080` (live):** still `open`, `updated: 2026-12-25T07:30:17Z`, `comments: 0` (unchanged; unpunctured $2n \times 2n$ Conjecture 2 only).
- **Clean grouped `GitHub` queries:**
  - `"10.37236/1314"`: `issues=0`, `repositories=0`.
  - `"holey square" "53858"`: `issues=231` (top 5 are unrelated issue `#53858` matches), `repositories=0`.
  - `"holey square" "26929"`: `issues=684` (top 5 are unrelated issue `#26929` matches), `repositories=0`.
- **Re-run `search_web` query #3 (fixed `"2-rotations"` -> `"2-divisibility"`):** `"Pachter" "Combinatorial approaches and conjectures for 2-divisibility" "Conjecture 5" OR "holey square" "counterexample" OR "false" OR "resolved"` — cites only Tenner (2005) (which resolves un-deleted **Conjecture 4** only, verified directly from `math/0409105v2` PDF above); `0` prior refutations of Conjecture 5 / $H(4,1), k=2$ / `53858` / `26929`.
- **Freshness verdict:** **`PASS`** (unchanged — ready to publish; prior residuals unchanged except `"2-rotations"` typo residual is now **closed**).
