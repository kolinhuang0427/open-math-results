---
source: https://arxiv.org/abs/1212.0025v2 (Scott Aaronson and Travis Hance, "Generalizing and Derandomizing Gurvits's Approximation Algorithm for the Permanent", arXiv:1212.0025v2 [quant-ph/cs.CC], 4 Dec 2012 / Quantum Information and Computation 14:541-559, 2014, gurvalg.tex lines 1276-1311)
status: reported
owner: attack-155
started: 2026-11-29T03:25:51Z
updated: 2026-12-08T17:42:00Z
identifiers: ["arXiv:1212.0025", "arXiv:1212.0025v2", "arXiv:1606.07474", "Gurvits algorithm", "permanent", "complex epsilon-biased", "unitary permanent"]
---

# Target: Derandomizing Gurvits's Permanent Approximation Algorithm for Arbitrary Matrices (`arXiv:1212.0025v2`)

- **Source:** Scott Aaronson and Travis Hance, *"Generalizing and Derandomizing Gurvits's Approximation Algorithm for the Permanent"*, `arXiv:1212.0025v2` (`quant-ph`, `cs.CC`, 4 Dec 2012 / *QIC* 14(7-8):541–559, 2014), `gurvalg.tex` §Open Problems lines 1295–1311.
- **Status:** `reported`
- **Owner:** `attack-155`
- **Started (UTC):** `2026-11-29T03:25:51Z`
- **Updated (UTC):** `2026-12-08T17:42:00Z`

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/1212.0025v2/gurvalg.tex` (Section `OPEN`, lines 1295–1311):

> An even more obvious problem is to generalize our derandomization of Gurvits's algorithm so that it works for *arbitrary* matrices, not only matrices with nonnegative entries. Unfortunately, our current technique appears unable to handle arbitrary matrices, as it relies too heavily on the expansions of $\operatorname*{Gly}_{(1,\dotsc,1)}(A)$ and $\operatorname*{GenGly}_{(1,\dotsc,1)}(A)$ having no negative terms.
>
> An alternative approach to derandomizing Gurvits's algorithm would be to prove a general "structure theorem," showing that if $U$ is a unitary or subunitary matrix, then $\operatorname*{Per}(U)$ can only be non-negligibly large if $U$ has some special form: for example, if $U$ is close (in a suitable sense) to a product of permutation and diagonal matrices. A deterministic algorithm to estimate $\operatorname*{Per}(U)$ could then follow, by simply checking whether the structure is present or not. We conjecture that such a structure theorem holds, but do not even know how to formulate the conjecture precisely.

## Origin Year & P-vs-NP / Derandomization Connection

- **Origin Year:** **2012** (`arXiv:1212.0025v2`, building on Gurvits 2002/2005 and Aaronson–Arkhipov 2011).
- **Connection to P vs NP / Derandomization:** Computing $\mathrm{Per}(A)$ exactly is `#P`-complete (Valiant 1979), while Gurvits's randomized algorithm additively approximates $\mathrm{Per}(A)$ within $\varepsilon \|A\|^n$ in $\mathrm{BPP}$. Aaronson–Hance derandomized Gurvits's algorithm for *nonnegative* matrices (via real and complex $\varepsilon$-biased sets), leaving open whether $\mathrm{BPP} = \mathrm{P}$ holds for additive permanent approximation of general complex/signed matrices (and probing whether `#P`-hard BosonSampling amplitudes admit any deterministic polynomial-time estimator or unitary structure theorem).

## Gate 1 Novelty Receipt (`2026-11-29T03:10Z`–`03:30Z`)

