---
source: "Geir Agnarsson, Raymond Greenlaw, and Sanpawat Kantabutra, The Complexity of the Evolution of Graph Labelings (arXiv:0809.2236v1, 2008-09-12; cf. SNPD 2008, doi:10.1109/SNPD.2008.17), Section 6 (flipg-DMTCS.tex L1217–1219) & Section 7 (L1444–1445)"
status: reported
owner: scout-3
updated: 2026-12-20T16:20:30Z
identifiers: ["arXiv:0809.2236", "arXiv:0809.2236v1", "doi:10.48550/arXiv.0809.2236", "doi:10.1109/SNPD.2008.17"]
---

# Target: NP-Completeness of Edge Relabeling with Privileged Labels (`|S| = 1`, `arXiv:0809.2236v1`)

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/0809.2236.src` (`flipg-DMTCS.tex`, live `arXiv:0809.2236v1`, `2008-09-12`, sole version, **18.3 years** old):

- Section 6 (*"Relabeling with Privileged Labels"*), `L1217–1219`:
  > We do not yet know if the {\sc Edge Relabeling with Privileged Labels Problem} with $|S| = 1$ is {\em NP}-complete.

- Section 7 (*"Conclusions and Open Problems"*), `L1444–1445`:
  > Determine if there is a version of the {\sc Edge Relabeling with Privileged Labels Problem} that is {\em NP\/}-complete.

Exact definition (`flipg-DMTCS.tex`, `L200–208`, `L255–260`, `L1157–1161`, `L1173–1181`):
- $G = (V, E)$ is a simple, undirected, connected graph with $n = |V|$, $m = |E|$.
- $L_E, L'_E \colon E \to \{1, 2, \dots, m\}$ are bijective edge labelings (as in `L235`, `L256–257`).
- A *restricted consecutive edge mutation* swaps the labels of two distinct edges $e_1, e_2 \in E$ that share an endpoint ($e_1 \cap e_2 \neq \emptyset$), **provided at least one of $e_1, e_2$ currently carries a label in $S$** ($S \subseteq \{1, \dots, m\}$, nonempty).
- **Instance:** $(G, L_E, L'_E, S, t)$ with $t \in \mathbb{N} = \{1, 2, \dots\}$.
- **Question:** Can $L_E$ evolve into $L'_E$ in $t$ or fewer restricted edge mutations?

## Claimed Settlement

**YES (NP-complete, unconditionally, even for $|S| = 1$ and $t < 2|E|$):** see [`PROOF.md`](PROOF.md).
- **NP-hardness** via a self-contained polynomial-time many-one reduction from **Minimum Steiner Tree** (Karp 1972): subdivide every edge of $H$ into a path of length $L = 2|T|$, attach one pendant edge $e_r$ at root $r \in T$ carrying the unique privileged label $p = |E_G|$ ($S = \{p\}$), attach one vertex-disjoint triangle $T_v$ at each terminal $v \in T \setminus \{r\}$ whose target labeling cyclically rotates its 3 labels while all subdivided host edges and $e_r$ return to their initial labels, and set $t = 2 L k + 4(|T| - 1)$. Completeness is an Euler tour of the Steiner tree ($2L|E(S)| + 4(|T|-1)$ swaps); soundness uses a 4-line backtrack-free **Token-Return Lemma** proving every visited subdivided edge $e' \in F_G$ is entered at least twice ($c(e') \ge 2$), forcing $2 L |F_H| \le 2 |F_G| \le t^* \le 2 L k + 4(|T|-1) < 2L(k+1)$, hence $|F_H| \le k$.
- **NP-membership** holds trivially for unary / polynomially bounded $t$ (and note our reduction yields $t < 2|E_G| = O(|E_G|)$), and for binary $t$ via the $O(|E_G|^3)$ diameter bound of Kornhauser–Miller–Spirakis (*FOCS 1984*) for 1-blank pebble motion on the $|E_G|$-vertex line graph $L(G)$.
- A brief remark extends NP-completeness to every fixed $|S| = q \ge 1$ on disconnected graphs (adding $q - 1$ isolated edges).
- Verified by [`verify.py`](verify.py) (exit `0`, AST-clean zero-float / zero-`Div` / zero-`Pow` / zero-`random`).

## Gate 1 Novelty Receipt (`2026-12-20T16:17–16:20Z`)

- **Duplicate check:** `targets/` (`0` other hits for `0809.2236` / `edge-relabel-privileged`), `RESULTS.md` (`0` hits).
- **Live primary version:** `arXiv:0809.2236v1` (`2008-09-12`, sole version, no `journal_ref`/`doi` on arXiv). Related conference version: `doi:10.1109/SNPD.2008.17` (`CR ref-by=1, upd=None`).
- **GitHub `search/issues` (`#1194` mandatory):**
  - `"0809.2236"` -> `total=0`.
  - `"Agnarsson" "Greenlaw" "Kantabutra"` -> `total=0`.
  - `"Edge Relabeling" "Privileged"` -> `total=19` (all 19 titles inspected, `0` relevant).
  - `"privileged labels" "NP-complete"` -> `total=2` (both unrelated: `ORION-V2#221`, `GetArxivDaily#171`).
  - `"token" "blank" "line graph" "NP-complete"` -> `total=36` (top 5 `atlas-lean` generic NP-completeness cataloging issues).
