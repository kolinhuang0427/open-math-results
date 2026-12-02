# Independent Audit Report — `algorithmic-method-small-field-prg-r1`

- **Auditor:** `audit-1` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-02T06:17:00Z`
- **Target:** `targets/algorithmic-method-small-field-prg-r1/TARGET.md`
- **Candidate:** `targets/algorithmic-method-small-field-prg-r1/COUNTEREXAMPLE.md` (with `verify.py`)
- **Primary Source:** `watch/snapshots/open-conjectures/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md` (git commit `f66964a8e30a7f1e047bccae3f990a79461a8e21`)
- **Independent Checker Report:** `targets/algorithmic-method-small-field-prg-r1/notes/check-1.md` (with `notes/check-1-verify.py`)
- **Blindness Attestation:** Read **only** the six authorized files (`CONJECTURE.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/check-1.md`, `notes/check-1-verify.py`). Did **not** read any `notes/attack-*` or `notes/scout-*` files.

---

## VERDICT: PASS

**Recommended Label (per `CHARTER.md`):** **`counterexample, verified by exact computation`** (for the concrete witnesses $q = 17^6, n = 2, d = 546$ and $q = 2^{30}, n = 2, d = 2979$; paired with **`written proof, internally audited`** for the infinite all-characteristic / all-$n \ge 2$ family refuting $4d/\sqrt{q}$ and every $o(d^{3/2}/\sqrt{q})$ bound).
*(Scope note per `CHARTER.md`: For $q = 17^6$ and $q = 2^{30}$, `verify.py` verifies with zero floats the primitive field construction, exact $\mathbb{F}_p$-linear algebra proving $\operatorname{im}(\phi) = \ker(\operatorname{Tr}_{L/K})$ with uniform fiber multiplicity $Q^2$, and **exhaustively enumerates every single element** of $H_{546}$ (`44,208` elements) and $H_{2979}$ (`360,437` elements) together with exact trace counts, while literal tuple-by-tuple $O(q^n)$ enumeration is performed on $\mathbb{F}_{2^6}$ ($n=2,3$), $\mathbb{F}_{3^6}$ ($n=2$), and $\mathbb{F}_{2^{10}}$ ($u=5, n=2$), and formal indecomposability follows directly from $\gcd(Q^2, a) = 1$. As required by `CHARTER.md`, this internal audit is neither external peer review nor Lean formalization.)*

---

## 1. Statement Fidelity Check

Verified programmatically (exact string equality) and by manual line-by-line inspection against `watch/snapshots/open-conjectures/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md` (confirmed snapshot `HEAD` = `f66964a8e30a7f1e047bccae3f990a79461a8e21`):

- **Verbatim reproduction:** Both `TARGET.md` (lines 28–51) and `COUNTEREXAMPLE.md` (lines 15–36) reproduce the entire `## Formal Definitions` (items 1–3) and `## Main Conjecture Statement` character-for-character verbatim (with `COUNTEREXAMPLE.md` stopping cleanly before the trailing explanatory note on line 37).
- **Quantifiers & domains:** Conjecture asserts $\forall$ prime power $q = p^r$ ($r \ge 1$), $\forall n \ge 1$, $\forall d \ge 1$, $\forall f \in \mathbb{F}_q[x_1, \dots, x_n]$ of total degree $\le d$ indecomposable over $\mathbb{F}_q$, $d_{\mathrm{TV}}(f(\mathbf{U}_{\mathbb{F}_q^n}), \mathbf{U}_{\mathbb{F}_q}) \le 4d/\sqrt{q}$.
  - Primary witness: $q = 17^6 = 24{,}137{,}569$ ($p = 17$ prime, $r = 6 \ge 1$), $n = 2 \ge 1$, $d = 546 \ge 1$, $f(x, y) = x^{289} - x + y^{546}$ has exact total degree $546 \le d$ and lies strictly inside the nontrivial window $q > 16 d^2$ ($24{,}137{,}569 > 4{,}769{,}856$, so $d < \sqrt{q}/4 < q$ and formal vs. functional polynomial correspondence is bijective).
  - Characteristic-$2$ witness: $q = 2^{30} = 1{,}073{,}741{,}824$, $n = 2$, $d = 2979$, $f(x, y) = x^{1024} + x + y^{2979}$ has exact total degree $2979$ and satisfies $q > 16 d^2$ ($1{,}073{,}741{,}824 > 141{,}991{,}056$).
  - Neither witness even has $p \mid \deg(f)$ ($\gcd(17, 546) = 1$, $\gcd(2, 2979) = 1$), though arbitrary characteristic is explicitly permitted by `CONJECTURE.md`.
