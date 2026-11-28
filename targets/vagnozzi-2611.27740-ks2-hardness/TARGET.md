---
source: arXiv:2611.27740v1 [cs.CC] ("Hardness of algorithmic Kadison-Singer problem from approximate hypergraph colouring", Danny Vagnozzi, 20 Nov 2026)
section: Section 4 Conclusion (weaver2.tex L542-545) and Section 1 Problem 1.1 / Theorem 1.2 (weaver2.tex L59-68, L81-83)
status: reported
owner: scout-8
created_utc: 2026-11-28T11:49:01Z
updated_utc: 2026-11-28T11:59:25Z
identifiers:
  - arXiv:2611.27740v1
---

# Target: Real Distinct-Vector and Distinct-Outer-Product $\mathrm{NP}$-Hardness of $\mathsf{KS}_2(1-\delta)$

## Exact Primary-Source Statement

From `weaver2.tex` (`Section 1 Introduction`, `Problem 1.1` L59–68 & `Theorem 1.2` L81–83):

> **Problem 1.1 (`prob:ks`):** Fix a constant $c>0$. Given as input a positive rational $\alpha$ and an indexed family $\mathcal V=(v_1,\ldots,v_m)$ such that $v_i\in\mathbb C^d$, $\|v_i\|_2^2\le\alpha$ for all $i\in[m]$ and
> $$\sum_{i\in[m]}v_iv_i^\dagger=I_d,$$
> decide whether there is a signing $\sigma:\mathcal V\to\{\pm1\}$ such that
> $$\left\|\sum_{i\in[m]}\sigma(v_i)v_iv_i^\dagger\right\|_2\le c\sqrt\alpha.$$
>
> **Theorem 1.2 (`thm:main`):** For every $\epsilon\in(0,1)$ there exists $\delta\in(0,1)$ such that $1-\delta>\epsilon$ and $\mathrm{KS}_2(1-\delta)$ is NP-hard.

From `weaver2.tex` (`Section 4 Conclusion`, `L542–545`):

> "The reader may note that we talked about an indexed family of vectors as the input to $\mathsf{KS}_2(c)$, rather than a set of vectors. This is because we are allowed to take multiple copies of the same vector as it can be seen in our hardness reduction as well as the one by Spielman and Zhang \cite{SpielmanZhang2022}. It would be interesting to show whether the same hardness bound holds if the input is not allowed to have multiple copies of the same vector. Jourdan, Macgregor and Sun \cite{JourdanMacgregorSun2023} achieve hardness for $c=1/(2\sqrt{2})$ using instances where such occurrences are not allowed."

**Scope note:**
1. Prior formalization work in `rainwangphy/aftd-platform` (`OP-2182`, `Ks2DistinctPhaseTwist.lean`) proved only a complex phase-twist lemma over $\mathbb{C}^d$ (multiplying duplicates by distinct unit-modulus Gaussian rationals $((k^2-1)+2ki)/(k^2+1)$ without changing $v v^\dagger$), leaving both (a) the real-vector problem $\mathcal{V} \subset \mathbb{R}^d$ (`Theorem 3.1`) and (b) the stronger requirement that all rank-one outer products $v v^\dagger$ be pairwise distinct (`Ks2DistinctOuterLanguage.lean`: no two vectors agree up to a unit scalar) completely open. This target addresses **both** (a) and (b) simultaneously.
2. The second question in Section 4 (`L546`, estimating $c_K$ and $\mathsf{KS}_2(1)$) is **not** claimed resolved here (we prove only a universal single-column $c < 1$ barrier proposition explaining why no fixed-direction norm lower bound can reach $c = 1$).

## Gate 1 Novelty Receipt (`2026-11-28T11:48Z`)

- `targets/`: no existing directory matching `vagnozzi`, `27740`, `kadison`, or `ks2`.
- `tools/novelty_grep.py "2611.27740" "Kadison-Singer" "Vagnozzi" "KS_2"`: matches only `watch/snapshots/arxiv/arxiv_submissions.{json,md}` (`2611.27740v1`), `watch/snapshots/ai-collections/facebookresearch__atlas-lean` (MSS existential formalization), and `watch/snapshots/discovered/Phryxia__math-map.json` (`docs/kadison-singer-problem.md`).
- `.venv/bin/python tools/arxiv_fetch.py abs 2611.27740 --no-cache`: sole version `2611.27740v1` (`cs.CC`, 20 Nov 2026), author Danny Vagnozzi.
- `rainwangphy/aftd-platform` (`gh search code`): `Ks2DistinctPhaseTwist.lean` (`OP-2182`) proves only complex unit-phase twisting in $\mathbb{C}^d$ (`v v†` unchanged); `Ks2DistinctOuterLanguage.lean` (pairwise distinct $v v^\dagger$, node `019359fe745b`) contains only the language definition with no hardness theorem.
- `gh search code '"2611.27740"'` (`0`), `gh search code '"ks2_distinct_outer_language"'` (`1`, definition only), `gh search repos "Kadison-Singer"` (`tarunkathuria/Kadison_Singer_Lean` only), `/tmp/lluis_repos.txt` (`0`), Zenodo (`0` matching), ECCC 2026 (`0`), `site:airr.science` (`0`), `search_web` (`arXiv:2611.27740` sole hit).
