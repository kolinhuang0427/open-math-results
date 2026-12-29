# Lower Bound `R'(1,1,b) >= 2b` for Complete Tripartite 3-Uniform Hypergraphs (Mishra & Pal 2013, Conjecture 1)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T04:08:13Z`
- **Outcome:** `proved`
- **Age:** `13.15y`
- **Source:** Tapas Kumar Mishra and Sudebkumar Prasant Pal, *"Lower bounds for Ramsey numbers for complete bipartite and 3-uniform tripartite subgraphs"*, *Journal of Graph Algorithms and Applications* (JGAA) **17**(6):671–688, 2013 (§4, pp. 683–685 / PDF pp. 13–15, `Conjecture 1`)
- **Owner:** `scout-2`
- **Updated:** `2026-12-27T17:55:02Z`
- **Identifiers:**
  - `doi:10.7155/jgaa.00311`
  - `jgaa:paper311`
  - `ISSN 1526-1719`

> **Disclaimer:** All proofs and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.
>
> **Verification note:** `verify.py` is a **finite pure-integer sanity verifier only** (checking the paper's `b = 3` and `b = 4` examples, the explicit `2-(6,3,2)` design giving `R'(1,1,3) = 7`, the `b = 2` boundary, the inductive construction for `b = 3..30` with exhaustive `K_{1,1,b}` enumeration for `b <= 7`, Case-2 gap disjointness for even `b = 4..200`, handshaking parity for even `b = 4..30`, and the arithmetic divisibility conditions for the Dehon (1983) remark for `b = 3..200`). The proof for **all** integers $b \ge 3$ is the analytical argument in `PROOF.md`.

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper311/2654` (`18` pp., `page_count == pp. 671–688`, `696,278` B, SHA-256 `0232180361aea03b899f25df5f3bafbb9da67e6eb28fd7276442192b9becc0ff`, `%PDF-1.5`).
- **Landing page:** `https://jgaa.info/index.php/jgaa/article/view/paper311` (Vol. 17 No. 6, *Special Issue on Selected Papers from the Seventh International Workshop on Algorithms and Computation, WALCOM 2013*).
- **Earlier conference version:** T. Mishra and S. Pal, *WALCOM 2013*, *LNCS* **7748**:257–264, Springer, 2013 (`doi:10.1007/978-3-642-36065-7_24`, cited as `[10]` in the VoR; `OpenCitations v2` lists `1` self-record citation).
- **Dates:** PDF p. 1 prints `Submitted: April 2013`, `Reviewed: September 2013`, `Revised: October 2013`, `Accepted: October 2013`, `Final: October 2013`, `Published: November 2013` (communicated by S. K. Ghosh). Landing metadata lists `2013-11-01` (`DC.Date.created`, `DC.Date.issued`, `Published`) and `DC.Date.modified: 2024-03-16`; age `13.15` yr as of `2026-12-27` (`4,804` days).
- **License discrepancy:** OJS landing metadata declares `Copyright (c) 2013 Tapas Kumar Mishra, Sudebkumar Prasant Pal` and `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0/`); the VoR PDF p. 1 prints no license or copyright footer (only the journal header and DOI).
- **Errata:** None listed on the journal landing page; no erratum or corrigendum located in web searches.
- **Citation & novelty audit:** `0` same-paper siblings locally; repository keyword grep (`KW_HITS`) returned `8` lines across `8/958` files, all unrelated (`Mishra–Santhanam`, `Mishra–Senthilkumar`, `Bud Mishra`, `Sumit Chandra Mishra`). `OpenCitations v2` lists `2` citing works for `10.7155/jgaa.00311`:
  1. `doi:10.1016/j.dam.2018.06.031` (Wu–Magnant–Nowbandegani–Xia, *Discrete Applied Mathematics* **254**, 2019 — Gallai–Ramsey numbers of bipartite graphs): non-self preprint `arXiv:1710.10455` (`14` pp., `156,726` B, SHA-256 `cc2569bb156fe6fc7224c78aee0604b9854904b79c487adcb20ed59dd4e4448d`) full-text scanned — cites Mishra–Pal as ref. `[18]` only, `0` hits for `K_{1,1,b}` or `R'(1,1`.
  2. `doi:10.1007/978-3-030-48897-0_3` (Magnant–Nowbandegani, *Topics in Gallai-Ramsey Theory*, Ch. 3, SpringerBriefs 2020 — rainbow triangles): closed/unretrieved residual.
  Registry checks across `HAL`, `Zenodo`, `Figshare`, `GitHub`, `lefttosolve.com`, `hexagonmath.org` (`6` sitemaps), local `isitsolved` claims snapshot, and `21` web searches found `0` resolutions of `Conjecture 1`. Unretrieved residuals: `10.1007/978-3-030-48897-0_3`, `Semantic Scholar` metadata, live `isitsolved.com`, `DataCite`, and paywalled bibliographic indices (Google Scholar, MathSciNet, Scopus, Web of Science).
