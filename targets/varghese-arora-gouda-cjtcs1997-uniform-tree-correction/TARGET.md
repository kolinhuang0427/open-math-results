---
title: "Uniform Tree Networks Extension of the Tree-Correction Theorem"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T23:06:39Z"
source: "George Varghese, Anish Arora, and Mohamed Gouda, Self-Stabilization by Tree Correction, Chicago Journal of Theoretical Computer Science 1997, Article 3 (published 1997-11-04; 35 PDF pp., 400,354 B), §7 ¶7-7, printed p. 28 (PDF p. 31)"
identifiers: ["doi:10.4086/cjtcs.1997.003", "Zbl 0924.68148"]
doi: "10.4086/cjtcs.1997.003"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/1997/3/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/1997/3/cj97-03.pdf"
vor_pdf_sha256: "f23b49d9bcdfce582b862f657baa1dad2ed7a59ec3e7f2ca155ba01179a7eb59"
license: "MIT Press CJTCS copyright notice (PDF p. 2: '©1997 The Massachusetts Institute of Technology. Subscribers are licensed to use journal articles in a variety of ways, limited only as required to insure fair attribution to authors and the journal, and to prohibit use in a competing commercial product.'; hosted openly at cjtcs.cs.uchicago.edu; no CC license tag)"
published: "1997-11-04"
area: "Distributed computing / self-stabilization / locally checkable protocols"
problem_type: "YES/NO / construction (extending Theorem 1 from rooted to uniform tree networks)"
---

# Uniform Tree Networks Extension of the Tree-Correction Theorem

## Problem Statement (Verbatim)

Source: George Varghese, Anish Arora, and Mohamed Gouda, *Self-Stabilization by Tree Correction*, *Chicago Journal of Theoretical Computer Science* **1997**, Article `3`, published `1997-11-04` (`doi:10.4086/cjtcs.1997.003`, `Zbl 0924.68148`; precursors `[VAG95]` *2nd WSS*, May 1995, and `[Var93]` MIT PhD thesis `MIT/LCS/TR-583`, Oct. 1993; served VoR PDF `https://cjtcs.cs.uchicago.edu/articles/1997/3/cj97-03.pdf`, HTTP==HTTPS byte-identical, `400,354` B, `35` PDF pp., SHA-256 `f23b49d9bcdfce582b862f657baa1dad2ed7a59ec3e7f2ca155ba01179a7eb59`; `0` errata on landing page; PDF p. 2 MIT Press fair-attribution copyright notice, no CC tag).

Theorem 1 (Tree-Correction in Shared-Memory Systems, §3, PDF p. 11) states that any locally checkable protocol $T$ (with symmetric, nontrivial, closed-intersection link predicates $L_{u,v}$) on a **rooted** tree (symmetry broken via parent pointers) admits an unrestricted tree automaton $T^+$ stabilizing to executions of $T|L$ in time proportional to $\mathrm{height}(T)$.

**Conjecture (§7, ¶7-7, printed p. 28 / PDF p. 31, verbatim):**

> *"Thus our theorem does not follow from the result in [CDK91]. However, the result in [CDK91] applies to uniform tree networks—i.e., without symmetry breaking in the form of parent pointers, as we have used. This is done by a protocol that finds tree centers and directs each node's parent pointer toward its closest center [KPBG94]. We conjecture that the method of [KPBG94] could be applied to make our theorem applicable to uniform tree networks."*

*(Citation `[KPBG94]`: M. Karaata, S. Pemmaraju, S. Bruell, and S. Ghosh, "Self-stabilizing algorithms for finding centers and medians of trees," PODC 1994; journal version `[BGKP99]`, SIAM J. Comput. **29**(2):600–614, 1999. Citation `[CDK91]`: Z. Collin, R. Dechter, and S. Katz, IJCAI 1991; journal version `doi:10.4086/cjtcs.1999.010`.)*

## Resolution Summary

Full self-contained proofs are given in [PROOF.md](PROOF.md) (not peer-reviewed, not formally verified in Lean 4 or Coq):

