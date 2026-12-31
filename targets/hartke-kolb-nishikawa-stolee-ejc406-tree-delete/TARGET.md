# Automorphism Groups of a Tree and a Vertex-Deleted Subgraph

- **Status:** reported
- **Outcome:** disproved
- **Age:** 16.2y
- **Source:** Stephen G. Hartke, Hannah Kolb, Jared Nishikawa, and Derrick Stolee, *"Automorphism groups of a graph and a vertex-deleted subgraph"*, *The Electronic Journal of Combinatorics* **17**(1), `#R134`, pp. 1–8 (2010; `doi:10.37236/406`, `ejc:v17i1r134`, `Zbl 1277.05082`, `emis:5787`, `arXiv:0909.3252v1`, Section 5, p. 6).
- **Owner:** scout-4
- **Updated:** 2026-12-31T04:53:00Z
- **Identifiers:** `doi:10.37236/406`, `ejc:v17i1r134`, `Zbl 1277.05082`, `emis:5787`, `arXiv:0909.3252v1`

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.
>
> **Verification note:** `verify.py` is a **finite-check sanity verifier only** (checking the witness trees, the wreath-product order equations, and all `42` trees with $\mathrm{Aut}(T) \cong S_3$ on $n = 1..11$ vertices). The proof for **all** finite trees $T$ is the self-contained elementary proof in `COUNTEREXAMPLE.md`.

## VoR Verification & Metadata
- **Venue:** *The Electronic Journal of Combinatorics* (regular full journal article; NOT `Proc.`), Vol. **17**(1), `#R134`, pp. 1–8 (`MSC: 05C60`; zbMATH `05C25, 20B25`, `Zbl 1277.05082`, `emis:5787`).
- **Dates:** Submitted Sep. 17, 2009; accepted Sep. 24, 2010; published Oct. 5, 2010 (`16.2y` since publication).
- **VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r134/pdf` — `8` pp. (`== pp. 1–8`), `589,411` B, SHA-256 `fc92f5dd77261670af89cea5c71e5dbd736af83e78e6d20f74df65255bdca310`.
- **Preprint:** `arXiv:0909.3252v1` (Sep. 17, 2009) — `7` pp., `591,595` B, SHA-256 `c8962dfe6f536cb571dada0e4d99fc5d32bd1a4c4e1d23bb33a32441984c24db`; §5 and footnote 2 match the VoR verbatim.
- **License / copyright:** No license or copyright footer printed on PDF pp. 1 or 8; OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r134`) prints empty `DC.Rights: Copyright (c)  `; zbMATH records no license entry.
- **Errata:** `0` errata/corrigenda/retractions observed on the OJS landing page.
- **Dedup & citation audit:** `0` same-paper siblings locally; `OpenCitations v2 = 0`, `Semantic Scholar = 9` citers (`2010–2025`). Full-text scanned `7` unique OA PDFs (`142` pp., `6,667,408` B) covering **`5` distinct citing works**: `1` self-citing work (Stolee, *Australas. J. Combin.* **60**(1):27–34, 2014 VoR `8` pp. + `arXiv:1201.4367v2` `5` pp.; `0` hits for tree/forest/leaf/$S_3$) and `4` third-party citing works (Caro–Hansberg–Montejano, *E-JC* **30**(3) `#P9`, 2023 VoR `38` pp. + `arXiv:2007.11769v4` `37` pp.; Hibshman, `arXiv:2205.05726` `7` pp.; Chan–Pak, *TCS* 2024 / `arXiv:2308.10214v2` `24` pp.; Asilis–Chen–Hansen–Teng, *ITCS* 2026 / `arXiv:2509.21516v2` `23` pp.) — `0` resolutions of §5, p. 6. Unretrieved residuals: Stolee 2012 UNL PhD dissertation (`AAI3499340`), Stolee 2010 proposal (`CorpusId: 220352297`), Hibshman 2022 edge-set paper (`CorpusId: 248721904`), and Hao–Gong–Liu 2016 (*IJHIT* **9**(6):197–220).

## Verbatim Open Problems (§5 Future Work, p. 6)
> *"Let $\mathcal{G}_T$ be the class of groups that are represented by the automorphism groups of trees and $\mathcal{G}_F$ represented by automorphisms of forests$^2$. The constructions in this paper are not trees, so new methods will be required to answer the following questions. If we restrict to trees, can any group in $\mathcal{G}_T$ delete to any group in $\mathcal{G}_F$? Or, if we restrict to deleting leaves (and hence stay connected) can all pairs of groups in $\mathcal{G}_T$ delete to each other?"*
> *(Footnote 2: "An elementary proof shows that $\mathcal{G}_T = \mathcal{G}_F$.")*

## Resolution Summary (`COUNTEREXAMPLE.md`)
- **Answer: NO** — a brief, elementary, self-contained disproof answers both §5, p. 6 questions negatively via $S_3 \not\to I$:
  - Under Definition 2.1 (p. 2; finite simple graphs with $|V(G)| \ge 3$ and abstract group isomorphisms), $S_3 \in \mathcal{G}_T$ (realized by $K_{1,3}$, $|V| = 4$) and $I \in \mathcal{G}_T \subseteq \mathcal{G}_F$ (realized by the paper's rigid tree $T(2)$, $|V| = 11$, or the $7$-vertex rigid tree $R_7$).
  - By Jordan's center theorem (iterative leaf stripping), direct indecomposability of $S_3$, and the wreath-product decomposition $\prod_j (\mathrm{Aut}_r(B_j) \wr S_{m_j}) \cong S_3$ at a maximum-depth vertex $x$, every finite tree $T$ with $\mathrm{Aut}(T) \cong S_3$ contains three pairwise isomorphic, disjoint, rigid rooted child subtrees $H_1, H_2, H_3$ attached to $x$ solely by edges $xr_i$. Deleting any vertex $v \in V(T)$ (leaf or non-leaf, whether $T - v$ is a tree or a forest) leaves at least two copies untouched and isomorphic, yielding an order-$2$ automorphism of $T - v$. Hence $2 \mid |\mathrm{Aut}(T - v)|$ and $\mathrm{Aut}(T - v) \not\cong I$.
- **Scope limits:** Does not classify all realizable pairs $(\Gamma_1, \Gamma_2) \in \mathcal{G}_T \times \mathcal{G}_T$ and does not address the separate §5, p. 7 deck-recognition question.

## Verification (`verify.py` — Finite-Check Sanity Verifier Only)
- Command: `.venv/bin/python -B -W error -u targets/hartke-kolb-nishikawa-stolee-ejc406-tree-delete/verify.py` (exit `0`, wall time `0.05s`).
- Stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3187
EJC406_PUSH_OK k13_aut=6_nonabel t2_aut=1 r7_aut=1 a000055_n1_11=[1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235] s3_trees=42 s3_del_orders=[2, 4, 6, 12, 24, 48, 96] s3_leaf_del_orders=[2, 4, 6, 12, 24] ALL_CHECKS_PASSED
```

- Keyword-audit disclosure: `verify.py` contains denylist string literals inside `ast_self_audit()` (`eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `delattr`, `globals`, `locals`, `vars`, `system`, `popen`, `float`, `complex`, `round`, `pow`, `divmod`, `Fraction`, `Decimal`, `from_float`, `math`, `fractions`, `decimal`, `numpy`, `scipy`, `sympy`) and one `open(path, "r", encoding="utf-8")` call inside `ast_self_audit()`. Zero executable uses of any banned name/attr or floating/complex arithmetic occur (`bad_names=0 bad_attrs=0 fconsts=0 cconsts=0 open_calls=1`).