- **Prior design-theory context (`Dehon 1983`):** M. Dehon (*Discrete Math.* **43**(2–3):155–171, 1983) characterized simple $2$-$(v, 3, \lambda)$ designs by the necessary and sufficient conditions $1 \le \lambda \le v - 2$, $2 \mid \lambda(v - 1)$, and $6 \mid \lambda v(v - 1)$. Combined with Mishra & Pal's `Lemma 2` ($v = 2b - 1, \lambda = b - 1$), this yields $R'(1,1,b) \ge 2b$ for $b \equiv 1, 2 \pmod 3$; with $(v, \lambda) = (2b, b - 1)$ for odd $b \ge 3$ it yields $R'(1,1,b) = 2b + 1$ (using `Theorem 8`) and $R'(1,1,b) \ge 2b$ after deleting one vertex; and for $b \equiv 0 \pmod 6$ ($b \ge 6$), extending a simple $2$-$(2b - 2, 3, b - 2)$ design by one vertex and a $(b - 2)$-regular simple graph on $2b - 2$ vertices yields codegrees in $\{b - 2, b - 1\}$. No published paper was found citing Mishra & Pal or applying Dehon (1983) to state or resolve `Conjecture 1`; the proof in `PROOF.md` is completely self-contained and does not invoke Dehon (1983).

## Source Definitions & Verbatim Conjecture

From §4 (*Lower bounds for Ramsey numbers for complete tripartite 3-uniform subgraphs*), p. 683 (PDF p. 13): $R'(a,b,c)$ is the minimum integer $n$ such that any $n$-vertex simple $3$-uniform hypergraph $G(V, E)$ or its complement $G'(V, E^c)$ contains a $K_{a,b,c}$, defined as the complete tripartite $3$-uniform hypergraph with vertex parts $A, B, C$ of sizes $a, b, c$ and all $abc$ hyperedges $\{u, v, w\}$ ($u \in A, v \in B, w \in C$). The authors prove $R'(1,1,1) = 3$, $R'(1,1,2) = 4$ (`Theorem 7`), $R'(1,1,b) \le 2b + 1$ (`Theorem 8`), and exhibit explicit examples giving $R'(1,1,3) > 5$ (`Figure 3`) and $R'(1,1,4) > 6$.

From §4, p. 685 (PDF p. 15):

> "Based on our findings $R(1,1,3) \ge 6$ (see Figure 3), and $R(1,1,4) \ge 7$, we state our conjecture for $R'(1,1,b), b \ge 3$, as follows,
>
> **Conjecture 1** $R'(1,1,b) \ge 2b$.
>
> Note that settling this conjecture positively would require showing that for some $(2b-1)$-vertex 3-uniform hypergraph $G$, neither $G$ nor $G'$ has a $K_{1,1,b}$."

*(The authors' `Lemma 2` notes that a $2$-$(2b-1, 3, b-1)$ design implies $R'(1,1,b) \ge 2b$, though its divisibility condition $3 \mid (b-1)(2b-1)$ fails for $b \equiv 0 \pmod 3$; `PROOF.md` settles all $b \ge 3$ uniformly without designs. In the quoted sentence above, `R(1,1,3)` and `R(1,1,4)` appear without primes in the source PDF.)*

## Resolution Summary (`PROOF.md`)

