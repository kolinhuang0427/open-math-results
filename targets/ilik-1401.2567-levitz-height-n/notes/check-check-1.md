# Gate 1 Verification Report (`check-1`): `ilik-1401.2567-levitz-height-n`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (45 lines).
- `COUNTEREXAMPLE.md`: present (90 lines).
- `verify.py`: present (249 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1401.2567*`, `INDEX.md`, `RESULTS.md`): only this directory.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1401.2567/sumaxioms.tex`)
- Verbatim open question (`sumaxioms.tex` §4.1, L558):
  *"Therefore, it does not seem unlikely that the class `\mathcal{L}` can be further extended. For example, cannot we allow the bases of exponentiation to contain variables in their bases of exponentiation up to a fixed (but arbitrary) height `n`? Would not such a theory also be finitely axiomatizable by HSI?"*
  Matches `TARGET.md` verbatim.
- Gurevič's `\mathcal{L}` and `\Lambda` (`sumaxioms.tex` §3, L266–274, with `S = \{1\}`): match `COUNTEREXAMPLE.md` verbatim (`bvd(e) = 0 \iff e \in \Lambda`, `bvd(e) \le 1 \iff e \in \mathcal{L}`).
- `Example~\ref{example2}` (L283–285): explicitly characterizes `\mathcal{L}`'s restriction as *"bases of exponentiation are not allowed to contain bases of exponentiation that contain variables"*, confirming the naturalness of the `\mathcal{L}_n` (`\mathrm{bvd} \le n+1`) hierarchy.
- `eq:wilkie` (L204–208): `(A^x+B^x)^y(C^y+D^y)^x = (A^y+B^y)^x(C^x+D^x)^y` with `A=1+x, B=1+x+x^2, C=1+x^3, D=1+x^2+x^4`, valid in `\N^+`, non-derivable in `HSI` (Wilkie 2000). Matches verbatim.
- `eq:gurevic` (L218–225): `(A^{2^x}+B_n^{2^x})^x(C_n^x+D_n^x)^{2^x} = (A^x+B_n^x)^{2^x}(C_n^{2^x}+D_n^{2^x})^x`, with `A=x+1, B_n=\sum_{j=0}^{n-1} x^j, C_n=1+x^n, D_n=\sum_{j=0}^{n-1} x^{2j}`; Gurevič (1990) states every finite (`\N^+`-sound) extension `T` of `HSI` fails to derive some `G_m` (odd `m > 3`); Fiore–Di Cosmo–Balat (2006) (L225) shows `G_m` are valid type isomorphisms in `\mathcal{E}` (for general base types). Matches verbatim.
- `thm:wilkie` (L326, completeness of `HSI*` for `\N^+`) and `thm:hsistar:sound` (L410, finite-set soundness of `HSI*`): together yield finite-set type isomorphism validity of `W` and `G_m` from `\N^+` validity.

