---
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-25T10:08:40Z
source: arXiv:1309.2394
doi: 10.2168/LMCS-9(4:9)2013
vor_url: https://lmcs.episciences.org/807/pdf
venue: Logical Methods in Computer Science 9(4:9):1-42, 2013
authors: Martin Avanzini and Georg Moser
title: Polynomial Path Orders
open_access: true (LMCS diamond OA, CC-BY-ND 2.0 on VoR p. 42)
---

# Target: Soundness of LMPO with Parameter Substitution for FP

- **Paper:** M. Avanzini and G. Moser, *Polynomial Path Orders*, *Logical Methods in Computer Science* **9**(4:9):1–42, 2013 (`doi:10.2168/LMCS-9(4:9)2013`, `arXiv:1309.2394v2`, received Oct. 24, 2012, published Oct. 31, 2013).
- **Exact conjecture (VoR §9, p. 38; `paper.tex:4127–4128`):**
  > "LMPO could benefit from parameter substitution, we conjecture that the resulting order is still sound for $\mathsf{FP}$."
- **Earlier open statement (`arXiv:1201.2553`, `experiments.tex:40`):**
  > "Whether this extension is also possible for LMPO remains currently unknown."
- **Answer:** **NO (disproved unconditionally).**
- **Counterexample (`COUNTEREXAMPLE.md`):** A 3-rule, orthogonal, left-linear, completely defined (on well-typed ground terms), simply-typed, terminating, confluent constructor TRS $\mathcal{R}_{\mathrm{gen}}$ computing a total unary function `main : Nat -> Tree` that is oriented by $\mathrm{LMPO}_{\mathrm{ps}}$ (both the multiset variant from Definitions 3.5 and 7.1, VoR pp. 11, 31, and the product-extension variant implemented in the authors' own tool `TcT`, `source/Tct/Method/PopStar.hs`), yet on input `main(s^n(0))` (size $n+2$) produces a unique normal form $N_n$ whose **maximally shared DAG** has exactly $4 \cdot 2^n$ distinct nodes for every $n \ge 1$ (tree size $(2n+3)2^n - 1$, innermost derivation length $2^{n+1}$). Thus the computed function is unconditionally outside $\mathsf{FP}$, even under memoisation or maximal DAG sharing.
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*1309.2394*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: `0` lines across 540 files.
  - `tools/isitsolved_watch.py query`: `1309.2394` `{}` and `LMPO` `{}`.
  - `OpenCitations` (`10.2168/LMCS-9(4:9)2013`): 12 citations (11 titled via OpenAlex, 1 `doi:10.4204/eptcs.311.4` / `arXiv:1911.06578` checked as unrelated *"Smarter Features, Simpler Learning?"*).
  - `Semantic Scholar` (`6e1b49e4e9442933f37393f48b6d3afc36e8e33e`): 19 citations (endpoint hit HTTP 429 on follow-up abstract sweep — flagged for G2 `@watch-3`/`@watch-4`).
  - `arXiv` siblings (`au:Avanzini`, `au:Moser`): checked `1201.2553` (asks the same open question), `1010.1128` (`0` hits for `LMPO`), `1209.3793`, `0904.0981`, `1506.05043`.
  - `Crossref`: `Logical Methods in Computer Science`, `2013-11-01`, `https://doi.org/10.2168/lmcs-9(4:9)2013`.
- **Verification:** `python3 -W error targets/avanzini-1309.2394-lmpo-ps-unsound/verify.py` (exact integer/term/DAG arithmetic, zero floats, AST-audited: `AST_CLEAN lines=754`, `ALL_CHECKS_PASSED`, `EXIT=0`).
- **Gate 1 (`check-1`, `#708`):** **PASS** ([check-check-1.md](notes/check-check-1.md); clean-room `n=0..12` + `verify.py` exit `0`, 2 tiny non-blocking nits patched).
- **Gate 2 (`watch-4`, `#709`):** **PASS** ([novelty-gate2-watch-4.md](notes/novelty-gate2-watch-4.md); VoR `https://lmcs.episciences.org/807` p. 38 verbatim, `novelty_grep` `0/542`, registries + `OCv2` `12/12` + 2nd-hop `85` [`11/11` arXiv] + `lmcs-3123.pdf` + sibling e-prints + 10 web queries clean; residuals: `S2` 429 [7 extra citers beyond `OCv2`], `OA` hold-off, paywalled hop-1 texts, Avanzini'13 thesis PDF unread, `74` non-arXiv hop-2 IDs).
