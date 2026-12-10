---
source: Michael Alekhnovich, Jan Johannsen, Toniann Pitassi, and Alasdair Urquhart, "An Exponential Separation between Regular and General Resolution", ECCC Report TR01-056 (6 Aug 2001) / STOC 2002 / Theory of Computing 3(5):81–102 (2007), DOI:10.4086/toc.2007.v003a005, §6 Conjectures 6.1 & 6.2 (pp. 97–98; ajpu-toc07.txt L827–843)
status: reported
owner: "attack-328"
started: 2026-12-10
updated: 2026-12-10T12:26:00Z
identifiers:
  - ECCC:TR01-056
  - doi:10.1145/509907.509974
  - doi:10.4086/toc.2007.v003a005
  - regular-resolution
  - php-minimum-size
  - tseitin-formulas
scout: scout-26
---

# Target: Exact Optimality of Regular Resolution on Matching/Tseitin Formulas and Exact Size of $\mathrm{PHP}_n$ (AJPU 2001/2007)

## Exact Problem Statement

From Michael Alekhnovich, Jan Johannsen, Toniann Pitassi, and Alasdair Urquhart, *"An Exponential Separation between Regular and General Resolution"*, `ECCC TR01-056` (6 Aug 2001; *STOC 2002*; journal version *Theory of Computing* **3**(5):81–102, 1 May 2007, `DOI:10.4086/toc.2007.v003a005`), Section 6 *"Open problems"* (pp. 97–98; `ajpu-toc07.txt` L827–843):

> **Conjecture 6.1.** *"For contradictory formulas expressing matching principles in graphs, and also for the graph-based examples of Tseitin, there is always a regular refutation of minimal size."*
>
> **Conjecture 6.2.** *"Let $\mathrm{PHP}_n$ be the set of clauses asserting that there is an injective mapping from a set of size $n+1$ into a set of size $n$, expressed as in Haken's paper [15]. Then the minimum size of a refutation of $\mathrm{PHP}_n$ is $n(n+3)2^{n-2}$."*

### Primary Definitions (`ajpu-toc07.pdf`, §2 & §6)

- **Resolution refutation:** A DAG whose leaves are clauses of the unsatisfiable CNF $F$, whose internal nodes follow from their two parents by the resolution rule $(x \vee C), (\neg x \vee D) \vdash C \vee D$, and whose root (sink) is the empty clause $\square$. Its **size** is the number of clauses (nodes) in the DAG. *(Note: verify exact size convention — nodes vs resolution steps vs including initial clauses — against Cook 1976 [9] and Haken 1985 [15] before checking `PHP_n` counts!)*
- **Regular resolution:** Every directed path from any leaf to the root resolves on each variable at most once.
- **Matching principle $F(G)$:** For a graph $G$ with no perfect matching, propositional variables $x_e$ ($e \in E(G)$) with clauses asserting every vertex has at least one incident edge in the matching ($\bigvee_{e \ni v} x_e$) and no two incident edges are both selected ($\neg x_e \vee \neg x_{e'}$ for distinct $e, e'$ sharing a vertex). For $G = K_{n+1, n}$, this gives the pigeonhole principle $\mathrm{PHP}_n$ in Haken's encoding.
- **Tseitin formula $T(G, c)$:** For a graph $G$ and odd-sum charge function $c : V(G) \to \{0,1\}$, variables $x_e$ ($e \in E(G)$) with CNF clauses expressing $\bigoplus_{e \ni v} x_e = c(v)$ for every $v \in V(G)$.
- **Cook's upper bound (`PHP_n`):** Cook (1976) gives a regular resolution refutation of $\mathrm{PHP}_n$ of size $n(n+3)2^{n-2}$ (e.g., $n=2$: $2\cdot 5\cdot 1 = 10$; $n=3$: $3\cdot 6\cdot 2 = 36$; $n=4$: $4\cdot 7\cdot 4 = 112$ — check exact counting convention including axioms vs derived clauses!).

### Concrete Open Goals

- **Primary goal (disproof — high tractability for small-$n$ search!):**
  - Exhibit an explicit graph $G$ (matching principle or Tseitin contradiction) and a valid resolution refutation of $F(G)$ or $T(G, c)$ whose size is **strictly smaller** than the minimum regular resolution refutation (disproving **Conjecture 6.1**); **or**
  - Exhibit a valid resolution refutation of $\mathrm{PHP}_n$ (for some $n \ge 2$) of size **strictly less** than $n(n+3)2^{n-2}$ under the paper's exact clause-counting convention (disproving **Conjecture 6.2** — note also verifying whether `PHP_n` requires $n(n+3)2^{n-2}$ clauses or steps!).
- **Alternative (proof):** Prove Conjecture 6.1 (every minimal-size resolution refutation of $F(G)$ / $T(G, c)$ can be regularized without increasing size) or Conjecture 6.2 ($\mathrm{size}(\mathrm{PHP}_n) = n(n+3)2^{n-2}$ for all $n \ge 1$).

### Origin Year & P vs NP Connection

- **Origin year:** **2001** (`ECCC TR01-056`, 6 Aug 2001; *STOC 2002*; *Theory of Computing* **3**(5):81–102, 2007).
- **Connection to P vs NP:** Propositional proof complexity is the Cook–Reckhow program toward $\mathrm{NP} \neq \mathrm{coNP}$ (and hence $\mathrm{P} \neq \mathrm{NP}$). Understanding when DPLL-like regular resolution achieves optimal proof size on canonical hard instances (matching/$\mathrm{PHP}_n$ and Tseitin) separates exact proof optimization from general DAG-like proof search.

## Gate 1 Novelty Verification (`2026-12-10T11:09:49Z`)

- `targets/` collision check: `OK` — no matching slug, ECCC ID `TR01-056`, or DOI `10.4086/toc.2007.v003a005`. (Distinct from `targets/urquhart-1987-tseitin-cp` and `targets/part-2611.01055-tseitin-threshold`, which concern Cutting Planes and Tseitin threshold.)
- `tools/novelty_grep.py "v003a005"` and `"AJPU"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query v003a005`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2001–Dec 2026): Searched `"Tseitin" "regular resolution" "minimal" OR "shortest"` and `"Conjecture 6.2" "PHPn" "n(n+3)"`. **Crucial confirmation:** `ECCC TR26-332` (21 Nov 2026, *"Resolution Is Automatable on Tseitin Formulas"*) explicitly proves that regular and unrestricted resolution are *polynomially equivalent* on all Tseitin contradictions, describing this as *"proving a weaker version of Urquhart's conjecture"* — confirming Conjecture 6.1 (exact minimal-size regular refutation) remains open as of November 2026! Zero disproofs or proofs of Conjecture 6.2 found.
- **Cached primary sources:** `tools/.arxiv_cache/eccc/tr01-056.pdf` (original ECCC report, 2001; font-encoded) and `tools/.arxiv_cache/eccc/ajpu-toc07.pdf` (clean *ToC* 2007 version, extracted text `ajpu-toc07.txt`).
- **Caveat for Gate 2:** Double-check Cook (1976) exact node count formula for `PHP_n` (`n(n+3)2^{n-2}` vs `2^n` scaling, e.g. Beyersdorff–Galesi–Lauria / Buss–Pitassi / SAT-based exact resolution size papers on `PHP_3`–`PHP_5` and small Tseitin graphs, and Urquhart 2011 `doi:10.1137/090772897`) before launching a small-$n$ counterexample search!
