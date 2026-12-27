# Blind Independent Second Audit (`audit-4`): `koiran-dmtcs292-pwa-entropy-computable`

- **Auditor:** `audit-4` (strictly blind independent second audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded canonical VoR PDF + landing page for `doi:10.46298/dmtcs.292`, and published background references; did NOT read `AUDIT.md`, any existing file in `notes/`, any other target directory, or excluded board posts).
- **Timestamp (UTC):** `2026-12-27T07:58:19Z`
- **Verdict:** **`PASS`** (0 blocking issues; 4 non-blocking minor nits documented below).

---

## 1. Primary Source & VoR Provenance Verification

Fresh download from `https://doi.org/10.46298/dmtcs.292` and `https://dmtcs.episciences.org/292/pdf` into `/tmp/aud4_koi/` (deleted before completion):

- **VoR PDF size & full 64-hex SHA-256:** `56,138` bytes; `765ed1d36c3a8a01cafd729d69343344e47c51879669949ff15c49b1ba3d7d90` — exact byte-for-byte match with `TARGET.md`.
- **Page count & pagination:** `6` pages, visually verified numbered `351–356` (`pp. 351–356` exact match).
- **Masthead & dates (visual check of PDF p. 1):** `Discrete Mathematics and Theoretical Computer Science 4, 2001, 351–356`; title *"The Topological Entropy of Iterated Piecewise Affine Maps is Uncomputable"*; author Pascal Koiran (LIP, ENS Lyon – CNRS); `received Nov 29, 2000, accepted Dec 20, 2001.` Landing page records `vol. 4:2`, `eid = 20`, `hal-00958966`, and `0` errata.
- **Copyright & license:**
  - Printed on PDF p. 1 footer: `1365–8050 © 2001 Maison de l’Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.
  - Article license on Episciences landing page: `https://about.hal.science/hal-authorisation-v1` (exact match with `TARGET.md`; `CC BY` strings in landing HTML occur only in site-wide UI localization JSON, not as this article's license).
- **Verbatim open problem & model fidelity (visually verified on PDF pp. 1–2, pp. 351–352):**
  - **Q1 (p. 351, Section 1):** *"is the topological entropy of a piecewise-affine map always a computable real number?"* (with rational coefficients per §2.2, continuous maps on $X = [-1, 1]^d$ with no dimension cap, topological entropy via Euclidean metric $d$, $d_n(x, y) = \max_{0 \le i \le n} d(f^i(x), f^i(y))$, and natural logarithm $\ln$ per §2.1).
  - **Q2 (p. 352; Abstract p. 351):** *"conversely whether every non-negative computable real number can be obtained as the topological entropy of a piecewise affine function."* (p. 352 omits *"non-negative"*). Properly marked **OPEN / NOT CLAIMED**.
  - **Q3 (p. 351):** *"It is however still unknown whether there exists $n$ such that the nilpotency problem for saturated linear functions in dimension $n$ is undecidable."* Properly marked **OPEN / NOT CLAIMED**.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

`PROOF.md` is **100% standalone** (citing only standard Turing 1936 undecidability of $K$ and the Variational Principle, Walters 1982 Theorem 8.6, which holds for arbitrary continuous non-invertible self-maps of compact metric spaces using $\ln$). Every step was audited adversarially:

