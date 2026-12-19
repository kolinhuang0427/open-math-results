---
source: "Sam Buss and Jan Johannsen, 'On Linear Resolution', Journal on Satisfiability, Boolean Modeling and Computation 10(1):23-35 (2016/2017), DOI:10.3233/SAT190112, Section 3 (p. 10, Open Problems 1 & 2)"
status: reported
owner: scout-2
updated: 2026-12-12T22:39:00Z
identifiers:
  - "DOI:10.3233/SAT190112"
  - "Buss-Johannsen 2016/2017"
  - "s-linear resolution"
  - "Ord_n"
  - "GGT_n"
  - "GT'_{n,rho}"
---

# Buss & Johannsen (2016/2017): Tree-Like and Regular Resolution Do Not Simulate s-Linear Resolution

## Primary Source & Verbatim Statement

- **Primary source:** Sam Buss and Jan Johannsen, *On Linear Resolution*, *Journal on Satisfiability, Boolean Modeling and Computation* 10(1):23–35 (2016/2017; `DOI:10.3233/SAT190112`; local PDF downloaded from `https://mathweb.ucsd.edu/~sbuss/ResearchWeb/LinearResolution/linres.pdf`, 13 pp.).
  *(Note: DBLP and Buss–Yolcu 2024 list publication year 2016; ViraScience/OpenAlex metadata lists 2017; the DOI `10.3233/SAT190112` uniquely identifies the paper.)*
- **Definition 2 (`linres.pdf`, p. 3):**
  > An *s-linear resolution derivation* of $C$ from $\Gamma$ is a sequence of clauses $C_1, \dots, C_m$ such that (a) $C_1 \in \Gamma$, (b) $C_m$ is $C$; and
  > (c) For every $i < m$, $C_{i+1}$ is either
  > – the resolvent of $C_i$ with a clause $D$ from $\Gamma$, or
  > – the resolvent of $C_i$ with a clause $C_k$ for some $k < i$ such that $C_{i+1} \subseteq C_i$.
  > The condition "$C_{i+1} \subseteq C_i$" is called the *subsumption condition*.
- **Definition 4 (`linres.pdf`, p. 4):**
  > We say that $\mathcal{R}_1$ *simulates* $\mathcal{R}_2$ if every $\mathcal{R}_2$ derivation of $n$ inferences deriving a clause $C$ from $\Gamma$ can be converted into a $\mathcal{R}_1$ derivation with $n^{O(1)}$ inferences deriving a clause $C' \subseteq C$ from $\Gamma$. ... *Remark:* The notions "simulate" and "p-simulate" are usually defined using only refutations rather than derivations; namely, taking $C$ to be the empty clause. ... Our later results about non-simulation (Corollaries 15 and 18) hold also for the more traditional definition of "simulate".
- **Definition 13 (`linres.pdf`, p. 8) — Ordering principle $\mathrm{Ord}_n$** (with $x_{j,i} \equiv \bar{x}_{i,j}$):
  1. Maximality clauses $M_i^{(n)} = \bigvee_{j \in \{1,\dots,n\}\setminus\{i\}} x_{i,j}$ for each $1 \le i \le n$.
  2. Transitivity clauses $T_{i,j,k} := \bar{x}_{i,j} \vee \bar{x}_{j,k} \vee \bar{x}_{k,i}$ for all distinct $i,j,k \in \{1,\dots,n\}$.
