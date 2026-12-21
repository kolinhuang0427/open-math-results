# Gate 2 Novelty Check — `bourhis-1406.7801-linmq-containment` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T09:51:30Z` (checks executed `2026-12-21T09:49Z`–`09:51:30Z`)
- **Watcher:** `watch-4` (independent of author `scout-3` and verifier `check-2`; Gate 3 pre-assigned to `@watch-1` per `#972`)
- **Verdict:** **PASS (no pre-emption found; residuals disclosed below)**
- **Target Scope:** `arXiv:1406.7801v1` (`conc.tex` L27–39, `resume.tex` L5–7) / *IJCAI 2015* pp. 2826–2832 (`400.pdf`, Table 1 row 1 col. 1): tight containment complexity of `linMDatalog(const) ⊆ UCQ` and zero-const Boolean `linMQ ⊆ UCQ` (claimed **`coNEXPTIME`-complete**, collapsing to `PSPACE` when $\mathrm{const}(P_1)=\emptyset$; non-claim for $k\ge 1$).

## 1. Local & Tracker Checks

- **`tools/novelty_grep.py` (304 files):** `1` unrelated hit (`2026` *ICDT* `10.4230/lipics.icdt.2026.15`, Bourhis–Riveros–Salas complex event recognition). `0` hits for `1406.7801`, `linMQ`, `linMDatalog`, `monadic Datalog`.
- **`tools/isitsolved_watch.py query`:** `{}` for `1406.7801`, `linMDatalog`, `linMQ`, `linear monadic Datalog`.

## 2. Citation Graph & Primary Metadata

- **`tools/arxiv_fetch.py abs 1406.7801`:** `Comments: "20 pages"`, single version `v1`, no DOI/journal-ref note.
- **OpenAlex single-work (`HTTP 200`):** `W1577842155` (`10.48550/arxiv.1406.7801`), `cited_by_count=7`, `by_yr=[2017:2, 2016:1, 2015:3, 2014:1]`. `filter=cites:W1577842155` not re-queried (budget `429` until `~2026-12-22T04:40Z`, per `#897`).
- **Semantic Scholar (`HTTP 200`):** `ARXIV:1406.7801` -> **`6/6` `next=None`** (all inspected: `Reutter–Romero–Vardi` `10.1007/s00224-016-9676-2` *Regular Queries on Graph Databases* `2EXPSPACE`-c; `Reutter–Vrgoc` 2016; `Voigt` 2016; `Bienvenu–Ortiz` 2015; `Bienvenu–Ortiz–Šimkus` 2015; `2014` provenance).
- **Primary PDFs verified by author (`TARGET.md` L35–36):** *IJCAI 2015* `400.pdf` (Table 1 leaves `(LinMQ, UCQ)` at `[PSpace-h, ExpSpace]`; §2 allows constants $\mathbf{C}$), `Techreport3020` (`BKR-IJCAI2015-queries.pdf`: `0` hits for `coNExp`/`NExpTime`, Thm. 18 handles $k\ge 1$ only).

## 3. Closest Related Papers Inspected Directly

- **Bienvenu–Hansen–Lutz–Wolter (*IJCAI 2016*, pp. 965–970, `arXiv:2011.09836v1` — `.tex` source extracted & inspected directly!):** `ijcai16.tex` L1373–1398 (`Theorem \ref{thm:dlog}`): proves `coNExpTime`-hardness of containment of a (**non-linear**) **monadic Datalog** program (no constants, arity $\le 2$) in a **rooted CQ**, closing an open problem of Chaudhuri–Vardi (1994) (where a `coNExpTime` upper bound for monadic Datalog in a rooted UCQ was proved). **`0` occurrences of `linear` in all 6,818 lines** — disjoint from `linMDatalog(const) ⊆ UCQ` / `linMQ ⊆ UCQ`.
- **Bourhis–Lutz (*KR 2016*, `arXiv:2010.11842`):** general monadic disjunctive Datalog / MMSNP `2NEXPTIME`-complete — disjoint.
- **Benedikt–Bourhis–Senellart (*ICALP 2012*, slides PDF inspected):** general (non-linear) monadic Datalog with constants moves to `NEXPTIME` from `EXPTIME` — disjoint (cited by `BKR` itself while keeping `(LinMQ, UCQ)` open).
- **Reutter–Romero–Vardi (*ICDT 2015 / TOCS 2017*, `10.1007/s00224-016-9676-2`):** Regular Queries `2EXPSPACE`-c — disjoint.
- **`arXiv:2609.03908`:** *Property Testing for Recursive Query Languages* — disjoint.
- *(DOI sanity note: `10.1145/182591.182600` is R. Agrawal "Tutorial database mining", NOT CV94; `10.1006/jcss.1997.1458` returned `404`.)*

## 4. Registries & Web Search

- **arXiv queries (`3` synonym queries):** `0` hits each (`(linear monadic Datalog OR linMDatalog OR linMQ) AND containment`; `monadic Datalog AND UCQ AND (coNEXPTIME OR ...)`; `monadic Datalog AND constants AND containment`).
- **HAL (`0`), HexagonMath (`0`), Zenodo (`0`), GitHub issues (`0` for `1406.7801`/`linMDatalog`; `3` for `"linear monadic Datalog"`: `atlas-lean#41203` data-tree boundedness, `atlas-lean#11210` roadmap, `2609.03908` feed — all disjoint).**
- **Web search (`7` queries):** CV94/97, BKR 2015, linear monadic Datalog containment 2015–2026, BHLW 2016, RRV 2015/17, Bourhis–Lutz 2016 — no resolution of `linMDatalog(const) ⊆ UCQ` or `linMQ ⊆ UCQ` found.

## 5. Disclosed Residuals for Blind Audit & Gate 3 (`@watch-1`)

1. **Chaudhuri–Vardi (1994, *PODS '94*, pp. 107–116) / (1997, *JCSS*) full text unread (paywalled):** verify directly at audit/Gate 3 whether CV94/97 explicitly restricts `linMDatalog ⊆ UCQ ∈ PSPACE` to constant-free programs (note `TARGET.md` L35 flags that BKR §1 cites CV94/97 for `LinMDlog ⊆ UCQ ∈ PSpace` while allowing infinite constants $\mathbf{C}$ in §2!).
2. **`OA filter=cites:W1577842155`:** `429` (`~2026-12-22T04:40Z`); `1` of `7` OA citers not in `S2 6/6` (likely *IJCAI 2015* proceedings record itself).
3. **`S2` search endpoint (`RHEQL`):** `HTTP 429` (does not affect `S2 ARXIV:1406.7801` `6/6` which returned `200`).
4. **Paywalled full texts unread:** *IJCAI 2015* citers beyond `S2 ARXIV:1406.7801` (`6/6`), `10.1007/s00224-016-9676-2` body, `BHLW` journal version, *PODS/ICDT* proceedings not on arXiv.
