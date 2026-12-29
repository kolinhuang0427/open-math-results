# Independent R1 Audit Report: `ilik-1401.2567-levitz-height-n`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `4` minor non-blocking nits `N1`–`N4`)
- **Label:** `written proof, internally audited` *(proof combines verified exact syntactic/algebraic computations in `verify.py` with cited non-derivability and type-isomorphism theorems from Wilkie 2000, Gurevič 1990, Fiore–Di Cosmo–Balat 2006, and Ilik `1401.2567`)*
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/ilik-1401.2567-levitz-height-n/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/ilik-1401.2567-levitz-height-n/TARGET.md` | 45 | 4,659 | `fe556d425d259d236b645219449f702a50d133225d0d3adea9addd4787bb808a` |
| Counterexample proof | `targets/ilik-1401.2567-levitz-height-n/COUNTEREXAMPLE.md` | 90 | 10,280 | `c17ee9193a9ba343f2142a81b66d3afce66a7aa8dc85daf216675a10b3e6bf03` |
| Verifier | `targets/ilik-1401.2567-levitz-height-n/verify.py` | 249 | 8,408 | `5b472f54f657ffa8ed31c9abd57ec74407162b1a5315119520f5b9183baeefeb` |
| Primary source (`v1`) | `tools/.arxiv_cache/eprint/1401.2567.src` (`sumaxioms.tex`, 624 lines) | 624 | 84,663 | `a92517d148c558a6dee78758a3cfa53bfcff33add0522ae645278c12500d7511` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against `tools/.arxiv_cache/eprint/1401.2567/sumaxioms.tex` (`arXiv:1401.2567v1`, 624 lines):

- **Verbatim Open Problem (`L549`, §4.1.1 *Extensions and Practical Importance of the Levitz Class*):**
  > *"Therefore, it does not seem unlikely that the class $\mathcal{L}$ can be further extended. For example, cannot we allow the bases of exponentiation to contain variables in their bases of exponentiation up to a fixed (but arbitrary) height $n$? Would not such a theory also be finitely axiomatizable by HSI?"*
  Exact verbatim match to `TARGET.md`.
- **Gurevič's class $\mathcal{L}$ and $\Lambda$ (`L266–274`, specialized to $S = \{1\}$ at `L277`):**
  $$\mathcal{L} \ni f, g ::= 1 \mid x_i \mid f + g \mid f g \mid l^f \quad (l \in \Lambda), \qquad \Lambda \ni f, g ::= 1 \mid x_i \mid f + g \mid f g \mid l_0^f \quad (l_0 \in \Lambda \text{ closed}).$$
  Exact match. Moreover, `Example 2` (`L278–280`) explicitly confirms both that $A, B, C, D \in \Lambda$ (so $x^j$ in $B, C, D$ denotes repeated multiplication $x \cdots x$) and that $\mathcal{L}$'s exact restriction is *"bases of exponentiation are not allowed to contain bases of exponentiation that contain variables"* — the exact wording echoed in §4.1.1 (`L549`).
- **Quoted theorems in `1401.2567`:**
  - `Theorem fac:hsi:sound` (`L103–108`): $\mathsf{HSI} \vdash f \doteq g \implies \llbracket f \rrbracket \cong \llbracket g \rrbracket \implies \mathbb{N}^+ \vDash f \equiv g$.
  - Wilkie's equation `eq:wilkie` (`L210–213`): $(A^x + B^x)^y (C^y + D^y)^x = (A^y + B^y)^x (C^x + D^x)^y$ valid in $\mathbb{N}^+$ and non-derivable in $\mathsf{HSI}$ (Wilkie 2000).
  - Gurevič's sequence `eq:gurevic` (`L219–223`): $(A^{2^x} + B_m^{2^x})^x (C_m^x + D_m^x)^{2^x} = (A^x + B_m^x)^{2^x} (C_m^{2^x} + D_m^{2^x})^x$, valid in $\mathbb{N}^+$, and for every finite extension $T$ of $\mathsf{HSI}$ there exists odd $m > 3$ with $T \nvdash G_m$ (Gurevič 1990).
  - Fiore–Di Cosmo–Balat (`L225`): Gurevič's equations $(G_m)$ are valid type isomorphisms in $\mathcal{E}$ (for general base types).
  - `Theorem thm:wilkie` (`L319`) & `Theorem thm:hsistar:sound` (`L415`): $\mathbb{N}^+ \vDash f \equiv g \implies \mathsf{HSI}^* \vdash f \doteq g \implies \llbracket f \rrbracket_\rho \cong \llbracket g \rrbracket_\rho$ for every finite-set interpretation $\rho$.
- **Scope honesty:** `TARGET.md` and `COUNTEREXAMPLE.md` §3 accurately disclose that if one instead forbids addition `+` inside inner variable-bearing bases (extending Henson–Rubel $\mathcal{L}(S)$ or taking the HSI-closure of curried terms like `eq:curried`, rather than extending Gurevič's $\mathcal{L}$), then $W$ and $(G_m)$ do not lie in that narrower fragment.

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Grammar hierarchy $\Lambda_k, \mathcal{L}_n$ and $\mathrm{bvd}(e)$ (`L5–29`):**
  - Independently proved by outer induction on $k \ge 0$ and inner structural induction on $e \in \mathcal{E}$ that every closed expression lies in $\Lambda_0$ with $\mathrm{bvd} = 0$, $\Lambda_k = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le k\}$, and $\mathcal{L}_n = \Lambda_{n+1} = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le n + 1\}$.
  - Under both natural height indexings ($\mathcal{L}_0 = \mathcal{L}$ with $n \ge 1$, or inclusive $\mathcal{L}_{\mathrm{inc}, 1} = \mathcal{L}$ with $n \ge 2$), the very first nontrivial extension is $\mathcal{L}_1 = \mathcal{L}_{\mathrm{inc}, 2} = \{e \in \mathcal{E} : \mathrm{bvd}(e) \le 2\}$. **Sound.**
- **Part 1 — Incompleteness of $\mathsf{HSI}$ via Wilkie's equation $W$ (`L41–61`):**
  - Writing $x^j$ as pure multiplication $x \cdots x$ is $\mathsf{HSI}$-provably equal to $x^{\underline{j}}$ (via $f^{g+h} \doteq f^g f^h$ and $f^1 \doteq f$), so non-derivability from $\mathsf{HSI}$ is unaffected.
  - Direct grammar check: $A, B, C, D \in \Lambda_0$ ($\mathrm{bvd} = 0$), $A^x, B^x, C^y, D^y, A^y, B^y, C^x, D^x \in \Lambda_1$ ($\mathrm{bvd} = 1$), their sums lie in $\Lambda_1$, raising to $x$ or $y$ lies in $\mathcal{L}_1$ ($\mathrm{bvd} = 2$), hence $W_{\mathrm{lhs}}, W_{\mathrm{rhs}} \in \mathcal{L}_1 \subseteq \mathcal{L}_n$ for every $n \ge 1$.
  - Polynomial identity $A D = (1+x)(1+x^2+x^4) = 1+x+x^2+x^3+x^4+x^5 = B C$ and ratio $\lambda = B/A = D/C > 0$ yield $\mathbb{N}^+ \vDash W$; `thm:wilkie` + `thm:hsistar:sound` yield finite-set type-isomorphism validity, while Wilkie (2000) gives $\mathsf{HSI} \nvdash W$. **Sound.**
- **Part 2 — Non-finite-axiomatizability via Gurevič's family $(G_m)$ (`L63–84`):**
  - Direct grammar check for every odd $m > 3$: $A, B_m, C_m, D_m \in \Lambda_0$ ($\mathrm{bvd} = 0$), $2^x := (1+1)^x \in \Lambda_0$ ($\mathrm{bvd} = 0$ since $1+1$ is closed), inner powers and pairwise sums lie in $\Lambda_1$ ($\mathrm{bvd} = 1$), outer powers and products lie in $\mathcal{L}_1 \subseteq \mathcal{L}_n$ ($\mathrm{bvd} = 2$). (See minor nit `N1` for the unused $m = 1$ case.)
  - Polynomial identity in $\mathbb{Q}[x]$: $(1 - x) A D_m = (1 - x^2)\sum_{j=0}^{m-1} x^{2j} = 1 - x^{2m} = (1 - x^m)(1 + x^m) = (1 - x) B_m C_m$; cancelling $1 - x \neq 0$ yields $A D_m = B_m C_m$ in $\mathbb{N}[x]$, hence $\mathbb{N}^+ \vDash G_m$ via $\lambda = B_m / A = D_m / C_m > 0$ with $u = x, v = 2^x$.
  - General-base-type isomorphism validity holds by Fiore–Di Cosmo–Balat (2006) (`1401.2567 L225`), which also implies finite-set validity.
  - Contradiction step: if any finite set $T$ of valid equations (over $\mathbb{N}^+$ or valid type isomorphisms, which are valid in $\mathbb{N}^+$ by `fac:hsi:sound`) derived all valid $\mathcal{L}_n$-equations ($n \ge 1$), then the finite extension $T' := T \cup \mathsf{HSI}$ (valid in $\mathbb{N}^+$) would derive $G_m$ (in both repeated-multiplication and exponentiated-numeral form, since $\mathsf{HSI}$ proves them equal) for every odd $m > 3$, contradicting Gurevič (1990) (`1401.2567 L218–223`). **Completely sound.**

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/ilik-1401.2567-levitz-height-n/verify.py`: exit `0`, empty stderr, `PASS: ilik-1401.2567-levitz-height-n (W and G_m in L_1, bvd=2, N+ & Z[x] exact, AST clean)`.
   - AST inspection: `2,044` AST nodes, `imports=['ast', 'fractions']` (stdlib-only), `0` floats/complex, `0` `ast.Div`, `0` `ast.FloorDiv`, `17` `ast.Pow` (all exact integer/`Fraction` exponentiations with positive integer exponents), `2` `ast.Mod` (exact parity checks), `22` `assert` statements, `trailing_nl=True`.
   - Verified `eq:uncurried` (`bvd = 1`, in $\mathcal{L}_0$) and `eq:curried` (`bvd = 3`, not in $\mathcal{L}_0$) match `sumaxioms.tex:L285–290` verbatim.

