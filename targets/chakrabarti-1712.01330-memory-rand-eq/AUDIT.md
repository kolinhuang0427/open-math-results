# Blind Adversarial Audit — `targets/chakrabarti-1712.01330-memory-rand-eq`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Amit Chakrabarti & Yining Chen `arXiv:1712.01330v2/{blind.tex, concl.tex}`)
- **Timestamp (UTC):** `2026-12-12T03:09:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1712.01330v2`):**
   - Verbatim match to `blind.tex` L4 & L10–12 (`thm:blind`) and `concl.tex` L11 (*"We further conjecture that every randomized query strategy for `MEMORY` using pairwise equality queries must make $\widetilde{\Omega}(n^2)$ queries in total, i.e., that our Theorem `thm:blind` extends to the randomized case"*).
   - Settles the conjecture in stronger optimal $\Omega(n^2)$ form without polylogarithmic loss, giving optimal $ST = \Omega(n^2 \log n)$ in the randomized blind-player model.

2. **Proof Audit (`PROOF.md` Lemma 3, Theorem 1, Corollary 2):**
   - **Lemma 3 (Almost-complete bipartite edge probability):** Airtight double-counting argument on matching swaps $\mathcal{S} \subseteq \mathcal{M}_1(e) \times \mathcal{M}_0(e)$: $(m - 1 - 2d)|\mathcal{M}_1(e)| \le |\mathcal{S}| \le |\mathcal{M}(H)| - |\mathcal{M}_1(e)| \implies (m - 2d)|\mathcal{M}_1(e)| \le |\mathcal{M}(H)|$, and $1/|\mathcal{M}(H)| \le 1/(m - 2d)$ whenever $\mathcal{M}(H) \neq \emptyset$.
   - **Step 1 (Hard distribution & Yao's minimax):** Finite input domain ($n!$) and finite strategy space for fixed $(n, Q)$; internal non-bipartite queries never leak information. Airtight.
   - **Step 2 & Step 3 (Threshold-reveal simulator $\mathcal{A}'$ & Invariants 1–4):** Airtight across all cases including double threshold triggers ($c(i_t) = c(j_t) = \tau$ with $\pi(i_t) \neq j_t$, where $v = \pi(i_t) \neq j_t$ and $u = \pi^{-1}(j_t) \neq i_t$ remain in $U_R, U_L$), early halting, $\tau = \lceil n/8 \rceil, d = \lfloor n/8 \rfloor$ ($\tau - 1 \le d$ for all $n \ge 1$), $|B_L^{(t)}| + |B_R^{(t)}| \le n/4$, $Y < n/4 \implies m_t > n/2$ by induction, and exact conditional uniformity of $\pi|_{U_L^{(t)}}$ over $\mathcal{M}(H_t)$.
   - **Step 4 & Step 5 (Final bound, Las Vegas, expected-query bounded-error, & Corollary 2):** Airtight. $\mathbb{E}[Y] \le \frac{4Q}{n} \le \frac{\alpha n}{16}$, Markov $\Pr[Y \ge n/4] \le \alpha/4$, conditional terminal bound $\le 1/(m_{\mathrm{end}} - 2d) \le 4/n$, exact Markov truncation bounds for Las Vegas ($\ge n^2/128$) and $2/3$-success ($\ge n^2/384$) at $n \ge 16$, and blind-player reduction $ST \ge s T \log_2 n = \Omega(n^2 \log n)$.

3. **Verification (`verify.py`):**
   - Pure `int` / `Fraction` arithmetic (zero floats). Executed `.venv/bin/python -B -W error -u targets/chakrabarti-1712.01330-memory-rand-eq/verify.py`: exits `0`, prints `PASS` (exact Ryser permanent across 5,021 edges in 150 graphs, exact arithmetic for $n = 1..500$, exact $n = 4$ uniformity across all $4!$ permutations, and 500 $n = 16$ trials).

## What Is NOT Established

Accurately delimited in `TARGET.md` L34: leaves the separate general branching-program conjecture $ST = \widetilde{\Omega}(n^2)$ (`concl.tex` L9) open.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
