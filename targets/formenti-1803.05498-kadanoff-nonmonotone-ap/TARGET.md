---
source: arXiv:1803.05498v1, Enrico Formenti, Kévin Perrot, Éric Rémila, "Computational complexity of the avalanche problem on one dimensional Kadanoff sandpiles", Section 6 (Conclusion and open problem, `conclu.tex`)
status: reported
owner: scout-2
updated: 2026-12-28T00:29:54Z
identifiers: ["1803.05498", "Formenti", "Perrot", "Remila", "Rémila", "Kadanoff sandpile", "avalanche problem", "non-monotone", "NC1", "P-complete"]
---

# `formenti-1803.05498-kadanoff-nonmonotone-ap`

**Start time (UTC):** `2026-12-27T22:55:20Z`

## Primary Source Statement (verbatim from `arXiv:1803.05498v1`)

Model (`ksm.tex`, fixed integer parameter $p \ge 1$):
> A *configuration* is a sequence of integers $h = {}^\omega h_1, h_2, \dots, h_n^\omega$, where $h_i$ is the number of stacked grains (*height*) on column $i$... The *slope* at $i$ is the height difference $s_i = h_i - h_{i+1}$. The transition rule thus becomes: if $s_i > p$, then
> $$s_{i-1} \mapsto s_{i-1} + p, \qquad s_i \mapsto s_i - (p+1), \qquad s_{i+p} \mapsto s_{i+p} + 1.$$
> $|h| = |s| = n-1$ is the *length* of the configuration, and the slope of an index $i$ such that $i < 1$ or $n-1 < i$ equals $0$.
> A configuration $s$ represented as a sequence of slopes is *monotone* if $s_i \ge 0$ for all $i \in \llbracket 1, |s|)$. A configuration is *stable* if all its columns are *stable*, i.e., $s_i \le p$ for all $i \in \llbracket 1, |s|)$.

Problem (`ap.tex`):
> **Avalanche Problem AP:** A parameter $p \in \mathbb{N}$, with $p \ge 1$, is fixed.
> *Instance:* a stable configuration $s$ (with monotonicity relaxed: $s_i \in \mathbb{Z}$, $s_i \le p$, allowing negative slopes $s_i < 0$), a column $k \in (|s|, |s|+p\rrbracket$.
> *Question:* does adding a grain on column $1$ trigger a grain addition on column $k$? (Equivalently, does column $k$ end up with a strictly positive slope $s'_k > 0$, i.e. does column $k-p$ fire?)

Open question (`conclu.tex`, lines 3–8):
> In this paper we proved that **AP** is in $\mathsf{NC}^1$ in dimension $1$ solving an open question of `[2010-FormentiGolesMartin-KSPMAP]`. Going in the direction of `[formenti2004]`, one might ask what is the complexity of **AP** when the constraint on monotonicity is relaxed. Clearly, by the results of `[formenti2004]`, the problem is in $\mathsf{P}$, but is it complete?

*(Context verified from `[formenti2004]` = `arXiv:cs/0412048`, Formenti–Masson, "On computing fixed points for generalized sandpiles", which relaxes decreasing-height monotonicity $h_i \ge h_{i+1}$, i.e., $s_i \ge 0$. Symmetric sandpiles firing on $s_i < -p$ are a separate question in paragraph 2 of `conclu.tex`, not addressed here.)*

## Result

**NO (unless $\mathsf{P} = \mathsf{NC}^1$).** We prove that for every fixed $p \ge 1$, the non-monotone 1D Kadanoff Avalanche Problem **AP** (for arbitrary stable configurations $s \in \mathbb{Z}_{\le p}^m$, with slopes encoded in either unary or binary) is in **logspace-uniform $\mathsf{NC}^1$** (in fact, reducible to a constant-size finite-monoid word problem via Bekić's lemma on least fixed points). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-27T22:55Z` – `22:58Z`)

- `tools/novelty_grep.py 1803.05498 "Kadanoff sandpile" "avalanche problem"`: 0 matches across 1016 snapshot files (0.24s).
- `tools/isitsolved_watch.py query 1803.05498 "Kadanoff sandpile"`: 0 hits.
- `tools/arxiv_fetch.py query 'all:"Kadanoff" AND all:"sandpile" AND submittedDate:[201803010000 TO 202612312359]'`: 2 hits — `1803.05498v1` itself and `2610.32687v1` (Abelian sandpile on Migdal–Kadanoff hierarchical lattice, unrelated).
- Crossref API (`Kadanoff sandpile avalanche non-monotone`): 0 matching resolutions.
- Zenodo API (`"Kadanoff sandpile"`): 0 hits.
- Hexagon API (`Kadanoff sandpile`): no matching work.
- GitHub API (`Kadanoff+sandpile`, `sandpile+avalanche+NC1`): 0 repos.
- Web search (`"Kadanoff sandpile" "avalanche problem" "non-monotone" OR "monotonicity" "P-complete" OR "NC" 2019..2026`): no resolution found.
- Not covered: OpenAlex (IP daily budget exhausted until 04:40 UTC), Semantic Scholar citations, paywalled non-indexed venues, X posts.
