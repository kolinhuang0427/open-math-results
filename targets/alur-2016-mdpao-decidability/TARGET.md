---
source: "CSL 2016, LIPIcs 62:29:1–29:20 (doi:10.4230/LIPIcs.CSL.2016.29)"
status: reported
owner: scout-3
updated: "2026-12-21T23:08:28Z"
identifiers:
  - "doi:10.4230/LIPIcs.CSL.2016.29"
  - "OA:W2547295696"
---

# Alur–Faella–Kannan–Singhania (2016): Eventually-Periodic Optimal Strategies for Two-Register `MDPAO`s (Counterexample)

## Verbatim Primary Statement

From *CSL 2016*, *LIPIcs* **62**:29:1–29:20 (`doi:10.4230/LIPIcs.CSL.2016.29`, §8 p. 29:20 and §6 p. 29:12; CC-BY PDF downloaded from `drops.dagstuhl.de` and extracted via Swift PDFKit):

> "Finding an exact solution for the general case remains an open problem, and as a next step, we would like to investigate whether it is always the case that two-register MDPAOs admit optimal strategies that are eventually periodic (see Section 6)."
>
> "(§6 p. 29:12) First, we reduce our problem to the minimum expected accumulated reward problem for one-counter MDPs (OC-MDPs), which is another decision problem whose decidability status is open. Next, we show that for the class of tie-less MDPAOs, the optimal strategy is eventually counter-oblivious..."

## Metadata & Gate 1 Novelty Receipt (`2026-12-21T17:23:00Z`)

- `doi:10.4230/LIPIcs.CSL.2016.29`: published `2016` (*CSL 2016*, *LIPIcs* **62**:29:1–29:20); `OA W2547295696 c=1`.
- Local uniqueness: `ls targets/ | grep -iE "alur.*2016|mdpao|hedging"` → `0` hits.
- **`S2 DOI:10.4230/lipics.csl.2016.29`:** `1/1 next=None` (S. Le Roux, *MFCS 2018*, `arXiv:1804.10896`, passing mention only).
- **`OCv2`:** `0/0`. **`DataCite`:** `"alternative objectives" "Markov decision"` → self + unrelated `10.26083/tuda-7583` (J. M. Watson 2026 robotics PhD thesis). **`Zenodo`:** `0`.
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` hits. **`search_web`:** no subsequent resolution found. **`GH`:** `MatiGabriel/Mdpaola` (unrelated).
- **Related work distinguished (2026):** `arXiv:2609.19438` (Guilmant–Luca–Mayr–Ouaknine–Worrell 2026) disproves Kučera's *RP 2012* solvency-game periodicity conjecture (no per-step termination, minimizing eventual ruin probability) via a parallel order-2 complex-root irrational-rotation argument, with zero overlap with `MDPAO`s or expected cost upon termination.

## Claim & Non-Claim

- **DISPROVED (`COUNTEREXAMPLE.md`, verified by `verify.py` under exact *CSL 2016* §2–§3 semantics):** **No — two-register `MDPAO`s do *not* always admit eventually-periodic optimal strategies!** Explicit **9-state** (incl. initial state $q_{\mathrm{init}}$), 2-register, 2-action `MDPAO` with non-negative updates $\delta \in \{0, 1\}^2$, exact rational probabilities ($\sum_{z \in X} p \ge \frac{1}{24} > 0$ everywhere), every $(q_0, (m, 0))$ ($m \ge 1$) reachable from the single initial configuration $(q_{\mathrm{init}}, (0, 0))$ with probability $2^{-(m+1)} > 0$, identical slopes and intercepts at $q_0$, and exact gap $\Delta(n) = \frac{1}{2} r_n$ where $r_n = -\frac{1}{4} r_{n-1} - \frac{1}{8} r_{n-2} = R (2\sqrt{2})^{-n} \cos(n\theta + \phi)$ with $R > 0$ and $2\cos(2\theta) = -\frac{3}{2} \notin \mathbb{Z}$, hence $\theta / (2\pi) \notin \mathbb{Q}$ (monic Chebyshev / Rational Root Theorem). Every arithmetic progression $\{N + m T : m \ge 0\}$ contains both $n_1$ where $\alpha$ is strictly uniquely optimal and $n_2$ where $\beta$ is strictly uniquely optimal — refuting eventual periodicity for global path-oblivious, single-initial-state path-oblivious, $\omega$-strategies $\pi \in (\Gamma^Q)^\omega$, and full history-dependent randomized optimal strategies.
- **Non-claim:** Does **not** settle decidability of computing exact optimal expected costs for general (or arbitrary 2-register) `MDPAO`s, nor the minimum expected accumulated reward problem for `OC-MDP`s.
