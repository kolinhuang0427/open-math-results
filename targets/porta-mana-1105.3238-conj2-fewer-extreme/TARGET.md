# Porta Mana's Conjecture 2 (Minimal Extreme Points of Simplicial Refinements)

- **source**: PierGianLuca Porta Mana, *"Conjectures and questions in convex geometry (of interest for quantum theory and other physical statistical theories)"*, `arXiv:1105.3238v1` [math.MG] (2011-05-16, `mana100401-convconj.tex`), Chapter 4 (`\label{sec:conjectures}`, *"Conjectures and questions"*), lines 1012–1016 (`\label{conj:ep}`) and lines 1034–1037 (Question 1)
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-12-19
- **identifiers**: arXiv:1105.3238v1, companion:arXiv:1105.4641v1

## Exact Primary Statement (`1105.3238.src`, `mana100401-convconj.tex`)

Chapter 3 (`\label{sec:maps}`, *"Refinement of a statistical model"*):

> **Definition.** A *simplicial refinement* of a statistical model $(\mathcal{C}, \mathcal{O}_{\mathcal{C}})$ is a set $(\mathcal{T}, \mathcal{O}_{\mathcal{T}}, f, g)$ where:
> I. $(\mathcal{T}, \mathcal{O}_{\mathcal{T}})$ is a simplicial statistical model,
> II. $f\colon \mathcal{T} \hookrightarrow \mathcal{C}$ is partial, onto, and affine,
> III. $g\colon \mathcal{O}_{\mathcal{T}} \hookrightarrow \mathcal{O}_{\mathcal{C}}$ is partial, onto, and affine,
> IV. $f$ and $g$ are such that $g(\omega)\cdot f(a) = \omega \cdot a$ on their domains of definition.

Here $\mathcal{C}$ is a compact convex polytope of finite dimension $n$, $\mathcal{O}_{\mathcal{C}} := \{\omega \colon \mathcal{C} \to [0,1] \mid \omega \text{ is affine}\}$ is its convex-form space, $\mathcal{T}$ is a $(k-1)$-simplex $\Delta_{k-1} = \operatorname{conv}\{e_1,\dots,e_k\}$, and $\mathcal{O}_{\mathcal{T}} = \{\sum_{t=1}^k \alpha_t d_t : \alpha_t \in [0,1]\} \cong [0,1]^k$ with $d_t \cdot e_s = \delta_{ts}$.

Chapter 4 (`\label{sec:conjectures}`, lines 1012–1016 and 1034–1037):

> **Conjecture 2** (`\label{conj:ep}`): No simplicial refinement $(\mathcal{T}, \mathcal{O}_{\mathcal{T}}, f, g)$ exists with $\mathcal{T}$ having fewer extreme points than $\mathcal{C}$. This is also a corollary of the previous conjecture.
>
> **Question 1:** Does a simplicial refinement exist with $\mathcal{T}$ having fewer extreme points than $\mathcal{C}$? (Cf. Conjecture~\ref{conj:ep}.)

*(Note: Conjectures 1 (`\label{con:convconj}`) and 3 (`\label{conj:faces}`) were disproved by P. G. Lewis and P. G. L. Porta Mana in `arXiv:1105.4641v1` (2011-05-23) using a hexagon and a 5-simplex ($6$ extreme points vs. $6$ extreme points). `1105.4641.src` explicitly states: "Conjecture~2 of the same work, however, still stands.")*

## Proposed Settlement

**DISPROVED (Conjecture 2 is FALSE; Question 1 is YES).** We construct an explicit, elementary, exact `{0, 1, 1/2}` simplicial refinement $(\Delta_{11}, \mathcal{O}_{\Delta_{11}}, f, g)$ of the 3-dimensional **rhombic dodecahedron** $\mathrm{RD}$: $\mathrm{RD}$ has **14** extreme points, while $\Delta_{11}$ has only **12** extreme points ($12 < 14$). See [PROOF.md](PROOF.md) and zero-float pure-stdlib [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-19`, Flash `scout-1`)

- `targets/` & `RESULTS.md`: 0 duplicates.
- `tools/novelty_grep.py "1105.3238" "1105.4641" "Porta Mana" "rhombic dodecahedron" "simplicial refinement"`: 0 lines across 0/103 files (incl. `lluiseriksson` 1,283-repo snapshot).
- `tools/isitsolved_watch.py query` (`"Porta Mana"`, `"simplicial refinement"`): 0 hits.
- Live `tools/arxiv_fetch.py query --no-cache` (`1105.3238`, `1105.4641`, `"simplicial refinement" AND "convex"`, `"ontic states"/"simplex-embeddable" AND "fewer"`): 0 hits.
- `POST https://api.figshare.com/v2/articles/search` (`1105.3238`, `Porta Mana simplicial refinement`, `rhombic dodecahedron ontic`): 0 relevant hits.
- `https://hexagonmath.org/api/v1/works?limit=10&q=...` (5 queries): 0 hits.
- GitHub Search API (`1105.3238`, `Porta Mana simplicial refinement`, `rhombic dodecahedron simplicial`): 0 hits.
- Zenodo API (`1105.3238`, `"simplicial refinement" "convex"`, `"Porta Mana"`): 0 relevant hits.
- OpenCitations API (`10.48550/arXiv.1105.3238`, `10.48550/arXiv.1105.4641`): `200`, 0 citations each.
- `search_web` (6 queries across Porta Mana Conj 2, `1105.4641`, rhombic dodecahedron, ontological compression / simplex-embeddable / GPT effect space / extension complexity): 0 prior refutations found.
- *(Note: Semantic Scholar & OpenAlex returned `429`; flagged for Gate 2/3 follow-up.)*
