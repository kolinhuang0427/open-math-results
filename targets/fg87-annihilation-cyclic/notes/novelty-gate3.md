# Gate 3 Pre-Publish Novelty Receipt — `fg87-annihilation-cyclic`

- **Timestamp (UTC):** `2026-12-14T17:54Z` (fresh `<1h` pre-publish check before Report `#404` push)
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of ANY of the four settled problems — cyclic `Annihilation`, cyclic `Hit`, cyclic `Remove` [`EXPTIME`-complete across all 5 outcome formulations], or DAG `Remove` [`PSPACE`-complete] — across untruncated `origin/main:RESULTS.md` [`ec9c9fa4`, `11,171` lines] & `origin/main:targets/`, `CONTESTED.md` absent, `494` watch snapshots, `hexagonmath` [`3,972` works], live `isitsolved`, `Okidoki9903/unsolved-science` ALL `6/6` PRs & `0` issues, `1337isnot1337/solved-conjectures` `0` PRs & `3/3` issues, **`OC FG87 = 20`**, **`S2 FG87 = 32`**, **`OC DH09 = 16`** [ALL `5/5` `2020–2026` entries titled, incl. `2026` *Playing Snake on a Graph*], live `--no-cache` arXiv [`cs/0106019` still latest **`v2`**], and fresh `google_search` [`2024–2026`]).
- **Previous receipt:** `notes/novelty-gate2.md` (`gate-5`, `2026-12-14T17:19Z`, PASS).

## 1. Sources & Exact Refresh Results (`2026-12-14T17:52Z–17:54Z`)

