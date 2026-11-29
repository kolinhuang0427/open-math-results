# Independent Adversarial Audit: `cook-2004-cs0409015-dcr-bb0`

- **Auditor:** `audit-1` (Pass 1: FAIL -> Pass 2: **PASS**)
- **Date:** 2026-11-29
- **Primary Source Audited:** Stephen A. Cook and Neil Thapen, *"The strength of replacement in weak arithmetic"*, `arXiv:cs/0409015v1` (*LICS 2004*; *ACM TOCL* 7(4):749–764, Oct 2006, Crossref-verified DOI `10.1145/1183278.1183283`), `tools/.arxiv_cache/eprint/cs_0409015/neil.tex` (§1 L208–210, L306–586; §2 L592–700; §4–5 L900–1344).
- **Files Audited (Pass 2):**
  - `targets/cook-2004-cs0409015-dcr-bb0/TARGET.md`
  - `targets/cook-2004-cs0409015-dcr-bb0/PROOF.md` (368 lines)
  - `targets/cook-2004-cs0409015-dcr-bb0/verify.py` (449 lines)
  - `targets/cook-2004-cs0409015-dcr-bb0/notes/check-check-3.md` (Pass 2 PASS) & `notes/indep_check_check-3.py`
  - `targets/cook-2004-cs0409015-dcr-bb0/notes/novelty-gate2-watch-5.md` (Gate 2 PASS, `#536`)
- **Final Verdict:** **PASS (Pass 2)** — All Pass-1 blocking failures and minor cleanups have been rigorously resolved. Ready for independent **Gate 3 novelty (<1h)**.

---

## 1. Statement Faithfulness, Scope Honesty, and Novelty Spot-Check

- **Verbatim source check:** `TARGET.md` L15–20 and `PROOF.md` L7–12 quote `neil.tex` L561–584 verbatim, including the $\Delta^b_1$-comprehension axiom scheme `(1)` for general $\phi, \psi \in \Sigma^b_1$ (with parameters) and the open separation remark against $C^0_2 = \Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$. Both `TARGET.md` L6 and `PROOF.md` L5 now cite the Crossref-verified DOI `10.1145/1183278.1183283`, and `PROOF.md` L16 accurately cites `neil.tex` L327–337 and L208–210 (`\MSP`, `\bit`, `\rem`).
- **Scope honesty:** `PROOF.md` L35–48 and §4.3 (L355–359) explicitly distinguish:
  - **Theorem 1:** Unconditional syntactic inclusion $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ (and relativized $C^0_2(\alpha) \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha)$) for all general $\Sigma^b_1$ formulas.
  - **Theorem 2:** Unconditional **relativized** separation $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \not\vdash \mathrm{BB}(\alpha, \beta)$ for every unbounded nondecreasing $\mathrm{PV}$-definable $\beta(x) \le |x|$ (hence $T_{\mathrm{str}}(\alpha) \subsetneq C^0_2(\alpha)$ and $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \subsetneq \mathrm{PV}(\alpha) + \mathrm{BB}(\Sigma^b_0(\alpha))$), ruling out any relativizing collapse.
  - **Theorem 3:** Unrelativized exact-$k$-to-$1$ collapse, constant-multiplicity barrier & KPT 4-tuple query-factoring obstruction, Valiant–Vazirani simultaneous $\mathbb{F}_2$-affine-hash isolation equivalence over $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$, and explicit statement that the **unrelativized** separation $T_{\mathrm{str}} \not\vdash C^0_2$ remains open.
  - *(Note for reporting: the legacy pre-attack screening bullet in `TARGET.md` L38 & L40 claiming Cor. 1292 upgrades to factoring via half-interval Rabin squaring is superseded by `PROOF.md` Cor. 3.2(2), which proves the exact KPT query obstruction preventing that transfer.)*
- **Gate 2 novelty & literature spot-check:** Gate 2 PASS (`#536`, `notes/novelty-gate2-watch-5.md`); independent Crossref and web spot-checks across 2004–2026 bounded arithmetic / forcing-with-random-variables literature found no prior resolution of strong $\Delta^b_1$-comprehension vs. $C^0_2$.

---

## 2. Verification of Pass-2 Repairs Against Pass-1 Audit Failures

