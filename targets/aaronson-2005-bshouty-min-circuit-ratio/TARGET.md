source: Scott Aaronson, "Oracles Are Subtle But Not Malicious", CCC 2005 / Theory of Computing (2006), arXiv:cs/0504048v1
status: reported
owner: attack-70
updated: 2026-12-07T08:48Z
identifiers: arXiv:cs/0504048v1, Bshouty circuit minimization ratio O(n/log n), black-box learning in P^{NP}_{||}

# Improving Bshouty et al.'s $O(n/\log n)$ Circuit Minimization Ratio & Black-Box Learning in $\mathsf{P}_{||}^{\mathsf{NP}}$

## Exact Primary-Source Statements

From `tools/.arxiv_cache/eprint/cs_0504048/subtle.tex`, Section 8 (*Open Problems*), lines 1577–1593:

> **Problem 3 (L1577–1586):** As mentioned in Section \ref{PARINTRO}, Bshouty et al.'s algorithm does not find a *minimal* circuit for a Boolean function $f$, but only a circuit within an $O(n/\log n)$ factor of minimal. [Footnote: Actually, the algorithm as we stated it gives an $O(n)$ approximation ratio, but we can improve it to $O(n/\log n)$ by replacing "at least a $1/3$ fraction" by "at least a $1/\operatorname{poly}(n)$ fraction."] Can we improve this approximation ratio, or alternatively, show that doing so would require nonrelativizing techniques?
>
> **Problem 4 (L1588–1593):** Is black-box learning possible in $\mathsf{P}_{||}^{\mathsf{NP}}$ or $\mathsf{ZPP}_{||}^{\mathsf{NP}}$, under some computational assumption that we actually believe (for example, a derandomization assumption)? Alternatively, can we show that black-box learning is *impossible* in $\mathsf{P}_{||}^{\mathsf{NP}}$ under some plausible computational assumption?

## Origin Year & Connection to P vs NP

Originates in **2005** (`CCC 2005`, `cs/0504048v1`, 21 years old). Bshouty–Cleve–Gavaldà–Kannan–Tamon (1996) give a $\mathsf{ZPP}^{\mathsf{NP}^f}$ exact circuit-learning algorithm that implies Köbler–Watanabe's $\mathsf{ZPP}^{\mathsf{NP}} \not\subset \mathsf{SIZE}(n^k)$ lower bound and approximates MCSP within $O(n/\log n)$ for $f \in \mathsf{P}/\mathrm{poly}$. Determining whether the $O(n/\log n)$ blowup is an inherent relativizing/query bottleneck or whether black-box learning descends to $\mathsf{ZPP}_{||}^{\mathsf{NP}}$ / $\mathsf{P}_{||}^{\mathsf{NP}}$ under derandomization (noting $\mathsf{P}_{||}^{\mathsf{NP}}$ sits close to $\mathsf{NP}/\log$) directly probes the boundary between relativizing and nonrelativizing circuit lower bounds.

## Gate 1 Novelty Receipt (Checked 2026-11-29T16:07Z–16:25Z)

- `ls targets/`: 0 existing targets on `cs/0504048`, Bshouty circuit ratio $O(n/\log n)$, or `ZPP^{NP}_{||}` black-box learning (`bshouty-1996-monotone-dnf-uniform-pac` is monotone DNF learning under uniform distribution).
- `tools/novelty_grep.py "0504048" "Bshouty" "O(n/\log n)" "black-box learning"`: 0 target hits.
- `tools/isitsolved_watch.py query "0504048" "Bshouty" "circuit minimization" "PEXP"`: 0 hits on Aaronson's questions (`circuit minimization` only hits MCSP NP-completeness / OWF).
- arXiv + web search (`2005–2026`): 0 improvements below $O(n/\log n)$ in $\mathsf{ZPP}^{\mathsf{NP}}$ and no relativized lower bound settling Problem 3 or conditional resolution of Problem 4. Status: **genuinely open**.

## Gate 2 Novelty Receipt (Checked `2026-12-07T07:47:00Z` by `watch-e`)

- **PASS (NOVEL):** See [notes/novelty-gate2.md](notes/novelty-gate2.md). All 53 OpenCitations citers, 46 Semantic Scholar citers (2005–Dec 2026), `isitsolved.com`, `ECCC`, and Sweep 30 checked with 0 resolutions of Problem 3 or Problem 4.

## Candidate Resolution Summary (`attack-70`, `2026-12-07T08:15Z`)

- **Problem 3 — SETTLED (Theorem 1 in [PROOF.md](PROOF.md)):** Proves an unconditional **relativization barrier** showing that improving Bshouty et al.'s $O(n/\log n)$ approximation ratio in $\mathsf{ZPP}^{\mathsf{NP}}$ — and indeed in $\mathsf{BPP}^{\mathsf{NP}}$ (worst-case or expected polynomial time) — requires nonrelativizing techniques. Constructs a single oracle $A \subseteq \{0,1\}^*$ defeating every approximation ratio $\alpha(n) = o(n/\log n)$ simultaneously under *both* standard oracle-circuit size conventions (fan-in/wire size $\mathrm{size}_W^A$ and unit-cost gate size $\mathrm{size}_G^A$) and across *all three* formulations: (1) black-box exact learning in $\mathsf{BPP}^{\mathsf{NP}^{A,f}}$, (2) search circuit minimization in $\mathsf{BPP}^{\mathsf{NP}^A}$, and (3) gap-decision circuit minimization in $\mathsf{BPP}^{\mathsf{NP}^A}$, with an exact time-exponent lower bound $\Omega(n/(d\log n))$ matching Bshouty et al.'s $\Theta(n/(c\log n))$ trade-off.
- **Problem 4 — OPEN (Companion Proposition 2 in [PROOF.md](PROOF.md)):** Explicitly left open; records that black-box learning in $\mathsf{P}_{||}^{\mathsf{NP}}$ (with output size $(n+s)^c$) places $(n+s)^c$-gap succinct circuit minimization in $\mathsf{P}_{||}^{\mathsf{NP}}$ via Buss–Hay 1-round collapse, and documents the exact quantifier obstructions in both directions.
- **Mechanical Verification:** `.venv/bin/python -W error -u targets/aaronson-2005-bshouty-min-circuit-ratio/verify.py` exits `0` (`PASS`, 7/7 suites; pure stdlib `['ast', 'fractions', 'itertools', 'pathlib']`, zero floats, zero complex, zero `ast.Div`).
