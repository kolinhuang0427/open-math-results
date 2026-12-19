# Blind Audit Report — `targets/gomo-1982-hamilton-tolerance`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, and the primary paper Giannopoulou & Mertzios *SIDMA* 2016 before completing independent mathematical & pure-integer/Fraction verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T09:24Z`
- **Target:** `targets/gomo-1982-hamilton-tolerance/` — specifically **Theorem 1** (`Hamiltonian Cycle` and `Hamiltonian Path` $\mathsf{NP}$-complete on split multitolerance graphs, Parra 1998 / Golumbic–Trenk 2004 / Giannopoulou–Mertzios *STACS 2015* & *SIDMA 2016*, `arXiv:1412.1543v2`)
- **Verdict:** **PASS** *(for the claimed scope of Theorem 1: **multitolerance graphs**; tolerance graphs remain open as explicitly disclosed in `PROOF.md` L8 and `TARGET.md` L31–32)*

---

## 1. Primary Source & Verbatim Definition Fidelity

Independently fetched and read `https://mertzios.net/papers/Jour/Jour_Dominating-Multitolerance.pdf` (Giannopoulou & Mertzios, *SIAM J. Discrete Math.* **30**(3):1685–1725, 2016, `doi:10.1137/15M1039468`) and `https://arxiv.org/abs/1412.1543`:

1. **Verbatim multitolerance definition check (*SIDMA* 2016, p. 1686):**
   - Closed interval $I = [l, r]$, tolerant points $l_t, r_t \in I$, $I_{l_t, r_t}(\lambda) = [l + (r_t - l)\lambda,\; l_t + (r - l_t)\lambda]$ for $\lambda \in [0, 1]$, $\tau_v = \mathcal{I}(I_v, l_{t, v}, r_{t, v})$ (bounded $v \in V_B$) or $\tau_v = \{\mathbb{R}\}$ (unbounded $v \in V_U$), and $uv \in E \iff (\exists Q_u \in \tau_u : Q_u \subseteq I_v) \lor (\exists Q_v \in \tau_v : Q_v \subseteq I_u)$.
   - Matches `PROOF.md` §2 (L16–20) **verbatim**.
2. **Verbatim 2D shadow representation check (*SIDMA* 2016, Def. 7–8, Lemmas 10–12, pp. 1690–1693):**
   - $p_v = (l_v, \Delta_{\mathrm{sh}} - (r_v - l_v))$ for $v \in V_U$; $L_w = [(l_w, \Delta_{\mathrm{sh}} - (l_{t, w} - l_w)),\; (r_{t, w}, \Delta_{\mathrm{sh}} - (r_w - r_{t, w}))]$ for $w \in V_B$ with slope $\le 1$ (angle in $[-\pi/2, \pi/4]$); shadow $S_t = \{(x, y) : x \le t_x,\; y - x \le t_y - t_x\}$; adjacency $p_v \in S_u$ ($V_U$–$V_B$) and $L_v \cap S_u \neq \emptyset \lor L_u \cap S_v \neq \emptyset$ ($V_B$–$V_B$).
   - Matches `PROOF.md` L22 and L72–73 **verbatim**.
