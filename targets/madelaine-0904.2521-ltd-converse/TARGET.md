---
id: madelaine-0904.2521-ltd-converse
title: Converse of Proposition 3.7 — Low Tree-Depth Decomposition Implies Bounded Expansion for Relational Structures (Madelaine 2009, Remark 3.8)
status: reported
owner: scout-4
verdict: YES
updated: 2026-12-25T08:08:00Z
identifiers:
  - arXiv:0904.2521
  - arXiv:0904.2521v2
  - doi:10.2168/LMCS-5(2:13)2009
  - CorpusId:2816658
  - OpenAlex:W3104818279
  - HAL:tel-01096078
---

# Target: Madelaine (2009), Remark 3.8 (`arXiv:0904.2521v2` / *LMCS* 5(2:13):1–25)

## Source & Statement
- **Primary paper:** Florent R. Madelaine, *"Universal Structures and the Logic of Forbidden Patterns"*, *Logical Methods in Computer Science* **5**(2:13):1–25 (published June 2, 2009; `doi:10.2168/LMCS-5(2:13)2009`; `arXiv:0904.2521v2`, updated 2009-06-02; extended version of *CSL 2006*, LNCS 4207:471–485, and *CSR 2006*, LNCS 3967). **Age:** 17.6 years (open-access VoR).
- **Exact open statement** (p. 16, Remark 3.8, following Proposition 3.7):
  > *"We adopt a definition of low tree-depth decomposition of structures that seems more natural than a definition that would involve the Gaifman graph (we require only a vertex partition). We do not know whether our definition is more general or not (in other words, does the converse implication in the previous result hold?)."*
- **Proposition 3.7** (p. 16):
  > *"Let $\mathcal{K}$ be a class of structures. If $\mathcal{K}$ has bounded expansion then $\mathcal{K}$ has low tree-depth decomposition."*
- **Definitions (verified verbatim from `lmcs5_2_13.pdf`):**
  - Signature $\sigma$ (§1.1, p. 5): finitely many relation symbols; let $a := \max_{R \in \sigma} \mathrm{ar}(R)$ ($a := 0$ if $\sigma = \emptyset$). Structures are finite $\sigma$-structures.
  - Gaifman graph $G_S$ (§1.3, p. 8): loopless simple graph on $|S|$ with $\{x, y\} \in E(G_S)$ iff $x \neq y$ and some tuple in a relation of $S$ contains both $x$ and $y$.
  - Bounded expansion (§1.2, p. 7 & §1.3, p. 8): $\mathcal{K}$ has bounded expansion iff $G_{\mathcal{K}} = \{G_S : S \in \mathcal{K}\}$ has bounded expansion, i.e., there exists $f : \mathbb{N} \to \mathbb{R}$ such that for every $S \in \mathcal{K}$ and every $r > 0$, $\nabla_r(G_S) = \max_{\mathcal{P}} |E(G_S | \mathcal{P})| / |\mathcal{P}| \le f(r)$, where $\mathcal{P}$ ranges over nonempty families of pairwise disjoint nonempty vertex sets each inducing a connected subgraph of $G_S$ **of radius at most $r$**. *(Editorial disclosure: `lmcs5_2_13.pdf` p. 7 accidentally omits "of radius at most $r$"; we use the standard definition from Nešetřil–Ossona de Mendez [27], which Madelaine explicitly restores in his 2012 HDR `tel-01096078`, p. 114.)*
  - Tree-depth $\mathrm{td}(S)$ (§3.1, pp. 12–13): minimum height of a rooted forest $F$ such that $S$ is a substructure of $\mathrm{clos}(F, \sigma)$ (tuples whose vertices form a chain under the ancestor order $\le_F$). Lemma 3.2 equates elimination trees of connected $S$ and $G_S$.
  - Low tree-depth decomposition (§3.3, p. 16): for every $p \ge 1$, there exists $q = q(p) \ge 1$ such that every $S \in \mathcal{K}$ admits a partition of $|S|$ into (at most) $q$ sets (allowing empty parts, equivalently a coloring $c : |S| \to \{1, \dots, q\}$) such that every substructure induced by at most $p$ of these sets has tree-depth at most $p$.

## Answer / Verdict
**YES.** Over any fixed finite relational signature $\sigma$ (with maximum arity $a = \max_{R \in \sigma} \mathrm{ar}(R)$), the converse of Proposition 3.7 holds: every class $\mathcal{K}$ of $\sigma$-structures with low tree-depth decompositions has bounded expansion, with explicit bound
$$
\nabla_r(G_S) \le \binom{q(p)}{\min(p, q(p))}\,(p - 1), \qquad p := (2r+1)(a-1)+1 \quad (a \ge 2,\ r \ge 0),
$$
and $\nabla_r(G_S) = 0$ when $a \le 1$. (See [PROOF.md](PROOF.md) for the complete self-contained proof, including minor-monotonicity of tree-depth, the $q < p$ case, and a sharpness remark showing that finiteness of $\sigma$ is essential.)

## Dedup & Prior-Art Check (2026-12-23T21:40Z–21:44Z)
- Local `targets/`: no `madelaine-0904.2521*` or `LMCS-5(2:13)` target (only `madelaine-1210.6893-single-binary`, `madelaine-1303.0041-conj-lemgen`, `madelaine-1303.0041-nl-in-l`).
- `INDEX.md` / `RESULTS.md`: 0 hits for `0904.2521`, `5(2:13)`, or `low tree-depth`.
- `novelty_grep.py`: 0 hits for `0904.2521` (3 unrelated hits for `madelaine`, all pointing to `1303.0041`).
- `isitsolved_watch.py`: live queries `0904.2521`, `madelaine`, `LMCS-5(2:13)` all returned `counts={}`.
- `arXiv` API: `0904.2521v2` (2009-06-02) is the latest version (= published *LMCS* `5(2:13)2009`).
- **Semantic Scholar (`DOI:10.2168/LMCS-5(2:13)2009`):** 27/27 citations retrieved; none resolves Remark 3.8. Key same-author follow-ups: Madelaine 2010 (`10.1007/978-3-642-15396-9_29`), **Madelaine 2012 HDR (`HAL:tel-01096078`, 132 pp., downloaded and text-scanned in full)** — Lemma 138 (p. 115) states only the forward implication (`bounded expansion ⇒ low tree-depth decompositions`) and footnote 2 (p. 114) notes the equivalence only for *graphs* (`Theorem 3.6` / Nešetřil–Ossona de Mendez `[27]`); Bodirsky–Madelaine–Mottet 2018 (`1802.03255`), Barsukov–Madelaine 2023/2025 (`2305.04234` / `LMCS 21(4:15)2025`).
- **OpenCitations v2 (`doi:10.2168/lmcs-5(2:13)2009`):** 9/9 citers retrieved and identified (`1901.07431`, `2305.04234`, `10.46298/lmcs-21(4:15)2025`, `10.1145/3375628`, `10.1007/978-3-031-36978-0_17`, `10.1145/2661643`, `10.1007/978-3-642-15396-9_29`, `PMC7309507` / `2001.08190`, `10.1007/s00224-022-10090-z`). None settles Remark 3.8.
- **Disclosed residuals:** DataCite query timed out once; paywalled full text of Nešetřil–Ossona de Mendez (*Sparsity*, 2012) and Bodirsky (*Complexity of Infinite-Domain CSP*, 2021) not read cover-to-cover (web searches found no resolution of the relational-structure converse / Remark 3.8). Needs independent Gate 2 check on those references + `10.1145/2661643`, `10.1145/3375628`, `2001.08190`, `2305.04234`.
