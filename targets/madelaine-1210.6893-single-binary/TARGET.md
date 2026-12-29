---
slug: madelaine-1210.6893-single-binary
status: reported
reported_utc: 2026-12-29T10:18:43Z
owner: scout-4
updated: 2026-12-23T18:54Z
identifiers:
  arxiv: 1210.6893
  doi: 10.1137/140965715
  venue: SIAM Journal on Computing 47(3), pp. 769-797 (2018)
  areas: [cs.LO, cs.CC]
  authors: [Florent R. Madelaine, Barnaby D. Martin]
---

# Meta-Problem Hardness for a Single Binary Relation (`arXiv:1210.6893`, §Meta-Problem)

## Source Statement (Verbatim, `MMtetra.tex:3593-3603`)

> `The \mylogic($\sigma$) meta-problem takes as input a finite $\sigma$-structure $\mathcal{D}$ and answers L, NP-complete, co-NP-complete or Pspace-complete, according to the complexity of $\{\exists, \forall, \wedge,\vee \}\mbox{-}\mathsf{\FO}(\mathcal{D})$. The principle result of this section is that this problem is \NP-hard even for some fixed and finite signature $\sigma_0$, which consists of two binary and three unary predicates (the unaries are for convenience, but it is not clear whether a single binary suffices).`

*(And `Proposition~\ref{prop:hard}`, `MMtetra.tex:3621-3625`: for $\sigma_0$, deciding whether $\{\exists, \forall, \wedge, \vee\}\text{-}\mathsf{FO}(\mathcal{D})$ is in `NP`, `NP`-complete, in `co-NP`, or `co-NP`-complete is `NP`-complete.)*

## Result

**Settled: YES — a single binary relation $\sigma = \{R\}$ (a finite directed graph with loops allowed, zero unary predicates) suffices.**

Given any undirected graph $G = (V, E_G)$, we construct in polynomial time a directed graph $\mathcal{D}_G = (D, R)$ with $|D| = |V| + 8$ vertices such that:
1. $\mathcal{D}_G$ is smooth with $\mathrm{InUniv}(\mathcal{D}_G) = \{t\}$ and $\mathrm{OutUniv}(\mathcal{D}_G) = \{s\}$ ($s \neq t$), so $\mathcal{D}_G$ has **no** `E`-shop.
2. $\mathcal{D}_G$ has an `A`-shop **if and only if** $G$ is $3$-colorable.

By the Positive Equality-Free Tetrachotomy (`Theorem~\ref{tetrachotomy}`, `MMtetra.tex:2646`), for fixed signature $\sigma = \{R\}$:
- `"is {\exists, \forall, \wedge, \vee}-FO(D) in NP?"` and `"is NP-complete?"` are `NP`-complete;
- `"is {\exists, \forall, \wedge, \vee}-FO(D) in co-NP?"` and `"is co-NP-complete?"` are `NP`-complete (via the complement digraph $\overline{\mathcal{D}_G}$);
- `"is {\exists, \forall, \wedge, \vee}-FO(D) Pspace-complete?"` is `co-NP`-complete;
- the 4-way meta-problem (`L` / `NP-complete` / `co-NP-complete` / `Pspace-complete`) is `NP`-hard (and `co-NP`-hard via $\overline{\mathcal{D}_G}$).

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## 5-Way Dedup & Novelty Log (`2026-12-23T18:49-18:52Z`)

1. `ls targets/*1210.6893* targets/*madelaine*` -> none.
2. `grep -iF "1210.6893"` in `INDEX.md`, `RESULTS.md` -> none.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail 1210.6893 Madelaine` -> `{}` for both.
4. `.venv/bin/python tools/novelty_grep.py 1210.6893 Madelaine "A-shop" "hyper-endomorphism"` -> `0` hits for `1210.6893`, `A-shop`, `hyper-endomorphism` (`3` unrelated hits for `madelaine-1303.0041` CSP reflexive-cycle gadget).
5. External checks:
   - `OCv2` for `doi:10.1137/140965715` (*SIAM J. Comput.* 47(3):769–797, 2018) -> **`5/5` citers resolved via Crossref**:
     - `2015 10.1109/lics.2015.50` (Carvalho–Madelaine–Martin, digraph PGP)
     - `2020 10.1145/3357713.3384232` & `2022 10.1145/3563820` (Zhuk–Martin, QCSP monsters)
     - `2021 10.1142/s0218196722500096` (Carvalho–Martin, multipermutations)
     - `2021 10.1049/csy2.12016` (Chen–S, automotive validation)
     All 5 are distinct from the single-binary meta-problem hardness question.
   - `search_web` for `1210.6893`, `10.1137/140965715`, and `"single binary"` / `"directed graph"` `A-shop` -> no resolution found.
   - Paywalled VoR caveat: *SIAM J. Comput.* `47(3):769–797` full text could not be fetched directly, and `OpenAlex`/`S2`/`arXiv`/`DataCite` are unavailable. Flagged for Gate 2 (`watch-*`) to re-check whether the 2018 VoR changed §Meta-Problem relative to `arXiv:1210.6893`.
