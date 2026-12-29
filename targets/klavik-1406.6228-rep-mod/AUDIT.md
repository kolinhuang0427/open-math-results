# Independent Pro Audit (R2) — `klavik-1406.6228-rep-mod`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R2)** — **0 blocking defects, 0 open nits** (R1 `B1` and `N1`–`N6` all cleanly closed with zero new defects).
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/klavik-1406.6228-rep-mod/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS`)
- **R2 Audited Artifacts & SHA-256 Digests:**
  - `targets/klavik-1406.6228-rep-mod/TARGET.md`: `d9e871fffe4563bd755193a2831d2227866742a5fba2d818015e1206808ee296` (`d9e871ff`, 69 lines, 7,677 bytes, trailing NL)
  - `targets/klavik-1406.6228-rep-mod/PROOF.md`: `e3562d4e9af48267f0fa296aeb1133bc32251dfe71806ed1c0ec7570683733ce` (`e3562d4e`, 142 lines, 23,851 bytes, trailing NL)
  - `targets/klavik-1406.6228-rep-mod/verify.py`: `86ccc0c336c15fcb7e02bb25ee8cfc47800acabebab114c995b6db3dd7c6a9cf` (`86ccc0c3`, 757 lines, 29,223 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1406.6228.src` (`arXiv:1406.6228v3`): `fab587935e6b71ed88a960cc3b4c7d6286a0ead6df4cc3d0fc0d6144177fe53b` (`fab58793`, 184,784 bytes)
  - *(Prior R1 digests: `TARGET=7bb54107`, `PROOF=c5cc0992`, `verify=045f7124`, `AUDIT_R1=2656ae49`.)*

---

## 1. R2 Delta Re-Audit — Closure of All R1 Findings

| ID | R1 Finding | R2 Resolution Checked | Status |
|---|---|---|---|
| **`B1`** | `PROOF.md:L98,L125` required $D \cap P = F$ and instantiated $D = F$ for Problem 1 (giving $H_1(S) - F$ instead of $H_1(S)$). | `PROOF.md:L98` now assumes $D \cap P \subseteq F$ and states `(In particular, taking $D = \emptyset$ gives extendibility to $H_T(S)$.)`; `PROOF.md:L125` now invokes Lemma 2 with $T = 1$ and $D = \emptyset$. Part 2 (`L127–129`) uses $D = F$ ($\Rightarrow$) and $F = D \cap P$ ($\Leftarrow$), both satisfying $D \cap P \subseteq F$. | **CLOSED** |
| **`N1`** | `PROOF.md:L127` understated Problem 2 size as $O((n+m)^2)$ (ignoring $|E| = \Theta((n+m)^3)$). | `PROOF.md:L127` now states `($|V| = O((n + m)^2)$, $|E| = O((n + m)^3)$)`. | **CLOSED** |
| **`N2`** | `PROOF.md:L12` MPQ-tree wording was ambiguous and lacked justification in Section 3. | `PROOF.md:L12,L96` and `TARGET.md:L41` now accurately state that $H_T(S)$ is trivially perfect ($\{P_4, C_4\}$-free) with maximal cliques $C_i = U \cup W_{s_i} \cup \{p_i\}$ and a Q-node-free MPQ-tree of depth $\le 2$ (root P-node with section $U$ over leaf children for single-occurrence symbols and degree-$2$ P-node children with sections $W_\sigma$ for two-occurrence symbols when $n \ge 2$, or a single P-node over $2$ leaves when $n = 1$). | **CLOSED** |
| **`N3`** | `TARGET.md:L35` and `PROOF.md:L41` misattributed open-interval graph representations / extendibility to `introduction.tex:188` and Section 1 of `arXiv:1406.6228v3`. | `TARGET.md:L35` now clarifies that `introduction.tex:188` refers to the open intervals used for the maximal-clique interval order in Sections 4–8. `PROOF.md:L41` replaces the inaccurate citation with a complete, self-contained $\mathsf{NP}$-membership proof for open intervals via even elementary regions $\rho(m)$ and $\mathcal{R}(v) := (x_{a_v} - \varepsilon, x_{b_v} + \varepsilon)$ (verified step-by-step below). | **CLOSED** |
| **`N4`** | `PROOF.md:L100` cited `definition_of_obstructions.tex:45–53` (figure caption) instead of prose definition. | `PROOF.md:L100` now cites `definition_of_obstructions.tex:63–70`. | **CLOSED** |
| **`N5`** | Minor wording slips at `PROOF.md:L35` ($t = 0$ case) and `PROOF.md:L76` ("interleave"). | `PROOF.md:L35` now includes `or set $x_m = m$ when $t = 0$`; `PROOF.md:L76` now states `interleave or nest`. | **CLOSED** |
| **`N6`** | `verify.py:L705` comment listed `K2, P3, K3, C4, C5` while testing `K1, K2, P3, K3, C4`. | `verify.py:L705` comment now matches `K1, K2, P3, K3, C4`. | **CLOSED** |

