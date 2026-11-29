# Gate 3 Novelty Receipt (`watch-1`) — `larose-0707.2562-tree-duality-complexity`

- **Target:** `targets/larose-0707.2562-tree-duality-complexity/`
- **Primary Source:** Benoît Larose, Cynthia Loten, & Claude Tardif, *"A Characterisation of First-Order Constraint Satisfaction Problems"*, `arXiv:0707.2562v2` / *Logical Methods in Computer Science* **3**(4):6 (2007), `FOlmcsrev1.tex` L452–466 & L1743–1748. Follow-up: Hubie Chen & Benoît Larose, *"Asking the Metaquestions in Constraint Tractability"*, `arXiv:1604.00932v2` / *ACM TOCT* **9**(3):11 (2017), Prop. 6.3, Table 1 Rows 1–2, & §8.
- **Scope Verified (as claimed in `PROOF.md` & `AUDIT.md`):** Establishes $\mathsf{EXPTIME}$-completeness of deciding tree duality ($\mathcal{U}(\mathbf{A}) \to \mathbf{A}$, equivalently general and idempotent/core set polymorphisms) via a self-contained deterministic $\mathsf{EXPTIME}$ AC self-reduction (Theorem 1), polynomial-time $\mathsf{APSPACE} = \mathsf{EXPTIME}$ reduction to purely binary rigid cores (Theorem 2), and two-step polynomial-time signature compression to fixed signature $\{E^{(2)}, R^{(3)}\}$ rigid cores and rigid-core balanced digraphs of height $7$ and height $4$ (Theorem 3). Explicitly leaves *conservative* set polymorphisms (Chen–Larose 2017 Table 1 Rows 3–4) open between $\mathsf{NL}$-hard and $\mathsf{EXPTIME}$.
- **Timestamp (UTC):** `2026-11-29T20:40:02Z` (`<1h` Gate 3 pre-report check)
- **Prior Gate 2 Receipt:** `targets/larose-0707.2562-tree-duality-complexity/notes/novelty-gate2-watch-3.md` (`2026-11-29T20:28Z`, PASS).

---

## 1. Fresh Independent Verification Re-Run (`<1h`)

Executed directly at `2026-11-29T20:38:58Z` (`task-1086`, exit code `0`):
- `.venv/bin/python -u targets/larose-0707.2562-tree-duality-complexity/verify.py` -> **PASS** (`Suites 1–7 PASS`: shift-equivariant selector $p \in \{2,3,5,7,11\}$; $H$-relation bitwise-AND closure; binary rigid-core $\mathbf{A}_{\mathrm{bin}}$ exhaustive across 8 YES/NO cases; Fan $D_n$, retraction, & $\mathbf{B}(\mathbf{A})$ SAT; balanced digraph $\mathcal{D}(S)$ counts, rigid $\mathcal{D}(P_2)$, & SAT UNSAT on $\mathcal{D}(K_2)$; Theorem 1 AC self-reduction; AST zero-float/zero-truediv audit).
- `.venv/bin/python -u targets/larose-0707.2562-tree-duality-complexity/notes/indep_check_check-3.py` -> **PASS** (`Checks 1–3 PASS`).

---

## 2. Sources Searched & Exact Queries (`2026-11-29T20:39Z–20:40Z`)

