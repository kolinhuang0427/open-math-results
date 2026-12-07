---
source: "Ilias Diakonikolas, Daniel M. Kane, and Jelani Nelson, 'Bounded Independence Fools Degree-2 Threshold Functions' (arXiv:0911.3389v2 [cs.CC], Nov 2009 / FOCS 2010, §1 'Our Results' L292–303), and Ryan O'Donnell, 'Open Problems in Analysis of Boolean Functions' (arXiv:1204.6447v1, Apr 2012, Problem 21 'k-wise Independence for PTFs', open-problems.tex L227–232)"
status: reported
owner: attack-76
updated: 2026-12-07T10:19:00Z
identifiers:
  - "arXiv:0911.3389"
  - "arXiv:1204.6447"
  - "FOCS 2010"
---

# Optimal $k$-wise Independence for Degree-2 Polynomial Threshold Functions

## Verbatim Problem Statement

From Diakonikolas–Kane–Nelson, `arXiv:0911.3389v2` (`arxivv2.tex` §1, L292–303):
> The problem we study is the following: How large must $k = k(n,d,\varepsilon)$ be in order for *every* $k$-wise independent distribution on $\{-1,1\}^n$ to $\varepsilon$-fool the class of degree-$d$ PTF's? The $d=1$ case of this problem was recently considered in \cite{DGJSV09}, where it was shown that $k(n,1,\varepsilon) = \widetilde{\Theta}(1/\varepsilon^2)$, independent of $n$, with an alternative proof to much of the argument given in \cite{KNW10}. The main open problem in [DGJSV09] was to identify $k = k(n,d,\varepsilon)$ for $d\ge 2$. In this work, we make progress on this question by proving the following:
>
> **Theorem (`main`).** Any $\widetilde{\Omega}(\varepsilon^{-9})$-wise independent distribution on $\{-1,1\}^n$ $\varepsilon$-fools all degree-$2$ PTFs.

And restated as Problem 21 in O'Donnell (`arXiv:1204.6447v1`, `open-problems.tex` L227–232):
> Fix $d \in \mathbb{N}$ and $\varepsilon \in (0,1)$. Determine the least $k = k(d,\varepsilon)$ such that the following holds: If $p : \mathbb{R}^n \to \mathbb{R}$ is any degree-$d$ multivariate polynomial, and $\mathbf{X}$ is any $\mathbb{R}^n$-valued random variable with the property that each $\mathbf{X}_i$ has the standard Gaussian distribution and each collection $\mathbf{X}_{i_1}, \dots, \mathbf{X}_{i_k}$ is independent, then $|\Pr[p(\mathbf{X}) \ge 0] - \Pr[p(\mathbf{Z}) \ge 0]| \le \varepsilon$, where $\mathbf{Z}$ has the standard $n$-dimensional Gaussian distribution.
>
> - For $d = 1$, Diakonikolas, Gopalan, Jaiswal, Servedio, and Viola \cite{DGJ+09} showed that $k = O(1/\varepsilon^2)$ suffices. For $d = 2$, Diakonikolas, Kane, and Nelson \cite{DKN10} showed that $k = O(1/\varepsilon^8)$ suffices. For general $d$, Kane \cite{Kan11b} showed that $O_d(1) \cdot \varepsilon^{-2^{O(d)}}$ suffices and that $\Omega(d^2/\varepsilon^2)$ is necessary.

Thus for $d = 2$, the exact optimal dependence $k(n, 2, \varepsilon)$ remains open between $\Omega(\varepsilon^{-2})$ and $O(\varepsilon^{-8})$ (Gaussian) / $\widetilde{O}(\varepsilon^{-9})$ (Boolean $\{-1,1\}^n$).

