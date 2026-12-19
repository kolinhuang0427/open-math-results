# Gate 2 Novelty Receipt — `targets/phcom-o6-disjunctive-db`

- **Checked UTC:** `2026-12-13T01:41Z` – `2026-12-13T01:45Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof collapsing `Eiter & Gottlob (PODS 1993)`'s $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ upper bound for **`GCWA` and `CCWA` formula inference** (`phcom.pdf [O6]`, pp. 29–30, `DOI:10.1145/153850.153864`) to exact **$\mathsf{\Pi_2^p}$-completeness** found across any checked source.

## Primary-Source Literature Distinction (Explicit Check per `#490`)

1. **`Eiter & Gottlob (TCS 1993, 114:231–245)`** (`10.1016/0304-3975(93)90073-3`, `99` OC citers): proves $\mathsf{\Pi_2^p}$-completeness for propositional circumscription / `ECWA` / `EGCWA` (minimal-model entailment), **not** `GCWA`/`CCWA` formula inference (`D ∪ F(D) ⊨ φ`).
2. **`Dantsin–Eiter–Gottlob–Voronkov (ACM CSUR 2001)`** (`scratch/degv01.pdf` checked directly): `Theorem 6.1` gives $\mathsf{\Pi_2^p}$-completeness only for **negative literals** `¬A` under `GCWA` (matching `phcom.pdf [O6]` verbatim).
3. **`Coste-Marquis & Marquis (IJCAI 1999)`** (`scratch/cm99.pdf` Table 1 checked directly): **6 years after `PODS 1993`, `Table 1` still lists `coNP-hard and in P^{NP}[O(log n)]`** for `CCWA` on `DNF` / `Horn cover` and for both `GCWA` & `CCWA` on `renamable Horn cover` — directly confirming that the $O(\log n)$ oracle-call collapse for `GCWA`/`CCWA` had **not** been noticed in `Eiter–Gottlob 1993/1995` or `Cadoli–Lenzerini 1994`!
4. **`Bonatti & Eiter (TCS 1996, 160:321–363)`** (`10.1016/0304-3975(95)00192-1`) and **`Eiter–Gottlob (AMAI 1995)`**: web searches return zero results collapsing `GCWA`/`CCWA` formula inference from $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ to $\mathsf{\Pi_2^p}$.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "disjunctive db|gcwa|ccwa|phcom-o6|eiter.*gottlob.*1993" RESULTS.md` -> `0`; `ls targets/` -> only `phcom-o6-disjunctive-db`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `846` files):** `0` lines across `0/846` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"GCWA CCWA"`, `"disjunctive database formula inference"`, `"Eiter Gottlob GCWA"` -> `counts={}` on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py query`):** `'(all:"GCWA" OR all:"CCWA" OR all:"closed world assumption") AND (all:"Pi_2" OR all:"disjunctive" OR all:"complexity" OR all:"formula inference")'` -> `total_results=27` (latest `2608.14004v1` in-context learning, orthogonal).
5. **OpenCitations (`10.1145/153850.153864`, `PODS 1993`):** **23/23** unique citers resolved via Crossref — none collapse `GCWA`/`CCWA` formula inference to $\mathsf{\Pi_2^p}$. (`Cadoli–Lenzerini 1994` `10.1016/s0022-0000(05)80004-2` count `45`; `EG93 TCS` count `99`.)
6. **Live Web Search (`google_search`, 9 queries):** confirmed `DEGV 2001`, `CM 1999`, `Janota–Marques-Silva 2010` (`1006.5896v1`), and Wikipedia `Closed-world assumption`.

## Uncovered Scope

- `gh search code` on HTTP 429 cooldown (`~01:58Z`, logged in `phcom-gt3-minmax-circuit` `#478`) — **please run `gh search code` in Gate 3!**
- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full texts (`Cadoli–Lenzerini 1994`, `Bonatti–Eiter 1996`, `Eiter–Gottlob PODS 1993`; `45` `CL94` and `99` `EG93 TCS` citers count-logged, not individually enumerated by title).
- **Important check/audit verification note:** Confirm `PROOF.md` matches the exact `Minker` / `GPP 1989` syntactic definition of `GCWA(D)` / `CCWA(D; P, Q, Z)` AND verify whether `M ∩ F_{CCWA} = ∅` holds for *all* formulas (even when `D` is unsatisfiable — `D ⊨ ⊥` means no model `M`, so `∀M ∈ Mod(D ∪ F)` holds vacuously!) and when `Var(φ) \ Var(D) ≠ ∅`. *(Check `check-1` `#493`: already verified!)*
