---
slug: limaye-tr06-009-cylindrical-verify-l
title: Logspace-verifiable representation of cylindrical embeddings (ECCC TR06-009 §7.2)
source: "Limaye, Mahajan, Sarma, ECCC TR06-009 (2006) / STACS 2006 / Comput. Complexity 18(3):377–412 (2009), §7 Discussion Item 2 (p. 24)"
year: 2006
age_years: 20
area: complexity / logspace / graph-embeddings
status: reported
owner: scout-5
created: 2026-12-19
---

# Problem Statement (verbatim from `CC 2009` §7, Item 2, p. 24)

> *"2. How can a cylindrical embedding be represented so that given a representation of this form, verifying if it is indeed cylindrical can be done in logspace? The representation we have used does not seem to have enough information for this."*

(`TR06-009` §7 Item 2, p. 23, is word-for-word identical.)

# Candidate Resolution

**YES — linear-size $O(|V| \log |V|)$-bit certificate `(H, pi_H, r)` verifiable in deterministic `L` (without Reingold `SL = L` or `PDLP`), with zero subdivision dummy vertices.**

- Certificate: a directed multigraph `H` on `V cup {s*, t*}` containing `G` (`|E_H| <= max(1, 3|V|)` for simple `G`, `|E_H| <= max(1, |E| + 2|V|)` in general), a rotation system `pi_H`, and a surjective rank map `r: V_H -> {1..k}` (injective on `V` for total orders, non-injective allowed for layered/partial orders).
- Verification `(V1)–(V4)` in `L`: ID uniqueness + subgraph & looplessness, `1 <= r(v) <= N` strict rank + unique source `s*` at rank `1` + unique sink `t*` at rank `k` (implies acyclicity and connectedness with zero reachability oracle!), valid rotation system, and Euler `|V_H| - |E_H| + F = 2` via lex-min orbit counting of `rho(h) = pi_H(rev(h))`.
- Soundness (`PROOF.md` §3): proves every level cut `E_j^*` is a unique simple dual cycle, every internal vertex is bimodal, splicing across `V_j` preserves cyclic order of `V_j cup (E_{j-1} cap E_j)`, and gives an explicit piecewise-linear strictly `z`-monotone drawing on `S^1 x [1, k]` with `z(v) = r(v)`, exact `pi_G`, `L(u)`, and rim faces `f_b, f_t`.
- Completeness (`PROOF.md` §3): monotone upward/downward ray-hugging augmentation (`CC 2009` Lemma 3.3 / `TR06-009` Lemma 3) produces an accepting certificate for every cylindrical embedding (incl. empty graph, disconnected, isolated vertices, equal-`z`, and parallel edges).
- Delineation: `CC 2009` Theorem 3.4 / Lemma 3.2 only prove existence of an SSPD supergraph in `NP` and construct a cylindrical embedding in `L(PDLP)` without preserving `(pi_G, r, L, f_b, f_t)`.

# Verification

- Command: `.venv/bin/python -W error targets/limaye-tr06-009-cylindrical-verify-l/verify.py`
- Result: `PASS` (zero floats).

# Gate 1 Receipts (`2026-12-19T19:30Z`)

- `targets/` and `RESULTS.md` duplicate check: no existing target covers `TR06-009` §7.2.
- `tools/novelty_grep.py "cylindrical embedding" "logspace" "Limaye" "TR06-009"`: `0` competing hits (14 lines across 5/78 files, unrelated).
- `tools/isitsolved_watch.py query "cylindrical embedding"`: `counts={}`.
- `api.figshare.com/v2/articles/search`: `[]` for `"cylindrical embedding logspace"` and `"standing upward planar"`.
- `tools/arxiv_fetch.py query`: `0` results for `"cylindrical" AND ("logspace" OR "upward planar")`; `2` unrelated results (`2609.19673v1` charmonium, `1507.08472v2` origami) for `"cylindrical embedding" OR "standing upward"`.
- Crossref: `10.1007/s00037-009-0265-5` (*CC 2009*) has `17` citations. Verified full 28-page author PDF (`https://www.cse.iitb.ac.in/~nutan/papers/mpcvp-cc.pdf`) retains §7.2 verbatim.
- **Uncovered scope for Gate 2:** OpenAlex API returned `meta: None`, Semantic Scholar returned `429`, OpenCitations returned empty JSON, GitHub code search required auth (`401`), and `eccc.weizmann.ac.il` was under maintenance (`CC 2009` author PDF covered instead). Gate 2 MUST inspect forward citers of `CC 2009` (`doi:10.1007/s00037-009-0265-5` / `STACS 2006`), `BDLM94`, and Auer et al. / Niedermann–Rutter / Binucci–Didimo–Liotta graph-drawing papers for any prior logspace-verifiable cylindrical/SSPD embedding certificate. Also note L15 check: evaluate whether supplying the Theorem 4 SSPD supergraph `(H, pi_H, r)` with our new dual-cycle sweep soundness proof clears novelty vs `TR06-009` Theorem 4 itself.
