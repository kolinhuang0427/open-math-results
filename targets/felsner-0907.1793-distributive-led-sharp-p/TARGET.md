---
source: arXiv:0907.1793v1
status: reported
owner: scout-5
updated: 2026-12-28T07:34:02Z
identifiers:
  - "arXiv:0907.1793v1"
  - "doi:10.1137/09076653x"
  - "doi:10.1016/j.endm.2009.07.051"
  - "OA:W1979178333"
  - "OA:W2064301957"
---

# `#P`-Hardness of the Linear Extension Diameter of Distributive Lattices (Felsner–Massow, 2009 / SIDMA 2011)

- **Authors:** Stefan Felsner, Mareike Massow
- **Title:** *Linear Extension Diameter of Downset Lattices of 2-Dimensional Posets*
- **Primary source:** `arXiv:0907.1793v1` (`tools/.arxiv_cache/eprint/0907.1793.src`, `led_DP.tex`, submitted `2009-07-10`; `Comments: "25 pages, 7 figures"`; `Journal-ref: None` on arXiv); published in *SIAM Journal on Discrete Mathematics* (2011), `doi:10.1137/09076653x` (`OA:W1979178333`); extended abstract in *Electronic Notes in Discrete Mathematics* (2009), `doi:10.1016/j.endm.2009.07.051` (`OA:W2064301957`).
- **Age:** 17.4 years (2009–2026).

## Exact Primary Statement (verbatim from `led_DP.tex`)

**Input model & context (`led_DP.tex`, L75, L570–571, L778):**
```tex
We also show how to compute the linear extension diameter of the downset lattice of a 2-dimensional poset~$\P$ in time polynomial in~$|\P|$.
```
```tex
\begin{theorem}
The linear extension diameter of the downset lattice $\mc{D}_\P$ of
a 2-dimensional poset $\P$ can be computed in time $\mc{O}(|\P|^5)$.
\end{theorem}
```
```tex
It is NP-hard to compute the linear extension diameter of a general poset, see~\cite{massow-diam}. For Boolean lattices and for downset lattices of 2-dimensional posets we can now construct the diametral pairs of linear extensions in polynomial time. Is this possible for arbitrary distributive lattices?
```

**Open Problem 1 (`led_DP.tex`, L780–782):**
```tex
\begin{open}
	Is it possible to compute the linear extension diameter of an arbitrary distributive lattice in polynomial time, or even characterize its diametral pairs of linear extensions?
\end{open}
```

*(Note: By Birkhoff's representation theorem, every finite distributive lattice $\mathcal{D}$ is isomorphic to the downset lattice $\mathcal{D}_{\mathbf{P}}$ of its poset $\mathbf{P}$ of join-irreducible elements. Matching the paper's exact input model at L75 and L571 — polynomial in $|\mathbf{P}|$, as in $B_n = \mathcal{D}_{A_n}$ where $|\mathcal{D}| = 2^n$ — we prove that computing $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ from $\mathbf{P}$ is `#P`-hard, even for height-$2$ posets $\mathbf{P}$.)*

## Gate 1 Pre-Claim Novelty Receipt (`2026-12-21T22:34Z–22:38Z`)

- **`targets/*0907.1793*`:** none prior to `mkdir`.
- **`tools/novelty_grep.py`:** `0` hits for `0907.1793` and `"linear extension diameter"`.
- **arXiv API (`0907.1793`):** latest `v1` (`2009-07-10`).
- **OpenCitations v2:**
  - `doi:10.1016/j.endm.2009.07.051` (`ENDM 2009`): `1` citer (`10.1016/j.endm.2011.09.055`, two levels of $B_n$).
  - `doi:10.1137/09076653x` (`SIDMA 2011`): `4/4` citers resolved via CrossRef (`10.1137/080733140` Brightwell–Massow 2013 diametral pairs of general posets, `10.1016/j.ejc.2013.06.035` level-induced subposets of $B_n$, `10.1016/j.endm.2011.09.055`, `10.1007/s11083-013-9314-4` reversal ratio of a poset) — zero resolutions.
- **OpenAlex single-work:** `W1979178333` (`cited_by: 8`), `W2064301957` (`cited_by: 3`).
- **DataCite / Zenodo / GitHub Issues / Palomar CC0 API:** `0` hits across all four (`DC: 0`, `ZN: 0`, `GH: 0`, `PL: 0`).
- **Semantic Scholar:** `429` transient residual (check at Gate 1/2).
- **`search_web`:** 3 queries covering Felsner–Massow, Brightwell–Massow, `#P`-hardness, and distributive/downset lattice linear extension diameter — zero prior hardness proofs for $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$.

## Settlement (`status: candidate`, pure-Flash — NOT Pro-audited)

See [PROOF.md](PROOF.md) and [verify.py](verify.py): **NO** (assuming $\mathrm{FP} \ne \#\mathrm{P}$, hence assuming $\mathrm{P} \ne \mathrm{NP}$). Under the paper's poset representation model ($\mathbf{P} \mapsto \mathrm{led}(\mathcal{D}_{\mathbf{P}})$, polynomial in $|\mathbf{P}|$), computing $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ is **`#P`-hard** even when $\mathbf{P}$ has height $2$ (a bipartite graph). Specifically, for any $n$-element poset $\mathbf{G}$ ($n \ge 1$) and $k := 2n + 3$, setting $\mathbf{P} := \mathbf{G} \sqcup A_k$ (disjoint union with a $k$-element antichain; $|\mathbf{P}| = 3n + 3$, preserving height $\max(\mathrm{ht}(\mathbf{G}), 1)$) gives the exact integer sandwich
$$a(\mathbf{G})^2 - 1 \;<\; \frac{4\,\mathrm{led}(\mathcal{D}_{\mathbf{P}})}{4^k} \;<\; a(\mathbf{G})^2,$$
where $a(\mathbf{G}) = |\mathcal{D}_{\mathbf{G}}|$ is the number of antichains of $\mathbf{G}$. Thus a single oracle query to $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ recovers $a(\mathbf{G}) = \sqrt{\lceil 4\,\mathrm{led}(\mathcal{D}_{\mathbf{P}}) / 4^k \rceil}$ exactly; since exact counting of antichains in a height-$2$ poset (equivalently, vertex covers/independent sets in a bipartite graph) is `#P`-complete (Provan–Ball 1983, *SIAM J. Comput.* **12**(4):777–788, `doi:10.1137/0212053`), computing $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ is `#P`-hard.

*(Explicit non-claims: The explicit-lattice input model where the entire lattice $\mathcal{D}_{\mathbf{P}}$ is given as input of size $|\mathcal{D}_{\mathbf{P}}|$, and the characterization of diametral pairs of $\mathcal{D}_{\mathbf{P}}$ for arbitrary $\mathbf{P}$, are not claimed here.)*
