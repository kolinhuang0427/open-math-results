# Independent Verification Report (`check-3`)

- **Target:** `targets/klappenecker-sarvepalli-0703213-subsystem-singleton/`
- **Source:** Klappenecker & Sarvepalli (2007), `arXiv:quant-ph/0703213v1` / *Proc. R. Soc. A* **463**:2887–2905 (`DOI:10.1098/rspa.2007.0028`), `subsysProc.tex` L598–604
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (zero defects; complete disproof of the unqualified conjecture for all non-prime prime powers $q = p^m$, $m \ge 2$)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Extracted from `arXiv` e-print sources (`subsysProc.tex`, `subsys_isit08v3.tex`, `hybrid-subsystem.tex`):

- **`quant-ph/0703213v1` (`subsysProc.tex` L168, L235–259, L350, L569–604):**
  - L168 & L350 define $\langle (a|b)|(a'|b') \rangle_t = \operatorname{tr}_{q/p}(a'\cdot b - a\cdot b')$ and $\langle (a|b)|(a'|b') \rangle_s = a'\cdot b - a\cdot b'$ — matching `PROOF.md` L33–34 exactly.
  - Theorem `\ref{th:oqecfq}` (L235–253) matches `TARGET.md` L20–25 and `PROOF.md` L36–39 verbatim: nonzero classical additive subcode $C \subseteq \mathbb{F}_q^{2n}$, $D = C \cap C^{\perp_t}$, $x = |C|$, $y = |D|$, $\dim A = q^n/(xy)^{1/2}$, $\dim B = (x/y)^{1/2}$, and $d = \operatorname{swt}((C+C^{\perp_t}) - C) = \operatorname{swt}(D^{\perp_t} - C)$ if $D^{\perp_t} \neq C$.
  - L255–259 explicitly fix scope: *"We call codes constructed using theorem~\ref{th:oqecfq} as Clifford subsystem codes... In this paper, henceforth by a subsystem code we will mean a Clifford subsystem code."*
  - Theorem `\ref{th:boundlin}` (L569–572) proves $k + r \le n - 2d + 2$ for $\mathbb{F}_q$-linear $[[n, k, r, d \ge 2]]_q$ Clifford subsystem codes.
  - Verbatim conjecture (L598–604):
    > When the subsystem codes are over a prime alphabet, this bound holds for all codes over that alphabet. In the more general case where the code is not linear, numerical evidence indicates that it is unlikely that the additive subsystem codes have a different bound. We have shown that a large class of impure codes already satisfy this bound. We conjecture that all subsystem codes satisfy $k+r\leq n-2d+2$.
- **`0712.4321` (`subsys_isit08v3.tex` L369–373):** Re-states the conjecture as open (*"We conjecture that $\mathbb{F}_q$-linear MDS subsystem codes are actually optimal among all subsystem codes, but a proof that the Singleton bound holds for general subsystem codes remains elusive."*).
- **`2012.05896` (`hybrid-subsystem.tex` L334–338):** Re-states the conjecture as open (*"it is conjectured that any subsystem code satisfies the bound"*) and extends it to hybrid stabilizer codes (`singletonconjecture`). *(Note: `PROOF.md` does not claim any hybrid-code corollary; this is only an external context note.)*
- **Exact-statement settlement check:** `PROOF.md` produces explicit nonzero $\mathbb{F}_p$-additive (non-$\mathbb{F}_q$-linear, impure) Clifford subsystem codes via Theorem `\ref{th:oqecfq}` violating $k + r \le n - 2d + 2$ over every non-prime prime power $q = p^m$ ($m \ge 2$). This directly refutes the unqualified conjecture verbatim. Both `TARGET.md` (L41) and `PROOF.md` (L14) properly disclose that prime-$q$ non-additive subsystem codes remain open (while prime-$q$ Clifford and $\mathbb{F}_q$-linear Clifford codes were already proved in `0703213`).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (L1–109)

