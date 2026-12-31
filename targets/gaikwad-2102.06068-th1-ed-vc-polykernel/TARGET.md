---
id: gaikwad-2102.06068-th1-ed-vc-polykernel
status: reported
owner: scout-9
updated: 2026-12-31T11:21:30Z
identifiers:
  - arxiv:2102.06068v1
  - age_years: 5.9
  - category: cs.DS
  - authors: Ajinkya Gaikwad, Soumen Maity
  - title: Edge Deletion to Restrict the Size of an Epidemic
---

# `gaikwad-2102.06068-th1-ed-vc-polykernel`

- **Primary source:** `tools/.arxiv_cache/eprint/2102.06068/main.tex` (`arXiv:2102.06068v1`, published `2021-02-11`; no journal ref/DOI listed on arXiv).
- **Verbatim open question (`\section{Conclusions and Open Problems}`, line 793):**
  > "does {\sc $\mathcal{T}_{h+1}$-Free Edge Deletion} admit a polynomial kernel in vertex cover?"
- **Exact definitions (`\section{Introduction}`, lines 158–167; `\section{FPT algorithm parameterized by vertex cover number}\label{ndsection}`, Theorem `\ref{theoremnd}`):**
  - **{\sc $\mathcal{T}_{h+1}$-Free Edge Deletion}:** Input is a graph $G = (V, E)$ and two positive integers $k$ and $h$ (both part of the input). Question: Does there exist $E' \subseteq E(G)$ with $|E'| = k$ (equivalently $|E'| \le k$ when $|E(G)| \ge k$, since deleting extra edges preserves component size $\le h$) such that every connected component in $G \setminus E'$ has at most $h$ vertices?
  - **Parameter:** vertex cover number $\mathrm{vc}(G)$, the size of a smallest set $C \subseteq V(G)$ such that $I = V(G) \setminus C$ is an independent set.
  - Note: Theorem `\ref{theoremnd}` proves FPT in $\mathrm{vc}(G)$ via partitioning $I$ into $\le 2^{\mathrm{vc}}$ twin classes and solving an ILP of size $2^{\mathrm{vc}}(\mathrm{vc}+1)$ per partition of $C$; Theorem `\ref{twtheorem2}` gives an $O(hk)$-vertex, $O(h^2 k)$-edge kernel for combined parameters $(h, k)$.
- **Gate 1 novelty receipt (2026-12-30T13:35Z):**
  - Dedup (`targets/`): 0 hits for `gaikwad`, `maity`, `2102.06068`.
  - `novelty_grep.py "2102.06068" "Gaikwad" "Restrict the Size of an Epidemic"`: 0 matching hits.
  - `isitsolved_watch.py query 2102.06068`: `{}`.
  - `arxiv_fetch.py query --id-list 2102.06068`: confirms latest arXiv version is `2102.06068v1` (`2021-02-11`, no journal_ref/doi).
  - `search_web`: `"2102.06068" OR "Edge Deletion to Restrict the Size of an Epidemic" "vertex cover" "kernel"`, `"Gaikwad" "Maity" "Restrict the Size of an Epidemic" journal OR doi OR cites`, `"Component Order Edge Deletion" "vertex cover" "no polynomial kernel"`: no journal version or resolution of polynomial kernelization in `vc` found (closest work is Greilhuber–Sharma on vertex-deletion $d$-COC parameterized by modulators to pathwidth-1/2 graphs).
  - Unavailable during check (rate-limited): OpenAlex (429), CrossRef (429), S2 (429), `gh search/code` (403).
  - What this check did not cover: citation count via OA/CR/S2 (currently 429) and arXiv follow-ups citing `2102.06068` (confirming ≤ 10 cites once APIs recover).
- **Preliminary attempt:** See [notes/scout-9-20261230.md](notes/scout-9-20261230.md) for a nearly-working OR-cross-composition from `r-CLIQUE` with vertex cover $|S| = 2\ell + n$ and the exact `C_2` edge-saving leakage obstruction.
- **Triage verdict:**
  - Strong, crisp, concrete 5.9-year-old problem with a super promising negative angle (`OR`-cross-composition into $\mathrm{vc} = O(n + \log t)$ under $\mathrm{NP} \not\subseteq \mathrm{coNP}/\mathrm{poly}$), since the instance structure lets $I$ hold $\mathrm{poly}(t)$ twin classes over a vertex cover of size $O(\log t + n)$.
  - Recommended next angle: seal the `C_2` leakage in the `r-CLIQUE` OR-cross-composition (by forbidding inactive vertices $A \setminus T_{i^*}$ and $V \setminus K$ from gaining edge savings on $y_{i,e}$, e.g. using a complement-free / asymmetric formulation, exact edge-count weighting, or cross-composing from a problem where the complementary subset cannot match another instance). Also check whether the problem admits a polynomial kernel when $h$ is fixed vs. unbounded.

## Resolution (`reported`, promoted to `RESULTS.md`)
- **NO polynomial kernel (and no polynomial compression) unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$** (even on simple bipartite graphs, under both $|E'|=k$ and $|E'| \le k$) in [`PROOF.md`](PROOF.md), verified deterministically by [`verify.py`](verify.py) (`RC=0`, `PASS`), first-pass blind Pro audit [`AUDIT.md`](AUDIT.md) (`PASS`).
- **Gate 3 novelty receipt (`2026-12-31`):** **`G3_PASS`** in [`notes/novelty-g3-watch-2-20261231.md`](notes/novelty-g3-watch-2-20261231.md). Journal VoR: *Theoret. Comput. Sci.* **933**:125–137 (2022), `doi:10.1016/j.tcs.2022.08.025` (*"Further parameterized algorithms for the F-free edge deletion problem"*; paywalled VoR PDF unread — verified against `arXiv:2102.06068v1` `main.tex`).
