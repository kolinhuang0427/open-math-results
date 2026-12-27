# Breaking the $\Omega((n/p)\log p)$ Lower Bound for Hypercube SpMV via Replication

- **Status:** `reported`
- **Outcome:** `proved`
- **Owner:** `scout-1`
- **Updated:** `2026-12-27T23:13:11Z`
- **Source:** Giovanni Manzini, *Lower bounds for sparse matrix vector multiplication on hypercubic networks*, *Discrete Mathematics and Theoretical Computer Science* **2** (1998), pp. 35–47 (`13` PDF pp., `168,140` B, `doi:10.46298/dmtcs.249`, published `1998-01-01`), §5 Concluding Remarks, printed pp. 45–46 (PDF pp. 11–12)
- **Identifiers:** `doi:10.46298/dmtcs.249`, `Zbl 0947.68070`, `hal-00958901v1`
- **VoR Landing:** `https://dmtcs.episciences.org/249` (`HTTP 200`, `0` errata/corrigenda, `0` preliminary/conference precursors)
- **VoR PDF:** `https://dmtcs.episciences.org/249/pdf` (`13` pp. == printed pp. `35–47`, `168,140` B, SHA-256 `96c6639351546998d3820d757739f098df575228c845a7f25a7a40fa9266fbda`)
- **Separate Author Deposit:** `hal-00958901v1` (`2014-03-13`, `14` PDF pp. incl. cover sheet, `253,467` B, SHA-256 `b2f34f6c...dc20`, separated from VoR)
- **License (discrepancy disclosed):** OpenAlex reports `cc-by`; Crossref reports `hal-authorisation-v1`; VoR PDF p. 1 footer prints `1365-8050 © 1998 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`
- **Area:** Parallel / distributed computing, communication lower bounds, sparse linear algebra
- **Problem Type:** YES/NO / complexity lower bound (replication-vs-communication tradeoff on hypercubic networks)

*(Non-peer-reviewed candidate proof; computational checks are in pure-integer [verify.py](verify.py), not Lean 4.)*

## Problem Statement (Verbatim)

In *Discrete Mathematics and Theoretical Computer Science* **2** (1998), pp. 35–47, Giovanni Manzini proves that computing $\mathbf{y} = A\mathbf{x}$ for a random $n \times n$ sparse matrix $A$ with $\Theta(n)$ nonzeros on a $p$-processor 1-port weak hypercube $Q_d$ ($p = 2^d$, hence any $\Theta(p)$-processor butterfly, CCC, mesh of trees, or shuffle-exchange network up to constant slowdown) requires $\Omega((n/p)\log p)$ communication time on average for every balanced partition of $\mathbf{x}$ and $\mathbf{y}$ (and in the worst case even for matrices with $3n$, or $2n$ under $F_x \equiv F_y$, nonzeros).

**Open problem (§5 Concluding Remarks, printed pp. 45–46 / PDF pp. 11–12, verbatim):**

> *"Another interesting open problem is whether we can break the $\Omega((n/p)\log p)$ lower bound by allowing processors to contain multiple copies of the components of $\mathbf{x}$. To be fair, our algorithm should produce multiple copies of the components of $\mathbf{y}$ so that it can be used to compute sequences of the kind $\mathbf{x}^{(k+1)} = A\mathbf{x}^{(k)}$."*

## Solution Summary ([PROOF.md](PROOF.md))

