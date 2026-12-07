---
source: "Dean Doron and Oded Goldreich, 'Seven observations about weighted pseudorandom generators', ECCC TR26-094 (June 4, 2026), Open Problems 1 & 2 (p. 7) and Observation 7 (pp. 5–6); Hoza–Pyne–Vadhan (ITCS 2021) & Pyne–Vadhan (CCC 2021 / ToC June 2026)"
status: reported
owner: attack-148
started: 2026-12-07T16:37:00Z
updated: 2026-12-07T17:41:00Z
identifiers:
  - "ECCC:TR26-094"
  - "Doron-Goldreich-2026"
  - "WPRG-deweightization"
  - "Hoza-Pyne-Vadhan-2021"
  - "Pyne-Vadhan-2021"
---

# Doron–Goldreich (`ECCC TR26-094`) Open Problems 1 & 2 and Unconditional WPRG Weight–Seed Tradeoffs on Permutation ROBPs (`doron-goldreich-tr26-094-wprg-deweight`)

## Exact Verbatim Primary-Source Statements

From Dean Doron and Oded Goldreich, *"Seven observations about weighted pseudorandom generators"*, Electronic Colloquium on Computational Complexity (`ECCC`), Report No. 94 (`TR26-094`, June 4, 2026; `https://eccc.weizmann.ac.il/report/2026/094/download`, 7 pp.; confirmed *"Revisions: none yet"* at `https://www.wisdom.weizmann.ac.il/~oded/p_wprg.html`), **Section "Open problems", pp. 6–7**:

> While Observation 6 refers to the complexity of the weights, it actually considers the complexity of the mapping $G(s) \mapsto \omega(s)$. Indeed, it is more natural to consider the complexity of the mapping $s \mapsto \omega(s)$.
>
> **Open Problem 1 (easily computable weights):** Suppose that $(G, \omega)$ fools a class of distinguishers $\mathcal{D}$ and that $\omega$ is computable in $\mathcal{D}$. Is it the case that $\mathcal{D}$ can be fooled by a standard PRG of the same complexity? If not, then are there additional conditions that yield an affirmative answer?
>
> Similarly, while Observations 3 and 7 refer to bounded weights, they refer to very restricted cases.
>
> **Open Problem 2 (bounded weights, revisited):** Suppose that for some constant $B \ge 1$ it holds that $\omega : \{0, 1\}^k \to [-B, +B]$ and that $(G, \omega)$ fools a class of distinguishers $\mathcal{D}$. Is it the case that $\mathcal{D}$ can be fooled by a standard PRG of the same complexity? If not, then are there additional conditions that yield an affirmative answer?

And **Observation 7 (pp. 5–6)**:

