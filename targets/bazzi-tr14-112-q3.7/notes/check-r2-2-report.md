# Independent Check Report (`check-r2-2`) — `bazzi-tr14-112-q3.7`

- **Checker:** `check-r2-2`
- **Timestamp (UTC):** `2026-12-12T06:58Z`
- **Verdict:** **PASS** (full affirmative resolution, sharp exact inequality, dimension-free closed form, exact sharpness witness, and corollary verified; primary-source fidelity confirmed verbatim against published *CJTCS* 2015 Art. 2 PDF; 2 tiny non-blocking notation nits noted below).

## 1. Primary-Source Fidelity (`CJTCS 2015 Art. 2` / `ECCC TR14-112`)

Checked directly against `http://cjtcs.cs.uchicago.edu/articles/2015/2/cj15-02.pdf` (pp. 1–17 browsed verbatim) and `https://eccc.weizmann.ac.il/report/2014/112/`:

- **Question 3.7 (CJTCS 2015 p. 16):** Matches `TARGET.md` L21 verbatim: *"Does small-bias follow from pseudobinomiality in entropy? We know from Lemma 3.2 that $\epsilon$-pseudobinomiality in the $L_1$-sense implies $\epsilon$-bias. Does $\epsilon$-pseudobinomiality in the entropy-sense imply $\delta$-bias, where $\delta$ is small (e.g., $\delta = (\epsilon n)^c$, for some absolute constant $c > 0$)?"*
- **Definitions 3.1, 3.4, 3.5 & Lemma 3.2 (pp. 15–16):** Match `TARGET.md` L23–30 and `PROOF.md` L7–16. Confirmed Lemma 3.2 takes $I = \mathrm{supp}(z)$ for arbitrary nonzero $z \in \{0,1\}^n$, establishing that $I \subset [n]$ includes $I = [n]$ (and confirmed even-parity uniform distribution on $n = 2, 3, 4$ is a witness that excluding $I = [n]$ would make the claim false).
- **Corollary 3.6(b) (p. 16):** Matches `PROOF.md` L28/L92 verbatim (`sqrt((2 ln 2)(n δ + ε))`-pseudobinomial in $L_1$, stated for $\epsilon > 0$).
- **`CHARTER.md` L15 compliance:** Full exact-statement affirmative settlement for all $n \ge 1$ and $\epsilon \ge 0$, completely dimension-free (strictly improving on $(\epsilon n)^c$) and asymptotically exact to constant $\sqrt{2\ln 2}$.
- **Note on external citation:** `PROOF.md` L35 mentions *"cf. Bazzi Lemma 4.2"* — PDF browse truncated at p. 17 right after Definition 4.1, so the numbering "4.2" was not re-read, and Lemma 1 is completely self-contained (does not rely on Lemma 4.2).

## 2. Proof Review & Independent Zero-Float Verification

Every step of `PROOF.md` (Lemmas 1–3, Main Theorem Parts 1–3, Corollary) was verified line by line:
- Script written from scratch from `cj15-02.pdf` and `PROOF.md` **without reading the author's `verify.py`**:
  - Path: `targets/bazzi-tr14-112-q3.7/notes/check-r2-2-verify.py`
  - Command: `.venv/bin/python -B -W error -u targets/bazzi-tr14-112-q3.7/notes/check-r2-2-verify.py`
  - Result: **EXIT 0, `PASS`**, AST zero-float/zero-`Decimal`/zero-`math.log`/`sqrt` scan: `bad=[]`.
  - Uses pure `int` and `fractions.Fraction` with certified `artanh` Taylor-series interval enclosures (`ln_iv`, `lg_iv`, `entropy_iv`, `h2_iv`, `kl2_iv`, rigorous geometric remainder bound).
- Checks passed:
  1. **Lemmas 1 & 2** on 35 diverse distributions ($k = 1..4$: uniform, point masses $|\delta|=1$, even-weight uniform, biased product, 2-point sparse, random rational with zeros): exact `Fraction` identities $\mathbb{E}_u[\overline{\sigma_u\nu}(w)] = \mathrm{bin}_k(w)$ and $p(E)-p(O) = (-1)^{|u|}\delta_z$, plus interval overlap for Lemma 1 (width $< 10^{-20}$) and Lemma 2 lower bound for every $u \in \{0,1\}^k$.
  2. **Lemma 3** rigorously certified on 104 rational points in $[0, 1]$ (including $0, 10^{-3}, 10^{-4}, 10^{-6}, 1$ and negative symmetry).
  3. **Main Theorem (1)–(2) & Corollary** (with exact rational upper bound on $\delta$ via integer `isqrt`) verified with **zero fudge slack** on 35 distributions ($n = 1..4$) under both $H_{\mathrm{avg}}$ and $H_{\min}$, plus even-parity proper-subset counterexample ($n = 2, 3, 4$).
  4. **Sharpness Part (3)** for $n = 1..4$ and 6 rational $\delta^* \in [0, 1]$: exact $\mu \ge 0$, $\sum \mu = 1$, $\mathbb{E}[\chi_{e_1}] = \delta^*$, $\mathbb{E}[\chi_z] = 0$ ($z \notin \{0, e_1\}$), exact reversal symmetry across all $2^{|I|}$ shifts when $1 \in I$, log-sum inequality (exact equality at $k=1$, strict for $k \ge 2$, $0 < \delta^* < 1$), and asymptotic constant $\delta^2 / \psi(\delta) \to 2\ln 2$ at $\delta = 10^{-3}, 10^{-4}$.
- Author's `verify.py` executed blindly (without reading source): `.venv/bin/python -B -W error -u targets/bazzi-tr14-112-q3.7/verify.py` -> **EXIT 0, `PASS`**, AST scan `bad=[]`.

## 3. Non-Blocking Notation Nits (Informational)

1. **`PROOF.md` L79 & `TARGET.md` L35 (`Bern` sign convention):** $\mu(x) = 2^{-n}(1 + \delta^*(-1)^{x_1})$ gives $\Pr[X_1 = 0] = (1+\delta^*)/2$ and $\Pr[X_1 = 1] = (1-\delta^*)/2$, i.e. $X_1 \sim \mathrm{Bern}((1-\delta^*)/2)$ under the standard $\Pr[X_1=1]=p$ convention (writing $\mathrm{Bern}((1+\delta^*)/2)$ corresponds to $2^{-n}(1 - \delta^*(-1)^{x_1})$ with $\mathbb{E}[\chi_{e_1}] = -\delta^*$, still achieving $|\mathbb{E}[\chi_{e_1}]| = \delta^*$).
2. **`PROOF.md` L92 (Corollary $\epsilon = 0$ edge case):** CJTCS Corollary 3.6(b) states $\epsilon > 0$; at $\epsilon = 0$, part (2) gives $\delta = 0 \implies \mu = U_n$, so $0$-pseudobinomiality in $L_1$ holds trivially.
