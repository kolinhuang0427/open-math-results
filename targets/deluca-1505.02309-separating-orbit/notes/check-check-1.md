# Gate 1 Independent Check — `check-1` (PASS)

- **Target:** `targets/deluca-1505.02309-separating-orbit/` (`arXiv:1505.02309v1`, §5 L539–540; *EJC* **52**:59–73, Feb 2016, `doi:10.1016/j.ejc.2015.08.007`)
- **Verdict:** **PASS** (full unconditional disproof — zero defects found; 1 tiny optional bibliographic polish).

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- Extracted `tools/.arxiv_cache/eprint/1505.02309v1.src` (`paper.tex`) and `1608.03519v3.src` (`Coloring_August_19_2016_.tex`) to scratch:
  - `1505.02309v1` §5 L539–540 (`\begin{question}`): exact verbatim match.
  - `1505.02309v1` §2 L195–196, L215–219, §5 L452 (definitions of finite alphabet, uniform recurrence, $\Omega(x)$, $\varphi$-monochromatic factorization): exact match.
  - `1608.03519v3` (`Coloring_August_19_2016_.tex`): zero mention of $\Omega(x)$ or Question L539–540; confirms Lemma 3 reproduces its Theorem 1 (`\ref{M}`) verbatim with explicit credit.
- **DOI CSL-JSON (`doi.org`, 2/2 HTTP `200`):**
  - `10.1016/j.ejc.2015.08.007`: de Luca & Zamboni, *European Journal of Combinatorics* **52**:59–73 (Feb 2016). Match.
  - `10.1112/s0025579317000377`: Wojcik & Zamboni, *Mathematika* **64**(1):115–123 (Jan 2018). Match.
- **`tools/isitsolved_watch.py query --no-fail`:** `1505.02309` -> `{}`; `1608.03519` -> `{}`; `Zamboni` -> `{}`; `Wojcik` -> `{}`; `Luca` -> unrelated Lucas-number entries.
- **`CHARTER.md` L15:** Full unconditional disproof (`NO`): Theorem 1 gives uniformly recurrent $x \in (\{0,1\}^2)^\omega$ + surjective $2$-coloring with uncountably many exceptions and explicit non-exception $\mathcal{S}^2(x)$; Theorem 2 lifts to binary $\{0,1\}^\omega$ + surjective $10$-coloring with uncountably many exceptions and non-exception $\mathcal{S}^{10}(x')$.

## 2. Independent Proof Audit & Clean-Room Exact Verification

- **Lemma 1:** $\mathbb{Q}$-independence of $1, \sqrt{2}-1, \sqrt{3}-1$ via $2$-/$3$-adic valuation on $pq=0$; right-continuity of Sturmian cylinders on $[u,v)$ (`mod 1` handled cleanly); injectivity of $\theta \mapsto s^-_{\gamma,\theta}$ via $U \cap (V-\delta) \neq \emptyset$ and density of $\{n\gamma+\theta_1\}$. Airtight.
- **Lemma 2:** Non-periodicity of $x_1$ via irrational limiting frequency $\alpha = \sqrt{2}-1$; uniform recurrence of $x$ via Kronecker/Weyl + finite open cover of compact $\mathbb{T}^2$; $(x_1, s^-_{\beta,\theta}) \in \Omega(x)$ via Lemma 1(2) and orbit density on $(0,\varepsilon_1)\times(\theta,\theta+\varepsilon_2)$. Airtight.
- **Lemma 3 (Wojcik–Zamboni):** Well-definedness from non-periodicity, order-reversal WLOG $\varphi_w(u_i)=0$, inductive proof of $w \prec y_k$ and $S_{k+1} \le S_k$ contradicting $S_k \ge k$. Airtight.
- **Theorem 1:** Exact brackets $2/5 < \sqrt{2}-1 < 1/2 \implies x_1[0..3)=001$; both colors realized (`x[0..2) -> 0`, `x[2..3) -> 1`); uncountable exception slice via $\pi_1$ + Lemma 3; non-exceptions (`(y_1)_0 = 1`, e.g. $\mathcal{S}^2(x)$) via uniform recurrence of $1$ in $x_1$. Airtight.
- **Theorem 2:** 5-bit fixed-length injective code $C_0 = \{11000,11001,11010,11011\}$; exact sync (`110` iff $\equiv 0 \pmod 5$); uniform recurrence within $5(K+1)$; all $10$ colors realized on $\mathrm{Fact}^+(x')$; all 4 contradiction cases for $\gamma$ (short words forcing period $5p$, $\gamma=3$, $\gamma=2$ forcing $|W_0|\not\equiv 0\pmod 5$ and $\psi(W_1)=3$, $\gamma\in\{0,1\}$ contradicting Lemma 3); non-exception $\mathcal{S}^{10}(x')$. Airtight.
- **Clean-room verifier** (written & run *before* reading author `verify.py`):
  `scratch/clean_check_deluca.py` (`.venv/bin/python -B -W error -u`, exit `0`, zero float, pure `int`):
  `CLEANROOM_DELUCA_PASS checked_pairs=24 colors=10 slice=7 sum100=(41,73)`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Executed `.venv/bin/python -B -W error -u targets/deluca-1505.02309-separating-orbit/verify.py`: exit `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
- External AST audit (307 lines): imports `ast`, `fractions.Fraction`; `AST_BAD_OPS`: only `int // int` (`p // q` L36/L38) and `int % 5` (L109/L169/L182); `AST_BAD_CALLS: [(9, 'open')]` (self-AST check only). Zero float, zero cheating/tautologies.

## 4. Optional Non-Blocking Polish

- `COUNTEREXAMPLE.md` L144 Ref [2]: optionally add `(1):115–123` (Jan 2018) to *Mathematika* **64**.
