# Independent Adversarial Gate 3 Audit — `mouawad-1402.4926-vcr-cactus-graphs`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/mouawad-1402.4926-vcr-cactus-graphs/`
- **Primary Source Checked:** Amer E. Mouawad, Naomi Nishimura, Venkatesh Raman, and Sebastian Siebertz, *"Vertex Cover Reconfiguration and Beyond"*, `arXiv:1402.4926` (`tools/.arxiv_cache/eprint/1402.4926/vcrecon_full3.tex`, `L175–255`, `L805–1105`, `L1685–1724`) / *ISAAC 2014* LNCS 8892:452–463 (`DOI:10.1007/978-3-319-13075-0_36`) / *Algorithms* 11(2):20 (2018, `DOI:10.3390/a11020020`).
- **Verdict:** **PASS** (Zero mathematical defects across all definitions, lemmas, theorems, DP transitions, complexity bounds, boundary regimes, and exact verification suites; 2 minor non-blocking expositional/citation polish nits noted below for pre-publication cleanup).

---

## 1. Primary-Source & Prior-Art Audit (PASS, with 1 Minor Non-Blocking Citation Nit)

1. **Verbatim Open-Problem Fidelity (`vcrecon_full3.tex`):**
   - `PROOF.md` `L8` and `TARGET.md` `L14` match `vcrecon_full3.tex` `L1709–1710` verbatim.
   - `PROOF.md` `L12` and `TARGET.md` `L17` match `vcrecon_full3.tex` `L1086–1089` verbatim (immediately after `Theorem theorem-cactus`, `L1069–1083`).
   - Formal definitions of cactus graph (`L815`) and `VCR` instance $(G, S, T, k, \ell)$ (`L233–240`) match `vcrecon_full3.tex` exactly.
   - **Minor non-blocking section-number nit (`PROOF.md` `L6, L10, L22`, `TARGET.md` `L3, L12, L16`):** In `vcrecon_full3.tex`, `\section` numbering places `L1086–1089` in **Section 5** (`\section{Polynomial-Time Algorithms}` `L607`, `\subsection{Cactus Graphs}` `L814`) and `L1709–1710` in **Section 7** (`\section{Conclusions}` `L1700`), rather than "Section 3" and "Section 5". (The verbatim text and line numbers `L1086–1089` and `L1709–1710` are exact.)
