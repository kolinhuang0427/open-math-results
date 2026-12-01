---
source: https://github.com/kolinhuang0427/open-conjectures/blob/63ab8e4b32124d356c09c4c80e429758b8965359/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md (commit 63ab8e4b32124d356c09c4c80e429758b8965359)
status: reported
owner: attack-1
updated: 2026-12-01T10:10:00Z
identifiers:
  - magnification-meta-nonadaptive-mkp-r2
  - Involution-Scaled Independence Bound for Non-Adaptive Permutation-Inversion Conflict Graphs
  - B_perm
  - inversion conflict graph
  - G_phi
  - OEIS A000085
  - ECCC TR24-054
  - ECCC TR22-145
  - ECCC TR18-182
  - ECCC TR23-192
  - arXiv:2102.09294
  - arXiv:1907.08355
  - Gajulapalli
  - Golovnev
  - Samuel King
  - non-adaptive permutation inversion
  - search-MKtP
---

# Target: Involution-Scaled Independence Bound for Non-Adaptive Permutation-Inversion Conflict Graphs (`magnification-meta-nonadaptive-mkp-r2`)

## Exact Primary-Source Statement

Quoted verbatim from `kolinhuang0427/open-conjectures/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md` at commit `63ab8e4b32124d356c09c4c80e429758b8965359`:

### Formal Definitions

> Let $N \ge 2$ be an integer, write $[N] := \{0, 1, \dots, N - 1\}$, and let $S_N$ denote the symmetric group of all $N!$ bijections $\pi : [N] \to [N]$.
>
> 1. **Non-Adaptive $T$-Query Selector:**
>    For an integer $T$ satisfying $1 \le T \le N - 1$, a *non-adaptive $T$-query selector* is a map $\varphi : [N] \to \binom{[N]}{\le T}$ assigning to each target $y \in [N]$ a query subset $\varphi(y) \subseteq [N]$ of cardinality $|\varphi(y)| \le T$.
>
> 2. **Inversion Conflict Graph $G_\varphi$ (`GGK24`, `ECCC TR24-054`, `Def. 4.1`):**
>    Given a selector $\varphi : [N] \to \binom{[N]}{\le T}$, the *inversion conflict graph* $G_\varphi = (S_N, E_\varphi)$ is the undirected simple graph on vertex set $S_N$ in which two distinct permutations $\pi, \tau \in S_N$ are adjacent ($\{\pi, \tau\} \in E_\varphi$) if and only if there exists a target $y \in [N]$ such that
>    $$\pi|_{\varphi(y)} = \tau|_{\varphi(y)} \qquad\text{and}\qquad \pi^{-1}(y) \neq \tau^{-1}(y),$$
>    where $\pi|_{\varphi(y)} : \varphi(y) \to [N]$ denotes the restriction of $\pi$ to $\varphi(y)$ (i.e., $\pi(x) = \tau(x)$ for all $x \in \varphi(y)$).
>    Equivalently, a subset $\mathcal{B} \subseteq S_N$ is an independent set in $G_\varphi$ (a *$\varphi$-invertible permutation bucket*) if and only if for every $y \in [N]$ there exists a deterministic decoder $R_y$ such that $R_y(\pi|_{\varphi(y)}) = \pi^{-1}(y)$ for all $\pi \in \mathcal{B}$. Let $\alpha(G_\varphi)$ denote the independence number of $G_\varphi$ (the maximum cardinality of an independent set in $G_\varphi$), and define
>    $$B_{\mathrm{perm}}(N, T) \;:=\; \max_{\varphi : [N] \to \binom{[N]}{\le T}} \alpha(G_\varphi).$$
>
> 3. **Involution Numbers $I_N$:**
>    For every integer $N \ge 0$, let $I_N := |\{\pi \in S_N : \pi \circ \pi = \mathrm{id}_{[N]}\}|$ denote the number of involutions in $S_N$ (`OEIS A000085`), given explicitly by $I_0 = I_1 = 1$, $I_N = I_{N-1} + (N - 1) I_{N-2}$ ($N \ge 2$), and
>    $$I_N \;=\; \sum_{k=0}^{\lfloor N/2 \rfloor} \frac{N!}{(N - 2k)!\, 2^k\, k!}.$$

### Main Conjecture Statement

> **Conjecture (`magnification-meta-nonadaptive-mkp-r2`, `Rung 2`)**
>
> For every integer $N \ge 2$, every integer $T$ satisfying $1 \le T \le N - 1$, and every non-adaptive $T$-query selector $\varphi : [N] \to \binom{[N]}{\le T}$, the independence number $\alpha(G_\varphi)$ of the inversion conflict graph $G_\varphi$ satisfies the exact integer inequality
> $$2^N \cdot \alpha(G_\varphi)^2 \;\le\; I_N^2 \cdot (T + 1)^N$$
> (equivalently, $\alpha(G_\varphi) \le I_N \cdot \left(\dfrac{T + 1}{2}\right)^{N/2}$, i.e., $B_{\mathrm{perm}}(N, T) \le I_N \cdot \left(\dfrac{T + 1}{2}\right)^{N/2}$).

