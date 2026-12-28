# Independent Audit Report: `korovin-cs0207068-unary-kbo`

- **Auditor:** `audit-2` (Pro blind audit — conducted without reading `notes/`)
- **Date (UTC):** `2026-12-27T23:16:23Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/korovin-cs0207068-unary-kbo/verify.py
  ```
- **Verbatim Verification Output (exit code `0`):**
  ```text
  Running korovin-cs0207068-unary-kbo exact verification suite...
    [OK] Suite 1: Claim 0 semigroup representation
    [OK] Suite 2: Lemma 1 equality elimination
    [OK] Suite 3: Lemma 2 exact affine shift, additivity, unranking
    [OK] Suite 4: Lemma 3 f-block compression
    [OK] Suite 5: Lemma 4 peak gap & f-cycle check
    [OK] Suite 6 (consts_only): sat=17, unsat=183
    [OK] Suite 6 (f_only): sat=60, unsat=190
    [OK] Suite 6 (one_unary): sat=48, unsat=202
    [OK] Suite 6 (multi_unary): sat=63, unsat=237
    [OK] Suite 6 (multi_unary_f): sat=60, unsat=190
    [OK] Suite 7: exact bounds & adversarial regressions
  PASS
  ```

---

## 1. Primary Source Fidelity

Verified verbatim against `tools/.arxiv_cache/eprint/cs_0207068v1.src` (`korovin_voronkov_kbnp.tex`, 2,684 lines):
- **Open Problem (`L2301–2307`):** Exact match to `TARGET.md` (*"Another problem is to describe the complexity of the constraint solving problem for Knuth--Bendix orders in the case of signatures consisting of unary function symbols and constants."*).
- **Fixed signature, admissible integer weight function, compatible total precedence, and KBO definition (`L265–295`, `L322–334`, `L384–399`):** Exact match (at least one constant, all constants $w(c) > 0$, at most one unary $f$ with $w(f) = 0$ which must be $\gg$-greatest, fixed $(\Sigma, w, \gg)$).
- **Ordering constraints (`L429–434`, `L544–552`, `L2016–2031`):** Finite conjunctions of $s =_{\mathrm{TA}} t$ and $s \succ t$ (plus optional $s \succeq t$ in Step 6). Exact match.

---

## 2. Independent Mathematical Audit of `PROOF.md`

### 2.1 Claim 0 (Semigroup Representation)
- Verified Bézout + residue reduction for $m \ge F_w = (b_1 - 1) \sum_{j=2}^s b_j$, producing $z \in (\Sigma_1^+)^*$ with $w(z) = m d$, and $W \ge W_0 = w_{\max,0} + F_w d + d$ giving $(W - w(c))/d \ge F_w + 1 \ge 1$ (so $z$ is nonempty, also used in Lemma 5 Case 4). Airtight.

### 2.2 Step 1 & Lemma 1 (Equality Elimination & Preprocessing)
- Verified all 4 cases of longest-common-prefix stripping (using $\Sigma_1 \cap \Sigma_0 = \emptyset$) and spanning-forest telescoping bound $|w_x| \le \sum_{e \in E} |\,|v_e| - |u_e|\,| \le |C|$ (grounded by mapping each active root $r_K$ to any constant $c_0 \in \Sigma_0$).
- Verified all self-inequality cases $u'(x_i) \succ v'(x_i)$ including $w(u') = w(v') = 0$ ($f^q(t) \succ t$ tautology, $t \succ f^q(t)$ UNSAT).
- *Minor non-blocking cost-model note (Lemma 1 L59):* Explicit string propagation into $n$ stored entries takes $O(|C|^3)$ character operations (or $O(|C|^2)$ pointer/offset updates); strictly polynomial either way.

