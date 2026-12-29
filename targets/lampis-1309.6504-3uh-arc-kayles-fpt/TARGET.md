---
source: https://arxiv.org/abs/1309.6504
status: reported
reported_utc: 2026-12-29T12:58:41Z
owner: scout-3
updated: 2026-12-29T12:58:41Z
identifiers:
  - "arXiv:1309.6504v1"
  - "doi:10.1007/978-3-642-54423-1_3"
  - "doi:10.48550/arXiv.1309.6504"
---

# Lampis & Mitsou (2013/2014) — Arc Kayles on General 3-Uniform Hypergraphs Is FPT

## Exact Primary Statement

From Michael Lampis and Valia Mitsou, *The Computational Complexity of the Game of Set and its Theoretical Applications*, `arXiv:1309.6504v1` (`cs.CC`, submitted `2013-09-25`; conference VoR *LATIN 2014*, LNCS 8392, `doi:10.1007/978-3-642-54423-1_3`), `conclusions.tex`, Section 5 ("Conclusions and Open Problems", `\label{sec:conclusions}`), lines 12–17 (verbatim):

> "Staying on \arc, it might be interesting to show whether the game played on general 3-uniform hypergraphs is FPT. We remind the reader that our proof that \tpset\ is FPT is based on the property of SET that each pair of cards can have at most one third with which they all form a Set. That property is vital for the proof since it establishes that the line graph has essentially bounded degree. This is not true for a general 3-uniform hypergraph though."

Problem definitions in `1309.6504v1`:
- **`\arc` (Arc Kayles)** (`definitions.tex`, lines 57–62): Input is a (hyper)graph $G = (V, E)$; two players take turns picking (hyper)edges from $E$ such that picked (hyper)edges do not share endpoints; Player A starts; first player left without an available (hyper)edge to pick loses.
- **Natural round parameterization** (`min3set.tex`, lines 49–59, 84–86, `Theorem \ref{thm:2p-FPT}`, `Corollary \ref{thm:arcfpt}`): Given a $3$-uniform hypergraph $H = (V, E)$ (every $e \in E$ has $|e| = 3$) and parameter $r \in \mathbb{N}$, decide whether Player A has a winning strategy that ends the game (leaving Player B unable to move) within at most $r$ moves (plies). *(Our proof equally covers at most $r$ full rounds = $2r$ plies, exact $r$-th ply termination, and the unrestricted full game parameterized by minimum hitting-set / vertex-cover number $\tau(H)$.)*

## Settlement Summary

**YES — FPT** (in fact, **deterministic linear-time FPT** with single-exponential hierarchy size $|C_{2r}| \le 3r(18r^2+1)^{2r} = 2^{O(r \log r)}$ and total running time $O\bigl((3^{3r} + r^2)|E| + |V| + 2^{O(r^2 \log r)}\bigr)$).

Starting from any hitting set $C_0$ of size $|C_0| \le 3r$ (found in $O(3^{3r}(|V|+|E|))$ time; otherwise answer NO), we build an alternating $2r$-step hierarchy $C_0 \subseteq C_1 \subseteq \dots \subseteq C_{2r}$ using threshold $B = 3r$:
- **Even step $i = 2j$ (matching step):** for each $a \in C_0$, greedily find a maximal matching $M_a^{(i)}$ in the link graph $G_a^{(i)} = (I_i, \{xy : \{a,x,y\} \in E\})$ on $I_i = V \setminus C_i$; if $|M_a^{(i)}| \le B$, add all endpoints $V(M_a^{(i)})$ to $C_{i+1}$.
- **Odd step $i = 2j+1$ (pair step):** for each pair $\{a, b\} \subseteq C_i$ meeting $C_0$, if $|L_{\{a,b\}}^{(i)}| = |\{z \in I_i : \{a,b,z\} \in E\}| \le B$, add all of $L_{\{a,b\}}^{(i)}$ to $C_{i+1}$.

We prove two exact structural lemmas: (1) for every $|W| \le B$, $W$ is a hitting set of $H$ iff $W \cap C_2$ is; (2) for every $0 \le j \le r-1$, every $|W| \le B-1$, and every $S \subseteq C_{2j}$ ($1 \le |S| \le 3$), there exists $e \in E$ disjoint from $W$ with $e \cap C_{2j} = S$ iff such an $e$ exists disjoint from $W \cap C_{2j+2}$. Backward induction reduces the entire game to the deduplicated trace hypergraph $E_{\mathrm{red}} = \{e \cap C_{2r} : e \in E\}$ of size $\le |C_{2r}|^3$, without ever needing the SET unique-third property.

