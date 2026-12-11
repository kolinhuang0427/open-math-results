# Target: Gál–Koucký–McKenzie (2005) — Are Incremental Branching Programs as Powerful as Unrestricted Branching Programs for GEN?

- **Status**: reported
- **Owner**: attack-383
- **Started (UTC)**: 2026-12-11T00:48:32Z
- **Updated (UTC)**: 2026-12-11T01:26:30Z
- **Source**: Anna Gál, Michal Koucký, and Pierre McKenzie, *"Incremental branching programs"*, ECCC TR05-136 (2005), Abstract (p. 1) and §3.3 (p. 6); journal version *Theory of Computing Systems* 43(2):159–184 (2008), `doi:10.1007/s00224-007-9049-y`.
- **Identifiers**: ECCC TR05-136, doi:10.1007/s00224-007-9049-y, Gál, Koucký, McKenzie, incremental branching programs, GEN, L vs P, `cat:cs.CC`.

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr05-136.txt`, Abstract, lines 18–22 (p. 1):

> *"We show several exponential lower bounds for variants of our model although we are unable to prove any strong lower bounds for the most general variant of incremental branching programs. Some of our techniques also yield exponential lower bounds without the incrementality restriction, under some other conditions. It remains open if incremental branching programs are as powerful as unrestricted branching programs for GEN problems."*

**Definitions** (`tr05-136.txt`, §2.1–2.2 & §3.3, pp. 3–6):
- An instance of $n\text{-}\mathrm{GEN}$ is a function $g : [n] \times [n] \to [n]$ represented as a set of triples $T^g = \{(i, j, k) : g(i, j) = k\}$, written $i * j = k$. The closure $\langle \{1\} \rangle_{T^g}$ is the smallest subset of $[n]$ containing $1$ and closed under $g$. The instance is *positive* iff $n \in \langle \{1\} \rangle_{T^g}$.
- An $n$-way (deterministic or nondeterministic) branching program $P$ for $n\text{-}\mathrm{GEN}$ has edge labels $i * j = k$ (or unlabeled edges in the nondeterministic case). For each node $u$, let $\mathrm{paths}(u)$ be all graph-theoretic paths from the root to $u$, and let $\mathrm{genpaths}(u)$ be all *consistent* paths (never labeling the same pair $(i, j)$ with two different values $k_1 \neq k_2$) from the root to $u$. Writing $T^\pi$ for the triples appearing on $\pi$, define:
  $$A(u) = \bigcap_{\pi \in \mathrm{paths}(u)} \langle \{1\} \rangle_{T^\pi}, \qquad A_{\mathrm{GEN}}(u) = \bigcap_{\pi \in \mathrm{genpaths}(u)} \langle \{1\} \rangle_{T^\pi}.$$
- (Definition 3.4) $P$ is *(semantic) incremental* if for every edge leaving $u$ labeled $i * j = k$, we have $\{i, j\} \subseteq A_{\mathrm{GEN}}(u)$. $P$ is *syntactic incremental* if $\{i, j\} \subseteq A(u)$ for every such edge.
- Note that the problem asks whether (syntactic or semantic, deterministic or nondeterministic) incremental branching programs suffer a superpolynomial (or exponential) blowup relative to unrestricted $n$-way branching programs on $n\text{-}\mathrm{GEN}$ or on its natural subproblems (such as the $\mathsf{NL}$-complete $\mathrm{GEN}(2\mathrm{rows})$ or $\mathsf{L}$-complete $\mathrm{GEN}(1\mathrm{row})$, or restricted instances where $\mathrm{GEN}$ admits small unrestricted BPs — e.g., $n\text{-}\mathrm{GEN}$ restricted to groups/quasigroups/layered graphs!).

## Origin Year & Complexity Connection

- **Origin**: 2005 (ECCC TR05-136; TOCS 2008), extending Cook (1974) marking machines and Poon (1993) / Cook–Rackoff (1980) JAGs.
- **Complexity Connection**: $\mathrm{GEN}$ is $\mathsf{P}$-complete (with $\mathsf{NL}$-complete $\mathrm{GEN}(2\mathrm{rows})$ and $\mathsf{L}$-complete $\mathrm{GEN}(1\mathrm{row})$). Separating incremental from unrestricted branching programs on a $\mathrm{GEN}$ subproblem pinpoints whether *non-incremental* (top-down / algebraic / Cook–Mertz-style) strategies genuinely outperform all structured closure-building algorithms for $\mathrm{GEN}$, directly informing Cook's program to separate $\mathsf{L}$ from $\mathsf{P}$ (and complementing `TR05-136`'s exponential lower bounds for restricted incremental models).

## Gate 1 Novelty Receipt

Checked `2026-12-10T14:54Z`–`14:56Z`:
- `targets/` collision grep for `TR05-136`, `incremental`, `gal`, `koucky`: 0 matches.
- `.venv/bin/python tools/novelty_grep.py "TR05-136"`: 0 hits.
- `.venv/bin/python tools/isitsolved_watch.py query "incremental branching"`: 0 hits on this problem (only unrelated Bernoulli/Erdős/Dobbertin items).
- Crossref + OpenCitations on `doi:10.1007/s00224-007-9049-y` (5 citations in OC, 7 in Crossref, all inspected: Cook–McKenzie–Wehr–Braverman–Santhanam 2009/2012 on Tree Evaluation, Chan–Pǎtraşcu 2012 monotone switching networks, 2015 pebbling/entropy/BP lower bounds, 2019 ROBPs for Tree Evaluation): none separate incremental from unrestricted branching programs for $\mathrm{GEN}$ (note: Tree Evaluation is a different problem; Cook–Mertz 2024 puts Tree Evaluation in $O(\log n \log\log n)$ space, leaving $\mathrm{GEN}$ open).
- Web check (`"incremental branching program" "GEN" OR "Cook-Mertz" 2015..2026`): 0 resolutions found. Still OPEN.

## Triage Verdict

Super clean, self-contained, and concretely approachable! In fact, because the question asks whether incremental branching programs are as powerful as unrestricted branching programs *"for GEN problems"* (plural: $\mathrm{GEN}$ and its subproblems, e.g., `GEN(2rows)`, `GEN(1row)`, associative/symmetric/layered $\mathrm{GEN}$), a positive separation only needs **one** natural $\mathrm{GEN}$ family with polynomial-size unrestricted BPs that forces superpolynomial size for syntactic (or semantic) incremental BPs — e.g., via Gál–Koucký–McKenzie's own monotone-circuit-depth connection (Proposition 4.1 in TR05-136)! *(Warning: check the exact convention on whether a separation for a subproblem like `GEN(2rows)` or `GEN(1row)` qualifies vs full `n-GEN` — for full `n-GEN`, $\mathsf{L} \neq \mathsf{P}$ would preclude `poly`-size unrestricted BPs, so a clean unconditional separation works on a subproblem of `n-GEN` that IS in $\mathsf{L}$ / $\mathrm{poly}$-size BP, or unconditionally separates syntactic incremental BPs from unrestricted BPs on `GEN(k-rows)`!)*
