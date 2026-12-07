# Blind Adversarial Audit — `targets/hrubes-tzameret-2009-pi-proofs-lb`

**Auditor:** `audit-41` (strictly blind across both passes: read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources outside `notes/`)  
**Date:** 2026-12-06  
**Final Verdict (Pass 2):** **`PASS`** (Pass 1 was `FAIL` on 5 blocking defects `B1`–`B5` + metadata error `M1`; all 6 defects and all minor polish items have been independently verified fixed in Pass 2.)

---

## 1. Pass-2 Verification Summary (`PASS`)

Re-read the patched [`TARGET.md`](file:///home/antigravity/kolinhuang0427/open-math/targets/hrubes-tzameret-2009-pi-proofs-lb/TARGET.md), [`PROOF.md`](file:///home/antigravity/kolinhuang0427/open-math/targets/hrubes-tzameret-2009-pi-proofs-lb/PROOF.md), and [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/hrubes-tzameret-2009-pi-proofs-lb/verify.py) line by line, re-ran `verify.py` under `-W error`, and executed 4 additional adversarial finite-field affine identities (combining $\delta = 0$ constant denominators with finite-field extension elimination $\mathbb{F}_4 \to \mathbb{F}_2$ and $\mathbb{F}_9 \to \mathbb{F}_3$).

| Pass-1 Item | Status in Pass 2 | Independent Verification |
|---|---|---|
| **B1** (`PROOF.md` Lemma 2(2)–(3) & Prop. 1 Step 2) | **FIXED** | Lemma 2(2) proves $\deg_z^{\mathrm{syn}}(c_{j, i}) \le j^2 d^2$ (verified algebraically for all $j \ge 1, d \ge 1$: $\frac{j(j-1)}{2}(d^2+d) + j d^2 \le j^2 d^2$ and $(e_j-1)(j-1)d + e_j \le j d^2$ for $j \ge 2$). Lemma 2(3) proves $\delta_{\mathrm{mul}}(t) \le \frac{t(t+1)}{2}(d^2+d) = O(t^2 d^2)$ with explicit DAG sharing of $c_{t,i}$, and Step 2 updates $\Delta_{\mathrm{rec}} = \Delta(k-1, t+1) + O(k_0^2 d_{\max}^2)$. |
| **B2** (`PROOF.md` Lemma 5 & Prop. 1 statement / Steps 2–6) | **FIXED** | Lemma 5 adopts zero-pruning $F^\sharp$ ($\oplus_z, \otimes_z$) consistently throughout and corrects Lemma 5(2) total proof size to $O(|H|^2 (D+1)^4)$. Proposition 1 now carries the **third inductive invariant** $\max_j |Q_j| \le C(k, t) \le (n+1)^{c_2 k} (k_0(d_{\max}+2))^{c_3 k k_0}$; every factor in the linear DAG-size recurrence $C(k, t) \le C_1 (n+1)^2 (d_{\max}+1)^3 (M_{\mathrm{hom}}+1)^2 C(k-1, t+1) + \mathrm{poly}$ and in the linear proof-size recurrence $S(k, t)$ (substituting $C(k-1, t+1)^2$ into Lemma 5(2)'s quadratic cost) has been checked term by term. The double-exponential gap is completely closed. |
| **B3** (`PROOF.md` Prop. 1(1) & Step 6(1)) | **FIXED** | Proposition 1(1) corrected to $\Delta(k, t) \le (k_0(d_{\max}+2))^{c_1(k+t)} \le (k_0(d_{\max}+2))^{c_1 k_0}$, matching Step 6(1)'s exact unwinding across $i = 0, \dots, k - 2$ (including $k = 2, t = k_0 - 2$). |
| **B4** (`verify.py` L1428–1434 + Suite 2.9–2.11) | **FIXED** | `compile_graded_proof(..., mode="series")` explicitly sets `res = [_mul_z(a_out, a_out.const(inv_c), a_out.one_id)] + [a_out.zero_id] * M` when `delta == a_out.zero_id`. All 3 Pass-1 crashing affine identities now pass in Suite 2 (2.9–2.11), and 4 brand-new finite-field affine adversarial tests (`E1`–`E4`, §4.3 below) also passed with independent syntactic verification. |
| **B5** (`verify.py` L638 + Suite 4 #5) | **FIXED** | `verify_pc_proof` now checks `assert (target_lhs, target_rhs) in set(verified)` (independently confirmed that a 0-line forged `proof.proved[(x, y)] = 0` is rejected), and Suite 4 test #5 covers this case. |
| **M1** (`TARGET.md` L2/L9/L18) | **FIXED** | Wrong `arXiv:1205.5123` replaced with **`arXiv:1112.6265`** throughout `TARGET.md` and `PROOF.md`. |
| **Minor polish** (`PROOF.md` Lemmas 1, 6, 7; Steps 2, 5; §6.3(2); §7(1)) | **FIXED** | Lemma 1(1)–(2) updated to $O(m^4 s)$ and $O(m^4 + m^3 s)$; Lemma 6 generalized to constant-evaluating affine denominator circuits $G(w')$ with explicit $\delta(w') \equiv 0$ branch and $|p|^2 (d+1)^4$ reconstruction term; Lemma 7 adopts zero/unit-pruning and updates `A8, A9` to $O(r^3)$ lines; Step 2 Case A adds $e_a = 1$ reduction before Lemma 2(3); Step 5 division-free fast path proves the total $\{u, z\}$-degree bound; `(3 d_{\max}^2)^{t+1}`, $S(1, t)$, balanced-circuit associativity bridge (§6.3(2)), Krull dimension $M + 1$ (§7(1)), and `DetSIAM.pdf`/`arXiv:1112.6265` cross-references all verified accurate. |

**Non-blocking micro-notes (for completeness only; do not affect validity of Theorem 1 or `verify.py`):**
1. In Lemma 5 (L213, L216) and Lemma 7 (L267–271, second half L7), syntactic identities $u^{[0]} \equiv u$ and $F_0 \equiv F$ under full zero-pruning $\oplus_z, \otimes_z$ hold verbatim for non-redundant (zero-free) circuits — which is satisfied by all normalized $C(x)$, $S_j$, and $\Delta_{a,b}$ in Theorem 1 (and for arbitrary circuits with redundant `0` leaves, pruning only $m \ge 1$ / $k \ge 1$, or using $(u^{[0]})^{-1}$ and `prove_base_embed` as `verify.py` L1418/L1702/L2226 already does, handles them in $O(1)$ / $O(|F|)$ extra steps).
2. In `verify.py`, `compile_sps_to_pc` (L5262) restricts automatic extension construction to `PrimeField` inputs (does not construct extensions on top of an already-extended `ExtensionField`), and assumes nonzero variable parts per linear factor; `PROOF.md` handles arbitrary finite fields $\mathbb{F}_q$ ($q = p^e$) and pulls out constant linear factors in §6.1.

---

## 2. Primary-Source Fidelity & Scope Honesty

Checked verbatim against primary published sources:
- **Hrubeš–Tzameret (*CCC 2009*, `DOI:10.1109/CCC.2009.9`, `Eq-System.pdf` Section 3.4 pp. 11–12 & Appendix C.3 p. 32):** Both verbatim quotes in `TARGET.md` and `PROOF.md` match the primary text word for word. Simulating Kayal–Saxena (2007) as an equational PI proof is explicitly posed as an open problem in Section 3.4, with the iterative-division obstacle explicitly articulated in Appendix C.3.
- **Hrubeš–Tzameret (*STOC 2012* / *SICOMP* 44(2):340–383, 2015, `DOI:10.1137/130917788`, `tools/.arxiv_cache/pdf/1112.6265.pdf` and `DetSIAM.pdf`):**
  - Definitions of $\mathbb{P}_c(\mathbb{F})$, $\mathbb{P}_c^{-1}(\mathbb{F})$, DAG size, depth, syntactic degree, and `A1`–`A10`, `C1`, `C2`, `R1`–`R4`, `D` match verbatim.
  - Depth reduction (`DetSIAM.pdf` Theorem 2.2 / Corollary 2.3; `arXiv:1112.6265`, Theorem 5 / Theorem 21) holds over **every field $\mathbb{F}$** with zero characteristic or cardinality restrictions.
  - $\mathrm{NC}^2$-Frege over $\mathbb{F}_2$ (`DetSIAM.pdf` Section 2.5, Theorem 2.11; Pitassi–Tzameret `arXiv:1607.00443v1` `SigLog-PIT.tex` L132–145): verified exact.
- **Kayal–Saxena (*CC* 16(2):115–138, 2007, `ID-depth-3-JCC.pdf`):** Verified Example 1.1, Theorem 1.4, Lemmas 2.3–2.4, and Lemma 5.4 verbatim.
- **Scope honesty:** `TARGET.md` and `PROOF.md` §1.4 clearly distinguish the proved upper bound ($\mathbb{P}_c(\mathbb{F})$ and $\mathrm{NC}^2$-Frege over $\mathbb{F}_2$) from the open problems (superpolynomial lower bounds for unrestricted $\mathbb{P}_f$/$\mathbb{P}_c$, and polynomial-size *formula* proofs $\mathbb{P}_f(\mathbb{F}_p)$ in positive characteristic).

---

## 3. Complete Mathematical Audit of `PROOF.md` (Pass 2)

- **Section 2 (Proof System & Substitution):** Hash-consed DAG arena is $O(1)$-factor equivalent to `A1`–`A10`, `C1`, `C2`, `R1`–`R4` (`DetSIAM.pdf` Remark 1.3); Fact 1 (substitution blowup $O(S \cdot h)$) is exact.
- **Lemma 1 (Elementary $\mathbb{P}_c$ Identities):** Characteristic-free Binomial Theorem (L113–115), Finite Geometric Series (L116–118), product telescoping $O(m^4 + m^3 s)$ (L110–112), sum/product permutation $O(m^4 s)$ (L108), and double-sum transposition $O(R^2 C^2 s)$ (L109) are all verified sound.
- **Definition 1 & Lemma 2 (Kayal–Saxena Towers & Modular Reduction):** Free $\mathbb{F}'$-module structure of rank $D_t = \prod_{j=1}^t e_j$, unique canonical basis $\mathcal{B}_t$, local ring with nilpotent maximal ideal $M_t = (z_1, \dots, z_t)/I_t$ hold in every characteristic (including repeated roots, inseparable factors, and $e_j = 1$). Lemma 2(2)–(3) size $\mathrm{poly}(t+1, (3d^2)^t)$ (via DAG sharing of $c_{t,i}$ and deferred level-$t$ transposition) and degree bounds $\deg_z^{\mathrm{syn}}(c_{j,i}) \le j^2 d^2$, $\deg_z^{\mathrm{syn}}(u_j) \le \frac{t(t+1)}{2}(d^2+d) = O(t^2 d^2)$ are verified sound.
- **Lemma 3 (Explicit Nilpotency $W^{D_t} = \sum_{j=1}^t V_j S_j$):** Verified sound in all characteristics ($p \mid e_j$, $p \mid D_t$, $e_j = 1$, $D_{t-1} = 1$). Exact degree unwinding gives $\deg_{\{x_1, z\}}^{\mathrm{syn}}(V_j) \le D_t(\delta + 2 t^2 d^2)$, additive DAG growth, and total size $O(t^2 D_t^4(s + t d^2 D_t))$.
- **Lemma 4 (One-Shot Binomial Bézout Partial Fractions):** Verified sound. Distinct affine $\alpha_a(u') \in \mathbb{F}'[u']$ guarantee nonzero $u_1$-free, $z$-free denominators $\Delta_{a,b}(u') = \alpha_b(u') - \alpha_a(u') \in \mathbb{F}'[u'] \setminus \{0\}$ (comaximality mod $I_t$ follows from nilpotency of $M_t$); binomial Bézout at $N = e_a + e_b - 1$ is characteristic-free; inductive combination achieves DAG size $O(d^3 + d^2 n)$, $x_1$-degree $\le d^2$, and proof size $O(d^6 + d^5 n)$.
- **Lemma 5 (Zero-Pruned $x_1$-Homogenization):** Verified sound. Outer-diagonal peeling for `A5` gives $O(S \cdot (M+1)^5)$ for Lemma 5(1); structural induction gives $O(|H|^2 (D+1)^4)$ for Lemma 5(2); zero-pruning enforces $\deg_z^{\mathrm{syn}}((T_1^\tau)^{[s]}) \le (d - s) t d_{\max}$ strictly in Step 4.
- **Lemma 6 ($w'$-Power-Series Division Elimination):** Verified sound for all affine-linear denominator circuits $G(w')$ with $G(0) \in (\mathbb{F}')^\times$ (both $\delta(w') \neq 0$ and $\delta(w') \equiv 0$), giving division-free $\overline{Q}_j$ with $\deg_{w'}^{\mathrm{syn}}(\overline{Q}_j) \le d$, $\deg_{\{x_1, z\}}^{\mathrm{syn}}(\overline{Q}_j) \le \deg_{\{x_1, z\}}^{\mathrm{syn}}(\widetilde{Q}_j)$, $|\overline{Q}_j| \le O(|\widetilde{Q}_j|(d+1)^2)$, and proof size $O(S \cdot (d+1)^5 + |p|^2 (d+1)^4)$.
- **Lemma 7 (Non-Recursive Finite-Field Extension Elimination):** Verified sound. Structure-constant $r$-tuple simulation avoids DAG-recursive commutativity (`A4` in $O(r^4)$ lines, `A5` via $r \times r^2$ / $r \times r^3$ grid transpositions in $O(r^5) \le O(r^6)$ lines on circuits of size $O((|U|+|V|+|W|) r^3 + r^4)$), giving total proof size $O(S \cdot r^9)$ over any finite field $\mathbb{F}_q$.
- **Proposition 1 & Theorem 1:**
  - Deterministic coordinate-by-coordinate direction/shift selection (Steps 1 & 5) requires only $|\mathbb{F}'| > \max(d, \binom{d}{2}) + 1$ (independent of $n$), keeps $d_i \le d_{\max}$ across all calls, and fixes extension degree $r = O(\log(d + 2))$.
  - Base cases ($d = 0$, $n = 0$, $k = 1$, zero $\beta_i$), non-simple, non-minimal, mixed-degree, and positive-characteristic inputs are all handled without restriction.
  - Coupled recurrences for $\Delta(k, t)$, $C(k, t)$, and $S(k, t)$ in Step 6 are verified exact, yielding $S(k, 0) \le (n+1)^{O(k)} (k(d+1))^{O(k^2)}$.
  - Theorem 1(2)–(3) follow rigorously via the $O(|C|^2)$ balanced-circuit associativity bridge (`A3`, `A5`) + Hrubeš–Tzameret (2015, Theorem 2.2 / Corollary 2.3 & Theorem 2.11).

---

## 4. Mechanical & Adversarial Verification of `verify.py` (Pass 2)

### 4.1 Full `verify.py` Execution (Pass 2)
Executed `.venv/bin/python -W error -u targets/hrubes-tzameret-2009-pi-proofs-lb/verify.py`:
- **Exit code:** `0` (`ALL_CHECKS_PASS`, total elapsed `110,096 ms`).
- **Suite 0 (AST audit):** `0` `ast.Div`, `0` `float`/`complex`, pure Python stdlib.
- **Suite 1:** All 7 Lemmas unit-verified (`R_2 mul lines=2592`, `R_2 nilpotent lines=3167`, `l=3 Bezout lines=1892`).
- **Suite 2 (11/11 benchmarks verified strictly division-free by `verify_pc_proof`):**
  - 2.1 KS07 Example 1.1 over $\mathbb{Q}$ (`11297` lines, `7055` nodes)
  - 2.2 KS07 Lemma 2.3 over $\mathbb{F}_2$ ($\mathbb{F}_4 \to \mathbb{F}_2$, `8743` lines, `5340` nodes)
  - 2.3–2.5 Repeated-factor $R_1$ over $\mathbb{F}_2, \mathbb{Q}, \mathbb{F}_3$ (`651`, `3455`, `1132` lines)
  - 2.6 Height-3 tower $R_3$ ($D_3 = 8$) over $\mathbb{F}_2$ (`1881` lines, `1104` nodes)
  - 2.7–2.8 Simple minimal $k=4, d=2, n=3$ exercising all 7 lemmas over $\mathbb{Q}$ (`49633` lines) and $\mathbb{F}_3$ ($\mathbb{F}_9 \to \mathbb{F}_3$, `45699` lines)
  - 2.9–2.11 Affine non-homogeneous identities over $\mathbb{Q}$ (including $\delta = 0$ directly, at recursion depth $n = 1$, and parallel affine hyperplanes: `2527`, `11645`, `9618` lines)
- **Suite 3:** KS07 unbounded-rank families verified ($\mathbb{F}_2$ $m=2..4$, $\mathbb{F}_3$ $m=2..3$; simple & minimal).
- **Suite 4:** 5/5 adversarial malformed proofs rejected (division gate, forged `A10+`, mismatched `R2`, unproved target, forged `proof.proved` with empty `lines`).

### 4.2 Independent Adversarial Stress Tests (Pass 1 + Pass 2, in-memory, zero stray files)
All 14 additional independent identities compiled and passed `verify_pc_proof(..., require_div_free=True)`:
- **Pass-1 stress cases (10/10 PASS):** non-simple `x(x+y)^2 + x^3 + x*y^2 = 0` over $\mathbb{F}_2$ (`19524` lines); non-minimal $k=6$ over $\mathbb{F}_2$ (`1245` lines); mixed-degree over $\mathbb{Q}$ (`4543` lines); $d=1$ over $\mathbb{F}_2$ (`626` lines); $d=0$ over $\mathbb{F}_2$ (`15` lines); zero $\beta_i$ over $\mathbb{Q}$ (`1530` lines); unused variable over $\mathbb{Q}$ (`3503` lines); char-2 $d=4$ `(x+y)^4 + x^4 + y^4 = 0` over $\mathbb{F}_2$ ($\mathbb{F}_8 \to \mathbb{F}_2$, `1178` lines); char-5 inseparable $d=5$ `(x+y)^5 - x^5 - y^5 = 0` over $\mathbb{F}_5$ ($\mathbb{F}_{25} \to \mathbb{F}_5$, `2049` lines); affine non-parallel over $\mathbb{F}_2$ (`9289` lines).
- **Pass-2 finite-field affine stress cases (4/4 PASS + verifier check PASS):**
  - `E1`: $x(x+1) + x^2 + x = 0$ over $\mathbb{F}_2$ ($\mathbb{F}_4 \to \mathbb{F}_2$, `1626` lines, `880` nodes)
  - `E2`: $(x+y)(x+y+1) + x(x+1) + y(y+1) = 0$ over $\mathbb{F}_2$ ($\mathbb{F}_4 \to \mathbb{F}_2$, parallel affine, `5663` lines, `3387` nodes)
  - `E3`: $x(x+1)(x+2) - x^3 + x = 0$ over $\mathbb{F}_3$ ($\mathbb{F}_9 \to \mathbb{F}_3$, degree-3 univariate affine, `6118` lines, `3788` nodes)
  - `E4`: $(x+y+1)(x+2y+2) - x^2 + y(y+2) + 1 = 0$ over $\mathbb{F}_3$ ($\mathbb{F}_9 \to \mathbb{F}_3$, non-parallel affine hitting $\delta = 0$ at depth $n=1$, `9712` lines, `6127` nodes)
  - Independent forged `proof.proved` rejection confirmed (`AssertionError`).

---

## 5. Final Audit Verdict

**`PASS`** — All Pass-1 blocking defects (`B1`–`B5`), metadata error (`M1`), and minor technical slips have been rigorously repaired and independently verified. `PROOF.md` provides a complete, self-contained, honest proof of Theorem 1 resolving Hrubeš–Tzameret's (*CCC 2009*, Section 3.4 & Appendix C.3) open problem of simulating Kayal–Saxena's depth-3 PIT algorithm in $\mathbb{P}_c(\mathbb{F})$ over arbitrary fields (with depth $O(\log^2(nd))$ and $\mathrm{NC}^2$-Frege proofs over $\mathbb{F}_2$), backed by a verified, standalone, zero-float constructive compiler and independent syntactic checker in `verify.py`.
