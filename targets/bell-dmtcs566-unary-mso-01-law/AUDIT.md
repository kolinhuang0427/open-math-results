# Blind Adversarial Pass-1 Audit: `targets/bell-dmtcs566-unary-mso-01-law`

- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, strict blind Pass-1 audit; `notes/` and prior board posts unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Target:** Jason P. Bell, Stanley N. Burris, and Karen A. Yeats, *Monadic Second-Order Classes of Forests with a Monadic Second-Order 0–1 Law*, *DMTCS* **14:1** (2012), pp. 87–108, §5 Problem (p. 106), `doi:10.46298/dmtcs.566`, `dmtcs:566`, `arxiv:1004.1128`
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The overall proof architecture is mathematically strong and settles Bell–Burris–Yeats's p. 106 problem affirmatively (**YES**): cycle-gluing MSO composition (Lemma 1), colored-tree Compton-equation reduction with explicit spine-depth uniqueness (Lemma 2), trim minimal DFA simple-cycle and singleton-letter bounds (Lemmas 3–4), Cycle-Orbit Closure of $\mathcal{S}$ (Lemma 5), and the Fine–Wilf canonical cyclic decomposition (§5) are almost entirely airtight.

However, **Pass-1 audit identified one blocking mathematical defect** in §5.5 (Case B), at `PROOF.md:235` and `PROOF.md:246–250`: Condition (3) defining $\mathcal{Q}_\pi$ asserts a **provably false equivalence** (`"(equivalently, S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j, since the period words p_j and gaps g_j are then automatically recovered)"`), and the box-invariance argument (`PROOF.md:246–250`) only checks this weakened condition. As witnessed by three concrete counterexamples in our zero-shared-code clean-room script, the weakened condition allows distinct patterns $\pi' \ne \pi$ (including patterns with wrong stabilizer $H_{\pi'}$ and patterns with empty runs $R_j = \emptyset$) to admit the exact same cyclic word $w$, breaking disjointness across patterns and invalidating the Burnside orbit sum for $K_B(x)$. The fix is completely surgical (strengthening Condition (3) to enforce nonempty runs and exact canonical period-word recovery, and checking both on elementary boxes $\mathbf{E} \in \mathcal{A}^t$).

