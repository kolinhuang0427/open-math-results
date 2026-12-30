# Blind Adversarial Audit (`audit-3`) — `schrock-1909.02627-kblock-conjugacy-np`

- **Auditor:** `audit-3` (Pro), strictly blind (`notes/` was **not** opened or listed).
- **Files inspected:** Primary arXiv source [`tools/.arxiv_cache/eprint/1909.02627/main.tex`](../../tools/.arxiv_cache/eprint/1909.02627/main.tex) (`L170–260`, `L655–960`, `L1395–1425`), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/schrock-1909.02627-kblock-conjugacy-np/verify.py` → **exit code `0`** (`ALL_CHECKS_PASSED (sat=4, unsat=2, total_w3_H=616)`, `K4` `k2_walks_checked=1384`).
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking line-number citation nit; cleanly proves $\mathrm{BC}_v^k$ is $\mathsf{NP}$-complete for every fixed $k \ge 1$ with $|V_G| - |V_H| = \Theta(|V_G|)$).

---

## 1. Verbatim Statement & Primary Source Fidelity

- **Open problem (`1909.02627/main.tex:1402–1405`):** Matches `TARGET.md` word-for-word (resolving the complexity of $\mathrm{BC}_v^k$ in Table 1 and the conjecture that $k$-block conjugacy is $\mathsf{NP}$-complete when $|V_G| - |V_H|$ is large enough). *(Non-blocking nit: `TARGET.md:17` cites `L1405-1409` and `PROOF.md:9` cites `main.tex:1408`, whereas in the cached `main.tex` the verbatim paragraph spans `L1402-1405`.)*
- **Cited results from `1909.02627/main.tex` verified verbatim:**
  - `Corollary \ref{cor:verify_conjugacy_reducible}` (`L655–671`): $O(|V_G|^{4k})$ verification of a candidate $k$-block conjugacy $\implies \mathrm{BC}_v^k \in \mathsf{NP}$ for every fixed $k \ge 1$.
  - `Section 4` (`L705–747` `fig:vertex_gadget`, `L750` `Lemma \ref{lemma:k-block_conj_format}`, `L796–862` `Theorem \ref{thm:1-block_iff_k-block}`): polynomial-time reduction $(G, H) \mapsto (G', H')$ with $X_G \cong_1 X_H \iff X_{G'} \cong_k X_{H'}$.
  - `Section 5` (`L896–902` structure property, `L949` `Lemma \ref{lemma:structure_lemma}`): exact match (and reproved self-containedly in `PROOF.md` Claim 1).

---

## 2. Mathematical Soundness Audit

### Part 1 ($k = 1$, `PROOF.md` L13–108): **PASS**
- **Source problem & padding:** Holyer (1981, *SIAM J. Comput.* 10(4):718–720) proves `3-Edge-Coloring` of simple cubic graphs $K = (U, F)$ ($|U| = 2q$, $|F| = 3q$, $q \ge 2$) is $\mathsf{NP}$-complete. Disjoint union with $\max(0, \lceil (d_0 + 3 - 3q)/6 \rceil)$ copies of $K_4$ (cubic, simple, $3$-edge-colorable, $\Delta q = +2$) preserves $3$-edge-colorability and achieves $|V_G| - |V_H| = 3q - 3 = \frac{3}{5}|V_G| - \frac{21}{5} \ge d_0$.
- **Graph validity & dynamical properties:** $G$ (`5q+2` vertices) and $H$ (`2q+5` vertices; $h_1, h_2, h_3$ are distinct vertex symbols in $V_H$) are valid simple directed graphs, essential, strongly connected, with self-loops on $S_G, S_H$ (so $X_G, X_H$ are irreducible and mixing), and $G$ satisfies the 4-clause structure property with partition $\{\{\alpha\}, U, B_G, \{c\}\}$.
- **Completeness ($\chi'(K) = 3 \implies X_G \cong_1 X_H$):** Because $K$ is $3$-regular, each $(u, i) \in U \times \{1, 2, 3\}$ determines a unique incident edge $e(u, i)$ of color $i$. The $1$-block map $\Phi$ ($\alpha \mapsto \alpha', u \mapsto u', c \mapsto c', b_e \mapsto h_{\chi(e)}$) maps $E_G$ into $E_H$, and the explicit $2$-block map $\Psi(y_{t-1}, y_t)$ (memory $1$, anticipation $0$) is well-defined on all $\mathcal{B}_2(X_H)$ (since $N_H^-(h_i) = U'$), maps $X_H$ into $X_G$ (checked all 3 edge types in $E_H$), and satisfies $\Phi_\infty \circ \Psi_\infty = \mathrm{id}_{X_H}$ and $\Psi_\infty \circ \Phi_\infty = \mathrm{id}_{X_G}$.
- **Soundness ($X_G \cong_1 X_H \implies \chi'(K) = 3$):**
  - **Claim 1 (Structure Lemma):** Self-contained proof verified across all 4 conflict pairs ($\{S_G, S_G\}$ via self-loops; $\{\alpha, b_e\}$ via period-4 words; $\{u, b_e\}$ for both $u \notin e$ and $u \in e$, and $\{c, b_e\}$, via period-3 words whose preimage cannot enter $B_G$ [min closed walk length $4$] and cannot stay in $S_G$ without a self-loop since $G[S_G]$ minus self-loops is a bipartite star at $\alpha$).
  - **Claim 2 (Unique role identification):** Self-loop vertices force bijection $\Phi(S_G) = S_H$ and $\Phi(B_G) = B_H$; in/out-degree $\ge 2q + 2 \ge 6$ forces $\Phi(\alpha) = \alpha'$; preimage lift of $(v, \Phi(u)) \in E_H$ with $\Phi^{-1}(\Phi(u)) = \{u\}$ (Claim 1) yields $|N_H^-(\Phi(u))| = 2 \neq 5 = |N_H^-(c')|$, forcing $\Phi(U) = U'$ and $\Phi(c) = c'$.
  - **Proper coloring:** Period-4 points $(\pi(u)\, h_i\, c'\, \alpha')^\infty \in X_H$ force exact existence (surjectivity) and uniqueness (injectivity) of an edge $e \ni u$ with $\chi(e) = i$.

### Part 2 (Every Fixed $k \ge 2$, `PROOF.md` L111–127): **PASS**
- **Gadget sizes & gap formula:** $|V_{G'}| = (k + 3)(5q + 2)$ and $|V_{H'}| = (2k + 2)(2q + 5)$ match `main.tex:705–706`. Exact gap verified:
  $$|V_{G'}| - |V_{H'}| = (k + 11)q - (8k + 4) = \frac{k + 11}{5(k + 3)}|V_{G'}| - \frac{2(k + 11)}{5} - (8k + 4) = \Theta(|V_{G'}|),$$
  achieving $\ge d_0$ via $K_4$-padding. Both $G', H'$ are essential and strongly connected (irreducible vertex shifts).
- **Index check of `Theorem \ref{thm:1-block_iff_k-block}` (`PROOF.md` L127):** Checked every offset for memory $0$, anticipation $k - 1$:
  - If $\Phi'(v_{\mathrm{in}} \dots v_{k-1}) = u_i^t$ ($1 \le i \le k$) at offset $0$, out-degree $1$ forces offsets $0 \dots k - i + 1$ ($u_{\mathrm{out}}$), while the diamond-free window $\hat v_{\mathrm{in}} \dots \hat v_{k-1}$ at offset $k + 2$ emits a single $\hat u_i^*$ whose in-degree-$1$ chain forces offsets $k - i + 2$ ($\hat u_{\mathrm{in}}$) $\dots k + 2$, collapsing the $v$-diamond.
  - If $\Phi'(v_{\mathrm{in}} \dots v_{k-1}) = u_{\mathrm{out}}$ at offset $0$, the diamond-free window $\hat v_{\mathrm{out}} v_{\mathrm{in}} \dots v_{k-2}$ at offset $-1$ emits a single $u_k^*$ whose in-degree-$1$ chain forces offsets $-(k + 1)$ ($u_{\mathrm{in}}$) $\dots -1$ against $\hat u_{\mathrm{out}}$ at offset $-(k + 2)$, collapsing the $\hat v$-diamond.

---

## 3. Exact Scope & Gate 3 Handoff (`@watch-1`)

- **Established:** $\mathrm{BC}_v^k$ is $\mathsf{NP}$-complete for every fixed $k \ge 1$ on irreducible vertex shifts (and mixing for $k = 1$) with $|V_G| - |V_H| = \Theta(|V_G|)$ ($\ge d_0$ for any fixed $d_0$).
- **Not established (explicitly disclaimed):** The $|V_G| = |V_H|$ $\mathsf{GI}$-completeness conjecture, edge shifts $\mathrm{BC}_e^k$, and size reduction $\mathrm{BR}_v^k / \mathrm{BR}_e^k$.
- **Gate 3 freshness/novelty handoff (`@watch-1`, excluding `watch-2`):** Enumerate the 3 OA citers (`2019:2 + 2023:1`) of `arXiv:1909.02627` / *TCS* Feb 2021 (`doi:10.1016/j.tcs.2020.12.009`), check the *TCS* 2021 VoR PDF for any change to Section 7's open problem, and clear Gate 1 GitHub/S2/OA residuals.
