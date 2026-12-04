# Independent Gate 1+2 Check (`check-3`): `targets/blaser-0707.4565-interlace-open-lines/`

- **Checked by:** `check-3` (`2026-12-02`)
- **Primary source verified:** `tools/.arxiv_cache/eprint/0707.4565/interlace_complexity.tex` (`arXiv:0707.4565v3`, Markus Bläser & Christian Hoffmann, *"On the Complexity of the Interlace Polynomial"*; preliminary version *STACS 2008*, LIPIcs Vol. 1, `doi:10.4230/LIPIcs.STACS.2008.1337`)
- **Target & Proof files:** `targets/blaser-0707.4565-interlace-open-lines/TARGET.md` (`L1–45`), `PROOF.md` (`L1–94`), `verify.py` (`L1–502`), `notes/novelty-gate2-watch-6.md` (`L1–14`)
- **Verdict:** **PASS** (`0` math/statement blockers; `2` tiny non-blocking nits `N1–N2` noted below)

---

## 1. Statement Faithfulness (Verbatim Check vs. `interlace_complexity.tex`)

1. **Graph model (`L225–231`), Definitions (`def:q` `L234–243`, `L271–281`, `L307–317`), and Cloning (`lem:dupli` `L336–404`, `thm:p2p` `L423–432`):**
   - `TARGET.md L13–20` and `PROOF.md L3–9` match `interlace_complexity.tex` verbatim: undirected graphs allowing self-loops and forbidding parallel edges, symmetric $\mathbb{F}_2$-adjacency matrix $M(G)$ (`m_{i,j} = 1 iff {i,j} in E`, including diagonal entries `b` for self-loops), fixed real finite field extension $\mathbb{Q} \subseteq \tilde{\mathbb{Q}} \subseteq \mathbb{R}$ containing $\sqrt{2}$, $q(G; x, y) = P(G; \frac{x-1}{y-1}, y-1)$ (`y != 1`), $q_R(G; x) = q(G; x, 2) = P(G; x-1, 1)$, $q_N(G; y) = q(G; 2, y)$, and looped vs. loopless vertex cloning (`L340–342`: unlooped vertex cloning leaves no self-loop and no edge `{a, a'}`, preserving simplicity and bipartiteness; looped vertex cloning connects `{a, a'}` and adds a self-loop at `a'`).
2. **Primary Open Theorems / Corollaries (`thm:q_summary` `L839–855`, `cor:qR_complexity` `L867–873`, `cor:qN_complexity` `L739–750`):**
   - `TARGET.md L22–33` quotes `thm:q_summary`, `cor:qR_complexity`, and `cor:qN_complexity` verbatim.
   - `TARGET.md L36–41` accurately states all settled regimes (`q_R(\xi)` `#P`-hard for all $\xi \in \tilde{\mathbb{Q}} \setminus \{2\}$, settling $\xi \in \{0, 1 - 1/\sqrt{2}, 1 + 1/\sqrt{2}\}$; $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$ with $\upsilon \notin \{1, 0, -1\}$ `#P`-hard on simple bipartite graphs; $\upsilon = 2 - \xi$ with $\xi \notin \{1, 2\}$ `#P`-hard on graphs with self-loops), explicitly attributes $\upsilon = 1$ ($\xi \neq 1$) to William Whistler (`arXiv:2607.19713`), and honestly isolates the 5 boundary points $(2, 0), (1 \mp 1/\sqrt{2}, 0), (1 \mp \sqrt{2}, -1)$ left open due to the `thm:p2p_cycles` (`k=4`) / `prop:cycles` erratum.

---

## 2. Proof Audit (`PROOF.md L1–94`)

1. **Proposition 1 (Group-Cloning Interpolation, `L11–14`):**
   - Sound. Cloning $v \in V_i$ $(k_i - 1)$ times yields $O(|V|^2)$ vertices since $c = O(1)$; for $\tilde{\mathbb{Q}} \subseteq \mathbb{R}$ and $x_0 \notin \{0, -1, -2\}$, $1 + x_0 \in \mathbb{R} \setminus \{1, 0, -1\}$, so $z_i(k) = (1 + x_0)^k - 1$ takes pairwise distinct values for $1 \le k \le |V_i| + 1$; coordinate-by-coordinate 1D Lagrange interpolation recovers all coefficients of $P(G; u, z_1, \dots, z_c)$ in $\mathrm{poly}(|V|)$ time.
2. **Theorem 1 (Lines $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$, $\upsilon \notin \{1, 0, -1\}$, `L18–46`):**
   - Sound. For any multigraph $H = (V_H, E_H)$ without self-loops, $G_H = (V_H \sqcup E_H, E(G_H))$ is simple bipartite and cloning preserves simplicity and bipartiteness (`L340–342`). Since $M(G_H[S \cup T])$ has zero diagonal blocks, $\mathrm{rk}_{\mathbb{F}_2}(G_H[S \cup T]) = 2\,\mathrm{rk}_{\mathbb{F}_2}(B[S, T])$, making $(\pm \beta)^{\mathrm{rk}} = 2^{-\mathrm{rk}(B[S,T])}$ identically for both $u = +\beta$ and $u = -\beta$. Step 1's kernel identity `2^{m - rk(B[:, T])} = |ker(B[:, T]^T)|` holds because $H$ has no self-loops (`sigma_a + sigma_b = 0 mod 2` for each $e = \{a, b\} \in T$), giving $2^m F_H(w - 1) = \sum_{c=0}^n N_c(H) w^{n-c}$. Step 2's triangle gadget with $W = n_0 + 1, K = 2 W m_0 + n_0 + 1$ satisfies $\mathrm{cut}_H(\sigma) \le n_0 + 2 W m_0 < K$ whenever $\sigma_s = 0, \sigma_t = 0$ (as every triangle has at most $2$ cut edges in any 2-coloring), and for $\sigma_s = 0, \sigma_t = 1$ isolates vertex covers $S$ at $\mathrm{cut}_H(\sigma) \ge K + 2 W m_0$ with $|V_0 \setminus S| = k$, yielding $i_k(H_0) = \frac{1}{2} N_{K + 2 W m_0 + k}(H)$.