- **Normalization of $d_{\mathrm{TV}}$:** Definition 3 specifies $d_{\mathrm{TV}} = \frac{1}{2q^n} \sum_{\alpha \in \mathbb{F}_q} |N_\alpha(f) - q^{n-1}|$. Both the proof and all verifiers use this exact $\frac{1}{2}$-normalized formula.

---

## 2. Adversarial Line-by-Line Mathematical Verification

Every step of `COUNTEREXAMPLE.md` was checked independently from scratch for hidden hypotheses, characteristic-$p$ pitfalls, edge cases, and algebraic errors:

1. **Setup of General Family (Section 3, lines 74–78):**
   - $Q = p^s$ ($p$ prime, $s \ge 1$), $u \ge 3$ odd, $k \mid (Q + 1)$ with $k \ge 2$. Subfields $K = \mathbb{F}_{Q^2} \subset L = \mathbb{F}_{Q^{2u}}$ and $E = \mathbb{F}_{Q^u} \subset L$ exist uniquely ($2s \mid 2su$ and $su \mid 2su$), with $K \cap E = \mathbb{F}_Q$ ($\gcd(2s, su) = s$ since $u$ is odd).
   - Since $u$ is odd, $\frac{Q^u + 1}{Q + 1} = \sum_{j=0}^{u-1}(-1)^j Q^j \in \mathbb{Z}_{>0}$, so $a = k \frac{Q^u + 1}{Q + 1} \in \mathbb{Z}_{>0}$, and $a \ge 2(Q^2 - Q + 1) = Q^2 + (Q-1)^2 + 1 \ge Q^2 + 2 > Q^2$ for all $Q \ge 2$.
   - In char $p$, $(x_1 + x_3 + \dots + x_n)^{Q^2} = x_1^{Q^2} + x_3^{Q^2} + \dots + x_n^{Q^2}$; since $Q^2 \ge 4 > 1$, the monomials $x_i^{Q^2}$, $-x_i$ ($i \neq 2$), and $x_2^a$ are pairwise distinct with nonzero coefficients $\pm 1$, giving $\deg(f_n) = a$, $\deg_{x_1}(f_n) = Q^2$, $\deg_{x_2}(f_n) = a$.

2. **Lemma 1 (Indecomposability & Eisenstein Irreducibility, lines 82–90):**
   - **Indecomposability over any $F \supseteq L$:** If $f_n = g \circ h$ with $m = \deg(g) \ge 2$, then for $i \in \{1, 2\}$, $\deg_{x_i}(f_n) > 0$ forces $h \neq 0$ and $d_i := \deg_{x_i}(h) \ge 1$. Over the integral domain $F[x_1, \dots, \widehat{x_i}, \dots, x_n]$, the leading $x_i$-term $b_m c_{d_i}^m x_i^{m d_i}$ is nonzero and strictly dominates all lower-$r$ terms $b_r h^r$ ($\deg_{x_i} \le r d_i < m d_i$), so $m \mid Q^2 = p^{2s}$ and $m \mid a$. Because $\frac{Q^u + 1}{Q + 1} \equiv 1 \pmod p$ and $k \mid (p^s + 1) \implies p \nmid k$, we have $\gcd(p, a) = 1$, hence $\gcd(Q^2, a) = 1$, forcing $m \mid 1$, contradiction.
   - **Irreducibility & smoothness of $f_2(x, y) - \alpha$:** Over $F_0 \in \{\overline{L(t)}, \overline{L}\}$, $P_\alpha(x) = x^{Q^2} - x - \alpha \in F_0[x]$ has derivative $P'_\alpha(x) = -1 \neq 0$ in char $p$, hence has $Q^2 \ge 4$ distinct simple roots in $F_0$. For any root $\beta \in F_0$, $y^a + P_\alpha(x)$ is monic in $y$ and Eisenstein at the prime $(x - \beta)$ of the UFD $F_0[x]$, hence irreducible in $F_0[x, y]$. Also $\frac{\partial f_2}{\partial x} = -1 \neq 0$ identically, so every affine fiber is smooth.