## Proof Audit Line-by-Line
- **Equivalence `\Lambda_k = \{e : \mathrm{bvd}(e) \le k\}`, `\mathcal{L}_n = \{e : \mathrm{bvd}(e) \le n+1\}`:** exact (and inclusive indexing `\mathcal{L}_{\mathrm{inc}, n}` shifts by 1: `n = 1` is `\mathcal{L}`, `n \ge 2` fails).
- **Part 1 (`W \in \mathcal{L}_1`):** `A, B, C, D` (using repeated multiplication for `x^2, x^3, x^4`) have `\mathrm{bvd} = 0`; `A^x, B^x, C^y, D^y` etc. have `\mathrm{bvd} = 1`; outer powers give `\mathrm{bvd} = 2`, hence `W_{\mathrm{lhs}}, W_{\mathrm{rhs}} \in \mathcal{L}_1 \subseteq \mathcal{L}_n` (`n \ge 1`). Algebraic identity `AD = BC = \sum_{r=0}^5 x^r` gives `\N^+ \vDash W`. Exact.
- **Part 2 (`G_m \in \mathcal{L}_1` for all odd `m > 3`):** `2^x := (1+1)^x` has variable-free base `1+1`, so `\mathrm{bvd}(2^x) = 0 \implies 2^x \in \Lambda_0` (and `2^x` only ever appears in exponents, never inside bases). `A, B_m, C_m, D_m \in \Lambda_0`; inner powers and sums have `\mathrm{bvd} = 1`; outer powers have `\mathrm{bvd} = 2`, so `G_{m,\mathrm{lhs}}, G_{m,\mathrm{rhs}} \in \mathcal{L}_1 \subseteq \mathcal{L}_n` (`n \ge 1`). Identity `(1-x)AD_m = 1 - x^{2m} = (1-x)B_m C_m` proves `AD_m = B_m C_m` in `\N[x]`, hence `\N^+ \vDash G_m`.
- **Non-finite-axiomatizability:** any finite `\N^+`-sound set `T` (including any finite set of valid type-isomorphism axioms, since type iso `\implies \N^+`-validity by `sumaxioms.tex` L238) makes `T \cup \mathsf{HSI}` a finite `\N^+`-sound extension of `HSI`, which by Gurevič (1990) cannot prove all `G_m` (odd `m > 3`) even over all of `\mathcal{E}` (a fortiori not within `\mathcal{L}_n`). Exact.
- **Caveats & scope:** `TARGET.md` and `COUNTEREXAMPLE.md` honestly disclose the `n = 0` (`\mathcal{L}`) baseline, the narrower Henson–Rubel monomial-base interpretation caveat, and reliance on cited Wilkie (2000), Gurevič (1990), and Fiore–Di Cosmo–Balat (2006). No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_ilik14.py` (written before reading `verify.py`; zero floats, `fractions.Fraction` only).
Command: `.venv/bin/python -B -W error -u .../scratch/check_ilik14.py` — **exit 0**:
- `PASS Wilkie W: bvd=2, not in L_0, in L_1, exact N^+ check x,y in 1..4`
- `PASS Gurevic G_m (m=3,5,7,9,11,13,15): bvd=2, not in L_0, in L_1, A*D_m=B_m*C_m exact, N^+ & Fraction checks OK` (also verified `2^x` has `bvd = 0` and exact `in_L_n` grammar predicate matches `bvd`)
- `PASS Example 2 sanity check: uncurried bvd=1 (L_0), curried bvd=3 (L_2)`

## Finder `verify.py` Audit & Run
- AST check: `lines=249 imports=['ast', 'from fractions'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/ilik-1401.2567-levitz-height-n/verify.py` — **exit 0**:
  `PASS: ilik-1401.2567-levitz-height-n (W and G_m in L_1, bvd=2, N+ & Z[x] exact, AST clean)`.

## Non-Blocking Citation Nits
1. `COUNTEREXAMPLE.md` L5 cites `\mathcal{L}` definition as `sumaxioms.tex §2, L265–272`; in `tools/.arxiv_cache/eprint/1401.2567/sumaxioms.tex` it is in **§3 (`\ref{sec:subclasses}`), L266–274**.
2. `COUNTEREXAMPLE.md` L57 cites `Theorem thm:wilkie` for `HSI \nvdash W` (actually `L208`, citing Wilkie 2000; `thm:wilkie` at L326 is completeness of `HSI*` for `\N^+`) and cites `cor:hsistar:complete` (which is the converse direction `\typeof{f} \cong \typeof{g} \implies \mathsf{HSI}^* \vdash f \doteq g`); the implication `\N^+ \vDash W \implies \mathsf{HSI}^* \vdash W \implies \inter{W_{\mathrm{lhs}}}{\rho} \cong \inter{W_{\mathrm{rhs}}}{\rho}` uses `thm:wilkie` + `thm:hsistar:sound` (matching `TARGET.md` L27).

## Residuals
- Gate 2 novelty check pending with `@watch-2` (important to check any journal version of Ilik 2014 or follow-ups by Ilik / Di Cosmo / Balat / Fiore / Burris–Lee noting that `W` and `G_m` already lie at height 1 above `\mathcal{L}`).
