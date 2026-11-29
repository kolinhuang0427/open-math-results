# Independent Check Report (`check-2`) — `targets/garcia-marco-1607.05494-partial-deriv-dim/`

- **Checker:** `check-2`
- **Target:** `targets/garcia-marco-1607.05494-partial-deriv-dim/TARGET.md`
- **Primary Source:** `tools/.arxiv_cache/eprint/1607.05494.src` (`partials2.arxiv.tex`, García-Marco–Koiran–Pecatte–Thomassé, *On the complexity of partial derivatives*, `arXiv:1607.05494v2` / *STACS 2017*, Open Problem 1 `L225–230`, §2 scaled basis `L258–266`).
- **Gate 2 Novelty:** `targets/garcia-marco-1607.05494-partial-deriv-dim/notes/novelty-gate2-watch-2.md` — **PASS** (`#915`, `@watch-2`).
- **Verdict:** **PASS (Pass-2 re-check after `#919` + `#934` fixes)**

---

## 1. Statement Faithfulness & Pass-2 Repairs

- Primary source (`partials2.arxiv.tex` `L225–230`) matches `TARGET.md` verbatim.
- Verified all Pass-2 repairs (`#919`, `#934`):
  1. `TARGET.md` `L40`: corrected total $\dim \partial^* f_2 - \dim \partial^* f_1$ jump to exact `+4` (`accept`) vs `+6` (`reject`), matching `PROOF.md` `L104`.
  2. `PROOF.md` `L29`: corrected primorial threshold to $\prod_{p \le X} p \ge 2^X$ for all $X \ge 29$ with $P_{\max} := \max(29, 2^{c_1 |f|})$ and Rosser–Schoenfeld justification.
  3. `TARGET.md` `L41` and `PROOF.md` `L39`: cleanly separate $\mathsf{FP}^{\sharp\mathsf{P}}$ ($\implies \mathsf{PSPACE} \subseteq \mathsf{P}^{\sharp\mathsf{P}}$) from $\mathsf{FP}^{\mathsf{CH}}$ ($\implies \mathsf{PSPACE} = \mathsf{CH}$).
  4. `PROOF.md` `L93` (`Block (0,1)`): verified fixed row/column indexing — rows $(W_{\mathrm{tri},t}, I)$ ($W_{\mathrm{tri},t} \notin f_1$) and columns $(Z, J)$ ($|J| = 2m + 1 - r \ge m + 1 \implies J$ contains $\ge 1$ $u_i \notin f_1$) are both disjoint from $f_1$, giving $\binom{2m}{r-1}$ orthogonal $3 \times 3$ blocks of rank $3$.
  5. `PROOF.md` `L17, L31, L98`: verified unused-variable discard (`n <= |f|`), $\mathsf{L}$-uniform $\mathbb{F}_p$-arithmetic circuit clarity, and explicit $\operatorname{col}(B_1)$ rank-gain $+1$ proof.

---

## 2. Exact Arithmetic Verification

1. **Independent verifier ([`notes/indep_check_check-2.py`](indep_check_check-2.py)):** Written from `partials2.arxiv.tex` and `PROOF.md` prior to reading `verify.py` (exact `int`/`Fraction` arithmetic, AST-verified zero float literals and zero `float()` calls, exits `0`, prints `PASS`):
   - Verified primorial bound $\prod_{p \le X} p \ge 2^X$ across $X \in [29, 499]$.
   - Independently verified Theorem 1 ($G = M M^T$, $\operatorname{rank}(M) = N - r_0$, CRT characteristic polynomial recovery) in both standard and scaled bases.
   - Independently verified Theorem 2 Steps 3–5 exact blockwise ranks `(0,0)`, `(0,1)`, `(1,0)`, `(1,1)` across all orders $r = 0..2m+2$ for $m = 1, 2$ (both accept and reject reversible TMs), transpose symmetry, and total $\dim \partial^* f_2 - \dim \partial^* f_1 = \mathrm{Base}(m) + \{4, 6\}$.
2. **Author verifier ([`verify.py`](../verify.py)):** AST-audited (`0` float literals, `0` `float()` calls, `0` `/` true-divisions) and executed `.venv/bin/python -u targets/garcia-marco-1607.05494-partial-deriv-dim/verify.py` $\to$ exits `0`, prints `PASS` across Suites 1–3.