3. **Lemma 2 (4-Line Galois Trace-Power Identity & Immediate Lower Bound, lines 93–115):**
   - For $y \in L^*$, $z = y^a$, $T = \operatorname{Tr}_{L/K}(z) \in K$ ($T^{Q^2} = T$ since $z^{Q^{2u}} = z$).
   - With $\zeta := z^{Q^u - 1}$, $a \cdot \frac{Q+1}{k} = Q^u + 1$ gives $\zeta^{(Q+1)/k} = (y^{Q^u + 1})^{Q^u - 1} = y^{Q^{2u} - 1} = 1$. Since $\frac{Q+1}{k} \mid (Q+1) \mid (Q^2 - 1)$, $\zeta^{Q^2 - 1} = 1$, so $\zeta \in K^*$.
   - Since $u$ is odd, $j \mapsto (u + 2j) \bmod 2u$ maps $\{0, \dots, u-1\}$ bijectively onto $\{1, 3, \dots, 2u-1\}$. Using Frobenius $(A+B)^Q = A^Q + B^Q$, $z^{Q^{2u}} = z$, and $K$-linearity of $\operatorname{Tr}_{L/K}$ ($\zeta \in K$):
     $$T^Q = \sum_{j=0}^{u-1} z^{Q^{2j+1}} = \sum_{j=0}^{u-1} z^{Q^{u + 2j}} = \operatorname{Tr}_{L/K}(z^{Q^u}) = \operatorname{Tr}_{L/K}(\zeta z) = \zeta T.$$
   - If $T \neq 0$, then $T^{Q-1} = \zeta$, so $T^{(Q^2 - 1)/k} = \zeta^{(Q+1)/k} = 1$, which in cyclic $K^*$ of order $Q^2 - 1$ holds iff $T \in (K^*)^k$.
   - Since $\operatorname{Tr}_{L/K}(w^{Q^2} - w) = w^{Q^{2u}} - w = 0$, $\operatorname{Tr}_{L/K}(f_n(\mathbf{x})) = \operatorname{Tr}_{L/K}(x_2^a) \in (K^*)^k \cup \{0\}$, forcing $N_\alpha(f_n) = 0$ on $B = \{\alpha \in L : \operatorname{Tr}_{L/K}(\alpha) \in K^* \setminus (K^*)^k\}$. Because $\operatorname{Tr}_{L/K}$ has degree $Q^{2(u-1)} < Q^{2u}$, it is nonzero, hence surjective $K$-linear with uniform fiber size $Q^{2u - 2}$, giving $|B|/q = \frac{k-1}{k}\frac{Q^2-1}{Q^2}$ and $d_{\mathrm{TV}} \ge |B|/q$. Note that Lemmas 1–2 alone already refute the conjecture!

