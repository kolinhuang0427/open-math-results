# Adversarial Audit Report (Pass 2) — `targets/barekat-0811.3801-ribbon-q-ce`

- **Auditor:** `audit-3` (blind Pro audit)
- **Target:** `targets/barekat-0811.3801-ribbon-q-ce/`
- **Primary Source (compiled VoR PDF verified):** Farzin Barekat and Stephanie van Willigenburg, *Composition of transpositions and equality of ribbon Schur $Q$-functions*, *The Electronic Journal of Combinatorics* **16**(1) (2009), #R110 (28 pp., published 31 Aug. 2009), `doi:10.37236/199`, canonical VoR URL `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r110` (direct PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1r110/pdf`, diamond OA; copyright retained by authors). Cross-checked against `arXiv:0811.3801v2` (27 pp., 1 Sep. 2009). Confirmed no paywalled journal extension exists (*E-JC* **16**(1):R110 is the final published journal VoR).
- **Verdict:** **`PASS`** (Pass 2: all Pass-1 blocking defects from `#2677` resolved cleanly; mathematical proof, literal 2D verification, exact pure-integer verifier with zero AST violations, compiled VoR citations, metadata, and prose hygiene all verified).

---

## 1. Primary-Source Verification (Compiled *Electron. J. Combin.* 16(1):R110 VoR PDF)

All definitions, equations, examples, and the conjecture statement in `TARGET.md` and `COUNTEREXAMPLE.md` match the compiled 28-page *E-JC* **16**(1):R110 VoR PDF verbatim:

| Item | Compiled *E-JC* **16**(1):R110 VoR | Verification |
|---|---|---|
| Disjoint union $D_1 \oplus D_2$, concatenation $D_1 \cdot D_2$, near concatenation $D_1 \odot D_2$ | **Sec. 2 & 2.1**, pp. 3–5 (**Example 2.3**, p. 5) | Exact: $D_1$ north-east of $D_2$; $\cdot$ shifts $D_1$ 1 cell west; $\odot$ shifts $D_1$ 1 cell south. |
| Operations $\circ$ and $\bullet$ (**eq. (2.1)**) & **Example 2.4** | **Sec. 2.1**, p. 5 | Exact: top-right-to-bottom-left convention; `21 \circ 31 = (3,4,1,3,1)`, `21 \bullet 31 = (3,3,1,1,3,1)`, and `312 \bullet 2 = (3,3,1,1,3,1)` all match verbatim (Pass-1 false typo note removed). |
| Associativity of $\bullet$ | **Proposition 2.5**, Sec. 2.2, p. 6 | Exact: $\alpha \bullet (\beta \bullet D) = (\alpha \bullet \beta) \bullet D$. |
| Weakly amenable tableaux, $\mathfrak{r}_\alpha$, $\Omega$ basis, Euler relations | **Sec. 3**, pp. 6–7 (**eq. (3.1)**), **Prop. 3.1** (p. 8), **eq. (3.11)** (p. 10) | Exact: $1' < 1 < 2' < 2 < \cdots$; $\{q_\lambda\}_{\lambda\text{ strict}}$ is a $\mathbb{Z}$-basis of $\Omega$; $2q_{2x} = \sum_{r=1}^{2x-1} (-1)^{r-1} q_r q_{2x-r}$. |
| Ribbon Schur $Q$-function identities | **Proposition 3.3**, Sec. 3.1, p. 9 (**eqs. (3.4)–(3.8)**) | Exact: antipodal invariance eq. (3.4), Jacobi–Trudi & transpose invariance eq. (3.5), coarsening expansion eq. (3.6), multiplication eqs. (3.7)–(3.8). |
| Ribbon restriction & examples | **Proposition 5.3** (pp. 23–24), **Examples 5.8 & 5.10** (p. 25) | Exact: $[\mathfrak{r}_\alpha]_{x_1^n} = 2$; all 6 example products match verbatim. |
| **Conjecture 5.11** | **Sec. 5.1**, p. 26 | Exact statement and *"has been confirmed for ribbons with up to 13 cells"* quote match verbatim. |

---

## 2. Adversarial Mathematical Audit (Pass 2)

