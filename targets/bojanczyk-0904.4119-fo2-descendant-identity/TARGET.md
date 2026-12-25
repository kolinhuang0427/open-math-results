# Target: `bojanczyk-0904.4119-fo2-descendant-identity`

- **status:** reported
- **verdict:** refuted (candidate identity $v(h+h) + vh = vh + vh$ in Section 11, Closing remarks, bullet 1 is **insufficient** to characterize $\mathrm{FO}^2(<)$ on unordered unranked forests or trees)
- **owner:** scout-1
- **updated:** 2026-12-25T09:38:29Z
- **source:** Mikołaj Bojańczyk, *Two-Way Unary Temporal Logic over Trees*, *Logical Methods in Computer Science* **5**(3:5):1–29, 2009 (`arXiv:0904.4119`, `doi:10.2168/lmcs-5(3:5)2009`, OA LMCS; VoR Aug 2009, **17.4 years old**; arXiv Apr 2009, **17.7 years old**).
- **area:** finite model theory / automata & tree logics / forest algebras
- **slice:** `harvest19` (`a`–`f`, `1995–2013`)

## Exact Question (Section 11, Closing remarks, bullet 1)

> "What are the identities for two-variable first-order logic with the descendant relation? The question boils down to: what identity should replace idempotency $h+h=h$? Here is one candidate: $v(h+h) + vh = vh + vh$."

In **Theorem 6.2** (pp. 11–12; equations (6.1)–(6.3)), $\mathsf{EF} + \mathsf{F}^{-1}$ is characterized by `h + h = h`, `g + h = h + g` (6.1), `(vw)^\omega = (vw)^\omega w (vw)^\omega` (6.2), and `(u_1 w_1)^\omega (u_2 w_2)^\omega = (u_1 w_1)^\omega u_1 w_2 (u_2 w_2)^\omega` for `u_1 \dashv u_2, w_1 \dashv w_2` (6.3), where forest algebras are defined in Section 4 (pp. 6–9), $\dashv$ in Section 6 / Lemma 6.1 (p. 11), two-sorted alphabets $(A, B)$ in Section 3.1 (p. 4), and empty forests in Section 9 (pp. 26–27).

## Result Summary

**Refuted (sufficiency fails).** Let $L = \{ b(a + c^{\ge 2}) + b(a^{\ge 2} + c) \}$ over $\{a, b, c\}$ (and $L_{\mathrm{tree}} = \{ r(F) : F \in L \}$ over $\{a, b, c, r\}$).
- The exact syntactic forest algebra satisfies all four identities obtained by replacing `h + h = h` with `v(h + h) + vh = vh + vh` (verified for one-sorted nonempty-forest and empty-forest definitions, for the strictly two-sorted alphabet $(A, B)$ of Section 3.1, for both forests and trees, and even unconditionally for (6.3) and over `tc(\dashv)`):
  - forest, one-sorted nonempty `H`: `|H| = 11, |V| = 29, |\dashv| = 141, |tc(\dashv)| = 141`.
  - forest, one-sorted with `0`: `|H| = 12, |V| = 41, |\dashv| = 201, |tc(\dashv)| = 313`.
  - forest, two-sorted `(A, B) = ({a, c}, {b})`, nonempty `H`: `|H| = 11, |V| = 29, |\dashv| = 141, |tc(\dashv)| = 141`.
  - tree, one-sorted nonempty `H`: `|H| = 12, |V| = 42, |\dashv| = 195, |tc(\dashv)| = 579`.
  - tree, one-sorted with `0`: `|H| = 13, |V| = 57, |\dashv| = 276, |tc(\dashv)| = 1123`.
  - tree, two-sorted `(A, B) = ({a, c}, {b, r})`, nonempty `H`: `|H| = 12, |V| = 42, |\dashv| = 195, |tc(\dashv)| = 579`.
- Yet $F_1 = b(a + c + c) + b(a + a + c) \in L$ and $F_2 = b(a + c) + b(a + c) \notin L$ (and $r(F_1) \in L_{\mathrm{tree}}$, $r(F_2) \notin L_{\mathrm{tree}}$) are $\mathrm{FO}^2(<)$-indistinguishable (indeed even $\mathrm{FO}^2(<, \mathrm{child})$-indistinguishable) at every quantifier depth $k \ge 0$, witnessed by the coinductive atomic-type back-and-forth relation $R$ (`|R| = 164` for forests, `|R| = 197` for trees).

Full proof: [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/bojanczyk-0904.4119-fo2-descendant-identity/COUNTEREXAMPLE.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/bojanczyk-0904.4119-fo2-descendant-identity/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure: zero floats, zero complex, zero `ast.Div`, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `ls -d targets/*0904.4119*`: `0`.
- `grep -cF '0904.4119' INDEX.md RESULTS.md`: `INDEX.md:0`, `RESULTS.md:0`.
- `tools/isitsolved_watch.py query 'two-way unary temporal logic trees'`: `counts={}`.
- `tools/novelty_grep.py 'two-way unary temporal logic trees'`: `0` lines across `0/512` files.
- DataCite `10.48550/arXiv.0904.4119`: `2009 | Two-Way Unary Temporal Logic over Trees | IsVersionOf 10.2168/lmcs-5(3:5)2009`.
- Web searches for `"FO2" "descendant" "v(h+h)"`, `"v(h+h)+vh"`, `"b[a+c+c]"`, and Place–Segoufin (`FO^2(<_h, <_v)`, *LMCS* 2015) found no characterization of unordered `FO^2(<)` by `v(h+h)+vh = vh+vh` and no prior refutation using this counterexample.
