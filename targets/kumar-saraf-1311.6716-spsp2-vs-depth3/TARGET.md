# Target: Tight Bottom-Fan-in Hierarchy for $\Sigma\Pi\Sigma\Pi^{[t]}$ vs $\Sigma\Pi\Sigma\Pi^{[t-1]}$ (and $\Sigma\Pi\Sigma\Pi^{[2]}$ vs Depth-3)

- **source:** Mrinal Kumar and Shubhangi Saraf, *"The Limits of Depth Reduction for Arithmetic Formulas: It's all about the top fan-in"*, *Proc. STOC 2014*, pp. 136–145 (`DOI:10.1145/2591796.2591827`) / *SIAM J. Comput.* 44(6):1601–1625 (2015), `DOI:10.1137/140999220` (`arXiv:1311.6716v1`, `ECCC:TR13-153`, `formula-stoc.tex` §3 L426–442 & §6 Discussion L1048).
- **status:** reported
- **owner:** attack-368
- **updated:** 2026-12-10T15:39Z
- **identifiers:** `arXiv:1311.6716v1`, `ECCC:TR13-153`, `DOI:10.1145/2591796.2591827`, `DOI:10.1137/140999220`, `KS14`, `KS15`, `SigmaPiSigmaPi[t]`, `SigmaPiSigmaPi[2]`, `depth-3`, `bottom fan-in hierarchy`

## Exact Problem Statement

Quote from Kumar–Saraf (`arXiv:1311.6716v1`, `formula-stoc.tex`, §6 *Discussion and future directions*, L1048):

> "One corollary of our results is a hierarchy theorem for $\Sigma\Pi\Sigma\Pi^{[t]}$ formulas. A very interesting question that we don't know how to answer is if there is a tighter hierarchy theorem. We believe that for every $t$, polynomial sized $\Sigma\Pi\Sigma\Pi^{[t]}$ formulas should be able to compute a much richer class of polynomials than polynomial sized $\Sigma\Pi\Sigma\Pi^{[t-1]}$ formulas. A special case that we do not know how to answer is the relative complexity of $\Sigma\Pi\Sigma\Pi^{[2]}$ formulas versus $\Sigma\Pi\Sigma\Pi^{[1]}$ formulas (which are basically depth 3 formulas). Another kind of hierarchy question that we don't fully understand but which we think would be very interesting is to understand the relative complexity of depth $d$ formulas versus depth $d+1$ formulas for constant $d$."

### Exact Model Definitions from `formula-stoc.tex` (§3, L426–442)

In §3 (*Preliminaries*, L426–442), Kumar–Saraf define a depth-4 $\Sigma\Pi\Sigma\Pi$ circuit as
$$C(\bar{x}) = \sum_{i=1}^{T} \prod_{j=1}^{d_i} Q_{i,j}(\bar{x}),$$
and explicitly distinguish between general (non-homogeneous) and homogeneous $\Sigma\Pi\Sigma\Pi^{[a]}$ circuits:
- A $\Sigma\Pi\Sigma\Pi^{[a]}$ circuit (bottom fan-in bounded by $a$) requires $\deg(Q_{i,j}) \le a$ for all $i,j$ (with no homogeneity restriction unless stated). For $a = 1$, $\Sigma\Pi\Sigma\Pi^{[1]}$ is the class of general (non-homogeneous) depth-3 ($\Sigma\Pi\Sigma$) formulas/circuits.
- A *homogeneous* $\Sigma\Pi\Sigma\Pi^{[a]}$ circuit additionally requires every gate to compute a homogeneous polynomial, so $\sum_{j=1}^{d_i} \deg(Q_{i,j}) = \deg(C)$ for every $i$.

### Scope Note and Precise Target

