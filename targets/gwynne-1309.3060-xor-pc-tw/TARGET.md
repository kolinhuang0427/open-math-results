---
source: "arXiv:1309.3060v2 (Gwynne & Kullmann, Sep/Nov 2013; LATA 2014 LNCS 8370 pp. 409-420), Conjecture con:relxorcnfp (L2483-2485) & Conjecture con:relxorcnfptw (L2667-2669); extended arXiv:1406.7398v2 (L3116-3118, L3297-3299)"
status: reported
owner: scout-4
updated: 2026-12-02T12:44:00Z
identifiers:
  - "1309.3060"
  - "1406.7398"
  - "con:relxorcnfp"
  - "con:relxorcnfptw"
  - "10.1007/978-3-319-04921-2_33"
  - "gwynne-kullmann-xor-propagation-complete-treewidth"
---

# Gwynne–Kullmann (2013) `Conjecture \ref{con:relxorcnfp}` and `Conjecture \ref{con:relxorcnfptw}`

## Primary Source & Verbatim Statements

**Primary source:** Matthew Gwynne and Oliver Kullmann, *"On SAT representations of XOR constraints"*, `arXiv:1309.3060v2` (`main.tex`), also published in *Language and Automata Theory and Applications (LATA 2014)*, LNCS 8370, pp. 409–420 (`DOI: 10.1007/978-3-319-04921-2_33`), and extended in *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (`main.tex`).

**Conjecture `con:relxorcnfp` (`1309.3060v2/main.tex` L2483–2485):**
> \begin{conj}\label{con:relxorcnfp}
>   We can combine a generalisation of Theorem \ref{thm:2xorshared} with Theorem \ref{thm:relxorcnfp} and obtain $X_*: \Cls \ra \Propc$, which computes for an XOR-clause-set $F \in \Cls$ a CNF-representation $X_*(F)$ in time $2^{O(c(F))} \cdot \ell(F)^{O(1)}$.
> \end{conj}

*(Note: `1406.7398v2/main.tex` L3116–3118 additionally calls $X_*(F)$ "an absolute forcing representation $X_*(F)$", meaning $X_*(F) \in \Propc$ with sat-recognition via $\rk_1$ w.r.t. $\var(F)$; see `Def. \ref{def:forciing}` at L2513–2520.)*

**Conjecture `con:relxorcnfptw` (`1309.3060v2/main.tex` L2667–2669; `1406.7398v2/main.tex` L3297–3299):**
> \begin{conj}\label{con:relxorcnfptw}
>   There exists $X^*: \Cls \ra \Propc$, which computes for an XOR-clause-set $F \in \Cls$ a CNF-representation $X^*(F)$ in time $2^{O(\twidth(F))} \cdot \ell(F)^{O(1)}$, where $\twidth(F)$ is the treewidth of the incidence graph of $F$.
> \end{conj}

As noted in `1309.3060v2/main.tex` L2486 (`\twidth(F) \le c(F)` since $\twidth(K_{m,n}) = \min(m,n)$), Conjecture `con:relxorcnfptw` strengthens Conjecture `con:relxorcnfp` (and our `PROOF.md` settles both).

## Relevant Source Definitions (`1309.3060v2/main.tex`)
- **Clauses & Clause-sets (`L1926`, `L1928`):** Clauses $C \subset \Lit$ are finite complement-free sets of literals ($C \cap \ol{C} = \emptyset$), clause-sets $F \in \Cls$ are finite sets of clauses; $n(F) = |\var(F)|$, $c(F) = |F|$, $\ell(F) = \sum_{C \in F} |C|$, $\top = \emptyset$, $\bot = \emptyset \in \Cl$.
- **Unit-clause propagation $\rk_1$ & Propagation completeness $\Propc$ (`L1930–1936`, `L2004–2009`):** $\phardness(F) := \phardness^{\var(F)}(F)$ is the minimum $k$ such that for all partial assignments $\vp \in \Pass$ with $\var(\vp) \subseteq \var(F)$, $\rk_k(\vp * F) = \rki(\vp * F)$ (where $\rki$ applies all forced literals and returns $\{\bot\}$ iff UNSAT). $\Propc := \Propc_1 = \{F \in \Cls : \phardness(F) \le 1\}$.
- **XOR-clause-sets & CNF-representations (`L2110–2135`):** An XOR-clause $C \in \Cl$ represents $\bigoplus_{x \in C} x = 0$ over $\ZZ_2$. A clause-set $F' \in \Cls$ is a CNF-representation of an XOR-clause-set $F \in \Cls$ iff $\var(F) \subseteq \var(F')$ and the projections of satisfying total assignments of $F'$ to $\var(F)$ are precisely the satisfying assignments of $F$.
- **Incidence graph & treewidth (`L2026`, `L2486`, `L2668`):** The bipartite incidence graph $B(F)$ has parts $\var(F)$ and $F$ with an edge $\{v, C\}$ iff $v \in \var(C)$, and $\twidth(F)$ is the treewidth of $B(F)$.