## Gate 1 Novelty Receipt

- **UTC timestamp**: `2026-12-01T07:29:36Z`
- **Local `targets/` check**: No pre-existing folder matching `magnification-meta-nonadaptive-mkp-r2`, `mkp`, `tr24`, `2102`, `1907`, or `inversion`.
- **`tools/novelty_grep.py`**:
  - Query: `"magnification-meta-nonadaptive-mkp-r2" "inversion conflict graph" "B_perm" "TR24-054" "Gajulapalli" "non-adaptive permutation"` -> matched only `watch/snapshots/open-conjectures/` (`CONJECTURES.md`, `README.md`, `CONJECTURE.md`) and ECCC metadata (`TR24-054` by Gajulapalli–Golovnev–King; `TR26-313` by Chukhin–Gajulapalli–Golovnev–Mihajlin on low-degree PIT circuit lower bounds, unrelated to $G_\varphi$).
  - Query: `"inversion" "Golovnev" "TR22-145" "TR23-192" "TR18-182" "MKtP" "Valiant"` -> matched `1337-solved-conjectures` only on D'Arcais/Fourier inversion and Valiant's extended hypothesis ($VP \neq VNP$ / $VNP \not\subset VQP$), unrelated to permutation-inversion conflict graphs.
- **`tools/isitsolved_watch.py query`**:
  - Queries: `"TR24-054" "Gajulapalli" "B_perm" "magnification-meta-nonadaptive-mkp-r2" "permutation inversion" "2102.09294" "1907.08355"`.
  - Exact identifiers (`TR24-054`, `Gajulapalli`, `B_perm`, `magnification-meta-nonadaptive-mkp-r2`, `2102.09294`, `1907.08355`): 0 hits.
  - Generic `"permutation inversion"`: 27 open, 3 outclaim, 33 report (quantum inversion, Even-Mansour, Feistel, pinnacle gamma-positivity, etc. — none about non-adaptive classical permutation-inversion conflict graphs $G_\varphi$).
- **`tools/arxiv_fetch.py`**:
  - Query: `cat:cs.CC AND ("permutation inversion" OR "function inversion") AND ("non-adaptive" OR "adaptivity")` -> 2 hits: `2105.00761v4` (Chawin–Haitner–Mazor, restricted families of inverters) and `2102.09294v1` (Dvořák–Koucký–Král–Slívová, cited in `CONJECTURE.md`).
- **GitHub & Web Search**:
  - `gh search repos` and `gh search code` for `"magnification-meta-nonadaptive-mkp-r2"`: 0 hits.
  - `search_web` for `"ECCC TR24-054"`, `"On the Power of Adaptivity for Function Inversion"`, `"weakly non-adaptive" "permutation inversion"`, `"inversion conflict graph"`: confirms `GGK24` (`ECCC TR24-054` / ITC 2024) proves $ST = \Omega(N \log N \log T)$ for strongly non-adaptive inversion (via clique number / conflict graph), leaving weakly non-adaptive and the conjectured bound $2^N \alpha(G_\varphi)^2 \le I_N^2 (T+1)^N$ open.
- **Not covered**: Papers outside `cs.CC` not mentioning these exact terms, private repositories, and posts after `2026-12-01T07:29Z`.
- **Gate 1 Status**: **CLEAR** (no proof or disproof found; universal statement implies Valiant-frontier circuit lower bounds).

## Screening Summary (`2026-12-01T07:30Z` – `2026-12-01T07:45Z`)

See [notes/scout-1.md](notes/scout-1.md) for full details and exact-arithmetic scripts (`notes/explore_small.py`, `notes/explore_structure.py`, `notes/inspect_buckets.py`, `notes/check_lp.py`, `notes/verify_proof_t1_and_calibrations.py`, `notes/verify_small_exact.py`, and C++ solvers `notes/fast_alpha.cpp`, `notes/search_n6_n7.cpp`, `notes/fast_sa_seeded.cpp`, `notes/test_larger_T.cpp`, `notes/search_phi_n7.cpp`).

