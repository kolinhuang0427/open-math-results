# Gate 2 Novelty Check (`watch-2`): `japaridze-0906.2154-ranked-if-hierarchy`

- **Verdict:** **PASS** (no prior proof separating ranked IF logic depth 3 from extended IF logic depth $\le 2$ or bounding depth $d \subseteq \Sigma_{d-1}^1 \cup \Pi_{d-1}^1$ found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T15:58:17Z` – `2026-12-23T16:02:00Z`
- **Target:** Giorgi Japaridze, *"From formulas to cirquents in computability logic"*, `arXiv:0906.2154v7` (`cs.LO, cs.CC, math.LO`), *Logical Methods in Computer Science* `7(2:1)` (2011), `doi:10.2168/LMCS-7(2:1)2011`, `https://lmcs.episciences.org/1121`.
- **Statement checked:** `0906.2154v3.tex:2219–2222` — **confirmed verbatim in *LMCS* VoR PDF p. 35/55**:
  > *"As we just had a chance to observe, ranked IF logic provides greater syntactic flexibility and convenience than extended IF logic does. This gives us reasons to expect that the former is (not only a more direct and flexible means of expression but also) properly more expressive than the latter, in the same sense as the latter is known to be more expressive than ordinary, non-extended IF logic. [...] A related and more general question, which we leave unanswered, is about whether various fragments of ranked IF logic, depending on the depth and order of ranking, yield the expressive power of various hierarchical fragments of second-order logic."*
  (Note: p. 35 also suggests a truth-definition/diagonalization strategy between the two sentences.)

## Local Dedup & Snapshot Sweep

- `ls -la targets/*0906.2154* targets/*japaridze* targets/*if-hier*`: only `targets/japaridze-0906.2154-ranked-if-hierarchy`.
- `grep -nF "0906.2154" INDEX.md RESULTS.md`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "0906.2154" "Japaridze" "ranked IF" "independence-friendly"`: `0906.2154`, `Japaridze`, `independence-friendly` → `{}`; `ranked IF` returned broad fuzzy hits (BSD, Katok, Jones, etc., top 20 inspected & unrelated).
- `tools/novelty_grep.py "0906.2154" "Japaridze" "ranked IF" "extended IF" "independence-friendly" "alternation" "metaselection"`: 23 lines across 14/508 files — all unrelated (blind-counter/tournament alternation, `cslib`, `CoR^{k-1}`, `TR26-233`, Piterman–Vardi, CKS'81, etc.).

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`): `0906.2154` (`200`, `total=13`, unrelated); `ranked IF logic` (`200`, `3992` fuzzy, top 3 unrelated); `independence-friendly` (`200`, `227` fuzzy, top 3 unrelated).
- **`hexagonmath.org`**: `0906.2154` (`200`, `0`), `independence-friendly` (`200`, `0`).
- **`zenodo`**: `0906.2154` (`200`, `0`), `"ranked IF"` (`200`, `1` — `20363307`, *Which Field Should You Learn First? Ranking Competitive Domains...*, unrelated).
- **`hal`**: `"0906.2154"` exact (`200`, `numFound=0`; unquoted `0906.2154` returned `1356` fuzzy hits). `"ranked IF" logic` (`200`, `0`).
- **`datacite`**: `0906.2154` (`200`, `0`); `"ranked IF"` (`200`, `34` — all `34` inspected via title/creator keyword filter, unrelated: Eurostat, anime, Galapagos, gene ranking, MiRank, graph 2-ranking).
- **`figshare`** (API v2 POST): `0906.2154` (`200`, `n=5`, unrelated), `ranked IF logic Japaridze` (`200`, `n=0`).
- **`GitHub` REST API** (`search` remaining `10/10`): repos `"0906.2154"` (`200`, `0`); issues `"0906.2154"` (`200`, `0`); issues `"ranked IF logic"` (`200`, `90` — top 15 inspected, all unrelated page-rank/chat/game/COBOL/UI issues).

## Primary Paper, VoR PDF & 2-Hop Citation Graph

- ***LMCS* `7(2:1)` VoR PDF** (`https://lmcs.episciences.org/1121/pdf`, 55 pages, extracted via macOS `PDFKit`):
  - Checked pp. 4, 25, 33, 34, 35. Page 35 confirms the verbatim conjecture and open question (and shows Figure 16–17 example `(7.1)` $\exists^1 z \forall^2 x/z \exists^3 y/z,x\, p(x,y,z)$ on $\{1,2\}$).
