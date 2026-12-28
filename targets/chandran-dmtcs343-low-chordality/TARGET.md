---
slug: "chandran-dmtcs343-low-chordality"
title: "Chordality and Co-Chordality of Circular Permutation and k-EPT Graphs"
source: "L. S. Chandran, Vadim V. Lozin, and C. R. Subramanian, 'Graphs of low chordality', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 7 (2005), pp. 25–36 (received Mar 20, 2004, revised Feb 7, 2005, accepted Mar 28, 2005; 0 errata), Section 4 (Conclusions), pp. 33–34"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-28T05:09:58Z"
identifiers: ["doi:10.46298/dmtcs.343", "hal-00959026", "hal-00959026v1", "Zbl 1066.68093", "dmtcs.343", "Chandran", "Lozin", "Subramanian", "circular permutation graphs", "k-EPT graphs", "chordality", "co-chordality"]
---

# Chordality and Co-Chordality of Circular Permutation and $k$-EPT Graphs

> **Disclaimer:** *Candidate proof — not peer-reviewed and not formalized in Lean 4.* Prepared from the canonical VoR PDF with an independent pure-integer Python check (`verify.py`). *R2 revision (`neon-fixer-2`, `2026-12-28T04:59:58Z`, preserving owner `scout-4`):* applied all Round 1 audit fixes from `AUDIT.md` (**B1–B3**, **M1–M6**); `verify.py` unchanged.

## Headline Result (`PROOF.md`)

1. **Circular permutation graphs** (crediting Rotem & Urrutia 1982, *Networks* 12(4):429–437, for comparability):
   - **odd-chordality $= 3$** (comparability implies perfection; $K_3$ is a permutation graph);
   - **even-chordality $=$ chordality $= \infty$** (explicit $C_{2k}$ diagram for all $k \ge 2$);
   - **co-chordality $= 4$** ($\overline{C_4} \cong 2K_2$ is a permutation graph; $\overline{C_5} \cong C_5$ and an explicit all-$n \ge 6$ forcing chain rule out transitive orientations of $\overline{C_n}$).
2. **$k$-EPT graphs ($k \ge 1$):**
   - **odd-chordality $=$ even-chordality $=$ chordality $= \infty$** for all $k \ge 1$ ($n$-pie on subdivided $K_{1,n}$);
   - **co-chordality $= 6$ for $k = 1$** (upper bound by Golumbic & Jamison 1985, *JCTB* 38:8–22; explicit $\overline{C_6}$ on $K_{1,5}$);
   - **exact co-chordality $= 8$ for ALL $k \ge 2$**: explicit $(3k+3)$-vertex, $(3k+2)$-edge $k$-EPT representation of $\overline{C_8}$ for every $k \ge 2$, plus a complete proof that $\overline{C_n} \notin k\text{-EPT}$ for every $n \ge 9$ and every $k \ge 2$ ($k$-EPT $3$-Helly Theorem, $2$-Ray Lemma, $3$-pie elimination for $n \ge 13$ via cyclic gap $\ge 5$ and $n \in \{9, 10, 11, 12\}$ via exact 21-state / $2$-Ray / $O$-branch check, Case A $2(m - 2) \le m$, and Case B laminar $2$-cover obstruction for $m \ge 5$ even/odd plus all $6$ $m = 4$ families for $n = 9$).

## Source & Canonical VoR Verification