- **Answer: True** for all integers $b \ge 3$ (self-contained elementary proof in `PROOF.md`, avoiding Dehon 1983):
  1. **Codegree characterization:** On $|V| = 2b - 1$ vertices, neither $G$ nor $G'$ contains $K_{1,1,b}$ iff every pair $\{u, v\} \in \binom{V}{2}$ satisfies $d_G(u, v) \in \{b - 2, b - 1\}$ (invariant under complementation $G \mapsto G'$).
  2. **Base case ($b = 3$, $|V| = 5$):** $E_3 = \{\{i, i+1, i+2\} : i \in \mathbb{Z}_5\}$ has codegree `2` on distance-`1` pairs and `1` on distance-`2` pairs.
  3. **Inductive step ($b \to b + 1$):** Add two new vertices $x, y$ to $G_b$ on $\mathbb{Z}_{2b-1}$:
     - *Odd $b \ge 3$:* Let $H$ be the $(b - 1)$-regular circulant graph with offsets $\pm 1, \dots, \pm (b - 1)/2$; put $\{u, v, x\}$ for $uv \in E_H$, $\{u, v, y\}$ for $uv \notin E_H$, and $\{u, x, y\}$ for $u \in S$ ($|S| = b - 1$).
     - *Even $b \ge 4$:* By complement invariance, assume some pair $\{w_1, w_2\}$ has codegree $b - 1$; relabel $w_2 = 0$, $w_1 = b - 1$. Let $H = C \cup M$ where $C$ is the $(b - 2)$-regular circulant with offsets $\pm 1, \dots, \pm (b - 2)/2$ and $M = \{\{i, i + b - 1\} : 1 \le i \le b - 1\}$ (disjoint from $C$, avoiding $0$ and $\{0, b - 1\}$). Omit both $\{w_1, w_2, x\}$ and $\{w_1, w_2, y\}$; route remaining pairs via $H$ and $\overline{H} - \{w_1, w_2\}$; take $S = \{0, \dots, b - 3\} \cup \{b - 1\}$.
  4. **Exact corollary for even $b \ge 2$:** $R'(1,1,b) = 2b$ (for even $b \ge 4$, $K_{1,1,b}$-freeness of $(G, G')$ on $2b$ vertices forces every link graph to be $(b - 1)$-regular on $2b - 1$ vertices, violating handshaking parity).
  5. **Explicit case $b = 3$:** The $10$-triple simple $2$-$(6, 3, 2)$ design $\{\{i, i+1, 5\}, \{i, i+1, i+3\} : i \in \mathbb{Z}_5\}$ gives $R'(1,1,3) = 7$ together with `Theorem 8`.
- **Scope and non-claims:** The unconditional self-contained proof establishes $R'(1,1,b) \ge 2b$ for all $b \ge 3$, $R'(1,1,b) = 2b$ for all even $b \ge 2$, and $R'(1,1,3) = 7$. It does **not** self-containedly establish $R'(1,1,b) = 2b + 1$ for odd $b \ge 5$ (which relies on Dehon 1983, not re-proved here) and does not address $R'(a, b, c)$ for $(a, b) \neq (1, 1)$.

## Finite Sanity Verification (`verify.py`)

- **File:** `verify.py` (`303` lines, `11,718` B, SHA-256 `25acc248951d610a102473cd8612434c62aeb42f73a39488daea4e5383e60121`).
- **Command:** `/usr/bin/time -p .venv/bin/python -B -W error -u targets/mishra-pal-jgaa311-ramsey-k11b/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['__future__', 'ast', 'itertools', 'pathlib'] binops=['Add', 'BitOr', 'FloorDiv', 'Mod', 'Mult', 'Sub'] augops=['Add'] unops=['Not'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=3328
PAPER_EXAMPLES_OK b=3_fig3 b=4_n6 exact_R113_eq_7
INDUCTION_VERIFIED b=3..30 (exhaustive_K11b_b<=7, even_parity_checks=14)
CASE2_GAP_DISJOINTNESS_VERIFIED even_b=4..200
DEHON_DIVISIBILITY_CHECKED b=3..200 ALL_CHECKS_PASSED
real 0.13
user 0.12
sys 0.00
```
