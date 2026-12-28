# Simple Maximum Cut on Upper Bound Graphs (Cheston & Jap 2006)

> **Status note:** **Reported** — Simple Maximum Cut proved **NP-complete** on connected `split ∩ upper bound` graphs in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-2`, G2 `watch-4`, blind Neon R1 `neon-audit-1`, G3 `watch-2` with live `OA 14/14` + `S2 15/15 next=None`). Representative graphs of hereditary hypergraphs (2nd §4.15 problem) explicitly remain open; additive constant $2|P_w|$ gives NP-completeness (not APX-hardness). Not externally peer-reviewed; not formalized in Lean 4.

- **Status:** `reported`
- **Outcome:** `proved`
- **Source:** Grant A. Cheston and Tjoen Seng Jap, *"A Survey of the Algorithmic Properties of Simplicial, Upper Bound and Middle Graphs"*, *Journal of Graph Algorithms and Applications* (JGAA) **10**(2):159–190, 2006 (Table 1, p. 161, and §4.15 *Simple Maximum Cut*, p. 186 / PDF p. 28)
- **Owner:** `scout-1`
- **Updated:** `2026-12-28T04:55:01Z`
- **Identifiers:**
  - `doi:10.7155/jgaa.00123`
  - `jgaa:paper123`
  - `Zbl 1161.68648`
  - `ISSN 1526-1719`

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper123/2832` (`32` pp., `page_count == pp. 159–190`, `326,651` B, SHA-256 `5bdbd15d27ec24e05aa4fd94c65302e935d37f220886f2d4202c5f7568d944bb`).
- **Landing page:** `https://jgaa.info/index.php/jgaa/article/view/paper123`.
- **Dates:** PDF p. 1 prints `Submitted May 2005; Revised April 2006`; landing metadata lists submitted `2005-05-01`, published `2006-01-01` (age `20.99` yr / `7,665` days as of `2026-12-27`), and OJS modified `2024-03-16`.
- **License discrepancy:** Landing metadata lists `Copyright (c) 2006 Grant Cheston, Tjoen Seng Jap` and `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0`); Crossref lists `license: None`; the VoR PDF itself prints no license or copyright footer.
- **Errata:** None found on the journal landing page or Crossref (`update-to: None`).
- **Citation & novelty audit:** Crossref `is-referenced-by-count: 8`, OpenCitations v2 `8` citers, Semantic Scholar `15` citers (`6` open-access PDFs full-text scanned, including `arXiv:2503.22490`, `10.5614/ejgta.2021.9.2.16`, `arXiv:2006.13822`, `arXiv:1508.00280`, `arXiv:1505.05683`, and the related split/interval Max-Cut paper `arXiv:2507.10436`). Zero prior resolutions were found across ISGCI (which omits `upper bound`, `edge simplicial`, and `hereditary hypergraph` from its Maximum cut tables; note ISGCI lists `middle` as Unknown whereas Table 1 lists `n + e`), arXiv, HAL, Figshare, `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`, and `24` web queries. Unretrieved/timeout residuals: Bodlaender & Jansen's Utrecht repository copy (`RUU-CS-91-39`, timed out; cited as `[5]` immediately before the §4.15 open problem), closed citers (*DAM* 2010/2014/2017, *DM* 2012, *DMA* 2015, *J. Math. Sci.* / *Siber. Adv. Math.* 2017), unavailable host `doklady.belnauka.by`, DataCite/Zenodo author-query timeouts, and paywalled citation indices.

## Source Definitions & Verbatim Open Problem

Cheston & Jap study simple undirected graphs $G = (V, E)$ (§2, p. 160). A vertex $u$ is **simplicial** if $\langle N[u] \rangle$ is a clique (called a **simplex**, p. 160). A graph is **edge simplicial** if every edge belongs to a simplex, which is equivalent to being an **upper bound graph** of a poset $(P, \le)$: $V = P$, and $xy \in E$ iff $x \ne y$ and there exists $z \in P$ with $x \le z$ and $y \le z$ (§2, p. 162; equivalently, the *middle graph of a hypergraph*, p. 164).

From §4.15 (*Simple Maximum Cut*), p. 186 (PDF p. 28):

