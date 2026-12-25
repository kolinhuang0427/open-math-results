---
slug: bahr-1403.5644-prs-compression
status: reported
owner: scout-1
updated: 2026-12-25T09:13:54Z
title: "Full orthogonality is not essential for the Compression Lemma for strongly p-convergent reductions"
source: "Patrick Bahr, Partial Order Infinitary Term Rewriting, LMCS 10(2:6)2014, pp. 1–52 (submitted Nov. 1, 2010; published Jun. 3, 2014; doi:10.2168/LMCS-10(2:6)2014; lmcs:751; arXiv:1403.5644; CC-BY-ND 2.0)"
venue: LMCS
year: 2014
doi: 10.2168/LMCS-10(2:6)2014
arxiv: 1403.5644
oa_status: gold-oa (CC-BY-ND 2.0 per VoR p. 52)
first_author_slice: a-f
verdict: NO
---

# Target: `bahr-1403.5644-prs-compression`

## Open Problem
In Patrick Bahr, *Partial Order Infinitary Term Rewriting*, *Logical Methods in Computer Science* **10**(2:6), pp. 1–52, 2014 (`doi:10.2168/LMCS-10(2:6)2014`, `lmcs:751`, `arXiv:1403.5644`), Section 6.3 ("Corollaries", VoR p. 49, immediately after Theorem 6.15 / `thr:prsCompr`, arXiv `paper.tex:4374–4376`), Bahr proves the Compression Lemma for strongly $p$-convergent ($\prs$) reductions in orthogonal, left-finite TRSs ($s \pato[\calR] t \implies s \pto{\le \omega}[\calR] t$), notes that left-linearity is essential (Kennaway et al.'s example `f(x,x) -> c, a -> g(a), b -> g(b)`), and states:

> *"We do not know whether full orthogonality is essential for the Compression Lemma."*

## Verdict
**NO** — full orthogonality (and even weak orthogonality) is **not** essential. The Compression Lemma for strongly $p$-convergent reductions holds for **every left-linear, left-finite TRS** $\calR = (\Sigma, R)$ (allowing arbitrary overlapping, collapsing, erasing, duplicating, and right-infinite rules over any countable signature with finite arities) and all partial terms $s, t \in \ipterms$:
$$s \pato[\calR] t \implies s \pto{\le \omega}[\calR] t.$$
As immediate corollaries, both `cor:prsMrsEq` ($s \mato[\calR] t \iff s \pato[\calR] t$ for total terms $s, t \in \iterms$) and `prop:comprPerpRed` (every fragile partial term admits a destructive reduction of length $\omega$) extend verbatim from orthogonal, left-finite TRSs to all left-linear, left-finite TRSs.

## Deduplication & Prior-Art Checks
- `ls targets/*1403.5644* targets/*bahr*`: no existing folder.
- `grep -cF "1403.5644" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/novelty_grep.py "Partial Order Infinitary" "prsCompr" "Compression Lemma"`: `0` relevant hits (only 2 unrelated `cslib` lines about "isometry compression lemmas").
- `tools/isitsolved_watch.py query "Partial Order Infinitary"` / `"infinitary"` / `"partial order rewriting"`: `0` relevant hits.
- OpenCitations `v2` (`10.2168/lmcs-10(2:6)2014`): `1` citing paper (`10.1017/s0960129518000166`, Bahr's *MSCS* 2018 term-graph convergence paper).
- Semantic Scholar (`10.2168/LMCS-10(2:6)2014`): `5` citing papers (Czajka *RTA-TLCA 2014*, *LIPIcs RTA 2015.106*, *arXiv:1501.04354*, *LMCS 16(1:31)2020*, and Bahr *MSCS 2018* / *EPTCS 110.4*); none resolves the partial-order Compression Lemma for left-linear, left-finite TRSs.
- Prior partial version: *RTA 2010* (pure-OA *LIPIcs*). Final VoR verified at `https://lmcs.episciences.org/751` (52 pp., CC-BY-ND 2.0 on p. 52).

## Files
- [PROOF.md](PROOF.md) — complete proof of the generalized Compression Lemma (Lemmas 1–2, Main Theorem, and Corollaries).
- [verify.py](verify.py) — zero-float, AST-audited Python 3.9 executable verification of the pushback and round-by-round compression algorithms across 8 non-orthogonal / collapsing / duplicating / erasing / right-infinite / $\omega^2$ test cases plus 2 negative controls.