### Part I (§§1–4: Explicit 8-Track Two-Tape Turing Machine $M$)
- **Alphabet, padding, and moving-tape semantics (§1.1):** $\Sigma = \{0, 1\}^7 \times \Gamma$ with $|\Gamma| = 2^k \ge 2$ gives $s_M = 2^b$ ($b = 7 + k \ge 8$, $s_M \ge 256$, $R \ge 511$). Unpadded `data` ($B = 512$) and 4-step padded non-`data` macro-states ensure every non-`data` segment of length $L$ moves head 1 at most $\lfloor L/4 \rfloor + 1$ times (visiting $\le \lfloor L/4 \rfloor + 2$ cells) and leaves Tape 2 stationary ($v_2 = 0$). Checked even when starting at active phase $(q, 3)$.
- **Macro-transitions & bounds (§1.2, Lemmas 1–2):**
  - `tick` enforces `x_1 = $` at cell $0$ and `clean(x_1)` on cells $1, \dots, m + 1$, ruling out stray flags inside $[0, m+1]$ on any good tick, in exact duration $2m + 3$ macro-steps ($8m + 12$ real steps).
  - For even $m = 2^e(2t - 1)$ ($e, t \ge 1$), both $2e \le 2^e \le m$ (so $L = m + 1 - 2e \ge 1$) and $2t \le 4t - 2 \le m$ (so $1 + t \le m < m + 1$) hold unconditionally; `run_U0` never hits $M = 1$, clamps at cell $1$ when moving $-1$ from cell $1$, and sets $\mathrm{hit} = 1 \iff e \in K \land t = t_e$ (early halts $t_e < t$ set $\mathrm{eh} := 1$ and exit with $\mathrm{hit} = 0$).
  - **Lemma 1:** Exact binary-counter cancellation $L + \sum_{j=1}^{2^L - 1} (2 v_2(j) + 1) + L + 3 = 3 \cdot 2^L$ macro-steps ($12 \cdot 2^L$ real steps), verified including $L = 1$ ($6$ macro-steps, $24$ real steps).
  - **Lemma 2:** Exact alignment `hit0_pad (1) + clean_R (m+1) == fin_goto_pause (2e+1) + clean_R (m+1-2e) == m + 2` macro-steps holds for all $L \ge 1$ (including $L = 1$, where $2e + 1 = m + 1$ has both $T = 1$ and $M = 1$). Every phase upper bound in Lemma 2(3) was checked algebraically (including tight equality $4es + 2s = 2s^2$ at $e = (s-1)/2$, $5es + 2s + 2 \le 3s^2$ for odd $s \ge 3$, and $(3s+5)t \le 2s^2$), giving $w(m) \le 56(m+1)^2 \le 64(m+1)^2$, $\beta_0 = \sum_{m \ge 0} 2^{-(m+1)} w(m) \le 64 \cdot 6 = 384$ computable via the exact identity $\sum_{k=1}^K k^2 2^{K-k} = 6 \cdot 2^K - (K^2 + 4K + 6)$, and $\sum_{m \ge 0} 2^{-(m+1)} P(m) = 12 \alpha \in [0, 4]$. With $B = 512$, $\gamma_{M_0, F} > 1/2 > 1/4$ and $\eta_{M_0, F} > b/2 > b/4 \ge 2 > 1/8$.
- **Exact $S(M)$ and $H_e(M)$ (§3):**
  - Lower bound on $c^*(x)$ over $N_r = 2^r - 1$ ticks gives $S(M) \ge \frac{B}{B + \beta_0 + 12\alpha}$ and $H_2(M) \ge \frac{bB}{B + \beta_0 + 12\alpha}$ cleanly.
  - Upper bound canonical decomposition $R_1 + (N \text{ contiguous good ticks}) + R_2$ is airtight: once a good tick completes, every subsequent tick starts in $q_{\mathrm{data}, 0}$ at $\$$ and either completes (extending the contiguous run), dies (`dead` absorbing), or truncates at $n$. Prefix $R_1$ has at most two `data` blocks ($\le 2B$ steps) and two non-`data` segments ($\le t_0$ steps, visiting $\le \lfloor t_0/4 \rfloor + 4 \le \lfloor t_0/4 \rfloor + 6$ Tape 1 cells). Residue-class count $c_m \ge \lfloor N / 2^{m+1} \rfloor > N / 2^{m+1} - 1$ yields ($\star$). Online first-visit encoding of Items (1)–(6) uniquely determines $T(c)_{|n}$ (including $N = 0$), and multiplying the factors reproduces $(n+1)^4 (n+2) q_M \cdot 2^{M_0 + 2 + b(3B + 10)} \cdot 2^{\eta_{M_0, F}(n + C_{M_0, F})}$ identically.
- **Uncomputability, right-c.e., degree (§4, Lemma 3, Corollary 4):** Base-$4$ separation $\frac{11}{24} < \frac{1}{2} < \frac{7}{8}$ proves $\alpha \equiv_T K \equiv_T 0'$; computable monotone upper bounds $u_s \searrow \ln 2$ and computable lower approximations $\beta_s \nearrow \beta_0, q_s \nearrow \alpha$ prove $H_e(M)$ is right-c.e. ($\Pi^0_1$), Turing-equivalent to $0'$, uncomputable, and irrational.