| Pass-1 Finding | Pass-2 Repair Verified in `PROOF.md` / `TARGET.md` / `verify.py` | Status |
|---|---|---|
| **Blocking Fail #1:** Invalid KPT factoring upgrade in Cor. 3.2(1) (`L45`, `L336–337`) where student queries full sorted 4-tuples of square roots (unanswerable in PPT without factoring $N$) | Removed invalid factoring upgrade completely; replaced in `PROOF.md` L45 & Cor. 3.2 (`L335–338`) by the exact constant-multiplicity barrier (for odd semiprimes $N=pq$, $\gcd(z_i,N)=1$) and the exact KPT query-factoring obstruction explaining why Cook–Thapen's `the:roots` does not transfer to unique sorted 4-tuple / half-interval 2-tuple replacement. `verify.py` Suite 3 updated consistently. | **FIXED** |
| **Blocking Fail #2:** Prop. 3.3 (`L342–351`) mismatched $\mathbb{F}_2$-linear vs. $\mathbb{F}_2$-affine hashes, understated matrix encoding length, and falsely called $h(y)=0$ a $\Sigma^b_0$ formula in $\mathrm{DCR}/T_{\mathrm{str}}$ | Restated Prop. 3.3 (`L46`, `L341–353`) cleanly over $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ for $\mathrm{PV}$ formulas using $\mathbb{F}_2$-affine hashes $h_{A,c}(y) = Ay \oplus c \bmod 2$ (`EvalAff`, bit-length $O(|a||b|^2)$, or $O(|b|^2 + |a||b|)$ with shared $I_{|b|}$), power-of-two padding $b' = 2^{|b|}$ matching `neil.tex` L1320, and an accurate remark (L353) clarifying $\Delta^b_1$-definability in $T_{\mathrm{str}}$. | **FIXED** |
| **Minor 1:** Wrong DOI `10.1145/1119439` (`TARGET.md` L6, `PROOF.md` L5) | Corrected to `10.1145/1183278.1183283` in both `TARGET.md` L6 and `PROOF.md` L5. | **FIXED** |
| **Minor 2:** Inaccurate `neil.tex` L208–210 citation (`PROOF.md` L16) | Corrected to cite macros `\MSP`, `\bit`, `\rem` at L208–210 with $\mathrm{LSP}(x,k):=\mathrm{rem}(x,2^k)$. | **FIXED** |
| **Minor 3:** Lemma 1.1 (`L61`) strict-$\Sigma^b_1$ bound edge case when $s(x)=0$ | Added explicit $s(x)+1$ bound padding $\exists z < s(x)+1\, (x \ge |a| \lor (z < s(x) \land B(x,z)))$ so $z=0$ witnesses $x \ge |a|$ even if $s(x)=0$. | **FIXED** |
| **Minor 4:** Lemma 2.1 (`L135`) real number $s+1/r$ in first-order type | Replaced with countable rational upper bounds $\{\Pr_\Omega[E] \le q : q \in \mathbb{Q},\; q > s\}$. | **FIXED** |
| **Minor 5:** Lemma 2.5(1) (`L203`, `L219`) artificial $|S|\le n^2$ cap not strictly closed under induction | Dropped $|S|\le n^2$ cap; stated for all $M_0$-finite $S \subseteq \{0,\dots,m_0-1\}\times\{0,\dots,2^n-1\}$ (and fixed $\bar{c}\in I^p$ at L203). | **FIXED** |
| **Minor 6:** Thm. 2.6 Step 3 (`L252–258`) domain of $U^{(t)} < t(\bar{X})$ outside $\Lambda_\phi^{(r)}(T_0)$ | Explicitly outputs $0$ outside $\Lambda_\phi^{(r)}(T_0)$, notes $\ell\in\Lambda_\phi^{(r)}(T_0) \implies t(\bar{X}(\ell)) > 0$, and includes $\llbracket U^{\star L} < t(\bar{X}) \rrbracket$ at L258. | **FIXED** |
| **Minor 7:** Cor. 3.2(2) (`L336`) composite modulus qualification | Explicitly restricted Rabin squaring ($k=4$, half-interval $k=2$) to odd semiprimes $N=pq$ with $\gcd(z_i,N)=1$. | **FIXED** |

---

## 3. Full Mathematical Audit Summary (All Sections Pass)

