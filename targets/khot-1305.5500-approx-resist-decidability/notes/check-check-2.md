# Independent Checker Report — `khot-1305.5500-approx-resist-decidability` (`check-2`)

- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`verify.py`](../verify.py)
- **Independent Verifier:** [`notes/indep_check_check-2.py`](indep_check_check-2.py) (zero-float `int`/`Fraction` only)
- **Gate 2 Receipt:** [`notes/novelty-gate2-watch-1.md`](novelty-gate2-watch-1.md) (PASS, `#445`)
- **Verdict:** **PASS**

---

## 1. Primary-Source Statement Faithfulness

Checked directly against cached arXiv TeX sources in `tools/.arxiv_cache/eprint/`:

1. **KTW (`arXiv:1305.5500v2`, `characterization.tex`):**
   - `Def. 1.1` (`def:chars`, L322–333), `Def. 1.2` (`def:charp`, L413–424), `Def. def:cf` (L1435–1451), `Def. cvxptppred:dfn` (L1471–1484), and `Thm. sdp:thm` (L1506–1526) match `PROOF.md` §1.2 verbatim in every quantifier, index convention ($\{0\} \cup [k]$, $\zeta_{S,\pi,b} = \zeta_{S,\pi} \circ ((1,b)(1,b)^T)$), and Fourier normalization ($\rho(f) = |f^{-1}(1)|/2^k$). Note that sampling $\pi: S \to S$ uniformly (`L1462`, `L1515`) is equivalent to sampling a bijection $\pi: [t] \to S$ uniformly (`PROOF.md` L43–47).
   - Open questions in `characterization.tex` §1.2 (L433–446) — general decidability of $\mathcal{F}_{\mathrm{sym}}$, whether a 1-point or bounded-support vanishing measure on $\mathcal{C}(f)$ always exists, and the specific `ah2` Example 8.7 test case — match `TARGET.md` and `PROOF.md` §1.1 verbatim.
   - *Minor non-blocking bibliographic note:* `PROOF.md` L53 cites "by KTW §5 equivalent to standard approximation resistance"; in `arXiv:1305.5500v2` (`characterization.tex`), sections only run §1–§4, and the equivalence of strong and standard approximation resistance is discussed in §1 (L601–639) (whereas *STOC 2014* kept the `v1` title *"A Characterization of Strong Approximation Resistance"*). This does not affect Theorem 1 or Corollary 1, which directly concern $\mathcal{F}_{\mathrm{sym}}$ (`def:chars`).
2. **Potechin (`arXiv:1807.04421v2`, *STOC 2019*, `LTFpaper110218.tex`):**
   - §3.2 (L210–239) defines "unique games hard to weakly approximate" = strong approximation resistance = KTW criterion $\mathcal{F}_{\mathrm{sym}}$.
   - §10 ("Further Work", item 5, L1233) asks verbatim whether any predicate $P$ that is UG-hard to weakly approximate requires any vanishing measure $\Lambda$ certifying KTW to have more than one point. Theorem 1 and Corollary 1 resolve this in the affirmative for every $k \ge 6$, while honestly leaving the second question of item 5 (perfect integrality gap instances) and $k \in \{4,5\}$ open.
3. **Austrin–Håstad (`arXiv:1204.5662`, `journal3.tex`):**
   - Example 8.7 (L1526–1543): $P_{8.7}$ Fourier polynomial (L1534) and uniform distribution over $\{x_1 x_2 x_3 = -1, x_4 = +1\}$ (L1537) match `PROOF.md` Proposition 2 verbatim.
   - Examples 8.4/8.6 (`GLST+`, L1415 & L1437–1524): `GLST` polynomial (L1415) matches `PROOF.md` L249 on all $16$ inputs. *Minor non-blocking note:* `PROOF.md` L251 correctly identifies $\zeta_{\mathrm{AH}}(3,4) = -1$ with all other off-diagonals $0$ (achieved by $\mathrm{Unif}\{x_1 x_2 x_3 = +1, x_3 = -x_4\} \in \mathcal{D}(\mathrm{GLST}^+)$); `journal3.tex` L1511 itself contains a sign typo writing $x_1 x_2 x_3 = -1$ (on which `GLST` evaluates to $0$).

---

## 2. Proof Audit Summary

