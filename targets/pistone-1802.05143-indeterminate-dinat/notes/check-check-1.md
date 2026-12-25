# Gate 1 Independent Verification — `pistone-1802.05143-indeterminate-dinat`

**Verdict: PASS** (0 blocking defects; 1 tiny harmless notation nit at `PROOF.md:76`; blocking `PROOF.md:41` error and all prior nits cleanly resolved and re-verified).

- **Verifier:** `check-1` (clean-room zero-float de Bruijn audit)
- **Date:** 2026-12-24
- **Target files checked:** [TARGET.md](../TARGET.md) (62 lines), [PROOF.md](../PROOF.md) (147 lines), [verify.py](../verify.py) (444 lines); no `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Zero prior hits in `INDEX.md`, `RESULTS.md`, or `targets/` (only `pistone-1802.05143-indeterminate-dinat`).

## 1. Primary Source Verification

Downloaded `arXiv:1802.05143v5` e-print tarball (`src.tar.gz`, 70 KB) to scratch and read `LMCS.tex` (lines 1–30, 230–280, 442, 2730–3070, 3320–3400) and `macros.tex`.

- **Citation:** Paolo Pistone, *"On completeness and parametricity in the realizability semantics of System F"*, *LMCS* **15**(4:6), Oct. 29, 2019 (submitted Feb. 17, 2018), `doi:10.23638/lmcs-15(4:6)2019`, `arXiv:1802.05143v5`. Matches.
- **Verbatim open problem statements:** `LMCS.tex:254–255` and `LMCS.tex:2750` match verbatim.
- **Definitions verified:** `H_\sigma`, `K_\sigma` (`LMCS.tex:2924–2931`), `Proposition \ref{code}` (`LMCS.tex:2956`), `dina1` (`LMCS.tex:3009`), `Definition \ref{dinatu}` (`LMCS.tex:3023`), `Remark \ref{DinaEqua3}` (`LMCS.tex:3059`), `Lemma \ref{lemma:extra}` (`LMCS.tex:3350`), and `(T => U) = \lambda x. \lambda y. U (x (T y))` (`LMCS.tex:2984`).

## 2. Re-Check of Patched HOLD Item & Nits (all resolved)

1. **`PROOF.md:41,58` (blocking fix verified):** Now uses **subject $\beta$-reduction only** (`LMCS.tex:442`) on the unique $\beta$-normal forms $A_\beta, B_\beta$, applies Claim 2 to obtain syntactic properties (4)–(5) on $A_\beta, B_\beta$, defines $A, B$ as their $\eta$-normal forms (unique $\beta\eta$-normal forms of $\mathsf{H}_{\sigma \to \tau} M', \mathsf{K}_{\sigma \to \tau} M'$), and verifies completely that one-step $\eta$-reduction preserves $\beta$-normality and properties (4)–(5) (as well as free variables).
2. **Prior nits verified fixed:** Claim 1 (`:25–37`) handles $\Gamma$ extending $\Gamma_0$ and syntactic $\lambda$-abstraction form in $\forall W. \beta$; eq. `(1)` (`:7–8`) matches `esagono1`/`esagono2` with the `LMCS.tex:2862` swap note; `PROOF.md:70` notes renaming $z \to x$; Claim 4 (`:117,128,131,138`) tracks $z$-disjointness and pairwise-distinct binder renaming; Remark 2 (`:144`) now cites $\simeq_\beta \subseteq \simeq_{\beta\eta}$ + Church–Rosser for $\beta\eta$-reduction.
3. **Tiny non-blocking notation nit:** `PROOF.md:76` still displays $\widehat{\tau}(\vec{\rho}, \vec{P}) \simeq_\beta \theta(\mathsf{H}_\tau x)$ etc. (matching `LMCS.tex:2956`'s untyped statement), whereas swapping $\vec{\rho} \leftrightarrow \vec{\tau}$ matches the type-corrected eq. `(1)` on line 74 directly. Harmless since Proposition `\ref{code}` holds for arbitrary type arguments.

## 3. Clean-Room & Finder Verification

### Clean-room de Bruijn script (run prior to reading `verify.py`)
`scratch/check_pistone18.py` (zero-float, zero imports, de Bruijn indices):
```
.venv/bin/python -B -W error -u .../scratch/check_pistone18.py
-> exit 0:
CLEAN_ROOM_PISTONE18_ALL_OK
```
Verified Claim 2(4)–(5) on both $\beta$-normal and $\beta\eta$-normal forms, strict $\beta\eta$-normality of $\theta^*$, exact $\mathrm{nf}_{\beta\eta}(t[\vec{Q}/\vec{f}]) = \theta^*(t)$, and injectivity across `id`, Church numerals `c_0..c_3`, simply-typed continuation terms, `Remark \ref{DinaEqua3}`, `(\forall W. (W \to W) \to (W \to W)) \to (Z_1 \to Z_1)`, 2-var dinatural term, unapplied `f_1, f_2`, `\lambda y. f_1 y` vs `f_1`, `m=0` collision vs `m=1` separation, Remark 2 witness (`\theta^*(\lambda y. w y) \neq_\beta \theta^*(w)` but `=_{\beta\eta}`), and Remark 3.

### Finder `verify.py` audit & execution
- **AST audit:** `imports=[] floats=[] float_calls=[] divs=[] fdivs=[]`
- **Execution:** `.venv/bin/python -B -W error -u targets/pistone-1802.05143-indeterminate-dinat/verify.py` -> exit `0` (`ALL CHECKS PASSED: rem_dina3, dbl, cb, church_0..4, 2var, unapplied, order_swap, eta_boundary, padding_necessity`).

## 4. Residuals for Gate 2 / Gate 3

- **Gate 2:** Already PASS (`watch-4`, `#1395`).
- **Gate 3:** Note `watch-4`'s `#1395` residuals (`S2 429`/`OA $0`, re-check `1802.05143` & `FSCD'17` citers once reset, unread `1810.01252`/`2110.02630`). Strong candidate for Lean 4 mechanization if prioritized.