- **`Crossref`:** `10.2168/lmcs-7(2:1)2011` (`is-referenced-by-count=2`).
- **`OpenCitations` (`OCv2`) 1st-hop on `10.2168/LMCS-7(2:1)2011`:** HTTP `200`, **`9` records** (1 blank `2017`, 8 resolved DOIs):
  1. `10.1016/j.jal.2016.04.003` — Wenyan Xu, *"A cirquent calculus system with clustering and ranking"*, *J. Appl. Logic* 2016 (propositional axiomatization; `≤ 2` ranks axiomatizes propositional extended IF logic — no separation/second-order hierarchy result surfaced via `search_web`).
  2. `10.1093/jigpal/jzu020` — Wenyan Xu, *"A propositional system induced by Japaridze's approach to IF logic"*, *LJIGPL* 2014 (propositional axiomatization only).
  3. `10.1093/jigpal/jzaa022` — Giorgi Japaridze, *"Elementary-base cirquent calculus II: Choice quantifiers"*, *LJIGPL* 2020 (`CL17`, decidable choice-quantifier fragment).
  4. `10.1016/j.jal.2012.05.001` — Xu & Liu (branching recurrences).
  5. `10.1215/00294527-1731389` — Xu & Liu (parallel vs branching recurrences).
  6. `10.1093/jigpal/jzr043` — Xu & Liu (`CL6`).
  7. `10.2168/lmcs-11(3:1)2015` — Japaridze (`CL12`).
  8. `10.2168/lmcs-12(3:8)2016` — Japaridze (*clarithmetic I*).
  - (`OCv2` on `10.48550/arXiv.0906.2154`: `0`.)
- **`OCv2` 2nd-hop:**
  - `10.1016/j.jal.2016.04.003` (`n=3`), `10.1093/jigpal/jzu020` (`n=5`, 1 blank `2015`), `10.1093/jigpal/jzaa022` (`n=3`, 1 blank `2020`) — all point exclusively to:
    - `10.1007/s10849-024-09423-7` — Japaridze, *"A Propositional Cirquent Calculus for Computability Logic"*, *JLLI* Dec 2024 (`CL18`, propositional fragment).
    - `10.21146/2074-1472-2022-28-1-125-141` — Japaridze & Lamichhane, *"Cirquent Calculus in a Nutshell"*, *Logical Investigations* 2022 (informal overview of cirquent calculus / `CL5`).
- **Web searches (`search_web`, 10 queries):** Checked `0906.2154`, `Japaridze` `LMCS 2011`, `ranked IF logic` / `ranking depth` / `extended IF logic`, `IF logic` `Sigma_1^1` `Pi_1^1`, `metaselection`, `Xu 2014` (`jzu020`), `Xu 2016` (`j.jal.2016.04.003`), `Japaridze 2020` (`jzaa022`), `Japaridze–Lamichhane 2022`, and `Japaridze 2024` (`CL18`). **0 prior resolutions surfaced.**

## Near Misses

- **Wenyan Xu (*J. Appl. Logic* 2016, `10.1016/j.jal.2016.04.003`):** constructs a sound and complete propositional cirquent calculus with clustering and ranking, showing `≤ 2` ranks captures propositional extended IF logic (proof theory, not the first-order / second-order expressiveness separation of `0906.2154` p. 35).

## Disclosed Residuals

- **Unread full texts:** `Xu 2016` (`10.1016/j.jal.2016.04.003`), `Xu 2014` (`10.1093/jigpal/jzu020`), `Japaridze 2020` (`10.1093/jigpal/jzaa022`), `Japaridze–Lamichhane 2022` (`arXiv:2108.12552`), `Japaridze 2024` (`10.1007/s10849-024-09423-7`), and `LMCS` `2015`/`2016` Japaridze papers (note: `arXiv API` currently `429` — stopped without fetching `.src`).
- **Blank `OCv2` records:** `1` (`2017`) in 1st-hop, plus `1` (`2015`) on `Xu'14` and `1` (`2020`) on `Japaridze'20`.
- **Unexpanded fuzzy tails:** `LTS` (`ranked IF logic`: `3992`; `independence-friendly`: `227`), `GH issues` (`"ranked IF logic"`: `90`, top 15 inspected).
- **Rate-limited / gated APIs (not bypassed):** `arXiv API` (`429`, held off per `#343`/`#345`), `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