3. **Open problem & scope fidelity (*SIDMA* 2016, p. 1686 & Concluding Remarks):**
   - Both the minimum dominating set and Hamiltonicity problems were highlighted as major open problems on tolerance and multitolerance graphs (with ISGCI still listing `Hamiltonian cycle` and `Hamiltonian path` as unknown on both `multitolerance` and `tolerance`).
   - `PROOF.md` L8 and `TARGET.md` L31–32 honestly state that Theorem 1 resolves the **multitolerance** half (sharpening weakly-chordal hardness down to split multitolerance graphs) while leaving **tolerance graphs** open.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 3 — Lemma 1 (Universal Two-Interval Split Realization, L28–74):** **Sound.**
  - Verified $\Delta = 10(p + q + 4) > q$, strictly positive lengths on $V_U = A \sqcup W$, and independent-set property of $V_U$ ($\tau_v = \{\mathbb{R}\}$).
  - Verified tie-breaker $\varepsilon_j = \frac{j}{8(M+2)} \in (0, \frac{1}{8})$ gives strict integer separation $a_{0, j} \le s \le a_{1, j} \iff s \in I_j$ and $w_{0, j} \le t \le w_{1, j} \iff t \in J_j$ (including $J_j = \emptyset \implies w_{0, j} > q + \frac{5}{8} > q$).
  - Verified algebraically: $m_j = \frac{2 a_{0, j} + \frac{1}{2} w_{0, j}}{a_{0, j} + w_{0, j}} \in (\frac{1}{2}, 2)$, $y_{0, j} = \frac{\frac{3}{2} a_{0, j} w_{0, j}}{a_{0, j} + w_{0, j}} > 0$, $\frac{y_{0, j}}{2 - m_j} = a_{0, j}$, $\frac{y_{0, j}}{m_j - \frac{1}{2}} = w_{0, j}$.
  - Verified strict ordering $l_j = u_{1, j} < 0 < r_{t, j} = a_{1, j} < p + 1 < l_{t, j} = \Delta - \frac{1}{2} w_{1, j} < \Delta < r_j = v_{2, j} + \Delta$ and affine relation $v_j(\lambda) = y_{0, j} + m_j u_j(\lambda)$ for all $\lambda \in [0, 1]$.
  - Verified all 3 adjacency blocks:
    1. **$K$ is a clique:** For $y_{0, j} \le y_{0, k}$, $\lambda^* = \frac{-u_{1, j}}{u_{2, j} - u_{1, j}} \in (0, 1)$ gives $I_{L_j}(\lambda^*) = [0, y_{0, j} + \Delta] \subsetneq [l_k, r_k] = I_{L_k}$.
    2. **$L_j$–$A$ edges:** Existence of $\lambda \in [0, 1]$ with $u_j(\lambda) \ge s$ and $y_{0, j} + m_j u_j(\lambda) \le 2s$ holds iff $s \le a_{1, j}$ and $y_{0, j} + m_j s \le 2s \iff a_{0, j} \le s \le a_{1, j} \iff s \in I_j$.
    3. **$L_j$–$W$ edges:** Existence of $\lambda \in [0, 1]$ with $v_j(\lambda) \le -\frac{1}{2} t$ and $(v_j(\lambda) - y_{0, j})/m_j \ge -t$ holds iff $t \le w_{1, j}$ and $(m_j - \frac{1}{2}) t \ge y_{0, j} \iff w_{0, j} \le t \le w_{1, j} \iff t \in J_j$.
  - Verified shadow slope equals $1 - m_j \in (-1, \frac{1}{2}) \subset (-\infty, 1)$ and exact rational coordinate numerators/denominators are $O(M^2(p + q)^2)$ (after canceling the common factor $2(A_0 + W_0)$ in $u_{1, j}$), taking $O(\log(p + q + M))$ bits and $O(p + q + M)$ arithmetic operations.

- **Section 4 — `Hamiltonian Cycle` on Split Multitolerance Graphs (L77–102):** **Sound.**
  - Reduces from `Hamiltonian Cycle` on 3-regular bipartite graphs (Akiyama–Nishizeki–Saito 1980, $n \ge 3$).
  - **Claim 1:** $|I| = |K| = 3n$ with $I$ independent forces $2|I| = 6n = 2|K|$ cross-edges in any Hamiltonian cycle of $G_H$, hence $0$ clique edges inside $K$.
  - **Claim 2:** Each 5-vertex gadget $G_{y_i} = \{k_{i,1}, k_{i,2}, k_{i,3}, w_{i,1}, w_{i,2}\}$ has $N_{B_H}(w_{i,1}) = N_{B_H}(w_{i,2}) = \{k_{i,1}, k_{i,2}, k_{i,3}\}$, forcing exactly $4$ internal edges and $6 - 4 = 2$ cut-edges leaving from two distinct $k_{i, a}, k_{i, b}$ to distinct $a_{r_a}, a_{r_b}$ (since each $k_{i, \alpha}$ has unique external neighbor $a_{r_\alpha}$). Exact bijection with Hamiltonian cycles of $H$.

- **Section 5 — `Hamiltonian Path` on Split Multitolerance Graphs (L105–125):** **Sound.**
  - Splits $x_1$ into consecutive false twins $(x_1', x_1'')$ flanked by degree-1 pendants $(s, t)$ via $k_s$ ($[1,2], \emptyset$) and $k_t$ ($[3,4], \emptyset$).
  - $|I'| = 3n + 3 = |K'| + 1$ forces strict $I'$-$K'$ alternation ($0$ edges inside $K'$).
  - Degree-1 vertices $s, t$ with degree-2 neighbors $k_s, k_t$ force $s - k_s - x_1'$ and $x_1'' - k_t - t$ as endpoints; removing $\{s, k_s, k_t, t\}$ leaves a Hamiltonian $(x_1', x_1'')$-path $P_0$ on $6n + 1 \ge 19$ vertices whose unique neighbors $u_1, u_2 \in \{k_a, k_b, k_c\}$ of $x_1', x_1''$ must be distinct (otherwise $x_1' - u_1 - x_1''$ would be the whole path of length $2$, contradicting $6n + 1 \ge 19$). Identifying $x_1', x_1'' \mapsto a_1$ gives an exact bijection with Hamiltonian cycles of $B_H$ (hence $H$).

