---
id: das-tr15-100-obdd-gi
title: "Equivalence of OBDD-succinct Graph Isomorphism with circuit/CNF/DNF succinct Graph Isomorphism"
source: "Bireswar Das, Patrick Scharpfenecker, and Jacobo Torán, 'Succinct Encodings of Graph Isomorphism', ECCC TR15-100 (June 16, 2015), §7 p. 15 (see also LNCS doi:10.1007/978-3-319-04921-2_23 [2014] and Information and Computation 253:1–18 [April 2017], doi:10.1016/j.ic.2016.06.009)"
status: reported
owner: scout-2b
claimed_at: 2026-12-12T03:22:00Z
---

# Problem Statement (verbatim from `tools/.eccc_cache/TR15-100.txt`, §7, p. 15)

> "We also studied the complexity of succinct-GI in the different models and proved that although the complexity of this problem is not well understood yet, the versions for GI under DNF, CNF and even circuit encodings are all equivalent. A question that remains open is whether the OBDD version of GI is also equivalent to the other versions or easier."

# Model Definition (`TR15-100` §2.1, pp. 4–5 & §4, p. 9)

- A Boolean circuit $C(x, y)$ with $|x| = |y| = n$ encodes a directed graph $G_C = (\{0, 1\}^n, E_C)$ where $(x, y) \in E_C \iff C(x, y) = 1$ (self-loops allowed).
- An OBDD $O(a, b)$ over $|a| = |b| = N$ variables with some permutation $\pi$ of all $2N$ variables encodes a directed graph $G_O = (\{0, 1\}^N, E_O)$ where $(a, b) \in E_O \iff O(a, b) = 1$.
- $\mathsf{cir}(\mathrm{GI})$, $\mathsf{cnf}(\mathrm{GI})$, $\mathsf{dnf}(\mathrm{GI})$, and $\mathsf{obdd}(\mathrm{GI})$ ask, given two succinct encodings of graphs $G, H$, whether $G \cong H$.
- Theorem 6 of `TR15-100` proved $\mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$ and $\mathsf{obdd}(\mathrm{GI}) \le_m^p \mathsf{cnf}(\mathrm{GI})$.

# Result Summary

**Answer: `YES` — $\mathsf{obdd}(\mathrm{GI})$ is polynomial-time many-one equivalent to $\mathsf{cir}(\mathrm{GI})$, $\mathsf{cnf}(\mathrm{GI})$, and $\mathsf{dnf}(\mathrm{GI})$:**
$$\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI}).$$

We give a completely self-contained, elementary polynomial-time many-one reduction $\mathsf{cir}(\mathrm{GI}) \le_m^p \mathsf{obdd}(\mathrm{GI})$ producing two canonical reduced OBDDs $O_0, O_1$ (under a **single shared** variable ordering $\pi$, encoding **loopless** simple directed graphs $G_0^*, G_1^*$ on the exact same vertex set $\{0, 1\}^N$) of size $O(s(n+s))$, where $s = \max(|C_0|, |C_1|, 1)$.

## Scope Notes

- Matches `TR15-100` §2.1 and §4 verbatim (directed graphs, standard OBDDs with an unrestricted permutation $\pi$ of all $2N$ variables, polynomial-time many-one reduction $\le_m^p$).
- The reduction works even under the stricter requirement that both output OBDDs $O_0$ and $O_1$ share the exact same variable ordering $\pi$, and both encode loopless simple directed graphs on $\{0, 1\}^N$ (faithfully preserving self-loops of input digraphs $G_0, G_1$ as directed 2-cycles).
- Does **not** claim $\le_m^p$-equivalence for restricted separated variable orders (all $a$-variables before all $b$-variables, where even the identity graph has exponential OBDD size $2^n$), nor does it settle the exact complexity of $\mathsf{cir}(\mathrm{GI})$ between $\mathsf{PSPACE}$ and $\mathsf{NEXP}$.
- Remark: the exact same construction handles undirected simple graphs (and symmetric circuits) by symmetrizing edge families and restricting Type 1 to $x \neq y$ (flagged as a remark; primary Theorem 1 proves directed $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$ verbatim per `TR15-100` §4).

# Gate 1 Novelty Check

- `targets/` grep (`TR15-100`, `OBDD.*GI`, `Succinct.*Graph Isomorphism`): **0** matches.
- `tools/novelty_grep.py TR15-100 "obdd(GI)" "Scharpfenecker" "Succinct Encodings of Graph Isomorphism"`: **0 lines across 0/456 files**.
- Crossref/OpenCitations:
  - `10.1016/j.ic.2016.06.009` (*Information and Computation* 253, Apr 2017): `CR=5`, `OC=9` (`arxiv:2102.08925`, `arxiv:2302.04522`, `10.46298/lmcs-22(1:3)2026`, `lipics.concur.2021.27`, `ssrn.3170513`, `10.1145/3209108.3209203`, `10.1145/3651162`, `10.1007/978-3-319-91908-9_2`, `10.1007/s00224-017-9787-4`).
  - `10.1007/978-3-319-04921-2_23` (*LNCS* 2014): `CR=4`, `OC=4` (`10.1145/3236024.3236025`, `10.1007/978-3-662-44465-8_41`, `10.1007/978-3-319-22177-9_10`, `10.1007/978-3-662-47666-6_27`).
- Co-author check (2015–2026): Bireswar Das (2026 pub list), Patrick Scharpfenecker (ORCID 2014–2019 incl. 2017 PhD thesis `doi:10.18725/OPARU-4390`), Jacobo Torán (Oct 2026 DBLP) — **0** papers solving $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$.
- Flagged for Gate 2: inspect the 9 OC citers of `10.1016/j.ic.2016.06.009`, 4 OC citers of `10.1007/978-3-319-04921-2_23`, and Scharpfenecker's 2017 thesis `OPARU-4390` (if accessible).

# Verification

```bash
.venv/bin/python -B -W error -u targets/das-tr15-100-obdd-gi/verify.py
```