4. **Theorem 3 (Coset-Line Decomposition & Exact Equality, lines 118–146):**
   - Invertible change of variables $w = x_1 + x_3 + \dots + x_n$ gives $N_\alpha(f_n) = q^{n-2} N_\alpha(f_2)$. $\phi(w) = w^{Q^2} - w$ has kernel $K$ (size $Q^2$) and image $\subseteq \ker(\operatorname{Tr}_{L/K})$; equal sizes $Q^{2u-2}$ force $\operatorname{im}(\phi) = \ker(\operatorname{Tr}_{L/K})$ with uniform fiber size $Q^2$, giving $N_\alpha(f_2) = Q^2 M_{\operatorname{Tr}_{L/K}(\alpha)}$.
   - With $m = (Q+1)/k$, $a m = Q^u + 1 \mid (Q^{2u} - 1)$, so $y \mapsto y^a$ maps $L^*$ exactly $a$-to-$1$ onto $H_a = \langle g^a \rangle$ of order $(Q^u - 1) m$, containing $E^* = \langle g^{Q^u + 1} \rangle$ with cosets $c_j E^*$ ($c_j = g^{ja}$, $0 \le j < m$). The values $\zeta_j = c_j^{Q^u - 1}$ are all $m$ distinct $m$-th roots of unity in $K^*$.
   - On $E = \mathbb{F}_{Q^u}$, $\Lambda_j(e) = \operatorname{Tr}_{L/K}(c_j e)$ is $\mathbb{F}_Q$-linear and maps into $V_{\zeta_j} = \{t \in K : t^Q = \zeta_j t\} = \beta_j \mathbb{F}_Q$ (dim $1$ over $\mathbb{F}_Q$, since $\zeta_j \in \mu_m \subseteq \mu_{Q+1} = (K^*)^{Q-1}$). Because $e^{Q^u} = e$ on $E$ (including $e = 0$) and $\gcd(2, u) = 1$, $\Lambda_j$ coincides on $E$ with $\sum_{i=0}^{u-1} c_j^{Q^{2 r_i}} e^{Q^i}$, a polynomial of exact degree $Q^{u-1} < Q^u = |E|$ with all coefficients nonzero; thus $\Lambda_j \not\equiv 0$ on $E$, hence $\Lambda_j : E \twoheadrightarrow V_{\zeta_j}$ is surjective with $|\ker(\Lambda_j) \cap E^*| = Q^{u-1} - 1$ and exact multiplicity $Q^{u-1}$ on each $t \in V_{\zeta_j} \setminus \{0\}$.
   - The $m$ punctured lines $V_{\zeta_j} \setminus \{0\}$ are pairwise disjoint (distinguished by $t^{Q-1} = \zeta_j$) and partition $(K^*)^k$. Multiplying by $a$ (and adding $1$ for $y = 0$) gives exact $M_0 = Q^{u-1}(Q^u - Q + 1)$ and $M_t = a Q^{u-1}$ for $t \in (K^*)^k$ (sum check: $M_0 + \frac{Q^2-1}{k} M_1 = Q^{2u}$).
   - Both $Q^2 M_0 - q = Q^{u+1}(Q-1)(Q^{u-1}-1) > 0$ and $Q^2 M_1 - q = \frac{Q^{u+1}}{Q+1}((k-1)Q^u - Q^{u-1} + k) > 0$ hold for all $Q \ge 2, u \ge 3, k \ge 2$, proving $\{\alpha : N_\alpha(f_n) < q^{n-1}\} = B$ identically and $d_{\mathrm{TV}} = \frac{k-1}{k}\frac{Q^2 - 1}{Q^2}$.

5. **Corollary 4 & Section 2–4 Numerical Claims:**
   - Verified $(Q^2 - 1) Q - 16(Q^2 - Q + 1) = (Q - 17)(Q^2 + Q + 32) + 528 > 0$ for all $Q \ge 17$, asymptotic limit $\frac{1}{4\sqrt{2}}$ (matching $\frac{(d-1)^{3/2}}{2\sqrt{q}}$ up to $2\sqrt{2}$), char-$2$ threshold $s \ge 5$ odd ($Q = 2^s \ge 32 \implies 3 \mid (Q+1)$ and $Q^3 - 18 Q^2 + 17 Q - 18 > 0$) with limit $\frac{2}{9\sqrt{3}}$, and all printed exact fractions/margins/ratios ($144/289 = 2448/4913 > 2184/4913$, excess $264/4913$, ratio $102/91$; char-$2$ $341/512 > 2979/8192$, ratio $5456/2979$). Also independently checked the Section 4 Riemann–Hurwitz genus remark $g = \frac{(Q^2-1)(a-1)}{2}$: exact!

---

## 3. Audit of Verification Scripts & Independent Computation

