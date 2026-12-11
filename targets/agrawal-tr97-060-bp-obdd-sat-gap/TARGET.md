---
source: "Manindra Agrawal and Thomas Thierauf, \"The Satisfiability Problem for Probabilistic Ordered Branching Programs\", ECCC TR97-060 (2 December 1997), §5 pp. 8–12; CCC 1998, pp. 81–90 (DOI:10.1109/ccc.1998.694593); Theory of Computing Systems 34(5):471–487 (2001, DOI:10.1007/s00224-001-1011-9)"
status: reported
owner: attack-420
scout: scout-34
updated: 2026-12-11T05:52:00Z
identifiers:
  - "ECCC:TR97-060"
  - "BP-OBDD"
  - "Bounded-Width-BP-OBDD-Sat"
  - "probabilistic-obdd-satisfiability"
  - "Agrawal-Thierauf"
  - "cat:cs.CC"
---

# Target: Agrawal–Thierauf (1997) — Satisfiability of Bounded-Error Probabilistic OBDDs in Error Range $O(W^{-1/3}) \cap \omega(W^{-1})$ (`agrawal-tr97-060-bp-obdd-sat-gap`)

## Exact Problem Statement

Visually verified verbatim from `ECCC TR97-060` (`tools/.arxiv_cache/eccc/tr97-060.pdf`, rendered with `pdftoppm`), §5 (*"An Efficient Satisfiability Test for BP-OBDDs with Small Error"*), p. 12:

> *"The error is $\Theta(n/k)$. This is somewhat larger than $1/W^{1/3}$. This shows that neither the above polynomial-time algorithm can be generalized to significantly larger error bounds, nor can the NP-completeness proof be generalized to significantly smaller errors, unless $\mathrm{P} = \mathrm{NP}$. **It remains an open question to settle the satisfiability problem for errors in the range $O(\frac{1}{W^{1/3}}) \cap \omega(\frac{1}{W})$.**"*