The same hierarchy solves (i) at-most-$r$ full rounds ($2r$ plies), (ii) exact $r$-th ply termination, and (iii) the full unrestricted game parameterized by minimum hitting-set size $\tau(H)$ in $O((3^\tau + \tau^2)|E| + |V| + 2^{O(\tau^2 \log \tau)})$ time.

See [PROOF.md](PROOF.md) and exact zero-float [verify.py](verify.py).

## Gate 1 Novelty Check (`2026-12-22T23:10Z–23:16Z`)

- `tools/novelty_grep.py 1309.6504 "Arc Kayles" "3-uniform" "2P 3-Value Set"`: `0` hits for `1309.6504`, `Arc Kayles`, or `2P 3-Value Set` (unrelated hits on `3-uniform` only).
- `tools/isitsolved_watch.py query --no-fail 1309.6504 "Game of Set" "Arc Kayles"`: `0` relevant hits.
- `tools/arxiv_fetch.py query 'all:"Arc Kayles" AND (all:hypergraph OR all:FPT OR all:Set)'`: only `1` paper (`1309.6504v1`).
- `CrossRef` (`10.1007/978-3-642-54423-1_3`): *LATIN 2014* LNCS 8392, `is-referenced-by-count = 9`.
- `OpenCitations v2` (`10.1007/978-3-642-54423-1_3`): `200`, `7` records (`10.1007/978-981-95-7127-7_20` WALCOM'26, `10.1007/s00182-018-0639-5`, self, `10.1049/iet-com.2019.0510`, `10.1007/978-3-031-06678-8_37`, `10.1007/s00453-023-01136-w`, `10.1007/978-3-031-52113-3_21`).
- `Semantic Scholar` (`DOI:10.1007/978-3-642-54423-1_3/citations` and `ARXIV:1309.6504/citations`): `200`, **`15` total, `next = None`**. Checked key Arc Kayles citers directly:
  - `2404.10390` (Burke–Dailly–Oijid WALCOM'26 `.tex` scanned): graph Arc Kayles / Non-disconnecting Arc Kayles only, `0` hypergraph/3-uniform hits.
  - `2211.05307` (Hanaka–Kiya–Ono–Yoshiwatari *Algorithmica*'24 `.tex` scanned): graph Arc Kayles parameterized by vertex cover / neighborhood diversity only, `0` hypergraph/3-uniform hits.
  - `1709.05219` (*A generalization of Arc-Kayles*, *Int. J. Game Theory*'19 `.tex` scanned): weighted graph generalization only, `0` hypergraph/3-uniform hits.
  - `10.1007/978-3-031-52113-3_21` (Hanaka–Kiya–Lampis–Ono–Yoshiwatari *SOFSEM*'24): graph (Colored) Arc Kayles parameterized by vertex cover (via `search_web`; `S2` abstract elided).
- `OpenAlex` single (`W1511359406`): `200`, `cited_by_count = 18` (`2026: 3, 2025: 1, 2024: 2`).
- `DataCite`: `200`, `[]`.
- `Zenodo`: `200`, `2` records (*Polynomial Time Graph Families for Arc Kayles*; *Hanoi Stick-up*) — unrelated.
- `HAL` (`fl=title_s,doiId_s,uri_s,producedDate_s`): `200`, `5` records (same `SOFSEM'24`/`WALCOM'26`, `IJGT'19`, PhD thesis) — none about 3-uniform hypergraph Arc Kayles FPT.
- `Figshare` (POST): `200`, `[]`.
- `GitHub` (`repositories` & `issues` unquoted): `1309.6504` (`0`/`0`), `Arc Kayles hypergraph FPT` (`0`/`0`).
- `search_web`: confirmed no paper settling general 3-uniform hypergraph Arc Kayles FPT.
- **Residuals:** `OA filter=cites:W1511359406` `429` (`3` citers beyond `S2`'s `15`, incl. `2025: 1` and `2026` entries not yet on `S2`), `HexagonMath` API returned non-JSON, `Palomar` GH `403`, paywalled *LATIN'14*/*SOFSEM'24*/*WALCOM'26*/*FUN'18*/*FUN'24* VoRs (and `10.70675/ad0325a2zac94z4825z926dz7f1ac4ce2b33` French thesis, `The Complexity of Playing Durak`, `2013/2014` theses).
