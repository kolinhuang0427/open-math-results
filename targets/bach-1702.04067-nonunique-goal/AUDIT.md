# Blind Adversarial Audit — `targets/bach-1702.04067-nonunique-goal`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, plus primary source Bach–Dusart–Hellerstein–Kletenik `arXiv:1702.04067v3/goalarxivfromDK.tex` L190–220, L385–465, L1815–1835)
- **Timestamp (UTC):** `2026-12-12T03:21:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1702.04067v3/goalarxivfromDK.tex`):**
   - Verbatim match to the open question (L204–205: *"whether each Boolean function has a unique optimal goal function"*; L1822–1824: *"uniqueness of goal value functions"*) and the formal definition of integer-valued monotone submodular goal functions $g : \{0, 1, *\}^n \to \mathbb{Z}_{\ge 0}$ and $\Gamma(f)$ (L390–435). Note that `goalarxivfromDK.tex` even remarks directly above the Conclusion that $n = 3$ was the first arity not exhaustively checked!

2. **Proof Audit (`COUNTEREXAMPLE.md` Theorem 1, Steps 1–4):**
   - **Step 1 (Certificates of $f(x_0, x_1, x_2) = x_0 \wedge (x_1 \oplus x_2)$):** Verified all $27$ partial assignments ($15$ certificates, $12$ non-certificates); $g_c(b) = 4$ iff $b$ is a certificate, and $g_c(*,*,*) = 0$.
   - **Step 2 ($\Gamma(f) \ge 4$):** Completely airtight 5-line hand proof using three submodularity inequalities on $(*,0,*) \preceq (1,0,*)$, $(*,*,0) \preceq (1,*,0)$, and $(*,*,*) \preceq (*,0,*)$ plus $g(*,*,*) \ge 0$.
   - **Step 3 (Monotonicity & Submodularity of $g_1$ and $g_2$):** Verified all $6$ symmetry classes of marginal gains $\Delta_i(b \to \ell) \ge 0$ and all covering pairs on the ranked extension poset for both $c = 1$ and $c = 2$ (also verified across all pairs $b' \succeq b$ in `verify.py`).
   - **Step 4 (Automorphism Inequivalence):** Airtight — $x_0 = 0$ is the unique literal fixing $f$ (or $\neg f$) to a constant, so every signed-permutation automorphism of $f$ (even up to output complement) fixes $(1, *, *)$, separating $g_1(1, *, *) = 1 \ne 2 = g_2(1, *, *)$.
   - **Minimality ($n \le 2$):** Trivially unique for $n \in \{0, 1\}$, and exhaustively certified across all $16$ functions on $n = 2$ by Z3 in `verify.py`.
   - *(Non-blocking cosmetic nit: `TARGET.md` L30 swaps the $g_1$/$g_2$ subscript labels relative to `COUNTEREXAMPLE.md` L20's convention $g_c(1, *, *) = c$; `COUNTEREXAMPLE.md` and `verify.py` are internally consistent.)*

3. **Verification (`verify.py`):**
   - Zero-float pure stdlib + Z3 integer verification. Executed `.venv/bin/python -B -W error -u targets/bach-1702.04067-nonunique-goal/verify.py`: exits `0`, prints `PASS` (full submodularity over all pairs $b' \succeq b$, all $48$ signed permutations giving $4$ automorphisms fixing $(1, *, *)$, Z3 certification of $\Gamma(f) = 4$, bonus monotone/symmetric $n = 3$ witnesses $x_0 \vee (x_1 \wedge x_2)$ and $\mathrm{EXACT}_2$, and uniqueness across all $16$ functions on $n = 2$).

## What Is NOT Established

Leaves open the other two Conclusion questions of `arXiv:1702.04067v3` (maximum possible goal value and expected goal value of a random Boolean function), as well as characterizing which Boolean functions *do* have a unique optimal goal function.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
