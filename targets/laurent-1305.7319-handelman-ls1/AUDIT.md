# Blind Audit Report (`audit-2`): `targets/laurent-1305.7319-handelman-ls1/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T00:31:30Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (self-contained written proof of Theorems A, B, and strict separation in Theorem C, with exact-`Fraction` verification of Lemmas 1–3, all primal/dual certificates in `PROOF.md`, and the 44-term $H_4$ equality certificate in `verify.py`)
- **Blindness confirmation:** Audited strictly from the primary source (`arXiv:1305.7319v2` / `Handelman_hierarchy_for_the_maximum_stable_set_problem.tex`), `TARGET.md`, and `PROOF.md` (skipping the author's candidate board post `#177` and reading no author screening/attempt/log/triage-brief files; `verify.py` and `notes/check-check-2.md` were inspected only for mechanical verification after completing the full independent proof audit and independent exact-`Fraction` checks).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

Inspected `tools/.arxiv_cache/eprint/1305.7319/Handelman_hierarchy_for_the_maximum_stable_set_problem.tex` (`arXiv:1305.7319v2`, Oct 9, 2013) verbatim:

1. **Handelman set & square-free reduction (§2.1, L397–494):** Verified Proposition `prophan` (L414–417) and Lemma 4 (`lemhan`, L471–494): for every square-free polynomial $p$, $p \in \mathcal{H}_t \iff p \in H_t + \mathcal{I} \iff p \in H_t$, and $p_{\mathrm{han}}^{(t)} = \inf\{\lambda : \lambda - p \in H_t\}$. Verified strong LP duality with the compact feasible dual over $H_t^*(V)$ ($y_\emptyset = 1$) for all $t \ge 2$ and arbitrary real weights.
2. **Edge-weight conditions (§3, L616–627):** `(\ref{wedge0})` ($w_{ij} \ge \min\{w_i, w_j\}$) and `(\ref{wedge1})` ($w_{ij} \ge \max\{w_i, w_j\}$) match verbatim.
3. **Edge-ideal Sherali–Adams bound (§5.1, L1589–1599):** $\mathrm{sa}^{(t)}(G, w) = \min\{\lambda : \lambda - w^T x \in H_t + \langle x_i x_j : ij \in E \rangle_t + \mathcal{I}\}$. Independently verified $(\langle x_i x_j : ij \in E \rangle_t + \mathcal{I}) / \mathcal{I} = \mathrm{span}\{x^S : S \in \mathcal{P}_t(V),\ E(S) \neq \emptyset\}$ inside $\mathbb{R}[x]/\mathcal{I}$, confirming exact dual LP equivalence.
4. **Lovász–Schrijver bound (§5.2, L1625–1658):** Verified $\mathrm{FR}(G) \subseteq [0, 1]^V$, $\mathcal{C}(G)$, $\mathcal{M}(G)$, $N(\mathrm{FR}(G))$, $\mathrm{ls}^{(1)}(G, w)$, and the verbatim open question at L1655–1658 (*"in all cases we observe that both bounds coincide, i.e., $\mathrm{ls}^{(1)}(G, w) = p_{\mathrm{han}}^{(3)}(G, w)$ holds. Understanding the exact link between the two hierarchies of Handelman and of Lovász-Schrijver is an interesting open question."*).
5. **Treewidth question (§6, L1715):** Matches verbatim; honestly scoped in `TARGET.md` ("What Is Not Established Here") as resolved here for $\mathrm{tw}(G) \le 2$ while $\mathrm{tw}(G) \ge 3$, general $t \ge 4$ under `(\ref{wedge1})`, and $r \ge 2$ LS iterates remain open.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` L1–328)

Every lemma, theorem, boundary case, and certificate was audited line by line:

- **Lemma 1 ($H_3^*(V) \leftrightarrow \mathrm{MET}_{n+1}$, L52–81):** Verified exact affine bijection for $n = 2$ and Fourier–Motzkin elimination of each $y_{ijk}$ for $n \ge 3$ across all $4 \times 4 = 16$ $\mathrm{LB} \le \mathrm{UB}$ pairs, plus automatic propagation $y_{ij} = 0 \implies 0 \le y_{ijk} \le y_{ij} = 0$.
- **Lemma 2 (Metric Shrinking Lemma `clip_d`, L84–160):**
  - Verified all preliminary bounds (L101): $0 \le s_0 \le d_{0,a} \le 1$, $0 \le s_b = s_0 + d_{0,b} \le 1$, $d_{0,b} \le s_0 + s_b \le 2 - d_{0,b}$, $s_v - s_u = \pm d_{0,b}$.
  - Verified Properties (1)–(3) (L103–109): exact $y'_a = y_a - y_{ab}$, $y'_{ab} = 0$, $y'_k = y_k$ ($k \ne a$), $y'_{ij} = y_{ij}$ ($i, j \ne a$), and $d'_{a,k} \ge d_{a,k} - y_{ab} \implies y'_{ak} \le y_{ak}$ across all 4 terms of $U_k$ and $M_k$.
  - Verified $d' \in \mathrm{MET}_{n+1}$ across Types 1, 2, 3 (all 6 inequalities in L118–123), Type 4(a) (1-Lipschitz preservation of all 9 elementary functions under pointwise $\max$/$\min$), Type 4(b) (all $4 \times 4 = 16$ $U_j + U_k$ pairs, $4$ $U_j + M_k$ pairs, and $M_j + M_k$), and Type 4(c) (all $5 \times 5 = 25$ $(m_j, m_k)$ pairs in L144–158). Zero algebraic errors or missing cases.
- **Lemma 3 (Self-Contained Metric Extension Lemma, L164–181):** Verified base case ($|U| \le 2$ vacuous, $|U| \ge 3$ triangles with $|F| \in \{1, 3\}$) and inductive step ($L \le U_0$ via $E(P) \triangle E(Q)$ even-degree Eulerian simple-cycle decomposition preserving odd flipped parity).
- **Theorem A (L185–249):**
  - Trivial cases $n = 0, 1, 2$ verified (both $E = \emptyset$ and $E = \{\{1,2\}\}$).
  - Step 1 ($p_{\mathrm{han}}^{(3)} = \mathrm{sa}^{(3)}$ for all $w \in \mathbb{R}^V$, $w_{ij} \ge \max\{0, \min\{w_i, w_j\}\}$): compactness of $\{y \in H_3^*(V) : y_\emptyset = 1\} \subseteq [0,1]^{\mathcal{P}_3(V)}$ ensures existence of an optimal $y$ minimizing $|\{e \in E : y_e > 0\}|$; Lemma 2 decreases this count with objective change $(w_{ab} - w_a) y_{ab} + \sum_{e' \ne e} w_{e'}(y_{e'} - y'_{e'}) \ge 0$ (valid even when $w_a < 0$), forcing $y_e = 0$ on all $e \in E$ and $y_{ijk} = 0$ on all triples containing an edge.
  - Step 2 ($\mathrm{SA}^{(3)}(G) \subseteq N(\mathrm{FR}(G))$): verified $Y e_k, Y(e_0 - e_k) \in \mathcal{C}(G)$ for all $k \in V$, including boundary cases $y_k = 0$ ($Y e_k = 0 \in \mathcal{C}(G)$) and $y_k = 1$ ($Y(e_0 - e_k) = 0 \in \mathcal{C}(G)$) and both $k \notin \{i, j\}$ and $k \in \{i, j\}$.
  - Step 3 ($N(\mathrm{FR}(G)) \subseteq \mathrm{OH}(G)$): verified $Y_{ij} = 0$ on edges, $x \in \mathrm{FR}(G)$, and both odd-cycle sums (including $k = 1$, triangles).
  - Step 4 ($\mathrm{OH}(G) \subseteq \mathrm{SA}^{(3)}(G)$): verified $x_{u,v} = y_u + y_v \in [0, 1]$ on $H = K_1 \vee G$, $\Phi_x(C, F) \ge |F| - 2 \sum_{u \in V_{FF}} y_u$, Case 1 ($F = E(C)$, both $0 \notin V(C)$ and $0 \in V(C)$), and Case 2 ($F \subsetneq E(C)$ disjoint paths $R_r$, including $\ell_r = 1, 2, \ge 3$, odd $|F|$ forcing at least one odd $\ell_r$), yielding $\hat{y} \in \mathrm{SA}^{(3)}(G)$ via Lemmas 3 and 1.
- **Corollary B ($\mathrm{tw}(G) \le 2 \implies \mathrm{rk}(G, w) \le 3$, L252–259):** Verified bag distributions $\mu_u$ (including $|B_u| < 3$ and empty separators for disconnected graphs), running-intersection top-down sampling yielding $S$ a.s. stable with $\mathbb{P}(i \in S) = x_i$, $\mathrm{SA}^{(3)}(G) = \mathrm{ST}(G)$, and attainment $f_{G,w} \in H_3$ since $H_3$ is a finitely generated closed polyhedral cone.
- **Theorem C & Remark L304 (L263–326):** Verified every dual feasibility condition, every primal polynomial expansion, and the fixed Remark L304 (exact corollary of Theorem C Part 1, noting $y'_e = 0\ \forall e \in E \implies y'_S = 0$ for all $|S| \le 4$ containing an edge in $H_4^*(V)$).

No mathematical gaps, errors, or edge-case failures were found.

---

## 3. Independent Exact-`Fraction` Computation & Verifier Check

An independent exact-`Fraction` script (written before reading `verify.py` or `notes/check-check-2.md`) passed 100%:

- **Lemma 2 (`clip_d`):** `200` exact-`Fraction` points across $n = 2..6$ (including non-cut $2/3$-metric blends in $\mathrm{MET}_{n+1} \setminus \mathrm{CUT}_{n+1}$) -> `0` failures on $\mathrm{MET}_{n+1}$ membership and Properties (1)–(3).
- **Theorem C Part 1 ($K_5 + p(2)$, $t = 4$):** Independently verified all `240` $H_4^*(V)$ constraints for both $y$ (objective `11/8`) and $y^{\mathrm{sa}}$ (objective `43/32`, vanishing on all edge-containing sets), exact expansion of $P(x)$ (L290–295) mod $\langle x_i x_j : ij \in E \rangle_4 + \mathcal{I}$ matching $\frac{43}{32} - w^T x$, **and** AST-extracted independent verification of all `44` terms of `cert_h4` in `verify.py` L438–483 (all positive `Fraction` weights, disjoint size-4 supports, expanding identically to $\frac{11}{8} - p_{G, w}$).
- **Theorem C Part 2 ($H_2$, $t = 3$):** Independently verified all `32` $H_3^*(V)$ constraints for $y$ (objective `7/3`), exact expansion of $R(x)$ (L313–316) matching $\frac{7}{3} - p_{H_2, \mathbf{1}}$, and exact expansion of $Q(x)$ (L323) mod $\langle E(H_2) \rangle_3 + \mathcal{I}$ matching $2 - \sum_{i=0}^3 x_i$.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/laurent-1305.7319-handelman-ls1/verify.py` exited `0` with `ALL CHECKS PASSED (zero-float exact Fraction arithmetic).` (`2,120` `clip_d` steps, Lemma 3 + Theorem A on `K_4, K_5, C_5, W_5, G_2` + 12 random $n=5$ graphs, and Theorem C Parts 1–2).

### Non-blocking Editorial / Verifier-Metadata Notes (Not Mathematical Gaps)

1. **`PROOF.md` L280:** The exact equality $p_{\mathrm{han}}^{(4)}(K_5+p(2), w) = 11/8$ (specifically the upper bound $\le 11/8$) relies on the explicit 44-term rational $H_4$-certificate in `verify.py` L438–483 (independently verified above); note that the strict separation $p_{\mathrm{han}}^{(4)} \ge 11/8 > 43/32 = \mathrm{sa}^{(4)}$ is already completely self-contained inside `PROOF.md`.
2. **`verify.py` test-harness metadata (L1, L18–19, L193, L199, L392):** Every mathematical computation in `verify.py` uses exact `fractions.Fraction` with zero floats, though the random test-instance generators on L193, L199, L392 use float thresholds (`0.5`, `0.6`) with `rng.random()`, and docstring item 6 (L18–19) mentions treewidth-$\le 2$ extreme-point sanity checks not run as a separate function in `main()`. Neither affects the validity of the proof or the exact certificates.
