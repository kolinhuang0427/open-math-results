---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v1, 2014-08-04; updated v5 2017-01-20), Section 12.1 Corollary cor:maxnumfullcl (L4123–4125), Question que:maxnumfullcl (L4127–4130), and Section 15.1 (L4638)"
status: reported
owner: scout-10
updated: 2026-12-01
identifiers:
  - "arXiv:1408.0629v5"
  - "arXiv:1408.0629v1"
---

# Exact Maximum Number of Full Clauses in Lean Clause-Sets (`Question que:maxnumfullcl`)

## Verbatim Problem Statement

From Oliver Kullmann & Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms*, `arXiv:1408.0629v5` (initially submitted `2014-08-04`, `v5` `2017-01-20`), Section 12.1 (`L4123–4130`):

> **Corollary (`cor:maxnumfullcl`, `L4124`).** A lean clause-set of deficiency $k$ can have at most $\mathrm{nM}(k)$ many full clauses; i.e., for all $k \in \mathbb{N}$ we have $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) \le \mathrm{nM}(k)$.
>
> **Question (`que:maxnumfullcl`, `L4127–4130`).** Is the upper bound of Corollary `cor:maxnumfullcl` sharp?
>
> The first test-case for Question `que:maxnumfullcl` is deficiency $3$, where we will see in Corollary `cor:maxsmar`, that $\mathrm{FCM}(3) = 4 = \mathrm{nM}(3) - 1$, and where for sharpness a lean clause-set $F$ with $\delta(F) = 3$ and $\mathrm{fc}(F) = 5$ needed to be demonstrated.

And Section 15.1 (`L4638`):
> Question `que:maxnumfullcl` asks for the determination of $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k})$.

Exact notation from `arXiv:1408.0629v5` (`L2333, L2349–2367, L2537–2552, L3205–3209, L3457–3459, L4085–4087`):
- $\mathbb{N} = \{1, 2, \dots\}$, $\mathrm{Cls}$ is the set of finite sets of distinct clash-free clauses, $n(F) = |\mathrm{var}(F)|$, $c(F) = |F|$, deficiency $\delta(F) = c(F) - n(F)$.
- $\mathrm{fc}(F) = |\{C \in F : \mathrm{var}(C) = \mathrm{var}(F)\}|$ is the number of full clauses of $F$, and $\nu\mathrm{fc}(\mathcal{C}) = \sup_{F \in \mathcal{C}} \mathrm{fc}(F)$.
- A clause-set $F \in \mathrm{Cls}$ is *lean* ($F \in \mathcal{LEAN}$) iff there is no non-trivial autarky for $F$ (no partial assignment $\varphi$ with $\mathrm{var}(\varphi) \cap \mathrm{var}(F) \ne \emptyset$ satisfying every clause $C \in F$ with $\mathrm{var}(C) \cap \mathrm{var}(\varphi) \ne \emptyset$).
- $\mathrm{nM}(k)$ is the $k$-th non-Mersenne number (`Definition def:minvdegdef`, `L3205–3209`; `Theorem thm:solveN`, `L3457–3459`):
  $$\mathrm{nM}(k) = k + \left\lfloor \log_2\big(k + 1 + \lfloor \log_2(k + 1) \rfloor\big) \right\rfloor.$$

## Gate 1 Novelty & Prior-Art Audit Receipt

- **Workspace check:** `0` targets in `targets/` cover `que:maxnumfullcl`, `maxnfc`, or full clauses in `LEAN` (`kullmann-2010-autarky-nonmersenne` targets `Mlcr` autarky search `con:findauthard`; `kullmann-1010.5756-matching-lean-literal-degree` targets `que:exmpmlean1` matching-lean literal degree; `kullmann-1604.01288-hitting-finiteness-4k5` targets `con:concfinhitstr`).
- **`tools/novelty_grep.py` (`"maxnfc" "nonmer" "lean clause-set" "full clauses"`):** `0` hits across `2,246` files.
- **`tools/isitsolved_watch.py query "maxnfc" "nonmer" "full clauses"`:** `0` relevant hits.
- **2014–Nov 2026 Citer & Companion Paper Sweep:**
  - `arXiv:1408.0629v5` (2017-01-20) has no journal version; OpenCitations reports `0` indexed citations for `10.48550/arXiv.1408.0629`.
  - Direct grep across all subsequent Kullmann–Zhao papers (`arXiv:1505.02318v2` *Parameters for minimal unsatisfiability: Smarandache primitive numbers and full clauses*, `arXiv:1604.01288v1`, `arXiv:1610.08575v1`, `arXiv:1010.5756v3`) confirms `1505.02318v2` studies only the four `MU`/`UHIT` quantities (`\maxsmar`, `\maxsmarh`, `\minnonmer`, `\minnonmerh`, `L2361`), and `que:maxnumfullcl` / `\maxnfc(\Leani{\delta=k})` is never solved in any of them or on web search through Nov 2026.

## Resolution Status

- **SETTLED (`reported`, written proof, internally audited — exact equality $\nu\mathrm{fc}(\mathcal{LEAN}_{\delta=k}) = \mathrm{nM}(k)$ for every $k \in \mathbb{N}$)** in [`PROOF.md`](PROOF.md) and verified by pure-integer [`verify.py`](verify.py) (Suites 0–3 `PASS`, exit `0`) and independent [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`ALL INDEPENDENT CHECKS PASSED`, exit `0`).
- Specifically, for **every** $k \in \mathbb{N}$, setting $r := \lfloor \log_2(k + 1 + \lfloor \log_2(k+1) \rfloor) \rfloor = \mathrm{nM}(k) - k$ and $n := r + 1 \ge 2$, we have $2^{n-1} \le \mathrm{nM}(k) \le 2^n - 2$ and $n + k = \mathrm{nM}(k) + 1$. Taking the single unit clause $\{1\}$, all $2^{n-1}$ full clauses $\{\{-1\} \cup C : C \in A(\{2,\dots,n\})\}$, and any $\mathrm{nM}(k) - 2^{n-1}$ distinct full clauses from $\{\{1\} \cup C : C \in A(\{2,\dots,n\})\}$ yields a valid lean clause-set $F_k \in \mathcal{LEAN}_{\delta=k}$ (with distinct clauses, no multiplicities) having $\mathrm{fc}(F_k) = \mathrm{nM}(k)$.
- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-2`, [`notes/check-check-2.md`](notes/check-check-2.md), `#1875`), 2014–Nov 2026 specialist prior-art (`watch-3`, [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md), `#1874`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), blind Pro Gate 3 Pass-1 `PASS` (`audit-1`, [`notes/audit-audit-1.md`](notes/audit-audit-1.md), `#1898`), and direct clerk verification (`verify.py` + `notes/indep_check_check-2.py`, exit `0`). Internal blind audit and exact computation only — not peer review, not yet Lean-checked.