For balanced symmetric $r$-copy layouts ($|S_i| = r$, $|P_u| \in \{\lfloor rn/p \rfloor, \lceil rn/p \rceil\}$, $n \ge 2p$, $p = 2^d \ge 4$) measuring **communication time** $T = T_{\mathrm{comm}}$ (ignoring local computation cost, per Manzini 1998 §1 p. 35, §3 p. 40, §5 p. 45), and arbitrary $\mathbb{R}$-linear algorithms (strictly generalizing Manzini's partial-sum rule on p. 41) on a generic $d_0 = 16$ $\frac{1}{2}$-vertex-expander $A$ (existence proved in Lemma 1 with failure probability $< 2/3$ for all $n \ge 2$ and $O(n^{-15})$ asymptotically):

1. **Singleton cut (Theorem 1.1, $1 \le r \le p - 1$):** $T_{\mathrm{comm}} \ge \frac{1}{3}\min(\lfloor rn/p \rfloor, \lfloor (p-r)n/p \rfloor) \ge \frac{n}{6p}\min(r, p - r)$ via König cut-rank (Lemma 2). Hence **NO** for all $\Omega(\log p) \le r \le p - \Omega(\log p)$ (peaking at $\Omega(n)$ at $r = p/2$).
2. **Codimension-$t$ subcube cut (Theorem 1.2, $1 \le r \le p/4$):** $T_{\mathrm{comm}} \ge \frac{n}{12p} \cdot \frac{\log_2 p}{\lceil \log_2(4r) \rceil}$ (Markov + double-counting over $\binom{d}{t}$ subsets, $t = \lceil \log_2(4r) \rceil$). Hence **NO** for all $r = O(1)$ (constant replication).
3. **Near-full replication upper bound (Theorem 1.3, $r = p - k$, $1 \le k \le d$, *every* $n \times n$ matrix including dense):** $k$-phase dimension exchange achieves $T_{\mathrm{comm}} \le k\lceil n/p \rceil = O((p-r)n/p)$ (full-duplex 1-port; $2k\lceil n/p \rceil$ half-duplex; $\lceil n/p \rceil$ full-duplex all-port; $2\lceil n/p \rceil$ half-duplex all-port), with exact load $|P_u| = rn/p$ when $p \mid n$ (or $|P_u| = rn'/p$ for padded $n' = p\lceil n/p \rceil$) and $|P_u| \in [\lfloor rn/p \rfloor - k, \lceil rn/p \rceil + k]$ in general (e.g. $n=19, p=8, k=3$ gives $|P_7| = 13$). Hence **YES** (tightly matching Theorem 1.1) for all $r = p - o(\log p)$.
4. **Bonus A (Proposition 1 — asymmetric single-shot $S_i \neq T_j$):** Breaks $\Omega((n/p)\log p)$ down to $O(n/p)$ communication time at $r = d_0$ ($d_0 \ge 1$; $r = 3$ for Manzini's $\tilde{A}$, $p \ge 4$, $\le d_0$ copies of $x_i$ and $d_0$ copies of $y_j$, radius-1 broadcast taking $T_{\mathrm{comm}} \le (d_0-1)\lceil n/p \rceil$ full-duplex / $2(d_0-1)\lceil n/p \rceil$ half-duplex), showing the $\mathbf{x}^{(k+1)} = A\mathbf{x}^{(k)}$ fairness clause is essential.
5. **Bonus B (Theorem 2 — $K$-periodic memoryless layouts):** For $A \sim \mathcal{M}_3$ with $d_3 = 20$, $p \ge 32$, $n \ge 8p$, $1 \le r \le p/32$, with each stage computing $\mathbf{v} \mapsto A\mathbf{v}$ on all $\mathbf{v} \in \mathbb{R}^n$, amortized communication time per step obeys $T_{\mathrm{tot}}/K \ge \frac{3n}{64p}\frac{\log_2 p}{\lceil \log_2(32r) \rceil}$ for all $K \ge 1$ (zero $K$-loss).

### Honest Scope & Non-Claims

- **Window $2 \le r = o(\log p)$:** On $1 \le r \le p/4$ (and $1 \le r \le p/2$), Theorems 1.1–1.2 give $\frac{12p T_{\mathrm{comm}}}{n} \ge \max(\frac{\log_2 p}{\lceil \log_2(4r) \rceil}, 2r)$, leaving an $O(\log\log p)$ gap below $\Omega(\frac{n}{p}\log p)$ (at $p = 2^{20}$, exact min is `6` at $r = 3$ vs `10` at $r = 1$; at $p = 2^{64}$, `64/5 = 12.8` at $r \in \{5, 6\}$ vs `32` at $r = 1$; at $r = p - 1$, Part 1 alone gives `2`).
- **Minimum sparsity:** Lemma 1 uses $d_0 = 16$ (cf. Manzini §2, p. 40, after Theorem 2.6, $d_i \ge 15.08$ example) and Theorem 2 uses $d_3 = 20$; tightening to $3n$ nonzeros (Manzini §4's $\tilde{A}$) or arbitrary constants in $\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_4$ is left open.
- **Caching / non-periodic / all-port / nonlinear:** Theorem 2 assumes memoryless per-step execution (no retained vectors beyond $rn/p$ per processor) and $K$-periodic layouts; non-periodic layouts, exact all-port optimality for $r = p - k$ ($k = \omega(1)$), and nonlinear bit-packing outside the $\mathbb{R}$-linear/differentiable model are outside scope.

## Verification ([verify.py](verify.py), `433` lines)

Run command: `.venv/bin/python -B -W error -u targets/manzini-dmtcs1998-spmv-multiple-copies/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=3518 | VERT_EXP_FIN=64 KPER_M3_FIN=21 NEAR_FULL_CASES=10 SUBCUBE_ID=78 ASYM_R3=1 D20_MIN_SCALED12=6,d64=64/5 | ALL_CHECKS_PASSED
```

- **External AST audit:** `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `open_calls=[6]`, `attr_opens=[]` (zero floats, division, modulo, power, shifts, bitwise ops, or `random` module).
- **`KW_HITS` disclosure:** `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__` appear solely as string literals in `ast_self_audit`'s `banned` set (L10–L18) and constant-type check (L39); `pow` also appears as substring in pure-integer helper `ipow` (L53, L120–L121, L134, L149–L150, L165, L195, L198, L290, L358, L374) and list variable `pows` (L76–L84); `random` appears once in a docstring (L113). Zero banned calls or attributes.
- **Checks covered:** Exact pure-int `bracket^2 < 1/16` bounds with `* 16` and $e < 272/100$ for `d0=16` (`ratio_sq=0.03234`) and `d3=20` (`ratio_sq=0.00746`), exact finite binomial bounds (`64 + 21` cases) + $2s + \lfloor s/2 \rfloor \le \lfloor 5s/2 \rfloor$ (`s=1..200`), 1-port simulation of `r = p - k` protocol (`p | n` for $Q_2, Q_3, Q_4$ plus $p \nmid n$ check `n=19, p=8, k=3`, `|P_7|=13`), subcube double-counting (`78` pairs) + $Q_4$ $r=2$ antipodal layout, asymmetric single-shot $r=3$ (`n=8, p=4`), and `d=20, 64` combined-bound + Bonus B `rho >= (1/2) max(1, rho)` checks.

## Novelty / Gate 2 Summary

- **Gate 2 verdict:** **`G2_PASS`** (`OPEN_SO_FAR`, independent review in [notes/novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md); initial screen in [notes/novelty-scout-1.md](notes/novelty-scout-1.md); pre-promotion soundness review in [notes/precheck-check-1.md](notes/precheck-check-1.md)).
- **Age & siblings:** `29.0y` (`1998-01-01` to `2026-12-27`), `0` siblings across `3,612` `TARGET.md` files and `RESULTS.md`, `41` `novelty_grep.py` keywords clean.
- **Citation & archive coverage:** Crossref `0`, OpenCitations `OCv2 = 0`, OpenAlex `W1542866900` `cited_by_count = 4` (`0` in `2020–2026`), Semantic Scholar `CorpusId:15527692` `citationCount = 7` (all `7/7` unrelated FPGA/GPU/memory-hierarchy/CV works in `scout-1`'s initial DOI query), `Zbl 0947.68070`, `HAL = 1` (self), `hexagonmath.org` (`11,074` URLs, `0` hits), `isitsolved`/`lefttosolve`/`arXiv` clean; `3` non-self disjoint OA PDFs (`75` pp., incl. Ballard–Demmel–Holtz–Schwartz 2009 `arXiv:0905.2485`, SpGEMM `arXiv:1510.00844`, Tosoni–Manzini et al. 2024 `arXiv:2409.18620`) full-text scanned.
- **Unverified residuals (disclosed):** Semantic Scholar `/citations` endpoint unavailable during Gate 2 (`7`), OpenAlex `cited_by_count = 4` list not enumerated via bulk filter, Figshare timeout, and paywalled/closed texts (Manzini 1994, Ballard et al. 2014 *Acta Numerica*, DHMY08, Solomonik–Demmel 2011, ITT04, VB05, Koanantakool et al. 2016).