- **Interleaved (central-daemon) model — YES (Theorem 1):** Under VAG97's exact single-node interleaved shared-memory timed I/O automaton model (§2-6, Appendix A), any uniform locally checkable protocol schema $(T, \mathcal{L})$ on a finite unrooted tree $T$ with $L' \neq \emptyset$ for every center-rooted orientation $T_r$ admits an unrestricted uniform 7-variable automaton $T^{++}$ over $(d_u, h_u, \mathrm{rank}_u, p_u, A_u, B_u, x_u)$ stabilizing silently to a unique center-rooted tree $T_r$ and then to executions of $T_r|L$ in time $\le (4R + 9)\, t_{\mathrm{node}} = O(\mathrm{diam}(T))\, t_{\mathrm{node}}$ ($R = \lfloor \mathrm{diam}(T)/2 \rfloor$). Key components: self-contained iterative leaf-peeling proof of `[KPBG94]` height $h_u$ ($\le (R+1)\, t_{\mathrm{node}}$), 1-bit `BreakTie` 2-center symmetry breaker (crediting Devismes–Tixeuil–Yamashita, `arXiv:0711.3672v2`, *IJFCS* 2015), strictly $1$-hop exact arc-consistency sets $A_u, B_u^* = \{s|u : s \in L'\}$, `Norm_u`, transient-safe `Correct_u` (including explicit $\exists a \in B_u : (a, x_v) \in L_{u,v}$ guard), and VAG97 Theorem 1.
- **Simultaneous distributed daemon — NO (Proposition 2):** Outside VAG97's interleaved model, if adjacent nodes may execute simultaneously, no uniform non-randomized (deterministic or nondeterministic) protocol stabilizes symmetric 2-coloring on the 2-center tree $K_2$, even with countably infinite state space (while Lemma 1's height layer itself still stabilizes synchronously).
- **Disclosed scope & non-claims:** VAG97 §4.2-1 mistakenly derives $L' \neq \emptyset$ from link-wise nontriviality, so global satisfiability $L' \neq \emptyset$ is stated explicitly; locally identified neighbor ports follow VAG97 §2-8 and `[KPBG94]`; for fixed finite $T$, any cap $M \ge R$ yields a strictly finite state set (and uncapped $h_u \in \mathbb{N}$ works across all finite trees), with no claim about $O(1)$-state protocols independent of $\mathrm{diam}(T)$.

## Novelty & Literature Audit

Gate 2 independent prior-art scan (`2026-12-27T11:03:17Z`–`11:06:13Z`, see [notes/novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md)): **`G2_PASS`** (`OPEN_SO_FAR`, `0` prior resolutions found, `0` errata).
- Full-text `PDFKit` scans of **`6` non-self disjoint OA PDFs** (`183` pp., `3,096,721` B, `438,600` UTF-8 B, `431,181` chars; incl. VoR: `7` PDFs, `218` pp., `3,497,075` B), `Crossref` (`3`, `update-to=None`), `OpenAlex` (`W4229874870`, `cb=3`, `0` in `2020–2026`, dup `W283204738` `cb=1`), `OCv2` (`VAG97 3/3`, `KPBG94 6/6`, `CDK99 4/4`, `BGKP99 43/43`), `Zbl 0924.68148`, `HAL` (`0`), `Zenodo` (`312` noise), `Figshare` (`0`), `GitHub` (`0`), `isitsolved` (`0`), `lefttosolve` (`4` unrelated), `hexagonmath.org` (`6` sitemaps, `11,052` URLs, `0` hits), `4` arXiv API queries (`0`), `8` web queries, `5`-way local dedup (`3,606` `TARGET.md`, `0` siblings), and `37` `novelty_grep.py` keywords (`0` collisions).
- **Disclosed residuals:** `[Var93]` (`MIT/LCS/TR-583`, `dspace.mit.edu` `HTTP 405`), Gärtner 2003 EPFL survey (`HTTP 405`), `[VAG95]` (no DOI), Semantic Scholar and DataCite API unavailability during sweep, closed citers in `VAG97` (2001/2006 queuing), `KPBG94`, `CDK99`, and `BGKP99`, plus dup `W283204738`.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/varghese-arora-gouda-cjtcs1997-uniform-tree-correction/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=5421 | KPBG_TREES=8 KPBG_STATES=2857 | AC_CHECKS=7 | TRANSIENT_GUARD_OK=1 | TPP_ROUNDS=4,6,4,5 | RESET_WAVE_OK=1 K2_SYNC_RULES_FAIL=16 | ALL_CHECKS_PASSED
```

[verify.py](verify.py) (`542` lines) AST metadata: `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=[]`, `open_calls=[6]`, `nodes=5421`. Strict word-boundary audited keyword lines: `L6` (`open` call), `L10`–`L18` (`banned` string set: `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`), `L39` (`"float"`, `"complex"` type-name check), `L43` (`"open"` attribute check), `L46` (`"open"` func-id check), and `L49` (`"open"` assertion message) — all inside `ast_self_audit`. Substring-only hits: `L20`/`L47`–`L48` (`open_calls`), and `round` (`L308`, `L310`, `L344`).