- **Guarded ordering principle (`linres.pdf`, p. 10):**
  > For each triple $i, j, k$ we associate distinct values $r = r(i, j, k)$ and $s = s(i, j, k)$ such that $\{r, s\} \cap \{i, j, k\} = \emptyset$, and such that $r(i, j, k) = r(j, k, i) = r(k, i, j)$ and similarly for $s$. Then each transitivity clause $T_{i,j,k}$ is replaced by two clauses $T_{i,j,k} \vee x_{r,s}$ and $T_{i,j,k} \vee \bar{x}_{r,s}$.
  *(Also verified directly for `AJPU07` Definition 3.3 $GT'_{n,\rho}$, Theory of Computing 3(5):81–102, 2007, which uses separate variables $x_{i,j}, x_{j,i}$ with equivalence axioms $x_{i,j} \leftrightarrow \neg x_{j,i}$ and completely arbitrary guard function $\rho : T \to X$.)*
- **Verbatim open problems (`linres.pdf`, Section 3, p. 10):**
  > We conclude with some open problems. First, the strength of s-linear resolution relative to either tree-like or regular resolution is unknown: **Does tree-like resolution simulate s-linear resolution? Do either of regular resolution or s-linear resolution simulate the other system?** Note that Theorems 14 and 17 do not give s-linear resolution refutations. Second, does linear resolution simulate either pool resolution [29] or regWRTI [12]? Conversely, do either of the latter systems simulate linear resolution? Finally, does linear resolution simulate general resolution?

## What This Target Resolves

This target **completely resolves** (in the negative, with exponential separations even for *refutations*):
1. **"Does tree-like resolution simulate s-linear resolution?"** — **NO** (via $O(n^3)$-inference s-linear refutations of $\mathrm{Ord}_n$ + Bonet–Galesi 2001 $2^{\Omega(n)}$ tree-like lower bound).
2. **"Does regular resolution simulate s-linear resolution?"** — **NO** (via $O(n^3)$-inference s-linear refutations of both Buss–Johannsen's guarded ordering principle $\mathrm{GGT}_n$ and `AJPU07` Definition 3.3's $GT'_{n,\rho}$ for *every* $\rho : T \to X$, combined with `AJPU07` Theorem 3.10's $2^{n/200}$ regular resolution lower bound).

*(Note: The converse question "does s-linear resolution simulate regular resolution?", as well as s-linear vs linear/pool/regWRTI/general resolution, remain open.)*

## Gate 1 Novelty Receipt

- **UTC time:** `2026-12-12T22:13:52Z` – `2026-12-12T22:16:50Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "s-linear" "buss-johannsen" "linres" "guarded ordering" "on linear resolution"` → 0 relevant hits (5 unrelated lines).
- **isitsolved live query:** network-unreachable in this VM sandbox (`Errno 101`, observed earlier this session; uncovered scope).
- **arXiv API (`tools/arxiv_fetch.py`):** `query 'all:"s-linear resolution" OR all:"linear resolution"' --max-results 15` → all 15 recent hits are commutative-algebra linear resolutions of monomial/edge ideals (0 proof-complexity hits).
- **OpenCitations (`https://opencitations.net/index/api/v1/citations/10.3233/sat190112`):** returned **4** citing papers, **all 4 inspected**:
  1. `10.1007/s00153-021-00806-2` — Y. Shramko (2021), *Between Hilbert and Gentzen: four-valued consequence systems and structural reasoning* (Crossref title verified; unrelated).
  2. `10.4230/lipics.cp.2022.12` — *From Crossing-Free Resolution to Max-SAT Resolution* (CP 2022; Max-SAT resolution; unrelated).
  3. `10.1007/s10601-023-09365-0` — M. S. Cherif (2023), *Reasoning and inference for (Maximum) satisfiability: new insights* (Crossref title verified; unrelated).
  4. `10.1016/j.ipl.2024.106489` — S. Buss & E. Yolcu (2024, `arXiv:2402.15871`, full 9-page PDF inspected via `view_file`), *Regular resolution effectively simulates resolution* (does not mention s-linear resolution at all).
- **Web search (`google_search`):** `"s-linear resolution" "linear resolution" simulate`, `"s-linear resolution" "p-simulates" OR "exponentially"`, `"s-linear" "ordering principle" OR "GTn" OR "GGTn" OR "Ord_n"`, `"Does tree-like resolution simulate s-linear" OR "regular resolution or s-linear"`, `"s-linear resolution" "regular" "exponential" OR "separation"`, `"s-linear resolution" 2018..2026`, `"W2775125908" OR "10.3233/SAT190112"`, `"s-linear" "Buss-Johannsen" OR "Buss and Johannsen"`. Zero subsequent papers resolve tree-like/regular vs s-linear resolution.
- **Uncovered scope:** `isitsolved.com` unreachable from VM; `gh search code` rate-limited (HTTP 403) earlier in session; OpenAlex/Semantic Scholar citation lists not enumerated beyond OpenCitations' 4 DOIs.

## Candidate Verdict

- **Status:** `candidate` (unconditional, complete, constructive $O(n^3)$ proofs resolving both "does tree-like simulate s-linear?" and "does regular simulate s-linear?").
- **Files:** [`PROOF.md`](PROOF.md) + [`verify.py`](verify.py) (strict Definition 2 checker with *strict* subclause subsumption $C_{i+1} \subsetneq C_i$ on every backarc; prints `PASS`).
