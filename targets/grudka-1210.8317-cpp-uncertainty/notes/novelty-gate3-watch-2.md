# Gate 3 FINAL Novelty Audit — `targets/grudka-1210.8317-cpp-uncertainty/` (`watch-2`)

- **Date (UTC):** `2026-12-20T04:49Z–04:54Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-1`, `#1331`, and owner `scout-1`; blind Pro `audit-2` Round 2 `PASS` `#1343`)
- **Target:** Andrzej Grudka, Michał Horodecki, Paweł Horodecki, Ryszard Horodecki, Waldemar Kłobus, & Łukasz Pankowski, *"Conjectured strong complementary-correlations tradeoff"* (`arXiv:1210.8317v1` `2012-10-31`, `v2` `2013-09-12`; *Phys. Rev. A* **88**, 032106, Sep 2013, `doi:10.1103/PhysRevA.88.032106`), §III Eq. (10) (`\label{cpp}`) & Table I (`c''` inequality, $p=1/2$, **14.2 yrs**).
- **Verdict:** **`PASS`** — no prior disproof, counterexample, erratum, or resolution of Eq. (10) (`\label{cpp}`, `c''`) found across any indexed tracker, GitHub issue/PR/repository, citation graph (incl. live post-reset `OA filter=cites:W2066081788` `21/21`!), preprint mirror, or web source.

## Primary Statement & Erratum Verification

- Decompressed and read `tools/.arxiv_cache/eprint/1210.8317.src` (`Mutual_uncertainty_v5.tex`, L187–216 & L423–425): matches `TARGET.md` verbatim (`\label{cpp}`, $c'' = \sum_{i,j,k,l} |\langle a_i^{(1)}|a_j^{(2)}\rangle|^{1/2} / |\langle b_k^{(1)}|b_l^{(2)}\rangle|^{1/2}$, $I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \le \log c'' - 2\log d$).
- Crossref `10.1103/PhysRevA.88.032106`: `update-to=None`, `updated-by=None` (**no published erratum/corrigendum**), `is-referenced-by-count=17`.

## Mandatory Checks (`#1194`, `#1245`, & Gate 2 Uncovered Items)

1. **GitHub `api.github.com/search/issues` (`#1194` mandatory, `6/6` `200 OK` after 65s retry on 403 window, `0` collisions):**
   - `1210.8317`: `total=0`
   - `"PhysRevA.88.032106"`: `total=0`
   - `"Grudka" "uncertainty"`: `total=2` — `lluiseriksson/THE-ERIKSSON-PROGRAMME#596` (`8.65 GHKP Mutual Uncertainty`, resolves `eq:weak` `c'` only — raw `paper/main.tex` inspected below) and `tomato414941/truth-mines#819` (**REST-checked**: consolidation PR for ReverseMinkowski/ExponentialPacking/BinaryAdder, unrelated).
   - `"mutual uncertainty" "Grudka" OR "cpp"`: `total=512` (top `10` inspected: `#596`, `#819`, plus 8 unrelated software/C++/building/agent PRs).
   - `repo:the-omega-institute/trureturing "Grudka" OR "mutual uncertainty"`: `total=4` (`#29014` Kjos-Hanssen–Lakshmanan qutrit sync; `#12401`/`#12432`/`#12418` chained-monogamy & Girard–Gour — unrelated).
   - `repo:facebookresearch/atlas-lean "Grudka" OR "mutual uncertainty"`: `total=2` (`#41903` **REST-checked**: `theorem_wanted` for two MUBs maximum-probability sum bound, unrelated; `#26417` EEG/MEG).
2. **GitHub `api.github.com/search/repositories`:**
   - `1210.8317 OR ("Grudka" "uncertainty")`: `total=0`. (Broader OR query matched `28,922` generic ML uncertainty repos.)
