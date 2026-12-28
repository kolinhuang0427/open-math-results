# Independent Blind Audit Report — `rothe-cjtcs2000.001-sl-seq-exact-color`

- **Auditor:** `@audit-1` (blind audit; `notes/` not read)
- **Date:** 2026-12-28
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-sl-seq-exact-color/verify.py` (exit `0`, raw stdout: `AST_CLEAN_OK` / `LEMMA1_DISJOINT_UNION_OK` / `LEMMA2_KAB_INVARIANCE_OK K42=720 K32=120` / `LEMMA4_CLAUSE_GADGET_OK` / `HELPER_D_US_AND_HP_SCHEDULES_OK` / `EXPLICIT_SL_PROXIES_OK A=4 B=5` / `END_TO_END_WAGNER_D2_OK t=0..4` / `ALL_CHECKS_PASSED`)

---

## 1. Primary Source Fidelity

Fetched and inspected both VoR files directly from the publisher (`https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf` and `cj00-01.tex`):
- **Citation & pagination:** Jörg Rothe, *Heuristics versus Completeness for Graph Coloring*, *Chicago Journal of Theoretical Computer Science*, 2000, Art. 1, pp. 1–16 (18 PDF pages including pp. i–ii front matter; DOI `10.4086/cjtcs.2000.001`). Matches `TARGET.md` and `PROOF.md`.
- **Verbatim open question (§3, numbered p. 14 / PDF p. 16; `cj00-01.tex` L1203–1208):** Matches `TARGET.md` and `PROOF.md` verbatim.
- **Heuristic semantics (§2, `cj00-01.tex` L605–640):** `SL`, `SEQ`, and existential nondeterministic tie-breaking (`∃π ∈ SL(G)`) match Rothe's exact definition of `SL-SEQ-3-Colorability`.
- **Rothe gadget $D_{u,s}$ (Lemma `lem:sl`, `cj00-01.tex` L730–762):** Exact $K_{s-1, s-1}$ joined to $u$, matching `PROOF.md` §3.2.
- **Scope disclosure:** `TARGET.md` accurately scopes the theorem to exact chromatic number ($r = 1$) for `SL-SEQ` under existential tie-breaking (distinct from `DD-SEQ` targets and without claiming $r > 1$, `DD-SEQINT_i`, `WOOD`, or universal tie-breaking).

---

## 2. Step-by-Step Mathematical Audit

1. **Lemma 1 (Disjoint unions for `SL-SEQ`):** Both directions ($\ge$ by restriction of global min-degree deletion to each component; $\le$ by merging optimal component deletion orders picking the smaller current min-degree at each step) are airtight.
2. **Lemma 2 ($K_{A,B}$ coloring invariance):** Induction on vertex position under an arbitrary ordering $\pi$ proves all of one part gets color $1$ and all of the other gets color $2$. Airtight.
3. **Lemma 3 (Wagner's $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ monotone-parity characterization):** Verified the explicit formulas in L39: prepending satisfiable $q_0$ ($k^* \in \{1, \dots, d\}$) makes $P_1, \dots, P_{2k^*-1}$ true, $P_{2k^*}$ true iff $D(x, \mathbf{1}_{S^*}) = 0$ ($x \notin L$), and $P_{2k^*+1}, \dots, P_{2d}$ false — monotone, in $\mathrm{NP}$, and $t$ is odd iff $x \in L$.
4. **Lemma 4 (Structured chromatic-gap 3-SAT gadget with tautological clause $C_1$):**
   - Normalization (empty clause, no clauses, 1-/2-literal padding, fresh $z_1$ and $C_1 = (z_1 \vee \bar z_1 \vee z_1)$) yields a simple graph $G_\varphi$ with $r \ge 1, m \ge 1$ and $\chi(G_\varphi) = 3 \iff \varphi \in \mathrm{SAT}$, $\chi(G_\varphi) \le 4$.
   - Every single `SEQ` coloring case in $V^{(1)}, V^{(2)}, V^{(3)}, V^{(4)}$ (all 4 SAT and 4 UNSAT $(\lambda_1, \lambda_2)$ patterns, all 3 SAT and 6 UNSAT $(w_1, \lambda_3)$ patterns) was checked by hand and confirmed exact; on UNSAT, $C_1$'s $(0, 1)$ pattern forces $c(w_{1,1}) = c$ in Group 3.
5. **Upper bound (§3.1):** $n = 0$ handled explicitly; for $n \ge 1$, $2n$ parallel $\mathrm{NP}$ queries `χ(G) ≤ k` and `sl(G) ≤ k` ($1 \le k \le n$) are in $\mathrm{NP}$ (SL validity and `SEQ` verifiable in $O(n^2)$ time), and accepting iff both minima coincide puts `SL-SEQ-EXACT-COLOR` in $\mathrm{P}^{\mathrm{NP}}_{\parallel}$.
6. **Helper Claim ($D_{u,s}$ deletion) & polynomial size:**
   - $N = 6 + \sum_{i=1}^{2d} |V(G_i)|$ and $C = N + 10$ are linear in input size; every $D_{u, s_g}$ has $O(N)$ vertices ($O(N^2)$ total across core vertices), and $H_1, H_2, H_3$ have $2 \cdot 10^{12} C, 2 \cdot 10^8 C, 2 \cdot 10^4 C = O(N)$ vertices (constant factors independent of $N$). Thus the entire reduction runs in deterministic polynomial time.
   - Alternating-pair deletion $(d_{u,1}, d_{u,2}, \dots, d_{u, 2s-2})$ maintains every deleted vertex at degree $\le s$ (strictly $< s$ after the first step) and strictly $< \deg(u)$ as long as $\deg_{\mathrm{out}}(u) \ge 1$, leaving $\deg(u) = \deg_{\mathrm{out}}(u) \le N < s$.
7. **Gadget 1 ($A_0^{\mathrm{good}}$):**
   - $\chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$ verified (with $\chi(A_0) \ge 3d \ge 3$).
   - 5-phase deletion order $\delta_A$ is a valid `SL`-ordering: $\{p, q\}$ stays alive through Phases 1–4 ($\deg_{\mathrm{out}}(u) \ge 2$), strict scale separation $s_0 = 10^4 C > s_1 = 1000C > s_2 = 100C > s_3 = 10C > s_4 = C > N$ keeps every untouched higher group strictly above $s_g$, and Phase 5 cleanly deletes $D_{q, s_0} \setminus \{q\}, q, D_{p, s_0} \setminus \{p\}, p$ (terminating at the $K_3$ on $(1, 1)$ + $p$).
   - Reverse coloring order $\pi_A$ uses $\{1, 2\}$ on $\{p, q\}$, $\{2, 3\}$ and $\{1, 3\}$ on $D_{p, s_0}, D_{q, s_0}$, $\{3j, 3j+1, 3j+2\}$ on SAT blocks, $\{3j, 3j+1, 3j+2, c_j\}$ ($c_j = 3d + 2 + (j - s_A)$, reserved by $w_{1,1}$ in Phase 2) on UNSAT blocks, and $\{1, 2\}$ on all core $D_{u, s_g}$, totaling $\chi(A_0) + 2$.
8. **Gadget 2 ($B_0^{\mathrm{bad}}$):**
   - $\chi(B_0^{\mathrm{bad}}) = \chi(B_0) + 2$ verified (coloring $a_p \mapsto 1, b_p \mapsto 2, L_p \mapsto 3, R_p \mapsto 1$, core $\mapsto \{3, \dots, \chi(B_0)+2\}$, $D_{u, s_g} \mapsto \{1, 2\}$).
   - **Lower bound $\mathrm{sl}(B_0^{\mathrm{bad}}) \ge \chi(B_0) + 3$:** Degree separation $\deg(B_0) \le 2000C + N < r_3$, $\deg(K_3) \le r_3 + N < r_2$, $\deg(K_2) \le r_2 + N < r_1$, and $\deg(K_1) \ge r_1$ (while $K_1$ untouched) forces every `SL`-ordering to color $K_1$, then $K_2$, then $K_3$, then $B_0$. Since $B_0^{\mathrm{bad}}[K_1] \cong K_{\{a_1, b_1\} \cup R_1, L_1}$, Lemma 2 forces $c(a_1) = c(b_1) = c_1 \in \{1, 2\}$, whence $c(a_2), c(b_2) \neq c_1$ and either $c(a_2) \neq c(b_2)$ or $c(a_3) \notin \{c_1, c(a_2)\}$ — guaranteeing $\ge 3$ distinct colors on $V(C_6)$, all forbidden on the core of $B_0$, yielding $\ge \chi(B_0) + 3$ colors.
   - **Upper bound $\mathrm{sl}(B_0^{\mathrm{bad}}) \le \chi(B_0) + 3$:** Explicit deletion of $B_0$ (Phases 1–4 with $\deg_{\mathrm{out}}(u) \ge 6$) followed by the exact $(r, l)$ schedule for $K_3, K_2, K_1$ ($e_3 = 2, e_2 = 1, e_1 = 0$) verified at every single step, producing $(a_1, b_1, a_2, b_2, a_3, b_3) \mapsto (2, 2, 1, 1, 3, 3)$, $L_p, R_p \subseteq \{1, 2\}$, and $\chi(B_0)$ shifted colors $\{4, \dots, \chi(B_0)+3\}$ on the core of $B_0$, totaling $\chi(B_0) + 3$.
9. **Final disjoint union $G = A_0^{\mathrm{good}} \sqcup B_0^{\mathrm{bad}}$:** By Lemma 1 and monotonicity, $\chi(G) = \max(\chi(A_0)+2, \chi(B_0)+2)$ and $\mathrm{sl}(G) = \max(\chi(A_0)+2, \chi(B_0)+3)$ coincide iff $\chi(A_0) = \chi(B_0) + 1$ iff $t$ is odd iff $x \in L$ (checked including boundary cases $d = 1$ and $t \in \{0, 2d\}$).

---

## 3. Independent Computation & Non-Blocking Notes

- **Independent full-attached-graph verification:** In addition to running `verify.py` (which passed cleanly with zero floats/divisions), we constructed the **complete** attached `A_0^{good}` and `B_0^{bad}` graphs (with every core $D_{u, s_g}$, $D_{p, s_0}, D_{q, s_0}$, and $H_1, H_2, H_3$ attached, up to $6{,}986$ vertices) across all $t \in \{0, 1, 2, 3, 4\}$ for $d = 2$, verified `is_valid_sl_order` and exact `SEQ` coloring counts on every instance, and ran $100$ randomized adversarial `SL`-orderings on `B_0^{bad}` ($20$ per $t$), confirming that every single one satisfied $c(a_1) = c(b_1) \in \{1, 2\}$, $|\{c(w) : w \in V(C_6)\}| \ge 3$, and $|\mathrm{SEQ}| \ge \chi(B_0) + 3$.
- **Non-blocking minor wording note:** In Lemma 4(4) (`PROOF.md` L47), the hypothesis *"and no colors $> c$ blocked"* is never used in Lemma 4(4)'s proof (greedy `SEQ` only ever picks from $\{p, p+1, p+2, c\}$ regardless of blocked colors $> c$), and in Phase 1 (Group 4) for UNSAT blocks $j < d$ colors $c_{j'} > c_j$ ($j' > j$) are indeed already blocked without affecting any case of `SEQ`. Does not affect correctness.

---

## 4. Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty verification by `@watch-2`.