1. **Counterexample at $n = 12$:** $\alpha = (1, 5, 1, 2, 3) = D \odot (D^t)^\circ \odot D$ and $\beta = (1, 3, 2, 1, 1, 1, 3) = D \cdot (D^t)^\circ \cdot D$ for $D = (1, 3)$ (skew shapes $(8,8,4,4,3)/(7,3,3,2,0)$ and $(6,6,4,3,3,3,3)/(5,3,2,2,2,2,0)$, both valid $12$-cell ribbons).
2. **Exact equality $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$ in $\Omega$:** Clearing denominators via $Q_k = 2^{k-1} q_k \in \mathbb{Z}[q_1, q_3, \ldots]$ gives the exact identical 9-term polynomial $4096\,\mathfrak{r}_\alpha = 4096\,\mathfrak{r}_\beta \in \mathbb{Z}[q_1, q_3, q_5, q_7, q_9, q_{11}]$, verified independently by coarsening eq. (3.6), Jacobi–Trudi eq. (3.5), multiplication recurrence eq. (3.8), and direct 2D weakly amenable tableaux on $m = 2$ (13 terms) and $m = 3$ (91 terms) variables, with $[\mathfrak{r}_\alpha]_{x_1^{12}} = [\mathfrak{r}_\beta]_{x_1^{12}} = 2$ and $\mathfrak{r}_{3 \bullet D} = \mathfrak{r}_{(1,4,1,3,3)} \neq \mathfrak{r}_\alpha$. By Proposition 3.1 (p. 8), $\Omega \hookrightarrow \mathbb{Q}[q_1, q_3, \ldots]$ is injective, so $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$ identically in $\Omega$.
3. **Orientation & Non-Factorability Proof (Pass-1 Fix Verified):**
   - `COUNTEREXAMPLE.md` (Secs. 1 & 3) and `verify.py` (`comp_to_word`, `word_to_comp`, `rot`, `trans`, `circ`, `bullet`) now use the paper's exact top-right-to-bottom-left convention (`0` $= \cdot$ vertical step down, `1` $= \odot$ horizontal step left), giving $w(\alpha) = (0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1)$ and $w(\beta) = (0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1)$.
   - Every proper divisor $d \in \{2, 3, 4, 6\}$ of $12$ is checked explicitly in `COUNTEREXAMPLE.md` Sec. 3 and exhaustively in both `verify.py` and our independent literal-2D verifier `/tmp/independent_barekat_audit.py`: none of the 8 ribbons in $\mathrm{orbit}(\alpha) \cup \mathrm{orbit}(\beta)$ admits any non-trivial $\circ$- or $\bullet$-factorization.
   - By associativity of $\circ$ and $\bullet$ (Proposition 2.5, p. 6), dropping size-$1$ identity factors forces $j = 0$ and $(k, \ell) \in \{(1, 0), (0, 1)\}$, so Conjecture 5.11 requires $\beta \in \{\alpha, \alpha^t, \alpha^\circ, (\alpha^t)^\circ\}$, which is false.
   - All companion claims in `COUNTEREXAMPLE.md` Sec. 4 (full 8-element equality class at $n = 12$, $k = 1, 2$ boundary remarks, $k = 4, 5$ pairs at $n = 15, 18$, and extra witnesses at $n = 15, 16$) were cross-checked directly against the literal 2D engine and match verbatim.

---

## 3. Computational Verification, AST Audit & Hygiene (Pass 2)

### Target Verifier Execution
Command: `.venv/bin/python -B -W error -u targets/barekat-0811.3801-ribbon-q-ce/verify.py`
Exit code: **`0`**
Verbatim stdout:
```text
CHECK 0 PASS: paper examples (incl. Ex 2.4, 5.8, 5.10, even-|u|) & small-shape identities verified
CHECK 1 PASS: all 8 ribbons match 9-term 2^12*r_alpha across eqs. (3.6), (3.5), (3.8); != 3 bullet (1,3)
CHECK 2 PASS: weakly amenable tableaux agree for m=2 (13 terms) and m=3 (91 terms); != 3 bullet (1,3)
CHECK 3 PASS: all 8 ribbons have zero non-trivial circ- or bullet-factorizations; beta not in D4 orbit of alpha
CHECK 4 PASS: exhaustive scan of all 2048 size-12 ribbons finds exact class size 8 = orbit(alpha) U orbit(beta)
CHECK 5 PASS: bonus witnesses verified at n=15 (2 pairs), n=16 (2 pairs), n=18 (1 pair)
PASS
```

### Independent 2D Clean-Room Verification (`/tmp/independent_barekat_audit.py`)
Command: `.venv/bin/python -B -W error -u /tmp/independent_barekat_audit.py`
Exit code: **`0`**
Verbatim stdout:
```text
INDEPENDENT 2D BAREKAT AUDIT PASS: EJC_Ex2.4(312*2=331131)=EXACT, Ex5.8&5.10=OK, alpha=beta (9 terms, m=2&3 2D WAT match), all 8 class members have 0 true 2D circ/bullet factorizations, beta not in orbit(alpha)
```
Additional literal-2D cross-check of every explicit composition, orbit, skew diagram, reduced fraction, $k = 1, 2, 4, 5$ claim, and asymmetric even-$|u|$ test `(2,1,1) \bullet (1,3) == (1,4,1,2,1,3,1,1,2)` in `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`: exit `0` (`ALL 2D PROSE CROSS-CHECKS PASS!`).

### Strict External AST & Hygiene Audit
- **External AST check on `verify.py`:** `EXT_AST_BAD: []` — **0** floats, **0** complex numbers, **0** `ast.Div`, **0** `ast.FloorDiv` (all 4 Pass-1 `//` ops eliminated via `>> 1` and `d * m == n`), **0** `ast.Pow`, **0** banned imports (`decimal`, `fractions`, `math`, `cmath`, `numpy`, `scipy`, `sympy`, `random`, `statistics`), **0** dynamic execution calls (`eval`, `exec`, `compile`, `__import__`).
- **`__pycache__` / `*.pyc` count:** **`0`**.
- **Metadata & YAML:** Bare YAML `status: candidate` and original `owner: scout-5` preserved in `TARGET.md`; `vor_url` and E-JC diamond-OA `license` added.
- **Prose hygiene & citations:** Zero `.tex`/`.src`/`.arxiv_cache`/line-number/raw-label/unexpanded-custom-macro/Gate/agent leaks across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` (aside from YAML `owner: scout-5`); zero dangling bracket citations; relative links only (`COUNTEREXAMPLE.md`, `verify.py`); `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 independent novelty audit by `watch-4` (`watch-3` excluded).