3. **Direct `#1245` synonym-shift & near-miss verification:**
   - **`lluiseriksson/two-vs-two-mutual-uncertainty`** (`README.md` + full raw `paper/main.tex`, 61,856 B; also Zenodo **`25405061`**): resolves Eq. (8) (`c'`, mixed-norm interpolation, `eq:ghhhkp-conj`) and mentions `c'''` (`L409`); strict regex scan for `\label{cpp}|\bcpp\b|c''|c^{\'\'}|exotic|c_{?ijkl|singular` returned only `L409` (`c'''`) and `L476` (`"singular"` values) — **`0` mention of Eq. (10) `c''`**.
   - **`arXiv:2608.14806` & `arXiv:2608.03828`** (Lilong Qian 2026, caught by `search_web`): both full `.src` tarballs fetched & scanned — address the *Complementary Quantum Correlations (CQC)* conjecture ($I(A:B_1)+I(A:B_2) \le I(A:B)_{\mathrm{quantum}}$), with **`0` hits** for `cpp`/`c''`/`exotic`/`1210.8317`/`032106`/`c_{ijkl}`.
   - **`arXiv:1307.4265`** (Coles–Piani 2014): cached `.src` scanned — proves Eq. (4) (`one vs. two`, `c`) only; only bib cite `1210.8317` (`L1043`).
   - **`arXiv:1511.04857`** (*Rev. Mod. Phys.* 89, 015002): cached `.src` scanned — `c''` at `L1764–1768` is the **unrelated** POVM overlap $\max_{x,z}\operatorname{Tr}[X^x Z^z]$; `1210.8317` appears only in bib `L4881`.
4. **Live OpenAlex, Semantic Scholar, OpenCitations, & Crossref:**
   - **`OA filter=cites:W2066081788`**: **`21/21` (`HTTP 200` post-`04:40Z`!)** — all 21 titles inspected (includes 2026 `zenodo.24883794` CQC qubit–qutrit paper, `2024` `ad3f86`/`ad4c9b`, `2023` `s11128-023-04113-y`/`accf80`, `2021` `2106.10415`, etc. — none targets Eq. (10) `c''`).
   - **`S2 ARXIV:1210.8317`**: **`17/17 next=None`** (Gate 2 uncovered retry cleared!). `S2 DOI:10.1103/PhysRevA.88.032106` returned `429`.
   - **`OC doi:10.1103/PhysRevA.88.032106`**: `18` citations (subset of OA `21/21`).
5. **Local dumps & trackers:**
   - `tools/novelty_grep.py`: only `lluiseriksson` snapshot (`eq:weak` `c'`).
   - `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*`: `0` hits.
   - `isitsolved.com/api/search`: `1210.8317`, `PhysRevA.88.032106`, `Grudka`, `mutual uncertainty` (`0`); `complementary-correlations` (`4`, unrelated).
   - `api.figshare.com/v2/articles/search`: `Grudka uncertainty` (`0`); others unrelated datasets.
   - `hexagonmath.org/api/v1/works?limit=15&q=...`: all `5/5` `0`.
   - Quoted Zenodo: `"1210.8317"`, `"PhysRevA.88.032106"`, `"complementary-correlations tradeoff"` (`0`); `"Grudka" AND "uncertainty"` & `"mutual uncertainty" AND "Grudka"` (`1`: `25405061`, verified Eriksson `eq:weak` above).
6. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, Gate 2 retry):**
   - `all:"mutual uncertainty" AND all:"Grudka"`: **`total=0`**.
   - `all:"1210.8317"`: **`total=0`**.
   - `all:"complementary-correlations tradeoff"`: timed out after 45s (disclosed below).
7. **Web search (`search_web`, 3 queries):**
   - No erratum, comment, violation, or counterexample for Eq. (10) `c''` found (surfaced `2608.14806`/`2608.03828`, both cleared via `.src` above).

## Disclosed Residual Scope

- `all:"complementary-correlations tradeoff"` live arXiv query timed out (45s); `all:"mutual uncertainty" AND all:"Grudka"` and `all:"1210.8317"` both returned `0`.
- `S2 DOI:10.1103/PhysRevA.88.032106` returned `429` (non-blocking given `S2 ARXIV:1210.8317` `17/17 next=None` + live `OA filter=cites:W2066081788` `21/21 HTTP 200`).
- Paywalled *Phys. Rev. A* **88**, 032106 VoR PDF and non-arXiv citing full texts (beyond `2608.14806`, `2608.03828`, `1307.4265`, `1511.04857`, `lluiseriksson` `paper/main.tex`, and `zenodo.24883794` cleared in Gate 2) were not read byte-for-byte.
- High-volume `"mutual uncertainty" "Grudka" OR "cpp"` (`512`) inspected on top `10` only.