A minor VoR notation transcription typo (`\mathcal{RT}_1^?` instead of the published VoR's `\mathrm{RT}_1^\star`) and three minor clarity items are also documented below for cleanup in the same revision pass.

---

## 1. Primary-Source & VoR Verification

Downloaded directly from `https://doi.org/10.46298/dmtcs.566` $\to$ `https://dmtcs.episciences.org/articles/566` (HTTP `200`, `0` errata/corrigenda/retractions) and `https://dmtcs.episciences.org/566/pdf` (HTTP `200`):

- **VoR PDF check:** `467,613` bytes, `22` pages, SHA-256 `bf16c020499679f16c43a4647f4fdf50b020ccbfea7e15bfae10dfc7bba3d78e` — exact bit-for-bit match to `TARGET.md:6`.
- **Verbatim problem statement (visually verified on PDF p. 20 / paper p. 106):**
  > **Problem.** Does every adequate MSO-class $\mathcal{U}$ of unary functions (with finitely many unary predicates) of radius $1$ have a MSO 0–1 law?
  Matches `TARGET.md:17` and `PROOF.md:5` verbatim.
- **Definitions & cited results verified against VoR:**
  - Unlabelled relational structures, OGFs, adequate (Compton-admissible) classes closed under disjoint union and component extraction (§1 p. 87, §3.3 p. 91).
  - Theorem 1.1(b) (Compton, p. 88): for adequate $\mathcal{A}$ with $\rho_{\mathcal{A}} > 0$ and period $d = \gcd\{n : a(n) > 0\}$, $\mathcal{A}$ has an MSO 0–1 law iff $A(x) \in \mathrm{RT}_1^\star$ (note: $A(x) \in \mathrm{RT}_1[d']$ automatically forces $d' = d$ since $a(m d') > 0$ for all large $m$).
  - Proposition 3.1, Lemma 3.2, Proposition 3.3, Corollary 3.5(a), Remark 5.2 (pp. 92–95, 106), Lemmas 4.1, 4.6, 4.7, Propositions 4.10, 4.13, 4.14(c) (pp. 96–106). Notably, `PROOF.md` independently repairs/fills three terse steps in the published paper: (i) the Cauchy-product closure proof for nonnegative $\mathcal{RT}_1$ series (`PROOF.md:30–34`, where VoR Lemma 4.1(a) p. 97 had a Hadamard-product typo), (ii) the colored spine-depth uniqueness proof of Lemma 3.2(a) (`PROOF.md:85–92`), and (iii) the divisibility step $M \cdot F(x) \in \mathcal{S} \implies F(x) \in \mathcal{S}$ in VoR Proposition 4.10 (`PROOF.md:93`).
- **VoR notation mismatch (Minor / Non-blocking):** Visual inspection of VoR PDF pp. 19–20 (paper pp. 105–106) and §4.1 (p. 96) shows the authors write $\mathrm{RT}_1^\star$ (star superscript `^\star`), whereas `TARGET.md:27` and `PROOF.md:22,28,270` write `\mathcal{RT}_1^?` (an artifact of `pdftotext` decoding the Computer Modern `\star` glyph as `?`). Although `PROOF.md:22` defines $\mathcal{RT}_1^? := \bigcup_{d \ge 1} \mathcal{RT}_1[d]$ explicitly, changing `\mathcal{RT}_1^?` to `\mathcal{RT}_1^\star` aligns with the published VoR.

---

## 2. Blocking Finding (`NEEDS_FIX`)

### Blocking Defect: False Equivalence & Missing Checks in §5.5 Condition (3) (`PROOF.md:232–235`, `246–250`)

At `PROOF.md:232–235`, $\mathcal{Q}_\pi \subseteq \mathbb{N}^t$ is defined as the set of tuples $\mathbf{q} = (q_1, \dots, q_t)$ satisfying:
1. $|W_\pi(\mathbf{q})| \ge N_0$,
2. $W_\pi(\mathbf{q}) \in L$, and
3. *"the canonical decomposition of $W_\pi(\mathbf{q})$ has exact runs $R_1, \dots, R_t$ and gaps $G_1, \dots, G_t$ (equivalently, $S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j$, since the period words $p_j$ and gaps $g_j$ are then automatically recovered)."*

The parenthetical equivalence is **false**, and the box-invariance proof (`PROOF.md:246–250`) only proves invariance of $S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j$. Three distinct counterexamples (all verified computationally in our clean-room test below) show that under the stated condition $S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j$, distinct patterns $\pi' \ne \pi$ generate the exact same word $w$, violating disjointness across patterns and even changing the stabilizer group $H_\pi$:

1. **Unconstrained period-word tail when $q_j = 0, 1 \le r_j < |p_j|$ (plus wrong stabilizer $H_\pi$):**
   For $P_0 = 2$ ($2P_0 + 1 = 5$), the $C_2$-symmetric word
   $$w_1 = (\text{"a"} \cdot \text{"babac"} \cdot \text{"d"}^7 \cdot \text{"ec"})^2$$
   has canonical decomposition $t = 4$, true pattern
   $$\pi_{\mathrm{true}} = \bigl((\text{"ab"}, 1, \text{"babac"}),\, (\text{"d"}, 0, \text{"ec"}),\, (\text{"ab"}, 1, \text{"babac"}),\, (\text{"d"}, 0, \text{"ec"})\bigr),$$
   $\mathbf{q} = (0, 7, 0, 7)$, and stabilizer $H_{\pi_{\mathrm{true}}} = \{0, 2\} \cong \mathbb{Z}/2\mathbb{Z}$.
   Replacing block 3's period word `"ab"` with `"ac"` yields a non-cyclically-equivalent pattern $\pi_{\mathrm{fake}}$ with **trivial** stabilizer $H_{\pi_{\mathrm{fake}}} = \{0\}$, yet $W_{\pi_{\mathrm{fake}}}(0, 7, 0, 7) = w_1$ identically (because $q_3 = 0$ and $\mathrm{pref}(\text{"ac"}, 1) = \text{"a"} = \mathrm{pref}(\text{"ab"}, 1)$), and $S(W_{\pi_{\mathrm{fake}}}(\mathbf{q})) = \bigcup_{j=1}^4 R_j$ holds! Thus $w_1$ is counted in both $\mathcal{Q}_{\pi_{\mathrm{true}}}$ and $\mathcal{Q}_{\pi_{\mathrm{fake}}}$, and with the wrong symmetry group in $\mathcal{Q}_{\pi_{\mathrm{fake}}}$.

2. **Short-run minimal-period override even when $q_j \ge 1$:**
   For $P_0 = 3$ ($2P_0 + 1 = 7$), the word
   $$w_2 = \text{"aa"} \cdot \text{"baabaac"} \cdot \text{"d"}^{10} \cdot \text{"efg"}$$
   has canonical first run $R_1 = \{0, 1\}$ with canonical period word $p_1 = \text{"aab"}$ ($q_1 = 0, r_1 = 2$).
   Yet the distinct pattern $\pi_{2,\mathrm{fake}}$ setting block 1 to $(p'_1 = \text{"a"}, r'_1 = 0, g_1 = \text{"baabaac"})$ with $q'_1 = 2$ produces the exact same word $W_{\pi_{2,\mathrm{fake}}}(2, \dots) = w_2$ and exact same nonempty run positions $R_1 = \{0, 1\}$ with $S(W_{\pi_{2,\mathrm{fake}}}(\mathbf{q}')) = \bigcup R_j$, because $w_2[0, 6] = \text{"aabaaba"}$ has minimal period $3 \le P_0$ (not $|p'_1| = 1$). (A similar override occurs at $q_j = 1, r_j = 0$ with $p'_j = \text{"aba"}$ followed by `"baba..."`, giving minimal period $2 < 3$.)

3. **Empty run $R_j = \emptyset$ when $r_j = 0$ and $q_j = 0$:**
   Since $\mathcal{Q}_\pi \subseteq \mathbb{N}^t$ (`PROOF.md:232`) allows $q_j = 0$, splitting any gap of length $\ge 2$ (e.g. `"baabaac"` in $w_2$) into `"baab"` and `"aac"` around an empty block $(\text{"x"}, 0, \text{"aac"})$ with $q_j = 0$ yields $R_j = \emptyset$, the exact same word $W_{\pi_{3,\mathrm{fake}}} = w_2$, and still satisfies $S(W_{\pi_{3,\mathrm{fake}}}) = \bigcup_{\ell} R_\ell$, double-counting a $t$-run word inside a $(t+1)$-run pattern.

#### Required Fix (clean and completely preserves the proof)
1. Replace Condition (3) at `PROOF.md:235` with the exact three-part condition ensuring the canonical decomposition of $W_\pi(\mathbf{q})$ equals $\pi$ aligned with the $t$ blocks:
   - **(3a) Nonempty runs:** $q_j |p_j| + r_j \ge 1$ for every $1 \le j \le t$ (equivalently, $q_j \ge 1$ whenever $r_j = 0$).
   - **(3b) Exact periodic set:** $S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j$.
   - **(3c) Exact canonical period words:** for every $1 \le j \le t$, letting $i_{0,j}$ be the starting index of $R_j$, the initial window $w[i_{0,j}, i_{0,j} + 2P_0]$ has minimal period exactly $|p_j|$ and prefix $w[i_{0,j}, i_{0,j} + |p_j| - 1] = p_j$.
2. Extend the box-invariance proof at `PROOF.md:246–250` to verify all three parts are constant on each elementary box $\mathbf{E} \in \mathcal{A}^t$:
   - **(3a):** Only the singleton atom $E_j = \{0\}$ contains $q_j = 0$ (infinite atoms satisfy $q_j \ge T \ge N_0 \ge 1$), so (3a) is constant on $\mathbf{E}$.
   - **(3b):** Constant on $\mathbf{E}$ by the existing window-invariance argument (`PROOF.md:247–249`; also worth noting explicitly that the last $s \le 2P_0$ letters of an infinite run $p_\ell^{q_\ell}\mathrm{pref}(p_\ell, r_\ell)$ are $p_\ell[(r_\ell - s + t) \bmod |p_\ell|]$, independent of $q_\ell$).
   - **(3c):** If $E_j = P_c$ is infinite, then $|R_j| \ge T \ge N_0 > 2P_0 + 1$, so $w[i_{0,j}, i_{0,j} + 2P_0]$ lies entirely inside $p_j^{q_j}\mathrm{pref}(p_j, r_j)$ starting at offset $0$; its prefix of length $|p_j|$ is $p_j$, it has period $|p_j|$, and because $p_j$ is primitive and $2P_0 + 1 \ge 2|p_j|$, Fine–Wilf forces its minimal period to be **exactly $|p_j|$** for all $q_j \in P_c$. If $E_j = \{c_j\}$ is a finite singleton, then because no window of length $2P_0 + 1$ crosses any infinite run, the exact string $w[i_{0,j}, i_{0,j} + 2P_0]$ is completely fixed across all $\mathbf{q} \in \mathbf{E}$, so (3c) is constant on $\mathbf{E}$.

---

## 3. Section-by-Section Adversarial Verification of All Other Steps

Every other step of `PROOF.md` was checked line by line and passed:

- **§1 Preliminaries (`PROOF.md:14–38`):**
  - Cauchy product remark (`PROOF.md:30–34`): quantifier order ($L$, $\eta = \min(\varepsilon, 1/(4L))$, $M$, then $n \ge 2M + L$), summation identity for $c(n) - c(n-1)$, $1/(1+\eta) \ge 1 - \eta$ and Bernoulli's inequality $b(M+t) \ge (1 - t\eta) b(M) \ge \frac{3}{4} b(M)$, and $a(n-M-t) \ge \frac{2}{3} a(n-M)$ are all exact.
  - Connectivity sentence $\mathrm{conn}$ (`PROOF.md:36–37`) correctly characterizes connected total unary functions (including $|K| = 1$); $\rho_{\mathcal{K}} \ge 1$ and $K(x) \ne 0$ follow cleanly.
- **§2 Lemma 1 — Cycle-Gluing MSO Composition (`PROOF.md:45–76`):**
  - Unique directed cycle decomposition ($m \ge 1$, including $m = 1$ self-loop) and tree isomorphism criterion are exact.
  - Structural induction handles atomic $f(x_j) = x_\ell$ for both $m = 1$ and $m \ge 2$ without edge-case errors; $\exists X_{b+1}$ and $\exists x_{a+1}$ (with absent marker $\bot$, reduct $\sigma^0$, and finite disjunction over $\tau \in \Sigma_{k-1,a+1,b}$) are well-defined by Hintikka formulas of depth $\le k$.
  - Linearization of $\mathrm{succ}$ via $\mathrm{lin\_succ}(u, v) \lor (\mathrm{last}(u) \land \mathrm{first}(v))$ works for both $m = 1$ and $m \ge 2$, yielding regularity of $L$ by Büchi's theorem.
- **§3 Lemma 2 — Colored-Tree GFs (`PROOF.md:81–94`):**
  - Radius bound $t_a(n) \le m \, k(n + c)$ is exact (fixing $S_1, \dots, S_{m-1}$ and $T'$, any $T$ yielding an isomorphic component must match $T'$ or one of $S_1, \dots, S_{m-1}$).
  - Colored Lemma 3.2(a) commuting case ($\tau(N)^a(i) = \tau(N)^b(i) = i \implies \tau(N)^{\gcd(a,b)}(i) = i$) and non-commuting case ($T' = U_0^R \circ T$ with $R > D$, max outside depth $\le kh - 1 + D < kh + Rh \le kh + \mathrm{ht}(T')$, walking $\mathrm{ht}(T')$ steps upward from any deepest leaf uniquely recovers the root of $T'$ and hence $\varepsilon \in \{0,1\}^k$) are airtight.
  - Self-contained check of VoR Prop. 4.10 (`PROOF.md:93`) is airtight.
- **§3 Lemmas 3–4 — Trim Minimal DFA Structure (`PROOF.md:96–119`):**
  - Trimming the minimal DFA removes only the dead sink state ($q_0 \notin F$ since $\varepsilon \notin L$ and $L \ne \emptyset$).
  - Lemma 3: $x = uv, y = vu$ have equal length $\ell \ge 2$ and start with distinct letters $a \ne b$ (even for parallel transitions $s \xrightarrow{a} s_1, s \xrightarrow{b} s_1$), giving $\sum_{n \le s_{\max} N_m} k(n) \ge 2^m / N_m$ and $\rho_{\mathcal{K}} \le 2^{-1/(s_{\max}\ell)} < 1$.
  - Lemma 4: fixing $\varepsilon$ and a cyclic shift $t \in \mathbb{Z}/N_m\mathbb{Z}$ uniquely determines $\varepsilon'$ since $T_0 \not\cong T_1$, giving at most $N_m$ collisions per isomorphism class and $\rho_{\mathcal{K}} < 1$.
- **§4 Lemma 5 — Cycle-Orbit Closure of $\mathcal{S}$ (`PROOF.md:124–179`):**
  - Equation (1) ($r(k) = o([x^{sk}] R(x)^s)$ for $s \ge 2$) is exact using the $2L+1$ tuples $(k+t, k-t, k, \dots, k)$ and $r(k)^s \ge r(k)$.
  - Polynomial case $I = \emptyset$: $A \ne 0 \implies B \ne 0 \in x \cdot \mathbb{N}[x] \setminus \{0\} \subseteq \mathcal{S}$.
  - Infinite case $I \ne \emptyset$: pairing $M_{s, \mathbf{u}}$ with $M_{1, \mathbf{u}^{(s)}}$ aligns residue class $r_0 = s e(\mathbf{u}) \bmod D$ and gives both exact coefficientwise domination ($C(\mathbf{u}) \le C(\mathbf{u})^s$, $r_{\mathbf{u}}(k) \le r_{\mathbf{u}}(k)^s$) and $o(\cdot)$ decay (eq. (2)); splitting at $N_1 \ge \max(\{0\} \cup \{m \deg(p_0)\})$ ensures $h_0(0) = 0$ and $H_r \in \mathcal{RTN}_1$.
- **§5.1–§5.4 (`PROOF.md:187–218`):**
  - Bounded covering eq. (3) is exact (even for $n_j = 0$, since $q_0 \notin F$ prevents $\varepsilon$ in $h = 0$ runs).
  - Claim A (Fine–Wilf on overlap $o$ of length $2P_0 \ge p + q$, verifying endpoints $u_0 = u_g$ and $v_{2P_0} = v_{2P_0 - g}$) and Claim B ($|U(w)| \le (M_0 - 1)(2P_0 + 1) < M_0(2P_0 + 1) < N_0$) are exact.
  - §5.3 (Short cyclic words) and §5.4 (Case A globally periodic words, verifying $p \mid N$, primitivity of $z$, singleton-class letters via pigeonhole + Fine–Wilf, and ultimate periodicity of $I_z$) are exact.
- **§5.5 Remainder & §5.6 Conclusion (`PROOF.md:239–245`, `251–276`):**
  - DFA state-sequence decomposition (`PROOF.md:239`), singleton-letter inference for infinite $I_{\mathbf{s}, j}$ (trim DFA guarantees every repeated walk lies in a nontrivial SCC), common refinement $\mathcal{A}$ (`PROOF.md:240–244`), pairwise disjointness of boxes, $H_\pi$-orbit decomposition, cyclic stabilizer $H' \cong \mathbb{Z}/m\mathbb{Z}$, bijection $X(\mathbf{E})/H' \xrightarrow{\sim} X_{\mathcal{O}}/H_\pi$, Burnside formula, Lemma 5, Proposition 4.14(c), Compton's Theorem 1.1(b), and the Partial Unary Functions Remark (`PROOF.md:274–276`) are all sound once Condition (3) is fixed.

---

## 4. Minor Non-Blocking Polish Items

1. **VoR notation (`TARGET.md:27`, `PROOF.md:22,28,270`):** Replace `\mathcal{RT}_1^?` with `\mathcal{RT}_1^\star` to match Bell–Burris–Yeats (2012) visually.
2. **Colored module placeholder (`PROOF.md:87`):** Note in one phrase that the designated leaf $\lambda$ of a colored module $(T, \lambda)$ is an uncolored placeholder replaced by the root of $T_2$ under $M \circ T_2$.
3. **Labeled transition multigraph (`PROOF.md:96,102`):** Note that $G_{\mathcal{M}}$ is the labeled transition multigraph (so parallel edges with distinct labels count as distinct outgoing edges).
4. **Product-over-positions notation (`PROOF.md:256–257`):** Clarify that $\prod_{a \in v_j} T_a(x)$ and $\prod_{a \in p_j} T_a(x)^{c_j}$ multiply over word positions with multiplicity (e.g. $\prod_{k=1}^{|v_j|} T_{v_j[k]}(x)$).
5. **Regression test in `verify.py`:** Add a unit check in `verify.py` verifying that strengthened Condition (3) rejects fake patterns at $q_j = 0, r_j \ge 1$, short-run period overrides ($q_j = 2, r_j = 0$), and empty runs ($q_j = 0, r_j = 0$).

---

## 5. Verification, AST, Packaging & Hygiene Checks

- **Target verifier:** Ran `.venv/bin/python -B -W error -u targets/bell-dmtcs566-unary-mso-01-law/verify.py` — exit code `0`:
  ```text
  BURNSIDE_OK cases=5 necklaces=36
  FINE_WILF_OK words=512 rot_checks=4096 win_checks=36
  ORBIT_CLOSURE_OK dom_checks=39 b2_48=86
  CYCLE_GLUING_OK tests=258
  RT1_EXAMPLES_OK u1_80=37338 u2_80=5828693767968410 u3_80=668681
  ALL_CHECKS_PASSED
  ```
- **AST audit of `verify.py`:** `4952` AST nodes, `IMPORTS: []` (zero imports), `OPS: [('Add', 165), ('Mult', 39), ('Not', 1), ('Sub', 11), ('USub', 4)]`, zero floats/complex constants, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, or bitwise ops.
- **Independent zero-shared-code clean-room verification** (testing orbit-stabilizer Burnside on disjoint partition boxes for $m_E \in \{1, 2, 3, 6\}$, exhaustive Fine–Wilf Claim A + canonical decomposition across `3646` words over $\{0,1\}$ and $\{0,1,2\}$, all three Condition (3) bug witnesses + strengthened Condition (3) rejection, Lemma 5 integrality & non-identity tail decay for $m \in \{2, 3, 4, 6\}$ up to degree `160`, and colored Lemma 3.2(a) depth uniqueness across `432` parameter combinations):
  ```text
  CLEANROOM_BELL_OK box_cases=4 fw_words=3646 fw_decomp=1288 cond3_bugs_witnessed=3 strict_cond3_ok=True l5_cases=4 l32a_cases=432
  ```
- **Packaging & hygiene checks:**
  - `parse_target_md`: clean (`slug='bell-dmtcs566-unary-mso-01-law'`, non-empty flat `source:` string, `identifiers=['doi:10.46298/dmtcs.566', 'dmtcs:566', 'arxiv:1004.1128']`).
  - Zero prose leaks (`TARGET.md` only has `owner: scout-4` in YAML frontmatter; `PROOF.md` has `0` matches).
  - Balanced `$$`/`$` delimiters (`TARGET.md`: `0`/`194`; `PROOF.md`: `72`/`2266`, zero odd lines).
  - `## Scope and Non-Claims` with non-peer-reviewed / non-Lean-4 disclaimer present in both `TARGET.md:53–57` and `PROOF.md:278–282`.
  - `0` sibling targets in `targets/`; `0` `__pycache__`/`.pyc` files; `/tmp/audit2_bell` removed.

---

# Pass-2 Re-Audit (`PASS`)

- **Auditor:** `audit-2` (`auto` / Gemini Pro Next; `AUDIT.md` only edited; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date:** `2026-12-26`
- **Pass-2 Verdict:** **`PASS`**

## 1. Verification of Blocking Fix (§5.5 Condition (3), `PROOF.md:232–256`)

All three failure modes from Pass-1 are completely resolved with zero remaining gaps or newly introduced edge-case bugs:

- **Exact statement of Condition (3) (`PROOF.md:232–240`):**
  - Pattern class $\pi = \bigl((p_1, r_1, g_1), \dots, (p_t, r_t, g_t)\bigr)$ explicitly requires each $p_j \in \Gamma_1^+$ primitive of length $\le P_0$, $0 \le r_j < |p_j|$, $g_j \in \Gamma_1^+$, $1 \le t \le M_0(2P_0 + 1)$, and $\sum_{j=1}^t |g_j| \le M_0(2P_0 + 1)$ (`PROOF.md:232`).
  - Condition (3) replaces the faulty Pass-1 equivalence with the exact three-part requirement: (3a) nonempty runs $q_j |p_j| + r_j \ge 1$ for all $1 \le j \le t$, (3b) exact periodic set $S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j$, and (3c) exact canonical period words (initial window $w[i_{0,j}, i_{0,j} + 2P_0]$ has minimal period $|p_j|$ and prefix $p_j$).
  - Necessity and sufficiency verified (including $t = 1$): (3a)+(3b) force $R_1, \dots, R_t$ and $G_1, \dots, G_t$ to be the exact alternating maximal cyclic intervals of $S(w)$ and $U(w)$; (3c) plus Claim A and Euclidean division $|R_j| = q_j |p_j| + r_j$ uniquely recover $(p_j, r_j, g_j, q_j)$ for every $j$. Disjointness across distinct pattern classes $\pi$ and invariance under the exact stabilizer $H_\pi$ now hold rigorously.
- **Box-invariance on every elementary box $\mathbf{E} \in \mathcal{A}^t$ (`PROOF.md:251–256`):**
  - **(3a) (`PROOF.md:252`):** Constant on $\mathbf{E}$ because $\{0\}$ is the unique atom in $\mathcal{A}$ containing $0$ (infinite atoms have $q_j \ge T \ge N_0 \ge 1$).
  - **(3b) (`PROOF.md:253`):** Exact boundary prefix/suffix formulas for every $1 \le s \le 2P_0$ — last $s$ letters $p_\ell[(r_\ell - s + u) \bmod |p_\ell|]$ and first $s$ letters $p_\ell[u \bmod |p_\ell|]$ ($0 \le u < s$, 0-based representative in $\{0, \dots, |p_\ell| - 1\}$) — checked algebraically and computationally; bound $s \le 2P_0$ is exact because any window of length $2P_0 + 1$ starting outside $R_\ell$ enters at most $2P_0$ letters of $R_\ell$, and any window starting inside the last $2P_0$ positions of $R_\ell$ uses at most $2P_0$ trailing letters of $R_\ell$.
  - **(3c) (`PROOF.md:254`):** For infinite $E_j = P_c$, $|R_j| \ge T \ge N_0 > 2P_0 + 1$ places $w[i_{0,j}, i_{0,j} + 2P_0]$ wholly inside $p_j^{q_j}\mathrm{pref}(p_j, r_j)$ at offset $0$; since $|p_j| \le P_0$, any smaller period $d < |p_j|$ satisfies $|p_j| + d < 2P_0 + 1$, so Fine–Wilf yields a proper divisor period $g = \gcd(|p_j|, d) < |p_j|$ on the prefix $p_j$, contradicting primitivity of $p_j$. For finite singleton $E_j = \{c_j\}$, boundary-window independence from (3b) keeps $w[i_{0,j}, i_{0,j} + 2P_0]$ identical across $\mathbf{E}$.

## 2. Verification of All 4 Polish Items & Regression Tests

1. **VoR notation `\mathcal{RT}_1^\star`:** Fixed at `TARGET.md:31` and `PROOF.md:22,28,275` (`0` remaining occurrences of `RT_1^?` or `RT_1^{?}`).
2. **Colored module placeholder $\lambda$:** Clarified at `PROOF.md:87`.
3. **Labeled directed transition multigraph $G_{\mathcal{M}}$:** Clarified at `PROOF.md:94`.
4. **Explicit indexed products:** Updated at `PROOF.md:261–262` ($V_j(x) := \prod_{k=1}^{|v_j|} T_{v_j[k]}(x)$ and $Z_j(x) := \bigl(\prod_{k=1}^{|p_j|} T_{p_j[k]}(x)\bigr)^{c_j}$).
5. **Regression tests in `verify.py` (`verify_strict_cond3_regressions`, lines `690–762`):** Independently inspected and executed; confirms all 3 Pass-1 fake-pattern witnesses pass naive $S(w) = \bigcup R_j$ and are rejected by strict (3a)–(3c), while true canonical patterns pass.

## 3. Pass-2 Verifier, AST, Clean-Room & Hygiene Receipts

- **Target verifier:** `.venv/bin/python -B -W error -u targets/bell-dmtcs566-unary-mso-01-law/verify.py` — exit code `0`:
  ```text
  BURNSIDE_OK cases=5 necklaces=36
  FINE_WILF_OK words=512 rot_checks=4096 win_checks=36
  COND3_REGRESSIONS_OK rejected=3
  ORBIT_CLOSURE_OK dom_checks=39 b2_48=86
  CYCLE_GLUING_OK tests=258
  RT1_EXAMPLES_OK u1_80=37338 u2_80=5828693767968410 u3_80=668681
  ALL_CHECKS_PASSED
  ```
- **AST audit of `verify.py`:** `5722` AST nodes, `IMPORTS: []`, `OPS: [('Add', 174), ('Mult', 41), ('Not', 5), ('Sub', 11), ('USub', 4)]`, `FLOAT_COMPLEX_CONSTS: []`, `FLAGGED_NAMES: []`, `FLAGGED_CALLS: []` (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, or bitwise ops).
- **Zero-shared-code Pass-2 clean-room verification** (checking exact suffix/prefix index formulas across `840` `(p, r, P0, q, s)` cases, Fine–Wilf minimal period $= |p|$ for all `150` primitive words of length $\le P_0 \in \{1..4\}$ over $\{0,1,2\}$, and exact equivalence of (3a)–(3c) with aligned canonical decomposition + fake-pattern rejection across `96` exhaustive binary length-10 checks; `/tmp/audit2_bell_p2` deleted):
  ```text
  CLEANROOM_BELL_P2_OK suffix_checks=840 fw_prim_checks=150 equiv_checks=96
  ```
- **Packaging & hygiene:**
  - `tools/gen_index.py:parse_target_md` clean (`slug='bell-dmtcs566-unary-mso-01-law'`, `status='candidate'`, `owner='scout-4'`, non-empty flat `source:`, `identifiers=['doi:10.46298/dmtcs.566', 'dmtcs:566', 'arxiv:1004.1128']`).
  - `TARGET.md`: `58` lines, `leaks=[]`, `$$=0`, `$=196`, `odd=[]`, `## Scope and Non-Claims` (`TARGET.md:54–58`), `rt1_qmark=False`.
  - `PROOF.md`: `287` lines, `leaks=[]`, `$$=72`, `$=2406`, `odd=[]`, `## Scope and Non-Claims` (`PROOF.md:283–287`), `rt1_qmark=False`.
  - `PYCACHE: []`; no `/tmp/audit2_bell*` files remaining.