### Verification of Newly Added R2 Text (Zero New Defects)

- **Open-interval $\mathsf{NP}$-membership remark (`PROOF.md:L41`):**
  - *Soundness:* Since every $\rho(m)$ is even, $\{x_1, \dots, x_r\} \cap \{e_0, \dots, e_{t-1}\} = \emptyset$. Choosing $0 < \varepsilon < \frac{1}{2}\min\{|y - z| : y \neq z \in \{x_1, \dots, x_r\} \cup \{e_0, \dots, e_{t-1}\}\}$ (or any $\varepsilon > 0$ when $r = 1, t = 0$), two un-drawn open intervals $(x_{a_u}-\varepsilon, x_{b_u}+\varepsilon)$ and $(x_{a_v}-\varepsilon, x_{b_v}+\varepsilon)$ intersect iff $[a_u, b_u] \cap [a_v, b_v] \neq \emptyset$. For $u \in K$ with $\mathcal{R}'(u) = (\ell_u, r_u)$ and $v \notin K$, since $\ell_u \neq x_{b_v}$ and $r_u \neq x_{a_v}$, the choice of $\varepsilon$ gives $\ell_u < x_{b_v} + \varepsilon \iff \ell_u < x_{b_v}$ and $x_{a_v} - \varepsilon < r_u \iff x_{a_v} < r_u$; combined with $u \in C_{m_0}$ (so $x_{m_0} \in (\ell_u, r_u)$) and Condition 4, $\ell_u < x_{b_v}$ and $x_{a_v} < r_u$ holds iff $u \in C_m$ for some $m \in [a_v, b_v]$. Completely sound.
  - *Completeness:* By Helly's theorem on $\mathbb{R}$, each maximal clique's intersection $J_m = \bigcap_{v \in C_m} \mathcal{R}(v)$ is a nonempty open interval; the $J_m$ are pairwise disjoint and ordered left-to-right, and each $J_m \setminus \{e_0, \dots, e_{t-1}\}$ is nonempty, yielding $x_1 < \dots < x_r$ in even elementary regions $R_{\rho(m)}$ satisfying all conditions. Completely sound.
- **MPQ-tree / trivial perfection addition (`PROOF.md:L12,L96`):** Verified for all $T \ge 1$ and $S = S(G)$ (every $\sigma \in \Sigma$ occurs $1$ or $2$ times, so maximal cliques are $C_i = U \cup W_{s_i} \cup \{p_i\}$; $H_T(S)$ is $\{P_4, C_4\}$-free; depth $\le 2$, Q-node-free).

---