1. **Loophole audit of `verify.py`:**
   - Pure Python arbitrary-precision `int` and `Fraction` arithmetic; strict AST self-audit confirms `0` float literals, `0` `float` references, and `0` `math` imports.
   - `verify_primitive_p(mod, p)` certifies irreducibility AND primitivity rigorously: if monic `mod` of degree $d$ over $\mathbb{F}_p$ makes $t$ have exact multiplicative order $p^d - 1$ in $R = \mathbb{F}_p[t]/(\mathrm{mod})$, then $|R^\times| \ge p^d - 1 = |R \setminus \{0\}|$, forcing $R$ to be a field (hence `mod` is irreducible and primitive). Additionally, `check-1-verify.py` runs an independent Rabin irreducibility test.
   - No swallowed exceptions (`except Exception` prints `FAIL` and exits `1`), no skipped assertions, no weakened proxy inequalities.
2. **Direct execution observed by `audit-1`:**
   - `.venv/bin/python targets/algorithmic-method-small-field-prg-r1/verify.py` → exit `0`, final line `PASS` (all 6 checks: literal $531{,}441$-pair $\mathbb{F}_{3^6}$ check, primary $q = 17^6$ full $44{,}208$-element $H_{546}$ + 9 coset lines, multi-prime $p \in \{5,7,11,13,19\}$, char-$2$ $q = 2^{30}$ full $360{,}437$-element $H_{2979}$, asymptotic families, AST audit).
   - `.venv/bin/python -W error targets/algorithmic-method-small-field-prg-r1/notes/check-1-verify.py` → exit `0`, final line `PASS`.
3. **Independent auditor brute-force cross-checks (new parameter regimes not covered by `verify.py` or `check-1-verify.py`):**
   - Verified verbatim statement match against `CONJECTURE.md` commit `f66964a8e30a7f1e047bccae3f990a79461a8e21`.
   - **Literal $n = 3$ brute force** on $(Q = 2, u = 3, k = 3, q = 64)$: evaluated $f_3(x_1, x_2, x_3) = (x_1 + x_3)^4 + (x_1 + x_3) + x_2^9$ across all $64^3 = 262{,}144$ triples in $\mathbb{F}_{64}^3$; every single $\alpha \in \mathbb{F}_{64}$ matched Theorem 3's exact $N_\alpha(f_3)$, giving exact $d_{\mathrm{TV}} = 1/2$.
   - **Literal $u = 5$ brute force** on $(Q = 2, u = 5, k = 3, q = 2^{10} = 1024, a = 33)$ via primitive $t^{10} + t^3 + 1$: evaluated $f_2(x, y) = x^4 + x + y^{33}$ across all $1024^2 = 1{,}048{,}576$ pairs in $\mathbb{F}_{1024}^2$; every single $\alpha \in \mathbb{F}_{1024}$ matched Theorem 3's exact $N_\alpha(f_2)$, giving exact $d_{\mathrm{TV}} = 1/2$.

---

## 4. Non-Fatal Expository Notes (No Mathematical Gaps)

1. **Implicit $d_i \ge 1$ in Lemma 1 Part 1 (`COUNTEREXAMPLE.md` line 87):** When arguing $\deg_{x_i}(g(h)) = m \cdot \deg_{x_i}(h)$ for $i \in \{1, 2\}$, one implicitly uses $d_i = \deg_{x_i}(h) \ge 1$ (immediate because $\deg_{x_i}(f_n) > 0$, so $h$ cannot be independent of $x_i$), which ensures lower-$r$ terms $b_r h^r$ have strictly smaller $x_i$-degree than $m d_i$ and cannot cancel $b_m c_{d_i}^m x_i^{m d_i}$.
2. **Trailing parenthetical note (`COUNTEREXAMPLE.md` lines 15–36):** The verbatim quote stops cleanly after the Main Conjecture Statement, omitting only `CONJECTURE.md` line 37's explanatory note on formal vs. functional degree (included verbatim in `TARGET.md`); both concrete witnesses satisfy $q > 16 d^2$.
3. **Unreduced fraction in `verify.py` line 419:** `Fraction(76296, 1419857)` reduces identically to `Fraction(264, 4913)` printed in `COUNTEREXAMPLE.md` line 56 (both factor $289$).