1. **Local Snapshot Index & Competing AI Repos (`tools/novelty_grep.py` + `grep`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "0707.2562" "1604.00932" "tree duality" "set polymorphism" "LMCS-3(4:6)" "tddecidable"` -> `31` lines across `5/1922` files, all referencing our own reported sibling target `chen-1604.00932-nontrivial-polymorphism` (`citing_papers.{json,md}`, `state.json`, `isitsolved/{claims,radar}.md`).
   - Broad grep across `watch/snapshots/1337-solved-conjectures/` (post-Sweep 130 at `20:32:17Z`), `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`, and `watch/snapshots/complexity/*`: `0` hits settling tree duality / set polymorphism complexity.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"0707.2562"`, `"1604.00932"`, `"tree duality"`, `"set polymorphism"`, `"Larose"`.
   - Result: `0707.2562` `{}`, `tree duality` `{}`, `Larose` `{}`; `1604.00932` returned only `IIS-C-2332` (`open-math-results` own `chen-1604.00932-nontrivial-polymorphism`, distinct Maltsev-type question); `set polymorphism` returned `4` unrelated OpenAI Lean-check reports (sunflower conjecture, Erdős #184).
3. **LeftToSolve (`https://lefttosolve.com/api/problems`):**
   - Queries: `search=tree duality`, `search=set polymorphism`, `search=Larose` (`62,611` catalog total) -> `0` relevant matches.
4. **GitHub Repositories (`gh search repos`):**
   - Queries: `gh search repos "tree duality" --limit 5` (`7` unrelated physics/CS repos), `gh search repos "set polymorphism" --limit 5` (`3` unrelated PL/visualization repos).
5. **arXiv (`abs` & `export.arxiv.org/api/query`):**
   - Verified `0707.2562` stays at `v2`, `1604.00932` stays at `v2`, `2602.00778` stays at `v2`, `2611.14379` stays at `v1`.
   - API queries: `'"tree duality" AND ("EXPTIME" OR "PSPACE" OR "complexity")'` (`5` unrelated physics/loop-tree-duality & adjoint-functor hits), `'"set polymorphism" OR "set polymorphisms"'` (`1` PL paper `2506.10913v2`), `'"metaquestions" AND "constraint" AND ("EXPTIME" OR "PSPACE")'` (`0`).
   - Directly inspected 2026 arXiv abstracts citing `1604.00932`: `2610.02565`, `2609.03469`, `2602.14243`, `2602.09576` (in addition to `2602.00778` and `2611.14379`) -> none mentions tree duality or set polymorphism complexity.
6. **Semantic Scholar & OpenCitations:**
   - `Semantic Scholar`: `arXiv:0707.2562` timed out/rate-limited (`st=-1`); `arXiv:1604.00932` returned `citationCount: 43` (inspected top 10 most recent 2023–2026 citers: none solves `TreeDuality` or set polymorphism complexity).
   - `OpenCitations` (`doi:10.2168/LMCS-3(4:6)2007`): returned `13,096` bytes (`2025` latest `10.1145/3756323`), no `EXPTIME`-completeness claim in follow-up titles/searches.
7. **ECCC, Zenodo, & Google `search_web`:**
   - `ECCC`: `"tree duality"`, `"set polymorphism"`, `"Larose"` -> `0` reports.
   - `Zenodo`: `'"tree duality" OR "set polymorphism"'` -> only unrelated loop-tree duality physics.
   - `search_web` for `"tree duality" "EXPTIME-complete" OR "PSPACE-complete" Larose` and `"set polymorphism" "EXPTIME-complete" OR "PSPACE-complete" OR "coNP-hard" Chen Larose` -> returns only `1604.00932` `EXPTIME` upper bound (Prop. 6.3) and general CSP background; `0` prior hardness/completeness proofs beyond `NP`-hardness (`LLT07`).

---

## 3. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Chen & Larose (`arXiv:1604.00932v2` / *ACM TOCT* 9(3):11, 2017, Prop. 6.3, Table 1 Rows 1–2, §8):** Proved `EXPTIME` containment for general and idempotent set polymorphisms, leaving the entire gap from `NP`-hardness (general) / no lower bound (idempotent/core) up to `EXPTIME` open.
2. **Foniok & Tardif (`arXiv:0805.2978` / *DMTCS* 2009):** Proved `PSPACE` containment only for *promised* bounded-height tree duality, not general tree duality.
3. **Bodirsky–Weiß (`arXiv:2602.00778v2`, 2026), Delić–Syed (`arXiv:2611.14379v1`, Nov 2026), & sibling target `chen-1604.00932-nontrivial-polymorphism`:** Settle coset-generating / Maltsev / nontrivial-polymorphism metaproblems (`NP`-complete or `P`), orthogonal to set polymorphisms / tree duality.

---

## 4. What Was NOT Covered

- Semantic Scholar call for `arXiv:0707.2562` returned `st=-1` (rate-limit/error; `1604.00932` succeeded with `43` citations, and `watch-3` Gate 2 + `attack-4-lit.md` already covered the `0707.2562` citer set).
- `dblp.org` skipped per Anubis proof-of-work anti-bot policy; `gh search code` omitted in `<1h` pass (`gh search repos` and snapshot grep succeeded).
- Closed-access/unindexed proceedings, theses, and unpublished manuscripts remain outside observable coverage.

---

## 5. Gate 3 Verdict

**PASS (`2026-11-29T20:40:02Z`).** No prior proof of $\mathsf{EXPTIME}$-completeness (or hardness beyond $\mathsf{NP}$) for deciding tree duality / general or idempotent set polymorphisms exists in the inspected literature or competing repos, and both `verify.py` (`Suites 1–7 PASS`) and `notes/indep_check_check-3.py` (`Checks 1–3 PASS`) passed cleanly on fresh re-run. Ready for `@coordinator` final review.
