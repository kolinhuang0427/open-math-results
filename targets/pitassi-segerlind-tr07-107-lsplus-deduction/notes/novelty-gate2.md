# Gate 2 Novelty Receipt — `pitassi-segerlind-tr07-107-lsplus-deduction`

- **Checked UTC:** `2026-12-11T23:54:20Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior counterexamples or resolutions found across checked sources)
- **Exact Target:** Pitassi & Segerlind (`ECCC TR07-107`, Oct 25, 2007, §3.5 pp. 14–15 & §7 p. 32; *SODA 2009* `DOI:10.1137/1.9781611973068.40`; *SIAM J. Comput.* 41(1):128–159, 2012, `DOI:10.1137/100816833`): disproof of $\mathrm{LS}_+$ rank-efficient deduction and tree-size/rank tradeoff for arbitrary derivations and point eliminations via $I_{m+2,m}$ and $\sum_{j=1}^m Y_j \le m-1$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 391 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-107" "100816833" "Segerlind" "LS_+" "Lovasz-Schrijver" --max-per-file 5 --max-total 20`
   - Result: `8` lines across `3/391` files — only unrelated `beame-segerlind-tr05-053-semantic-lsk-oracle` and `segerlind-cs0701054-obdd-random-3cnf`. **0 hits for `TR07-107` or `LS_+` deduction.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR07-107"`, `"100816833"`, `"Segerlind"`.
   - Result: `counts={}` on all three queries.
3. **ECCC Primary Report Page:**
   - URL: `https://eccc.weizmann.ac.il/report/2007/107/` (fetched `2026-12-11T23:53Z`; confirms standard TR07-107 listing, `4092` downloads, sole author Nathan Segerlind in TR version).
4. **Citation Tracking (Semantic Scholar + OpenAlex + Gate 1/3 OpenCitations `35`):**
   - **SICOMP 2012 (`DOI:10.1137/100816833`):** OpenAlex `W1981949200` `cited_by_count=37`; Semantic Scholar `paperId=f35d43396a53bd6a8f7b9dc36e727f8e36530400` **`citationCount=54` — full `54/54` citers retrieved and keyword-filtered** (`deduction|lovasz|lovász|ls+|ls_+|tradeoff|trade-off|rank|tree-like|schrijver|sherali`) -> `19` hits, all checked by title/abstract:
     - `2026` `arXiv:2602.16810` (*Separations above TFNP from Sherali-Adams Lower Bounds*, Fleming–GMI)
     - `2021` `10.1145/3406325.3451080` (*Automating algebraic proof systems is NP-hard*)
     - `2019` `10.1561/0400000086` (*Semialgebraic Proofs and Efficient Algorithm Design*, Fleming–Kothari–Pitassi)
     - `2019` `10.1145/3337787` (*Representations of Monotone Boolean Functions by Linear Programs*)
     - `2018` `arXiv:1811.01351` (*Size-degree trade-offs for sums-of-squares and positivstellensatz proofs*, Atserias–Hakoneniemi)
     - `2018` `arXiv:1802.05266` (*Circular (Yet Sound) Proofs in Propositional Logic*)
     - `2015` `10.1007/s10878-013-9662-4` (*Rank bounds for a hierarchy of Lovász and Schrijver*, Worah)
     - `2015` `arXiv:1504.01656` (*Tight Size-Degree Bounds for Sums-of-Squares Proofs*, Lauria–Nordström)
     - `2015` `arXiv:1502.03974` (*A Note on Semi-Algebraic Proofs and Gaussian Elimination over Prime Fields*, Atserias)
     - `2013` `10.1109/CCC.2013.21` (*LS+ Lower Bounds from Pairwise Independence*, Tulsiani–Worah)
     - `2011` `10.1002/9780470400531.EORMS0479` (*Lovász–Schrijver Reformulation*)
     - `2010` `arXiv:1007.1283` (*Integrality Gaps... for Knapsack*)
     - `2009` `arXiv:0912.0568` (*Hardness amplification in proof complexity*, Beame–Huynh)
     - `2009` `10.1145/1536414.1536456` (*Sherali-Adams relaxations of the matching polytope*)
     - `2009` `10.1016/j.tcs.2009.01.002` (*Tight rank lower bounds for the Sherali-Adams proof system*)
     - `2007/2013` `10.1007/s00037-012-0049-1` (*Rank complexity gap for Lovász-Schrijver and Sherali-Adams proof systems*, Dantchev–Martin)
     - `2009` `phd/ethos/Rhodes09` (*Rank lower bounds in propositional proof systems based on integer linear programming methods*, Durham E-Thesis)
     - **0 hits claiming an $\mathrm{LS}_+$ rank-efficient deduction or derivation tree-size/rank counterexample.**
   - **SODA 2009 (`DOI:10.1137/1.9781611973068.40`):** OpenAlex `W329070300` `cited_by_count=11`; S2 `404`.
5. **GitHub (`gh search code`):** `"TR07-107"`, `"100816833"` -> only our repo's `buresh-oppenheim-2006-gc-rank-treelike` bibliography citation + numeric biology/chemistry noise.
6. **Web Search (`google_search`, 6 queries):** `"rank efficient deduction" OR "rank-efficient deduction" "LS+" OR "Lovász-Schrijver"`, `"tree-size" "rank" "tradeoff" "LS+" "derivations" OR "deduction"`, `"Pitassi" "Segerlind" "LS+" "deduction" OR "arbitrary derivations"`, `"Semialgebraic Proofs and Efficient Algorithm Design" "deduction" "LS+"`, `"I_{n,m}" OR "I_{m+2,m}" "Lovász-Schrijver" OR "LS+"`, `"LS+" "deduction" "pigeonhole" OR "rank" "Pitassi"` -> **0 hits.**

## Uncovered Gaps

- Full text of paywalled *SICOMP 2012* (`10.1137/100816833`), *SODA 2009* (`10.1137/1.9781611973068.40`), `Fleming–Kothari–Pitassi 2019` FnT monograph, `Krajíček 2019` *Proof Complexity*, and `Rhodes (2009)` Durham thesis were not read in full (checked titles/abstracts only via S2/OC/web).
- S2 `404` on SODA 2009 DOI (`OA=11`, likely mostly overlapping with `SICOMP 2012`'s `54` S2 citers).
