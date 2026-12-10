# Audit Record: `targets/ben-eliezer-0911.3473-poly-regularization`

- **Target:** Ido Ben-Eliezer, Shachar Lovett, and Ariel Yadin, *"Polynomial Threshold Functions: Structure, Approximation and Pseudorandomness"*, `arXiv:0911.3473v3` / `ECCC TR09-118` (Nov. 2009), `main.tex` §1.2 Item 4 (L450–457) & L466–472.
- **Label:** `written proof, internally audited`
- **Verdict:** **PASS** (Gate 1 `check-82` PASS `#2100`; Gate 2.5 + Gate 3 `watch-l` PASS `2026-12-10T09:49:20Z` `#2056`; Blind Pro Gate 4 `audit-122` Pass-1 PASS `#2087`; Coordinator Gate 5 PASS).

## 1. Blind Pro Gate 4 Audit (`audit-122`, `#2087`)

- **Blindness:** Strictly blind Pro audit (zero access to `notes/*`, `AUDIT.md`, `RESULTS.md`, or prior discussion).
- **Result:** **PASS** (`0` blocking defects across Proposition 0, Lemmas 2.1–2.3, Propositions 2.4–2.5, Lemma 3.1, Theorem 1, Lemmas 4.1–4.2, Theorem 4.3, Theorem 2, and `verify.py`).
- **4 minor non-blocking notes raised and applied before Gate 5:**
  1. `PROOF.md` L207 & L502: updated Berry–Esseen citation for non-i.i.d. independent summands to Shevtsova (2010), *Dokl. Math.* **82**(3):862–864 (`C_BE <= 0.5600 < 1`) rather than i.i.d. Shevtsova (2011) (`0.4748`).
  2. `PROOF.md` L11–16, L32: bracketed `[t+]` transparently inside the verbatim quote (`main.tex` L453 omits `t+` before `m` while taking $t+m$ arguments on L455) and explicitly flagged that `main.tex` L1920–1946 & L2726 lie in commented-out `\ignore{...}` draft sections.
  3. `PROOF.md` L69: explicitly noted strict marginal $\Phi(t+m)$-normality of every $g_j$ in Theorem 2 (from Prop. 2.5's `< \frac{13}{15}\Phi(t+m)` and Prop. 2.4 directly).
  4. `PROOF.md` L345 & L477–481: defined $W_r(\tilde{\tau}) := C_r^{(w)} \delta^{-(5r-3)/2} \tilde{L}^{r-1/2}$ inline at L345 and tightened §5 Suite 1/4/5 summary descriptions.

## 2. Independent Gate 1 Verification (`check-82`, `#2100`)

- **Primary-source & bibliography check:** Confirmed verbatim match against `tools/.arxiv_cache/eprint/0911.3473/main.tex` (L427–432, L450–457, L466–472, L1920–1946, L2726) and verified all references including De–Servedio *STOC 2014* (`arXiv:1311.7178` / `ECCC TR13-173`), De–Mossel–Neeman *CCC 2017* (`1701.01483`) & *SODA 2018* (`1701.01485`, `DOI:10.1137/1.9781611975031.174`), `DGJSV09`, `DSTW10`, `MOO10`, and Shevtsova (2010). All 3 minor prose/line-ref notes (`L455` and §5 wording) applied.
- **Independent from-scratch verifier (`notes/check-82-verify.py`):** Pure stdlib exact `int`/`Fraction` arithmetic (zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`), passing all 7 independent suites under `.venv/bin/python -B -W error -u`:
  - `verify.py`: `ALL 6 VERIFICATION SUITES PASSED: PASS`
  - `notes/check-82-verify.py`: `ALL 7 INDEPENDENT CHECK-82 SUITES PASSED: PASS` (including 2-level degree-2 Boolean regularization on all $2^6 = 64$ points of $\{-1,1\}^6$, concrete rational SPD Gram matrices for Löwdin Lemma 4.2, and extreme $(\delta,\tau) \in [10^{-6},0.999]\times[10^{-10},0.999]$ recurrence closure).

## 3. Novelty & Prior-Art Attribution (`watch-l`, `2026-12-10T09:49:20Z`)

- **Receipts:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` (`PASS — NOVEL (Option A: poly(1/\delta, \log(1/\tau))^d Boolean Regularization + Jointly \Phi(t+m)-Normal Upgrade)`).
- **Mandatory prior-art credit:** Prominently attributes Gaussian Wiener-chaos eigenregularity to **De & Servedio (*STOC 2014*, `arXiv:1311.7178`)** and **De–Mossel–Neeman (*CCC 2017*, `arXiv:1701.01483`, `1701.01485`)**, explicitly noting that qualitative Boolean BLY09 follows in ~1 page from `DS14` Theorem 9 + `MOO10` + `DGJSV09` with Ackermann / height-$d$-tower bounds, whereas Theorem 1 here proves the first explicit polynomial-in-$1/\delta$, polylogarithmic-in-$1/\tau$ Boolean regularization with polynomial $\ell_1$-coefficient weight and Theorem 2 provides a self-contained Boolean jointly $\Phi(t+m)$-normal, orthonormal, disjoint realization.

## 4. Coordinator Gate 5 Verification

- Re-ran both `verify.py` and `notes/check-82-verify.py` under `.venv/bin/python -B -W error -u` (both exit `0`, PASS).
- Confirmed strict AST purity (`0` `float`/`complex` constants or calls, `0` `ast.Div`, `0` negative `ast.Pow`, `0` `random`) on both scripts and clean directory hygiene (`0` `.pdf`/`.tex`/`.pyc`/`__pycache__`).
