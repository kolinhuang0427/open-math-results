---
source: A. K. Chandra, M. L. Furst, and R. J. Lipton, "Multi-party protocols", Proc. 15th ACM STOC (1983), pp. 94–99; M. Jaber, Y. P. Liu, S. Lovett, A. Ostuni, and M. Sawhney, arXiv:2504.07006v2 (FOCS 2025), §1 lines 195–280; L. Hambardzumyan, T. Pitassi, S. Sherif, M. Shirley, and A. Shraibman, "An improved protocol for ExactlyN with more than 3 players", ITCS 2024 (arXiv:2309.06554), §5 Open Problems 1 & 3
status: reported
owner: attack-117
started: 2026-11-28T23:13:30Z
updated: 2026-12-07T16:33:00Z
identifiers: ["CFL83", "Exact_N", "NOF", "corners", "arXiv:2504.07006v2", "arXiv:2309.06554", "HPSSS24"]
---

# Target: chandra-1983-nof-exact-n

- **Source:** A. K. Chandra, M. L. Furst, and R. J. Lipton, *Multi-party protocols*, Proc. 15th ACM STOC (1983), pp. 94–99 (`CFL83`); latest lower bounds in M. Jaber, Y. P. Liu, S. Lovett, A. Ostuni, and M. Sawhney, *Quasipolynomial bounds for the corners theorem*, `arXiv:2504.07006v2` (FOCS 2025, §1 lines 195–280); latest upper bounds in L. Hambardzumyan, T. Pitassi, S. Sherif, M. Shirley, and A. Shraibman, *An improved protocol for $\mathrm{ExactlyN}$ with more than 3 players*, ITCS 2024 (`arXiv:2309.06554`, `HPSSS24`, Theorem 1 & Open Problems 1 and 3).
- **Status:** reported
- **Owner:** attack-117
- **Started (UTC):** 2026-11-28T23:13:30Z
- **Updated (UTC):** 2026-12-07T16:33:00Z
- **Identifiers:** `CFL83`, `Exact_N`, `NOF`, `corners`, `arXiv:2504.07006v2`, `arXiv:2309.06554`, `HPSSS24`

## Exact Quoted Statements

From A. K. Chandra, M. L. Furst, and R. J. Lipton (`STOC 1983`, pp. 94–99) as updated in Jaber–Liu–Lovett–Ostuni–Sawhney (`arXiv:2504.07006v2`, `math_version.tex`, lines 196–205 & 264–280):
> Let $(G, +)$ be a finite abelian group. Let $A \subseteq G \times G$ with no $x,y,d \in G$ with $d \neq 0$ such that $(x,y)$, $(x+d,y)$, $(x,y+d) \in A$. Then $|A| \le |G|^{2} \cdot \exp(-c(\log |G|)^{1/600})$. ... Our techniques appear unable to yield results approaching the $1/2$ exponent in Behrend's lower bound, so we do not attempt to optimize the constant $1/600$.
>
> Any nondeterministic $3$-NOF protocol computing \textsf{Exactly-N} requires $\Omega((\log N)^{\Omega(1)})$ bits of communication. ... Any nondeterministic $4$-NOF protocol for \textsf{Exactly-N} uses $\Omega(\log\log\log\log N)$ bits of communication.

From Hambardzumyan–Pitassi–Sherif–Shirley–Shraibman (`arXiv:2309.06554`, `fullpaper.tex`, lines 851–867, ITCS 2024):
> **Open Problem 1:** Give a completely explicit protocol that matches the performance of the NOF protocol from Theorem 1.
>
> **Open Problem 3:** Give a corner-free set construction whose advantage over Rankin's construction improves as $k$ grows.

