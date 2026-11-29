# Adversarial Audit Report (`audit-1`) — `hemaspaandra-cs0410021-reconstruction-complexity`

**Verdict (Pass 1):** **PASS** — Statement faithfulness against primary source `arXiv:cs/0410021v1`, Gate 2 novelty (`notes/novelty-gate2-watch-1.md` `#481`) plus independent 23-citer Semantic Scholar audit, every step and case of Theorems 1–2 and Corollary 3 in `PROOF.md` (including `check-1`'s Pass-2 Case 4a/4b/4c refinement), and exact-arithmetic verification (`verify.py` and `notes/indep_check_check-1.py`) all pass adversarial inspection with zero blocking defects.

---

## 1. Statement Faithfulness & Novelty Check — PASS

- **Primary source verification:** Read `tools/.arxiv_cache/pdf/cs_0410021v1.pdf` (all 27 pages; E. Hemaspaandra, L. A. Hemaspaandra, S. P. Radziszowski, R. Tripathi, *"Complexity Results in Graph Reconstruction"*, Oct 2004; *MFCS 2004*; *Discrete Applied Mathematics* 155(2):103–118, 2007).
  - `TARGET.md` L14 & L17–22 quote Definition 4.1(4) (p. 19) and Section 5 (p. 24) verbatim, including $\mathrm{UNIV\text{-}ERN} = \{\langle G, k \rangle \mid \mathrm{ern}_\forall(G) \le k\}$, the paper's $\mathrm{coNP}^{\mathrm{GI}}$ upper bound, and *"It would be interesting to obtain tight (or tighter) bounds on the complexity of these problems. For instance, is $\mathrm{EXIST\text{-}VRN}$ complete for $\Sigma_2^p$? Is $\mathrm{UNIV\text{-}ERN}$ $\mathrm{coNP}$-hard?"*
  - Section 2.2 (p. 6) citations `[AK02a]`, `[AK02b]`, `[GMW91, GS89, Sch87]` match verbatim.
- **Gate 2 novelty & independent citation audit:**
  - `notes/novelty-gate2-watch-1.md` (`#481`) is **PASS**.
  - Independently inspected all `23` Semantic Scholar citations of `10.1016/j.dam.2006.04.038` / `arXiv:cs/0410021`, including the 2006 RIT Master's projects (*Graph reconstruction numbers*, Baldwin / McMullen–Radziszowski computing small-$n$ reconstruction numbers via *nauty*/*Condor*), Hemaspaandra–Hemaspaandra–Spakowski–Watanabe (`1711.01250` / *CC* 2020 on `LWPP`/`LDP`), Kiyomi–Saitoh–Uehara (2009–2013), and 2023–2026 preprints (`2504.02353`, `2504.20978`, `2512.00416`, `2606.26244`). None tightens `UNIV-ERN` or settles its `coNP`-hardness.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`) — PASS

1. **Preliminaries & Boundary Cases (`PROOF.md` L5–7):**
   - For $m = |E(G)| \ge 1$ and $k \ge 1$, p. 19 of `cs/0410021v1` gives $\mathrm{ern}_\forall(G) < \infty \implies \mathrm{ern}_\forall(G) \le m$, so setting $k' := \min(k, m) \ge 1$ preserves $\mathrm{ern}_\forall(G) \le k \iff \mathrm{ern}_\forall(G) \le k'$. Trivial edge cases ($k \le 0$ or $m = 0$) are decided directly in deterministic polynomial time. Sound.
2. **Theorem 1 (`PROOF.md` L13–34 — $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ and $\mathrm{UNIV\text{-}ERN}_c \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$):**
   - Since $k' \ge 1$, any $H \not\cong G$ sharing a $k'$-submultiset $D \subseteq \mathrm{edge\text{-}deck}_1(G)$ shares at least one card $H - f_0 \cong G - e_0$, forcing $|V(H)| = n$, $|E(H)| = m$, and $H \cong H_{e_0, e'} := (G - e_0) + e'$ for some $(e_0, e') \in E(G) \times (\binom{V}{2} \setminus E(G - e_0))$ ($\le m \binom{n}{2} \le n^4$ candidates).
   - For each fixed $H = H_{e_0, e'} \not\cong G$, sharing a $k'$-submultiset of $1$-edge-cards is exact iff the bipartite isomorphism graph $B(G, H)$ on $E(G) \times E(H)$ has maximum matching size $\nu(B(G, H)) \ge k'$ (computable in $O(m^{5/2})$ deterministic time).
   - All $O(n^8)$ `GI` queries ($Q_{\mathrm{iso}}(e_0, e')$ and $Q_{\mathrm{card}}(e_0, e', e, f)$) are generated purely non-adaptively before any oracle call, placing $\mathrm{UNIV\text{-}ERN} \in \mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$.
   - Fixed-$c$ generalization (`UNIV-ERN_c`): $O(n^{4c})$ candidates $(G - S_0) + S'$ and $O(n^{8c})$ non-adaptive `GI` queries with $k' = \min(k, \binom{m}{c})$ works identically. Sound.
3. **Theorem 2 (`PROOF.md` L40–73 — $\mathrm{GI} \le_m^l \mathrm{UNIV\text{-}ERN}$, Pass-2 Verified):**
   - Edge-case outputs: $\langle K_2, 1 \rangle \in \mathrm{UNIV\text{-}ERN}$ ($\mathrm{ern}_\forall(K_2) = 1$ since $K_2$ is the unique $(2, 1)$-graph) and $\langle 2K_2, 1 \rangle \notin \mathrm{UNIV\text{-}ERN}$ ($\mathrm{edge\text{-}deck}_1(2K_2) = \mathrm{edge\text{-}deck}_1(P_3 \cup K_1)$, so $\mathrm{ern}_\forall(2K_2) = \infty > 1$).
   - Join $A = A_0 + K_3$, $B = B_0 + K_3$: logspace computable, $n = |V(A_0)| + 3 \ge 4$, $m_0 \ge 6$, connected, $\delta(A), \delta(B) \ge 3$, and $A \cong B \iff A_0 \cong B_0$ (deleting any $3$ universal vertices recovers $X_0$ up to isomorphism).
   - Gadget $G = G_M(A) \cup G_{M-1}(B)$ with $M = 2(m_0 + n) + 3 \ge 23$: logspace computable; $M$ copies of $C_A$ ($2$ isolated vertices, orders $(n+M, n+M)$), $M - 1$ copies of $C_B$ ($2$ isolated vertices, orders $(n+M+1, n+M-1)$), and $2(m_0 + n)$ non-pendant cards (each staying connected on $(A+u_A)-e$ and $(B+u_B)-e$ since $\delta \ge 3$ and $u_A, u_B$ are universal, hence having **exactly $1$** isolated vertex and all $V(A) \cup V(B)$ vertices of degree $\ge 3$).
   - **($A \not\cong B \implies \mathrm{ern}_\forall(G) > M$):** $H = G_{M-1}(A) \cup G_M(B) \not\cong G$ (unique order-$(n+M+1)$ component forces $G_M(B) \cong G_M(A)$, unique degree-$(n+M)$ vertex $u_B \mapsto u_A$ and unique degree-$1$ pendants force $B \cong A$) shares $M$ copies of $C_A$ with $G$. Sound.
   - **($A \cong B \implies \mathrm{ern}_\forall(G) \le M$):** Verified complete partition of all candidate edges $e'$ added to $C \in \{C_A, C_B\}$ across $\{z_1, z_2\} \sqcup P \sqcup \{u_A, u_B\} \sqcup (V(A) \cup V(B))$:
     - **Case 1 ($e'$ from $z_1$ to $u_A$ or $u_B$):** only non-isomorphic case is $C_B + \{u_A, z_1\} = G_{M+1}(A) \cup G_{M-2}(B)$, whose $M+1$ pendant cards on $u_A$ match at most the $M - 1$ copies of $C_B$ in $G$ (since $C_B$ is non-isomorphic to $C_A$ and all non-pendant cards) while all other cards retain a component of order $n + M + 2$ (impossible in $G$). Sound.
     - **Case 2 ($e' = \{z_1, z_2\}$):** every card except $H' - e'$ retains a $K_2$ component ($\le 1 < M$ shared). Sound.
     - **Case 3 ($e'$ from $z_1$ to $p \in P$ or $v \in V(A) \cup V(B)$):** every card except $H' - e'$ either has a $K_2$ component (deleting $\{u_X, p\}$) or has $z_1$ of degree $1$ adjacent to a vertex of degree $\le \max(2, n+1) < 2m_0 + 3n + 1 = n + M - 2$ ($\le 1 < M$ shared). Sound.
     - **Case 4 ($e'$ avoids $z_1, z_2$):** every card of $H'$ has $\ge 2$ isolated vertices (matching no non-pendant card of $G$), and neither $C_A$ nor $C_B$ has any degree-$2$ vertex:
       - **4a ($e' \subseteq S_{\mathrm{core}}$):** deleting any pendant edge creates a $3$rd isolated vertex, leaving at most $2(m_0 + n) + 1 < M$ non-pendant edges. Sound.
       - **4b ($e' = \{p_1, v\}$, $v \in S_{\mathrm{core}} \setminus \{u_X\}$):** $\deg_{H'}(p_1) = 2$ persists under deleting any $f \notin \{\{u_X, p_1\}, e'\}$, leaving $\le 2 < M$ cards. Sound.
       - **4c ($e' = \{p_1, p_2\}$):** $\deg_{H'}(p_1) = \deg_{H'}(p_2) = 2$, and any $f \neq e'$ misses at least one of $p_1, p_2$, leaving $\le 1 < M$ card. Sound.
4. **Corollary 3 (`PROOF.md` L79–81 — $\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$):**
   - $\mathrm{GI} \in \mathrm{SPP}$ (`[AK02b]`) and $\mathrm{P}^{\mathrm{SPP}} = \mathrm{SPP}$ (FFK 1994) yield $\mathrm{UNIV\text{-}ERN} \in \mathrm{SPP}$ (low for $\mathrm{PP}$).
   - Non-adaptive $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}}$ with $\mathrm{GI} \in \mathrm{NP} \cap \mathrm{coAM}$ puts $\mathrm{UNIV\text{-}ERN} \in \mathrm{AM} \cap \mathrm{coAM}$ (single-round parallel amplification with error $\le \frac{1}{3r}$ per fixed query, union bound over the $\le r$ queries in $\mathrm{GI}$), which is low for $\mathrm{ZPP}^{\mathrm{NP}}$ (`[AK02a]`, STACS 2000 / *JCSS* 2002) and $\Sigma_2^p$ (and also directly via $\mathrm{UNIV\text{-}ERN} \le_T^p \mathrm{GI}$).
   - Hence $\mathrm{coNP}$-hardness would force $\mathrm{coNP} \subseteq \mathrm{SPP}$ and $\mathrm{coNP} \subseteq \mathrm{AM} \cap \mathrm{coAM} \implies \mathrm{PH} = \Sigma_2^p = \Pi_2^p$ (BHZ 1987). Sound.

---

## 3. Mechanical Verification Audit — PASS

- **AST check on `verify.py`:** `floats: []`, `true_divs: []` (exact integer/combinatorial checks).
- **Direct execution:**
  - `.venv/bin/python targets/hemaspaandra-cs0410021-reconstruction-complexity/verify.py` -> exited `0`, printed `Suite 1 PASS` (all $10$ graphs on $n=4$ and $33$ graphs on $n=5$), `Suite 2 PASS` (including $A=B=K_4$ $M=23$ and explicit Case 4b/4c bounds $\le 2, \le 1$), `Suite 3 PASS` (all $9$ graphs on $n=4, c=2$), `PASS`.
  - `.venv/bin/python -u targets/hemaspaandra-cs0410021-reconstruction-complexity/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.

---

## 4. Honest Scope Caveats (For Reporting)

- Completely settles the tight complexity of `UNIV-ERN` ($\equiv_T^p \mathrm{GI}$, in $\mathrm{P}_{\mathrm{tt}}^{\mathrm{GI}} \subseteq \mathrm{SPP} \cap \mathrm{AM} \cap \mathrm{coAM}$) and answers *"Is $\mathrm{UNIV\text{-}ERN}$ $\mathrm{coNP}$-hard?"* negatively under standard complexity assumptions ($\mathrm{PH} \neq \Sigma_2^p$ / $\mathrm{coNP} \not\subseteq \mathrm{SPP}$).
- The remaining §5 problems (`EXIST-VRN`, `UNIV-VRN`, `EXIST-ERN`, and $k\text{-LVD}_c$ for $k > 2$), as well as strengthening $\equiv_T^p$ to $\equiv_m^p$ / $\equiv_{\mathrm{iso}}^p$ for `UNIV-ERN`, remain open.

**Handoff:** Ready for Gate 3 novelty (`<1h`) before coordinator approval.
