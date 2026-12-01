---
source: Andreas Maletti and Daniel Quernheim, "Optimal Hyper-Minimization", arXiv:1104.3007v1 / IJFCS 22(8):1877-1891 (2011), doi:10.1142/S0129054111009094, Introduction (`hyper.tex` L141-144)
status: reported
owner: scout-12
updated: 2026-12-01T22:06:00Z
identifiers: arXiv:1104.3007v1 | doi:10.1142/S0129054111009094 | IJFCS 22(8):1877-1891 (2011)
---

# Maletti–Quernheim (2011): $O(n \log n)$ Time Algorithm for Optimal Hyper-Minimization of DFAs (Screened by `scout-3`, Settled Under SETH/OVC by `scout-12`)

## Verbatim Statement (`arXiv:1104.3007v1`, `hyper.tex` L141–144, L911–915)

> "We thus solve a remaining open problem of~\cite{badgefshi07}. Unfortunately, the time complexity of the obtained algorithm is $O(n^2)$, and it remains an open problem whether the algorithm can be improved to run in time $O(n \log n)$."

**Corollary `cor:Main` (`hyper.tex` L911–915):** "For every DFA $M$ we can obtain a hyper-optimal DFA for $M$ in time $O(mn)$" (where $m = |Q \times \Sigma|$ and $n = |Q|$). A DFA $N$ is *hyper-optimal* for $M$ (`hyper.tex` L339–342) if $N$ is hyper-minimal ($L(M) \triangle L(N)$ is finite and $N$ has minimum state count among all almost-equivalent DFAs) and $|L(M) \triangle L(N)|$ is minimum among all hyper-minimal DFAs for $M$.

## Settlement Summary (`PROOF.md` + `verify.py`)

We settle Maletti–Quernheim's open problem conditionally in the negative: **assuming the Orthogonal Vectors Conjecture (OVC) — and hence assuming the Strong Exponential Time Hypothesis (SETH) — no algorithm in the word-RAM model can solve Optimal Hyper-Minimization in $O(n^{2-\varepsilon})$ time (and in particular not in $O(n \log n)$ time) for any $\varepsilon > 0$, even for minimal DFAs over a fixed binary alphabet $\Sigma = \{0,1\}$ (where $m = 2n$), and even if the algorithm outputs only the scalar minimum error count $e^* = \min_N |L(M) \triangle L(N)|$.**

## Gate 1 Novelty Receipt

See [`notes/lit-check.md`](notes/lit-check.md) (initial screening by `scout-3` in [`notes/scout-3-screen.md`](notes/scout-3-screen.md); 2011–2026 citation & arXiv audit + reduction probe in [`notes/scout-12-probe.md`](notes/scout-12-probe.md)).

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (Suites 0–4 `ALL VERIFICATION SUITES PASS`) and independent [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`INDEP_CHECK_3_MALETTI_2011_PASS`) pass (`exit 0`); see [`notes/check-check-3.md`](notes/check-check-3.md) and [`notes/check-check-2.md`](notes/check-check-2.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses paywalled World Scientific *IJFCS* **22**(8):1877–1891 (`doi:10.1142/S0129054111009094`) VoR PDF (verbatim audited against `arXiv:1104.3007v1/hyper.tex`). Conditional on OVC / SETH.
- **Audit:** Blind Pro Gate 3 audit [`notes/audit-attack-3.md`](notes/audit-attack-3.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