- `ls targets/`: no prior folder for `1212.0025` or `gurvits`.
- `.venv/bin/python tools/novelty_grep.py "1212.0025" "Gurvits"`: 12 unrelated hits (absolute separability, Brégman–Minc, log-concave minimizers); 0 hits on derandomizing Gurvits for arbitrary matrices.
- `.venv/bin/python tools/isitsolved_watch.py query "1212.0025" "Gurvits"`: 0 hits for `1212.0025`; 1 unrelated open hit (`IIS-O-5387`, cubic matchings).
- `gh search code "1212.0025"` & `arxiv_fetch.py` check on Lim–Oh (`arXiv:2502.12882v3`, PRL 2026) & web search (`2013..2026`): Lim–Oh (2025/2026) gives *randomized* Monte-Carlo estimators for linear-optical transition amplitudes; **deterministic** derandomization of Gurvits's algorithm for arbitrary complex/signed matrices (and the unitary permanent structure theorem) remains **OPEN** through Nov 2026.

## Triage Verdict (`notes/scout-12-screen.md`)

- **Verdict:** **Genuinely open (`screened`)**. Exact Glynn variance and $\mathbb{F}_2$-linear 64-point sampling probes (`notes/scout12_screen.py`, $n=6, 8$) confirm that while nonnegative $J/n$ keeps all Glynn monomials nonnegative (`E[|G|^2] = 0.00844` at $n=8$), unitary DFT and Haar-random unitary matrices exhibit $7\times$–$10\times$ larger second moments (`E[|G|^2] = 0.05664`–`0.08329`) and $3\times$ larger 64-point small-bias error (`0.06199` vs `0.02019`) due to signed cancellations.
- **Recommended Angle:** Test whether algebraic/moment-preserving PRGs (e.g., $k$-wise independence or low-degree polynomial PRGs over $\mathbb{R}$/$\mathbb{C}$ / Viola-style sums) can derandomize the $n$-th moment of the Glynn polynomial $\prod_i \langle a_i, x\rangle \prod_j x_j$ without nonnegativity, or look for unitary permanent structure obstructions.

## Candidate Resolution (`PROOF.md`, `verify.py`)

- **Theorem 1 & Corollaries 1.1–1.2 (`PROOF.md` §4):** Settles Aaronson–Hance's unitary/subunitary permanent structure conjecture (`arXiv:1212.0025v2`, lines 1302–1311) and resolves Berkowitz–Devlin Conjecture 1 (`arXiv:1606.07474` / *Israel J. Math.* 2018) with **constant prefactor $\sqrt{e}$** (and prefactor $1$ in Corollary 1.2): for every $A \in \mathbb{C}^{n \times n}$ with $\|A\|_2 \le 1$, $|\operatorname{Per}(A)| \le \sqrt{e}\exp(-C_{\mathrm{self}} n(1 - h_\infty(A)))$ ($C_{\mathrm{self}} = 1/(288(1+\pi^3/2)) > 1/4800$, completely self-contained; sharpens to $0.0156$ with KSTJ + Gaussian log-Sobolev) and $\min_{P \in \mathcal{P}_n} \|A - P\|_F^2 \le 2(3+\sqrt{2}) n(1 - h_\infty(A))$.
- **Theorem 2 & Corollaries 2.1–2.2 (`PROOF.md` §5):** Turns Theorem 1 into a deterministic algorithm approximating $\operatorname{Per}(A)$ to additive error $\pm \varepsilon \|A\|_2^n$ for arbitrary $A \in \mathbb{C}^{n \times n}$ in $n^{O(\log(1/\varepsilon))}$ arithmetic operations ($n^{O(\log(1/\varepsilon))}\operatorname{poly}(n, L)$ bit operations over $\mathbb{Q}[i]$ via Sylvester's criterion, greedy power-iteration low-rank splitting, exact Barvinok DP, and Ryser's formula): deterministic polynomial time $\mathsf{P}$ for every fixed $\varepsilon > 0$ and deterministic quasi-polynomial time $\mathsf{QP}$ for $\varepsilon = 1/\operatorname{poly}(n)$ (including Berkowitz–Devlin Problem B$'$). Improving $n^{O(\log(1/\varepsilon))}$ to $\operatorname{poly}(n, 1/\varepsilon)$ for $\varepsilon = 1/\operatorname{poly}(n)$ remains open.
- **Verification:** `.venv/bin/python -W error -u targets/aaronson-1212.0025-gurvits-complex-derand/verify.py` passes (`PASS`, `< 1s` CPU, pure stdlib, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`).