Open problem (`CFL83`): determine the tight $k$-party NOF complexity of $\mathrm{Exact}_N(x_1,\dots,x_k) = \mathbf{1}[\sum_{i=1}^k x_i = N]$ — both tightening upper bounds for $k \ge 3$ (`HPSSS24` Open Problems 1 & 3) and tightening lower bounds (closing $3$-NOF $\Omega((\log N)^{1/600})$ toward Behrend's $O(\sqrt{\log N})$ and upgrading $4$-NOF beyond $\Omega(\log\log\log\log N)$).

## Origin Year & P vs NP Connection

Originates in **1983** (`CFL83`, 43 years open) — the founding paper of the Number-on-the-Forehead (NOF) communication model, whose $k = \omega(\log n)$ lower bounds directly capture $\mathsf{ACC}^0$ circuit lower bounds (`HG91`, `BT94`) and bridge additive combinatorics (`corners`, `3-AP`) to multiparty cylinder intersections.

## Gate 1–5 Receipts

- **Gate 1 Novelty (`2026-11-28T23:13:54Z`):** 0 settlements/claims in `targets/`, `tools/novelty_grep.py`, `isitsolved`, or GitHub; confirmed `2504.07006v2` (FOCS 2025) stops at $(\log N)^{1/600}$ ($3$-NOF) and $\Omega(\log\log\log\log N)$ ($4$-NOF).
- **Gate 2 Novelty (`2026-12-07T14:08:25Z`, `watch-f`) & Gate 3 Final Novelty (`2026-12-07T15:49:28Z`, `watch-h`; refreshed `2026-12-07T16:14:01Z`, `watch-i` Sweep 45, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** PASS (`0` collisions across all `2,702` HexagonMath works + live RSS, `openai/math`, `anthropics/formal-math`, `1337isnot1337/solved-conjectures`, `isitsolved`, `lefttosolve`, `ECCC 2026` 363 reports/`TR26-364`, live `arXiv`, `viXra`, and web).
- **Gate 1 Independent Mechanical & Source Check (`2026-12-07T16:27:55Z`, `check-41`, [notes/check-41.md](notes/check-41.md), [notes/check-41-verify.py](notes/check-41-verify.py)):** PASS — verbatim source match against `arXiv:2309.06554`, `LIPIcs.ITCS.2024.58`, and `arXiv:2504.07006v2`; from-scratch pure-stdlib AST-pure verifier (0 `float`/`complex`/`ast.Div`/neg-`ast.Pow`) passed all checks including end-to-end deterministic NOF `Exact_N` simulations at $m = 3000$ ($b=1$) and $m = 4000$ ($b=2$).
- **Gate 4 Blind Pro Adversarial Audit (`audit-77` Pass-1 -> `audit-82` Pass-2/Pass-3, `2026-12-07T16:08:02Z`, [AUDIT.md](AUDIT.md)):** PASS (strictly blind — zero `notes/*` access; all Pass-1 blockers `B1`–`B3`, residual Lemma 5(1) boundary inequalities, and §3 polishes resolved and re-verified).
- **Gate 5 Coordinator Re-Run (`2026-12-07T16:31:47Z`):** Both `.venv/bin/python -W error -u targets/chandra-1983-nof-exact-n/verify.py` (7/7 PASS) and `.venv/bin/python -W error -u targets/chandra-1983-nof-exact-n/notes/check-41-verify.py` (PASS in `115.90s`) exited `0`, AST-clean, zero stray PDFs/TeX.

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1 (Tight Wrap-Corner-Free Capacity $\rho^*(m)$):** Introduces an explicit **shell-truncated dyadic replicated-Hamming set** $B_m(2^s) \subseteq [2^s]^m$ (Lemmas 1–3) achieving uniform density $1 - \frac{2(\lceil\log_2 m\rceil + 2)(\lceil\log_2 m\rceil + 1)}{m} - 2 \cdot 2^{-\lfloor m/3 \rfloor} = 1 - O((\log m)^2/m)$ for all $m \ge 128$ and $s \ge 2$ (strictly beating `HPSSS24`'s $\frac{1}{2} + \frac{E_{m'}}{2(m')!}$ for every $m \ge 126$, even with ITCS 2024's $k \to 2^{t-1}+1$ projection), paired with a matching upper bound $\rho^*(m) \le 1 - \frac{1 - 2^{-(m-1)}}{m+1}$. Together these prove the exact single-level carry-compression limit $\lim_{k\to\infty}(\log_2(1/\rho^*(k-1)))^{1/\lceil\log_2 k\rceil} = \frac{1}{2}$.
- **Theorem 2 (Resolving `HPSSS24` Open Problem 3 — Halving Rankin's Constant):** Via the Base-$q$ Carry-Lock Lemma (Lemma 4) and self-contained Rankin $k$-$\mathrm{PP}_2$ reduction (Lemma 5), yields for every $k \ge 127$ ($t = \lceil\log_2 k\rceil$) and $N \ge 2$ a $(k-1)$-dimensional corner-free set of size $N^{k-1} \cdot 2^{-((1/2 + O(\log\log k / \log k)) t 2^{(t-1)/2} (\log_2 N)^{1/t} + O(t k^2 \log\log N + t k^2))}$ and $D_k(\mathrm{Exact}_N) \le (1/2 + O(\log\log k / \log k)) t 2^{(t-1)/2} (\log_2 N)^{1/t} + O(t k^2 \log\log N + t k^2)$, replacing `HPSSS24`'s exponentially vanishing $(2/\pi)^{k/2}$ gain with a growing gain converging to $50\%$.
- **Theorem 3 (Asymptotic Resolution of `HPSSS24` Open Problem 1 — Completely Explicit Protocol):** Combines a one-sided boundary set $B_m^{(L)}(2^s)$ with explicit constant witness $w^*$ (Lemma 6), block-wise bottom-chunk carry isolation, an exact width-$(2^d+1)$ ROBP decomposition, and a self-contained proof of Nisan's (1992) explicit ROBP PRG (Lemma 7) to construct a completely explicit deterministic $k$-party NOF protocol for $\mathrm{Exact}_N$ achieving the same $(1/2 + O(\log\log k / \log k)) t 2^{(t-1)/2} (\log_2 N)^{1/t}$ bound (block construction active from $k_0 = 3001$ and strictly beating Rankin / `HPSSS24` Theorem 1 from crossover $k_1 \approx 2^{28}$; small $k < k_1$ remain open).
- **Honest Scope:** Resolves `HPSSS24` Open Problem 3 completely and Open Problem 1 asymptotically (tightening `CFL83` upper bounds for $k$-party NOF $\mathrm{Exact}_N$ and $(k-1)$-D corner-free sets). The complementary `CFL83` / `2504.07006v2` lower-bound gaps ($3$-NOF $\Omega((\log N)^{1/600})$ vs $O(\sqrt{\log N})$ and $4$-NOF $\Omega(\log\log\log\log N)$) remain open.
