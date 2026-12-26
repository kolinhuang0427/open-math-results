# Adversarial Pass-1 Blind Pro Audit: `jelinkova-dmtcs542-seidel-mindeg`

**Verdict: `PASS`**

**Audited files (read-only; untouched):**
- `targets/jelinkova-dmtcs542-seidel-mindeg/TARGET.md` (58 lines)
- `targets/jelinkova-dmtcs542-seidel-mindeg/PROOF.md` (256 lines)
- `targets/jelinkova-dmtcs542-seidel-mindeg/verify.py` (558 lines)

---

## 1. Canonical VoR & Verbatim Fidelity (DMTCS / HAL Guard)

- **VoR PDF verified directly:** `https://dmtcs.episciences.org/542/pdf` (`HTTP 200`, `407,618` bytes, **24 pages** matching printed `pp. 19–42`, SHA-256 `6de9de36dcdf42857b054b6420c40f12abaa25191aab8191ab47e5df9a77ba6a` — exact match to `TARGET.md` L7, L17 and `PROOF.md` L5).
- **Published journal masthead confirmed:** PDF p. 1 (p. 19) prints `Discrete Mathematics and Theoretical Computer Science — DMTCS vol. 13:2, 2011, 19–42`, copyright `1365–8050 © 2011 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
- **HAL & Crossref checks:** HAL `hal-00990491` has `version_i: 1` (`Vol. 13 no. 2`, `19--42`, file `1531-6030-1-PB.pdf`, no `v2+`); Crossref `10.46298/dmtcs.542` confirms `published: 2011-05-10`, `volume: vol. 13:2`, `update-to: None`, `relation.is-same-as: hal-00990491v1`. **0 errata** on Episciences/Crossref.
- **Independent check of `arXiv:1603.00254v1`:** Confirmed directly via the arXiv API abstract (Jelínek–Jelínková–Kratochvíl, March 1, 2016, *"On the hardness of switching to a small number of edges"*) that it corrects only Section 4 of `dmtcs.542` (switching to at most $k$ edges), completely unrelated to §7 Open Problem 2.
- **Verbatim definitions & open problem check:**
  - Definition 2.2 (VoR p. 21 / PDF p. 3): $S(G, A) = (V_G, E_G \triangle \{xy : x \in A, y \in V_G \setminus A\})$. Exact match in `TARGET.md` L23 and `PROOF.md` L9.
  - Section 7 Open Problem 2 (VoR p. 40 / PDF p. 22):
    > **Parameterization above guaranteed value** It is not known whether it is possible to decide in polynomial time whether the input graph is switching-equivalent to a graph having all degrees at least $\lceil n/2 \rceil + k$, where $k$ is a fixed constant.
    - Exact character-for-character match (including exact ceiling $\lceil n/2 \rceil + k$) in `TARGET.md` L27 and `PROOF.md` L7.

---

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

### 2.1 Theorem 1(1) — Trivial Regime ($k \le -1$, plus even-$n$, $k = 0$) (`PROOF.md` L13–30)
- Maximizing $|E(S(G, A))|$ over $A \subseteq V$ yields $(n - 1) - 2 d_{S(G,A)}(u) \le 0 \implies d_{S(G,A)}(u) \ge (n - 1)/2$ for every $u \in V$.
- Odd $n = 2r + 1$: $d(u) \ge r = \lceil n/2 \rceil - 1 \ge \lceil n/2 \rceil + k$ for all $k \le -1$.
- Even $n = 2r$: $d(u) \ge r - 1/2 \implies d(u) \ge r = \lceil n/2 \rceil \ge \lceil n/2 \rceil + k$ for all $k \le 0$.
- Boundary cases verified: $n = 0$ vacuously YES; $n = 1$ ($K_1$, $\lceil 1/2 \rceil = 1$) YES iff $k \le -1$ (NO for $k = 0$); $n = 2$ ($\overline{K_2} \sim K_2$) YES for $k \le 0$; odd-$n$ empty graphs $\overline{K_1}, \overline{K_3}, \overline{K_5}$ are NO-instances at $k = 0$ (max achievable $\delta$ is $(n - 1)/2$). Greedy edge-increasing algorithm terminates in $\le \binom{n}{2}$ switches and $O(n^3)$ time. Exact.

### 2.2 Seidel Matrix & Lemma 1 (Twin-Lock) (`PROOF.md` L33–48)
- $\sigma_x(u) = x_u (Bx)_u = 2 d_{S(G,A)}(u) - (n - 1)$, invariant under $x \mapsto -x$ ($S(G, V \setminus A) = S(G, A)$).
- For odd $n$, $d_{S(G,A)}(u) \ge \lceil n/2 \rceil + k \iff \sigma_x(u) \ge t := 2k + 2 \ge 2$. Exact.
- Lemma 1 (L40–48): for exact true twins ($B_{uv} = +1, B_{uw} = B_{vw}$) with $x_u = -x_v$, $\sigma_x(u) + \sigma_x(v) = -2 < 2t$; for exact anti-twins ($B_{uv} = -1, B_{uw} = -B_{vw}$) with $x_u = x_v$, $\sigma_x(u) + \sigma_x(v) = -2 < 2t$. Exact.

### 2.3 Lemma 2 — $3\mathrm{SAT}$ to Padded Monotone $3$-CNF (`PROOF.md` L51–65)
- Handles every edge case: empty clause $\to$ fixed 5-variable 20-clause UNSAT monotone $3$-CNF (every assignment has $\ge 3$ ones or $\ge 3$ zeros); tautological clauses deleted; duplicate literals deduplicated; unit propagation to fixpoint (empty remainder $\to$ fixed satisfiable $(v_1 \lor v_2 \lor v_3)$ on $N_0 = 3$ variables).
- Negated-variable replacement $\bar{y}_i$ with $(y_i \lor \bar{y}_i) \land (\neg y_i \lor \neg \bar{y}_i)$ and length-2 clause padding with 3 fresh variables $(a_c, b_c, d_c)$ preserve exact satisfiability, guarantee $3$ distinct variables per clause, pure monotonicity, $M \ge 1$, and $N_0 \ge 3$ (even if the simplified formula had only $2$ variables in length-2 clauses, adding $a_c, b_c, d_c$ guarantees $N_0 \ge 5 \ge 3$).
- Appending $N = N_0$ unused dummy variables makes satisfiability equivalent to existence of a balanced ($\sum_{i=1}^{2N} \alpha_i = 0$) satisfying assignment. Runs in linear time. Exact.

### 2.4 Main Reduction — Theorem 1(2) for Every Fixed $k \ge 0$ (`PROOF.md` L68–245)
- **$\mathrm{NP}$-membership (L71):** Guesses $A \subseteq V$ and checks $\delta(S(G, A)) \ge \lceil n/2 \rceil + k$ in $O(n^2)$ time. Exact.
- **Parameters, parity & prefix bounds (L77–111):**
  - $m = M + 1 \ge 2$, $K = M + 3 \ge 4$, $s = 2mK + M + t + 4$, $U_{\mathrm{sz}} = 2Ns + M + 2mK \equiv M \pmod{2}$, $K_Q = U_{\mathrm{sz}} + t + 2 \equiv M \pmod{2}$.
  - $R \equiv M - 1 + K_Q \equiv 1 \pmod{2}$ (always odd), $R - K_Q \equiv M - 1 \pmod{2}$, $Q_{\mathrm{sz}} = 2L - K_Q > L > 0$, $n = 4L + R - t - 2$ (always odd), polynomial in $|\psi|$ for every fixed $k \ge 0$. *(Minor non-blocking note on L89: writing $O(NM^2 + k)$ is exact for fixed $k \ge 0$, though as a function of $(N, M, k)$ jointly $U_{\mathrm{sz}}$ scales as $O(N(M^2 + k))$.)*
  - Every $u \in U$ satisfies $b_u - K_Q \equiv R \pmod{2}$ and $|b_u| \le 6s + 2mK + M + 1$, giving $|b_u'| \le R_0 - 1 < R$ and hence $m_u = (R + b_u')/2 \in \mathbb{Z} \cap (0, R)$. Exact.
- **Soundness ($\Rightarrow$, Steps 1–5, L125–219):**
  - **Step 1 (L127–130):** Exact true twins in $P^+$, $P^-$, and each $V_i$ (all vertices in $V_i$ share identical $d_i, b_u, m_u$, hence identical $A$-adjacencies), and exact anti-twins across $P^+ \times P^-$ force WLOG $x|_{P^+} = +1$, $x|_{P^-} = -1$, and monochromatic $x|_{V_i} \equiv x_i \in \{\pm 1\}$; $P^+ \cup P^-$ contributes $+2L$ to every $w \in Q \cup A \cup U$. Exact.
  - **Step 2 (L132–153):** Comparing $f_Q$ vs. $f_A$ gives $\sigma_x(q) \le -t - R - 1 < t$ when $f_Q \ge f_A, f_Q \ge 1$ and $\sigma_x(a) \le -3L - t - 11 < t$ when $f_A > f_Q$, forcing $x|_{Q \cup A} = +1$ and exact external bias $2L - Q_{\mathrm{sz}} + (2m_u - R) = b_u$ on every $u \in U$. Every sign checked (including $-(-1) = +1$ for self-omission in $Q \setminus \{q\}$ and $A \setminus \{a\}$). Exact.
  - **Step 3 (L155–198):**
    - $|\Sigma| \ge 4$: choosing $i$ with $x_i = \mathrm{sgn}(\Sigma)$ gives $\sigma_x(u) \le (2s - 1) - 4s + 1 + 2M + 2mK = -2mK - 2t - 8 < t$. Exact.
    - $\Sigma = +2$: $h_r^- \ge 4s - 2mK + 1 > t + 1$ forces $p_- = 0$ ($x|_{Z_-} = +1$). Then for every $z \in Z_+^{(r)}$ (without assuming monochromaticity inside $Z_+^{(r)}$!), $\sigma_x(z) = x_z h_r^+ + 1$ with odd $h_r^+ = 2(f + r - p_+) + 1$, forcing $x_z = +1 \iff r \ge c := p_+ - f$. Boundary checks rule out $c \le 0$ ($mK - f \ge M^2 + 3M + 3 > 0$) and $c \ge K$ ($-f \le 0 < K$), giving $1 \le c \le K - 1$ and $(m + 1) p_+ = m(K + f)$, hence $(M + 2) \mid (M + 3 + f)$, impossible because $M + 2 < M + 3 \le M + 3 + f \le 2M + 3 < 2(M + 2)$ for all $0 \le f \le M$. Exact.
    - $\Sigma = -2$: $h_r^+ \le -4s + 2M + 2K - 1 < -t - 1$ forces $p_+ = 0$ ($x|_{Z_+} = -1$). Setting $q_- := mK - p_-$ yields the identical equation $h_r^- = 2(f + r - q_-) + 1$ and the identical contradiction $(M + 2) \mid (M + 3 + f)$. Exact.
    - Since $\Sigma$ is even, $\Sigma = 0$. Exact.
  - **Step 4 (L201–211):** At $\Sigma = 0$, $h_r^+ \le -2s + 2M + 2K - 1 < -t - 1 \implies p_+ = 0$, and $h_r^- \ge 2s - 2mK + 1 > t + 1 \implies p_- = 0$, so $\sum_{Z_+ \cup Z_-} x_z = 0$. Any $c_j \in C$ with $x_{c_j} = -1$ has $\sigma_x(c_j) \le -(6s + M - 1) + (M + 1 - 2f) + 6s = 2 - 2f \le 0 < t$, forcing $f = 0$ ($x|_C = +1$). Exact.
  - **Step 5 (L214–219):** Each $c_j \in C_+$ (resp. $C_-$) has $\sigma_x(c_j) = 2s(3 \pm \sum_{i \in c_j} x_i) \ge t > 0$, forcing at least one true (resp. false) literal, so $\alpha = (x_1, \dots, x_{2N})$ is a balanced satisfying assignment of $\Phi$. Exact.
- **Completeness ($\Leftarrow$, L223–245):** Every block ($P^+, P^-, Q, A, V_i, C, Z_+^{(r)}, Z_-^{(r)}$) verified line-by-line to satisfy $\sigma_x(v) \ge t$ for all $v \in V$. Exact.

---

## 3. Audit of `verify.py`, Clean-Room Verification, and Hygiene

- **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/jelinkova-dmtcs542-seidel-mindeg/verify.py` exited with code `0`, verbatim stdout matching `TARGET.md` L46–50:
  ```text
  PADDING_GADGETS_OK truth_rows=32 unsat5_assigns=32
  Z_THRESHOLD_OK exh_m1_masks=1536 fixed_point_checks=50030
  INSTANCES_OK count=12 k0_n=4081 k0_min_deg=2056 k0_need=2041
  EXPLICIT_MATRIX_OK n=2885 t=2 anti_twin_sum=-2
  ALL_CHECKS_PASSED
  ```
