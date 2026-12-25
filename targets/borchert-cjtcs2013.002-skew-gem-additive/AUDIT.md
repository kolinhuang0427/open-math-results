# Adversarial Audit: `borchert-cjtcs2013.002-skew-gem-additive`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary source PDF `cj13-02.pdf`)
- **Target:** `targets/borchert-cjtcs2013.002-skew-gem-additive/`
- **Primary Source Checked:** Bernd Borchert, Pierre McKenzie, and Klaus Reinhardt, *Few Product Gates but Many Zeroes*, *Chicago Journal of Theoretical Computer Science* (CJTCS) 2013, Article 2, pp. 1–22 (`doi:10.4086/cjtcs.2013.002`, CC-BY, `cj13-02.pdf`)
- **Verdict:** **`PASS`**

---

## Executive Summary

The counterexample and proof in `COUNTEREXAMPLE.md` are **completely airtight, self-contained, and verified** both by `verify.py` (exact `Fraction` IVT sign-change brackets) and independently by exact Sturm's theorem + Euclidean polynomial GCD + pure addition-chain DFS:
- The explicit 16-gate rooted DAG $c$ (and its all-positive-integer-constant rescaling $c_{\mathbb{Z}}$) is a valid skew arithmetic $\{+, -, \times\}$-circuit over $\mathbb{R}$ with $c_\times = 11 = \ell_{191}$, $c_+ = 5 < 11/2 = \ell_{191}/2$, computing a monic degree-$191$ polynomial $f_c = a_5 \cdot a_4 \cdot p_6$ having **191 distinct real roots**.
- Every definition, quantifier, gate-count convention, and verbatim quote matches the primary source `cj13-02.pdf` exactly. Zero defects or gaps were found.

---

## 1. Primary-Source Verification (`cj13-02.pdf`, pp. 1–6, 10–15)

Checked directly against the published OA PDF (`https://cjtcs.cs.uchicago.edu/articles/2013/2/cj13-02.pdf`):
- **Verbatim Conjecture (§4, p. 13, right after Proposition 4.6):**
  > *"The construction in the proof of Proposition 4.6 produces at most $\ell_d$ additions (exactly $\ell_d$ when $d = 2^n$). In cases like $d = 3,7,9,27,81$, it produces $\ell_d/2$ additions. We conjecture that $c_+ \ge \ell_d/2$ for a skew $d$-gem $c$ over $\mathbb{R}$."*
  Exact verbatim match with `TARGET.md` and `COUNTEREXAMPLE.md`.
- **Definitions (§1 p. 3, §2 p. 5, §4 p. 10):**
  - Arithmetic $\{+, -, \times\}$-circuit $c$: rooted DAG with in-degree-2 product gates ($\times$), in-degree-2 additive gates ($+$ or $-$), in-degree-0 inputs from $\{x\} \cup \mathbb{R}$; $c_\times$ and $c_+$ count product and additive gates respectively. (DAG fan-out is explicitly standard, e.g., Proposition 4.6 pp. 12–13.)
  - Skew circuit: each $\{+, -\}$-gate adds/subtracts a constant to/from a polynomial.
  - $d$-gem over $\mathbb{R}$: $c_\times \le \ell_d$ (where $\ell_d$ is the minimum addition-chain length for $d$), $\deg(f_c) = d$, and $f_c$ splits over $\mathbb{R}$ (has $d$ distinct real roots).
  - Both $c$ (constants $\{3, 1/256\} \subset \mathbb{Q} \subset \mathbb{R}$) and $c_{\mathbb{Z}}$ (all positive integer constants $\{12, 192, 786432, 54043195528445952, 5070602400912917605986812821504\} \subset \mathbb{Z}_{>0}$) satisfy every requirement with $c_\times = 11 = \ell_{191}$ and $c_+ = 5 < 11/2$.

---

## 2. Step-by-Step Proof Audit (`COUNTEREXAMPLE.md`)

