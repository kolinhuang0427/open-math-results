# Blind Adversarial Audit (`neon-solve-2`) — `li-zhan-esa2016.62-random-axis-yaoyao`

- **Auditor:** `neon-solve-2` (Gemini Neon Next XHigh), **strictly blind** to `notes/` (did not list, open, or read anything inside `targets/li-zhan-esa2016.62-random-axis-yaoyao/notes/`).
- **Files inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, plus cached primary arXiv sources `tools/.arxiv_cache/eprint/1604.05814.src` (`p66-Li.tex`, Li–Zhan ESA 2016) and `tools/.arxiv_cache/eprint/1704.03132.src` (`intro.tex`, `normal.tex`, `edge.tex`, `auxiliary.tex`, `length.tex`, Jin–Li–Zhan SoCG 2018).
- **Verifier rerun:** `.venv/bin/python -B -W error -u targets/li-zhan-esa2016.62-random-axis-yaoyao/verify.py` → exit `0` (`ALL CHECKS PASSED (zero floats).`).
- **Verdict:** **`PASS`** — **0 blocking defects**; 4 minor non-blocking nits logged in §7, plus an explicit scope/non-triviality note in §1 for the coordinator.

---

## 1. Source Fidelity, Scope, and Non-Triviality (`CHARTER.md`)

- **Verbatim statement (`p66-Li.tex:696–699`, matching ESA 2016 §5 p. 62:12):**
  *"Instead of insisting on one polar division for every node, we can let each point choose its polar axis individually by uniformly and independently randomizing a direction. We conjecture that such graphs are also spanners (in expectation or with high probability) for $k$ large enough."* — Exact match.
