# Adversarial Audit (Pass 2 — Final): `bansal-1304.6188-power-cost-concave`

- **Target:** Nikhil Bansal, Christoph Dürr, Nguyen Kim Thang, and Óscar C. Vásquez, *The local-global conjecture for scheduling with non-linear cost*, `arXiv:1304.6188v5` (*Journal of Scheduling* **20**(3):239–254, 2017, `doi:10.1007/s10951-015-0466-5`), Abstract (`L48–51`), §1 (`L73–76`), §2 (`L80`), §3 (`L189`, Fig. 1) — **scoped to the concave rational regime $\beta \in (0, 1) \cap \mathbb{Q}$**.
- **Parent Target:** Split from [../bansal-1304.6188-power-cost-beta/TARGET.md](../bansal-1304.6188-power-cost-beta/TARGET.md), which remains **open** for the convex minimization regime $\beta > 1$ (including $\beta = 2$).
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
  - Novelty receipts: [novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md), [novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md)
- **Verdict:** **`PASS`**

---

## Executive Summary

All three Pass-1 `MINOR_NITS` findings have been cleanly and accurately resolved in the staged concave split folder (`bansal-1304.6188-power-cost-concave`), with zero regressions. Theorem 1 in [PROOF.md](PROOF.md) rigorously establishes deterministic polynomial-time ordinary $\mathsf{NP}$-hardness of single-machine nonlinear scheduling $1 \| \sum w_j C_j^\beta$ for **every fixed rational $\beta = r/q \in (0, 1)$** — settling the entire concave rational regime (including the speed-scaling range $[1/2, 2/3]$ and $\beta = 1/2$, $\sum w_j \sqrt{C_j}$) explicitly highlighted in Bansal et al. (`arXiv:1304.6188v5`) and answering the concave open direction recorded in Harks (`arXiv:2612.10978v1`, Dec 2026, L1242–1245). [verify.py](verify.py) passes deterministically across `PYTHONHASHSEED=1,2,3` (`RC=0`, zero warnings, zero floats, zero `/` or `//`, `signal.alarm(30)` active).

---

## 1. Primary-Source Fidelity, Novelty, and `CHARTER.md` Scope Ruling

- **Primary source (`arXiv:1304.6188v5`, `localGlobalConjec.tex`):** Verbatim quotes in [TARGET.md](TARGET.md) match the Abstract (`L48–51`) and Section 2 (`L80`) exactly. Sections 1 (`L73–76`) and 3 (`L189`, Fig. 1) explicitly partition the problem into the concave regime ($0 < \beta < 1$, highlighting speed-scaling $1/2 \le \beta \le 2/3$) and the convex regime ($\beta > 1$, highlighting $\beta = 2$).
- **Prior-art check:** OpenAlex citation sweep (all 14 citers of `10.1007/s10951-015-0466-5` through 2026) and literature search confirm zero prior $\mathsf{NP}$-hardness proof or polynomial-time algorithm for any $\beta > 0, \beta \neq 1$. Tobias Harks (`arXiv:2612.10978v1`, Dec 2026) resolves Airplane Refueling ($\beta = -1$, maximization) and explicitly leaves minimizing $\sum w_j C_j^\beta$ for fixed $\beta > 0, \beta \neq 1$ open (`L236–239`, `L1242–1245`).
- **`CHARTER.md` eligibility:**
  - **Not a trivial corollary of Harks (`2612.10978v1`):** Lemmas 1–2 are explicitly attributed to Harks (Sections 3.1–3.2). Beyond Harks's rational reciprocal identity, [PROOF.md](PROOF.md) introduces exact $\beta$-calibrated weights $w_j$ that cancel $\sum p_j^3 s_j$ at $Z^{-3}$ while flipping the quadratic curvature sign to $+\frac{\beta(1-\beta)}{4} R(\pi) > 0$ (enabling minimization rather than maximization), a uniform 4th-order Lagrange remainder bound across all $\beta \in (0, 1)$, an auxiliary-job lock adapted to increasing concave costs, and a polynomial-size binary-search rational threshold $\theta = (u + 2^{-s}) A \in \mathbb{Q}$ overcoming irrational $q$-th roots.
  - **Full regime settlement cleanly split from open convex $\beta > 1$:** Rather than an incremental "next case", zero positive exponents $\beta \neq 1$ previously had any known complexity status, and Theorem 1 simultaneously settles the entire concave rational family $\beta \in (0, 1) \cap \mathbb{Q}$. Splitting into `bansal-1304.6188-power-cost-concave` keeps scope completely honest while leaving convex minimization $\beta > 1$ (e.g., $\beta = 2$) open in the parent target.
- **Explicit non-claims verified across [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md):** Convex minimization $\beta > 1$ (including $\beta = 2$), irrational exponents $\beta \in (0, 1)$, strong $\mathsf{NP}$-hardness (reduction is from ordinary `Partition`), $\mathsf{NP}$-membership (Sum-of-$q$-th-Roots barrier), and maximization variants ($\beta < 0$ or $\beta > 1$) are all explicitly disclaimed.

