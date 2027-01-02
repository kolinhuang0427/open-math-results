---
status: reported
owner: scout-3
updated: 2027-01-02
---

# Minimum Size of Maximal Nontraceable Graphs of Orders 34, 35, 36, 37, 44, and 45

## Source

- **Title:** *Further results on Maximal Nontraceable graphs of smallest size*
- **Authors (exact printed order):** Alewyn P. Burger (Department of Logistics, Stellenbosch University) and Joy E. Singleton (Department of Mathematical Sciences, University of South Africa)
- **Venue:** *Discrete Mathematics and Theoretical Computer Science (DMTCS)*, Vol. 15:1 (2013), pp. 75–92 (18 pp.; received 16 April 2012, revised 28 January 2013, accepted 28 January 2013)
- **DOI:** `10.46298/dmtcs.627`
- **VoR PDF SHA-256:** `29d1f20b5a4a6cfb96dbbcd215be02b581066337d1cc75d99e59e8317bd3c2fc` (`394,496` bytes)
- **License:** PDF p. 1 footer prints `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France` (no CC-BY badge is printed on PDF p. 1); Crossref license URL is `https://about.hal.science/hal-authorisation-v1`.

## Verbatim Open Problem (Theorem 4.6, p. 91, and Section 5, *Conclusion*, p. 92)

> *"The smallest size of an MNT graph of order $n$ has now been determined for all except $8$ values of $n$, namely $n \in K = \{34, 35, 36, 37, 44, 45, 52, 53\}$. The minimum size of MNT graphs of order $n \ge 18$, where $n \notin K$, is $\lceil \frac{3n-2}{2} \rceil$ and graphs of this size are constructed from cubic $xy$–MNT graphs. We suspect that $g(n) = \lceil \frac{3n-2}{2} \rceil$ also for $n \in K$ and that these remaining cases could be resolved by finding cubic $xy$–MNT graphs of orders $32, 34, 42$ and $50$ either by construction or by the use of more sophisticated algorithms."*

## Scope Resolved

- **Partially resolved (`6` of `8` values in $K$ settled unconditionally):** We construct explicit simple, connected, cubic, $\mathbb{Z}_2$-symmetric $xy$–MNT graphs $F_{32}, F_{34}, F_{42}$ of orders $32, 34, 42$ (with $x = 0$, $y = 1$, $xy \in E(F_n)$, and $N_{F_n}(0) \cap N_{F_n}(1) = \emptyset$; $F_{32}$ is additionally triangle-free). Combining Theorem 2.3 (Frick–Singleton, 2005) with Theorem 3.4 (Burger–Singleton, 2013, p. 81) yields:
  $$g(34) = 50, \quad g(35) = 52, \quad g(36) = 53, \quad g(37) = 55, \quad g(44) = 65, \quad g(45) = 67.$$
- **Remaining open subcase (not claimed):** The orders $n' \in \{52, 53\}$ (and the existence of a cubic $xy$–MNT graph of order $50$ with $N(x) \cap N(y) = \emptyset$) remain **open**.

## Verification Artifact

- [`PROOF.md`](PROOF.md): complete self-contained proof, Theorem 3.4 verification, $\mathbb{Z}_2$-involution reduction, DFS completeness lemma, and full adjacency lists for $F_{32}, F_{34}, F_{42}$.
- [`verify.py`](verify.py): standalone pure-integer verifier (`SHA-256: 766ec2d7e8951992333783f168cad72560ca8f54a42fe31c2be225e6a946af30`, `1406` lines, `121103` bytes, `42568` AST nodes, imports `ast, signal, sys` only, zero `/`, `//`, `**`, floats, or heuristics).