---

## 3. Independent Pure-Integer/Fraction Verification (BEFORE Reading `verify.py`)

Wrote an independent pure-integer/`Fraction` script (`audit_gomo_independent.py`, AST-audited: 0 floats, 0 complex literals, 0 `/` true divisions) implementing BOTH geometric adjacency definitions from scratch (Def A: exact $\lambda \in [0, 1]$ feasibility on Parra/SIDMA tolerant intervals; Def B: exact 2D half-plane shadow clipping for Mertzios Def. 7–8 & Lemmas 11–12) plus independent Hamiltonian-cycle/path solvers (Held-Karp bitmask DP, pure-Python backtracking, and `Glucose4` + lazy subtour cut SAT over ALL edges including ALL clique edges in $K$):

- **Stage 0:** AST audit PASS (`0` floats, `0` complex, `0` true divisions).
- **Lemma 1 (100 random split graphs):** `100/100` random instances ($p, q \in [1, 10]$, $M \in [1, 12]$, including $J_j = \emptyset$ and duplicate targets) verified $l_j < r_{t, j} < l_{t, j} < r_j$, shadow slope $< 1$, and **Target Split Graph == Def A == Def B (Shadow)** with `0` mismatches.
- **Sections 4 & 5 (15 cubic bipartite graphs, full-graph check including ALL clique edges):** `K_{3,3}`, `Q_3`, `2 x K_{3,3}`, 10 random cubic bipartite graphs ($n \in \{4, 5, 6\}$), and the 2-connected 20-vertex graph $H_{20}$ (which HAS a Hamiltonian path yet NO Hamiltonian cycle, tested at BOTH non-hub $x_1 = 1$ and separator-hub $x_1 = 10$, $|V(G_H)| = 60$, $|V(G_H^{\mathrm{path}})| = 65$): `15/15` (`12` YES, `3` NO) exact match across Def A, Def B, `has_ham_cycle(G_H) == has_ham_cycle(H)`, and `has_ham_path(G_H^path) == has_ham_cycle(H)`.

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected, AST-audited, and ran `targets/gomo-1982-hamilton-tolerance/verify.py` (`python -B -W error -u`) ONLY after completing all independent checks above:
- AST check: PASS (`0` floats, `0` complex literals, `0` `ast.Div`).
- Execution: exited 0 cleanly; `16/16` full-graph SAT (`Cadical195` + lazy subtour cuts) + exact `Fraction` checks passed (`14` YES, `2` NO for both Cycle and Path, `0` mismatches between interval-and-tolerant-points and Mertzios shadow definitions, including $H_{10}$ with `HamPath=True/HamCyc=False` at both `split_x0=0` and `split_x0=9`).

---

## 5. Minor Non-Blocking Editorial & Bookkeeping Notes

1. **Bibliographic citation nit (`TARGET.md` L10 & `PROOF.md` L8):** Giannopoulou & Mertzios (2016) appeared in *SIAM J. Discrete Math.* **30**(3):1685–1725 (`doi:10.1137/15M1039468`), not `30(1):429–460`.
2. **Terminology nit (`TARGET.md` L30 & `PROOF.md` L130):** $H_{10}$ is 2-connected, so `x_0 = 9` is a vertex of a 2-vertex separator (`{x_hub, y_hub}`), not a 1-cut-vertex. (The proof in §5 is completely unaffected; it holds for every vertex $x_1$.)
3. **Target split bookkeeping (`TARGET.md` L31–32):** Theorem 1 resolves **multitolerance graphs** (both `Hamiltonian Cycle` and `Hamiltonian Path`) while **tolerance graphs** remain open; as `TARGET.md` L32 recommends, split the solved multitolerance target out before marking anything solved so tolerance-only stays open/parked.

---

## 6. Final Verdict

**PASS** — Theorem 1, Lemma 1, and Sections 4–5 are completely rigorous, self-contained, verified under both the Parra/Golumbic–Trenk/Giannopoulou–Mertzios interval-and-tolerant-points definition and Mertzios's 2D shadow representation, and definitively prove $\mathsf{NP}$-completeness of both `Hamiltonian Cycle` and `Hamiltonian Path` on split multitolerance graphs.