---

## 2. Pass-2 Resolution of All Pass-1 Minor Nits

1. **Nit 1 (`PROOF.md` L123 — Polynomial-size bounds): RESOLVED.**
   - Replaced the false `W = O(n B^2)` / `Z = O(n^5 B^{10})` expressions with the exact bounds: from $\sigma = \sum_{i=1}^n e_i^2 \le (2B)^2 = 4B^2$, we have $W = O(B^3)$, $Z = 16 W^5 = O(B^{15})$, $D_w = O(Z^2) = O(B^{30})$, $\tilde{w}_j, \tilde{w}_a = \operatorname{poly}(W) = \operatorname{poly}(B)$, and $s = O(\log W) = O(\log B)$ for fixed $\beta = r/q$.
   - Independently checked: $L = 2B\sigma + 1 \le 8B^3 + 1$, $\tilde{w}_j < 2 D_w W = O(B^{33})$, $\tilde{w}_a = O(D_w W Z) = O(B^{48})$, $2^s = O(Z^4 W) = O(B^{63})$, and the numerator/denominator of $A_0$ and $\theta = (u + 2^{-s}) A$ have bit-length $O(\log B)$ for fixed $q$, with $M$ found in $O(\log B)$ integer binary-search steps. Exact and deterministic polynomial-time.
2. **Nit 2 (`PROOF.md` L15, L17, L101, L118 — Explicit $n \ge 1$ and unconditional $A_0 > 0$): RESOLVED.**
   - L15–17 explicitly stipulate $n \ge 1$ and derive $B \ge 1$, $\sigma \ge 2$ (tight at $e = (1, 1)$; for $n = 1$, $e_1 = 2B \ge 2 \implies \sigma \ge 4$), $L \ge 5$, and $W \ge 7 \ge 5$, justifying both $K = \sigma W^2/4 < W^3/8$ (`L99`) and $3W + 1/2 < 4W - 1/2$ (`L118`).
   - L101 proves $A_0 > 0$ unconditionally for **both** YES and NO instances via $F(\pi)/Z^\beta > W$, $R(\pi) \le \sum_{j \in J} p_j^2 W^2 \le W^4$ ($\implies c_\beta R(\pi)/Z^3 \le W^4/(16 Z^3) < 1/4$), and $|E(\pi)| \le c_\beta/(4 Z^3) < 1/4$, yielding $A_0 > W - 1/2 > 0$. Every inequality holds strictly.
3. **Nit 3 (`PROOF.md` L7, L127–129 & `TARGET.md` — Strict concave scope & removal of unverified $\beta < 0$ Remark): RESOLVED.**
   - Removed the unproved/unverified maximization sketch for $\beta < 0$ and $\beta > 1$ from both the opening scope note (`L7`) and the end of [PROOF.md](PROOF.md) (`L127–129`), replacing it with a concise *Remaining Open Problems (Not Claimed Here)* note. Zero regressions in the proof body (`§§1–3` verified line-by-line against the parent audit).

---

## 3. Verifier & Hygiene Receipts

- **Verifier diff (`verify.py`):** Identical to the Pass-1 audited verifier except for the updated docstring path and the added `import signal; signal.alarm(30)` timeout guard.
- **Execution (`PYTHONHASHSEED=1,2,3 .venv/bin/python -u -B -W error targets/bansal-1304.6188-power-cost-concave/verify.py`):**
  - Exit code: `RC=0` across all 3 seeds, deterministic, zero warnings, no `__pycache__` created.
  - Raw markers (identical on all 3 seeds):
    - `TEST 1 (moments, Z^-3 coeff identity, uniform gap): PASS`
    - `TEST 3 (exact Taylor remainder & aux lower bound): PASS`
    - `TEST 2 (full interval-certified reduction across 12 (beta,e) cases): PASS (bal=40, unbal=252, aux_viol=50)`
    - `AST_BAD: []`
    - `ALL TESTS PASSED`
- **Markdown hygiene:**
  - [PROOF.md](PROOF.md): `0` local-filesystem URIs, `0` internal IDs/tags, balanced LaTeX (`$$ = 50`, `$ = 486`), `0` broken relative links.
  - [TARGET.md](TARGET.md): `0` local-filesystem URIs, balanced LaTeX (`$$ = 0`, `$ = 52`), `0` broken relative links.
  - Copied novelty receipts in `notes/`: byte-preserved with `0` local-filesystem URIs and `0` broken links.

---

## 4. Verdict

**`PASS`** — `bansal-1304.6188-power-cost-concave` is mathematically complete, genuinely novel, accurately scoped to the concave rational regime $\beta \in (0, 1) \cap \mathbb{Q}$ (cleanly separated from open convex minimization $\beta > 1$), and certified by exact zero-float interval arithmetic.
