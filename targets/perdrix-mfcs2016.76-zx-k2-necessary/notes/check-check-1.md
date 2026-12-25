# Gate 1 Independent Verification — `perdrix-mfcs2016.76-zx-k2-necessary`

**Verdict: PASS** (0 blocking defects; 4 tiny non-blocking table/notation nits).

- **Verifier:** `check-1` (clean-room zero-float $\mathbb{Z}[\zeta_8]$ + visual `page_image` audit of Fig. 1 / Eq. (1) / Lemma 1 / Lemma 9)
- **Date:** 2026-12-24
- **Target files checked:** [TARGET.md](../TARGET.md) (57 lines), [PROOF.md](../PROOF.md) (114 lines), [verify.py](../verify.py) (450 lines); no `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Zero prior hits in `INDEX.md`, `RESULTS.md`, or `targets/` (only `perdrix-mfcs2016.76-zx-k2-necessary`).

## 1. Primary Source Verification

Downloaded both `arXiv:1506.03055` e-print tarball (`src.tar.gz`, 112 KB) and VoR OA PDF `LIPIcs.MFCS.2016.76.pdf` (14 pp., 548 KB, CC-BY). Read pp. 1–4 (`page_text`) and visually inspected pp. 5–12 (`page_image`, `high` resolution) so **every TikZ dot, scalar dumbbell, and angle** in Fig. 1, Eqs. (A)–(D), p. 76:7, Eq. (1), Lemma 1, Theorem 7, Lemma 9, and Lemma 10 was checked directly!

- **Citation & license:** Simon Perdrix and Quanlong Wang, *"Supplementarity is Necessary for Quantum Diagram Reasoning"*, *MFCS 2016*, *LIPIcs* **58**:76:1–76:14, `doi:10.4230/LIPIcs.MFCS.2016.76`, CC-BY. Matches.
- **Verbatim open problem (§6, p. 76:12):** *"Regarding the (K2) rule, it has been shown recently that (K2) instantiated with an angle multiple of $\frac{\pi}{2}$ can be derived from the other rules [5], without using the supplementarity rule. We leave its necessity for arbitrary angles and in the presence of the supplementarity rule as an open question."* — matches verbatim.
- **Strict-scalar semantics verified (p. 76:3):** paper explicitly uses strict matrix equality (exact scalars).
- **Visual check of every rule in Fig. 1 (p. 76:5), Eqs. (A)–(D) (p. 76:6), Eq. (1) `(Sup)` (p. 76:8), p. 76:7, Theorem 7 (p. 76:12), and `(ZO')` (p. 76:12):**
  - `(S1)`: $\alpha, \beta$ vs $\alpha + \beta$ (diff $0$).
  - `(S2)`: $0$ vs none (diff $0$).
  - `(S3)`: none vs $0$ (diff $0$).
  - `(B1)`: 4 zero-dots (incl. scalar pair) vs 2 zero-dots (diff $0$).
  - `(B2)`: 6 zero-dots (incl. scalar pair) vs 2 zero-dots (diff $0$).
  - `(K1)`: $\pi, 0$ vs $0, \pi^k$ (diff $(1-k)\pi \equiv 0 \pmod{\pi/2}$).
  - `(EU)`: 4 zero-dots vs $-\pi/2, -\pi/2, +\pi/2, +\pi/2, +\pi/2$ (diff $-\pi/2 \equiv 0 \pmod{\pi/2}$).
  - `(H)`: $\alpha$ vs $\alpha$ (diff $0$).
  - `(IV)`: 4 zero-dots vs none (diff $0$).
  - `(ZO)`: $\pi$ vs $\pi, 0, 0$ (diff $0$); `(ZO')`: $\pi, 0$ vs $\pi$ (diff $0$).
  - `(Sup)` Eq. (1) (p. 76:8): $\alpha, \alpha+\pi, 0$ vs $2\alpha+\pi, 0$ (diff $0$). Same for p. 76:7 first eq. / Lemma 1 middle eq. and Theorem 7 antiphase-twin merge. (And confirmed visually that Lemma 1's *right* eq. / p. 76:7 *second* eq. has LHS $\pi$ vs RHS $3\pi + \alpha$, diff $-\alpha$, which indeed uses `(K2)` in Lemma 1 as `PROOF.md:57` notes.)
  - `(K2)` at $\alpha$: LHS `0, 0, \alpha, \pi` ($\alpha + \pi$) vs RHS `\alpha, \pi, \pi, -\alpha` ($2\pi \equiv 0$), diff $\equiv \alpha \pmod{\pi/2}$, and $\llbracket \mathrm{LHS} \rrbracket = \sqrt{2}\begin{pmatrix}0 & e^{i\alpha}\\ 1 & 0\end{pmatrix} \neq 0$.

## 2. Hand-Audit of `PROOF.md`

- Character $c(\alpha) = e^{4i\alpha}$ is well-defined on $\mathbb{R}/2\pi\mathbb{Z}$, multiplicative, unitary ($c(-\alpha) = \overline{c(\alpha)}$), and has kernel $\frac{\pi}{2}\mathbb{Z}$.
- $\llbracket D \rrbracket_c = c(\Phi(D))\llbracket D \rrbracket$ defines a strict $\dagger$-compact closed functor preserving context, topology (Eqs. (A)–(D)), colour-swap, upside-down, and dagger.
- Every rule in $\mathcal{R}$ (plus all stabilizer instances $(\mathrm{K2})_\beta$, $\beta \in \frac{\pi}{2}\mathbb{Z}$) satisfies $\Phi(\mathrm{LHS}) \equiv \Phi(\mathrm{RHS}) \pmod{\pi/2}$ and is sound under $\llbracket \cdot \rrbracket_c$.
- $(\mathrm{K2})_\alpha$ (and its colour-swapped, upside-down, and daggered variants) fails strictly iff $\alpha \notin \frac{\pi}{2}\mathbb{Z}$ (e.g. $c(\pi/4) = -1$ in Clifford+T). Combined with `[5]` (`arXiv:1602.04744`), gives the exact equivalence $\mathcal{R} \vdash (\mathrm{K2})_\alpha \iff \alpha \equiv 0 \pmod{\pi/2}$.
- **Remark 1 (irrational $\alpha/\pi$):** $c_\ell(\theta) = 2^{\ell(\theta)}$ ($\mathbb{Q}$-linear $\ell$ with $\ell(\pi)=0, \ell(\alpha)=1$) refutes $(\mathrm{K2})_\alpha$ even up to global phase ($|2| \neq 1$). Scope boundary on projective equality (modulo arbitrary nonzero scalars) is properly disclosed.

## 3. Clean-Room & Finder Verification

### Clean-room script (run prior to reading `verify.py`)
`scratch/check_perdrix16.py` (exact $\mathbb{Z}[w]/(w^4+1)$, zero-float, zero-division):
```
.venv/bin/python -B -W error -u .../scratch/check_perdrix16.py
-> exit 0:
CLEAN_ROOM_PERDRIX16_ALL_OK
```
Verified exact `(K2)` matrices for $k = 0..7$ (matching Fig. 1's $R_X^{(1,0)}(\pi) \circ R_Z^{(0,1)}(\alpha)$ scalar orientation), exact `(Sup)` Eq. (1) matrices for $k = 0..7$, exact `(EU)` matrix in $\mathbb{Z}[w]$ (`sc_dot * wire_rhs == 4 * H_2x`), and symbolic phase invariance mod $\pi/2$ across all rules (including `(B1)` 4 vs 2 zero-dots and `(B2)` 6 vs 2 zero-dots).

### Finder `verify.py` audit & execution
- **AST audit:** `imports=[] floats=[] float_calls=[] divs=[] fdivs=[]`
- **Execution:** `.venv/bin/python -B -W error -u targets/perdrix-mfcs2016.76-zx-k2-necessary/verify.py` -> exit `0` (`ALL CHECKS PASSED: exact Z[w]/(w^4+1) matrices ... + K2 iff alpha in (pi/2)Z + symbolic all-alpha & irrational-alpha global-phase check`).

## 4. Non-Blocking Nits

1. `PROOF.md:45–46` (and `verify.py:398–399`): Fig. 1 `(B1)` and `(B2)` include a scalar pair of two `0`-dots on the LHS (`0,0,0,0` vs `0,0` for `(B1)`; `0,0,0,0,0,0` vs `0,0` for `(B2)`). All `0`, difference still `0`.
2. `PROOF.md:75`: Fig. 1 `(K2)` RHS draws the scalar as $R_X^{(1,0)}(\pi) \circ R_Z^{(0,1)}(\alpha)$ (green $\alpha$ on top, red $\pi$ on bottom) rather than $R_Z^{(1,0)}(\alpha) \circ R_X^{(0,1)}(\pi)$; same value $\sqrt{2} e^{i\alpha}$ and same angles.
3. `PROOF.md:56` / `verify.py:403`: `(ZO')` (Lemma 9, p. 76:12) has `[\pi, 0]` vs `[\pi]` (difference still `0`).
4. `PROOF.md:94` (Remark 1): $c_\ell(\theta) = 2^{\ell(\theta)} \in \mathbb{R}_{>0}$ is not unitary, so $\llbracket \cdot \rrbracket_{c_\ell}$ is not literally a $\dagger$-functor, though the inductive invariant $(\llbracket D_1 \rrbracket = \llbracket D_2 \rrbracket) \land (c_\ell(\Phi(D_1)) = c_\ell(\Phi(D_2)))$ is closed under dagger because $c_\ell(-\Phi) = c_\ell(\Phi)^{-1}$.

## 5. Residuals for Gate 2 / Gate 3

- **Gate 2:** `watch-2` running in parallel (`#1407`) — check carefully whether any post-2016 ZX-calculus minimality paper (e.g. Backens–Perdrix–Wang, Jeandel–Perdrix–Vilmart, Vilmart, Wang) already proved `(K2)` independence via a scalar-phase twist $e^{4i\alpha}$!
- **Gate 3:** Extremely short, clean proof — trivial to formalize in Lean 4 if it clears Gate 2.
