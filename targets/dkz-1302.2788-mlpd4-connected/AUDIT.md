# Blind Audit: `targets/dkz-1302.2788-mlpd4-connected`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact pure-Boolean CaDiCaL SAT computation)

## 1. Primary Source Verification (`arXiv:1302.2788v1` / *JCSS* 81(8):1715–1747, 2015)

Checked directly against the arXiv TeX source `1302.2788v1` (Dariusz Dereniowski, Wieslaw Kubiak, and Yori Zwols, *"Minimum length path decompositions"*, Feb. 2013, `doi:10.1016/j.jcss.2015.06.011`):
- **Definitions (`preliminaries.tex` Def. 1 & Table 1 L53 literal `?`):** Exact match with `PROOF.md` §1 (width $\max_t |X_t| - 1 \le k$, length $\ell$, axioms PD1–PD3, $\mathrm{LCPD}_k$ / $\mathrm{MLPD}_k$).
- **Open problem (`PATH.tex` L267):** Verbatim match: *"The most immediate open question is the complexity status of the minimum-length path decomposition of width $k=4$ for connected graphs."*
- **Scope exclusions:** Honestly excludes low-degree polynomial algorithms for $k \le 3$, approximation algorithms / width–length trade-offs, and restricted subclasses such as $2$-connected graphs (`PATH.tex` L267–269).

## 2. Line-by-Line Proof Audit

- **Section 2 (Facts 1–2 & Proposition 1, L24–36):**
  - Connectivity separation (Fact 1) and interval Helly / clique containment (Fact 2) are standard and cleanly proved.
  - Proposition 1 ($\mathsf{NP}$-membership): non-redundant path decomposition has at most $2|V| + 1$ bags (in fact $\le |V|$ for $|V| \ge 1$, since every transition both introduces and forgets a vertex), giving polynomial-size witness. Airtight.
- **Section 3 (Construction $G^*(S, b)$ & Observation 1, L39–67):**
  - Strongly $\mathsf{NP}$-complete `3-Partition` input $(w_1, \dots, w_{3m}), b \ge 3$ with $\sum w_i = mb, b/4 < w_i < b/2$ (works even if $w_i = 1$ or $b \ge 2$).
  - Simple and connected: $B_{m, b}$ is connected and disjoint from $\{s\}$, $s$ joins all $K_4^j$ and all $H_i^\circ$, and $b \ge 3$ ensures all paths $P_b^j$ have $b - 1 \ge 2$ internal vertices (no parallel edges).
  - Exact counts verified: $|V(G^*(S, b))| = 1 + 4(m + 1) + 8 + m(b - 1) + \sum_{i=1}^{3m}(3 w_i - 1) = 4mb + 13$ (polynomial in unary $b$), and $|\mathcal{K}| = (m + 3) + mb + (mb - 3m) = 3 - 2m + 2mb = \ell$. Airtight.
- **Lemma 1 (Completeness, L73–97):**
  - Given $S_1, \dots, S_m$ with $\sum_{i \in S_j} w_i = b$, the explicit sequence of $\ell$ size-$5$ bags covers every designated clique $K \in \mathcal{K}$ and every path edge $\{p_{j, t-1}, p_{j, t}\}$ ($1 \le t \le b$) bijectively, and satisfies running intersection for $s$ (bags $2..\ell-1$), $a_1, b_{m+1}, b_j, a_{j+1}$, every internal path vertex $p_{j, t}$ (2 consecutive bags across items, 3 consecutive bags within an item), every $H_i^\circ$ vertex (1 or 2 consecutive bags), and every remaining clique vertex (1 bag). Airtight.
- **Lemma 2 (Monotonic Backbone Order & Hub Trapping, L101–112):**
  - Each $K_5^j$ ($0 \le j \le m + 2$) fills a unique bag $X_{c_j} = V(K_5^j)$ with pairwise distinct $c_j$.
  - Non-monotonicity yields $0 \le \alpha < \beta < \gamma \le m + 2$ with $c_\gamma$ between $c_\alpha, c_\beta$ (contradicted by $s$-free $B_{m, b}$-path $Q_{\alpha, \beta}$ stopping at $a_\beta \neq b_\beta$, hence disjoint from $V(K_5^\gamma)$ even when $\beta = m + 1, \gamma = m + 2$!) or $c_\alpha$ between $c_\beta, c_\gamma$ (contradicted by $s$-free $B_{m, b}$-path $Q_{\beta, \gamma}$ starting at $b_\beta \neq a_\beta$, hence disjoint from $V(K_5^\alpha)$ even when $\alpha = 0, \beta = 1$!).
  - Reversing if needed gives $c_0 < c_1 < \dots < c_{m+2}$; since $s \in X_{c_1}$ and $s \notin X_{c_0} \cup X_{c_{m+2}}$, running intersection traps $s$ strictly inside $(c_0, c_{m+2})$. Airtight.
