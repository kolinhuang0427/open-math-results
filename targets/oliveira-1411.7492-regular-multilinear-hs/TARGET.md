---
source: "Rafael Oliveira, Amir Shpilka, and Ben Lee Volk, 'Subexponential Size Hitting Sets for Bounded Depth Multilinear Formulas', arXiv:1411.7492v1 (Section 8, lines 1748–1752) / CCC 2015 / Comput. Complex. 25(2):455–505 (2016)"
status: reported
owner: attack-271
updated: 2026-12-09T20:52:30Z
identifiers:
  - "arXiv:1411.7492"
  - "ECCC:TR14-157"
  - "DOI:10.1007/s00037-016-0131-1"
---

# Hitting Sets for Depth-$d$ Regular and Arbitrary Multilinear Formulas (`oliveira-1411.7492-regular-multilinear-hs`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1411.7492/multilinear-pit-11262014.tex`, Section 8 (*Conclusion and Open Questions*, lines 1748–1752):

> Currently, the size of the hitting set that we get for depth-$d$ regular multilinear formulas is roughly $\exp(n^{1-1/\exp(d)})$. Can the bound be improved to $\exp(n^{1-\Omega(1/d)})$ ? In our proof the reason for this exponential loss is that we reduce the regular formula to a $\Sigma\Pi\Sigma\Pi^{(M)}$ formula of size $S$ and we need $M$ and $S$ to satisfy (because of Theorem~\ref{thm:hitting-set-depth-$4$-general}) $(\log M)^3\cdot \log S = o(n)$. ...
>
> Finally, another natural question is to extend our argument from depth-$d$ regular multilinear formulas to arbitrary depth-$d$ multilinear formula.

## Origin Year & P-vs-NP Connection