## Settlement Summary
Both `Conjecture \ref{con:relxorcnfptw}` and `Conjecture \ref{con:relxorcnfp}` are **TRUE** (and the constructed CNF $X^*(F)$ also satisfies the stronger `arXiv:1406.7398` absolute forcing condition). See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

## Gate 1+2 Novelty Receipt
- **Checked at:** `2026-12-02T02:40Z`
- **Repo search (`tools/novelty_grep.py`):** Queries `"relxorcnfp"`, `"relxorcnfptw"`, `"1309.3060"`, `"1406.7398"`, `"Kucera"`, `"Savicky"`, `"CompletePath"` across `targets/` and `RESULTS.md` found **0 prior settlements**. Sibling screened folder [`targets/gwynne-1406.7398-xor-pc-awid/`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1406.7398-xor-pc-awid/TARGET.md) (`status: screened`, `owner: scout-6`) screens `conj:whdtw` alongside `con:relxorcnfp`/`con:relxorcnfptw`, achieving only `2^{O(2^{c(F)})}` qualitative FPT and explicitly leaving single-exponential `2^{O(c(F))}` and `2^{O(\twidth(F))}` open. (`1309.3060` and `1406.7398` appear only in `watch/snapshots/arxiv/citing_papers.*` as papers citing `beyersdorff-1310.7627` / `kullmann-tr99-041`.)
- **IsItSolved (`tools/isitsolved_watch.py query`):** Queries `"1309.3060"`, `"1406.7398"`, `"relxorcnfp"`, `"relxorcnfptw"`, `"Gwynne"`, `"Kullmann"` all returned `counts={}`.
- **Citing-paper & literature audit (2013–2026):**
  - OpenCitations on `10.1007/978-3-319-04921-2_33` (9 citers: `10.1145/3773040` [2025], `10.23889/suthesis.57815` [2021], Laitinen et al. [2013/2014], Beyersdorff–Kullmann [2014], Brain et al. [2016], Philipp–Rebola-Pardo [2016], Nawrocki et al. [2021], Chen et al. [2023]), Semantic Scholar (`19` citers of LATA 2014), OpenCitations on Abío–Gange–Mayer-Eichberger–Stuckey CPAIOR 2016 (`10.1007/978-3-319-33954-2_1`, 13 citers), and OpenCitations on Kučera–Savický *Constraints* 2022 (`10.1007/s10601-022-09331-2`, 0 citers; `arXiv:1909.06673` & `arXiv:2001.00819`) inspected; web searches for `"relxorcnfp"`, `"relxorcnfptw"`, `"incidence graph" "treewidth" "propagation complete"`, `"Propagation complete" "DNNF" "XOR"`, and `"Gwynne" "Kullmann" "conjecture" "treewidth"` found no prior resolution of either conjecture.
  - Nearest near-misses: (1) Laitinen–Junttila–Niemelä (`LPAR 2013`, `arXiv:1311.4289`) gave GAC (relative AC) parameterized by *primal* treewidth (already noted in `1406.7398` L3300 as strictly weaker on both parameter and propagation strength); (2) Abío et al. (`CPAIOR 2016`) introduced `CompletePath` PC encodings for MDDs; (3) Kučera & Savický (`arXiv:1909.06673`, *Constraints* 2022) proved every smooth DNNF has a polynomial-time PC CNF encoding, without noting the compilation of bounded-incidence-treewidth or bounded-equation XOR systems.
- **What was not covered:** Paywalled full-text of non-arXiv hardware-equivalence-checking citers (`10.1145/3773040`, `10.1109/iccad57390.2023.10323876`) beyond title/abstract/metadata (unrelated to CNF knowledge compilation bounds).

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/verify.py` (`813` lines) -> `exit 0`, `PASS: all verification suites succeeded (Suites 0-2).`.
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/notes/indep_check_check-1.py` (`870` lines) -> `exit 0`, `[1/3]–[3/3] PASS` (`ALL INDEPENDENT CHECKS PASSED`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), and blind Pro Gate 3 Pass-2 audit (`notes/audit-attack-1.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
