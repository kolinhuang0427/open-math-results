# Independent Blind Adversarial Audit (#1) — `koiran-dmtcs292-pwa-entropy-computable`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T07:57:45Z`
- **Target:** `targets/koiran-dmtcs292-pwa-entropy-computable/`
- **Verdict:** **`PASS`** (0 blocking issues; 3 minor non-blocking cosmetic/editorial nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://dmtcs.episciences.org/292/pdf` (and deleted temporary directory `/tmp/aud3_koi/` upon completion) and visually inspected all 6 pages (`page_text` + `page_image`):

| Field | Verified VoR PDF | Matches `TARGET.md`? |
|---|---|---|
| Citation | Pascal Koiran, *"The Topological Entropy of Iterated Piecewise Affine Maps is Uncomputable"*, *Discrete Mathematics and Theoretical Computer Science* **4**, 2001, 351–356 | Exact match |
| Dates | `received Nov 29, 2000, accepted Dec 20, 2001.` | Exact match |
| Copyright footer (p. 1) | `1365–8050 © 2001 Maison de l’Informatique et des Mathématiques Discrètes (MIMD), Paris, France` | Confirmed (Episciences/HAL deposit license `hal-authorisation-v1`) |
| Pages & size | `6` pages (`pp. 351–356`), `56,138` bytes | Exact match |
| SHA-256 | `765ed1d36c3a8a01cafd729d69343344e47c51879669949ff15c49b1ba3d7d90` | Exact match |
| Q1 verbatim (p. 351) | *"is the topological entropy of a piecewise-affine map always a computable real number?"* (with *"Here as elsewhere we assume that the piecewise-affine map has only rational coefficients, see section 2.2."*) | Exact match |
| Q2 verbatim (pp. 351–352) | Abstract p. 351: *"conversely whether every non-negative computable real number can be obtained as the topological entropy of a piecewise affine function."* (p. 352 omits *"non-negative"*.) | Exact match (`OPEN`, not claimed) |
| Q3 verbatim (p. 351) | *"It is however still unknown whether there exists $n$ such that the nilpotency problem for saturated linear functions in dimension $n$ is undecidable."* | Exact match (`OPEN`, not claimed) |
| §2.1 Entropy definition (p. 352) | Compact metric space $(X, d)$, $X = [-1, 1]^d$, Euclidean distance, $d_n(x, y) = \max_{0 \le i \le n} d(f^i(x), f^i(y))$, natural logarithm $\ln$, $h(f) = \lim_{\varepsilon \to 0}\limsup_{n \to \infty} \ln r_n(\varepsilon)/n = \lim_{\varepsilon \to 0}\limsup_{n \to \infty} \ln s_n(\varepsilon)/n$ | Exact match (including $0 \le i \le n$ indexing) |
| §2.2 PWA definition (p. 352) | Continuous $f$ whose graph is a semilinear subset (Boolean combination of halfspaces defined by affine inequalities with rational coefficients only); no dimension bound on $d$ | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` accurately claim settlement of **Q1 (p. 351) ONLY** (`NO`, refuted at $d = 6$), explicitly leave Q2 and Q3 open, disclaim smaller dimensions $d \le 5$, cite Turing (1936) and Walters (1982, Theorem 8.6) accurately, and include the required disclaimer (*"not externally peer reviewed and not formalized in Lean 4"*).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every definition, transition, timing identity, inequality, geometric extension, topological-entropy argument, and computability reduction in `PROOF.md` was checked line by line.

### 2.1 Part I — Explicit Two-Tape Turing Machine $M$ (§§1–4)

- **Alphabet, padding, and determinism (§1.1–1.2):** $\Sigma = \{0, 1\}^7 \times \Gamma$ with $|\Gamma| = 2^k$, $b = 7 + k \ge 8$, $s_M = 2^b \ge 256$; unpadded `data` states ($B = 512$ real steps) and 4-step padded non-`data` states ($v_2 = 0$, $v_1 \in \{-1, 0, +1\}$). All error paths absorb cleanly into `dead`.
- **Decoding and head-range invariants (3a–3e):** For even $m = 2^e(2t - 1) \ge 2$, $2e \le 2^e \le m$ gives $L := m + 1 - 2e \ge 1$ unconditionally, and $m \ge 4t - 2 \implies t + 1 \le m < m + 1$ for all $t \ge 1$ (with equality $t + 1 = m$ at $m = 2, e = 1, t = 1$), so `run_U0` never hits the $M = 1$ right boundary at cell $m + 1$. Left-wall clamping at cell $1$ (`D = 1`) and early-halt flag `eh` guarantee $\mathrm{hit} = 1 \iff e \in K \text{ and } t = t_e$ (since $q_{\mathrm{init}} \neq q_{\mathrm{halt}}$).
- **Lemma 1 (Exact pause cancellation):** Verified analytically and independently: `pause_init_R` ($L$) + $2^L - 1$ increments ($\sum_{j=1}^{2^L - 1}(2v_2(j) + 1) = 3 \cdot 2^L - 2L - 3$) + final overflow clear ($L$) + 3 idle steps $= 3 \cdot 2^L$ macro-steps ($12 \cdot 2^L$ real steps), including the $L = 1$ edge case where $T = 1$ and $M = 1$ coincide on cell $m + 1$ ($1 + 1 + 1 + 3 = 6$ macro-steps, $24$ real steps).
- **Lemma 2 (Alignment, $w(m) \le 64(m+1)^2$, and $\beta_0$ computability):**
  - Exact `finish_sim` + `clean_R` alignment: for `hit = 0`, `hit0_pad` ($1$) + `clean_R` ($m + 1$) $= m + 2$; for `hit = 1`, `fin_goto_pause` ($2e + 1$) + `clean_R` ($m + 1 - 2e$) $= m + 2$ identically, with `clean_L` clearing track $E$ on $[1, 2e]$ during its leftward sweep to `$`.
  - Checked every phase upper bound for $m = 0$ ($9$ macro-steps $= 36 \le 64$), odd $m$ ($8s + 1$ macro-steps), and even $m \ge 2$ ($s \ge 3$: `extract_e_t` $\le (4e+2)s \le 2s^2$ since $2e \le m$, `build_T` $\le 6ts \le 3s^2$, `init_U0` $\le 5es + 2s + 2 \le 3s^2$ verified at $s = 3, 5$ and all $s \ge 3$, `run_U0` $\le (3s + 5)t \le 2s^2$, `finish_sim + hit0_pad + clean` $= 4s + 1 \le 2s^2$; total $\le 14s^2$ macro-steps $= 56s^2 \le 64s^2$).
  - Computable tail bound via $\sum_{k=1}^K k^2 2^{K-k} = 6 \cdot 2^K - (K^2 + 4K + 6)$ gives $\beta_0 \in (0, 384]$ computable, and exact cancellation gives $\sum_{m=0}^\infty 2^{-(m+1)} P(m) = 12\alpha \in [0, 4]$.
- **§3.1–3.2 (Lower bound, adversarial execution decomposition, and upper bound):**
  - Adversarial stress-test of arbitrary initial configurations $c \in \mathcal{C}_M$ (including stray `$` symbols on Tape 1, dirty cells beyond reached prefixes, and mid-phase starts): since `clean_L` (verifying `x_1 = $`) is the unique entry into $q_{\mathrm{data}, 0}$ and `tick_R` verifies `clean(x_1)` (which requires $D = 0$, ruling out any stray `$`) on every cell up to the first $C = 0$, any tick starting from $q_{\mathrm{data}, 0}$ at `$` that returns to $q_{\mathrm{data}, 0}$ must be a standard good tick confined to $[p^*, p^* + m + 1]$ anchored at the same cell $p^*$. Thus $R_1$ has at most $2$ `data` blocks (length $\le 2B$) and at most $2$ non-`data` segments; the $N$ consecutive good ticks increment the $(M_0 + 1)$-bit track-$C$ counter modulo $2^{M_0 + 1}$ unconditionally (even if unreached cells in $[p^* + 1, p^* + M_0 + 1]$ carry dirty work tracks); and $R_2$ never re-enters $q_{\mathrm{data}, 0}$.
  - Verified first-visit symbol-list encoding across all six items (1)–(6), exact constant exponent $M_0 + 2 + b(3B + 10)$, unary bound $|W| \le \lfloor T_{1, > M_0}/8 \rfloor$, and sign of every residual coefficient via $B = 512 > 384 + 4 \implies \gamma_{M_0, F} > 1/2 > 1/4$ and $\eta_{M_0, F} > b/2 > b/4 \ge 2 > 1/8$.
- **§4 (Lemma 3 & Corollary 4):** Base-4 decoding margin $1/3 + 1/8 = 11/24 < 1/2 < 7/8 = 1 - 1/8$ gives $\alpha \equiv_T K \equiv_T 0'$; computable nonincreasing upper sequence $u_s \cdot \frac{bB}{B + \beta_s + 12q_s} \searrow H_e(M)$ establishes right-c.e. ($\Pi^0_1$), Turing equivalence to $0'$, uncomputability, and irrationality.

### 2.2 Part II — Continuous Rational Piecewise-Affine Embedding in $d = 6$ (§§5–7)

- **§5.1 (Cantor encoding $\Phi$ and box map $\Theta$):** For $B_Q = 2q_M - 1 \ge 3$ and $R = 2s_M - 1 \ge 511$, Cantor tail maximum is $\sum_{k=1}^\infty 2(s_M - 1)/R^{k+1} = 1/R$, so $C_{s_M} \subseteq \bigcup_a I_a$. Verified all three move formulas $\mu_i \in \{0, +1, -1\}$ both for Cantor conjugacy $\Phi \circ M = \Theta \circ \Phi$ and for range containment $\Theta(B) \subseteq [0, 1]^5$ across all box corners (including the tight extreme $d_i = c_i = s_M - 1, \hat{y}_i = 1 \implies y_i' = (R - 1)/R + R/R^2 = 1$).
- **§5.2 (5D Freudenthal triangulation):** Every grid vertex of the $B_Q R^4$ cubical grid has even/odd coordinates partitioning uniquely into the closed boxes of $A_{\mathrm{dom}}$. On every shared facet ($u_i = 1$ vs $u_i' = 0$) and lower-dimensional grid face, the Freudenthal total-order simplices induce identical triangulations with matching barycentric weights (vanishing off the face), guaranteeing global continuity, range $[0, 1]^5$, exact reproduction of $\Theta$ on every box $B \subseteq A_{\mathrm{dom}}$, and rational semilinearity.
- **§5.3 (Trap coordinate & Koiran §2.2 semilinearity):** $b_c$ and $g(v) \in [0, 1]$ are continuous, rational PWA, with $g(v) = 0 \iff v \in A_{\mathrm{dom}}$. Pointwise $\min$/$\max$ splits each rational polyhedral piece along finitely many rational hyperplanes, so the graph of $F : [0, 1]^6 \to [0, 1]^6$ is a finite union of closed rational convex polyhedra (rational semilinear per Koiran §2.2).
- **§6.1 (Lower bound):** On $\Phi(\mathcal{C}_M) \times \{0\}$, $F(v, 0) = (\Theta(v), 0)$; separation $\delta_0 = \frac{1}{2}\min(1/B_Q, 1/R)$ yields $s_n(\delta_0, F) \ge |T_{n+1}(M)|$, matching Koiran's $0 \le i \le n$ convention and giving $h_{\mathrm{top}}(F) \ge H_e(M)$.
- **§6.2–6.3 (Non-wandering set & Variational Principle):** Verified all three wandering-neighborhood constructions for $[0, 1]^6 \setminus Y$:
  - $0 < e_0 < 1$: $2(e_0 - \delta) \ge \frac{5}{3}e_0 > \frac{7}{6}e_0 \ge e_0 + \delta$ and $e_0 + \delta < 1$;
  - $e_0 = 1, v_0 \neq 0$: $\eta = \|v_0\|_\infty/2 \le 1/2 \implies 1 - \eta \ge 1/2 \implies s_1 = 1$, $\|v_1\|_\infty \le 1 - s < \eta < \|w'\|_\infty$, and $v_t = 0$ for $t \ge 2$;
  - $e_0 = 0, v_0 \notin A_\infty$: minimal exit time $k \ge 0$ precludes periodicity on $1 \le t \le k$, and continuity + monotonicity separates $F^t(U)$ from $U$ for all $t \ge 1$.
  - Preimage disjointness $\{F^{-n}(U)\}_{n \ge 0}$ holds without invertibility; second-countability gives $\mu(Y) = 1$ for every $F$-invariant Borel probability measure $\mu$; Walters (1982, Theorem 8.6) applies to arbitrary continuous self-maps of compact metric spaces, yielding $h_{\mathrm{top}}(F) \le h_{\mathrm{top}}(F|_Y) \le h_{\mathrm{top}}(\Theta|_{A_\infty})$.
- **§6.4 (Lemmas 5 & 6):** Verified the inductive representation in Lemma 5 for non-Cantor orbits in $A_\infty$, including exact telescoping tail bound $\sum_{r=2}^K (R - 1)R^{-r} + R^{-K} = 1/R$ at extreme boundary remainders $\zeta_t, \eta_t = 1$, and discrete-IVT injectivity $|\mathcal{T}_{n+1}(M)| \le s_M^2 |T_{n+1}(M)|$ (including the $L_i = 0$ boundary case). Verified Lemma 6's exact telescoping invariants $\Delta x_i^{(t)} R^{p_i(t)}$ and $\Delta y_i^{(t)} R^{-p_i(t)}$ across all $\mu_i \in \{-1, 0, +1\}$, giving Euclidean bound $\sqrt{(\varepsilon/3)^2 + 4(\varepsilon/9)^2} = (\sqrt{13}/9)\varepsilon < \varepsilon$ ($13 < 81$) and $h_{\mathrm{top}}(\Theta|_{A_\infty}) \le H_e(M)$.
- **§7 (Conjugation to $[-1, 1]^6$):** $\psi(z) = 2z - \mathbf{1}$ is a rational affine bijection scaling Euclidean distances by $2$, so $\widetilde{F} = \psi \circ F \circ \psi^{-1} : [-1, 1]^6 \to [-1, 1]^6$ is continuous, rational PWA, and satisfies $h_{\mathrm{top}}(\widetilde{F}) = h_{\mathrm{top}}(F) = H_e(M)$.

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/koiran-dmtcs292-pwa-entropy-computable/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] open_calls=1 nodes=12112
CLEAN_KOIRAN01_PWA_Q1_OK max_w_m=0 max_w=36 conj_cases=825 freudenthal=120 facets=24 nw_checks=13 inj_checks=8736
ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `1,275` lines, `12,112` AST nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `0` float/complex constants, `1` `open(...)` call (line `36`, read-only self-audit), and `0` forbidden tokens/leaks.

### 3.2 Independent Zero-Shared-Code Clean-Room Script

Wrote and executed an independent clean-room script (`/tmp/aud3_koi/clean_koiran_audit3.py`, using Python `fractions.Fraction` and an independent 8-track TM + 5D Freudenthal + 6D trap implementation; deleted before completion) verifying:
- exact `pause` timing $12 \cdot 2^L$ real steps for $L = 1..10$ (including $L = 1$);
- full ticks $m = 0..24$ with left-wall clamping, exact `hit=1` vs `hit=0` alignment ($12 \cdot 2^{m + 1 - 2e}$ at $e = 1, 2, 3, 4$, including $L = 1$ at $m = 2, 4$), and $8m + 12 \le w(m) \le 64(m+1)^2$;
- adversarial stray-`$` dirty-tape runs confirming `dead` termination after good ticks and the 2-`data`-block $R_1$ prefix bound;
- `10,080` corner range checks $\Theta(B) \subseteq [0, 1]^5$ across all $32$ corners and all $9$ move pairs for $s_M \in \{2, 3\}$;
- global 5D Freudenthal continuity across all $5$ coordinate-direction shared facets and codimension-2 shared 3-faces plus exact box reproduction;
- $F(p^*) = p^*$, $\widetilde{F}((-1, -1, -1, -1, -1, 1)) = (-1, -1, -1, -1, -1, 1)$, explicit Case 3 escaping orbit at $k = 1$, and exact Lemma 5/6 telescoping identities for non-Cantor orbits at the extreme boundary remainder `1`.

Exact verbatim clean-room stdout (`2026-12-27T07:57:45Z`, exit `0`):

```text
CLEAN_ROOM_AUDIT3_PASS pause_L=1..10 ticks_m=0..24 max_ratio=36/1@m=0 align_L1_ok=True stray_dollar_ok=True corners=10080 facet_checks=13 lemma5_6_boundary_ok=True tail_sq=13/81
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` leaks, `0` `notes/` or `#seq` refs, `2` fenced backticks (even), `130` inline backticks (even), `82` unescaped `$` (even, both raw and backtick-stripped), `0` lines with odd unescaped `$`.
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, `2` fenced backticks (even), `2,534` unescaped `$` raw / `2,530` backtick-stripped (both even; `0` lines with odd unescaped `$`), `7` properly escaped `\$` sentinel symbols, and `4` inline-code occurrences of `` `x_1 = $` ``.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

### Blocking Issues
- **None (`0`).**

### Non-Blocking Minor Nits (Purely Cosmetic)
1. **Line-number citation of `"floats"` in `verify.py`:** `TARGET.md` (line `52`) and `PROOF.md` (line `314`) describe the prose word `"floats"` in `verify.py` as *"in the module docstring at line `1`"*; the module docstring starts at line `1`, while the word `"floats"` itself is on line `27` (lines `42` and `55` for `ast_self_audit` are exact).
2. **Endpoint wording in Lemma 5 (`PROOF.md` line `279`):** *"the coordinate lies strictly inside the closed interval $I_{c_{t+1}^{(i)}(\cdot)}$"* can touch the closed endpoints $2a/R$ or $(2a+1)/R$ when $\zeta_{t+1}$ or $\eta_{t+1} \in \{0, 1\}$. Since the closed intervals $I_a$ are pairwise disjoint, endpoint membership still uniquely forces the digit with zero mathematical gap.
3. **$\mathbb{R}^6 \to \mathbb{R}^6$ extension note:** Koiran §2.2 defines piecewise-affine functions on $\mathbb{R}^p \to \mathbb{R}^q$ before restricting iteration to $[-1, 1]^d$; $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ extends trivially to a continuous rational piecewise-affine map $\mathbb{R}^6 \to \mathbb{R}^6$ via $\widetilde{F} \circ \sigma$ (componentwise saturation $\sigma(x) = \max(-1, \min(1, x))$).

---

## 5. Final Verdict

**`PASS`** — The refutation of Koiran (2001) Question 1 (`NO`, explicit continuous rational piecewise-affine map $\widetilde{F} : [-1, 1]^6 \to [-1, 1]^6$ with right-c.e. $\Pi^0_1$, $\equiv_T 0'$, uncomputable, irrational topological entropy) is mathematically complete, self-contained, faithfully aligned with the canonical VoR definitions and scope, and independently verified.