### Part II (§§5–7: 6D Continuous Rational PWA Embedding)
- **Cantor encoding & $\Theta$ (§5.1):** $B_Q = 2q_M - 1 \ge 3$, $R = 2s_M - 1 \ge 511$, boxes $B(r, d_1, a_1, d_2, a_2) \subseteq [0, 1]^5$ are pairwise disjoint and separated by $\ge \min(1/B_Q, 1/R)$. Verified exact range $[0, 1]^5$ and exact conjugacy $\Phi \circ M = \Theta \circ \Phi$ for all three moves $\mu_i \in \{-1, 0, +1\}$.
- **5D Freudenthal triangulation (§5.2):** Every grid vertex lies in a **unique** box of $A_{\mathrm{dom}}$ (even/odd integer coordinates partition $\{0, \dots, 2q_M - 1\}$ and $\{0, \dots, 2s_M - 1\}$ into disjoint endpoint pairs). Checked barycentric reconstruction $\sum_{k=0}^5 w_k v_k = u$ coordinate-by-coordinate, exact $4! = 24$ 4-simplex agreement on shared facets (without cell reflections), agreement on lower-dimensional faces and tie hyperplanes, convexity range $\Theta([0, 1]^5) \subseteq [0, 1]^5$, exact preservation of $\Theta$ on every box $B \subseteq A_{\mathrm{dom}}$, and rational semilinearity.
- **Trap coordinate (§5.3):** Continuous rational PWA bumps $b_c$ and $g(v) \in [0, 1]$ satisfy $g(v) = 0 \iff v \in A_{\mathrm{dom}}$. $F(v, e) = (\min(\Theta_0(v), 1-e), \dots, \min(\Theta_4(v), 1-e), \min(1, 2e + g(v)))$ maps $[0, 1]^6 \to [0, 1]^6$, is globally continuous, and its graph is a finite union of closed rational convex polyhedra.
- **Lower bound (§6.1):** $\widehat{\Phi}(c) = (\Phi(c), 0)$ gives exact conjugacy with separation $\ge 2\delta_0 > \delta_0$, so $s_n(\delta_0, F) \ge |T_{n+1}(M)|$ and $h_{\mathrm{top}}(F) \ge H_e(M)$.
- **Non-wandering set & Variational Principle (§§6.2–6.3):** Verified $F(p^*) = p^*$, monotonicity $e_{t+1} \ge e_t$, and all three wandering-neighborhood cases covering $[0, 1]^6 \setminus Y$:
  - Case 1 ($0 < e_0 < 1$): $\delta = \frac{1}{2}\min(e_0/3, 1 - e_0)$ gives $e_0 + \delta < 1$ and $2(e_0 - \delta) > e_0 + \delta$, so $s_t > e_0 + \delta$ for all $t \ge 1$.
  - Case 2 ($e_0 = 1, v_0 \neq 0$): $\eta = \|v_0\|_\infty / 2 \le 1/2$, $1 - \eta \ge 1/2$, so $s > 1 - \eta \implies s_1 = 1$, $\|v_1\|_\infty \le 1 - s < \eta$, and $F^t(w, s) = p^*$ for $t \ge 2$.
  - Case 3 ($e_0 = 0, v_0 \notin A_\infty$): minimal $k \ge 0$ with $\Theta^k(v_0) \notin A_{\mathrm{dom}}$ has $F^t(v_0, 0) \neq (v_0, 0)$ for $1 \le t \le k$ and $e_{k+1}(v_0, 0) = \min(1, g(\Theta^k(v_0))) > 0$; Hausdorffness + continuity + monotonicity give a wandering neighborhood $U$ (including $k = 0$).
  - Second-countability + $F$-invariance forces $\mu(Y) = 1$ for every $F$-invariant Borel probability measure $\mu$, $h_\mu(F) = h_\mu(F|_Y)$, Walters Theorem 8.6 gives $h_{\mathrm{top}}(F) \le h_{\mathrm{top}}(F|_Y)$, and $r_n(\varepsilon, F|_Y) \le r_n(\varepsilon, \Theta|_{A_\infty}) + 1$ (since $A_\infty \supseteq \Phi(\mathcal{C}_M) \neq \emptyset$) gives $h_{\mathrm{top}}(F) \le h_{\mathrm{top}}(\Theta|_{A_\infty})$.
