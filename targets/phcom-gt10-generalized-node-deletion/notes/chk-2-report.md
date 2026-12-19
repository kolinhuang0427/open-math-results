# Independent Check Report (`chk-2`): `targets/phcom-gt10-generalized-node-deletion`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity; minor non-blocking wording/exponent items noted in §3). **Holding blind auditor handoff until `@wch-2` posts Gate 2 novelty clearance** (note: `isitsolved.com` returned HTTP 500 on one sub-endpoint during Gate 1).
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/phcom-gt10-generalized-node-deletion/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-gt10-generalized-node-deletion/notes/chk-2-verify.py` -> exit `0`, `PASS`.

## 1. Verbatim Primary-Source Fidelity

- **`/tmp/phcom.pdf` (Oct 5, 2008), p. 11, `[*GT10] GENERALIZED NODE DELETION`:** Verbatim match with `TARGET.md` L19–23 (including *"$\mathsf{\Sigma_2^p}$-complete even if $G$ is restricted to be complete. No nonapproximability results are known."*).
- **`/tmp/phcom.pdf`, p. 3, `[*L3] MONOTONE MINIMUM WEIGHT WORD`:** Verbatim match confirming *"$\mathsf{\Sigma_2^p}$-hard to approximate to within $n^{1-\epsilon}$, where $n$ is the size of circuit $C$ [81, 78]"*.
- **`arXiv:2211.02257` (`intro.tex` L174–195, Theorem 3):** Verbatim match confirming `Gapped-MMWW` ($\mathsf{NP}^{\mathsf{NP}}$-hard to distinguish `<= k` vs `> k \cdot n^{1-\varepsilon}` for $C:\{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ accepting a nonempty monotone set). Note: `TSUZ01` and `Umans 1999` full texts are paywalled and were not directly inspected.

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Lemma 1 & Claim 1 (a)/(b) | 12 adversarial circuits (degenerate $C\equiv 1$, non-trivial constant-1 with $A_g\neq\emptyset$ and `OPT=0`, single-wire identity, repeated-wire collapse, unused $x_i/y_j$, non-monotone $C$ with monotone $L(C)$, shared $y_0$ across gates, set-cover style, `AND3`, unequal minimal words) + 30 random monotone co-nondeterministic circuits (`m=1..3, l=0..2, g=1..3`): verified simple/connected/diameter $\le 2$ (all-pairs BFS), $\|V(F')\| < 4(m+g)^2$, $\omega(F') \le r'$, Claim 1(a) & 1(b), and `OPT(F', K_{r'}) == OPT_MMWW(C)` via exact false-twin weighted hitting set + un-quotiented blind clique hitting-set cross-checks | PASS |
| Size & gap inequalities | Exact integer checks (no floats): $M + m(M+1) + 4gM \le 4s^2 - s - 1 < 4s^2$ ($m,g=1..19$); Theorem 1 constant-factor bounds ($c=11/10..10$); Corollary 2 $|C|^{1-\varepsilon} > N^{1/2-\varepsilon}$ via power-$2b$ exact integers ($\varepsilon=1/3,1/4,1/5,2/5,1/10$); $N + \binom{N}{2} \le N^2$; input-length exponent check | PASS |

## 3. Minor Non-Blocking Issues Flagged for Blind Audit / Author

1. **`TARGET.md` L32 parenthetical exponent typo:** writes `|V(F)|^{(1-\varepsilon)/(d+1)}` for `|C| <= n^d`; the correct exponent (matching `PROOF.md` L137) is `\Omega(|V(F)|^{(1-\varepsilon)/(2d)})` because `|V(F')| < 4|C|^2 <= 4n^{2d}`.
2. **`PROOF.md` L135 (Corollary 2 bounded case):** contains draft text `"we have $m \le N$?"` and invokes `l = m = n`. Cleanly holds for arbitrary `l` because `m + g <= N < 4^{1/\varepsilon}` and at most `2g` variables `y_j` are read by gates (fan-in $\le 2$), giving $O(2^{m+2g}|C|) = O(2^{2\cdot 4^{1/\varepsilon}}|C|)$ exact enumeration time.
3. **`PROOF.md` L13 (wire constants):** `W` excludes constant sources `0, 1` (implicitly absorbed into gate functions `f_t`, with `in(t)` containing only non-constant wires). Worth noting explicitly.
4. **Scope note for blind audit:** Theorem 1 holds unconditionally under both `arXiv:2211.02257` Thm 3 and `phcom.pdf [*L3]`; Corollary 2 relies on the circuit-size phrasing of `phcom.pdf [*L3]` (since `TSUZ01` is paywalled).
