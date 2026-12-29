---
slug: "neininger-ruschendorf-dmtcs369-branching-lyapunov"
title: "Branching-Recursion Generalization of Lyapunov Exponents for the Multivariate Contraction Method"
source: "Ralph Neininger and Ludger Rüschendorf, 'A Survey of Multivariate Aspects of the Contraction Method', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 8 (2006), pp. 31–56 (received Jan 19, 2006, accepted Feb 1, 2006; 0 errata), Section 4, Problem 4.8, p. 53"
doi: "10.46298/dmtcs.369"
identifiers: ["doi:10.46298/dmtcs.369", "hal:hal-00961114", "dmtcs:369"]
vor_url: "https://dmtcs.episciences.org/articles/369"
vor_pdf_url: "https://dmtcs.episciences.org/articles/369/download"
vor_pdf_sha256: "5d996b8b8543089330b253b00a428791d9f81283671afb25c2a9a3c4e6e3ae1c"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T22:12:55Z
outcome: proved
owner: scout-3
updated: "2026-12-29T22:12:55Z"
---

# Branching-Recursion Generalization of Lyapunov Exponents for the Multivariate Contraction Method

> **Disclaimer (updated `2026-12-29T22:12:55Z`):** **Problem 4.8 RESOLVED (#402, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Not externally peer reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Ralph Neininger and Ludger Rüschendorf, *"A Survey of Multivariate Aspects of the Contraction Method"*, *DMTCS* Vol. **8** (2006), pp. 31–56 (`received Jan 19, 2006, accepted Feb 1, 2006`, **20.9 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/articles/369`](https://dmtcs.episciences.org/articles/369) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/articles/369/download`](https://dmtcs.episciences.org/articles/369/download) (`256,042` bytes, `26` pages matching `pp. 31–56`, SHA-256 `5d996b8b8543089330b253b00a428791d9f81283671afb25c2a9a3c4e6e3ae1c`).
- **HAL record:** `hal-00961114`.

## Open Problem Statement (Verbatim, Section 4, Problem 4.8, p. 53)

> *"Problem 4.8 Does $\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1$ imply $\gamma(A'_1) < 0$? Find a generalization $\gamma(A_1, \dots, A_K)$ for the Lyapunov exponent $\gamma(A_1)$ such that an analogue of Theorem 4.4 can be given with (38) replaced by a condition on $\gamma(A^*_1, \dots, A^*_K)$."*

*(Context, pp. 47 & 50: Theorem 4.4 gives $\ell_2(X_n, X) \to 0$ for the scaled branching recursion $Y_n \stackrel{D}{=} \sum_{r=1}^K A_r Y_{n-1}^{(r)} + b$ under condition `(38)`: $\left\|\sum_{r=1}^K \mathbb{E}[(A^*_r)^t A^*_r]\right\|_{\mathrm{op}} < 1$, whereas for $K = 1$ the top Lyapunov exponent $\gamma(A) = \inf_{n \in \mathbb{N}} \frac{1}{n} \mathbb{E} \ln \|A'_1 \cdots A'_n\|$ governs almost-sure convergence in Theorem 4.7.)*

## Screening Findings & Proof Lead

- **Dedup & novelty check:** `0` hits for `dmtcs.369` / `hal-00961114` / `Neininger` / `Rüschendorf` across existing entries, `RESULTS.md`, and `0` relevant hits in `903` local snapshot files (`3` unrelated `"contraction method"` hits). Web search found no reported resolution of Part 2.
- **Note on Part 1:** The first sentence follows directly from submultiplicativity and Jensen's inequality: letting $\rho := \|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1$, for every unit vector $v \in \mathbb{R}^d$ induction on $n$ gives $\mathbb{E}[\|A'_1 \cdots A'_n v\|^2] \le \rho^n$, hence $\mathbb{E}[\|A'_1 \cdots A'_n\|_{\mathrm{op}}^2] \le d \rho^n$ and $\gamma(A'_1) \le \frac{1}{2n} \ln(d \rho^n) \to \frac{1}{2} \ln \rho < 0$.
- **2-line verdict:** **Part 2** (generalizing the top Lyapunov exponent to branching tuples $(A_1, \dots, A_K)$, $K \ge 2$, to replace `(38)` in Theorem 4.4) is a crisp 20.9-year-old probability / analysis-of-algorithms characterization problem (naturally tied to Mandelbrot-cascade / branching-random-walk big-jump and spectral-potential exponents).

