---
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-26T18:03:14Z
source: "Ashley Montanaro, Almost all decision trees do not allow significant quantum speed-up, Chicago Journal of Theoretical Computer Science 2012, Article 8, pp. 1-7 (published 2012-10-31; 7 PDF pp., 170,548 B), §3 Conclusions, p. 6"
doi: "10.4086/cjtcs.2012.008"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2012/8/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2012/8/cj12-08.pdf"
vor_pdf_sha256: "7b23fe05f4171b208f20a6700f17acf48f2c200cc0eb9cf7f3c5b4e265cb7ce3"
license: "CC BY 3.0 (Creative Commons Attribution License, PDF p. 1)"
identifiers: ["doi:10.4086/cjtcs.2012.008", "arxiv:1209.4781", "zbl:1286.68160"]
---

# montanaro-cjtcs2012.008-dt-half-depth

## Problem Statement (Verbatim)

Source: Ashley Montanaro, *Almost all decision trees do not allow significant quantum speed-up*, *Chicago Journal of Theoretical Computer Science* **2012**, Article 8, pp. 1–7 (`doi:10.4086/cjtcs.2012.008`, `arXiv:1209.4781v1`, `zbl:1286.68160`, published `2012-10-31`; `7` PDF pp., `170,548` B; `CC BY 3.0`, 14.2 years old), §3 (*Conclusions*), p. 6:

> *"It is known that, for all boolean functions $f : \{0,1\}^n \to \{0,1\}$, $Q_2(f) \le n/2 + O(\sqrt{n})$ [5]. Could it be the case that all decision trees of depth $d$ can be computed with bounded error using $d/2 + O(\sqrt{d})$ quantum queries?"*

Here $Q_2(f)$ denotes bounded-error quantum query complexity (error at most $1/3$), and `[5]` is van Dam (FOCS 1998, *Quantum oracle interrogation*). Notice that for a general depth-$d$ decision tree, the number of input variables can be as large as $2^d - 1$ (exponential in $d$), so van Dam's $n/2 + O(\sqrt{n})$ interrogation bound does not apply directly; conversely, the polynomial method cannot prove $Q_2(f) > d/2$ because $\deg(f) \le d$ for every depth-$d$ decision tree.

## Result Summary

**Answer: YES.** Full proof in [PROOF.md](PROOF.md).

1. **Exact $t$-query adaptive path recovery (Theorem 1):** Let $T$ be any decision tree of depth $d \ge 1$ on $n \ge 1$ Boolean variables (Boolean or arbitrary finite output set $\Sigma$, redundant or non-redundant), padded to a complete binary tree $T'$ of depth $d$ with internal vertices $V = \bigsqcup_{m=0}^{d-1} \{0,1\}^m$. On the $2^d$-dimensional real Hilbert space $\mathcal{H} = \mathrm{span}(\{|\perp\rangle\} \cup \{|u\rangle : u \in V\})$, the tree phase oracle $O_x^{\mathrm{tree}}|\perp\rangle = |\perp\rangle$, $O_x^{\mathrm{tree}}|u\rangle = (-1)^{x_{i(u)}}|u\rangle$ is implemented using exactly $1$ query to the standard oracle $O_x|i,b\rangle = |i, b \oplus x_i\rangle$ (restoring the ancilla $|1,+\rangle$ unentangled). For every $t \in \{0, 1, \dots, d\}$, starting from $|\perp\rangle$, interleaving $t$ explicit input-independent real orthogonal operators $U_0, \dots, U_{t-1} \in O(2^d)$ (constructed from the orthonormal tree Haar wavelet basis $\mathcal{B}_{\mathrm{Haar}}$ and hockey-stick binomial weights) with $t$ calls to $O_x^{\mathrm{tree}}$, and measuring in the orthonormal path basis $\{|\Phi_p\rangle : p \in \{0,1\}^d\}$ recovers the entire active root-to-leaf path $p(x) \in \{0,1\}^d$ with exact probability
   $$2^{-d} \sum_{s=0}^{t} \binom{d}{s}$$
   on every input $x \in \{0,1\}^n$. This matches van Dam's (1998) optimal non-adaptive interrogation probability for $d$ independent bits and is strictly optimal for path recovery on the complete tree of distinct variables (by Fourier-degree Cauchy–Schwarz).
2. **Bounded-error query complexity (Corollary 1):** By Cantelli's one-sided inequality applied to $\mathrm{Bin}(d, 1/2)$, for every $\varepsilon \in (0, 1/2)$ and every depth-$d$ decision tree $f : \{0,1\}^n \to \Sigma$ ($d \ge 0$),
   $$Q_\varepsilon(f) \le \min\!\left(d,\ \left\lceil \frac{d}{2} + \frac{1}{2}\sqrt{\frac{d(1 - \varepsilon)}{\varepsilon}} \right\rceil\right).$$
   Setting $\varepsilon = 1/3$ yields $Q_2(f) \le \min\!\bigl(d, \lceil d/2 + \sqrt{d/2} \rceil\bigr) = d/2 + O(\sqrt{d})$.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/montanaro-cjtcs2012.008-dt-half-depth/verify.py
```

Stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=5737
HAAR_ORTH_OK d=1 dim=2
HAAR_ORTH_OK d=2 dim=4
HAAR_ORTH_OK d=3 dim=8
HAAR_ORTH_OK d=4 dim=16
HAAR_ORTH_OK d=5 dim=32
HOCKEY_STICK_AND_ACTIVE_SETS_OK max_d=8
PATH_BASIS_OK d=1 dim=2
PATH_BASIS_OK d=2 dim=4
PATH_BASIS_OK d=3 dim=8
PATH_BASIS_OK d=4 dim=16
PATH_BASIS_OK d=5 dim=32
THM1_EXHAUSTIVE_OK d=1 inputs=2 t=0..1
THM1_EXHAUSTIVE_OK d=2 inputs=8 t=0..2
THM1_EXHAUSTIVE_OK d=3 inputs=128 t=0..3
THM1_STRUCTURED_OK d=4 cases=7 t=0..4
THM1_STRUCTURED_OK d=5 cases=7 t=0..5
THM1_STRUCTURED_OK d=6 cases=7 t=0..6
COROLLARY1_CANTELLI_OK max_d=60
FOURIER_OPT_CERT_OK max_d=4 pairs=14
P2_BOOLEAN_MUX_OK inputs=8 bias_sq=1/2
FACT21_OK N4=677
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This resolves Montanaro's (2012, §3, p. 6) question in the affirmative for query complexity $Q_2(f)$ (and $Q_\varepsilon(f)$ for all $\varepsilon \in (0, 1/2)$) of arbitrary depth-$d$ decision trees, and establishes strict optimality of $2^{-d} \sum_{s=0}^t \binom{d}{s}$ for full path recovery.
- No claim is made about the gate/time complexity or circuit depth of implementing $U_0, \dots, U_{t-1}$ and the measurement basis $\{|\Phi_p\rangle\}$, about tightening the additive $O(\sqrt{d})$ term for Boolean outputs (versus full path recovery), or about improving Montanaro's $\Omega(d)$ random-tree lower bound.
- This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
