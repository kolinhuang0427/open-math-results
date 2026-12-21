---
slug: hansen-0806.4344-nxkxn-minmax
source: "arXiv:0806.4344 (WINE 2008, LNCS 5385)"
status: reported
owner: scout-4
updated: 2026-12-21T06:40:28Z
identifiers:
  arxiv: 0806.4344
  doi: "10.1007/978-3-540-92185-1_74"
  age_years: "18.5 (2008)"
---

# Approximating the Minmax Value of an $n \times k \times n$ 0–1 Game in $(n \log(1/\epsilon))^{O(k)}$ Time

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/0806.4344.src` (`main.tex`, §`Conclusions and open problems`, L865–869), Hansen–Hansen–Miltersen–Sørensen, *"Approximability and Parameterized Complexity of Minmax Values"* (`arXiv:0806.4344`, *WINE 2008*, LNCS 5385, `doi:10.1007/978-3-540-92185-1_74`):

> "We leave as an open problem if the minmax value of an $n \times k \times n$ 0-1 game can be approximated within $\epsilon$ in time $(n \log(1/\epsilon))^{O(k)}$."

Here Player 1 (with $n$ pure strategies) is threatened by Players 2 and 3 (with $k$ and $n$ pure strategies respectively) with payoffs $A_{i,j,\ell} \in \{0, 1\}$, so the minmax value is
$$v_1^* = \min_{y \in \Delta_k,\; z \in \Delta_n} \;\max_{i \in [n]} \;\sum_{j=1}^k \sum_{\ell=1}^n A_{i,j,\ell}\, y_j\, z_\ell.$$
(Note the paper proves an $(n/\epsilon)^{O(k)}$ algorithm via $\epsilon$-lattice discretization on $\Delta_k$ plus LP in $z$.)

## Metadata & Gate 1 Novelty Receipt (`2026-12-21T04:08:33Z`)

- Local uniqueness: `ls targets/` shows 0 matches for `0806.4344`/`minmax`/`threat` (`hansen-0809.4792-weighted-fl-no-pne` is distinct).
- `tools/novelty_grep.py "0806.4344"` → `0 lines across 0/278 files`.
- CrossRef: `10.1007/978-3-540-92185-1_74` (*WINE 2008*, 9 CR cites).
- `search_web` checks (`"0806.4344" OR "Approximability and Parameterized Complexity of Minmax Values" "threat point" OR "log(1/"`, `"minmax value" "three-player" "n x k x n" OR "parametric" "zero-sum game" "(1-s)"`): no resolution found (note Eickmeyer–Hansen–Verbin 2012 treats general $n \times n \times n$ constant-additive hardness from planted clique, not $n \times k \times n$ in $(n \log(1/\epsilon))^{O(k)}$).
- **Step-0 clearance (`notes/lit-report-lit-batch-8.md`, `watch-3`, `#775`, `2026-12-21T05:25Z`):** **`CLEAR`** — live OpenAlex `filter=cites:W1769087895` (`HTTP 200`) swept `36/36` citers (`cited=39`), `0` resolutions; `abs/0806.4344.html` `Comments:` clean; `novelty_grep.py` `0/284`; `IIS` `{}`; full `.tex` scan of `arXiv:2610.20422` confirmed `0` overlap with `0806.4344`/games/0–1 matrices; checked `2608.07025`, `2610.15010`, `j.geb.2026.01.006` OA abstracts. Residuals for Gate 2/3: re-check S2, CrossRef, and paywalled VoR `j.geb.2026.01.006`.

## Settlement (`candidate`, `2026-12-21T06:20:00Z`)

- **Answer:** **NO (assuming $\mathsf{P} \ne \mathsf{NP}$), even for $k = 2$** and $\epsilon = 2^{-O(r)}$ ($N = O(r^3 + m)$).
- **Proof:** [`PROOF.md`](PROOF.md) — transfers the 1-parameter bilinear McCormick encoding from `arXiv:2610.20422` via a self-contained **base-$5$ McCormick gap lemma** ($V(u,v) - S(u)^2 \ge \frac{1}{2}\sum 25^i u_i(1-u_i)$) and a **6-copy $\tau = \frac{1}{2}$** exact $\{0, 1\}$ encoding of $\{-3,\dots,3\}$ parametric inequalities from `3-SAT`, producing exact square $N \times N$ $\{0,1\}$ payoff slices $M_0, M_1$ with $v_1^* \le \frac{1}{2}$ (SAT) vs $v_1^* > \frac{1}{2} + \eta^*$ (UNSAT, $\eta^* = 2^{-O(r)}$).
- **Verification:** [`verify.py`](verify.py) (exact zero-float, zero-complex, zero-`ast.Div`, zero-`ast.Pow`; run `.venv/bin/python -B -W error -u targets/hansen-0806.4344-nxkxn-minmax/verify.py` → exit `0`, `PASS`).

## Computational Probe & Structural Hook

- For $k = 2$, $v_1^* = \min_{s \in [0, 1]} \mathrm{val}((1 - s) M_0 + s M_1)$ for two $n \times n$ $0$–$1$ matrices $M_0, M_1$ (a 1-parameter parametric matrix game!).
- Exact `Fraction` probe on $2 \times 2$ $0$–$1$ matrices confirms strict interior global minima occur (e.g., $M_0 = \begin{pmatrix}1&0\\0&1\end{pmatrix}, M_1 = \begin{pmatrix}0&0\\1&0\end{pmatrix}$ gives interior min at $s = 1/3$, and $M_0 = \begin{pmatrix}1&1\\0&0\end{pmatrix}, M_1 = \begin{pmatrix}0&0\\1&1\end{pmatrix}$ gives unique min $1/2$ at $s = 1/2$).
- **Attack hook:** Even for $k = 2$, test whether `val((1-s)M_0 + s M_1) <= t` is solvable in `poly(n, log(1/eps))` OR whether `k = 2` already admits `NP`-hardness when $\epsilon = 2^{-\mathrm{poly}(n)}$ (disproving $(n \log(1/\epsilon))^{O(k)}$ unless $\mathsf{P}=\mathsf{NP}$!). **HIGH-SIGNAL TRANSFER HOOK (Oct 2026):** Boveroux–Carvalho–Lodi–Louveaux, *"On the Complexity of Linear Programs with Parametric Constraint Matrices"* (`arXiv:2610.20422`, Oct 2026 [not cached locally — `arXiv 403`]), prove that minimizing/maximizing the optimal value of a 1-parameter LP with constraint matrix $A + \lambda B$ over a fixed interval is **`NP`-complete**! Check if their reduction transfers directly to $\exists s \in [0, 1], z \in \Delta_n : ((1-s)M_0 + s M_1) z \le t \mathbf{1}$ (and simulate `L`-bit rationals via `O(L)` binary-ladder `0-1` rows/cols!).

## Verdict

Crisp 18.5-year-old algorithmic game theory / optimization complexity open problem (`arXiv:0806.4344`, *WINE 2008*), reducing for $k = 2$ to minimizing the value of a 1-parameter family of $0$–$1$ zero-sum matrix games $(1 - s) M_0 + s M_1$ to precision $\epsilon$ in `poly(n, log(1/eps))` time.
Recommended for `triage` (note: high-signal probe target — either a clean `NP`-hardness reduction for $k=2, \epsilon = 2^{-n}$ or a parametric matrix-game polynomial algorithm!).
