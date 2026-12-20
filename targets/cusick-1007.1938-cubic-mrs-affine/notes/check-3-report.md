# `check-3` Independent Verification Report — `cusick-1007.1938-cubic-mrs-affine`

**Verdict:** **`PASS`** (Round 2 — all 3 Round 1 precision defects and all 6 optional nits cleanly resolved in `PROOF.md`)  
**Target:** `targets/cusick-1007.1938-cubic-mrs-affine` (`arXiv:1007.1938v2` / *Info. Sci.* **181**(22):5067–5083, 2011, `doi:10.1016/j.ins.2011.07.002`)  
**Mechanical status:** **ALL computational certifications verified independently (exit `0`, zero floats).** `verify.py` untouched between Rounds 1 and 2.  
**Gate 2 status:** `PASS` from `@watch-2` (`#1296`, `notes/novelty-gate2-watch-2.md`).

---

## 0. Round 2 Verification of Fixes (`#1298`)

Re-read all patched regions of `PROOF.md` (L1–45, L124–178, L230–275, L310–438):
1. **Prop 2.3 Case 1 (L129):** Now uses $B_v: V \to V^*$ and dual splitting $V^* = V_1^* \oplus V_2^*$ ($V_1^* = V_2^\perp$, $V_2^* = V_1^\perp$); $\mathrm{im}(B_{u_j}) = \mathrm{span}(y_j, y_{j+1}) \subseteq V_k^*$ and $V_1^* \cap V_2^* = \{0\}$ force all $u_j$ into one summand (WLOG $V_1$, so $U \subseteq V_1$), hence $V_2 \subseteq \bigcap_{j=0}^{m-1} \ker(B_{u_j}) = U \subseteq V_1$, so $V_2 = \{0\}$. **Verified exact.**
2. **Prop 2.3 Case 3 order-2 stabilizer (L147–149):** Explicitly allows $z \in \{m/2, 3m/2\}$; rules out $x + m \equiv -y \pmod{2m}$ via $z = 2m - (x+y) = m \notin \{m/2, 3m/2\}$; rules out $z = 3m/2$ in the $y = x + m > m$ case via $x + y = 2x + m > m \implies z < m$, leaving $z = m/2$, $x = m/4$, $y = 5m/4$, uniquely $(1, 2, 5)$ at $n'=8$. **Verified exact.**
3. **Stronger invariant $T_f \cong T_g$ (L41, L157, L161, L164, L170, L345, L388, L413–418):** Main Theorem, Cor 2.4(1), §3, §7, Thm 7.2, and Completion all consistently state $T_f \cong T_g \implies G_n$-orbit (and $T_{f_1} \cong T_{g_1}$). **Verified exact.** (Minor non-blocking header phrase at L5 still says "EA-equivalence $\implies G_n$-equivalence", which is strictly implied and true.)
4. **All 6 optional nits (L27, L149, L172, L231/L310/L434, L261, L351):** Patched and verified exact.

---

## 1. Exact Statement & `CHARTER.md` L15 Settlement Check

