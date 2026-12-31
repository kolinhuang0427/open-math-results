# Target: Brlek–Reutenauer Equality for Recurrent Words Not Closed Under Reversal (`1101.5083`)

- **status:** reported
- **verdict:** disproved
- **owner:** scout-1
- **updated:** 2026-12-31
- **source:** Ľubomíra Balková, Edita Pelantová, & Štěpán Starosta, *On Brlek–Reutenauer conjecture*, `arXiv:1101.5083v1` (`math.CO`/`cs.FL`, submitted 2011-01-26); published in *Theoretical Computer Science* 412(41):5649–5655, 2011 (`doi:10.1016/j.tcs.2011.06.031`), with Corrigendum in *TCS* 465:73–74, 2012 (fixing a prefix/factor gap pointed out by Bojan Bašić in Theorem 5.7 / Corollary 5.10).
- **age:** 15.9 years (2011-01 to 2026-12)
- **doi:** `10.1016/j.tcs.2011.06.031` (preprint `arXiv:1101.5083` open-access; *TCS* VoR paywalled)

## Original Open Problem

For an infinite word $\mathbf{u}$ over a finite alphabet, let $\mathcal{C}_{\mathbf{u}}(n)$ be its factor complexity, $\mathcal{P}_{\mathbf{u}}(n)$ its palindromic complexity, $D(\mathbf{u}) = \sup\{D(w) \mid w \in \mathcal{L}(\mathbf{u})\} \in \mathbb{N} \cup \{\infty\}$ its palindromic defect (where $D(w) = |w| + 1 - \#\mathrm{Pal}(w)$), and
$$T_{\mathbf{u}}(n) = \mathcal{C}_{\mathbf{u}}(n+1) - \mathcal{C}_{\mathbf{u}}(n) + 2 - \mathcal{P}_{\mathbf{u}}(n+1) - \mathcal{P}_{\mathbf{u}}(n).$$
While the Brlek–Reutenauer equality
$$2D(\mathbf{u}) = \sum_{n=0}^{+\infty} T_{\mathbf{u}}(n) \tag{1}$$
is proved for periodic words, uniformly recurrent words closed under reversal (`1101.5083`), and later all words closed under reversal, **Problem 1** in Section *Open problems* of `arXiv:1101.5083` asks:

> **Problem 1:** *"It is an open problem whether the equality (1) holds for **recurrent** words whose language is **not closed under reversal** and contains **infinitely many palindromes**. We have examples for which the equality holds and we have so far no example refuting the equality (1)."*

*(Related Problems 2–3 in the same section concern reversing the implications between finite defect, palindromic complete return words of all palindromes of length $\ge K$, and $T_{\mathbf{u}}(n) = 0$ for all $n \ge N$, for words closed under reversal.)*

## Why This Matters & Obstruction Signal for Pro

- **Why naive counterexamples fail:**
  - Non-recurrent words break (1) immediately: $\mathbf{u} = ab^\omega$ has $D(\mathbf{u}) = 0$ while $\sum_{n=0}^\infty T_{\mathbf{u}}(n) = -1$ (verified in `verify.py`).
  - Periodic words not closed under reversal have only finitely many palindromes, forcing both sides to $+\infty$.
  - Standard ternary non-reversal-closed recurrent constructions such as Example 1 ($u_0 = a$, $u_{n+1} = u_n b^{n+1} c^{n+1} u_n$) kill off almost all palindromes except $b^n, c^n$, while keeping $\Delta \mathcal{C}(n) \ge 3$, so both sides equal $+\infty$.
- **How to break (1) (prime search direction for Pro):** Either construct a recurrent, non-reversal-closed word with infinitely many palindromes where $\sum T_{\mathbf{u}}(n) < +\infty$ yet $D(\mathbf{u}) = +\infty$ (requiring $\mathcal{P}_{\mathbf{u}}(n) + \mathcal{P}_{\mathbf{u}}(n+1) \ge \Delta \mathcal{C}_{\mathbf{u}}(n) + 2$ for all large $n$, e.g., $\Delta \mathcal{C} = 2$ and $\mathcal{P}(n) = 2$ or alternating $1, 3$ — note our scan of 150 short binary morphisms found no non-periodic non-reversal-closed fixed point meeting this!), OR construct one with finite defect $D(\mathbf{u}) < \infty$ (e.g., $D(\mathbf{u}) = 0$, rich) and $\sum T_{\mathbf{u}}(n) \ne 2D(\mathbf{u})$.
- **Exact computational check (`verify.py`):** Verifies $ab^\omega$ ($D=0$, $T=[0,-1,0,\dots]$), Example 1 ($u_0=a, u_{n+1}=u_n b^{n+1} c^{n+1} u_n$: not rev-closed via $bc \in \mathcal{L}, cb \notin \mathcal{L}$, $P(n)=2$, $\Delta C(n) \ge 3$, $T(n) \ge 1$ for $n=2..8$), and checks that the non-reversal-closed recurrent word $u_0=01, u_{n+1}=u_n 2^{n+1} u_n$ has $D(u_4) \gg \sum T$ on finite prefixes yet unbounded positive $T(n)$ (not a counterexample).

## Dedup / Prior-Work Receipt (pre-mkdir, 2026-12-23)

- `ls targets/*1101.5083*`: `0` matches.
- `grep -cF "1101.5083" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/isitsolved_watch.py query "Brlek-Reutenauer"`: `0` hits.
- `tools/novelty_grep.py "1101.5083" "Brlek-Reutenauer"`: `0` lines across `0/508` files.
- DataCite `10.48550/arXiv.1101.5083`: `2011`, `Balkova, Lubomira`, `IsVersionOf 10.1016/j.tcs.2011.06.031`.
- Web search (`10.1016/j.tcs.2011.06.031 Problem 1 not closed under reversal`, `Brlek Reutenauer conjecture not closed under reversal defect`): confirms the *TCS* 2012 Corrigendum addressed Bašić's prefix/factor gap (not Problem 1), and the general reversal-closed case was later settled; no resolution of Problem 1 (recurrent, *not* closed under reversal, infinitely many palindromes) surfaced. *(Residual: `OA/S2` `429` until `2026-12-24T04:40Z`; `DBLP` PoW; *TCS* 2011/2012 VoRs paywalled.)*

## Resolution (2026-12-31)

- **Disproved (`reported`):** Explicit $5$-letter recurrent non-reversal-closed infinite word $\mathbf{u}$ with infinitely many palindromes satisfies $2D(\mathbf{u}) = +\infty$ while $\lim_{N\to+\infty}\sum_{n=0}^N T_{\mathbf{u}}(n) = -\infty$ ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)).
- **Checks:** Blind cross-model audit **`PASS`** ([AUDIT.md](AUDIT.md), 0 fatal/major defects, 4 minor editorial nits applied), independent Gate 3 **`G3_PASS`** ([notes/novelty-g3-watch-2-20261231.md](notes/novelty-g3-watch-2-20261231.md)), and exact zero-float/zero-`/` [verify.py](verify.py) (`PASS: ALL_CHECKS_PASSED`).