## Result Summary (`reported` `2026-12-29T22:12:55Z` as `#402`, `written proof, internally audited`)

Complete resolution of **Problem 4.8** (*DMTCS* **8**, 2006, §4, p. 53) in [`PROOF.md`](PROOF.md) (exact copy of upgraded `notes/scout-3-proof.md`, kept verbatim after R2 audit; promoted [`verify.py`](verify.py) exit `0`; original screening baseline archived at `notes/screening-verify-scout-4.py` `7e28e26c…`; cross-model blind `audit-2` R1 HOLD `B1`+`N1` repaired and **R2 PASS** with `0` blocking / 1 tiny cosmetic nit `N1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):
- **Theorem 1 (Part 1: YES):** $\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} = \rho < 1 \implies \gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$.
- **Proposition 2 & Theorem 3 (Part 2 — sharp $\ell_2$-contraction):** Branching $L^2$-Lyapunov exponent $\gamma_2(A_1, \dots, A_K) = \frac{1}{2}\ln\rho(\mathcal{L})$ (adjoint of Eq. (43) matrix $P$), Neumann Lyapunov matrix $M = \sum_{k=0}^\infty \mathcal{L}^k(I_d)$, $\ell_{2,M}$-contraction, sharp iff $\gamma_2 < 0$. *(Classical pre-2006 MJLS background: Costa–Fragoso–Marques 2005.)*
- **Proposition 4 (upgraded $\gamma(A_1^*) = -\infty$ impossibility):** $K = d = 1$, $\mathbb{P}(A=0) = \mathbb{P}(A=2) = 1/2$, $b \equiv 1$, $Y_0 = \pm 1$ uniform yields $\gamma(A_1^*) = -\infty$, $\operatorname{Var}(Y_{24}) = 67{,}108{,}237$, $X_n \xrightarrow{L_1} 0$ while $\ell_2^2(X_n, 0) = 1 \not\to 0$, ruling out *every* non-vacuous condition on $\gamma(A_1^*)$ alone for $\ell_2$-convergence.
- **Theorem 5 (Part 2 — full pathwise branching analogue):** $\gamma_{\mathrm{mix}} = \min\{\gamma_*, \gamma_2\}$ with $\gamma_* = \inf_{s \in (0,1], n \ge 1}\frac{1}{sn}\ln\mathbb{E}\sum_{|w|=n}\|B_w\|_{\mathrm{op}}^s$ reduces identically to Furstenberg–Kesten $\gamma(A_1)$ at $K = 1$, strictly weakens `(38)`, and yields unique fixed point + $d_s(X_n, X) \to 0$ + $X_n \xrightarrow{\mathcal{D}} X$ (with 3 exact separation witnesses).

## Verification

Promoted zero-float stdlib verifier: `.venv/bin/python -B -W error -u targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/verify.py` (exit `0`, exact copy of upgraded `notes/scout-3-verify.py`, pure stdlib `['ast', 'fractions', 'sys']`, `421` lines, `4,130` AST nodes, `fconsts=0, tdivs=0`):

```text
AST_SELF_AUDIT=PASS nodes=4130 PART1_RHO=25/32 NIL_M=(Fraction(1, 1), Fraction(5, 1)) DET_L2I=5/16 DET_M=(Fraction(18, 11), Fraction(56, 11)) RAND_LI_OP_GT1=1 RAND_DELTA=6854801087/25314237600 PROP4_Z_V24=67108237 PROP4_GEOM_SQ=16/65 THM5_R1_G1_SQ=81/50 THM5_SHALF=7/8 THM5_BDY_SQ=225/284 ALL_CHECKS_PASSED
```

## Verification (Historical Screening Baseline — `notes/screening-verify-scout-4.py`)

Command: `.venv/bin/python -B -W error -u targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic `+`, `-`, `*`, unary `USub`, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=1262
NEININGER06_OK s32=((30, 0), (0, 6)) e2=(804, 132) b16=((6, 4), (4, 6))
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Complete resolution of *DMTCS* **8** (2006) §4 Problem 4.8 (p. 53) via Theorems 1, 3, 5 and Propositions 2, 4 (with classical pre-2006 MJLS background Costa–Fragoso–Marques 2005 attributed, and `audit-2` R2 tiny cosmetic nit `N1` logged in [`AUDIT.md`](AUDIT.md)).
- Not external peer review and not formalized in Lean 4.
- *(Historical screening note: `notes/screening-verify-scout-4.py` checked finite scaled-integer $2\times 2$ matrix examples only.)*