- **Origin year:** **2014** (`arXiv:1411.7492v1`, 27 Nov 2014 / ECCC TR14-157; CCC 2015 / *Comput. Complex.* 2016).
- **Connection to P vs NP / VP vs VNP:** By the Kabanets–Impagliazzo / Heintz–Schnorr / Agrawal black-box PIT-to-lower-bound duality, constructing explicit $\exp(n^{1-\Omega(1/d)})$ hitting sets for depth-$d$ regular (or general) multilinear formulas of size $\exp(n^{\Omega(1/d)})$ yields matching explicit lower bounds (matching Raz–Yehudayoff 2009's $\exp(n^{\Omega(1/d)})$ lower bound via constructive hitting sets) and advances deterministic derandomization toward constant-depth arithmetic formulas and $\mathsf{VP} \neq \mathsf{VNP}$.

## Gate 1 Novelty Receipt

- **Checked at:** `2026-11-29T11:11:00Z`
- **Local / registry checks:**
  - `targets/`: unclaimed prior to `mkdir targets/oliveira-1411.7492-regular-multilinear-hs`.
  - `tools/novelty_grep.py "1411.7492" "multilinear formulas" "Oliveira"`: 0 hits on `1411.7492` or depth-$d$ multilinear formula hitting sets across `watch/snapshots/**`.
  - `tools/isitsolved_watch.py query "1411.7492"` and `query "multilinear formulas"`: 0 hits on `1411.7492` or bounded-depth multilinear formula hitting sets.
- **Intervening literature (2014–2026):**
  - *Computational Complexity* 25(2) (2016) published the journal version unchanged on these bounds. Limaye–Srinivasan–Tavenas (FOCS 2021) proved superpolynomial *lower bounds* for constant-depth general formulas, and later PIT works addressed constant top fan-in / low-distance set-multilinear / ROABP orbit models; **neither $\exp(n^{1-\Omega(1/d)})$ hitting sets for regular depth-$d$ multilinear formulas nor subexponential hitting sets for arbitrary depth-$d$ ($d \ge 5$) multilinear formulas have been achieved** through Nov 2026.

## Gate 2 Novelty Receipt

- See `notes/novelty-gate2.md` (`watch-k`, `2026-12-09T19:26:23Z`, **`PASS — NOVEL / OPEN`**, `0` collisions across `openai/math`, `1337isnot1337`, `anthropics/formal-math`, `hexagonmath.org`, `isitsolved.com`, `lefttosolve.com`, `ECCC 2026`, `OpenCitations`, `viXra`, and web).

## Candidate Resolution (`PROOF.md` & `verify.py`)

- **Owner:** `attack-271` | **Status:** `reported` (`2026-12-09T20:52:30Z`)
- **What is settled verbatim:**
  1. **Open Question 1 (`arXiv:1411.7492v1` §8, L1750–1751) — RESOLVED UNCONDITIONALLY (Theorem 1 & Corollary 1):** Combining our **Total-Colliding-Variables Hash Lemma** (Lemma 1, reducing depth-4 ROABP width from $M\cdot 2^{k^2\log n}$ to $M\cdot 2^{k\log_2 n}$ and upgrading OSV14 Theorem 5.4 from $(\log M)^3\log S = o(n)$ to $(\log M)(\log S) \le n/1000$ in Theorem 2) with **exact prefix-product retention** ($\prod_{i=t+2}^\Delta p_i \le \frac{n}{\pi_t p_{t+1}}$) and integer prefix-product union ($\pi \in [1, \lfloor n^B \rfloor]$) produces exact cancellation $\pi_t \cdot \pi_t^{-1} = 1$ in $(\log M)(\log |\Phi|)$, yielding explicit hitting sets of size $2^{O(n^{1-\eta}\log^{8/3} n)} = \exp(\tilde{O}(n^{1-\Omega(1/d)}))$ for all regular depth-$d$ multilinear formulas ($d = 2\Delta + 1$ or $2\Delta$) of subexponential size $2^{n^\delta}$ whenever $(\Delta+1)\delta + (3\Delta + 3/2)\eta \le 1/2$ (e.g., $\delta = \frac{1}{4(\Delta+1)}, \eta = \frac{1}{12\Delta+6}$; poly-size $\delta = 0, \eta = \frac{1}{6\Delta+3}$), over any field of characteristic $0$ or size $|\mathbb{F}| \ge 2^{O(n^{1/2}\log n)}$ (or extension field). Via Heintz–Schnorr / Agrawal (OSV14 Theorem 7.1), this also settles OSV14 §8 L1748 for depth-4 ($\exp(\tilde{\Omega}(n^{1/2}))$, Corollary 2) and regular depth-$d$ ($\exp(\tilde{\Omega}(n^{1/(2\Delta+2)})) = \exp(\tilde{\Omega}(n^{1/(2\lfloor d/2\rfloor + 2)}))$, i.e., $n^{1/(d+1)}$ for odd $d$ and $n^{1/(d+2)}$ for even $d$, Corollary 1), matching Raz–Yehudayoff (2009) up to the constant factor in $\Omega(1/d)$.
  2. **Open Question 2 (`arXiv:1411.7492v1` §8, L1752) — RESOLVED FOR POLY/QUASI-POLY SIZE OVER ARBITRARY FIELDS (Theorem 3):** Combining Forbes (CCC 2024, Theorem 10) with characteristic-free linear-hybrid root extraction ($H_{i-1} = Ax_i + B$, valid because multilinearity forces $r = 1 < p$ for every prime $p$), Strassen's truncated geometric series, and Vandermonde Lagrange homogenization gives explicit hitting sets of size $2^{O(n^\varepsilon)}$ (for every $\varepsilon > 0$) for arbitrary (non-regular) constant-depth algebraic circuits (and formulas) of size $n^{o((\log n)^{\beta_\Delta})}$ computing multilinear polynomials over every field of arbitrary characteristic.
  3. **Sharpness Barrier (Proposition 4):** Centroid decomposition with $D = \lceil n^{1-\eta} \rceil$ ($\eta = 1/2$, $s = 2^{n^\gamma}$ for any $0 < \gamma < \frac{1-a}{2(1+a)}$) proves that improving Theorem 2's $(\log M)(\log S) = o(n)$ to $(\log M)^a (\log S) = o(n)$ for any constant $a < 1$ would imply explicit subexponential hitting sets and $\exp(n^{\Omega(1)})$ lower bounds for unbounded-depth multilinear formulas.
- **What remains open:** Explicit subexponential hitting sets for *arbitrary (non-regular)* depth-$d$ ($d \ge 5$) multilinear formulas of *subexponential size* $2^{n^{\delta_d}}$.
- **Verification command:** `.venv/bin/python -B -W error -u targets/oliveira-1411.7492-regular-multilinear-hs/verify.py` (pure stdlib, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`).