## 2. Primary-Source Statement Fidelity & Mathematical Summary

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/1406.6228.src` (`arXiv:1406.6228v3`):
- **Primary statement:** `obstructions_for_extension.tex:195–204` confirms `conclusions.tex` is Section 10; `conclusions.tex:68–93` matches `TARGET.md` verbatim for both `prob:representation_modification` (`L70–73`) and `prob:graph_modification` (`L83–86`), including the source's `"extendible \calR'"` phrasing, the MPQ-tree hitting-set remark (`L75–81`), and the interval-graph / pre-drawn-vertex-removal rules (`L88–93`). `introduction.tex:12–14, 61–66` matches the definitions of interval graphs and partial representations.
- **Section 1 ($\mathsf{NP}$-membership, `PROOF.md:L21–41`):** Airtight self-contained discrete elementary-region certificate for closed intervals (handling degenerate pre-drawn intervals, shared endpoints, non-maximal cliques, and $K = \emptyset$) plus airtight self-contained even-region certificate for open intervals.
- **Section 2 (Lemma 1: Independent Set $\le_p$ 2-occurrence LRS, `PROOF.md:L45–87`):** Airtight proof of $\operatorname{LRS}(S(G)) = 3n + m - 2 + \alpha(G)$ ($N = 4n + 2m - 2$, $|\Sigma| = 3n + m - 2$, $\ell = n + m - k \ge 0$), including edge cases $n = 1$ ($K_1$) and $m = 0$.
- **Section 3 (Lemma 2 + Reductions for Problems 1 & 2, `PROOF.md:L90–132`):** Airtight exact equivalence for $D \cap P \subseteq F$, $W_\sigma \setminus D \neq \emptyset$, $U \setminus D \neq \emptyset$ with strictly distinct rational endpoints, non-degenerate intervals, and strictly positive gaps/overlaps (valid for both closed and open intervals); clean polynomial-time reductions $(H_1(S), \mathcal{R}', \ell)$ ($D = \emptyset$, size $O(n+m)$) and $(H_{\ell+1}(S), \mathcal{R}', \ell)$ ($|V| = O((n+m)^2)$, $|E| = O((n+m)^3)$, $|W_\sigma| = |U| = \ell + 1 > |D|$).

---

## 3. Computational & Clean-Room Verification

1. **R2 `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/klavik-1406.6228-rep-mod/verify.py`
   - Output: exit `0`, empty stderr, `ALL SUITES PASS` (`Suite 1`: 52 graphs exact LRS + 42 separator-restoration checks; `Suite 2`: 919 exact `Fraction` extensions + 755 1-FAT obstruction certs; `Suite 3`: 106 exact `Fraction` extensions + 357 surviving-twin 1-FAT obstruction certs; `Suite 4`: 5/5 discrete NP certificates).
   - AST audit: `nodes=7269`, stdlib-only imports `['fractions', 'itertools', 'random']`, `floats_complex=0`, `ast.Div=0`, `ast.FloorDiv=2` (`verify_np_certificate:L371,375`), `ast.Pow=1` (`10 ** 9` at `L52`), `ast.Mod=1` (`reg % 2` at `L369`), `asserts=54`, trailing NL verified.
2. **Independent clean-room verification (performed in R1 on the unchanged mathematical constructions, exit `0`):**
   - Section 1 NP certificate edge cases: degenerate pre-drawn interval `[0, 0]` sharing an endpoint with `[0, 2]`, non-maximal cliques satisfying Conditions 1–4, and $K = \emptyset$.
   - Lemma 1 exhaustive verification across all **75 labeled graphs on $n \le 4$** (full $2^N$ brute force for $N \le 14$) plus **736 exhaustive separator-restoration checks**.
   - Lemma 2 verbatim-formula verification (`q = |\{i \notin K : s_i = \sigma_c\}|`) & exhaustive checks: **232 exhaustive Problem 1 ($D = \emptyset$)** extensions and **375 exhaustive Problem 2 (all $|D| \le \ell$)** extensions/obstructions on $K_1, \overline{K_2}, K_2$ under both closed and open semantics; $\{P_4, C_4\}$-freeness and exact $|V|, |E|$ formulas checked on $K_1, K_2, K_3, K_4$.

---

## 4. Gate 3 Novelty Caveats (For Gate 3 Watcher)

1. **EJC 2018 VoR check:** Fetch and inspect the open-access *Electron. J. Combin.* 25(4), P4.55 (2018) VoR (`doi:10.37236/5862`, `combinatorics.org`) directly (unfetched in Gate 1) to confirm both `prob:representation_modification` and `prob:graph_modification` remain open in the published journal version.
2. **Citation & literature check (2016–2026):** Retry CrossRef and OpenAlex `filter=cites:W1839978678` (both `429` in Gate 1) and screen 2016–2026 literature on partial interval representation modification / freeing pre-drawn intervals / vertex deletion to partial-representation extendibility (Klavík, Kratochvíl, Saumell, Bläsius, Rutter, Zeman, Chaplick, Krawczyk, Walczak, Dondi, Sikora, Schrinner).
