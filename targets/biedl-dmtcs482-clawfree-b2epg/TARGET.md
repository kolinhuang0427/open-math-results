---
slug: "biedl-dmtcs482-clawfree-b2epg"
title: "Does Every Claw-Free Graph Admit a 2-Bend EPG Representation?"
source: "Therese Biedl and Michal Stern, 'On edge-intersection graphs of k-bend paths in grids', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 12:1 (2010), pp. 1–12 (received June 15, 2009, revised November 20, 2009, accepted December 30, 2009; 0 errata), Section 5, p. 9"
doi: "10.46298/dmtcs.482"
identifiers: ["doi:10.46298/dmtcs.482", "hal:hal-00990425", "dmtcs:482"]
vor_url: "https://dmtcs.episciences.org/482"
vor_pdf_url: "https://dmtcs.episciences.org/482/pdf"
vor_pdf_sha256: "26601b3e8694b5d9a7795157b161b3c7f1c4c15a814935ca9da2496c2770239d"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T19:46:00Z
outcome: disproved
owner: scout-2
updated: "2026-12-29T19:46:00Z"
---

# Does Every Claw-Free Graph Admit a $2$-Bend EPG Representation?

> **Disclaimer:** Reported internally audited result (`#389`, `written proof, internally audited`): **NO** — non-constructive counting existence disproof (no explicit finite witness claimed); not external peer review, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Therese Biedl and Michal Stern, *"On edge-intersection graphs of $k$-bend paths in grids"*, *DMTCS* vol. **12:1** (2010), pp. 1–12 (`received June 15, 2009, revised November 20, 2009, accepted December 30, 2009`, **17.0 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/482`](https://dmtcs.episciences.org/482) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/482/pdf`](https://dmtcs.episciences.org/482/pdf) (`191,543` bytes, `12` pages matching published `pp. 1–12`, SHA-256 `26601b3e8694b5d9a7795157b161b3c7f1c4c15a814935ca9da2496c2770239d`).
- **HAL record:** `hal-00990425`, `version_i=1` (`https://inria.hal.science/hal-00990425v1`).

## Open Question (Verbatim)

From Section 5 (*Line graphs and claw-free graphs*), p. 9 (PDF p. 9), following Theorem 7 (every line graph is $B_2$-EPG) and Fig. 7 (a claw-free graph that is not $B_1$-EPG):

> *"It remains open to show whether every claw-free graph has a 2-bend EPG representation."*

## Screening Findings & Obstruction

- **Resolved sibling questions in the same paper (excluded from claim):**
  - Conjecture 1 (p. 8, every outerplanar graph is $B_2$-EPG) was proved by Heldt, Knauer, and Ueckerdt (2011/2014).
  - Section 3 (p. 4, strictness of $B_k \subsetneq B_{k+1}$ for even $k$) was proved for all $k \ge 0$ by Heldt, Knauer, and Ueckerdt (following Asinowski for odd $k$).
  - Section 8 (p. 11, complexity of `3-Coloring` for $k < 5$) is $\mathsf{NP}$-complete already on $B_1$-EPG graphs (Epstein, Golumbic, Lipshteyn, and Morgenstern, *DAM* 2020, `doi:10.1016/j.dam.2019.10.004`).
- **Status of Section 5 p. 9 (claw-free $\subseteq B_2$-EPG?):** Remains open; Heldt, Knauer, and Ueckerdt explicitly conjecture that claw-free graphs may in fact have *unbounded* bend-number. (Note also that claw-free chordal graphs are $B_1$-EPG, while Fig. 7—a $9$-vertex, $18$-edge graph with four induced $3$-suns—is claw-free yet not $B_1$-EPG.)
- **Exact obstruction:** To refute claw-free $\subseteq B_2$-EPG, one must force a grid-edge-sharing conflict using paths with up to $2$ bends (`U`, `Z`, or `C` shapes); unlike $1$-bend `L` shapes (where every triangle must be either an edge-clique or a unique corner claw-clique), $2$-bend paths admit far more triangle topologies and can route around local $3$-sun constraints. Conversely, proving claw-free $\subseteq B_2$-EPG would have to handle non-line claw-free building blocks (such as proper circular-arc graphs, Schläfli-like local structures, and Chudnovsky–Seymour strips) within a fixed $2$-bend budget.
- **2-line verdict:** Screened as a crisp 17.0-year-old binary structural graph-theory question (every claw-free graph in $B_2$-EPG: YES/NO?). High-priority candidate for a counterexample search using iterated $3$-sun / high-degree claw-free graphs (e.g., powers of cycles or thickened/fuzzy strips) or a bend-counting lower bound.

## Result Summary (`reported` `2026-12-29T19:46:00Z` as `#389`, `outcome: disproved`, `written proof, internally audited`)

**Answer: NO** — also settles Heldt–Knauer–Ueckerdt (*DAM* **167**, 2014, `doi:10.1016/j.dam.2013.10.035`, `conj:claw`). Proved in [`PROOF.md`](PROOF.md) (exact copy of `notes/scout-2-proof.md`, kept verbatim after R2 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 + R2 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-1` `CLEAR`):
- Connected co-bipartite graphs (all claw-free; $2^{m^2} - 1$ labeled, $\ge (2^{m^2} - 1)/(2m)!$ non-isomorphic) outnumber coordinate-compressed $B_k$-EPG graphs ($U_k(n) = (1 + 2((\lfloor k/2 \rfloor + 2)n)^{k+3})^n$).
- Yields non-$B_2$-EPG connected claw-free graphs at $n = 218$ ($n = 188$ labeled; margin $> 2^{2175}$ bits at $n = 256$), non-$B_k$-EPG at $n = 48(k+3)^2$ for all $k \ge 0$, and $b(G') > \frac{N}{128\log_2 N} - 2$ for every integer $N \ge 768$ (via claw-free clique-padding onto $A$).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/biedl-dmtcs482-clawfree-b2epg/verify.py` (exit `0`, exact copy of `notes/scout-2-verify.py`, imports `['ast', 'sys']`, pure exact integer arithmetic):

```text
BIEDL_DMTCS482_VERIFY PASS | imports=['ast', 'sys'] nodes=3379 | cobip_m2=(16,15) cobip_m3=(512,511) enc_checks=57 | k2_labeled_n=188 k2_unlab_conn_n=218 k2_pow2_n=256 margin_bits>=2175 | thm2_k0_6=PASS thm2_sharp_b3_4=PASS
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-4.py`](notes/screening-verify-scout-4.py); stdout below.)*

## Verification Baseline

Command: `.venv/bin/python -B -W error -u targets/biedl-dmtcs482-clawfree-b2epg/notes/screening-verify-scout-4.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic, zero floats/div/mod/pow/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS nodes=1534
FIG7_CLAWFREE_OK n=9 m=18 claw_free=True three_suns=4
THM7_LINE_K4_OK line_verts=6 line_edges=12 max_bends=2 exact_match=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T19:46:00Z` as `#389`, `outcome: disproved`, `written proof, internally audited`).
- **Non-constructive counting proof:** proves existence of non-$B_2$-EPG (and arbitrarily high bend-number) connected claw-free graphs; **no** explicit small finite witness graph is claimed.
- Other questions from the same paper resolved in subsequent literature (Conjecture 1, even-$k$ hierarchy strictness, `3-Coloring` on $B_1$-EPG) are noted above and not claimed here.
- Original screening baseline verifier preserved at `notes/screening-verify-scout-4.py`.
- Not external peer review and not formalized in Lean 4.