- **AST & code audit:** `4983` AST nodes, `imports=[]`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `uops=['Not', 'USub']`; all four checks are non-vacuous and match docstrings and `TARGET.md` / `PROOF.md` descriptions. *(Tiny harmless comment nit at `verify.py:345`: comment says `subtract s*sum(bad)` where the code rightly asserts `sig_bad + s * sum(bad) == 0` because $B(V_i, c_0) = -1$ outside $c_0$.)*
- **Independent zero-shared-code clean-room checker** (`/tmp/audit4_jelinkova_cleanroom.py`, deleted after run):
  1. Exhaustively tested Seidel switching and the $O(n^3)$ greedy edge-increasing algorithm on all $75$ labeled graphs of order $n \in \{1, 2, 3, 4\}$ plus $34$ graphs of order $n = 6$ (empty, complete, $K_{1,5}$, $C_6$, $30$ random graphs; $109$ graphs total) and verified odd-$n$ $k = 0$ NO-instances $\overline{K_1}, \overline{K_3}, \overline{K_5}$.
  2. Implemented Lemma 2 end-to-end (empty formula, empty clause, tautology, unit SAT/UNSAT, 2-variable SAT/UNSAT, 3-variable SAT; $9$ cases) and verified exact equisatisfiability with balanced assignments via an independent DPLL solver.
  3. Exhaustively tested all $2^{16} = 65,536$ **joint** (possibly non-monochromatic) sign vectors on $Z_+ \cup Z_-$ for $M = 1, k = 0$ across all $4$ combinations $(\Sigma, f) \in \{+2, -2\} \times \{0, 1\}$ ($262,144$ joint masks), confirming zero valid solutions, plus $(M + 2) \nmid (M + 3 + f)$ for all $M \in \{1, \dots, 50\}, 0 \le f \le M$ ($1325$ checks).
  4. Built the **complete explicit $n \times n$ Seidel matrices** for $(k = 0, N = 3, M = 1)$ ($n = 2885$) and $(k = 1, N = 3, M = 1)$ ($n = 3125$), verifying exact symmetry, zero diagonal, $\pm 1$ off-diagonal, switched degree $\ge \lceil n/2 \rceil + k$ on **all $6010$ rows** (every single vertex) for a balanced SAT witness, exact clause score $0 < t$ for a balanced falsifying assignment, and failure under single-vertex flips in $Q, A, C, Z_+, Z_-$.
  - Verbatim clean-room stdout:
    ```text
    CLEAN_ROOM_JELINKOVA_DMTCS542_OK small_graphs=109 lemma2_cases=9 joint_z_masks=262144 nondiv=1325 full_rows=6010
    ```
- **Hygiene & index checks:**
  - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status='candidate'`, `owner='scout-4'`, `contested=False`).
  - Balanced delimiters: `TARGET.md` (`$$=0`, `$=194`), `PROOF.md` (`$$=60`, `$=1162`).
  - `0` body leaks, `0` siblings, `0` `CONTESTED.md`, `0` `__pycache__` / `*.pyc`, `## Scope and Non-Claims` present in both (`TARGET.md` L53, `PROOF.md` L249).