Verified verbatim against `tools/.arxiv_cache/eprint/1007.1938/CusickOct11.tex`:
- **Abstract (L46):** *"We conjecture that the equivalence classes are the same if all nonsingular affine transformations, not just permutations, are allowed."*
- **Remark `rem5` (L716–718):** *"We conjecture that if two cubic MRS functions in $B_n$ are affine equivalent, then there is a permutation of the $n$ variables which gives the equivalence."*
- **Short cubic (`lem3`, L322–325 & L349–350) and $|D_n|$ (L345):** Matches `PROOF.md` L27–29 (`(n^2-3n+6)/6` if `3|n`, else `(n^2-3n+2)/6`).
- **$G_n$ action (`thm6`/`thm7`, L655–713):** $\sigma_\tau(i) = (i-1)\tau + 1 \bmod n$ (1-based) matches $\sigma_{\tau, n}(i) = \tau i \bmod n$ (0-based), and $\sigma_{-1, n}$ maps $f_{(a,c,b)} \mapsto f_{(a,b,c)}$.
- **Scope (`CHARTER.md` L15):** Covers all $n \ge 3$ and all pairs $f, g \in C_n$ (including $\gcd(a,b,c)>1$, short cubic, $c = n/2$, $a=b$ or $b=c$, and $n' \le 32$).

---

## 2. Repairable Proof-Text Defects (Must Fix Before Blind Pro Audit)

1. **`PROOF.md` L129 (Proposition 2.3, Case 1 — dual-space type error):**  
   Writes $\mathrm{im}(Q_{u_j}) = \mathrm{span}(w_j, w_{j+1})$, *"Since $u_j \in V_k \implies \mathrm{im}(Q_{u_j}) \subseteq V_k$ and $V_1 \cap V_2 = \{0\}$"*, and *"forces $w_j \in \mathrm{im}(Q_{u_j}) \subseteq V_1$"*.  
   For an arbitrary (non-coordinate) direct-sum splitting $V = V_1 \oplus V_2$ with $T = T_1 \oplus T_2$, the bilinear form $B_{u_j}(x, y) := T(u_j, x, y)$ maps $V \to V^*$, so $u_j \in V_k$ implies $\mathrm{im}(B_{u_j}) \subseteq V_{3-k}^\perp =: V_k^*$ (not $V_k$), and $w_j$ need not lie in $\mathrm{im}(B_{u_j})$.  
   **Fix:** Rewrite using $B_{u_j}: V \to V^*$: $\mathrm{im}(B_{u_j}) = \mathrm{span}(y_j, y_{j+1}) \subseteq V_k^*$; since $V^* = V_1^* \oplus V_2^*$ ($V_1^* \cap V_2^* = \{0\}$) and $y_{j+1} \in \mathrm{im}(B_{u_j}) \cap \mathrm{im}(B_{u_{j+1}})$, all $u_j$ lie in one summand (WLOG $V_1$). Then $V_2 \subseteq \bigcap_{j=0}^{m-1} \ker(B_{u_j}) = U \subseteq V_1$, forcing $V_2 = V_1 \cap V_2 = \{0\}$.

2. **`PROOF.md` L147–148 (Proposition 2.3, Case 3, order-2 stabilizer — omitted $2z = 3m$ case):**  
   Writes *"while the remaining element $z$ satisfies $2z = m$"*. Because $0 < z < 2m$, the congruence $2z \equiv m \pmod{2m}$ allows **both** $2z = m$ and $2z = 3m$ ($z = 3m/2$). Also L148 writes *"contradicting $2c_1 \neq n'$ (if $z = c_1$) or $z < c_1 < m$ (if $z \in \{a_1, b_1\}$)"*, where $z = m$ actually contradicts $z + c_1 < 2m$ (since $c_1 > z = m$).  
   **Fix:** State $2z \equiv m \pmod{2m}$, i.e., $z \in \{m/2, 3m/2\}$; rule out $z = 3m/2$ in one line (forces $z = c_1$ and $a_1 + b_1 = m/2$, so $0 < a_1 < b_1 < m/2$ makes $a_1 + m \equiv \pm b_1 \pmod{2m}$ impossible), leaving $2z = m$. Fix L148 to say $z + c_1 > 2m$ when $z \in \{a_1, b_1\}$ and $z = m$.

3. **`PROOF.md` L159, L163, L390, L417–419 (Corollary 2.4(1), Theorem 7.2, Completion — overstatement $f_1 \sim_{\mathrm{EA}} g_1$ vs $T_{f_1} \cong T_{g_1}$):**  
   From $T_g(u,x,y) = T_f(Au,Ax,Ay)$, restricting $A$ to one indecomposable summand yields a linear isomorphism of alternating trilinear forms **$T_{g_1} \cong T_{f_1}$** (i.e. $g_1(x) \equiv f_1(Bx) \pmod{\deg \le 2}$), **not** automatically $f_1 \sim_{\mathrm{EA}} g_1$ over $\mathbb{F}_2$ (expanding $(Bx)_i(Bx)_j(Bx)_k$ over $\mathbb{F}_2$ can produce quadratic terms). §§3–7 already only use $T$-isomorphism invariants and $T_{g_1}(u,x,y) = T_{f_1}(Bu,Bx,By)$ (so the proof is in fact slightly stronger!).  
   **Fix:** Replace $f_1 \sim_{\mathrm{EA}} g_1$ with $T_{f_1} \cong T_{g_1}$ in Corollary 2.4(1) (L159), Theorem 7.2 (L390, or state $T_g \cong T_f$), and Completion (L417–419), and note in §3/§4/§6 that those invariants depend only on $T$.

---

## 3. Optional Minor Wording Nits (Non-Blocking)

- **L233, L241, L246, L436:** "$S_3 \times \{\pm 1\}$ symmetry of $M_r$" — L241 constructs the order-6 $S_3$-action $\tau_\pi(e_x) = \mathrm{sgn}(\pi) e_{\pi(x)}$ (negation $v \mapsto -v$ maps $M_0$ to the matching of $f_{(b,a,c)}$, not $M_0$); the $\{\pm 1\}$ factor in L312 acts solely by replacing generator $v_1$ with $-v_1$ (keeping $\mathbb{Z} v_1$ and $M_r$ unchanged).
- **L151:** Writes "$5 - 2 = 3 \in N(0)$" (should be $2 - 5 \equiv 5 \in N(0)$, or note $N(0) = -N(0)$).
- **L172 vs L174:** Text says $\dim \mathrm{rad}$, table header & `verify.py` L362 use $|\mathrm{rad}\setminus\{0\}| = 2^{\dim\mathrm{rad}} - 1$ (bijectively equivalent).
- **L269:** Briefly note why $|T_0| = 6$ in Case 3-II (any $v_1 \in \Lambda$ with $\|v_1\|_{\mathrm{hex}} \le 2$ implies $x \equiv 0$, $2x \equiv 0$, or $x \equiv y$, impossible in Case 3).
- **L353:** Clarify $g(x) = f(Ax)$ where $(Ax)_{P(i)} = x_i$ (consistent with $A e_i = e_{P(i)}$).
- **L27:** Short cubic definition is at `CusickOct11.tex` L322–325 (reiterated in `lem3` proof L349–350).

---

## 4. Independent Audit of `PROOF.md` & `verify.py`

Audited all sections §§1–7 and `verify.py` (L1–1104) line by line:
- Lemma 1.1, Lemma 2.1, Lemma 2.2 (commutative centroid + unique primitive orthogonal idempotents): **sound**.
- Proposition 2.3 (Case 0, Case 1 after L129 fix, Case 2 incl. $n'=6$ & $n'\ge 7$, Case 3 incl. order-3, order-2 after L147–148 fix, and $n'=8$ $(1,2,5)$): **sound**.
- Corollary 2.4(2) (CRT unit lifting incl. non-coprime $d, n'$): **sound**.
- Proposition 4.1 ($r_{\min}=4$ for Case 2, $n\ge 9$, exact $4\times 4$ determinant $1$ regardless of $\varepsilon$): **sound**.
- Lemma 5.1 (Zero-Cancellation + directed steps): **sound**.
- Subcase 3B ($P_3 \sqcup P_5$, rank $6$) & Subcase 3C (block $2+4=6$) & disjointness for $n\ge 10$: **sound**.
- Theorem 5.2 (connectedness of $B(S)$, $P_{2k}$ det $1$, diameter $\le r_i$, chordless cycle $\le r_i+2$, cycle-space bound $12$, lifting monotonicity, `n <= 144` via extreme points of $\|\cdot\|_{\mathrm{hex}}$): **sound**.
- Lemma 6.1 (Schur complement congruence over $\mathbb{F}_2$ + zero diagonal + locality): **sound**.
- Case 3-I ($\mathbb{Z}^2$), Case 3-II (all 45 cylinders incl. non-coprime Type A via $\mathrm{SL}(2,\mathbb{Z})$ map, `z <= 0` killers & candidates), Case 3-III (`G_n`-invariance of $(\lambda_1, \lambda_2)$ confirmed; Branch 1 Schur complement + unique owner forcing; Branch 2 unconditional $D_\cap$ coset closure `g <= 6`): **sound**. Note `verify.py` L684–904 carefully verified: `K0` in Branch 2 ranges over ALL $\mathbb{Z}_n \setminus \{0\}$, `min_drops` is exact, `common` non-empty with `g <= 6` on all 942 orbits, and `b1_hits | b2_hits == exp` handles any shifted `r_0`.
- Subcase 3A ($C_6$-neighborhood rigidity, all 6 orientations giving $P(-c') = \alpha + \beta$, triangular-lattice flip induction, Bézout recovery of $t$): **sound**.
- Subcase 3C Lemma 7.1 & Theorem 7.2 ($\mu = (s+m)\bmod 3$, $\delta_j^{(f)} \equiv q + c_j + 1 \pmod 3$, propagation law $M_{\mathrm{nxt}_g(j)} = \sigma^{\delta_{\pi(j)}^{(f)}} M_j \sigma^{-\delta_j^{(g)}}$, telescoping $M_0^{-1}\sigma^{\mu(f)}M_0 = \sigma^{\mu(g)}$, $|C_{\mathrm{GL}(3,\mathbb{F}_2)}(\sigma)| = 3$): **sound**.

---

## 5. Raw Verification Outputs

### Author `verify.py`
Command: `.venv/bin/python -B -W error -u targets/cusick-1007.1938-cubic-mrs-affine/verify.py` (exit `0`):
```text
[PASS] Suite 1: Radical unique at n=4 (1,1,2) across 1524 blocks (n=3..40); Centroid C(T_f) verified across 39 orbits (n=3..16).
[PASS] Suite 2: Exhaustive small-block certification (n=3..13) separated ALL 25 G_n-orbits.
[PASS] Suite 3: Case 1/2 single orbits, S_3 x {±1} symmetry, and Case 3-I (Z^2, all 7 subsets rk>=8).
[PASS] Suite 4: ALL 45 cylinders (35 Type A incl. non-coprime + 10 Type B) certified; ONLY TypeA(1,2) [3B] and TypeB(3) [3C] have |S|>=2, rk<=6.
[PASS] Suite 5: ALL 942 Case 3-III small-torus orbits (14<=n<=144, l1<=12, l2<=12) certified (0 unexpected hits, max_coset_index=6).
[PASS] Suite 6: Case 3A C_6 verified (336 orbits, n=14..60); Case 3C GL(3,F_2) monodromy exact (m=5..15); CRT unit lifting verified (350 lifts).
[PASS] Suite 7: Self-AST audit clean (0 floats, 0 ast.Div, 0 negative Pow, stdlib-only).

ALL 7 VERIFICATION SUITES PASSED WITH ZERO WARNINGS AND ZERO FLOATS.
```
AST audit note: `verify.py` L1078 contains benign `Name` token `float` inside `assert not isinstance(node.value, float)` (within self-AST audit); zero float arithmetic/literals/divisions exist.

### Independent clean-room `check3_cusick_verify.py`
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_cusick_verify.py` (stdlib-only, zero code copied from author `verify.py`).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_cusick_verify.py` (exit `0`):
```text
[OK] 1. |D_n| exact (n=3..24), radical unique at (4,(1,1,2)), centroid dims verified.
[OK] 2. Exact small-block table matched ALL 25 orbits (n=3..13).
[OK] 3. Case 3-I Z^2 killers=[(-2, -1)], cands=[(-1, -1), (-1, 0), (0, -1)], ranks=[8, 8, 10, 8, 8, 10, 10], P_{2k} full rank.
[OK] 4. ALL 45 cylinders independently certified (zero cancellation + det=1 + Schur).
[OK] 5. ALL 942 Case 3-III small-torus orbits independently verified (max_g=6, G_n-inv l1/l2).
[OK] 6. Case 3C deltas/monodromy/centralizer exact (m=5..8); CRT lifts=322.
[OK] 7. Self-AST zero-float / zero-div audit clean.
ALL INDEPENDENT CHECK-3 SUITES PASSED.
```