> **Observation 7 (weights in $[-2.999, 2.999]$ are of limited use):** For any constant $B \in [1, 3)$ suppose that $\omega : \{0, 1\}^k \to [-B, +B]$ and that $(G, \omega)$ fools ($\epsilon$-fools) a class of distinguishers $\mathcal{D}$ that contains the all-1 function. Then, for sufficiently small constant $\delta > 0$, there exist a standard PRG $G'$ of similar complexity such that for every $D \in \mathcal{D}$ it holds that (1) if $\mathbb{E}_u[D(u)] \ge 1 - \delta$, then $\mathbb{E}_{s'}[D(G'(s'))] = 0.5 + \Omega(1)$; (2) if $\mathbb{E}_u[D(u)] \le \delta$, then $\mathbb{E}_{s'}[D(G'(s'))] = 0.5 - \Omega(1)$.

## Connection to P vs NP and Space-Bounded Derandomization

Weighted pseudorandom generators (WPRGs; Braverman–Cohen–Garg, STOC 2018) are the primary engine behind modern space-bounded derandomization ($\mathsf{BPL}$ vs. $\mathsf{L}$, $\mathsf{BPP}$ vs. $\mathsf{P}$). Chen–Cohen–Doron–Khaskelberg–Ta-Shma (`ECCC TR26-064`, 2026) showed that deweightizing optimal WPRGs for constant-width ROBPs would break Nisan's 1992 $O(\log^2 n)$ PRG barrier, motivating Doron and Goldreich's (`ECCC TR26-094`) systematic investigation of when class-oblivious deweightization is possible. Meanwhile, Pyne–Vadhan (CCC 2021 / *ToC* June 2026) and Hoza–Pyne–Vadhan (ITCS 2021) unconditionally separated WPRGs ($\tilde{O}(\log^{3/2} n)$ seed) from standard PRGs ($\Omega(\log^2 n)$ seed) on unbounded-width permutation ROBPs, leaving open the exact quantitative weight–seed tradeoff for WPRGs.

## Gate 2 Novelty Receipt

- **Checked at:** `2026-12-07T16:40:01Z` (`watch-i`, [notes/novelty-gate2.md](notes/novelty-gate2.md)): **PASS** (`0` collisions across all `2,702` works in `watch/snapshots/hexagonmath/works.json` + live RSS, `openai/math`, `anthropics/formal-math`, `1337isnot1337/solved-conjectures`, `isitsolved`, `lefttosolve`, `ECCC 2026` `TR26-095`–`TR26-364`, live `arXiv`, `OpenCitations` for `HPV21`/`PV21`/`PV26`, `viXra`, and web; confirmed *"Revisions: none yet"* on Oded Goldreich's publication page).

## Candidate Resolution Summary ([PROOF.md](PROOF.md), [verify.py](verify.py))

1. **Theorem 1 (Unconditional Weight–Seed Tradeoff for WPRGs on Permutation ROBPs):** Extends Hoza–Pyne–Vadhan (ITCS 2021) from unweighted PRGs ($W = 1$) to arbitrary signed measures / WPRGs of support size $M \le 2^s$ and $\ell_1$-norm $W = \|\nu\|_1$ fooling $\mathcal{P}_{n, d, w}$ (via a Signed Matching Lemma, Marginalization Entropy–Mass Monotonicity, and an Exact Discrete Recurrence Solver). Proves that constant-bounded weights ($W = O(1)$) yield **zero asymptotic seed improvement** over unweighted PRGs ($s = \Omega(\log^2 n)$ at $\varepsilon = 1/\mathrm{poly}(n)$), and any WPRG achieving seed $s = o(\log^2 n)$ (with $W \le 2^{n^{o(1)}}$) must satisfy $W \ge \exp(\Omega((\log^2 n)/s))$ — forcing superpolynomial weight $W \ge 2^{\tilde{\Omega}(\sqrt{\log n})}$ at Pyne–Vadhan's explicit seed $s = \tilde{O}(\log^{3/2} n)$ (contrasting with Pyne–Vadhan's explicit weight scale $2^{\tilde{O}(\log^{3/2} n)}$) and polynomial weight $W \ge n^{\Omega(1)}$ at $s = O(\log n)$, plus automatic $\ell_1$-norm ceilings $W \le M(\varepsilon + d^{-n})$ ($w \ge d^n$) and $W \le 4\varepsilon M$ ($w \ge d^{\lceil n/2 \rceil}$, $M \le \frac{1}{2}(d^{\lceil n/2 \rceil} - 1)$).
2. **Theorem 2 (Negative Resolution of Open Problem 2 in the Class-Oblivious Setting & Exact Sharp $B = 3$ Threshold for Observation 7):** Disproves class-oblivious deweightization of $[-B, +B]$-bounded WPRGs for **every real $B > 1$** (even with exact $0$-fooling, constant seed $k = O(\log(B + \frac{1}{B-1}))$, and complement-closed $\mathcal{D} \ni \mathbf{0}, \mathbf{1}$, forcing distinguishing error $\ge \frac{B-1}{4(B+1)}$ against every unweighted PRG of seed $\le n - 2$), and proves that **$B = 3$ is the exact sharp phase transition** for Observation 7 (total inversion $\mathbb{E}_p[D_0] \ge 1/2 \ge \mathbb{E}_p[D_1]$ at $B = 3$, and strict inversion $\mathbb{E}_p[D_0] \ge \frac{B'-1}{B'+1} > \frac{1}{2} > \frac{2}{B'+1} \ge \mathbb{E}_p[D_1]$ for all $B > 3$).
3. **Theorem 3 (Unconditional Negative Resolution of Open Problem 1 & Seed-Recoverability Sufficient Condition):** Proves self-contained 1-junta weight compilation (every $\varepsilon$-WPRG with $k \ge 2$, $\varepsilon \in [2^{-k}, 1/2)$, and $1 \le B \le 2^{c_0 k}$ compiles with $k' \le \lceil (2 c_0 + 3) k \rceil + 8 = O(k)$ and Doron–Goldreich's p. 2 space/time conventions to a $2\varepsilon$-WPRG whose weight $\widetilde{\omega}(b, u) \in \{2\alpha, 2\beta\}$ depends only on the single bit $b$, so its sign and every binary output bit is a 1-junta computable by a width-$2$ permutation ROBP). Combined with Pyne–Vadhan (2021/2026) and Hoza–Pyne–Vadhan (2021) on $\mathcal{D} = \mathcal{P}_{n, 2, \infty}$, this refutes Open Problem 1 unconditionally on a natural computational model (even under any constant-power error relaxation $(2/n)^c$), while $\mathcal{D}$-seed-recoverability (as a corollary of Doron–Goldreich Observation 6) gives a natural sufficient condition for an affirmative answer.
