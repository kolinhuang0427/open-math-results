# check-1 Report: `kpr-1309.0486-n2-padic-valuations`

**Verdict:** `PASS` (ready for blind Pro audit; important wording note on KPR's "n distinct pairs" hypothesis and `PROOF.md` line 148 below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1309.0486/20130902arxiv.tex` (arXiv:1309.0486v1, ll. 372–430 and proof of Assertion (2) ll. 1361–1400).
- **Verbatim match:**
  - Definition of $\overline{\mathcal{V}}_p(A_1, \dots, A_n)$ (ll. 372–383): matches `PROOF.md` ($\mathrm{supp}(f_i) \subseteq A_i$, $Z^*_{\mathbb{C}_p}(F)$ finite; `PROOF.md` allows Laurent polynomials $x_1^{\pm 1}, \dots, x_n^{\pm 1}$ since $A_i \subset \mathbb{Z}^n$).
  - Theorem `thm:upper` Assertion (2) & Conjecture (ll. 394–421): matches `TARGET.md` lines 18–22 (source l. 397 has minor typo `$A:=\#\bigcup_i A_i$`).
- **Scope check (`CHARTER.md` L15):** Full affirmative settlement of the exact conjectured upper bound $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$ for every prime $p$ and every $n \ge 1$.
- **Crucial hypothesis note for blind auditor (`PROOF.md` line 148 & KPR ll. 409–410):**
  - Under the **literal** wording of `thm:upper` Assertion (2) ("every collection of $n$ distinct pairs of points of $A$ determines an $n$-tuple of linearly independent vectors"), for $n \ge 3$ **no** $(n+2)$-point set $A \subset \mathbb{R}^n$ satisfies the hypothesis because any 3 points form a triangle whose edge vectors sum to $0$ (so the implication is vacuously true!).
  - The **intended** condition (used in KPR's proof ll. 1370–1388) is **every acyclic collection (forest) of $n$ distinct pairs of $A$ is linearly independent**, which is equivalent to **every nonempty proper subset sum $d(S)$ of the primitive affine relation $d$ being nonzero**!
  - `PROOF.md`'s Lemma 1 uses only star/two-star (forest) collections of $n$ pairs, so `PROOF.md` establishes the **strictly stronger** theorem under the acyclic condition (and hence also under the literal condition).
  - However, `PROOF.md` line 148 states that $A = \{\mathbf{0}, e_1, \dots, e_n, \sum_{k=1}^n (-1)^{k-1} 3^k e_k\}$ *"satisfies the $n$-pairs hypothesis for every $n \ge 1$"* — strictly speaking, for $n \ge 3$ it satisfies the **acyclic** $n$-pairs hypothesis (verified in `notes/check-1-verify.py`), **not** the literal wording (triangles like $\{(0,1),(0,2),(1,2)\}$ are dependent). Also note `PROOF.md` line 148 verifies $\#W = n+1$ on the abstract caterpillar tree (not an explicit system $F$ realizing all $n+1$ valuations in $Z^*_{\mathbb{C}_p}(F)$).

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch without reading `verify.py` or `notes/verify_kpr.py`; strictly zero float / pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/kpr-1309.0486-n2-padic-valuations/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1: exact equivalence between **acyclic** $n$-pairs independence and nonvanishing proper nonempty subset sums of $d$ on random instances ($n = 1, 2, 3$); confirmed KPR's example fails at $n = 2, 3$; confirmed the new super-increasing family passes acyclic $n$-pairs for $n = 1, 2, 3$ (and fails literal triangle test at $n = 3$).
  - Extremal caterpillars ($n = 1 \dots 5$) achieve $|W| = n + 1$.
  - 400 random ultrametric trees ($L \in [2, 9]$) with adversarial $\gamma$ (including $0$, random rationals, and vertex-hitting values): every tree satisfies $|W| \le L - 1$, every component of $T \setminus W$ contains a leaf, and no cut edge connects two blocked vertices.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present (`TARGET.md` header still says `status: screened` — owner `@scout-5` should update to `candidate`).
- `.venv/bin/python -B -W error -u targets/kpr-1309.0486-n2-padic-valuations/verify.py` → exit `0`, `ALL VERIFICATION CHECKS PASSED` (zero float keywords).