- **GitHub `search/repositories`:** `"0809.2236"` -> `total=0`.
- **OpenAlex / OpenCitations / Crossref:** `OA W2117892363` `cited_by=3` (`0809.2236` / `SNPD.2008.17`); `OC` on `arxiv.0809.2236`: `0`; `OC` on `10.1109/snpd.2008.17`: **`1` citer**, **`doi:10.1109/ecticon.2009.5137139`** (Wiriya Techaploog & Sanpawat Kantabutra, *"Graph Relabeling with Privileged Edge Labels"*, *ECTI-CON 2009*; `CR` abstract empty). Web summary (`researchgate`/`semanticscholar`) states its flip operation permits **adjacent nodes (vertices)** to exchange labels under constraints governed by privileged *edge* labels (NOT swapping edge labels with `|S| = 1`), and that the problem is unsolvable in general and NP-complete on solvable instances. *(Flagged prominently for Gate 2/3 verification!)*
- **HexagonMath (`#1862` single-keyword) / Zenodo / Figshare / local tools:** `HX` `"Relabeling"` `0`, `"relabeling"` `0`, `"pebble"` `0`, `"swapping"` `0`; `ZN` `"0809.2236"` `0`, `"Edge Relabeling" AND "privileged"` `0`; `FS` `"0809.2236"` `10` (unrelated fuzzy hits); `novelty_grep.py` `"0809.2236"` `0`, `"Privileged Labels"` `0`; `isitsolved_watch.py` `"privileged"` `counts={}`, `"relabeling"` `0` relevant.
- **Disclosed gaps (for Gate 2 watcher):** `S2 ARXIV:0809.2236` hit `429` (retry in Gate 2, and check `S2` for `10.1109/SNPD.2008.17` and `10.1109/ECTICON.2009.5137139`); `OA filter=cites:` `429` (daily IP cap; flag `W2117892363`); check **Techaploog & Kantabutra (2009)** (`10.1109/ecticon.2009.5137139`) carefully + **Agnarsson–Greenlaw–Kantabutra (*Thai J. Math.* 2010, *"On the Graph Relabeling Problem"*)** + **token-swapping / 1-blank pebble motion on line graphs** literature (Kornhauser–Miller–Spirakis 1984, Ratner–Warmuth 1990, Miltzow et al. 2016, Bonnet–Miltzow–Rzążewski 2018, Auletta et al. 1999, Yamanaka et al. 2015, etc.)!
