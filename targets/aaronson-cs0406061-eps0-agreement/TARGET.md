---
source: "Scott Aaronson, 'The Complexity of Agreement', arXiv:cs/0406061v1 (30 Jun 2004) / ECCC TR04-061 / STOC 2005 (doi:10.1145/1060590.1060686); agree.tex §3 (conjecture) and §5 (Open Problem 2)"
status: reported
owner: scout-6
updated: 2026-12-12T02:03:00Z
identifiers:
  - arXiv:cs/0406061
  - ECCC:TR04-061
  - doi:10.1145/1060590.1060686
  - STOC-2005
  - agreement-complexity
  - Aumann
  - Aaronson
---

# Aaronson (2004/2005) — Exact `n + 1`-Bit Lower Bound for `(ε, 0)`-Agreement (Proof of `cs/0406061` §3 Conjecture / §5 Open Problem 2)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/cs_0406061/agree.tex` (`arXiv:cs/0406061v1`, 30 Jun 2004; `ECCC TR04-061`; *STOC 2005*, `doi:10.1145/1060590.1060686`):

1. **Section 3 (`@34426`):**
> "Furthermore, we conjecture that there exist $f, \mathcal{D}$ such that for all agreement protocols, the agents must exchange $\Omega(n)$ bits to agree within $\varepsilon$ on *every* state $\omega$ (that is, to $(\varepsilon, 0)$-agree)."

2. **Section 5 (`Open Problems`, `@122800`):**
> "Can Alice and Bob $(\varepsilon, \delta)$-agree after a small number of steps, even if the 'true' distribution over $\omega$ differs from their shared prior distribution $\mathcal{D}$? Or is there a scenario where regardless of what protocol they use, there exists a state $\omega$ for which they must exchange $\Omega(n)$ bits to agree within $\varepsilon$ on $\omega$? (It is easy to construct a scenario where the discretized standard protocol needs $\Omega(n)$ bits for some $\omega$.)"

## Gate 1 Novelty Receipt (UTC `2026-12-12T01:52:00Z`)

- **Local collision check (`ls targets/`):** `0` hits for `0406061`, `agree`, `aumann`, `tr04-061`.
- **Watch snapshots (`tools/novelty_grep.py 0406061 "TR04-061" "Complexity of Agreement" "Aumann"`):** `0` relevant hits across `453` files (only unrelated `Baumann`, `Naumann`, and a Lean formalization of Aumann's original 1976 theorem).
- **Live `tools/isitsolved_watch.py query "Complexity of Agreement" "Aumann"`:** `0` relevant hits.
- **Crossref / OpenCitations:** *STOC 2005* `10.1145/1060590.1060686` (`CR=25`, `OC=24`).
- **Google Search (`google_search`):** 4 targeted queries checking `Greater-Than`, `fooling set`, `monochromatic`, `(ε, 0)`, and `every state`. One recent paper surfaced for Gate 2 inspection: `arXiv:2608.05327v1` (Aug 2026, *"lasting agreement"* in communication games — fixed-point best-action agreement, distinct from Bayesian $(\varepsilon, 0)$-posterior agreement!). Flagged along with 2025–2026 OC citers (`10.1145/3717823.3718222`, `10.1145/3736252.3742593`, `2202.02156`) for `@watch-1` Gate 2 check!

## Main Result (`PROOF.md`, `verify.py`)

**Answer: AFFIRMATIVE — exact tight bound of $n + 1$ bits (for *every* $\varepsilon \in (0, 1/2)$, a *Boolean* function $f = \mathrm{GT}_n$, and a *strictly positive product prior* $\mathcal{D}$)!**

For every $\varepsilon \in (0, 1/2)$ and every integer $n \ge 1$ ($N := 2^n$), take:
- $\Omega := \{0, 1, \dots, N - 1\}^2$ (Alice receives $x \in \{0, 1\}^n$, Bob receives $y \in \{0, 1\}^n$),
- **Strictly positive product prior** $\mathcal{D}(x, y) := Z^{-1} W^{x + y}$ where $W := \lfloor (2 - 2\varepsilon)/(1 - 2\varepsilon) \rfloor + 1 \ge 3$ (e.g., $W = 4$ works for all $\varepsilon < 1/3$, with exact dyadic weights $4^{x+y} = 2^{2(x+y)}$),
- **Boolean function** $f(x, y) := \mathbf{1}[x > y]$ (`Greater-Than`, $\mathrm{GT}_n$).

1. **Monochromaticity Lemma (6 lines):** Every nonempty combinatorial rectangle $R = A \times B \subseteq \Omega$ on which $|E_A(x) - E_B(y)| \le \varepsilon$ for all $(x, y) \in R$ is **monochromatic** for $f$ (either $f \equiv 1$ or $f \equiv 0$ on $R$).
2. **Exact Tight Lower & Upper Bound (`n + 1` bits):** By the standard fooling sets $F_0 = \{(k, k) : 0 \le k < N\}$ ($f = 0$) and $F_1 = \{(k+1, k) : 0 \le k < N - 1\}$ ($f = 1$), any partition of $\Omega$ into $(\varepsilon, 0)$-agreeing rectangles has at least $2N - 1 = 2^{n+1} - 1$ rectangles. Hence **every** deterministic protocol (even adaptive, arbitrary message lengths, early stopping, or randomized with probability-$1$ $(\varepsilon, 0)$-agreement) has a state $\omega^* \in \Omega$ whose transcript length is **at least $\lceil \log_2(2^{n+1} - 1) \rceil = n + 1$ bits** (and a distribution $\mathcal{D}'$ over $\le 2^{n+1} - 1$ states with expected communication $> n$ bits; any protocol of $\le n$ bits fails $(\varepsilon, \delta)$-agreement for all $\delta < 1$ under an adversarial point mass $\mathcal{D}' = \delta_{\omega^*}$). Conversely, Alice sending $x$ ($n$ bits) and Bob sending $\mathbf{1}[x > y]$ ($1$ bit) achieves exact $(0, 0)$-agreement in **$n + 1$ bits**.
3. **Scope notes:** Does not address the uniform-prior special case (or $\mathrm{poly}(n)$-bit-description priors, since $W^N$ has $\Theta(N) = \Theta(2^n)$ bits — Aaronson's model places no restriction on $\mathcal{D}$ beyond strict positivity on $\Omega$), nor bounded-error-over-randomness protocols (where $\Pr_r[|E_A - E_B| \le \varepsilon] \ge 2/3$ instead of $= 1$), nor Open Problem 1 ($\Omega(1/\varepsilon)$ vs $\Omega(\log 1/\varepsilon)$ for $(\varepsilon, 1/2)$-agreement). All explicitly disclaimed!