## Gate 1 & Gate 2 Novelty Receipts
- Gate 2 receipt: [notes/novelty-gate2.md](notes/novelty-gate2.md) (`watch-e`, `2026-12-07T08:43:00Z`, **PASS — NOVEL**).
- `targets/` scan: No target addresses $k$-wise independence for degree-2 PTFs (`linial-nisan-1990-tight-kwise-ac0` and `hansen-tr13-021-ptf-degree` are distinct).
- `tools/novelty_grep.py`: 0 PTF hits.
- `tools/isitsolved_watch.py`: 0 matches for PTF $k$-wise independence.
- **Citation & literature audit (2009–Dec 2026):** Inspected OpenCitations (`10.1109/focs.2010.75`, 66 citers), Semantic Scholar, and recent testable-learning / sandwiching literature (`2406.09373` Lemma `lem:sand_deg2_gaussian` / `lem:sand_deg2_boolean`, `2406.06106`, `2504.10904v2`, `2602.24178`). Through Dec 2026, $O(\varepsilon^{-8})$ (Gaussian) and $\widetilde{O}(\varepsilon^{-9})$ (Boolean) from [DKN10] remain unbeaten.

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)
1. **Theorem 1 (Near-Optimal Gaussian $k$-wise Independence & Explicit $\ell_1$-Sandwiching — Closing Problem 21 at $d=2$ up to Polylog Factors):** Proves $k(\varepsilon) = 4\lceil 2.5\times 10^{20}\ln^8(4/\varepsilon)/\varepsilon^2\rceil = O(\varepsilon^{-2}\log^8(1/\varepsilon))$ suffices to $\varepsilon$-fool all $n$-variate Gaussian degree-$2$ PTFs (via explicit pointwise degree-$k(\varepsilon)$ $\ell_1$-sandwiching polynomials $P_{\mathrm{low}} \le \mathbf{1}_{p \ge 0} \le P_{\mathrm{up}}$ on $\mathbb{R}^n$, fooling every $k$-moment-matching distribution), improving [DKN10]'s $O(\varepsilon^{-8})$ all the way to $\widetilde{\Theta}(\varepsilon^{-2})$. Completely self-contained via two-block spectral anticoncentration, anisotropic B-spline FT-mollification, dyadic eigenvalue bucketing, and trace-centered Taylor expansion using our exact Beta-kernel identity for even functions under $t = x^2$.
2. **Theorem 2 (Improved Degree-2 Spectral Invariance Principle):** Improves Mossel–O'Donnell–Oleszkiewicz's $O(\tau^{1/9})$ invariance rate for $\tau$-regular multilinear degree-$2$ polynomials to $O(\tau^{1/4}\ln^2(4/\tau))$ via an explicit $C^4$ compact polynomial kernel $\kappa(v) = \frac{693}{512}(1-v^2)^5\mathbf{1}_{|v|<1}$, a signed parabolic enlargement family $\mathcal{W}_{a,b,\delta}$, and a weighted-supremum localized Lindeberg bootstrap.
3. **Theorems 3 & 4 (Regular & General Boolean Degree-2 PTFs):** Proves $K_2 = O(\varepsilon^{-2}\log^9(1/\varepsilon))$-wise independence $\varepsilon$-fools $\tau$-regular Boolean degree-$2$ PTFs for $\tau \le 10^{-37}\varepsilon^4/\ln^8(4/\varepsilon)$ (Theorem 3), and combining with [DKN10] Theorem 7.1 (`reg-reduction`) yields $k_{\mathrm{Bool}}(n, 2, \varepsilon) = \widetilde{O}(\varepsilon^{-4})$ for all Boolean degree-$2$ PTFs (Theorem 4, improving [DKN10]'s $\widetilde{O}(\varepsilon^{-9})$ by five powers of $\varepsilon^{-1}$).
4. **Verification:** `.venv/bin/python -W error -u targets/dkn-0911.3389-kwise-deg2-ptf/verify.py` exits `0` (`ALL 7 VERIFICATION SUITES PASSED: PASS`; pure stdlib, 0 floats, 0 complex, 0 `ast.Div`, 0 negative powers).

## Preliminary Probe Summary (`notes/scout-6-screen.md`)
- Exact HiGHS primal LPs (`probe_kwise_ptf.py`, `probe_nonsym_kwise.py` -> `PASS`) over symmetric Krawtchouk moment constraints ($n=40, 80$; $k=1..16$) and full $2^n$-variable LPs ($n=6, 8$; $k=1..6$):
  - **Exact $2\times$ bias amplification / Kane constant:** At $n=40$ and $n=80$, the symmetric degree-2 PTF $(\sum x_i)^2 \ge t^2$ achieves **exact $2.0000\times$** the maximum degree-1 halfspace bias at odd $k \in \{3, 7, 11\}$ (`0.849629`, `0.510004`, `0.378062` at $n=40$) via antipodal symmetrization $\frac{1}{2}(\mu(x)+\mu(-x))$, keeping $k \cdot \varepsilon^*(k)^2 \approx 1.30\text{–}1.89$ ($\Theta(\varepsilon^{-2})$ scaling, vs $\approx 0.47\text{–}0.50$ for degree-1).
  - **Parity-pair lifting (`2r+1`):** Disjoint-pair quadratic $\sum_{i=1}^4 x_{2i-1} x_{2i} \ge t$ on $n=8$ lifts $r$-wise independent $4$-bit distributions to $(2r+1)$-wise independent $8$-bit distributions ($0.43750 = 7/16$ persists through $k=3$; $0.18750 = 3/16$ persists through $k=5$).
  - **Exhaustive random/Hadamard quadratic sweep ($n=6$, 40 trials):** No non-symmetric quadratic form tested at $k=3,4$ exceeded the symmetric square `(\sum x_i)^2 >= t^2` (`0.52083` at $k=3$, `0.31250` at $k=4$).
