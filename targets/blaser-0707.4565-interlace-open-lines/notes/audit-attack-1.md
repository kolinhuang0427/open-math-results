# Blind Pro Gate 3 Adversarial Audit: `blaser-0707.4565-interlace-open-lines`

- **Auditor:** `attack-1` (Pro, strictly blind — `notes/check-check-3.md` and `notes/indep_check_check-3.py` were NOT read)
- **Date (UTC):** `2026-12-04`
- **Target:** `targets/blaser-0707.4565-interlace-open-lines/` (`Markus Bläser & Christian Hoffmann`, *"On the Complexity of the Interlace Polynomial"*, `arXiv:0707.4565v3` / *STACS 2008*, `LIPIcs` Vol. 1, `doi:10.4230/LIPIcs.STACS.2008.1337`)
- **Verdict:** **PASS (`0` blocking defects; `2` tiny non-blocking notes `N1–N2`)**

---

## 1. Primary-Source Fidelity & Novelty Check

- **Primary source (`tools/.arxiv_cache/eprint/0707.4565/interlace_complexity.tex`):** Directly checked lines `1–220`, `220–410`, `410–565`, `565–660`, and `720–900`. All definitions and theorems quoted in `TARGET.md` and `PROOF.md` match verbatim:
  - Undirected graphs without multiple edges, self-loops allowed, symmetric $\mathbb{F}_2$-adjacency rank (`L225–231`).
  - $q(G; x, y)$ (`def:q`, `L234–243`), $P(G; u, \mathbf{x})$ (`L271–274`), `lem:p_q` (`L277–281`), fixed finite real extension $\mathbb{Q} \subseteq \tilde{\mathbb{Q}} \subseteq \mathbb{R}$ (`L307–317`), $q_N(y) = q(2, y)$ (`L121`), $q_R(x) = q(x, 2)$ (`L123`).
  - `lem:dupli` (`L340–385`), `thm:p2p_cycles` / `prop:cycles` (`L574–646`), `cor:qN_complexity` (`L739–750`), `thm:p_summary` (`L808–818`), `thm:q_summary` (`L839–855`), `cor:qR_complexity` (`L867–873`).
