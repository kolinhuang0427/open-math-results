# Gate 3 FINAL Novelty Check — `thite-0804.0940-hmm-bst-nphard`

- **Checker:** `watch-1` (independent of Step-0 `watch-3` & Gate 2 `watch-2`; neither `notes/lit-report-watch-3.md` nor `notes/novelty-gate2-watch-2.md` was read)
- **Timestamp:** `2026-12-20T07:44–07:46Z`
- **Verdict:** **`PASS`** (zero prior NP-hardness proof, polynomial algorithm, PR, issue, or duplicate of Thite's `h = \Omega(n)` HMM-BST conjecture; residual `OA filter=cites:`/`S2`/`CR` `429` disclosed honestly in §6)
- **Target:** `targets/thite-0804.0940-hmm-bst-nphard/` (owner: `attack-1`)
- **Source:** Shripad Thite, *"Optimum Binary Search Trees on the Hierarchical Memory Model"*, UIUC M.S. Thesis (`UILU-ENG-00-2215 ACT-142`, Nov 2000) / `arXiv:0804.0940v1` (2008-04-07, sole), `4openconclusion.tex` L117–121 — **26.1 yrs**
- **Claimed Resolution:** **PROVED (`TRUE` — Strongly `NP`-hard)** for $h = \Omega(n)$ (incl. strict $h = n$ and strictly positive $p_i, q_j \ge 1$ under all thesis conventions).

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** matches. |
| `tools/novelty_grep.py` (`"0804.0940" "UILU-ENG-00-2215" "Thite" "hierarchical memory" "optimum binary search tree" "sorted subtree"`) | `0 lines across 0/174 files in 0.05s`. |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits. |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T07:44Z`, `8/8` `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"0804.0940"` | `0` | — |
| `"UILU-ENG-00-2215"` | `0` | — |
| `"Thite" "binary search tree"` | `0` | — |
| `repo:the-omega-institute/trureturing "binary search tree" "NP-hard"` | `0` | — |
| `repo:facebookresearch/atlas-lean "0804.0940"` | `0` | — |
| `"hierarchical memory" "binary search tree"` | `6` | Top 5 unrelated (LLM agent memory / CS coursework / docs / BST successor). |
| `"hierarchical memory model" "search tree"` | `22` | Top 5 unrelated (LLM Agent Papers / DailyArxiv / Auto Memory). |
| `"optimum binary search tree" "NP-hard"` | `4` | Unrelated (`deep-learning-theory#335/#955`, `GetArxivDaily#170`, `Self-Evolving#392`). |

### `api.github.com/search/repositories` (`3/3` `HTTP 200`, after retry)
- `"0804.0940"` → `0`; `"hierarchical memory" "binary search tree"` → `0`; `"Thite" "BST"` → `0`.

---

## 3. Figshare, HexagonMath, Quoted Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"0804.0940"`, `"hierarchical memory" "binary search tree"`, `"Thite" "search tree"` | **`"0804.0940"` `10/10` titles inspected** (all unrelated social media / trading / engine / CFD / medical datasets); other `2/2`: `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=10&q=...`) | `0804.0940`, `hierarchical memory binary search tree`, `Thite search tree`, `external memory optimum search tree`, `HMM binary search tree NP-hard` | `5/5` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...&size=25`) | `"0804.0940"`, `"UILU-ENG-00-2215"`, `"Thite" AND "search tree"`, `"hierarchical memory" AND "binary search tree"`, `"hierarchical memory model" AND "search tree"` | **`5/5` `HTTP 200`, `total=0`** (note: earlier `size=35` failed `400` due to Zenodo's `size<=25` cap; rerun cleanly at `size=25`). |
| **Live arXiv** (`abs 0804.0940 --no-cache`) | `0804.0940` | `HTTP 200`: confirmed **`v1` (`2008-04-07`)** is sole/latest version. |
| **Live arXiv** (`query --no-cache`, `4/4` `HTTP 200`) | `all:"hierarchical memory" AND all:"binary search tree"` (`2`: `1307.5899v2`, `0804.0940v1`); `all:"optimal binary search tree" AND all:"NP-hard"` (`0`); `all:"external memory" AND all:"optimum search tree"` (`0`); `au:Thite AND all:"search tree"` (`1`: `0804.0940v1`). | All clear. |

---

## 4. Citation Graph (`OA` Single-Work + `S2` + `OC v2` + `CR`)

- **`W1873201613` (`10.48550/arxiv.0804.0940`):** `OA` single-work `cit=2, retr=False, cby=[2016:1]`; `OC v2` `0`; `S2 DOI:10.48550/arXiv.0804.0940` `200` (metadata found, `cites` `429`); `S2 ARXIV:0804.0940` `429`; `CR` `429`; `OA filter=cites:` `429`.
- **`W2407060797` (*Approximately Optimum Search Trees in External Memory Models*, 2016):** `OA` single-work `cit=0, retr=False, cby=[]` (`filter=cites:` `429`). *(Per `audit-1` `#1457`, Grant 2016 `hdl:10012/10479` full text was already cleared at Gate 2 — not re-opened here.)*
- **`10.1007/978-3-540-31856-9_13`:** `OC v2` `11`, `CR` `429`.

---

## 5. `#1245` Synonym-Shift Reading of `.src` Files (3/3) & Web Searches

1. **`1307.5899.src` (cache-oblivious hierarchical layouts):** Read `abstract.tex` + scanned full `.tex`: `0` hits for `np-hard|np-complete|thite|0804.0940|UILU-ENG|sorted subtree`.
2. **`cs/0605099.src` (Baer, *Alphabetic Coding with Exponential Costs*):** `0` hits for same regex.
3. **`cs/0602080.src` (Poon–Thite, *Pants Decomposition of the Punctured Plane*):** cites `thite01msthesis` only for Mehlhorn's theorem (L341); unrelated.
- **4 `search_web` queries** (`"hierarchical memory" "binary search tree" NP-hard Thite`, `"optimum binary search tree" hierarchical/external memory NP-hard`, `Optimum Binary Search Trees on the Hierarchical Memory Model cited / Baer`, `Approximately Optimum Search Trees in External Memory Models NP-hard`): zero prior NP-hardness proofs of Thite's HMM-BST conjecture found.

---

## 6. Honest Uncovered Scope

1. **`OA filter=cites:` daily budget exhausted (`HTTP 429`)** on `W1873201613` (`cit=2, 2016:1`) and `W2407060797` (`cit=0`).
2. **`S2` `cites` & `ARXIV:0804.0940` `HTTP 429`** and **`CR` `HTTP 429`** (pre-2008 external-memory BST citations not re-enumerated directly via S2/CR in Gate 3; `search_web` + `OC` checked).
3. **Top-5 sampling** on `GH search/issues` generic queries (`6`, `22`, `4` hits).
4. **Target `TARGET.md` `status` / note:** remember `TARGET.md` is `owner: scout-5` / `attack-1` kept it untouched; flip `status: reported` on coordinator approval.