- **Lemma 3 (Exact One-Clique-Per-Bag Bijection, L114–129):**
  - Two distinct cliques $K, K' \in \mathcal{K}$ in one bag $X_t$ must both lie in $\{C_3^{i,q}, C_4^{i,q}\}$ (else $|V(K) \cup V(K')| \ge 6$), forcing $s \in X_t$, hence $c_0 < t < c_{m+2}$ (Lemma 2(2)), hence $\exists v_{\mathrm{back}} \in X_t \cap V(B_{m, b})$ by Fact 1.
  - Distinct cliques in $\{K_2^{i, q}, K_3^{i, q}\}$ satisfy $|K^\circ \cup (K')^\circ| \ge 4$ (distinct $K_2$'s disjoint $\to 4$; $K_2$ & $K_3$ share $\le 1$ vertex $\to \ge 4$; distinct $K_3$'s disjoint $\to 6$), forcing $|X_t| \ge 2 + 4 = 6 > 5$, contradiction!
  - By Fact 2 and $|\mathcal{K}| = \ell \ge \ell'$, we get $\ell' = \ell$ and a $1$-to-$1$ bijection between bags and $\mathcal{K}$. Airtight.
- **Lemma 4 (Soundness, L131–145):**
  - Connectedness of $H_i^\circ$ (disjoint from all $K_5^j$) + hub trapping puts all cliques of $H_i$ inside a single open interval $(c_{j(i)}, c_{j(i)+1})$.
  - Every path edge $e = \{u, v\} \in E(P_b^j)$ ($b \ge 3$, so not inside any $K_5^r$) cannot share a bag with $K_5^r$ or $C_4^{i,q}$, hence shares its bag with a unique $C_3^{i, q}$ ($X_t = C_3^{i, q} \cup \{u, v\}$), giving an exact bijection between the $mb$ path edges and the $mb$ size-$3$ cliques.
  - Fact 1 on $P_b^j - \{b_j\}$ and $P_b^j - \{a_{j+1}\}$ localizes every $e \in E(P_b^j)$ strictly inside $(c_j, c_{j+1})$, forcing $j(i) \in \{1, \dots, m\}$ and $\sum_{i \in S_j} w_i = |E(P_b^j)| = b$ for all $j = 1, \dots, m$. Airtight.

## 3. Independent Zero-Float & CaDiCaL SAT Verification

Written and executed from scratch (pure `int` + pure-Boolean CaDiCaL SAT via `pysat` totalizer + lossless Fact 2 & general simplicial single-bag property, ZERO Lemma 2–4 assumptions, BEFORE inspecting `verify.py`):
1. **Lemma 1 Completeness:** Verified raw PD1/PD2/PD3 axioms, width $4$, exact length $\ell$, and $|V| = 4mb + 13$ on `m=2, b=3` (`|V|=37, ell=11`), `m=2, b=7` (`|V|=69, ell=27`), and `m=3, b=10` (`|V|=133, ell=57`).
2. **Independent Pure-Boolean CaDiCaL SAT Soundness & Sharpness:**
   - `YES m=2, b=3, S=(1,1,1,1,1,1)` (`|V|=37, ell=11`): UNSAT at `10`, SAT at `11` (raw PD axioms verified on SAT model).
   - `NO m=2, b=2, S=(3,1)` (`|V|=33, ell=11`): **UNSAT** at `11`.
   - `YES m=2, b=2, S=(2,2)` (`|V|=33, ell=11`, identical $|V|, \ell$, and clique-size histogram as `S=(3,1)`!): UNSAT at `10`, **SAT** at `11`.
   - `YES m=2, b=2, S=(1,1,2)` (`|V|=32, ell=10`): **SAT** at `10`.
3. **Target `verify.py` (inspected post-audit):** Pure `int` + `Cadical195`, AST zero-float / zero-`ast.Div`; ran `.venv/bin/python -B -W error -u targets/dkz-1302.2788-mlpd4-connected/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (11/11 raw-graph SAT/UNSAT incl. sharp $L-1$/$L+1$ boundaries and `NO m=2, b=3, S=(2,2,2)`, plus 8/8 Lemma 1 completeness witnesses up to $m = 5, b = 25, |V| = 513$).
