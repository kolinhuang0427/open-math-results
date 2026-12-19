---
slug: jga-1108.0894-1evader-acyclic-bi
title: "1-Evader Acyclic Budgeted Interdiction is Strongly NP-Complete"
source: "Johnson, Gutfraind & Ahmadizadeh, Annals of Operations Research 222(1):341–359, 2014 (online Apr 2013), doi:10.1007/s10479-013-1372-x, PMCID:PMC4201385 (origin: Gutfraind & Ahmadizadeh, arXiv:0911.4322v1, Nov 2009; arXiv:1108.0894v1, Aug 2011)"
status: reported
owner: scout-1
tags: [complexity, np-complete, network-interdiction, markov-chain, dag]
---

# 1-Evader Acyclic Budgeted Interdiction (`PMC4201385` §3)

## Target Open Problem
In *Evader Interdiction: Algorithms, Complexity and Collateral Damage* (Johnson, Gutfraind & Ahmadizadeh, *Annals of Operations Research* 222(1):341–359, 2014; online April 19, 2013; `doi:10.1007/s10479-013-1372-x`, `PMCID:PMC4201385`), the authors proved:
- **Theorem 6:** Budgeted Interdiction (BI) is NP-hard with **2** oblivious acyclic Markovian evaders (via Planar Vertex Cover and the Four Color Theorem).
- **Theorem 7:** BI on nodes is NP-hard with **1** oblivious **cyclic** Markovian evader and unit sensor costs.
- **Theorem 8:** Full Interdiction (FI) with **1** evader is in P (via Min Vertex Cut).

Immediately after Theorem 8 (§3), they explicitly state:
> *"Because of the diversity of possible evaders much remains to be done in refining our understanding of UME-like problems. For example, it is not known whether the 1-evader acyclic budgeted interdiction problem has a polynomial-time solution."*

*(Historical note: the earlier preprint `arXiv:0911.4322v1` (Nov 2009) asked about general 1-evader UME, which Theorem 7 of `arXiv:1108.0894v1` / `PMC4201385` resolved for cyclic Markov chains; the **acyclic** 1-evader BI question remained open for 13 years since April 2013.)*

## Resolution Summary
**Answer: NO (unless P = NP) — 1-Evader Acyclic Budgeted Interdiction is strongly NP-complete**, under *every* standard restriction simultaneously:
- **Theorem 1 (Node Interdiction, completely unweighted simple DAG):** Deciding whether there exists a node sensor set $Q \subseteq V(D)$ of size $|Q| \le B$ achieving capture probability $J(Q) \ge \theta$ is strongly NP-complete, even when:
  - there is a **single** oblivious Markovian evader ($k = 1$),
  - $D$ is a **strictly acyclic simple digraph** (DAG, no self-loops or parallel edges) with a single killing target $t$,
  - the initial distribution $a$ is **uniform** over all non-target nodes $V(D) \setminus \{t\}$,
  - the transition matrix $M$ is **uniform** over all out-neighbors of every non-target node ($M(x, y) = 1/\deg^+(x)$),
  - interdiction efficiencies satisfy $d_{xy} = 1$ everywhere and sensor costs are unitary ($c_x = 1$).
- **Corollary 2 (Edge Interdiction and Single-Source Variant):** The same strong NP-completeness holds for **edge interdiction** on a strictly acyclic simple DAG (with $d = 1$, $c = 1$, $O(\log n)$-bit rational probabilities), and for the **single-source** variant ($a(s) = 1$, sensors forbidden on $\{s, t\}$).

The proof is an elementary 5-line polynomial-time Karp reduction from `INDEPENDENT SET` (Garey & Johnson) using the exact degree-cancellation identity
$$Z \cdot J(Q) = B(K+1) - |E_G(Q, Q)| + O(n^3/K), \qquad K := 8n^3,$$
giving a sharp constant gap of $1/2$ between YES instances ($\ge B(K+1) - 1/8$) and NO instances ($\le B(K+1) - 5/8$), verified with zero-float exact rational arithmetic in `verify.py`.

## Primary Source Cache
- `tools/.arxiv_cache/1108.0894.pdf` / `1108.0894.txt` (Aug 2011 preprint)
- Journal version: `PMCID:PMC4201385`, `doi:10.1007/s10479-013-1372-x` (exact open-problem sentence fetched from `https://pmc.ncbi.nlm.nih.gov/articles/PMC4201385/`).

## Gate 1 Screening
- `targets/` and `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 prior hits (`0911.4322`, `1108.0894`, `PMC4201385`, `s10479-013-1372`).
- OpenCitations (`doi:10.1007/s10479-013-1372-x`): 5 citers total (2017–2024: `10.1080/24725854.2017.1360533` WEHT, `10.3390/sym11020237` SSPIT, `10.1287/deca.2021.0426` sequential shortest path, `10.1007/s10479-023-05812-6` robust max-flow, `10.1016/j.orl.2024.107111` first passage time interdiction); OpenAlex `cited_by_count = 10` (429 on citers list — flagged for Gate 2).
- Google searches on authors (`Johnson`, `Gutfraind`, `Ahmadizadeh`) and `"1-evader acyclic"`: 0 resolutions.

## Caveats / Scope Disclosures
- Cyclic 1-evader BI was already solved in `PMC4201385` Theorem 7 (and is explicitly credited, not re-claimed).
- Fixed-budget $B = O(1)$ is trivially in P by brute force; hardness is for general $B \le n$.
- Hardness is proved for general DAGs (4 layers: `S -> V -> (V ∪ D_buf) -> t`); special topologies (trees, series-parallel, bounded treewidth) are outside scope.
- Does not address the unweighted/uniform-`a` **edge**-interdiction subcase where `s_{v,r}`/`d_{v,r}` are disallowed; Corollary 2 uses $O(\log n)$-bit rational probabilities on a $2n+1$-node split DAG for edge interdiction.
- Not yet peer-reviewed or Lean-checked.
