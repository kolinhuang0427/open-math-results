# Independent Mechanical & Statement Check — `nishimura-1401.2929-qip-1qfa-cprover`

**Verdict: `PASS`** (independent zero-float exact verification + primary-source statement & model-compliance check + author `verify.py` AST & execution check).

## 1. Primary-Source & `CHARTER.md` L15 Statement Check

Checked directly against cached arXiv source `tools/.arxiv_cache/eprint/1401.2929.src` (`NY-QIP-III-posting-2014.tex`, `v2`, 15 Aug 2014):

- **Section 7, item (1) (`NY-QIP-III-posting-2014.tex` L1722–1725):** Verbatim match to `TARGET.md` L20.
- **Model definitions (`NY-QIP-III-posting-2014.tex` L562–823):**
  - 1qfa verifier (L682–689): right-moving ($d = +1$), always halts after reading $\$$ and projective measurement (in at most $|x|+2$ steps). `PROOF.md` matches exactly, and $V_\$$ maps all of $Q_{\mathrm{non}} \times \Gamma$ into $(Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}) \times \Gamma$.
  - Prover strategy (L700–706): $\{U_{P,i}^x\}_{x \in \Sigma^*, i \in \mathbb{N}^+}$ with $U_{P,i}^x = S_{P,i}^x \otimes I$, $\dim(S_{P,i}^x) < \infty$, allowed to depend on input $x$ and step $i$. `PROOF.md` matches exactly.
  - Classical prover (L803–807): unitary operators with entries in $\{0, 1\}$ on $\mathcal{M} \otimes \mathcal{P}$ (note footnote 6 on L806 acknowledges a stricter classical-communication-cell analogue; explicitly disclosed as out of scope in `TARGET.md` L31 and `PROOF.md` L8).
  - Error & class definition (L764–787): $\mathrm{QIP}(\mathcal{R}) = \bigcup_{\epsilon > 0} \mathrm{QIP}_{1/2+\epsilon, 1/2+\epsilon}(\mathcal{R})$ with soundness requiring $p_{\mathrm{rej}}(x, P^*, V) \ge b$ for all $x \notin L$ and all $P^*$. `PROOF.md` proves $L_{\mathrm{eq}} \in \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ for every $\epsilon \in (0, 1)$ (taking any $\epsilon \in (0, 1/2)$ gives $L_{\mathrm{eq}} \in \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$).
  - Containment & collapse (L815–823): Proposition `\ref{public-cprover}` proves $\mathrm{QIP}(1\mathrm{qfa}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ and cites `[NY09, Theorem 4.1]` for $\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$.
- **`CHARTER.md` L15 completeness:** Completely settles the first separation $\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ unconditionally for every $\epsilon \in (0, 1)$ (clearly disclosing that the second separation for `2qfa, poly-time` and footnote 6's stricter variant are not claimed).

### Minor non-blocking prose/code notes
1. `PROOF.md` L79 says each prover involution acts nontrivially on at most $\Gamma \times \Delta^t$; to match `1401.2929v2` L702–703 ($S_{P,i}^x \otimes I$ on an initial finite segment), formally $S_{P,i}^x$ acts on $\Gamma \times \Delta^{nt}$ (identity on blocks $\neq i$) tensored with $I$ on cells $> nt$, of finite dimension $|\Gamma|(K+1)^{nt}$.
2. `PROOF.md` L63–66 uses Sylvester–Hadamard $H_{4^m}$ (symmetric, with both first row and first column identically $+1$), so both the split (first column) and recombination (first row) properties hold exactly.
3. `verify.py` L95 has a harmless redundant assertion (`and ... or src in basis_set`), and L428 defines an unused local variable `bound_member_off` (L520 checks `bound_general`).
4. `PROOF.md` L172 cites `targets/nishimura-0410040-qip-1qfa-hierarchy/PROOF.md` §3 in addition to `[NY09, Theorem 4.1]` (the published *JCSS* 2009 theorem already cited by `1401.2929v2` L822).
5. `PROOF.md` L175 (non-essential remark on quantum provers breaking soundness on $a^n b^m$) uses that $U_{P,i}^x$ depends on $x$ (specifically $m$) to set $\lambda_m(B^t) = 1$ on the final `b`.

## 2. Independent Exact-Arithmetic Verification (`check1_nishimura.py`)

Script saved at `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_nishimura.py` (written from first principles before reading author's `verify.py`). Executed with `.venv/bin/python -B -W error -u`: **exit `0`**, all checks passed:

0. **Self-AST purity:** zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`, zero `math`/`cmath`.
1. **Complete verifier $V_{1,1}$ (`s=1, t=2, d=1, K=4`):** exact $|Q_{\mathrm{non}}|=8, |Q_{\mathrm{acc}}|=2, |Q_{\mathrm{rej}}|=16, |\Gamma|=67$ (matches $3(K+1)^t - K^t + 2\cdot 4^s$), total dim $= 26 \times 67 = 1742$; all 4 complete matrices $V_\cent, V_a, V_b, V_\$$ verified exact sparse $V^\top V = V V^\top = I_{1742}$; always-halting verified on all 536 states in $Q_{\mathrm{non}} \times \Gamma$ under $V_\$$.
2. **Honest completeness:** exact $p_{\mathrm{acc}} = 1, p_{\mathrm{rej}} = 0$ on $\varepsilon, ab, aabb$ (structural invariant checked at every prefix), plus exhaustive involution check $f(f(g,y)) = (g,y)$ on all $\Gamma \times \Delta^t$ for $n=1$.
3. **Adversarial soundness:** 48 exact runs across 12 non-members (`a, b, ba, aba, aa, bb, aab, abb, aabba, baab, aaab, abbb`) and 4 adversarial bijection strategies (`align_S1`, `align_S0`, `half_split`, `cross_w`) — all satisfy invariant (1)–(3), $p_{\mathrm{acc}} + p_{\mathrm{rej}} = 1$, Case 1 $\le 1/16$ on $x \notin a^*b^*$, and $p_{\mathrm{acc}} \le 7/8$ (max observed `81/256`).
4. **Quantum-prover remark:** exact Sylvester–Hadamard reversal achieves $p_{\mathrm{acc}} = 1$ on `a, b, aab, abb`.
5. **Analytic bounds:** squared central-binomial inequality $\binom{2t}{t}^2 (2t+1) \le 16^t$ verified for $t = 1..200$, parameter choices verified for $\epsilon \in \{1/2, 1/3, 1/10, 1/100\}$, and Vandermonde identity $\sum_{k=0}^t \binom{t}{k}^2 = \binom{2t}{t}$ verified for $t = 1..20$.

## 3. Author `verify.py` Audit & Run

- AST audit: `lines=625, floats=0, divs=0, float_names=0 ([])` (uses stdlib `collections, fractions, itertools, math.comb` — exact integer/rational arithmetic only).
- Execution: `.venv/bin/python -B -W error -u targets/nishimura-1401.2929-qip-1qfa-cprover/verify.py` → **exit `0`**, `ALL VERIFICATION SUITES PASSED` (`|Q_non|=8, |Q_acc|=2, |Q_rej|=16, |Gamma|=67, dim=1742`).