- **Scope & Prior Art:** `notes/watch-1-prior-art.md` and `notes/novelty-gate2-watch-6.md` establish zero overlap with Whistler (`arXiv:2607.19713v2`, settling only $\upsilon = 1$), `38/38` *STACS 2008* citers, `66/66` ABS2004 citers, and `9/9` Hoffmann PhD citers (with Hoffmann's Anubis-gated 2010 PhD PDF and paywalled books properly disclosed). `PROOF.md` settles:
  1. Complete `#P`-hardness dichotomy for $q_R(\xi)$ (`cor:qR_complexity`): `#P`-hard for every $\xi \in \tilde{\mathbb{Q}} \setminus \{2\}$ (`FP` at $\xi = 2$).
  2. Both open lines $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$ for all $\upsilon \notin \{1, 0, -1\}$ (already on simple bipartite graphs), including $q_N(1 \pm \sqrt{2})$ (`cor:qN_complexity`) and $q_R(1 \pm \beta)$.
  3. Open line $\upsilon = 2 - \xi$ for all $\xi \notin \{1, 2\}$ (including $q_R(0) = P(-1, 1)$ and $q(3, -1) = P(-1, -2)$) on graphs with self-loops.
  4. Verified erratum refuting `thm:p2p_cycles` ($p_4, q_4$) and `prop:cycles` ($P(u, -4) \le_m P(u, -2)$).

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md L1–94`)

1. **Proposition 1 (Group-Cloning Interpolation, `L11–14`):** **SOUND.**
   - Vertex cloning commutes across distinct vertices (both unlooped false twins and looped true-twin cliques), yielding $G^{(k_1, \dots, k_c)}$ with $\le |V|(|V|+1) = O(|V|^2)$ vertices and preserving simple bipartiteness when $G$ is simple bipartite.
   - Since $\tilde{\mathbb{Q}} \subseteq \mathbb{R}$ and $x_0 \notin \{0, -1, -2\}$, $r := 1 + x_0 \in \mathbb{R} \setminus \{1, 0, -1\}$ is not a real root of unity, so $z_i(k) = r^k - 1$ ($1 \le k \le |V_i|+1$) are pairwise distinct. Tensor-product univariate interpolation over fixed finite extension $\tilde{\mathbb{Q}}$ takes $\prod_i (|V_i|+1) = O(|V|^c)$ oracle calls and $\mathrm{poly}(|V|)$ bit operations (also valid when $|V_i| = 0$).
2. **Main Theorem 1 (`L18–47`):** **SOUND.**
   - Mapping $u = (\xi - 1)/(\upsilon - 1) = \pm \beta$ ($u^2 = 1/2$) and $x_0 = \upsilon - 1 \notin \{0, -1, -2\}$ covers all $\upsilon \notin \{1, 0, -1\}$ on $\upsilon = 1 \pm \sqrt{2}(\xi - 1)$, specializing directly to $q_R(1 \pm \beta)$ ($\upsilon = 2$) and $q_N(1 \pm \sqrt{2})$ ($\xi = 2$).
   - Step 1: For loopless multigraph $H$, $G_H$ is simple bipartite with $\mathrm{rk}_{\mathbb{F}_2}(G_H[S \cup T]) = 2\,\mathrm{rk}_{\mathbb{F}_2}(B[S, T])$ (always even, removing the sign of $\pm \beta$), giving $F_H(z_C) = \sum_{T \subseteq E_H} z_C^{|T|} 2^{-\mathrm{rk}(B[:, T])}$. Rank-nullity over $\mathbb{F}_2$ yields $2^m F_H(z_C) = \sum_{\sigma \in \mathbb{F}_2^{V_H}} (1 + z_C)^{n - \mathrm{cut}_H(\sigma)}$, hence $[w^{n-c}](2^m F_H(w-1)) = N_c(H)$ in $\mathrm{poly}(m, n)$ bit time.
   - Step 2: Multigraph $H$ ($m = n_0 + 2$, $n = O(n_0^3)$, loopless) with $W = n_0 + 1$, $K = 2 W m_0 + n_0 + 1$: verified $\sigma_s = 0, \sigma_t = 0 \implies \mathrm{cut}_H(\sigma) \le n_0 + 2 W m_0 < K$; $\sigma_s = 0, \sigma_t = 1 \implies \mathrm{cut}_H(\sigma) = K + 2 W c_{\mathrm{cov}}(S) + |I|$, cleanly separating $c_{\mathrm{cov}}(S) = m_0$ (independent set $I = V_0 \setminus S$) from $c_{\mathrm{cov}}(S) \le m_0 - 1$ (including $m_0 = 0, n_0 = 0$). Mirror symmetry $\sigma \mapsto \mathbf{1} \oplus \sigma$ yields $i_k(H_0) = \frac{1}{2} N_{K + 2 W m_0 + k}(H)$.
3. **Main Theorem 2 (`L50–79`):** **SOUND.**
   - Mapping $u = -1$, $x_0 = 1 - \xi \notin \{0, -1\}$ covers all $\xi \notin \{1, 2\}$ on $\upsilon = 2 - \xi$.
   - Case 1 ($x_0 = -2$, i.e. $(\xi, \upsilon) = (3, -1)$): Independently re-derived Bläser–Hoffmann's $3$-cycle formula across all $8$ subsets of $\{1, 2, a\}$ for both $b \in \{0, 1\}$, confirming $P(G_3; u, x) = p_3(u, x)^{|V(G)|} P(G; u, q_3/p_3)$ with $p_3(-1, -2) = 9$, $q_3(-1, -2) = -10$, $X = -10/9 \notin \{0, -1, -2\}$.
   - Case 2 ($x_0 \notin \{0, -1, -2\}$, including $q_R(0)$): Schur-Complement Parity Lemma verified for all $(S, T)$ including $S = \emptyset$ and $T = \emptyset$; 3-group interpolation recovers $S_B(z_C)$ in $O(n_0^4)$ oracle calls; matrix $B(H_0)$ ($m = 1 + n_0 + 3 m_0$, $n = 1 + 2 n_0 + 3 m_0$, $k^* = 1 + n_0 + m_0$) forces $d_0 \in T$, one of $\{x_v, \bar{x}_v\}$ per $v$, one of $\{c_{e,00}, c_{e,01}, c_{e,10}\}$ per $e$, and $y = \mathbf{1}_{k^*}$, yielding $[z_C^{k^*}] S_B(z_C) = \#\mathrm{IS}(H_0)$ identically (including $m_0 = 0, n_0 = 0$).
4. **Section 4 Erratum (`L82–94`):** **SOUND.** All explicit counterexample values independently re-computed and confirmed exact.

---

## 3. Direct Verification & Independent Adversarial Tests

All commands executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`:
1. **`verify.py` direct execution:** `exit 0`, `8.29s` real (`4.98s` user, `0.51s` sys), `64,110,592` B (`~61.1 MiB`) max RSS; stdout: `AST_CLEAN`, `CLONING_AND_BIPARTITE_RANK_VERIFIED`, `THEOREM1_SQRT2_AND_QR_BETA_VERIFIED`, `THEOREM2_Y_EQ_2_MINUS_X_AND_QR0_VERIFIED`, `FOUR_CYCLE_ERRATUM_WITNESS_VERIFIED`, `PASS`.
2. **External AST & hygiene check:** `502` lines, `floats=[]`, `divs=[]`, `fdivs=[]`, `imports=[(4,'ast'),(5,'itertools'),(6,'os'),(7,'sympy')]`, `pycache=[]`.
3. **Independent from-scratch adversarial tests:**
   - Re-verified $P(C_4; u, x) = u^2 x^4 + 4 u^2 x^3 + 4 u^2 x^2 + 2 x^2 + 4x + 1$, $P((K_2)_4; 3, 5) = 623\,033\,416$ vs paper $589\,834\,256$ vs actual-numerator $842\,084\,416$ (`9480`), and $P((K_2)_4; u, -2) = P(K_2; u, -2) \neq P(K_2; u, -4)$ for $u \in \{-1, +\beta, -\beta\}$.
   - Verified Theorem 1 end-to-end via literal cloned $q$-evaluations at generic irrational point $(\xi, \upsilon) = (5, 1 + 4\sqrt{2})$ on $K_2$ (`F_{K_2}(z_C) = 1 + z_C/2` exact).
   - Verified Theorem 2 end-to-end via literal 3-group cloned $q$-evaluations at generic point $(\xi, \upsilon) = (-2, 4)$ on $B = [1, 0]$ (`S_B(z_C) = z_C + z_C^2` exact).

---

## 4. Non-Blocking Notes (`N1–N2`, zero impact on validity)

1. **`N1` (`PROOF.md L64`, tiny parenthetical algebra slip):** Under the congruence $E M E^T$ with $E = \begin{pmatrix} 1 & 0 & y^T \\ 0 & I & 0 \\ 0 & 0 & I \end{pmatrix}$, since the $(v_0, T)$ block of $M$ is $0$ (not $\mathbf{1}_S^T$), the $(v_0, v_0)$ entry maps to $1 + 2(0^T y) + y^T 0 y = 1$ (rather than $1 + 2(\mathbf{1}_S^T y) + y^T 0 y$). Both equal $1 \pmod 2$, so the lemma proof is completely unaffected.
2. **`N2` (`PROOF.md L92` / `TARGET.md L41`, optional follow-up observation):** While $4$-cycles (`prop:cycles`) fail for $P(\pm\beta, -2)$, Bläser–Hoffmann's exact $3$-cycle identity at $(u, x) = (\pm\beta, -1)$ gives $p_3(\pm\beta, -1) = 1/2 \neq 0$, $q_3(\pm\beta, -1) = -3/2$, $X = -3 \notin \{0, -1, -2\}$ (independently verified on $(K_2)_3$: $P((K_2)_3; \pm\beta, -1) = \frac{1}{4} P(K_2; \pm\beta, -3)$), which actually settles $(1 \mp \beta, 0) = P(\pm\beta, -1)$ on general graphs with self-loops (though not on simple bipartite graphs). Theorem 1's stated scope ($\upsilon \notin \{1, 0, -1\}$ on simple bipartite graphs) and `TARGET.md L41`'s conservative *"outside this settlement"* remain completely accurate.
