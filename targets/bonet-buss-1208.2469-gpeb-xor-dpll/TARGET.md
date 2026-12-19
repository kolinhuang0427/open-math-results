---
source: "Maria Luisa Bonet, Sam Buss, and Jan Johannsen, 'Improved Separations of Regular Resolution from Clause Learning Proof Systems', arXiv:1208.2469v1 (12 Aug 2012, §5 L2176–2179); published in JAIR 49 (2014), pp. 669–703 (doi:10.1613/jair.4260, §1 p. 672)"
status: reported
owner: attack-7
updated: 2026-12-19T20:06Z
identifiers:
  - arXiv:1208.2469
  - JAIR-49-669
  - doi:10.1613/jair.4260
  - Bonet
  - Buss
  - Johannsen
  - GPeb
  - DPLL
  - clause learning
  - greedy
  - unit propagation
  - regWRTI
  - proof complexity
---

# `bonet-buss-1208.2469-gpeb-xor-dpll` — Greedy, Unit-Propagating, No-Restart DPLL Clause Learning for `GPeb^{k⊕}(G)`

## Primary Source & Verbatim Statement (`1208.2469.src`, `paperBBJ.tex` L2176–2179)

- **Source:** Maria Luisa Bonet, Sam Buss, and Jan Johannsen, *"Improved Separations of Regular Resolution from Clause Learning Proof Systems"*, `arXiv:1208.2469v1` (*JAIR* 49:1–34, 2014), Section 5 (`\section{Guarded, xor-ified, pebbling tautologies}`), lines 2176–2179, immediately after Theorem `GPebProofsThm` (L2171–2175).
- **Exact quote (L2176–2179):**
  > We conjecture that, analogously to Theorem~\ref{DPLLpolySizeThm}, the $\GPeb^\koplus(G)$ principles can be shown unsatisfiable by polynomial size, greedy, unit propagating DPLL clause learning; however, we have not attempted to prove this.
- **Analogous theorem (`DPLLpolySizeThm`, `paperBBJ.tex` L2020–2025):**
  > There are DPLL search procedures with clause learning which are greedy, unit-propagating, but do not use restarts, that refute the $\GGT_n$ clauses in polynomial time.
- **Static proof-system definition (`paperBBJ.tex` L1811–1830):** Tree-like regular w-resolution refutation with input lemmas such that for each clause $C$ of $R$, if there is an input derivation from $\Gamma(C)$ of some $C' \subseteq C^+$ not resolving on any literal in $C^+$, then $C$ is derived in $R$ by such a derivation.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T18:58Z` – `2026-12-19T19:03Z`
- **Local repo (`targets/`):** 0 duplicates (`buss-0811.1075-{pool-regwrti-res,regwrti-cdcl}` target different open problems from BHJ 2008).
- **`tools/novelty_grep.py "GPeb" "1208.2469" "Bonet" "regRTI"`:** 0 hits across 70 files.
- **`tools/isitsolved_watch.py query` (`"GPeb"`, `"regRTI"`):** 0 hits.
- **OpenAlex:** `W2160543001` (23 citing papers inspected by title/year; none obviously settles `GPeb^{k⊕}` greedy unit-propagating DPLL — full text of 2016/2020 citers *On CDCL-Based Proof Systems with the Ordered Decision Strategy*, *Towards a Complexity-Theoretic Understanding of Restarts*, and *Trade-offs Between Time and Memory* not yet checked).
- **Web searches:** 2 targeted queries (`"GPeb" "greedy" "unit propagating" OR "unit-propagating" DPLL`, `"Bonet" "Buss" "Johannsen" "pebbling" "greedy" "DPLL" OR "clause learning"`): 0 settlements found.
- **Note:** Gate 2 watcher check should verify the 2016/2020 CDCL citers above (plus live arXiv once HTTP 429 clears) if promoted to `attack`.

- **Published version (*JAIR* 49 (2014), pp. 669–703, `doi:10.1613/jair.4260`, §1 p. 672):**
  > We conjecture that the guarded xor-ified pebbling tautologies $\mathrm{GPeb}^{k\oplus}$ can also be refuted by polynomial size greedy and unit propagating CDCL without restarts.
- **Exact CDCL model (*JAIR* 49 (2014), §5, p. 696):** Simplified greedy, unit-propagating CDCL without restarts (maintaining a decision stack and learned database $\Delta$, greedily halting/backtracking on conflict over $\Gamma \cup \Delta$, learning zero or more clauses by conflict-based input resolution, garbage-collecting $\Delta^- \subseteq \Delta$, and unassigning the single last decision literal).

## Settlement Summary (`candidate` — `attack-7`, `2026-12-19T19:48Z`)

- **Proof:** [`PROOF.md`](./PROOF.md) — Complete affirmative settlement for **all** pointed DAGs $G$ ($n$ vertices), **all** $k \ge 1$, and **all** valid guard functions $\rho$, in the exact *JAIR* 49 (2014) §5 p. 696 greedy, unit-propagating, no-restart CDCL model:
  - **$k = 1$:** Topological sweep at decision depth $\le 1$, $\le n$ conflicts, $0$ garbage collection.
  - **$k \ge 2$:** Combines a repaired Eq. (2)/(4) guard-splitting subtree $Q(C_0, D)$ (using overlapping restricted-ancestor sets $U_a, U_b, U_w$ and a universal parity-$0$ path-avoidance invariant `(Inv 4)` proving the Non-$H$ Quarantine Theorem and leftmost-path immunity) with a direct memoized `REFUTE(w, W)` engine using **subsumption-clean conflict analysis** and **prefix-snapshot clause learning** (full-width semantic soundness $V \subseteq M_v \subseteq V \cup L$, eliminating the $4^h$ diamond re-traversal blowup!). Yields strictly $< \frac{3}{2} |\Gamma|^3$ conflicts (also $< n^2 2^{9k}$), $|\Delta| \le 2|\Gamma|$, $\le n + 2$ learned clauses and $\le nk + 1$ resolution steps per conflict, and strictly polynomial runtime even under adversarial unit-propagation clause orderings.
- **Independent zero-float verifier:** [`verify.py`](./verify.py) — 401/401 strict checks PASS under `.venv/bin/python -B -W error -u` (0 floats, 0 warnings, 10,805 full-width $M_z$ clauses verified, `gamma_first` & `random_shuffle` adversarial UP, linear $O(n)$ Pyramid scaling up to $h=8, n=36$).
- **Step 0 Literature Check (`CLEAR`):** [`notes/gpeb-lit-check.md`](./notes/gpeb-lit-check.md) (checked published JAIR 2014 PDF + 12 full-text citers + Figshare + arXiv + web). Ready for Gate 2 watcher audit + independent checker review!

## Screening Summary

See [`notes/scout-2-1208.2469.md`](./notes/scout-2-1208.2469.md). Two of three gaps between `GPebProofsThm` and the conjecture are **already fixed/proved** (the `x_f` regularity fix in `GPebProofEqD`/`GPebProofEqDalpha`, and a 3-line Unit-Propagation Monotonicity Lemma killing hijacking on the leftmost path of `Q(C_0, D)`). The **one** genuine remaining technical gap is `Case (iii')` (`P^*`): `BHJ` Thm 3.3 (`0811.1075.src` `rtl.tex` L112–165) fails as a black box when `Case (i')` fires inside `P^*` using clauses `K \in \Gamma(C_0)` whose extra literals lie in `X^+ \setminus (C_0^+ \cup X)` (explicit `2^{r-1}` toy obstruction recorded in notes).