2. **Independent clean-room verification:**
   - Verified `in_Lambda_k(e, k) == (bvd(e) <= k)` and `in_L_n(e, k) == (bvd(e) <= k + 1)` across `10,000` random expression ASTs up to depth `5` for `k = 0..4`: **100% PASS**.
   - Verified exact polynomial identity $A D_m = B_m C_m$ in $\mathbb{Z}[x]$ for $m = 1..50$, exact `bvd` and total exponential height of $W$ (`bvd = 2`, total exp-height `2`) and $G_m$ (`bvd = 2`, total exp-height `3`), and exact integer equality of $G_m(x)$ for odd $m \in \{5, 7, 9, 11, 13, 15\}$ at $x \in \{1, 2, 3\}$ (closing the `x = 3` docstring gap `N3`): **100% PASS**.

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`4`):**
  - **`N1` (`COUNTEREXAMPLE.md:L71, L73`):** `L71` states *"Syntactic membership in $\mathcal{L}_1$ (for every $m \ge 1$)"* and `L73` asserts that $A^{2^x}, B_m^{2^x}, C_m^x, D_m^x, A^x, B_m^x, C_m^{2^x}, D_m^{2^x}$ *"all have $\mathrm{bvd} = 1$"*. For $m = 1$, $B_1 = D_1 = 1$ has no variables, so $B_1^{2^x}, D_1^x, B_1^x, D_1^{2^x}$ actually have $\mathrm{bvd} = 0$ (the statement holds verbatim for $m \ge 2$; $G_1$ itself still has $\mathrm{bvd} = 2$ and lies in $\mathcal{L}_1$, and Part 2 only invokes odd $m > 3$).
  - **`N2` (`COUNTEREXAMPLE.md:L19, L61`):** Minor prose slips: `L19` has a stray `"either"` (*"iff either $b$ has no variables and $\mathrm{bvd}(e) = 0$"*), and `L61` cites `Corollary cor:hsistar:complete` alongside `thm:wilkie` and `thm:hsistar:sound` though only the latter two are used in $\mathbb{N}^+ \vDash W \implies \mathsf{HSI}^* \vdash W \implies \llbracket W_{\mathrm{lhs}} \rrbracket_\rho \cong \llbracket W_{\mathrm{rhs}} \rrbracket_\rho$.
  - **`N3` (`verify.py:L8–9` vs `L219, L234`):** Docstring states *"G_m(x) holds for odd m in 5..11 and small x (1, 2, 3)"*, whereas `L219` checks `for xv in (1, 2):` (not `3`), and `L234` checks the full `Fraction` factorization only for `m <= 7 and xv <= 2`. Clean-room verification confirmed exact integer equality of $G_m(x)$ at $x = 3$ for all odd $m \le 15$.
  - **`N4` (Total-exponential-height remark):** Under the literal extension of Gurevič's $\mathcal{L}$ (where $2^x \in \Lambda_0$ has variable-in-base depth $0$), both $W$ and $(G_m)$ lie in $\mathcal{L}_1$. Note that even if a reader counted closed-base $2^x$ toward base height (bounding *total* exponential height of bases by $n$), $W$ has base total-exp-height `1` (breaking $\mathsf{HSI}$ for all $n \ge 1$) and $(G_m)$ has base total-exp-height `2` (breaking finite axiomatizability for all $n \ge 2$).

---

## 5. Gate 3 / Downstream Caveats

- Primary source audited is `arXiv:1401.2567v1` (`2014-01-10`, formatted as a LICS conference manuscript with commented `% \documentclass{mscs}`).
- Because the refutation uses Wilkie's `eq:wilkie` and Gurevič's `eq:gurevic` quoted inside `1401.2567` itself, Gate 3 must thoroughly verify:
  1. Whether Ilik published a revised conference/journal version of `1401.2567` (e.g., *LICS* / *MSCS* / *LMCS* / *TLCA* or his subsequent type-isomorphism papers) in which §4.1.1 was withdrawn, answered, or narrowed;
  2. Whether any post-2014 paper by Ilik, Di Cosmo, Balat, Fiore, Burris, Wilkie, Gurevič, or citers of `1401.2567` through December 2026 already noted that $W$ and $(G_m)$ sit at base-variable nesting depth $2$ (one level above $\mathcal{L}$), resolving the §4.1.1 question.