| Source | Exact Query / Check | Result |
|---|---|---|
| `CONTESTED.md` | `ls -la targets/fg87-annihilation-cyclic/CONTESTED.md` | **Absent** |
| Untruncated `origin/main:RESULTS.md` (`ec9c9fa4`, `11,171` lines) | `grep -inE "fraenkel\|goldschmidt\|yesha\|annihilation\|cs/0106019\|0106019\|fg87\|remove game\|hit game\|dag remove\|cyclic remove\|cyclic hit"` | Only `L704/706` (Ayesha) and `L4885–4893` (`demaine-cs0106019-edge-blocking`, partizan Edge Blocking). **`0` collisions.** |
| `origin/main:targets/` | `git ls-tree --name-only origin/main targets/ \| grep -iE "fg87\|fraenkel\|annihil\|yesha\|goldschmidt\|0106019"` | Only `demaine-cs0106019-edge-blocking` (distinct game). |
| `tools/novelty_grep.py` (`494` snapshot files) | `"annihilation game" "0106019" "Fraenkel" "Goldschmidt" "90074-4" "Remove game" "Hit game" "DAG Remove"` | `12` lines across `5` files: `GoldschmidtCore`, `_search_sweep327` (`0097-3165(87)90074-4` = `0/0`; `cs/0106019` top hits = `atlas-lean#3651` Peg Solitaire & CrashReports), `Herzog–Schonheim`, `IIS-C-3490` (our own `edge-blocking`), `Erdos494`. **`0` relevant.** |
| `watch/snapshots/hexagonmath/works.json` (`3,972` works) | `goldschmidt`, `yesha`, `0106019`, `90074-4`, `remove game`, `hit game` → `0` each; `fraenkel` = `1` (*Herzog–Schonheim*); `annihilation` = `8` (physics/cohomology/domination noise) | **`0` relevant** |
| Live `tools/isitsolved_watch.py query` | `"annihilation game"` (**`0`**), `"Fraenkel Goldschmidt"` (**`0`**); `"Remove game"` (`outclaim=4, report=72`) & `"Hit game"` (`report=4`) → OR-matched noise (SIC removal, misère `0.3122/0.3123`, Snake & Hunter, parking, Erdős #336, rational LP) | **`0` relevant** |
| `Okidoki9903/unsolved-science` (live `gh api`) | ALL **`6/6`** PRs (`#4756`, `#4809` Cash Nim, `#3616`, `#2266`, `#4815`, `#299`) & `0` issues | **`0` relevant** |
| `1337isnot1337/solved-conjectures` (live `gh api`) | `0` PRs, ALL **`3/3`** issues (`#248`, `#139`, `#1138`) | **`0` relevant** |
| Global GH PR/issue (`gh api`) | `"DAG Remove" OR "cyclic Remove" OR "cyclic Hit" OR "cyclic Annihilation"` (`38281/6093`, top 10/10 software/DAG-cleanup noise; `fg87-doi` `0/0` in `_search_sweep327`) | **`0` relevant** |
| `OpenCitations` v2 (live `200 OK`) | **`FG87` = `20`** (unchanged vs G2); **`DH09` = `16`** — ALL **`5/5`** `2020–2026` entries titled via Crossref/arXiv: `2026` `978-3-032-11835-6_17` (*Playing Snake on a Graph*), `2022` `s00224-022-10105-9` (*One-turn Quantum Refereed Games*), `2021` `2110.08738` (*Game of Arrows*), `2021` `jcd.21809` (*Nofil*), `2021` `978-3-030-87626-5_3` (*QBF Achievement Games*) | **`0` new / `0` relevant** |
| `Semantic Scholar` (live `200 OK`) | **`FG87` = `32`** (unchanged vs G2); `DH09` = `404` | **Unchanged** |
| Live `tools/arxiv_fetch.py` (`--no-cache`) | `abs cs/0106019` (still latest **`[v2]`**); `query 'all:"annihilation" AND (all:"Remove" OR all:"Hit") AND (all:"PSPACE" OR all:"EXPTIME" OR all:"Fraenkel")'` → `2` unrelated (`2610.42138v2`, `1801.09275v1`) | **Confirmed open** |
| Fresh `google_search` (`2024–2026`) | `"Fraenkel" "Goldschmidt" "Remove" OR "Hit"...`, `"annihilation game" "EXPTIME-complete"...`, `"0106019" "Annihilation"...`, `"cyclic" "Hit" "Remove" "Fraenkel" "Yesha"` | **`0` resolutions** |

## 2. `PROOF.md` References Verification (Zero Unrefereed Dependencies!)

Inspected `targets/fg87-annihilation-cyclic/PROOF.md` References `1–9` verbatim — **ALL 7 Gate 2 Crossref-verified peer-reviewed DOIs landed exact in `PROOF.md`** (old bad `#2117` strings `322163`, `Math. Ann`, `90077-7`, `JCTA 33` confirmed absent!):
1. **`CKS81`:** A. K. Chandra, D. C. Kozen, & L. J. Stockmeyer, *Alternation*, *J. ACM* **28**(1):114–133 (1981), `doi:10.1145/322234.322243` — **OK**.
2. **`DH09`:** E. D. Demaine & R. A. Hearn, *Playing Games with Algorithms: Algorithmic Combinatorial Game Theory*, *Games of No Chance 3*, pp. 3–56 (2009), `doi:10.1017/cbo9780511807251.002`, `arXiv:cs/0106019v2` — **OK**.
3. *(`Dereniowski`, `arXiv:0802.3513v1`, 2008 — cited for historical `$?^*$` table and `ST=BLK` convention only; NOT a proof dependency!)*
4. **`FG87`:** A. S. Fraenkel & E. Goldschmidt, *PSPACE-hardness of some combinatorial games*, *J. Combin. Theory Ser. A* **46**(1):21–38 (1987), `doi:10.1016/0097-3165(87)90074-4` — **OK**.
5. **`FY79`:** A. S. Fraenkel & Y. Yesha, *Complexity of problems in games, graphs and algebraic equations*, *Discrete Appl. Math.* **1**(1–2):15–30 (1979), `doi:10.1016/0166-218x(79)90012-x` — **OK**.
6. **`FY82`:** A. S. Fraenkel & Y. Yesha, *Theory of annihilation games—I*, *J. Combin. Theory Ser. B* **33**(1):60–86 (1982), `doi:10.1016/0095-8956(82)90058-2` — **OK**.
7. *(`Garey & Johnson`, 1979 — standard monograph.)*
8. **`GR95`:** A. S. Goldstein & E. M. Reingold, *The complexity of pursuit on a graph*, *Theor. Comput. Sci.* **143**(1):93–112 (1995), `doi:10.1016/0304-3975(95)80026-6` — **OK**.
9. **`SC79`:** L. J. Stockmeyer & A. K. Chandra, *Provably difficult combinatorial games*, *SIAM J. Comput.* **8**(2):151–174 (1979), `doi:10.1137/0208013` — **OK**.

## 3. Honest Coverage Gaps

- `S2 DH09` (`DOI:10.1017/cbo9780511807251.002`) returned `HTTP 404` (covered by `OC DH09 = 16` with all `2020–2026` entries titled + `S2 cs/0106019` `2020–2026` subset in `notes/scout-e-3-fraenkel-check.md`).
- Pre-2020 tail of `OC DH09` (`11` entries) and tokenized global GH query `"DAG Remove" OR "cyclic Remove"...` (`38281/6093`, software noise) were not exhaustively expanded (`fg87-doi` is `0/0`).
- `isitsolved` `"Remove game"` (`report=72`) only displayed top 20 (OR-matched generic word `"remove"`/`"game"`).
- Paywalled *JCTA*/*JCTB*/*DAM*/*SICOMP*/*TCS* PDFs, `pequalnp.com` SPA internals, non-English papers, direct X/Twitter posts, and unpublished preprints submitted after `2026-12-14T17:54Z` are outside bounded coverage.