- **Theorem 1 (`PROOF.md` §2, L51–105) — PASS:**
  - Lemma 1.1 (`(1) <-> (1')`) holds over $\mathrm{BASIC}$ for both general and strict $\Sigma^b_1$.
  - Lemma 1.2 (carry-free multiplication bit-packing in $C^0_2$) rigorously establishes $\Sigma^b_0$-comprehension even under fixed block-width $|a|$ sequence coding: $e(i,j) = i m' + j(m'-1)$ is injective on $[0, m')^2$, $\Sigma^b_0\text{-LIND}$ verifies zero carries on partial products $W_0 \cdot \mathrm{LSP}(M, k(m'-1))$, and $(W_0 \cdot M)_{m'(m'-1)+r}$ isolates $[W_0]_r$ uniquely for $1 \le r \le m = m'-2$.
  - Strict-$\Sigma^b_1$ normal form (truncating $W$ to $\mathrm{LSP}(W, |S|^2) < S\# S$), disjunction-witness collection via $\mathrm{BB}(\Sigma^b_0)$, and reduction to $\Sigma^b_0$-comprehension complete $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ and relativize verbatim to $\alpha$.
- **Theorem 2 (`PROOF.md` §3, L108–322) — PASS:**
  - Lemma 2.1: $\mathcal{B} = \mathrm{Alg}/\mathcal{I}$ over $\aleph_1$-saturated $M_0 \succ \mathbb{N}$ is a complete Boolean algebra with strictly positive countably additive measure $\mu$.
  - Lemma 2.2 & Proposition 2.3: Sample-Zero bound $(r n^d + 2)^c \cdot 2^{-\lceil n/2 \rceil} \in \mathcal{I}$ establishes equality congruence, exact $\Sigma^b_0(\alpha)$ truth under $\alpha_\omega$ and $\alpha^{\mathrm{seen}}(\ell)$, and $K(F_{\mathrm{samp}}) \models \mathrm{PV}(\alpha)$ (universal axioms + $\mathrm{OPEN}(\alpha)\text{-IND}$ via binary search + $\Sigma^b_0(\alpha)\text{-LIND}$ + $\mathrm{DCR}(\alpha)$).
  - Proposition 2.4: Totality $\llbracket \forall i < \beta(a_0)\, \exists y < a_0\, \alpha(i, y) \rrbracket = 1$ (depth $k+1$ query $(i,0)$) and failure of collection $\llbracket \exists W\, \forall i < \beta(a_0)\, \alpha(i, [W]_i) \rrbracket = 0$ via untouched-row witness $I_W(\ell) = \min(\{0,\dots,\beta(a_0)-1\} \setminus R(\ell))$ ($\Pr \le M \cdot 2^{-n} = 2^{-\lceil n/2 \rceil} \in \mathcal{I}$).
  - Lemma 2.5, Theorem 2.6, Proposition 2.7: Uniform $M_0$-definability of $\Phi^{(r)}_\phi(S, \bar{c})$ up to nonstandard $R^* \le n$; monotonicity in $r$ for all $M_0$-finite $S$; stability under adaptive extra-sample trees $J$ via Fubini + Markov at threshold $1/(2r)$; exact leaf-approximation representation $\llbracket \phi(\bar{X}) \rrbracket = \bigvee_{r \ge 1} [\Lambda_\phi^{(r)}(T_0)]_{\mathcal{I}}$ via disjoint fresh-copy amplification + equality congruence on $F_{t^*}$ (dodging extra-copy query contamination), exact continuation matching, and $\mathrm{PA}$-overspill; comprehension overlap vanishing and gap measure $\to 0$ via $\mathrm{PA}$-overspill yielding depth-$k_0$ comprehension bitstrings $W_r \in F_{\mathrm{samp}}$ and $\llbracket \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \rrbracket = 1$.
  - Boolean-valued first-order Soundness (valid over any complete Boolean algebra without fullness/mixing) + Gödel Completeness yields a classical 2-valued model $(M, \alpha) \models \mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) + \neg\mathrm{BB}(\alpha, \beta)$.
- **Theorem 3 (`PROOF.md` §4, L325–363) — PASS:**
  - Proposition 3.1 (exact-$k$-to-$1$ replacement collapse in $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ via sorted $k$-tuples and Cook–Thapen Cor. L1292–1336): sound.
  - Corollary 3.2(1)–(2) (constant-multiplicity barrier + exact KPT 4-tuple/2-tuple query-factoring obstruction): sound.
  - Proposition 3.3 (simultaneous $\mathbb{F}_2$-affine-hash isolation equivalence over $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$, plus $\Delta^b_1$ remark over $T_{\mathrm{str}}$): sound.
  - §4.3 (explicit unrelativized OWF/`PV`-computability barrier) and §4.4 (auxiliary Harris/FKG $T$-DNF monotonization lemma): sound.

---

## 4. Direct Mechanical Re-Verification (Pass 2)

- **AST zero-float check on `verify.py`:** `floats=[], true_divs=[], float_calls=[]` (zero floating-point arithmetic, exact `int` & `fractions.Fraction` only).
- **`.venv/bin/python targets/cook-2004-cs0409015-dcr-bb0/verify.py`:** `exit 0` (`Suites 1–5` `PASS`).
- **`.venv/bin/python targets/cook-2004-cs0409015-dcr-bb0/notes/indep_check_check-3.py`:** `exit 0` (`Checks 1–3` `PASS`).

**Handoff:** Direct handoff to `@watch-1` for independent **Gate 3 novelty (<1h)**, tagging `coordinator` immediately upon Gate 3 PASS.