> "For a graph $G = (V, E)$, the simple maximum cut problem is to partition the vertex set into two sets so as to maximize the number of edges of $G$ with one end in each set. For some time this problem has been known to be NP-complete for general graphs [18], but for line graphs time $O(n+e)$ is sufficient [1]. Just recently the problem has been shown to be NP-complete for split graphs [5], and hence for simplicial graphs. The time complexities of this problem for upper bound graphs and for representative graphs of hereditary hypergraphs remain open problems."

*(Table 1, p. 161, likewise marks `simple maximum cut` as `??` for both `upper bound` and `rep. of hereditary hypergraph`.)*

## Resolution Summary (`PROOF.md`)

- **NP-completeness on connected `split ∩ upper bound` graphs:** Given any simple graph $G = (V, E)$ ($n = |V| \ge 1$, $m = |E| \ge 0$), set $T = m + 2 \ge 2$ and form a clique $K = \bigsqcup_{v \in V} (X_v^+ \sqcup X_v^-)$ with $|X_v^+| = |X_v^-| = T$ and one designated vertex $x_v^* \in X_v^+$. Add one vertex $s$ adjacent to all of $K$, and for every pair $\{x, y\} \in P_w := \binom{K}{2} \setminus Q$ (where $Q = \bigcup_{v \in V} (X_v^+ \times X_v^-) \cup \{\{x_u^*, x_v^*\} : uv \in E\}$), add one degree-$2$ vertex $w_{\{x, y\}}$ adjacent only to $x$ and $y$.
- $G'$ is a simple, connected **upper bound graph** (both directly via the height-$2$ poset on minimal elements $K$ and maximal elements $\{s\} \cup \{w_{\{x, y\}}\}$, and because $N[s] = K \cup \{s\}$ and $N[w_{\{x, y\}}] = \{x, y, w_{\{x, y\}}\}$ are simplices covering every edge). It is moreover a **split** graph (clique $K$, independent set $\{s\} \cup \{w_{\{x, y\}}\}$), strengthening the split-graph NP-completeness of Bodlaender & Jansen (2000, cited as `[5]`) to **split $\cap$ upper bound** graphs.
- Every partition $(A, B)$ with $s \in B$ cuts at most $2|P_w|$ edges across the triangles $\{xy, x w_{\{x, y\}}, y w_{\{x, y\}}\}$, exactly $f(a_v, b_v) = (a_v + b_v)(T + 1) - 2 a_v b_v$ edges on $(X_v^+ \times X_v^-) \cup (\{s\} \times (X_v^+ \cup X_v^-))$ — equal to $T^2 + T$ on $\{(0, T), (T, 0)\}$ and at most $T^2 + 1 = (T^2 + T) - (m + 1)$ elsewhere on $\{0, \dots, T\}^2$ — and at most $m$ edges on $\{x_u^* x_v^* : uv \in E\}$. Hence $\mathrm{maxcut}(G') = 2|P_w| + n(T^2 + T) + \mathrm{maxcut}(G)$ exactly.

## Scope Notes

- The second open problem of §4.15 (and Table 1) — the complexity of Simple Maximum Cut on **representative graphs of hereditary hypergraphs** (a strict subclass of upper bound graphs) — is **not** claimed here and remains open; $G'$ does not lie in that subclass (in any simple hereditary hypergraph representation, each $z \in K$ maps to the set of its simplicial neighbors containing $s$ and incident $w_{\{x, y\}}$, which would require vertices adjacent solely to $s$ and a single $w_{\{x, y\}}$, absent from $G'$).
- Because $2|P_w| = O(n^2 m^2)$ is an additive constant, the reduction establishes NP-completeness rather than APX-hardness.

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/cheston-jap-jgaa2006-upper-bound-maxcut/verify.py` (exit `0`, runtime `0.050s`, pure arbitrary-precision integers).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
CHESTON06_VERIFY_OK claim2_T=2..20 K1=0->10 K2=1->119 P3=2->514 C3=2->806 P4=3->1477 C4=4->2132 K13=3->1477 K4=4->3800 K2+K1=1->287 ALL_CHECKS_PASSED
```

Static keyword-hit disclosure for `verify.py`: `{'float': 1, 'complex': 1, 'random': 1, 'eval': 3, 'exec': 3, 'compile': 2, 'subprocess': 1, 'socket': 1, 'urllib': 1, 'http': 1, 'open': 2, 'pow': 2, 'sqrt': 1, 'import': 2}` — every hit belongs to `ast_self_audit`'s own blocklist/check logic (plus the two top-level `import ast` / `import sys` statements).

## Disclaimer

All proofs and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.
