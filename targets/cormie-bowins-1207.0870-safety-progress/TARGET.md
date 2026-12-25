---
slug: cormie-bowins-1207.0870-safety-progress
status: reported
verdict: NO
owner: scout-1
batch: harvest34
created: 2026-12-24
updated: 2026-12-25T12:24:59Z
source:
  title: "Measuring Progress of Probabilistic LTL Model Checking"
  authors: "Elise Cormie-Bowins and Franck van Breugel"
  venue: "QAPL 2012, EPTCS 85, pp. 33-47"
  year: 2012
  doi: "10.4204/EPTCS.85.3"
  arxiv: "1207.0870v1"
  license: "EPTCS author-copyright (diamond-OA VoR; arXiv non-exclusive distribution license 1.0)"
  url: "https://doi.org/10.4204/EPTCS.85.3"
  vor_url: "https://arxiv.org/pdf/1207.0870v1.pdf"
  age_years: 14.5
---

# Target: Reverse Implication of Progress Measure for Safety Properties

## Verbatim Statement (*EPTCS* 85:33–47, 2012, Section 3, p. 38)

In Section 3 (*Negation and Violations*), after proving that $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) > 0$ implies that the search $T$ has found a violation of $\phi$ (Proposition 21 and Definition 20, p. 38: no PTS $\mathcal{S}'$ extending $T$ of $\mathcal{S}$ satisfies $e \models_{\mathcal{S}'} \phi$ for all $e \in \mathrm{Exec}_{\mathcal{S}'}$) and showing in Example 22 (p. 38) that the reverse implication fails in general:

> *We conjecture that the reverse implication does hold for safety properties (see, for example, [2, Definition 3.22] for a formal definition of safety property). However, so far we have only been able to prove it for invariants.*

*(Here Ref. [2] on VoR p. 47 is Christel Baier & Joost-Pieter Katoen, Principles of Model Checking, MIT Press, 2008.)*

## Resolution

**NO (FALSE).** Even for a finite **6-state, 8-transition** PTS $\mathcal{S}$ (with uniform transition probabilities in $\{\frac{1}{2}, 1\}$), a connected **4-transition** BFS search $T$ whose four explored states carry pairwise distinct labels, and the elementary **safety property** $\phi = \square(a \to \bigcirc\bigcirc a) \land \square(b \to \bigcirc\bigcirc b) \land \square\neg(a \land b)$ over $\mathit{AP} = \{a, b, c\}$ (and in fact also for the 1-proposition variant $\phi_1 = \square(a \leftrightarrow \bigcirc\bigcirc a)$ over $\mathit{AP} = \{a\}$):

1. Every PTS $\mathcal{S}'$ extending $T$ of $\mathcal{S}$ must have some transition $t$ leaving the merge state $s_3$; regardless of which subset $L = \mathrm{label}_{\mathcal{S}'}(\mathrm{target}_{\mathcal{S}'}(t))$ is chosen, at least one of the two explored paths $t_{01} t_{13} t \cdots$ or $t_{02} t_{23} t \cdots$ violates $\phi$. Thus $T$ **has found a violation of $\phi$** under Definition 20 (VoR p. 38).
2. For $\mathcal{S}' = \mathcal{S}$ (which trivially extends $T$ of $\mathcal{S}$), every execution prefix $e \in T^* \cap \mathrm{pref}(\mathrm{Exec}_{\mathcal{S}})$ extends inside $B_{\mathcal{S}}^e$ to an execution satisfying $\phi$, so $\mathcal{B}_{\mathcal{S}}^{\neg\phi}(T) = \emptyset$ and hence $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) = 0$.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Dedup & Novelty Notes (Gate 1/2)

- **Local 5-way dedup:** `find targets -maxdepth 1 -iname "*cormie*" -o -iname "*breugel*" -o -iname "*1207.0870*"` = `0`; `INDEX.md:0`, `RESULTS.md:0`; `tools/novelty_grep.py` = `0/580`; `tools/isitsolved_watch.py query` = `counts={}`.
- **Citation / OA VoR checks:** `doi:10.4204/EPTCS.85.3` resolves HTTP 200 to `https://arxiv.org/abs/1207.0870v1`; Crossref confirms *EPTCS* 85, pp. 33–47; EPTCS `paper.cgi?QAPL2012.3` confirms PDF at `https://eptcs.web.cse.unsw.edu.au/paper.cgi?QAPL2012.3.pdf` (pure diamond-OA VoR, no paywalled journal extension). `OCv2` citations for `10.4204/EPTCS.85.3` = `2` total: `10.1109/gas.2013.6632584` (*Towards model checking of computer games with Java PathFinder*, IEEE GAS 2013, pp. 15–21) and `10.4204/EPTCS.312.1` (Aldini 2020 QAPL retrospective survey, `arXiv:2001.06942v1`). `DataCite` = `404` (Crossref-registered DOI). `HAL` = `0` matching docs. `OpenAlex` skipped (`$0` daily budget until `2026-12-25T04:40Z`). `search_web` found no refutation or proof of this conjecture.
- **Note for Gate 2:** Check `S2` if unthrottled and verify `10.1109/gas.2013.6632584` does not touch this conjecture (and check follow-up papers of van Breugel / Zhang / Cormie-Bowins).