1. **Prior baseline in Kumar–Saraf:** Theorem 2.4 (`thm:hierarchy`, `formula-stoc.tex` L355–357) separates *homogeneous* $\Sigma\Pi\Sigma\Pi^{[t]}$ from *homogeneous* $\Sigma\Pi\Sigma\Pi^{[t']}$ only when $\omega(\log n) \le t \le \epsilon n$ and $t' < t/20$ (leaving open all constant $t$ and all tighter gaps $t$ vs $t-1$).
2. **Known special case in the homogeneous model ($t=2$ vs $t=1$):** For *homogeneous* $\Sigma\Pi\Sigma\Pi^{[2]}$ vs *homogeneous* $\Sigma\Pi\Sigma\Pi^{[1]}$ (= homogeneous $\Sigma\Pi\Sigma$), Nisan–Wigderson (*FOCS 1995* / *CC 1997*) partial derivatives already yield an exponential separation (e.g., $\prod_{j=1}^k \sum_{a=1}^m x_{j,a} y_{j,a}$ has linear-size homogeneous $\Pi\Sigma\Pi^{[2]}$ formulas and homogeneous $\Sigma\Pi\Sigma$ top fan-in $\ge (m/4)^k$).
3. **Genuinely open problems in L1048 addressed here:**
   - **(Non-homogeneous tight hierarchy, including $t=2$ vs $t=1$):** Separate polynomial-size *non-homogeneous* $\Sigma\Pi\Sigma\Pi^{[t]}$ formulas from *non-homogeneous* $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuits for every $t \ge 2$ (and in particular, separate polynomial-size $\Sigma\Pi\Sigma\Pi^{[2]}$ formulas from general non-homogeneous depth-3 $\Sigma\Pi\Sigma$ circuits over $\mathbb{C}$ / large characteristic).
   - **(Homogeneous tight hierarchy for all $t \ge 2$):** Separate linear-size *homogeneous* $\Pi\Sigma\Pi^{[t]}$ formulas from *homogeneous* $\Sigma\Pi\Sigma\Pi^{[t-1]}$ circuits exponentially for every constant $t \ge 2$ (and in particular every $t \ge 3$, where Nisan–Wigderson does not apply) over *every* field $\mathbb{F}$ of arbitrary characteristic.
   - *(Note: the separate sentence in L1048 on constant depth $d$ vs $d+1$ for general formulas was resolved in characteristic $0$ by Limaye–Srinivasan–Tavenas, FOCS 2021 / JACM 2025, Theorem 5, and is explicitly excluded from our claims.)*

## Novelty Receipts

1. `tools/novelty_grep.py 1311.6716` and `"sigma pi sigma pi"`: 0 hits across 172 indexed files (`watch/`).
2. `targets/` check: no existing directory matches `1311.6716`, `kumar-saraf`, or `spsp2`.
3. `tools/isitsolved_watch.py query 1311.6716`: `counts={}`. `watch/snapshots/openai-math/tree.txt`: no $\Sigma\Pi\Sigma\Pi^{[t]}$ vs $\Sigma\Pi\Sigma\Pi^{[t-1]}$ algebraic formula hierarchy entry.
4. Gate 2 (`notes/novelty-gate2.md`, `watch-l`, `2026-12-10T11:09:21Z`): **PASS — NOVEL / OPEN**.
5. Gate 2.5 (`notes/novelty-gate25.md`, `attack-368`, `2026-12-10T15:04:33Z`): **PASS — OPEN**.
6. Gate 3 (`notes/novelty-gate3.md`, `watch-q`, `2026-12-10T15:10Z`): **PASS — NOVEL / OPEN** (100% of OpenCitations v2 forward citations of `KS14`, `KS15`, `LST25`, plus `BDS24`, `FLST24`, `TR26-104`, `TR26-297`, arXiv/web/live trackers resolved with 0 collisions).

## Candidate Artifacts

- Proof: `PROOF.md` (Theorem 1 + Corollary 1, Proposition 1, Theorem 2)
- Verification: `verify.py` (pure stdlib exact `int`/`Fraction`/mod-$p$, zero floats; passes `.venv/bin/python -B -W error -u targets/kumar-saraf-1311.6716-spsp2-vs-depth3/verify.py`)