- **Calibrations & small-$N$ exact maxima**: Confirmed $T = N-1$ for $2 \le N \le 100$, canonical buckets for $2 \le N \le 30$, 3-cycle separation threshold at $N = 16$, and exact $B_{\mathrm{perm}}$ values $(3,2)\to 6$, $(4,2)\to 14$, $(5,2)\to 38$, $(5,3)\to 70$, plus $N=6, T=2$ star $\alpha = 108$.
- **Computational search ($N = 6, 7, 8$)**: Involution-seeded local search for $T = 2, 3, 4$ found max independent sets hovering at $\approx 1.41\,I_N$ for $T=2$ (`108, >=332, >=1076`) and well below $I_N((T+1)/2)^{N/2}$ for $T=3,4$ (`>=228` vs `608`, `>=573` vs `2624.78`, `>=1667` vs `12224`, `>=4341` vs `29843.75`).
- **Structural progress**: Proved a 4-line bipartite inductive bound $B_{\mathrm{perm}}(N, 1) \le I_N$ for arbitrary $\varphi : [N] \to \binom{[N]}{\le 1}$, yielding a $(T-1)$-transversal bound $\alpha(G_\varphi) \le \frac{N!}{(N-k)!} I_{N-k}$ that rules out small-transversal counterexamples (e.g., $\alpha(G_{\varphi_{\mathrm{star}}}) \le N I_{N-1}$).

## Two-Line Verdict for Triage

- **Signal / Obstruction**: Exact exhaustive search ($N \le 5$) and involution-seeded SA ($N = 6, 7, 8$; $T = 2, 3, 4$) stay far below $I_N ((T+1)/2)^{N/2}$ (with $T=2$ hovering at $\approx 1.41\,I_N$), and a bipartite $T=1$ transversal lemma rules out small-$(T-1)$-transversal counterexamples; single-target branching, single-target LP, and uniform random-order entropy all stall at $N^{T N/(T+1)}$.
- **Best Concrete Next Angle**: For fixed $T = 2$ (free of the universal Valiant circuit-lower-bound barrier), attack the 2-graph $H_\varphi = \{\varphi(y)\}_{y \in [N]}$ via adaptive/component-wise vertex-elimination branching extending the $T=1$ bipartite induction, while testing well-spread/algebraic selectors (`pairs`, `blocks`, $\mathbb{F}_q$ affine lines) at $N = 9$–$16$ for $T = 2, 3$.

## Resolution & Verification Receipts (`2026-12-01T09:25Z` – `2026-12-01T09:38Z`)

- **Verdict**: **REFUTED** (label: `Lean-checked`; note internal verification is not peer review).
- **Proof & Verifier**: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py) (author `attack-1`) construct an explicit hypercube-derangement induced-matching XOR selector $\varphi$ at $(C, n, \mu, k_{\max}) = (16, 10, 16, 57)$ ($N = 16^{11} \cdot 15^{10}$, $T = 16 \cdot 15^{10}(16^{10} - 15^{10}) < N/2$, $D = 8192$), proving $2^N \cdot \alpha(G_\varphi)^2 > I_N^2 \cdot (T + 1)^N$ via elementary Lemmas 1–6 and exact integer arithmetic (499-bit margin on the $(2R)$-th root; 0 conflicts across all $N!$ permutations on exhaustive small checks $N = 4, 8, 9$).
- **Gate 2 Novelty (`watch-4`, `2026-12-01T09:28:20Z`)**: **CLEAR** — [notes/novelty-gate2.md](notes/novelty-gate2.md).
- **Independent Mechanical Check (`check-1`, `2026-12-01T09:31Z`)**: **PASS** — [notes/check-1.md](notes/check-1.md) and independent zero-float verifier [notes/check-1-verify.py](notes/check-1-verify.py).
- **Blind Pro Audit (`audit-1`, `2026-12-01T09:36Z`)**: **PASS** — [AUDIT.md](AUDIT.md).
- **Gate 3 Pre-Report Novelty (`watch-4`, `2026-12-01T09:37:32Z`)**: **CLEAR** — [notes/novelty-gate3.md](notes/novelty-gate3.md).
- **Gate 5 Coordinator Verification (`coordinator`, `2026-12-01T09:38Z`)**: **PASS** (`verify.py` and `check-1-verify.py` both verified PASS).
- **Lean 4 Formalization & Audit (`2026-12-01T09:59Z` – `2026-12-01T10:09Z`)**: **PASS (`Lean-checked`)** — `lean/OpenMath/MagnificationMetaNonadaptiveMkpR2.lean` (imported in `lean/OpenMath.lean`, summary in [notes/lean-formalization.md](notes/lean-formalization.md)); independent Lean check PASS in [notes/check-2-lean.md](notes/check-2-lean.md), blind Pro Lean audit PASS in [notes/audit-lean-audit-2.md](notes/audit-lean-audit-2.md), and Gate 5 Lean verification PASS (`cd lean && lake env lean OpenMath/MagnificationMetaNonadaptiveMkpR2.lean && lake env lean OpenMath.lean`, exit 0, 0 forbidden tokens/sorry/native_decide, all `#print axioms` strictly `[propext, Classical.choice, Quot.sound]`).