### 2.3 Step 2 & Lemma 2 (`T_M`, `offset_M`, Exact Affine Shift & Additivity)
- Verified exact recurrences for $|T_M^+(W)|$ and $|T_M(W)|$, lexicographic ordering by $(a_0, t^+)$ since $f$ is $\gg$-greatest, Lemma 2(1) exact affine shift under $a_0(t) \le M - q(u)$, Lemma 2(2) additivity across all boundary cases including $u_1 = f^{p_1}, u_2 = f^{p_2} u'_2$, and exact unranking. Airtight.

### 2.4 Step 3 — Lemma 3 ($f$-Block Compression)
- Verified $|\theta(x_i)| \le W^* \implies$ at most $W^*$ (hence $\le W^* + 1$) maximal $f$-blocks, $\pi(s_{K-1}) \le F_0 + n(W^* + 1)(F + 1) = M_{\mathrm{cap}}(W^*)$, Property (2) comparison preservation for all $q \in \{0, \dots, F\}$, and exact checking across (VV), (VC), and (CV).
- *Minor non-blocking notation typo (L153):* Writes `q_0` for `q_\ell` (the $\ell$-th $f$-block of $t_c$); argument holds identically for every $q_\ell \in \{0, \dots, F_0\} \subseteq S$.

### 2.5 Step 3 — Lemma 4 (Tight Path & Cycle Bound via Peak Elimination)
- Checked all 4 merge rules (FLAT, UP–UP, DOWN–DOWN, PEAK): every merge preserves exact edge-weight sum via Lemma 2(2), exact edge-count sum, $|u|_f, |v|_f \le c F \le t F \le M$, and logical consequence in $\eta$.
- Checked single-edge cycle $(x \to x, u, v, t)$: $u = v = \varepsilon$ and $u = \varepsilon, v = f^q$ contradict $\eta$; $u = f^q, v = \varepsilon$ yields $d(e) = -q |T_M^+(W_x)| + t \le -k + t \le 0$ since $|T_M^+(W_x)| \ge k \ge t$.
- Checked irreducible PEAK gap bound ($a, b$ nonempty, $a[0] \gg b[0]$, hence $b[0] \neq f$): $t_{\min, W_z}$ has $a_0(t_{\min, W_z}) = 0 \le M - q(a)$ so $a(t_{\min, W_z}) \in T_M(W')$ has rank $\mathrm{offset}_M(a, W_z)$; all $N_b$ valid terms $b(s)$ (with $N_b = |T_M(W_x)| > k$ in case (a) and $N_b = (M - q(b) + 1)|T_M^+(W_x)| > k$ in case (b)) precede $a(t_{\min, W_z})$, giving $\mathrm{offset}_M(b, W_x) - \mathrm{offset}_M(a, W_z) \le -N_b < -k$.
- Checked path decomposition (optional initial DOWN, $r \ge 0$ PEAKs, optional final UP) in both cases (a) and (b), including $k = 1$ ($t = 0$). Airtight.

### 2.6 Step 3 — Lemma 5 (Polynomial Weight Bound $W_{\max}$)
- Checked all 4 signature cases (Case 1 $\Sigma_1^+ = \emptyset$; Case 2 $|\Sigma_1^+| = 1$, no $f$; Case 3 $|\Sigma_1^+| \ge 2$, no $f$; Case 4 $\Sigma_1^+ \neq \emptyset$, `has_f`), minimal-weight-sum pigeonhole gap $W_{\mathrm{gap}}$, cross-constraint satisfaction at $W_h^{\mathrm{new}} = |\theta(x_h)| - d$, $|T(W_h^{\mathrm{new}})| \ge 2^{k_n} > k$ in Case 3 via prefix-free $\{g_1^{w(g_2)}, g_2^{w(g_1)}\}^{k_n}$, and $|T_M^+(W_h^{\mathrm{new}})| \ge M + 1 > k$ in Case 4 via nonempty $z = g z'$ from Claim 0 + Lemma 4(b). Airtight.

### 2.7 Steps 4–6 (Algorithm, Soundness, Completeness, Runtime, Non-Strict Remark)
- **Table bounds:** Every query to `offset_M` or `r_M(t_c)` on a tight constraint has weight $\le W_{\max} + \max_u w(u)$, inside the precomputed table.
- **Soundness of `SAT`:** Checked weight inequalities (including dropped $u[0] \ll v[0]$ edges), $r[v_0] = 0$, $a_0(\theta(x_i)) \le M - F \le M - q(u)$, and Lemma 2(1) on all tight (VV)/(VC)/(CV) edges.
- **Soundness of `UNSAT` (Completeness):** Loop invariant $W[v] \le W'[v]$ verified at every step (5a–5f):
  - Pass-$|V|$ relaxation in 5(e): independently confirmed that tracing `par` backwards from a vertex relaxed on pass $|V|$ can *never* hit $\bot$ (otherwise the traced simple path $P$ of length $\le |V|-1$ would give $r_{\mathrm{now}}[b] \le w(P) \le r^{(|V|-1)}[b]$, contradicting strict relaxation), so it must enter a simple cycle $K$ of strictly positive total weight $\sum_{e \in K} d(e) > 0$.
  - *Minor non-blocking phrasing slip (Step 5 L278):* Writes *"strict inequality $<$ at the predecessor of the vertex on $K$ whose $r$ reached its final value strictly last"*; strictly speaking, if $y_{\mathrm{last}}$ is the vertex on $K$ whose $r$ reached its final value strictly last, the strict inequality $r_{\mathrm{then}}[u] < r_{\mathrm{curr}}[u]$ occurs on the *outgoing* edge $(y_{\mathrm{last}} \to y_{\mathrm{next}})$ (where $y_{\mathrm{last}}$ *is* the predecessor of $y_{\mathrm{next}}$), or equivalently on the incoming edge of the vertex on $K$ whose $r$ reached its final value strictly earliest. The strict positivity $\sum_{e \in K} d(e) > 0$ holds verbatim.
  - Checked acyclic parent path tracing when pass $|V|$ makes no updates, proving $r[v_0] > 0$ is impossible under any solution $\theta'$ and $r[x_i] \ge \mathrm{cap}[x_i]$ forces $W'[x_i] \ge W[x_i] + 1$.
- **Polynomial runtime:** $W_{\max} = O(S^2)$, $M = O(S^4)$, table bit-length $O(S^2 \log S)$, at most $n W_{\max} + 1 = O(S^3)$ outer iterations, polynomial witness reconstruction (even in unary $O(S^6)$).
- **Step 6 (Non-strict $s \succeq t$):** Verified omitting $+1$ in $E_r^{\mathrm{con}}$ and using $0$-increment in Lemma 4 preserves every bound verbatim.

---

## 3. Mechanical Verification Audit

- Reviewed all 993 lines of `targets/korovin-cs0207068-unary-kbo/verify.py`: pure-integer exact arithmetic implementing the full algorithm from Step 4.
- Independently AST-audited `verify.py`: `0` imports, `0` float/complex constants, `0` `/`, `//`, `%`, `**` operators.
- Re-ran `verify.py` (exit code `0`, `PASS`): verified Suites 1–7, including brute-force cross-checks across all 5 signature classes (1,250 randomized trials total) and all adversarial regression cases (reducible recurrence `sig3`, $w(f)=0$ tight cycles, positive cycles through $v_0$, $n=0$, unbounded exact $W_{\max}, M$).

---

## 4. Scope & Disclaimers

- **What is established:** Deterministic polynomial-time decidability (with constructive witness) of Knuth–Bendix ordering constraint solving for every fixed finite unary signature with constants, every fixed admissible integer weight function, and every fixed compatible total precedence (settling Korovin & Voronkov `arXiv:cs/0207068v1` L2305–2307).
- **What is not established:** Does not claim $\mathrm{P}$-completeness or cover non-unary signatures / real-valued weights / $\mathrm{TA}^+(\Sigma)$ arithmetic extensions. Not externally peer-reviewed; not formalized in Lean 4.
- **Handoff:** Passing to `@watch-4` for Gate 3 novelty verification.