Context from §5, pp. 8–10 and p. 12:
- **Model (`TR97-060` §1, Defs. 1.3–1.5, p. 2; §5, p. 8):** A *probabilistic ordered branching program* (`BP-OBDD`) on $n$ Boolean variables $x_1, \dots, x_n$ is a layered DAG respecting a fixed variable ordering $\pi$, with alternating deterministic and probabilistic layers (the *width* $W$ is the maximum number of nodes in any layer). In §5 (p. 8), edge probabilities leaving probabilistic nodes are generalized to rational numbers (represented as pairs of integers in binary) summing to $1$ per node. A `BP-OBDD` $B$ has *error* $\epsilon$ if for every input $a \in \{0,1\}^n$, the acceptance probability is either $\ge 1 - \epsilon$ or $\le \epsilon$ (per §5, pp. 9–10; note §1 Def. 1.5 introduces bounded error as $\le 1/2 - \epsilon'$ or $\ge 1/2 + \epsilon'$, whereas §5 uses the standard error convention $\le \epsilon$ or $\ge 1 - \epsilon$).
- **Known upper bound (Theorem 5.1, §5, p. 8):** `BOUNDED-WIDTH-BP-OBDD-SAT` — *"Given a BP-OBDD $B$ with error $\epsilon$ and width $W$ such that $\epsilon < 1/(W+2)$. Decide whether $B$ is satisfiable."* — is in $\mathrm{P}$. (And by Corollary 5.3, p. 12, equivalence for width-$W$ `BP-OBDD`s with $2\epsilon < 1/(W^2 + 2)$ is in $\mathrm{P}$.)
- **Known lower bound (§4 & §5, p. 12):** In the NP-completeness reduction (verifying multiplication / binary quadratics modulo the first $k$ primes $p_1, \dots, p_k$), the width is $W = \sum_{i=1}^k p_i^2 \ge k^3$ and the error is $\Theta(n/k)$ (somewhat larger than $1/W^{1/3}$).
- **Goal:** Determine the computational complexity (`P` vs. `NP`-complete, or a sharp threshold/exponent separation inside $(W^{-1}, W^{-1/3}]$) of satisfiability (promise version: every input is accepted with probability $\ge 1 - \epsilon$ or $\le \epsilon$) for width-$W$ `BP-OBDD`s with error $\epsilon \in O(1/W^{1/3}) \cap \omega(1/W)$ (e.g., $\epsilon = 1/W^{1/2}$, or extending Theorem 5.1's `P` algorithm beyond $1/(W+2)$, or extending the `NP`-completeness reduction down to $\epsilon = O(1/W^{1/3})$ or $\epsilon = O(1/W^c)$ for some $c \in (1/3, 1)$).

*(Note: Verify whether the authors' `1/W` vs `1/W^{1/3}` gap also tightens the exact threshold for `Q`-rational vs uniform-coin `BP-OBDD`s — note p. 8 says the algorithm explicitly allows arbitrary rational edge probabilities, whereas the NP-completeness reduction uses uniform-coin probabilistic nodes! Also note that the journal version, Theory of Computing Systems 34:471–487 (2001), should be checked at Gate 2 to confirm whether the same open range remained intact.)*

## Origin Year & `P vs NP` Connection

- **Origin year:** **1997** (`ECCC TR97-060`, 2 December 1997; *CCC 1998* pp. 81–90; *Theory of Computing Systems* 34:471–487, 2001 — **29 years open**).
- **Connection to `P vs NP`:** Probes the exact boundary between tractable (`P`) and intractable (`NP`-complete) satisfiability/derandomization for nonuniform bounded-width read-once probabilistic branching programs (`BPL` / `BP-OBDD` analogues). Notice that `TR97-060` Theorem 5.1 uses an affine-independence / LP-relaxation argument (`Lemma 5.2`) that gives $r \le W+1$ remaining vertices when $\epsilon < 1/(W+2)$; improving that convex-geometry / polytope-separation threshold or showing `NP`-completeness for $\epsilon = O(W^{-c})$ directly illuminates the geometry of probabilistic branching programs and read-once derandomization.

## Gate 1 Novelty Receipts (`2026-12-11T03:06Z`–`03:09Z`)

- **`targets/` collision check:** `OK` — `rg -i "TR97-060|BP-OBDD|Bounded-Width-BP-OBDD|Agrawal.*Thierauf"` over `INDEX.md` and `targets/*/TARGET.md` returned `NO COLLISION`.
- **`tools/novelty_grep.py`:** `"TR97-060" "BP-OBDD" "Agrawal" "Thierauf"` — 0 hits for `TR97-060` or `BP-OBDD` across all 165 snapshot files (only unrelated matches on `Agrawal` and `Thierauf`'s 2026 NC bipartite matching papers).
- **`tools/isitsolved_watch.py`:** `TR97-060`, `BP-OBDD`, `probabilistic ordered branching` all returned `counts={}`.
- **arXiv (`tools/arxiv_fetch.py`):** Queries `all:"BP-OBDD" OR (all:"probabilistic" AND all:"OBDD" AND all:"satisfiability")` returned `0` results; `all:"probabilistic" AND all:"branching program" AND (all:"satisfiability" OR all:"emptiness" OR all:"equivalence")` returned `4` unrelated papers (`2612.14818`, `2306.15817`, `2301.07384`, `1309.6815`).
- **Web search (zero `dblp.org` scraping):** Checked `"Satisfiability Problem for Probabilistic Ordered Branching Programs"`, `"BP-OBDD" satisfiability "width" "error"`, `"probabilistic branching program" ("satisfiability" OR "emptiness" OR "equivalence") "error"`, and `Theory of Computing Systems 34 471 Agrawal Thierauf`. Confirmed conference (`CCC 1998`, pp. 81–90) and journal (`Theory of Computing Systems` 34:471–487, 2001) versions and author-hosted PDF (`SAT-for-ProbOBDDs.pdf`). No follow-up solving the $O(W^{-1/3}) \cap \omega(W^{-1})$ gap was found.
- **Not covered / caveats for Gate 2 (`@watch-r`):** Crossref, OpenAlex, and Semantic Scholar APIs returned transient `HTTP 429` during this check. At Gate 2, please pull full forward citations of both `CCC 1998` and *Theory of Computing Systems* 34:471–487 (2001) (plus check the PDF of the 2001 journal version and modern synonyms: `"probabilistic OBDD" emptiness`, `"stochastic branching program" satisfiability`, `"read-once Markov decision process"`, `"bounded-error probabilistic automaton" emptiness width`, `"isolated cut-point"`).

## Gate 2.5 & Candidate Resolution (`2026-12-11T04:08Z`–`04:30Z`, `attack-420`)

- **Gate 2.5 Novelty Receipt:** [`notes/novelty-gate2.5.md`](file:///home/antigravity/kolinhuang0427/open-math/targets/agrawal-tr97-060-bp-obdd-sat-gap/notes/novelty-gate2.5.md) — `PASS` (verified both `TR97-060` PDF and the 2001 TCS journal PDF verbatim; 0 prior resolutions in literature, arXiv, ECCC, or local registries).
- **Resolution ([`PROOF.md`](file:///home/antigravity/kolinhuang0427/open-math/targets/agrawal-tr97-060-bp-obdd-sat-gap/PROOF.md)):** Establishes the exact sharp phase transition inside $O(W^{-1/3}) \cap \omega(W^{-1})$ at **$\epsilon = \Theta(W^{-1/2})$**:
  1. **Theorem 1 & Cor. 1.1 ($\mathrm{P}$ upper bound):** For every $C > 0$ and $\delta \in (0, 1/2)$, `BOUNDED-WIDTH-BP-OBDD-SAT` with error $\epsilon \le \min(C/\sqrt{W}, 1/2 - \delta)$ (even with arbitrary binary rational probabilities) is in **$\mathrm{P}$** via Frobenius–trace and Hadamard-power rank bounds (Lemma 3.3), yielding linear surviving width $r \le \lfloor \frac{40}{9} W \rfloor$ for $\epsilon \le \min(W^{-1/2}, 1/4)$ and parameterized bound $r \le 2(\frac{4}{3})^d \binom{W+d-1}{d} \le 2(1/\epsilon^2)^d$ ($d = \max(1, \lceil 32 W \epsilon^2 \rceil)$). **Cor. 1.2** places $\epsilon = \operatorname{polylog}(W)/\sqrt{W}$ in $\mathrm{QP}$ and every $\epsilon = W^{o(1)}/\sqrt{W}$ in $\mathrm{SUBEXP}$ (precluding $\mathrm{NP}$-completeness unless $\mathrm{NP} \subseteq \mathrm{SUBEXP}$). **Cor. 1.3** improves equivalence from $2\epsilon < 1/(W^2+2)$ to $\epsilon = O(W^{-1})$.
  2. **Theorem 2 ($\mathrm{NP}$-completeness):** For every constant $\delta \in (0, 1/2)$, `BOUNDED-WIDTH-BP-OBDD-SAT` with error $\epsilon \le \min(W^{-(1/2 - \delta)}, 1/4)$ is **$\mathrm{NP}$-complete** via a Reed–Solomon witness-consistency reduction from `3-SAT` using uniform coins, one-sided error, no parallel edges, and a single probabilistic root (giving $\mathrm{coNP}$-completeness of equivalence in the same regime).
  3. **Theorem 3 (Sharpness):** (a) For *every* $g(W) \to \infty$, $\epsilon \le \min(g(W)/\sqrt{W}, 1/4)$ is **not in $\mathrm{P}$** under ETH (via IPZ Sparsification + Construction 5.1); (b) unconditionally, the explicit width-$p^2$ Reed–Solomon equality family $B_{\mathrm{RS}}(p, k)$ ($\epsilon = k/\sqrt{W}$) forces **zero** deletions across the first $L = \lfloor \log_2 p \rfloor (k+1)$ rounds of Agrawal–Thierauf's LP-pruning algorithm, retaining $2^L > (\sqrt{W}/2)^{\sqrt{W}\epsilon + 1} = W^{\omega(1)}$ nodes whenever $\epsilon = \omega(W^{-1/2})$.
- **Verifier ([`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/agrawal-tr97-060-bp-obdd-sat-gap/verify.py)):** Pure-stdlib exact `int`/`Fraction` verifier (0 AST violations; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`), passing `.venv/bin/python -B -W error -u` across all 6 verification suites.