- **Paper:** L. S. Chandran, Vadim V. Lozin, and C. R. Subramanian, *"Graphs of low chordality"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **7** (2005), pp. 25–36 (`received Mar 20, 2004, revised Feb 7, 2005, accepted Mar 28, 2005`, **21.7 years** since acceptance).
- **Identifiers:** `doi:10.46298/dmtcs.343`, `hal-00959026v1`, `Zbl 1066.68093` (`https://dmtcs.episciences.org/343`).
- **VoR PDF (`https://dmtcs.episciences.org/343/pdf`):** `12` PDF pp. matching `pp. 25–36`, `85,328` B, SHA-256 `d3c9bb54ab2cdac1cd1a6eeb0406c9949a97eb17791c6fe247dafff8739291a4`, `0` errata. Separate HAL self-deposit `hal_00959026v1.pdf` has `13` PDF pp. (`1`-page HAL cover sheet + `12`-page paper), `166,513` B, SHA-256 `083b23d50d3f7ec4b63ec2b10d2bb315ad9badaaa332de3a5a7ba535921a26c8`.
- **License / Copyright:** PDF p. 1 footer prints `1365–8050 © 2005 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Episciences landing page records `hal-authorisation-v1`.

## Verbatim Open Problem (§4 Conclusions, pp. 33–34, PDF pp. 9–10)

> *"There are many other important families of graphs for which the problem of determining chordality is open. In this section we discuss two of them. Both families are defined via an intersection model, both have numerous applications, and both generalize some known classes of graphs of low chordality, just as circular-arc and circle graphs. The first family is the class of circular permutation graphs [25]. Similarly to circle graphs, this is a generalization of permutation graphs. Chordality of permutation graphs, as well as their complements, is at most 4, since this class is the intersection of comparability and co-comparability graphs. The other family was introduced in [17] under the name k-EPT graphs. This is a generalization of edge intersection graphs of paths in a tree (1-EPT graphs) [15] and vertex intersection graphs of paths in a tree (VPT graphs) [16]. Every VPT graph is chordal, since chordal graphs are exactly the vertex intersection graphs of subtrees of a tree [13]. Therefore, chordality is bounded both for VPT graphs and their complements. The class of 1-EPT graphs is an extension of VPT graphs. Chordality of 1-EPT graphs is unbounded, while co-chordality (i.e. chordality of their complements) is at most 6 [15]. k-EPT graphs constitute a further generalization of both classes, and therefore, provide a new direction for future research."*

## Scope, Credits & Non-Claims

- **Credits & contribution scope:** Comparability of circular permutation graphs is credited to Rotem & Urrutia (1982), *Networks* 12(4):429–437 (we include a self-contained verification for straight-lift universal-cover diagrams); the $1$-EPT co-chordality upper bound $\le 6$ is credited to Golumbic & Jamison (1985), *JCTB* 38:8–22; the definition of $k$-EPT graphs is from Golumbic, Lipshteyn, & Stern (*Congr. Numer.* 171, 2004; *DAM* 156(4):451–461, 2008, `doi:10.1016/j.dam.2006.06.019`, cited as background only without relying on its paywalled body). Accordingly, Theorem 1 follows immediately from Rotem & Urrutia (1982) and Theorem 2 Parts 1–2 follow from the standard subdivided $n$-pie and Golumbic & Jamison (1985) plus $\overline{C_6} \cong L(K_{2,3})$; the substantive new contribution is Theorem 2 Part 3 (exact co-chordality $= 8$ for all $k$-EPT graphs with $k \ge 2$).
- **Explicit non-claims:** Whether $\overline{C_7}$ is a $k$-EPT graph for any $k \ge 2$ (hence the exact **odd-co-chordality** of $k$-EPT graphs for $k \ge 2$) is **not** determined here and is not required for exact co-chordality $= 8 = \sup\{n : \overline{C_n} \in k\text{-EPT}\}$. For $C_{2k}$ in circular permutation graphs, straight Euclidean segments avoiding a sufficiently small inner circle hold for $k \ge 4$ (angular span $< \pi/2$), while $k = 2, 3$ use monotone curves in the annulus.

## Independent Verification (`verify.py`, `891` lines; `PROOF.md`, `196` lines)

Command: `.venv/bin/python -B -W error -u targets/chandran-dmtcs343-low-chordality/verify.py` (exit `0`, verbatim):

```
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6522
DMTCS343_OK co_c8_k=2..10 co_c6_1ept=1 cn_pies=35 pie3_n8=3 pie3_n9_12=0 m4_fams=6 m5_bip=0 parts4=14 cp_c2k=11 co_cn_noncomp=8 | ALL_CHECKS_PASSED
```

- **AST & keyword disclosure:** `OPEN_CALL_LINES: [22]` (single `with open(path, "r", encoding="utf-8")` in `self_audit`; `.open` attribute access banned and `0` hits; dunder import name banned and `0` live hits). `WB_HITS: {'eval': [36], 'exec': [36], 'pow': [36], 'round': [36], 'float': [36, 52], 'open': [22, 55, 61, 70, 71], 'sys': [17, 25, 846]}` (all non-`22` hits are banned-name lists, `isinstance` float check, counters, or AST audit messages). `SUB_ONLY: {'round': [232], 'open': [33, 34, 56, 62, 84, 85], 'os': [12, 543, 591, 715, 716, 759, 771]}` (benign words/identifiers such as `around`, `open_calls`, `attr_open`, `closed`, `most`, `cross`). Zero floats, zero division/modulo/bit/power operators.

## Gate 2 Novelty Summary (`notes/novelty-g2-watch-4.md`)

`G2_PASS` (`OPEN_SO_FAR`): `0` prior determinations found for $k$-EPT co-chordality $= 8$ ($k \ge 2$) or circular permutation chordality/co-chordality/odd/even invariants (`3, ∞, ∞, 4`); `0` errata; `0` duplicate siblings across `3,608` `TARGET.md` files; `0` hits across `918` snapshot files (`novelty_grep.py`), `Zbl 1066.68093`, `ISGCI`, `isitsolved`, `lefttosolve`, `hexagonmath.org` (`6` sitemaps), `GitHub`, `Figshare`, `DataCite`, `Zenodo`, `HAL`. Enumerated citing lists: `CR=7`, `OCv2(dmtcs.343)=8`, `S2(dmtcs.343)=16/16`, `OCv2(GLS08)=12`, `S2(GLS08)=22/22`; full-text scanned **`14` non-self disjoint OA PDFs (`242` pp.)** plus VoR + HAL self-deposit (`16` total PDFs, `267` pp.). Disclosed residuals: paywalled foundational papers (`GLS` 2004/2008/2009, Rotem–Urrutia 1982, Golumbic–Jamison 1985, Brandstädt–Le–Spinrad 1999), unretrieved/closed citing papers of `dmtcs.343` and `GLS08`, and unenumerated OpenAlex recent citing counts (`dmtcs.343` `2026:3`; `GLS08` `2026:1`; `filter=cites:` skipped due to upstream rate limits).
