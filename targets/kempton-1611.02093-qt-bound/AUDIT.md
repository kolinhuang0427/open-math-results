# Blind Adversarial Audit — `targets/kempton-1611.02093-qt-bound`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Mark Kempton, Gabor Lippner & Shing-Tung Yau `arXiv:1611.02093v2/quantum_path_final.tex` L75–130 & L350–415)
- **Timestamp (UTC):** `2026-12-12T03:45:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1611.02093v2/quantum_path_final.tex` L350–403):**
   - Verbatim match to the $P_3$ derivation ($q \cdot t \ge 2\pi$ unless $q = 0$) and the open question at L401–403 (*"in other words, $q$ and $t$ cannot be small at the same time. Small values of the potential require long waiting times before tunneling first occurs. It is an interesting open question if this is a phenomenon for general graphs with potential for which tunneling occurs"*).
   - Settles both the quantitative interpretation (`q·t >= c` is false; `inf_{q>0} q·t = 0` on $K_4 - e$) and the qualitative interpretation (`Q -> 0 => t -> infinity` holds universally for every graph lacking unperturbed PST).

2. **Proof Audit (`PROOF.md` Theorems 1–3):**
   - **Theorem 1 ($\inf_{q>0} q \cdot t = 0$ on $D = K_4 - e$):** 100% airtight. Checked orthonormal basis $\{f_1, f_2, f_3, f_4\}$, $2 \times 2$ block $M(q) = \bigl(\begin{smallmatrix} 0 & 2 \\ 2 & 1 - q \end{smallmatrix}\bigr)$, strict triangle-inequality equivalence $|U(t)_{u,v}| = 1 \iff e^{it\lambda_+} = e^{it\lambda_-} = -1 \iff$ equations (1)–(2) with opposite-parity $k > |\ell|$, irrationality of $\sqrt{17}$ ruling out $q = 0$ PST, Pell sequence $k_m + \ell_m\sqrt{17} = (33 + 8\sqrt{17})^m$ (norm $1$, $\gcd = 1$, opposite parity $\implies$ exact minimum PST time $t_m = \frac{\pi}{2}\sqrt{16\ell_m^2 + 1}$ with $q_m t_m < \frac{\pi}{16\ell_m} \to 0$), and endpoint/traceless gauges via $(4 + \sqrt{17})^{2m - 1}$ (norm $-1$, $q_m' t_m' < \frac{\pi}{8\ell_m'} \to 0$).
   - **Theorem 2 (Sharp $q \cdot t^2 > \pi^2/8$ on $K_4 - e$):** 100% airtight. Clean two-case split ($q \ge 1$ vs. $0 < q < 1$ using $k^2 - 17\ell^2 \in \mathbb{Z}_{>0} \implies k^2 - 17\ell^2 \ge 1$) and asymptotic sharpness $q_m t_m^2 \to \pi^2/8$.
   - **Theorem 3 (Qualitative waiting-time property for general graphs):** 100% airtight 3-line compactness proof via continuity of the matrix exponential and $(e^0)_{u,v} = \delta_{u,v} = 0$ for $u \ne v$.

3. **Verification (`verify.py`):**
   - Pure Python stdlib (`int`, `math.gcd`, 80-digit `Decimal`, zero IEEE-754 floats). Executed `.venv/bin/python -B -W error -u targets/kempton-1611.02093-qt-bound/verify.py`: exits `0`, prints `PASS` (symbolic basis action & gauge identity, full $4 \times 4$ state transfer to $< 10^{-60}$ for $m = 1..5$ in both center and endpoint gauges + $q = 1, t = \pi/2$, minimality checks, and Theorem 2 over all 2,364 valid $(k, \ell)$ pairs with $k < 200$).

## What Is NOT Established

Does not classify the optimal exponent $\beta(G)$ in $\|Q\|_\infty \cdot t^\beta \ge c$ for general graphs $G$ beyond $P_3$ ($\beta = 1$) and $K_4 - e$ ($\beta = 2$).

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