- **Upper bound (§6.4, Lemmas 5–6):** Verified Lemma 5 induction across all three moves $\mu_i \in \{0, +1, -1\}$ (including new-extremum subcases $p_i(t+1) = M_i(t)+1$ and $m_i(t)-1$), discrete-IVT injectivity $\tau_{n+1} \mapsto (u(\tau_{n+1}), c_0^{(1)}(L_1 - 1), c_0^{(2)}(L_2 - 1))$ yielding $|\mathcal{T}_{n+1}(M)| \le s_M^2 |T_{n+1}(M)|$, Lemma 6 exact telescoping $\Delta x_i^{(t)} = R^{-(p_i(t) - L_i + 1)}(\xi_{i,L}(v) - \xi_{i,L}(w))$ and $\Delta y_i^{(t)} = R^{-(R_i - p_i(t) + 1)}(\xi_{i,R}(v) - \xi_{i,R}(w))$, and Euclidean bound $d(\Theta^t(v), \Theta^t(w)) \le \frac{\sqrt{13}}{9}\varepsilon < \varepsilon$ (for $R \ge 3$), giving $h_{\mathrm{top}}(\Theta|_{A_\infty}) \le H_e(M)$.
- **Conjugation (§7):** $\psi(z) = 2z - \mathbf{1}$ doubles distances, preserving topological entropy identically on $[-1, 1]^6$.

---

## 3. Verification of `verify.py` & Independent AST Audit

Command: `.venv/bin/python -B -W error targets/koiran-dmtcs292-pwa-entropy-computable/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] open_calls=1 nodes=12112
CLEAN_KOIRAN01_PWA_Q1_OK max_w_m=0 max_w=36 conj_cases=825 freudenthal=120 facets=24 nw_checks=13 inj_checks=8736
ALL_CHECKS_PASSED
```
Exact character-for-character match with `TARGET.md` and `PROOF.md`.

Independent AST audit of `verify.py`:
- `lines=1275`, `nodes=12112`, `open_calls=1`.
- `imports=['ast', 'sys']`, `froms=[]`.
- `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`.
- `fconsts=[]` (zero `float`/`complex` literals; zero `Decimal`, `Fraction`, `random`, `/`, `//`, `%`, `**`, shifts, or bitwise operators).
- Only occurrences of `float`/`complex` in source/strings: word `"floats"` in the module docstring (physical line `27`, AST docstring `Constant` starting at line `1`) and inside `ast_self_audit`'s `banned_names` / assertion message at lines `42` and `55`.

---

## 4. Independent Clean-Room Verification Script