2. **Prior-Art Check (`2014–Nov 2026`):**
   - Confirmed via `notes/scout-8-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `vcrecon_full3.tex` (`L184–191`, retraction of the ISAAC 2014 unrestricted cactus claim), and independent web search that unrestricted length-bounded `VCR` (`|S|, |T| <= k`) on cactus graphs remained genuinely open through Nov 2026 (including `arXiv:2611.20205v1` co-authored by Mouawad confirming treewidth $\le 2$ open, and explicit disambiguation of `ItoNZ16` even-hole-free / `(1,2)`-overshoot and `Hoang–Uehara` Token Sliding).

---

## 2. Line-by-Line Mathematical Audit (ALL AIRTIGHT — ZERO MATHEMATICAL DEFECTS)

1. **Complement Formulation & Boundary Regimes (`PROOF.md` §2, `L30–49`):**
   - Threshold $s = n - k + 1$ stratifies $\mathcal{R}_k(G)$ cleanly into Level $k$ ($|I| = s - 1$), Level $k - 1$ ($|I| = s$), and Highway $\mathrm{HW}$ ($|I| \ge s + 1$).
   - Checked all extreme boundary cases: $k = 0$ ($s = n + 1$, only $S = T = \emptyset$ on edgeless cactus), $k = n$ ($s = 1$), $k = n + 1$ ($s = 0$, $I = \emptyset \implies \mathrm{ZeroExit}(\emptyset) = \{\{z^*\}\}$, exact!), and $k \ge n + 2$ ($s \le -1$, all independent sets in $\mathrm{HW}$).
   - Checked disconnected-cactus remark (`L26`): Proposition 1 (`vcrecon_full3.tex` `L950`), Lemmas 1–5, and Theorem 2 never use connectivity of $G$, and the block-cut tree DPs extend cleanly in $O(n)$ time by merging component roots with $\sum_i \mathrm{hz}_{r_i} = 1$ and $\mathrm{st}_{r_i} \in \{0, 1\}$.
   - **Minor non-blocking expositional nit (`PROOF.md` `L48`, parenthetical recap of cited Proposition 1):** `L48` writes *"where each cycle contributes at most $1$ to a maximum matching"* — this inverts `obs-cycle-matching` (`vcrecon_full3.tex` `L825`), which is $|\mathcal{C}(H)| \le |\mathcal{M}(H)|$ (a maximum matching can contain an edge from each cycle; or directly $|\mathcal{C}(H)| \le \sum_{i \ge 3} \lfloor i/2 \rfloor |S^i|$ as in `vcrecon_full3.tex` `L1032`). Does not affect Proposition 1 itself (cited from Mouawad et al. `Theorem theorem-cactus`).
2. **Peeling Witnesses & Confluent Direct Slides (`PROOF.md` §3, `L52–87`):**
   - **Definition 1 & Lemma 1:** Exact equivalence between $w \in \mathrm{ZeroExit}(I)$ (peeling witness $(A_X, B_X, M, z^*)$ with no $M$-alternating cycle) and zero-detour token-sliding walk of length $2m + 1 = |I \triangle w|$. Verified both directions of $D(M)$ acyclicity $\iff$ no $M$-alternating cycle (noting $z^*$ is unmatched and $G[A_X \cup B_X]$ is strictly bipartite) and $O(|V| + |E|)$ Kahn topological sort runtime (since $|E(D(M))| \le |E(G)|$).
   - **Lemma 2:** Greedy $\deg_H(b) = 1$ peeling confluence is 100% sound (every $b$ with $\deg_H(b) = 1$ forces $ab \in M$ as a source of $D(M)$, so deleting $\{a, b\}$ preserves acyclicity).
3. **Zero-Detour Highway Decomposition (`PROOF.md` §4, `L90–223`):**
   - **Lemma 3 (Detour Elimination for Exits to $\mathrm{HW}$):** Audited induction on $r$ across Base case ($r = 0$), trivial backtrack ($v_1 = u_1$), Case 0 ($u_1 v_1 \notin E(G)$), and Cases 1–4 ($u_1 v_1 \in E(G)$), including Subcases 3a ($u_1 = b_p$), 3b ($u_1 \neq b_p$, verified even when $u_1 = z^*$), 4a, and **Subcase 4b (Cactus Odd-Cycle Swap)**. Verified that $C = (u_1, b_{i_0}, a_{i_0}, \dots, b_p, v_1, u_1)$ is a simple odd cycle of length $2t + 3$ (including $t = 0$ triangle), that $M \triangle M' = E(C) \setminus \{u_1 v_1\}$, and that in a cactus graph every even simple cycle $Y$ in bipartite $G[A'_1 \cup B'_1]$ satisfies $E(Y) \cap E(C) = \emptyset$, hence misses $u_1$'s unique $M'$-edge $u_1 b_{i_0}$, forcing $u_1 \notin V(Y)$ and yielding an $M$-alternating cycle in $G[A_1 \cup B_1]$, contradiction.
   - **Lemma 4 (Walks Staying in $\{k-1, k\}$):** Audited Branch A and Branch B (including Subcases 3b & 4a downward-closed order ideal $P_\le \cup \{(v_1, b_p)\}$ giving exact intermediate state $w_1 \setminus \{u_1\}$ and reversed walk of length $2(m - |P_\le| - 1) + 1$, and Subcase 4b Cactus Odd-Cycle Swap).
   - **Theorem 2 & Corollary 1:** Audited all 5 distance cases (including $\operatorname{dist} \in \{1, 2\}$ and isolated maximal-IS edge cases in (5)) and trapped-component rigidity (Corollary 1).
4. **Block-Cut Tree DPs & $O(n^3)$ Algorithm (`PROOF.md` §5, `L226–294`):**
   - **Lemma 5:** Exact block-local characterization of no $M$-alternating cycle on cactus graphs.
   - **Query B (`6` cut-vertex states, `72`/`54` linear cycle states) & Query C (`36` cut-vertex states):** Audited vertex-additive XOR cost decomposition, `EdgeOK`, initialization, bridge merging, cycle merging across $e_0$, $e_1 \dots e_{L-2}$, and closing edge $e_{L-1}$ (checked $L = 3$, even $L \ge 4$, `cm` parity bits `& 1` / `& 2`, `st_0 = 0` shortcut, single-match enforcement via `2 -> 1`, single-$z^*$ enforcement via `hz_r = 1` with $I(v) = 0$, and root extraction $\mathrm{st}_r \in \{0, 1\}$). Note at `L268`: `cm_init = 0` when $I$ does not strictly alternate around an even cycle $C$ is 100% valid because if $V(C) \subseteq A_X \cup B_X$, then $I$ independent AND $B_X$ independent (Condition 1) force strict alternation of $I$ around $C$.
   - **Runtime & Sequence Recovery (§5.4):** Verified $O(n)$ for $|S|, |T| \le k - 1$ ($O(n^2)$ with Proposition 1 highway sequence recovery), $O(n^2)$ for one size-$k$ endpoint, and $O(n^3)$ for $|S| = |T| = k$.

---

## 3. Direct & Independent Computational Verification Receipts (ALL PASS)

1. **Direct execution of `verify.py` (`1,546` lines):**
   - `.venv/bin/python -u targets/mouawad-1402.4926-vcr-cactus-graphs/verify.py` exited `0`, printed `PASS` across Suites 1–5 (`14` named benchmarks + `40` exhaustive `(cactus, k)` instances [`14,698` pairs] + `240` random `(cactus, k)` instances across all 9 slack regimes [`13,879` pairs] = `28,577` exact BFS matches, `7,084` full reconstructed sequences step-verified, `3,493` strict detours, Suite 3 Odd-Cycle Swap witnesses, Suite 4 large cacti up to `n = 50` and `C_4 + P_{25}` `dist = 56, extra = 54`).
   - External AST audit: `lines=1546, floats=[], truedivs=[], float_calls=[], rands=[], imports=['ast', 'collections']`.
2. **Direct execution of `notes/indep_check_check-1.py` (`813` lines):**
   - `.venv/bin/python -u targets/mouawad-1402.4926-vcr-cactus-graphs/notes/indep_check_check-1.py` exited `0`, printed `[indep] ALL CHECKS PASSED` (`2,050` pairs across `10` bouquet/boundary cacti incl. `k = 0` and `k = n + 1`, plus Subcase 4b odd-cycle swap + attached $C_4$ non-alternation witness).
   - External AST audit: `lines=813, floats=[], truedivs=[], float_calls=[], rands=[]`.
3. **Independent Adversarial Stress Test (`audit-1`, exit `0`):**
   - Tested 6 additional adversarial multi-cycle cacti (`C6_nonalt_leaves` testing non-alternating $C_6$ `cm_init = 0`, `C8_bridge_leaf`, `C4_flower3` 3-cycle bouquet `n = 10`, `C4_C6_bouquet`, `C4_C4_C3_bouquet`, `C5_C5_bridge_C4` `n = 11`) plus exhaustive $k \in [\tau, n+2]$ boundary tests on `K_1, K_2, C_4, C_5 + leaf` (`k = 0, n, n + 1, n + 2`): **`9,178` pairs matched exact BFS, `1,218` strict detours, `2,939` full sequences independently step-verified, `0` failures!**

**Final Gate 3 Verdict: PASS — Ready for Publication.**