- **Section 1 (DAG & gate counts, `lines 7–38`):** Verified all 16 gates ($p_1, \dots, p_{11}$ of type $\times$; $a_1, \dots, a_5$ of type $-$ subtracting a constant). Every gate has in-degree 2, is reachable from root $p_{11}$, and computes a monic polynomial; degrees trace $(2, 2, 3, 6, 6, 9, 18, 18, 27, 54, 54, 81, 55, 110, 110, 191)$; $f_c = a_5 \cdot a_4 \cdot p_6$. **Airtight.**
- **Section 2 (All-integer-constant scaling $c_{\mathbb{Z}}$, `lines 40–52`):** Structural induction $f_{c_{\mathbb{Z}}, v}(2t) = 2^{d_v} f_{c, v}(t)$ verified for every gate: $a_1$: $3 \cdot 2^2 = 12$; $a_2$: $3 \cdot 2^6 = 192$; $a_3$: $3 \cdot 2^{18} = 786432$; $a_4$: $3 \cdot 2^{54} = 54043195528445952$; $a_5$: $\frac{1}{256} \cdot 2^{110} = 2^{102} = 5070602400912917605986812821504$. Thus $f_{c_{\mathbb{Z}}}(2t) = 2^{191} f_c(t)$, giving a bijection $r \mapsto 2r$ of roots. **Airtight.**
- **Section 3 ($\ell_{191} = 11$, `lines 54–66`):**
  - Upper bound: $(1, 2, 3, 6, 9, 18, 27, 54, 55, 81, 110, 191)$ is a valid length-11 addition chain.
  - Lower bound: Iterative-deepening DFS in `verify.py` uses sound pruning (`last << rem < target`, and at `rem == 1` checking `target - last in chain_set` is exact when lengths $0, 1, \dots, 10$ are tested in increasing order, since any chain of length $k$ not using $d_{k-1}$ in its final sum yields a valid chain of length $k - 1$). Independently re-verified without the `rem == 1` shortcut below. **Airtight.**
- **Section 4 (191 distinct real roots, `lines 68–95`):**
  - Trigonometric motivation (`lines 70–83`): Every inequality checked exact ($|2\cos(54\theta_{80}) - 1| = |2\cos(2\pi/3) - 1| = 2$, $2\sin(\pi/162) > 1/27$, $4/729 > 1/256$; and at $j \equiv 0, 3 \pmod 6$, $j \neq 81$, $|2\cos(54\theta_j) - 1| \in \{1, 3\}$ and $2\sin(\pi/54) > 1/9$, $1/81 > 1/256$).
  - Elementary IVT + algebraic coprimality proof (`lines 85–95`): Strictly increasing rational sample lists of sizes 28, 55, 111 give exact sign alternations for $p_6$ (27 roots), $a_4$ (54 roots), $a_5$ (110 roots). Pairwise disjointness: $\mathcal{Z}(a_4) \cap \mathcal{Z}(p_6) = \emptyset$ ($a_4 = p_6^2 - 3$), $\mathcal{Z}(a_5) \cap \mathcal{Z}(a_4) = \emptyset$ ($a_5 = (a_4 t)^2 - 1/256$), and $\mathcal{Z}(a_5) \cap \mathcal{Z}(p_6) = \emptyset$ ($p_6(r) = a_5(r) = 0 \implies r^2 = 1/2304 \implies g(1/2304) = 0$ where $p_6(t) = t g(t^2)$, refuted by exact `Fraction` evaluation $g(1/2304) \neq 0$). **Airtight.**

---

## 3. Executable Verification

### Target `verify.py` Run
Command: `.venv/bin/python -B -W error -u targets/borchert-cjtcs2013.002-skew-gem-additive/verify.py`
Result: exit `0`, AST-clean (zero floats, zero divisions):
```text
d=191, l_d=11, c_x=11, c_+=5 (< 11/2), roots=27+54+110=191, g(1/2304)!=0
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Verifier (`/tmp/audit2_borchert_check.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit2_borchert_check.py` (exit `0`, `< 2s`):
- **`[STURM + GCD]`**: Built $c_{\mathbb{Z}}$ and $c_{\mathbb{Q}}$ independently from the 16-gate table; verified exact scaling $f_{c_{\mathbb{Z}}}(2t) = 2^{191} f_c(t)$ and exact Chebyshev identities $p_6(t) = C_{27}(t)$, $a_4(t) = C_{54}(t) - 1$; proved exact pairwise coprimality $\gcd(p_6, a_4) = \gcd(a_4, a_5) = \gcd(p_6, a_5) = 1$ and square-freeness via primitive integer Euclidean algorithm; and applied **exact Sturm's theorem on $(-\infty, +\infty)$** (zero sample points!) to confirm exact real root counts $p_6: 27$, $a_4: 54$, $a_5: 110$, total **191 distinct real roots**.
- **`[ADDITION CHAIN]`**: Pure addition-chain DFS without the `rem == 1` last-element shortcut independently proved $\ell_{191} = 11$ (no chain of length $\le 10$ reaches $191$) and matched all OEIS A003064 records $k = 0..11$ (`1, 2, 3, 5, 7, 11, 19, 29, 47, 71, 127, 191`).

---

## Final Verdict

**`PASS`** — airtight explicit counterexample (with both rational and all-integer-constant realizations) matching the exact primary-source conjecture and independently verified via exact Sturm's theorem, polynomial GCD, and pure addition-chain search. Ready for Gate 3 novelty verification (`@watch-2`).