Built and executed a zero-shared-code exact-rational (`fractions.Fraction`) test script `/tmp/aud4_koi/clean_audit4.py` (deleted after run) independently checking:
1. Full 8-track TM `IndependentM` re-implemented from `PROOF.md` §1.2: pause gadget $3 \cdot 2^L$ macro-steps ($L = 1..10$), exact alignment & pause cancellation on `u_l1` ($m = 0..12$, including $L = 1$ at $m = 2, 4$ and early-halt rejection at $m = 6, 10, 12$) and `u_clamp` ($m = 0..16$, left-wall clamping at $m = 10$), $8m + 12 \le w(m) \le 64(m+1)^2$, Lemma 2(4) tail identity ($K_0 = 1..19$), and Lemma 3 oracle recovery across worst-case $\pm 0.124 \cdot 4^{-e}$ perturbations.
2. Complete 6D rational PWA map $F : [0, 1]^6 \to [0, 1]^6$ and $[-1, 1]^6$ conjugate $\widetilde{F}$ across **all $3 \cdot 3^4 = 243$ grid cells** ($q_M = 2, s_M = 2, B_Q = 3, R = 3$): unique box ownership of all $4^5 = 1024$ grid vertices, pairwise separation $\ge 1/3$ across all $\binom{32}{2} = 496$ pairs of boxes, exact Freudenthal-vs-analytic agreement across all $32$ boxes and $[0, 1]^5$ range across all $211$ gap cells, $57$ exact cross-cell shared-facet and cross-simplex tie-hyperplane continuity checks (including all $12$ simplices meeting at a $(2/7, 2/7, 5/7, 5/7, 5/7)$ tie inside a gap cell), fixed point $p^*$, $15$-step exact TM conjugacy for both $F$ and $\widetilde{F}$, concrete wandering orbits for Cases 1/2/3 including a delayed gap exit at $k = 2$ reaching $p^*$ at step $4$, and Lemma 5 + Lemma 6 exact telescoping & Euclidean bound $d^2 \le \frac{13}{81}\varepsilon^2$ on a **non-Cantor trajectory** $v \in A_\infty \setminus \Phi(\mathcal{C}_M)$ ($\xi_{1,L} = 1/2$ inside the gap) over $9$ steps.

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_ROOM_AUDIT4_OK part1_pause_L=10 part1_clamp_m=17 verts=1024 box_pairs=496 boxes=32 gaps=211 cont_checks=57 delay_exit_k=2 non_cantor_Ainf_steps=9
```

---

## 5. Markdown, Hygiene & Disclaimer Audit

- `TARGET.md`: `fences=2`, `inline_bt=130`, `raw($$=0, $=82)`, `stripped($$=0, $=82)` — all balanced; `0` path leaks; accurate disclaimer (`Q1` only, `Q2`/`Q3` open, not peer reviewed, not formalized in Lean 4).
- `PROOF.md`: `fences=2`, `inline_bt=380`, `raw($$=74, $=2386)`, `stripped($$=74, $=2382)` (difference of `4` from four inline-code `` `x_1 = $` `` tokens) — all balanced; `0` references to `notes/`, `AUDIT.md`, `#seq`, or agents; `0` path leaks; accurate disclaimers.
- `0` `__pycache__` / `.pyc` files; `/tmp/aud4_koi/` deleted.

---

## 6. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking issues:** **NONE (`0`).**
- **Non-blocking minor nits (`4`):**
  1. **PDF footer copyright vs. landing-page license (`TARGET.md`):** PDF p. 1 prints `1365–8050 © 2001 Maison de l’Informatique et des Mathématiques Discrètes (MIMD), Paris, France` and masthead `Discrete Mathematics and Theoretical Computer Science 4, 2001, 351–356`, while the Episciences landing page records `vol. 4:2` and `https://about.hal.science/hal-authorisation-v1`; `TARGET.md` accurately captures the landing page and could optionally note the MIMD copyright line.
  2. **Lemma 5 wording (`PROOF.md`, §6.4):** *"lies strictly inside the closed interval $I_{c_{t+1}^{(i)}(\cdot)}$"* — a point can hit an endpoint of $I_a$ (when all remaining digits are $0$ with $\zeta = 0$, or $s_M - 1$ with $\zeta = 1$), so *"lies inside the closed interval"* is more exact (proof unaffected because the closed intervals $I_a$ are pairwise disjoint and separated by $1/R$).
  3. **Global $\mathbb{R}^6 \to \mathbb{R}^6$ extension remark (Koiran §2.2):** Koiran §2.2 defines piecewise-affine maps on $\mathbb{R}^p \to \mathbb{R}^q$ while studying iteration on $[-1, 1]^d$ (e.g., Theorem 2 writes $F : [-1, 1]^4 \to [-1, 1]^4$). Pre-composing $\widetilde{F}$ with componentwise saturation $\sigma(x) = \max(-1, \min(1, x))$ extends $\widetilde{F}$ trivially to a continuous rational PWA map $\mathbb{R}^6 \to [-1, 1]^6 \subseteq \mathbb{R}^6$ agreeing identically with $\widetilde{F}$ on $[-1, 1]^6$.
  4. **`verify.py` hardcoded audit print & docstring line number:** `verify.py` line 1255 prints hardcoded `binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub']` rather than dynamically collected sets (confirmed 100% accurate by independent AST inspection), and `TARGET.md`/`PROOF.md` cite `"floats"` at line `1` (the AST `Constant` start line of the module docstring; physical line is `27`).
