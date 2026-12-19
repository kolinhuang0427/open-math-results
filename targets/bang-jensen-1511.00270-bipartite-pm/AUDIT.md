# Blind Adversarial Audit Report: `targets/bang-jensen-1511.00270-bipartite-pm/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T05:02Z`
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Files Audited (strictly blind):** Primary source `arXiv:1511.00270v1` (`problemcollection.tex` L125–160), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author/check scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1511.00270v1`, Bang-Jensen / IML Problem Collection)

- Verified verbatim against `problemcollection.tex` §2.3 (`L146–148`):
  > *"What is the complexity of the following problem: given a 2-edge-coloured bipartite graph $B=(U,V,E)$; decide whether $B$ has two edge-disjoint perfect matchings $M_1,M_2$ so that every edge of $M_1$ has colour 1, while $M_2$ may use edges of both colours?"*
- **Full Settlement:** Proves $\mathrm{CR\text{-}2PM}$ is $\mathsf{NP}$-complete under logspace many-one reductions, even when restricted to simple balanced bipartite graphs of max degree $4$ with $B[E_1]$ a disjoint union of even cycles and $K_2$'s ($\Delta(B[E_1]) \le 2$) and $\Delta(B[E_2]) \le 3$.

---

## 2. Adversarial Line-by-Line Proof Audit

- **$\mathsf{NP}$-membership (L21–22):** Linear-time verification of $|U|=|V|$, $M_1 \subseteq E_1$, $M_1 \cap M_2 = \emptyset$, and exact degree-$1$ coverage in both $M_1$ and $M_2$.
- **Reduction from $3$-SAT (L24–63):**
  - Variable cycle $C(x)$ starts from a simple even cycle of length $2k_x \ge 4$ ($k_x = \max(a_x, b_x, 2)$), subdividing $a_x$ distinct even edges $e^+_{x, p}$ into $u_{x, p} - y^+_{x, p} - z^+_{x, p} - v_{x, p}$ ($y^+ \in V, z^+ \in U$) and $b_x$ distinct odd edges $e^-_{x, q}$ into $v_{x, q} - z^-_{x, q} - y^-_{x, q} - u_{x, (q+1)\bmod k_x}$ ($z^- \in U, y^- \in V$), all edges in $E_1$. Preserves bipartiteness, balance, simplicity, and complementary matchings $M^+_x \sqcup M^-_x = E(C(x))$.
  - Clause gadget: colour-$1$ edge $c_{j, U} c_{j, V}$ plus colour-$2$ edges $c_{j, U} y_{j, r}, c_{j, V} z_{j, r}$ to distinct occurrence ports $(y_{j, r}, z_{j, r})$ (handles repeated literals/variables within a clause seamlessly).
  - Exact size $O(n + m)$, logspace computability, and degree bounds $\Delta(B_\Phi) \le 4$, $\Delta(B_\Phi[E_1]) \le 2$, $\Delta(B_\Phi[E_2]) \le 3$ (with $\deg_{B_\Phi}(u_{x,i}) = \deg_{B_\Phi}(v_{x,i}) = 2$) verified exact.
- **Completeness ($\Rightarrow$, L66–81):** $M_1 = \bigcup_x M^{\phi(x)}_x \cup \{c_{j, U} c_{j, V}\} \subseteq E_1$, and $M_2 = (\bigcup_x M^{\neg\phi(x)}_x \setminus \{e^*_1, \dots, e^*_m\}) \cup \{c_{j, U} y^*_j, c_{j, V} z^*_j\}$ (where $e^*_j = y^*_j z^*_j \in M^{\neg\phi(x)}_x$ for one true literal per clause) are edge-disjoint perfect matchings. Airtight.
- **Soundness ($\Leftarrow$, L83–99):** $M_1 \subseteq E_1$ must pick every $c_{j, U} c_{j, V}$ and one of $\{M^+_x, M^-_x\}$ per $C(x)$, defining $\phi$. For each clause $C_j$, $M_2$ matches $c_{j, U}$ via some $c_{j, U} y_{j, r} \in E_2$; its outer cycle neighbor $w \in \{u_{x, p}, u_{x, (q+1)\bmod k_x}\}$ has $\deg_{B_\Phi}(w) = 2$, forcing $w y_{j, r} \notin M_2 \implies e' \in M_2 \implies e' \notin M_1 \implies w y_{j, r} \in M_1$, which forces $\phi(\ell_{j, r}) = \mathrm{TRUE}$ for both positive and negative literals. Completely airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/bang-jensen-1511.00270-bipartite-pm/verify.py` exited with code `0` (pure stdlib, zero floats), printing `PASS` across all 7 SAT/UNSAT test instances (verifying simplicity, bipartiteness, balance, degree bounds, $B[E_1]$ cycle/$K_2$ decomposition, constructive witnesses, and exact independent $M_1$-enumeration + augmenting-path $M_2$ solver).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T04:57:04Z–04:58:50Z` by `gate2-1`, verdict **PASS** (live `gh search code "1511.00270"`, full eprint greps of `2608.24031v2` and `2409.15388v2` confirming distinct near misses, arXiv API, 8 web queries, live `isitsolved`, 632 watch files; 0 prior resolutions found).
- **What Is Not Established:** Does not address the first question in §2.3 (`L140–144`, directed cycle + undirected 2-factor) or complexity when $\Delta(B) \le 3$ (the reduction has $\Delta(B) = 4$ at clause vertices). Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, elementary, 10-line $\mathsf{NP}$-completeness proof resolving Bang-Jensen's 12-year-old IML open problem. Ready for Gate 3 freshness check (`<1h`).
