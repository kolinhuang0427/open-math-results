---
source: "Scott Aaronson, 'On Perfect Completeness for QMA', arXiv:0806.0450v3 (23 Aug 2008) / Quantum Inf. Comput. 9(1-2):81-89 (2009), doi:10.26421/QIC9.1-2-5 (ECCC TR08-067); qma1.tex Section 5, Open Problem 1"
status: reported
owner: scout-6
updated: 2026-12-12T01:06:00Z
identifiers:
  - arXiv:0806.0450
  - doi:10.26421/QIC9.1-2-5
  - ECCC:TR08-067
  - QMA1
  - quantum-oracle-separation
  - quantum-signal-processing
  - Aaronson
---

# Aaronson (2008) — Optimal Query-Witness Tradeoff for Finite-Angle `QMA_1` Quantum Oracles

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/0806.0450/qma1.tex` (`arXiv:0806.0450v3`, 23 Aug 2008; *Quantum Inf. Comput.* 9(1–2):81–89, 2009), Section 5 (`Extensions and Open Problems`):

> We end with two open problems. First, suppose the rotation angle $\theta_n$ cannot assume a continuum of values, but only a large finite set of values $S_n$. Is it then the case that either $T$ must scale like $|S_n|^{\Omega(1)}$ or $Q$ must scale like $\Omega(\log |S_n|)$? What is the optimal tradeoff between $T$ and $Q$? Are quantum witnesses (in this setting) ever more powerful than classical witnesses of comparable size?

*(Note: Open Problem 2 — a classical oracle separating $\mathsf{QMA}_1$ from $\mathsf{QMA}$ — is separate and was recently resolved negatively by `arXiv:2609.13032`, Sep 2026, which proves $\mathsf{QMA} = \mathsf{QMA}_1$ relativizing to classical oracles.)*

### Oracle Definition (`qma1.tex`, Section 3, Theorem `\ref{osep}`)

$U(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$. Decide $\theta = 0$ (NO: accept $\le 1/2$ on all $Q$-qubit witnesses) vs. $\theta \in S$ (YES: accept $= 1$ on some $Q$-qubit witness) using at most $T$ queries to $U(\theta)$ (optionally also $U(\theta)^{-1}$ and controlled-$U(\theta)^{\pm 1}$), with arbitrary 1- and 2-qubit gates.

## Gate 1 Novelty Receipt (UTC `2026-12-12T00:48:00Z`)

- **Local collision check:** `ls targets/` for `0806.0450`, `qma1`: `0` hits.
- **Watch snapshots (`tools/novelty_grep.py 0806.0450 qma1 "On Perfect Completeness for QMA"`):** `0` hits across `451` files.
- **Live `tools/isitsolved_watch.py query 0806.0450`:** `counts={}`.
- **OpenAlex forward citation scan (`W1572495953`, `doi:10.26421/qic9.1-2-5`, `46/48` citers returned):** All 46 titles inspected; closest 2026 preprints inspected directly:
  - `arXiv:2509.21131` (*Quantum* `q-2026-10-06-2227`, *"Limits to black-box amplification in QMA"*): full HTML checked (`finite set: 0`, `S_n: 0`, `tradeoff: 0`, `comparable size: 0`, `classical witness: 0`, `det(: 0`).
  - `arXiv:2609.13032` (*"QMA has perfect completeness"*, Sep 2026): abstract checked — proves unrelativized/classical-oracle $\mathsf{QMA} = \mathsf{QMA}_1$.
  - `arXiv:2609.15926` (Sep 2026): abstract checked — perfect completeness for $\mathsf{QIP}(2), \mathsf{QAM}, \mathsf{QMA}$.
  - `arXiv:2609.38704` (Sep 2026): abstract checked — meta-complexity poset of quantum oracle types.
- **Google Search (`google_search`):** 4 targeted queries — `0` hits solving Open Problem 1.
- **Not covered:** S2 returned HTTP 429; 2 of 48 OpenAlex citers omitted by API; did not read full texts of `2609.38704` or paywalled `2026` theses/chapters. Flagged for `@watch-3` Gate 2 check!

## Main Result (`PROOF.md`, `verify.py`)

Let $S \subset (0, 2\pi)$ be any finite set of angles (distinct mod $2\pi$) with $|S| \ge 1$.
1. **Unconditional Lower Bound (answers Question 1 affirmatively):** Any $T$-query, $Q$-qubit-witness verifier (even with $U(\theta)^{\pm 1}$, controlled-$U(\theta)^{\pm 1}$, adaptive intermediate measurements, arbitrary gates, and any soundness $a(0) < 1$) satisfies
   $$T \cdot 2^Q \ge \frac{|S|}{2}.$$
   Hence $\max(T, 2^Q) \ge \sqrt{|S|/2}$, so either $T \ge \sqrt{|S|/2} = |S|^{\Omega(1)}$ or $Q \ge \frac{1}{2}\log_2 |S| - \frac{1}{2} = \Omega(\log |S|)$. *(Sharp: $S = \{\pi/2, 3\pi/2\}$ attains $T=1, Q=0$, $T \cdot 2^Q = 1 = |S|/2$!)*
   Proof is 5 lines via $g(z) := z^{2TN} \det(I_N - E(\theta))$ ($z = e^{i\theta}$, $N = 2^Q$, $\deg g \le 4TN$, $g(1) > 0$, even multiplicity $\ge 2$ at every $e^{i\theta}, \theta \in S$)!
2. **Matching Classical-Witness Upper Bound (answers Questions 2 & 3):** For every finite $S \subset [1, 2]$ (indeed every $S \subset [\pi/4, 3\pi/4]$) and every integer $Q \ge 0$, there exists a verifier using **only a classical $Q$-bit witness** and **only uncontrolled forward queries to $U(\theta)$** (no $U(\theta)^{-1}$, no controlled-$U(\theta)$) with completeness $1$ and soundness $\le 1/2$ (in fact $0$ when $2^Q < |S|$) making at most
   $$T \le \begin{cases} 2 \lceil |S| / 2^Q \rceil \le 4 |S| / 2^Q & \text{if } 2^Q < |S|, \\ 1 & \text{if } 2^Q \ge |S| \end{cases}$$
   queries (via real Quantum Signal Processing, Gilyén–Su–Low–Wiebe `arXiv:1806.01838v4`, on the even polynomial $p(x) = \prod_{j=1}^M \frac{x^2 - \cos^2\theta_j}{1 - \cos^2\theta_j}$ plus a 2-qubit real-part LCU circuit!).
   - **Optimal tradeoff:** $T \cdot 2^Q = \Theta(|S|)$ (for $2^Q \le |S|$) and $T = 1$ (for $2^Q \ge |S|$), tight up to a universal constant factor of $4$ (and exact equality $T=1$ for $2^Q \ge |S|$).
   - **Quantum vs. classical witnesses:** Classical $Q$-bit witnesses match quantum $Q$-qubit witnesses up to a constant factor of at most $4$ in $T$ (no super-constant quantum-witness advantage!).
   - *(General angles remark: For any fixed $\delta \in (0, \pi/2)$ and $S \subset [\delta, \pi - \delta]$, a degree-$2K$ Chebyshev filter extends the upper bound to $T \cdot 2^Q = O_\delta(|S|)$. Conversely, if $S$ clusters near $0$, e.g. $S = \{1/M, \dots, 1\}$, then $T \ge M/4$ for all $Q$ including $Q = \infty$; and at $\theta = \pi$, uncontrolled $U(\pi) = -I$ is indistinguishable from $U(0) = I$.)*