- **Lemma 1 (Fourier spectrum & hyperplane of $f_6$):** Disjoint indicator algebra is exact; all $64$ Fourier coefficients match, leaving only $\{1,2\}, \{1,3\}, \{2,3\}$ at level $t=2$ with weights $(\frac{1}{4}, \frac{1}{4}, \frac{1}{8})$, and $x_1 x_2 + x_1 x_3 - x_2 x_3 = 1$ holds identically on $f_6^{-1}(1)$.
- **Lemma 2 ($2$-point vanishing measure):** $\zeta_1 = \zeta(\mathrm{Unif}(C_0))$ and $\zeta_2 = \zeta(\mathrm{Unif}(C_1 \sqcup C_2))$ have zero biases and completely decoupled coordinates $\{4,5,6\}$, immediately killing odd $t \in \{1,3,5\}$ (sign-flip $b \mapsto -b$) and even $t \in \{4,6\}$ (flipping any $j^* \in S \cap \{4,5,6\}$). At $t=2$, $\frac{1}{6}(\frac{5}{16}) + \frac{5}{6}(-\frac{1}{16}) = 0$ cancels $(\delta_{M_+} - \delta_{M_-})$ identically. Thus $f_6 \in \mathcal{F}_{\mathrm{sym}}$.
- **Lemma 3 (No $1$-point vanishing measure):** Pushing forward $(\delta_\zeta)^{(2)} \equiv 0$ by $\Phi(M) = M(1,2)$ gives $\eta = 2(\delta_a - \delta_{-a}) + 2(\delta_b - \delta_{-b}) + (\delta_c - \delta_{-c}) \equiv 0$ for $(a,b,c) = (\zeta(1,2), \zeta(1,3), \zeta(2,3))$. Evaluating at $\{|c|\}$ gives parity contradiction unless $c=0$, which forces $a+b=0$, contradicting $a+b-c=1$.
- **Corollary 1 & Proposition 1:** Padding $k-6$ dummy coordinates scales nonzero $\Lambda^{(t)}$ by $\binom{6}{t}/\binom{k}{t}$ and preserves the hyperplane invariant, giving exact minimum support $2$ for all $k \ge 6$. In $\mathcal{F}_{\mathrm{part}}$, testing $M \mapsto M(1,2)$ against $\Lambda^S$ for $S \in \{\{1,2\},\{1,3\},\{2,3\}\}$ forces $\mathbb{E}_\Lambda[\zeta(1,2)]=\mathbb{E}_\Lambda[\zeta(1,3)]=\mathbb{E}_\Lambda[\zeta(2,3)]=0$, contradicting Lemma 1(2).
- **Propositions 2 & 3:** Both $P_{8.7}$ and $\mathrm{GLST}^+$ satisfy linear hyperplanes on their accepting sets ($x_1+x_4-x_1 x_4 = 1$ and $(x_2 x_3 + x_2 x_4 + x_3 x_4) - (2x_2 + x_3 + x_4 - x_1 x_3 + x_1 x_4) = -1$), certifying $0 \notin \mathcal{C}(P)$. Coordinate decoupling ($x_1$ in $P_{8.7}$) and explicit pair cancellation ($\widehat{P}(\{1,4\})=\widehat{P}(\{3,4\})=\frac{1}{16}$ with correlations $+\frac{1}{2}, -\frac{1}{2}$ and decoupled $x_2$ in $\mathrm{GLST}^+$) certify exact $1$-point vanishing.

---

## 3. Exact Arithmetic Verification

1. **Independent verifier ([`notes/indep_check_check-2.py`](indep_check_check-2.py)):** Written from primary definitions prior to inspecting `verify.py`; AST scan confirms `0` float literals, `0` `/` divisions, and no `float`/`numpy`/`scipy`/`math` usage (`int` & `fractions.Fraction` only). Executed via `.venv/bin/python -u targets/khot-1305.5500-approx-resist-decidability/notes/indep_check_check-2.py`: exits `0`, prints `PASS` across all 6 independent test functions (truth table, all 64 Fourier coeffs, $\Lambda^{(t)} \equiv 0$ for $t=1..6$, 1-point failures at $\zeta_1, \zeta_2, \frac{1}{6}\zeta_1+\frac{5}{6}\zeta_2$ and all 24 extreme vertices, exhaustive symbolic check of $\eta \equiv 0$, $k=7$ padding across $t=1..7$, `ah2` Ex 8.7 in $\mathcal{F}_{\mathrm{part}}$ & $\mathcal{F}_{\mathrm{sym}}$, and `GLST+` hyperplane + $\nu_{\mathrm{AH}}$ failure + $\nu^*$ 1-point vanishing across $t=1..4$).
2. **Author verifier ([`verify.py`](../verify.py)):** AST scan confirms `0` float literals, `0` `/` divisions, and no `float`/`numpy`/`scipy`/`math` usage. Executed via `.venv/bin/python -u targets/khot-1305.5500-approx-resist-decidability/verify.py`: exits `0`, prints `PASS` (Suites 1–5).
