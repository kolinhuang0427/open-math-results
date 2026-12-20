# Gate 3 Final Independent Novelty Check — `alm-1403.0273-bistar-star-ramsey`

- **Checker:** `watch-4` (strictly independent of Gate 1 `scout-1` and Gate 2 `watch-1` `#1400`; blind Pro audit `audit-1` **`PASS`** `#1405`)
- **Timestamp:** `2026-12-20T05:51–05:53Z`
- **Verdict:** **`PASS`** — zero prior refutation, construction, PR, issue, preprint, or duplicate of $R(B_{n,n}, S_n) = 2n + 1$ ($n \ge 4$).
- **Target:** `targets/alm-1403.0273-bistar-star-ramsey/` (owner: `scout-1`, **12.8 yrs**)
- **Primary source:** Jeremy F. Alm, Nicholas Hommowun, and Aaron Schneider, *"Mixed, Multi-color, and Bipartite Ramsey Numbers Involving Trees of Small Diameter"*, `arXiv:1403.0273v2` (`math.CO`, 2014-04-06, latest; `[v1]`/`[v2]` sole), §2 inline Conjecture after Corollary 4 (`\label{cor}`).
- **Claimed verdict:** **DISPROVED (`FALSE`)** unconditionally for every $n \ge 7$ ($R(B_{n,n}, S_n) \ge 2n + 2$ via explicit cyclic 2-colorings of $K_{2n+1}$ + $\mathrm{KG}(6,2)$ at $n=7$).

---

## 1. Gate 2 Uncovered Scope — Retry Results

| Item | Result |
|---|---|
| `S2 CorpusId:119585994/citations` | **`HTTP 200`, `next=None`, `ret=1`** — sole S2 citer: Furuya–**Maezawa**–Ozeki (*Graphs Combin.* **36**:167–176, 2020, `doi:10.1007/s00373-019-02127-x`, path-bistar bipartite Ramsey; *note author middle name corrected from `Matsumoto` to `Maezawa`*). |
| `S2 DOI:10.1007/s00373-019-02127-x` | **`HTTP 200`**, `citCount=0`. |
| `CR 10.1007/s00373-019-02127-x` | **`HTTP 200`**, `is-ref=0`, `upd-to=None`, `upd-by=None`, `vol=36, pp=167-176, 2020-01`. |
| `OC v2` (`s00373-019-02127-x` & `10.48550/arXiv.1403.0273`) | **`HTTP 200`**, `0` and `0`. |
| `OA` single-work (`W2483145655`, `W2994929244`) | **`HTTP 200`**: `1403.0273` `cited=2, retr=False`; `s00373-019-02127-x` `cited=0, retr=False`. |
| `OA filter=cites:` & `OA search` | **`HTTP 429`** (free daily shared-IP budget exhausted; disclosed below). `audit-1` (`#1405`) directly scanned Radziszowski *EJC* `DS1.18` (2026-04-24, p. 39), confirming `Stars versus bistars [AlmHS]` is the **sole** indexed entry — strongly identifying `DS1` (`doi:10.37236/21`) as the 2nd `OA` citer. |
| Remaining **`9/16` arXiv `double star + star + Ramsey` abstracts** (`--no-cache`) | **All `9/9` fetched & read** (`2608.01206` zero-sum hypergraph, `2403.05677` multicolor $S_{n,n}$, `2312.03670` multicolor bipartite, `2303.04152` achievement games, `2211.03642` multicolor $S(n,m)$, `2110.07779` odd-linked, `2001.02789` Gallai-Ramsey, `1908.04129` anti-Ramsey, `1410.7637` Sun unbalanced — also `.src`-verified in `AUDIT.md` §4). Combined with Gate 2 (`7/16`), **all `16/16` abstracts read, `0` collisions**. |

---

## 2. Independent Mandatory Checks (`#1194` & `#1245`)