- **Definitions & Conjecture 1 (`p66-Li.tex:71, 81, 87, 130–132, 228`):** Cones are $[\gamma_1, \gamma_2)$, ties are broken *"in an arbitrary but consistent manner"*, and Conjecture 1 quantifies literally *"There exists a constant $k_0$ such that for any integer $k > k_0$, $\mathrm{YY}_k$ is a geometric spanner"* (whereas Li–Zhan write $\mathrm{YY}_{2k}$ explicitly when restricting to even $k$, e.g. `L676`).
- **Does refuting odd $k \ge 7$ under (R1)/(R1')/(R2) refute the literal conjecture?** **Yes.** Any $k_0 \in \mathbb{N}$ admits infinitely many odd $k > \max(k_0, 6)$, so the universal-over-$k > k_0$ claim fails under both standard global-spanner readings — w.h.p. (R1), uniformly positive probability (R1'), and bounded expected stretch factor $\mathbb{E}[\operatorname{str}(G)] \le t_k$ (R2, which implies (R1') by Markov). `PROOF.md` and `TARGET.md` do **not** overclaim: they explicitly leave open (i) pairwise expected stretch (R3) for $k \ge 7$ (and $k \in \{4,5,6\}$), (ii) even $k \ge 8$ for (R1)–(R2), (iii) tie-breaking for $k \in \{4,5,6\}$, and (iv) full internal verification of the 40-page SoCG 2018 proof.
- **Note on non-triviality (`CHARTER.md`):** Conceptually this is a clean transfer refutation built on top of Jin–Li–Zhan (SoCG 2018), which fits `CHARTER.md` explicitly (*"A construction from a paper published in the last year, tried on a neighbouring conjecture its authors did not address"*). It is **not** a bare 1-line corollary: because Jin–Li–Zhan's construction uses opposite half-open cones $(\cdot, \cdot]$, places many pairs strictly *on* cone boundaries (where rotating the wrong way destroys the gadget), and contains collinear/equidistant points, establishing a rigorous refutation in strong general position in $\mathbb{Z}^2$ for all $n \ge n_1$ under both conventions requires all four components proved cleanly here (one-sided boundary clearance, quantitative rotation + rational/integer perturbation with consistent pair-order tie-breaking, exact induced-subgraph isolation under $N$-copy + $r$-dummy replication, plus the unconditional 4-point $\mathbb{Z}^2$ witnesses for $k \in \{2, 3\}$ refuting even (R3)). Note for editorial reporting: `RESULTS.md` should clearly state that Theorem 2 relies on Jin–Li–Zhan (SoCG 2018, Theorem 4) and leaves pairwise expected stretch (R3) and even $k \ge 8$ open.

---

## 2. Verification of Jin–Li–Zhan (`1704.03132.src`) Citation (Theorem A)

Checked directly against the cached `.tex` source:
- **Numbering matches verbatim:** Definition 1 (`intro.tex:18`, geometric $t$-spanner), Definition 2 (`intro.tex:38`, $\mathrm{Yao}_k$), Definition 3 (`intro.tex:68`, $\mathrm{YY}_k$), Theorem 4 (`intro.tex:101`, `\label{thm:odd}`), Algorithm 2 (`edge.tex:23`, `\label{alg:yy}`), Lemma `\label{lm:length}` (`length.tex:63`), `prop:aux` (`auxiliary.tex:184`), `lm:aux` (`auxiliary.tex:328`), `obs:varphi` (`edge.tex:393`), `lm:left`/`lm:right` (`edge.tex:538`), `fig:longtoy` (`auxiliary.tex:31`).
- **Cone convention & tie-breaking:** `intro.tex:41–44, 69–70` and `alg:yy` (`edge.tex:32, 39`) use $C_u(j\theta, (j+1)\theta]$ ($(\cdot, \cdot]$) and select *"a nearest neighbor"* / *"a shortest incoming edge"* with no tie-breaking restriction. Equidistant auxiliary pairs $|q\eta_1| = |q\eta_2|$ (`auxiliary.tex:157–158, 167–168, 191`) lie in *opposite* directions from $q$ (angle $\pi$ apart, hence distinct cones), while blocking inequalities in `obs:varphi` (`edge.tex:397, 399`) and `lm:right` (`edge.tex:545`) are strict. Moreover, Lemma 2(b) produces a realization matching a *consistent* strict total pair order $\prec$ (and Remark 1 preserves arbitrary consistent tie-breaking without perturbing points).
- **Stretch bound (`length.tex:63–84`):** For $r \ge 3$ ($2r + 1 \ge 7$) and $d_0 > \lceil 6(1 - \cos(\theta/2))^{-1} \rceil$, $\rho = (1 - 6d_0^{-1})\cos^{-1}(\theta/2) > 1$ and $1 - 6d_0^{-1} > \cos(\theta/2) > 0$; `length.tex:80–81` proves $d(\mu_1, \mu_2) \ge (1 - 6d_0^{-1})\rho^{m-1}|\mu_1\mu_2| \to \infty$ as $m \to \infty$ (the proof's exact expression matches Theorem A).

---

## 3. Audit of Reflection Duality, Axis Stability, and $\mathbb{Z}^2$ Perturbation (Lemmas 1–2)

- **Lemma 1 (Reflection duality):** Checked both $j = k - 1$ ($\varphi \in ((k-1)\theta, 2\pi) \cup \{0\} \leftrightarrow [0, \theta)$) and $0 \le j \le k - 2$ ($(j\theta, (j+1)\theta] \leftrightarrow [(k-1-j)\theta, (k-j)\theta)$), including $k = 2$ ($\theta = \pi$). Since $\rho(x, y) = (x, -y)$ is an isometry, it maps the set of all realizations of $\mathrm{YY}_k^{(\cdot,\cdot]}(Q, 0)$ (across all tie-breaking rules) isometrically to that of $\mathrm{YY}_k^{[\cdot,\cdot)}(\rho(Q), 0)$.
- **Lemma 2(a) (One-sided boundary clearance):** Checked both $\star_0 = [\cdot, \cdot)$ ($\delta_0 = \min_{a \ne b}(\theta - r_{a,b}) \in (0, \theta]$, shift $-\varepsilon_a \in (-\delta_0, 0)$ giving $0 < \varepsilon_a \le r_{a,b} + \varepsilon_a < \theta$) and $\star_0 = (\cdot, \cdot]$ ($\delta_0 = \min_{a \ne b} r'_{a,b} \in (0, \theta]$, shift $+\varepsilon_a \in (0, \delta_0)$ giving $0 < \delta_0 - \varepsilon_a \le r'_{a,b} - \varepsilon_a < \theta$), including the boundary case $\delta_0 = \theta$ (when all pairs sit on boundaries; $J_a$ has measure $k\theta = 2\pi$) and arbitrary cyclic shifts $m_a \in \mathbb{Z}$ ($j'_{a,b} = (j_{a,b} - m_a) \bmod k$ depends only on $a$, preserving the cone partition at $q_a$ in **both** the forward and reverse Yao steps!). Thus both $[\cdot, \cdot)$ and $(\cdot, \cdot]$ yield the exact same $\mathrm{YY}_k$ graph for all $\alpha \in \prod_a J_a$.
- **Lemma 2(b) (Strong general-position $\mathbb{Z}^2$ perturbation):**
  - Rotation by $\sigma \delta_0 / 2$ matches $\varepsilon_a = \delta_0 / 2, m_a = 0$, placing every $\varphi(q'_a q'_b) \bmod \theta$ in $[\delta_0/2, \theta - \delta_0/2]$ (nonempty even for $\delta_0 = \theta$).
  - Edge case $g_{\min} = +\infty$ (when $s = 2$ or all distances are equal) is handled properly ($\eta > 0$).
  - Polynomial-avoidance argument for $U^* \subset U$ is exact: every collinearity determinant and distinct-pair equidistance polynomial is nonzero (for $\{a, b\} \ne \{c, d\}$, some $a \notin \{c, d\}$ yields coefficient $\pm 1$ on $(\hat{q}_a)_1^2$); finite union of closed nowhere-dense zero sets leaves $U^*$ nonempty open, meeting dense $\mathbb{Q}^{2s}$.
  - Angle perturbation bound: $|\hat{w} - w| < 2\eta \le d_{\min}/3 < |w| \implies \hat{w} \cdot w > 0 \implies \psi_{a,b} \in [0, \pi/2)$ and $\sin\psi_{a,b} \le |\hat{w} - w|/|w| < 2\eta/d_{\min} \le \sin(\delta_0/4)$, so $\psi_{a,b} < \delta_0/4$. Thus $\hat{\rho}_{a,b} \in (\delta_0/4, \theta - \delta_0/4)$, and for every $\alpha(\hat{q}_a) = m_a\theta + \zeta_a \in I_0$ ($|\zeta_a| < \delta_0/4$), $\hat{\rho}_{a,b} - \zeta_a \in (0, \theta)$ — strictly open-cone, identical under both conventions.
  - Distance order & reverse-Yao tie-breaking: $4\eta \le g_{\min}$ preserves every strict inequality $|q_a q_c| < |q_a q_b| \implies |\hat{q}_a \hat{q}_c| < |\hat{q}_a \hat{q}_b|$. By contrapositive and distinctness of pairwise distances in $\hat{Q}$, both the forward Yao step and the reverse Yao step match the realization of $\mathrm{YY}_k^{\star_0}(Q, 0)$ under the single consistent strict total order $\{a, b\} \prec \{c, d\} \iff |\hat{q}_a \hat{q}_b| < |\hat{q}_c \hat{q}_d|$.
  - Stretch ratio: $\lambda = 2\eta / d_{\min} \in (0, 1/3]$ gives $(1 - \lambda)/(1 + \lambda) \ge 1/2$, preserving $\operatorname{str} \ge T/2$ (including $T = +\infty$). Scaling by common denominator $K \in \mathbb{Z}_{\ge 1}$ and translating by $-\hat{q}_1$ preserves all properties in $\mathbb{Z}^2$ with $\tilde{q}_1 = (0, 0)$.

---

## 4. Audit of Disjoint Replication & Transfer Theorem (Lemma 3 & Theorem 1)

- **Separation:** Intra-cluster $< 2D$; inter-cluster $> (2M + 2)D > 2D$ (for $M \ge 1$).
- **Strong general position (all 4 cases of $F$, all 3 cases of $G$):** Verified explicitly, including the subtle same-cluster-pair case $\{i, j\} = \{i', j'\}$ ($i \ne j$, $(a, b) \ne (a', b')$): if $a \ne a'$ then $i \le N$ so $\lambda_i$ is an indeterminate distinct from $\lambda_j$ (either another indeterminate or $1$), giving a nonzero coefficient $2(\tilde{q}_a - \tilde{q}_{a'})_t$ on $(c_i)_t \lambda_i$.
- **Exact induced-subgraph isolation (empty cones & cross-copy edges):**
  - If a cone of $u \in Q_i$ is empty inside $Q_i$, its forward edge $\overrightarrow{uw}$ to $w \in P' \setminus Q_i$ cannot displace any internal edge of $Q_j$ in reverse-Yao at $w$ (since $|vw| < 2D < (2M + 2)D < |uw|$).
  - If $\overrightarrow{uw}$ *does* survive reverse-Yao at $w$ (when $w$'s cone has no incoming edge from $Q_j$), it does not enter $Q_i \times Q_i$, so $\mathrm{YY}_k^\star(P', \alpha)[Q_i] = \mathrm{YY}_k^\star(Q_i, \alpha|_{Q_i})$ holds identically.
  - Any $u$–$v$ path ($u, v \in Q_i$) that exits $Q_i$ via such surviving cross-copy edges must contain at least two distinct inter-cluster edges ($a < b$), giving length $> 2(2M + 2)D > (2M + 2)|uv| > (M + 1)|uv|$.
- **Amplification & Theorem 1 thresholds:** Independence of $E_1, \dots, E_N$ gives $\Pr[\operatorname{str} \le M] \le (1 - p_0^s)^N \le e^{-N p_0^s}$. For $n_M = \max(n_{M-1} + 1, \lceil 4s_M^2 / p_M^2 \rceil)$, $s_M \ge 2$, $p_M \in (0, 1]$, and $n \ge n_M$: $n > 2s_M \implies N = \lfloor n/s_M \rfloor > n/(2s_M) \ge 1$ and $N p_M > \sqrt{n} \cdot (\sqrt{n} p_M / (2s_M)) \ge \sqrt{n}$, yielding $\Pr[\operatorname{str} \le M_n] \le e^{-\sqrt{n}}$ and $\mathbb{E}[\operatorname{str}] \ge (M_n + 1)(1 - e^{-\sqrt{n}}) \to \infty$ (with $M_n \to \infty$).

---

## 5. Audit of Unconditional 4-Point Witnesses for $k \in \{2, 3\}$ (Theorem 3)

- **$Q^{(2)}$:** 6 squared distances $\{5, 9, 10, 13, 25, 26\}$ (distinct); 4 determinants $\{3, -9, 5, 17\}$ (nonzero); all $\Delta y \ne 0$, $\min |\Delta y / \Delta x| = 1/3 > 2 - \sqrt{3} = \tan(\pi/12)$ ($25 < 27$). At $\alpha \equiv 0$, $v_3$ has no incoming edges and both $\overrightarrow{v_3 v_0}$ ($10 > 9$) and $\overrightarrow{v_3 v_1}$ ($13 > 9$) are rejected in reverse-Yao, leaving $v_3$ isolated. Window $I_0^{(2)}$ has measure $\pi/3$ (prob $1/6$), so $\Pr[\text{disconnected}] \ge (1/6)^4 = 1/1296$ and $\mathbb{E}[d(v_0, v_3)] = +\infty$.
- **$Q^{(3)}$:** 6 squared distances $\{2, 5, 8, 9, 10, 13\}$ (distinct); 4 determinants $\{-4, -1, -6, -9\}$ (nonzero); all 12 ordered-pair angles checked — minimum distance to $\{0, 2\pi/3, 4\pi/3\}$ is **exactly** $\pi/12$ (attained at $v_0 - v_1 = (-1, 1)$, angle $3\pi/4$, and $v_2 - v_0 = (-2, -2)$, angle $5\pi/4$), and $I_0^{(3)}$ uses *strict* inequality `< \pi/12`, keeping all 12 pairs strictly inside open cones! At $\alpha \equiv 0$, $v_2$ is isolated ($\overrightarrow{v_2 v_0}$ of $d^2 = 8$ beaten by $\overrightarrow{v_3 v_0}$ of $d^2 = 5$ in cone 1). Window $I_0^{(3)}$ has measure $\pi/2$ (prob $1/4$), so $\Pr[\text{disconnected}] \ge (1/4)^4 = 1/256$ and $\mathbb{E}[d(v_0, v_2)] = +\infty$.
- **Part 4 ($n \ge n_1$, arbitrary $M_n$):** Valid because $T = +\infty \ge M_n + 1$ holds for the fixed 4-point set $Q^{(k)}$ with fixed $s = 4$ and $p_M$, so for each $n \ge n_1$ one may instantiate Lemma 3 with any desired $M_n$ (e.g. $M_n = n$).

---

## 6. Verification of `verify.py`

- Executed `.venv/bin/python -B -W error -u targets/li-zhan-esa2016.62-random-axis-yaoyao/verify.py` → exit `0`, all 5 checks printed `[PASS]`, ending with `ALL CHECKS PASSED (zero floats).`.
- Inspected all `ast.BinOp` nodes with `ast.Div` in `verify.py`: only 4 occurrences (`L910`, `L913` $\times 2$, `L935`), all `Fraction / Fraction` (zero `int / int`, zero floats, zero `float` calls).
- Confirmed the $\mathbb{Q}(\tan(\pi/7))$ field implementation (`x^6 - 21x^4 + 35x^2 - 7`, Eisenstein at $7$, root isolation in $(0, 1/2)$, exact interval-bisection sign), `longtoy` coordinates match `auxiliary.tex:11–25`, and `Q_tilde` / replicated sets are independently re-certified in exact arithmetic after rounding. (Also verified `verify.py` L698 observes a genuine surviving cross-copy edge `adj_P[6] == [1]` on $Q^{(3)}$ replication with stretch $> 10$.)

---

## 7. Minor Non-Blocking Nits (No Proof Gaps)

1. **`PROOF.md` §3, Remark 1 (not used in Theorems 1–3):** If a tie-breaker $\tau$ is strictly "most-CCW polar angle", applying reflection Lemma 1 when $\star \ne \star_0$ flips it to "most-CW" (still consistent, just not the exact same rule). Actually, Lemma 1 is unnecessary in Remark 1: Lemma 2(a) directly shifts axes one-sidedly into strictly open cones, where $[\cdot, \cdot)$ and $(\cdot, \cdot]$ already coincide while preserving within-cone polar-angle order.
2. **`PROOF.md` §6 ("weak $t$-spanner" aside for (R3)):** The informal sentence *"Because $\mathrm{YY}_k$ is a weak $t$-spanner for $k \ge 7$, disjoint replication does not refute (R3)"* conflates shared-axis and random-axis connectivity/weak-spanning; the direct reason disjoint replication does not refute (R3) is that $\mathrm{YY}_k(Q_m, 0)$ is connected (finite stretch $T_m$, Li et al. 2002) and for a fixed pair in one copy $Q_i$, $\Pr[E_i] = p_0(m)^{s_m}$ does not get amplified by $N$ (and decays far faster than $T_m$ grows).
3. **`PROOF.md` §4 (Theorem A attribution nuance):** The explicit formula $(1 - 6d_0^{-1})\rho^{m-1}$ appears in the *proof* of Lemma 28 (`length.tex:80–81`), whereas the lemma statement (`length.tex:65`) writes $\rho^m$ with $\rho = (1 - O(d_0^{-1}))\cos^{-1}(\theta/2)$ (both diverge to $+\infty$).
4. **`verify.py` AST audit & `assert`:** `audit_no_floats()` does not ban `ast.Div` syntactically (verified manually above that all 4 divisions are `Fraction / Fraction`), and test checks use `assert` (active under `-B -W error -u`, skipped under `-O`).