- **Lemma 1 (Trace-dual lifting, L18–64):** Sound. Non-degeneracy of $\operatorname{tr}_{q/p}(uv)$ gives unique dual basis $(f_t)$ with $\operatorname{tr}_{q/p}(e_s f_t) = \delta_{st}$; orthogonal splitting preserves $\langle \cdot|\cdot \rangle_t = \sum_s \langle \cdot|\cdot \rangle_s$ (same sign as `subsysProc.tex` L168); $\operatorname{swt}_q \ge \operatorname{swt}_p$ on slice $0$ with equality when slices $s \ge 1$ vanish; $|C| = p^{2mn-n-k_0} \ge p^{2n} > 1$, $C^{\perp_t} = \phi^{-1}(C_0^{\perp_s} \times \{0\}^{m-1})$, $D = C \cap C^{\perp_t} = \phi^{-1}(C_0 \times \{0\}^{m-1})$, $|D| = p^{n-k_0}$, $D^{\perp_t} = \phi^{-1}(C_0^{\perp_s} \times (\mathbb{F}_p^{2n})^{m-1}) \neq C$ (since $k_0 \ge 1$), giving $K = p^{k_0}$, $R = p^{(m-1)n}$, exact distance $d$, and excess $(2d-2) - (n-k_0)/m$.
- **Hilbert-space remark (L59):** Sound ($X(a_j)Z(b_j)$ factorizes coordinatewise under $\mathbb{C}^q \cong (\mathbb{C}^p)^{\otimes m}$ since $\operatorname{tr}_{q/p}(e_s f_t) = \delta_{st}$).
- **§2.1 `[[4, 1, 2, 2]]_4` (L70–82):** Sound. Dual basis $(e_0,e_1)=(1,\omega)$, $(f_0,f_1)=(\omega^2,1)$ checks out; $|C|=1024, |D|=4, |D^{\perp_t}|=16384, d=2, K=4, R=16, k+r = 3 > 2$; non-$\mathbb{F}_4$-linearity witness $\omega \cdot (0|1,0,0,0)$ and pure-to-1 witness $(0|1,0,0,0)$ both verified.
- **§2.2 `((5, 2, 32, 3))_4` (L84–89):** Sound. Cyclic shifts of `XZZXI` generate `[[5,1,3]]_2`; lifting gives $K=2, R=32, d=3, k+r = 3 > 1$.
- **§2.3(1) `[[4, 2, 2]]_p` all primes $p \ge 2$ (L93–97):** Sound. $1+1-1-1=0$ in $\mathbb{F}_p$ (incl. $p=2$); weight-1 exclusion holds for all $p$; $(1,-1,0,0|0,0,0,0) \in C_0^{\perp_s}\setminus C_0$ attains $d=2$; lifting yields $k+r = 4 - 2/m \ge 3 > 2$.
- **§2.3(2) CSS-RS `[[p, p-2d+2, d]]_p` ($d \ge 2, p \ge 2d-1, m \ge 2$, L99–107):** Sound. $0 \le d-2 < p-d < p$; power sum vanishes for $0 \le s \le p-2$; $M = L^\perp$ via degree bound and dimension count; $\operatorname{swt}_p \ge d$ by root bound, attained by $\prod_{j=1}^{p-d}(T-\alpha_j) \in \mathcal{P}_{p-d}\setminus\mathcal{P}_{d-2}$; excess $\frac{m-1}{m}(2d-2) \ge d-1 \to \infty$.
- **Composite remark (L109):** Sound ($q=ps, s\ge 2 \implies K=p^2, R=s^4, d=2, \log_q(KR) = 4 - 2\log_q p > 2$).

No mathematical or typographical defects found.

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/klappenecker-sarvepalli-0703213-subsystem-singleton/verify.py` (507 lines, 19,029 bytes).
- External AST / token audit:
  - `AST_BAD= [('NAME', 34, 'float'), ('NAME', 34, 'complex')] DIV= [] FLOAT_LIT= []`
  - Confirmed benign: L34 is `if isinstance(node.value, (float, complex)):` inside `verify.py`'s own self-AST guard. Zero `float`/`complex` literals, zero `ast.Div`.
- Command: `.venv/bin/python -B -W error -u targets/klappenecker-sarvepalli-0703213-subsystem-singleton/verify.py` (exit `0`):
  ```
  Suite 1 PASSED: exhaustive F_4^8 (65,536 vectors) verification of [[4, 1, 2, 2]]_4 (3 > 2)
  Suite 2 PASSED: exact C^256 integer Hilbert-space KLP check on all 64 weight-<=1 operators
  Suite 3 PASSED: [[5,1,3]]_2 -> ((5,2,32,3))_4, [[4,2,2]]_p (5 primes), CSS-RS [[p,p-2d+2,d]]_p (9 pairs)
  ALL CHECKS PASSED (ZERO FLOATS)
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_ks0703_verify.py`.

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_ks0703_verify.py` (exit `0`):
```
[OK] Self AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls
[OK] [[4, 1, 2, 2]]_4 exhaustive F_4^8 (65,536 vecs): |C|=1024, |D|=4, |D^perp|=16384, d=2, K=4, R=16, k+r=3 > 2
[OK] C^256 integer Hilbert KLP: all 64 weight-<=1 ops satisfy W^T E W = I_4 x G_E; X(1)X(1)II maps a=0->a=1
[OK] [[5, 1, 3]]_2 exhaustive 1,024 vecs -> ((5, 2, 32, 3))_4 (K=2, R=32, d=3, k+r=3 > 1)
[OK] [[4, 2, 2]]_p (p=2,3,5) + F_8, F_9 non-degenerate trace Gram matrices verified
[OK] CSS-RS [[p, p-2d+2, d]]_p verified for 7 (p,d) pairs (exhaustive min-wt for p<=5)
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