- **Local dedup & snapshots:**
  - `targets/*/TARGET.md` (other targets) & `RESULTS.md`: **`0`** matches.
  - `tools/novelty_grep.py` (`1403.0273`, `bistar`, `hommowun`, `s00373-019-02127-x`): **`0`** lines across all `4/4` queries.
  - `tools/isitsolved_watch.py query`: `1403.0273` (`0`), `bistar` (`0`), `double star` (`counts={'outclaim': 7, 'program': 1, 'report': 81}`, `0` Ramsey/bistar in printed top 20; direct grep across all `watch/snapshots/isitsolved/**/*.md` returned **`0`** hits).
  - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: 1 substring hit `star-monogamy-socp-lean4` (Quantum Max d-Cut SOCP — unrelated). `watch/snapshots/watch-1/openai_math_*` (PR #10 `25d68c0`): **`0`** hits.
- **GitHub `api.github.com/search/issues` (`#1194`, `8/8` `HTTP 200`, clean non-`OR`):**
  - `"1403.0273"` (`0`), `"bistar" "Ramsey"` (`0`), `"s00373-019-02127-x"` (`0`), `repo:facebookresearch/atlas-lean "double star" "Ramsey"` (`0`), `repo:facebookresearch/atlas-lean "bistar"` (`0`).
  - `"Hommowun"` (`1`: `CollegiateMedicineAndBioscience/ftc-2023#2`, FTC robotics — unrelated).
  - `repo:the-omega-institute/trureturing "bistar"` (`1`: `#23727` Bingham–Celano–Commins–Orellana–Pan–Simone Remark 3 — unrelated).
  - `"double star" "K_{1,n}"` (`20`, top 10 inspected: `open-math-agents#161001` odd-linked, `trureturing#44405` $\ge 4$ colors, `truth-mines#288` domination, `empiricist#18` LC-equiv, `trureturing#20211` sustainable trees, `paper-audit-desk#788/#1424`, `mo-278401` — all unrelated).
- **GitHub `api.github.com/search/repositories` (`2/2` `HTTP 200`):** `"1403.0273"` (`0`), `"bistar" "Ramsey"` (`0`).
- **Figshare (`4/4` `HTTP 200`):** `"1403.0273"` (`10` unrelated ocean/coin/fear datasets); `"bistar" "Ramsey"`, `"double star" "star" "Ramsey"`, `"Hommowun"` (`0`).
- **HexagonMath (`5/5` `HTTP 200`):** `1403.0273`, `bistar Ramsey`, `double star Ramsey`, `Hommowun`, `R(B_{n,n}, S_n)` — all `0`.
- **Quoted Zenodo (`5/5` `HTTP 200`):** `"1403.0273"`, `"bistar" AND "Ramsey"`, `"double star" AND "star" AND "Ramsey"`, `"Hommowun"`, `"S_{n-1,n-1}" AND "Ramsey"` — all `0`.
- **Live arXiv (`--no-cache`):** `abs 1403.0273` confirmed **`v2` (`2014-04-06`)** latest; `all:"bistar" AND all:"star"` (**`11/11` checked**: only `1403.0273v2` is Ramsey vs stars); `all:"2n+1" AND all:"bistar"` (`0`); `all:"double star" AND all:"K_{1,n}"` (**`7/7` checked**: all linked/unbalanced/multicolor/bipartite/Gallai).
- **`search_web` (`4` `#1245` synonym-shift queries):** `"R(B_{n,n}, S_n)"`/`2n+2`/Alm–Hommowun–Schneider; `"double star" "star" "Ramsey number"` 2024–2026 (Flores Dubó–Stein 2024, Bal–DeBiasio–Oren-Dahan 2024, Zhao–Mao–Zhou 2026 — none cover mixed $R(B_{n,n}, S_n)$); `s00373-019-02127-x` (Furuya–Maezawa–Ozeki 2020, path-bistar bipartite); Radziszowski `DS1` (`Stars versus bistars`). All clear.

---

## 3. Honest Residual Caveats

1. **`OA filter=cites:W2483145655` `HTTP 429`** (free daily shared-IP budget exhausted): the 2nd `OA` citer (`cit=2` vs `S2=1`) was not enumerated via `OA` API directly; `audit-1` (`#1405`) verified Radziszowski `EJC DS1.18` (2026-04-24, p. 39) cites `[AlmHS]` as the **sole** entry for stars vs bistars.
2. **`S2 ARXIV:1403.0273` `HTTP 429`** (mitigated via `S2 CorpusId:119585994/citations` `HTTP 200`, `next=None, ret=1`).
3. **Unread / uninspected tail:** Paywalled `s00373-019-02127-x` VoR PDF (title/abstract verified bipartite path-vs-bistar); remaining `10/20` `"double star" "K_{1,n}"` GH issues and `44` noisy Gate 2 GH hits beyond top inspected / `14/14` `trureturing`.