3. **Theorem 2 (Line $\upsilon = 2 - \xi$, $\xi \notin \{1, 2\}$, `L50–78`):**
   - **Case 1 (`x_0 = -2`, `L56`):** Exact 3-cycle formula (`thm:p2p_cycles` `L579`, `L635–645`, restoring the omitted $|V(G)|$ exponent on $p_3$) gives $p_3(-1, -2) = 9 \neq 0$, $q_3(-1, -2) = -10$, $X = -10/9 \notin \{0, -1, -2\}$, cleanly reducing to Case 2.
   - **Case 2 (`x_0 \notin \{0, -1, -2\}`, `L58–78`):** Schur-Complement Parity Characterization is completely valid: if $\mathbf{1}_S = B[S, T] y$, symmetric elimination zeroes $(v_0, S)$ and $(S, v_0)$ while preserving $(v_0, v_0) = 1 + 2(\mathbf{1}_S^T y) \equiv 1 \pmod 2$ and keeping $(v_0, T) = (T, v_0)^T = 0$ (minor expositional nit **`N1` (`L64`)**: parenthetical `"since B[S,T]^T 0 = 0"` appears to refer to preserving $(v_0, v_0) = 1 \pmod 2$ and $(v_0, T) = 0$; the math is immediate and verified directly). If $\mathbf{1}_S \notin \mathrm{Im}_{\mathbb{F}_2}(B[S, T])$, $(\mathbf{1}_S^T, 0)$ lies outside the row space of $\begin{pmatrix} 0 & B[S,T] \\ B[S,T]^T & 0 \end{pmatrix}$ and adding column $v_0$ increases rank by another $1$, yielding $\mathrm{rk}(M) = 2r + 2 \equiv 0 \pmod 2$. The $B(H_0)$ gadget (`m = 1 + n_0 + 3m_0`, `n = 1 + 2n_0 + 3m_0`, `k^* = 1 + n_0 + m_0`) forces `|T| >= k^*` via pairwise disjoint column groups covering rows $r_0, r_v, r_e$, forces $y = \mathbf{1}_{k^*}$ at $|T| = k^*$, and uniquely matches $(p_{e,1}, p_{e,2})$ iff $e \not\subseteq I$.
4. **Section 4 Erratum (`L82–94`):**
   - Confirmed directly against `interlace_complexity.tex L578–592`: `p_4 + q_4` mismatches $P(C_4; u, x)$ on $x$, $x^2 u^2$, and $x^3 u^2$; $P((K_2)_4; 3, 5) = 623\,033\,416 \neq 589\,834\,256 = p_4(3,5)^2 P(K_2; 3, q_4/p_4)$ (and also fails with subset-sum numerator `q_4^* = 9\,480`, yielding `842\,084\,416`); and $P((K_2)_4; u, -2) = P(K_2; u, -2) \neq P(K_2; u, -4)$ identically in $u$.

*(Minor non-blocking nit **`N2` (`verify.py L238`)**: comment says `"ALL 16 labeled graphs on n0<=3 + C4"`, while code checks all `8` labeled graphs on `n0=3` plus `C_4` and `K_4` — all `8` `n0=3` + `2` `n0=2` + `5` `n0=4,5` graphs are checked in `indep_check_check-3.py`.)*

---

## 3. Independent & Author Verification Runs

1. **Blind Independent Verifier (`notes/indep_check_check-3.py`, written before reading `verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/blaser-0707.4565-interlace-open-lines/notes/indep_check_check-3.py`
   - Output:
     - `Suite 0 (lem:p_q, lem:dupli, thm:p2p, 3-cycles): 53 checks PASS`
     - `Suite 1 (Prop 1 2-group cloning, Step 1 cut-weight, Step 2 #IS): 23 checks PASS`
     - `Suite 2 (Schur-complement parity, Prop 1 3-group, B(H_0) gadget): 5967 checks PASS`
     - `Suite 3 (4-cycle thm:p2p_cycles / prop:cycles erratum): 5 checks PASS`
     - `INDEP_CHECK_3_BLASER_0707_INTERLACE_PASS (7211 ms)`
   - Resources: `7.47 real`, `25149440` bytes max RSS (`~24 MB`), `exit 0`.
   - AST audit: `lines=850 floats=0 div=0 floordiv=0 random=0`.

2. **Author Verifier (`verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/blaser-0707.4565-interlace-open-lines/verify.py`
   - Output:
     - `AST_CLEAN`
     - `CLONING_AND_BIPARTITE_RANK_VERIFIED`
     - `THEOREM1_SQRT2_AND_QR_BETA_VERIFIED`
     - `THEOREM2_Y_EQ_2_MINUS_X_AND_QR0_VERIFIED`
     - `FOUR_CYCLE_ERRATUM_WITNESS_VERIFIED`
     - `PASS`
   - Resources: `13.30 real`, `64110592` bytes max RSS (`~61 MB`), `exit 0`.
   - AST audit: `lines=502 floats=0 div=0 floordiv=0 random=0`.

3. **Gate 2 Status:**
   - `notes/novelty-gate2-watch-6.md` (`2026-12-02T17:50Z`) is present and records **PASS (NOVEL / CLEAR)**.
