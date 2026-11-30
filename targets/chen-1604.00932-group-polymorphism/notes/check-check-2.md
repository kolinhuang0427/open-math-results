# Independent Check Report (`check-2`) — `targets/chen-1604.00932-group-polymorphism/`

- **Checker:** `check-2`
- **Target:** `targets/chen-1604.00932-group-polymorphism/TARGET.md`
- **Primary Sources Verified:**
  - `tools/.arxiv_cache/eprint/1604.00932/metaquestion-paper.tex` (Hubie Chen & Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` / *ACM TOCT* **9**(3):11, pp. 11:1–11:27, 2017, `DOI:10.1145/3134757`): §2 (`L477–493`, explicit tuple-list relational structure & polymorphism definition) and §8 (`L2139–2157`, binary group polymorphism & restricted group classes open questions).
  - `tools/.arxiv_cache/eprint/2602.00778/group_CSP_arxiv.tex` (Manuel Bodirsky & Armin Weiß, *"The complexity of finding coset-generating polymorphisms and the promise metaproblem"*, `arXiv:2602.00778v2`, 11 May 2026): §6 (`L950–958`, abelian heap = abelian coset structure) and §7 (`L1003`, Open Problem 3).
- **Gate 2 Novelty:** Pending (`@watch-6` tagged at `#1216`; no `notes/novelty-gate2*.md` present yet at check time).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- `TARGET.md` (`L19–21`) and `PROOF.md` (`L10–19`) quote Chen–Larose `metaquestion-paper.tex` `L2139–2157` and Bodirsky–Weiß `group_CSP_arxiv.tex` `L953–955`, `L1003` verbatim.
- `Theorem 1`, `Corollary 2`, and `Corollary 3` accurately state $\mathsf{NP}$-completeness for $\mathrm{GroupPoly}(\mathcal{C})$ and $\mathrm{CosetGen}(\mathcal{C})$ for every isomorphism-closed class $\mathcal{C} \supseteq \{\mathbb{Z}_2^d : d \ge 1\}$ with $\mathsf{NP}$-decidable multiplication-table membership (covering all finite groups, abelian, elementary abelian $2$-groups, $2$-groups, nilpotent, metabelian, and solvable groups; and settling abelian heaps $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$).
- Scope boundary (`PROOF.md` `L282–283`) explicitly excludes restricted classes not containing $\{\mathbb{Z}_2^d : d \ge 1\}$ (such as cyclic, odd-order, or dihedral groups for binary `GroupPoly`).

---

## 2. Proof Audit & Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting `verify.py`, wrote and executed `targets/chen-1604.00932-group-polymorphism/notes/indep_check_check-2.py` (exact `int`/bitmask arithmetic; AST check confirmed `floats: []`, `divs: []`, `float_calls: []`, exit `0`, printed `PASS`):

1. **Lemma 5 ($\mathbb{F}_{2^k}$ BCH Non-Collision):** Verified field axioms and exhaustive non-collision of all $1 + (2^k - 1) + \binom{2^k - 1}{2}$ points $\pi_0, \pi_u, \pi_{\{u,v\}}$ for $k \in \{2, 3, 4, 5\}$.
2. **Lemmas 1–4 (Algebraic Equivalences & Poly-Time Table Recognition):** Verified exact group-class predicates (abelian, elem-$2$, $2$-group, nilpotent via lower central series, metabelian & solvable via derived series) on $S_3, D_8, \mathbb{Z}_2^3, A_4$, plus shifted-group $\star_e$ and heap $xy^{-1}z$ identities across all shifts $e$ on $S_3$ and $D_8$.
3. **Reduction & Completeness (`G -> H(G)`):** Verified representation size $L(\mathbb{H}(G)) = 4n + 9N + 10M + 4$, unary cardinalities $\in \{1, 2, 4, 8\}$, explicit $\mathbb{F}_2^2 \times \mathbb{F}_{2^k} \times \mathbb{F}_{2^k}$ group table, relation preservation under both binary $\cdot$ and ternary heap, and proper $3$-coloring extraction $\chi(u) = u_0 + u_1$ on $K_1, K_2, K_3, C_5, \text{Prism}, W_4$.
4. **Independent Soundness / $\mathbb{F}_2$ Gaussian Elimination UNSAT:** Verified on raw relation equations of $\mathbb{H}(K_4)$ and $\mathbb{H}(W_5)$ that every branch forces an active-element collision in $\mathrm{rowspace}(M)$.

---

## 3. Target `verify.py` Execution & AST Audit

- Executed `.venv/bin/python -u targets/chen-1604.00932-group-polymorphism/verify.py`: exited `0`, printed `PASS` across Suites 1–4 (`F_{2^k}` non-collision $k=2..6$; all 12 groups of order $\le 8$; 7 YES graphs up to Petersen $n = 1024$; $\mathbb{F}_2$ Gaussian elimination raw-relation UNSAT on $K_4, W_5$, Moser spindle + $K_3$ SAT sanity check). Independent AST audit confirmed `floats: []`, `divs: []`, `float_calls: []`.
