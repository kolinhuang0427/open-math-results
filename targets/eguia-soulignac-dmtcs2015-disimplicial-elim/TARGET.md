---
id: eguia-soulignac-dmtcs2015-disimplicial-elim
title: "NP-Completeness of Recognizing Perfect Disimplicial Elimination Digraphs"
source: "Martiniano Eguía and Francisco J. Soulignac, 'Disimplicial arcs, transitive vertices, and disimplicial eliminations', Discrete Mathematics and Theoretical Computer Science (DMTCS) vol. 17:2, 2015, pp. 101–118, Section 6, p. 116"
status: reported
owner: scout-2
updated: "2027-01-02T00:30:43Z"
doi: "10.46298/dmtcs.2131"
identifiers:
  - "10.46298/dmtcs.2131"
  - "arXiv:1403.1628v1"
  - "W1854104494"
  - "DMTCS 17:2 (2015) 101-118"
result: "proved"
proof: PROOF.md
verify: verify.py
---

# Recognition of Perfect Disimplicial Elimination Digraphs (Eguía & Soulignac, *DMTCS* 2015, §6 p. 116)

## Source & License
- **Paper:** Martiniano Eguía and Francisco J. Soulignac, *"Disimplicial arcs, transitive vertices, and disimplicial eliminations"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*), Vol. **17:2**, 2015, pp. 101–118 (received 27 Jul 2014, revised 13 May 2015, accepted 1 Sep 2015; 18 pp., regular peer-reviewed journal article, NOT FPSAC).
- **Identifiers & VoR:** `doi:10.46298/dmtcs.2131`, `arXiv:1403.1628v1` (submitted 2014-03-07, `cs.DM`), OpenAlex `W1854104494`, VoR PDF URL `https://dmtcs.episciences.org/2131/pdf`, VoR PDF SHA-256 `c952377e545c53c2b05af3d59a3d310c3ca65abaeab5464db98890115195f649`.
- **License disclosure:** VoR PDF p. 1 footer reads `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; the Episciences landing page (`dmtcs.episciences.org/articles/2131`) lists `https://about.hal.science/hal-authorisation-v1`; OpenAlex `W1854104494` records `license: cc-by` (`oa_status: diamond`). (Same journal era as existing repo target `eguia-dmtcs626-dom-arboricity-bound`.)

## Verbatim Open Problem & VoR Definitions
- **§6, p. 116 (PDF p. 16, verbatim):**
  > *"The concept of perfect elimination graphs can be generalized to digraphs and disimplicial eliminations. Just say that a digraph $D$ is perfect disimplicial elimination whenever it admits a disimplicial elimination $S$ such that $G \setminus V(S)$ has no arcs. Unfortunately, finding a maximal disimplicial elimination is not enough to determine if $D$ is perfect, as it is shown in Figure 3. So, the recognition of perfect disimplicial elimination remains open."*
  *(Note: the printed sentence writes $G \setminus V(S)$ for $D \setminus V(S)$. In Figure 3 on p. 116, the caption states $v \to w$ and $v \to z_1, z_2 \to z_3, z_4 \to z_5, z_6 \to w$ are maximal disimplicial eliminations; the printed diagram visually omits an arrowhead on the segment $z_1\text{–}z_2$.)*
- **Digraph (§2, p. 104):** Finite $D = (V(D), E(D))$ with $E(D) \subseteq V(D) \times V(D)$ (loops $v \to v$ and antiparallel arcs are allowed; our hardness reduction produces simple, loop-free, oriented digraphs).
- **Diclique & disimplicial arc (§2, p. 105):** $(V, W)$ is a *diclique* if $v \to w \in E(D)$ for every $v \in V, w \in W$. An arc $v \to w \in E(D)$ is *disimplicial* when $B = N^-(w) \to N^+(v)$ is a diclique of $D$ (i.e., $x \to y \in E(D)$ for every $x \in N^-(w)$ and $y \in N^+(v)$).
- **Disimplicial elimination (§1, p. 102; §4.1, p. 108):** A sequence $S = v_1 \to w_1, \dots, v_k \to w_k$ such that $v_i \to w_i$ is disimplicial in $D \setminus \{v_1, w_1, \dots, v_{i-1}, w_{i-1}\}$ for every $1 \le i \le k$, with $V(S) = \{v_1, w_1, \dots, v_k, w_k\}$. Both endpoints are removed at each step, and perfection means $D \setminus V(S)$ has no arcs (isolated vertices are permitted; §1 p. 102 writes *"has no edges at all"* and §6 p. 116 writes *"has no arcs"*).

## Summary of Result
We resolve the open recognition question negatively (assuming $\mathrm{P} \ne \mathrm{NP}$) in [PROOF.md](PROOF.md):

> **Theorem.** Recognizing whether a given digraph $D$ is a perfect disimplicial elimination digraph (`PDED`) is **$\mathrm{NP}$-complete** — even restricted to **simple, loop-free, oriented** digraphs.

The proof gives an explicit polynomial-time reduction from `3-SAT` (after standard pure-literal preprocessing) constructing a simple, loop-free, oriented digraph $D(\phi)$ with $|V(D(\phi))| = 4n + 21m$ and $|E(D(\phi))| \le 4n + (94 + n)m$. Completeness uses a 4-phase elimination scheme; soundness uses local guard and pigeonhole sink invariants (Lemmas 1–2), a 4-case assignment extraction at the first step $s(i)$ deleting any vertex of $\{t_i, f_i, d_i\}$, and a direct non-inductive 11-arc lock proof at the first step $t(j)$ touching clause $j$.

## Prior-Work & Deduplication Snapshot (`oa_cr=0`)
- **Citations:** OpenAlex `cited_by_count=0` (`W1854104494`), Crossref `0`, OpenCitations v2 `[]` (age ~11 years).
- **arXiv API (`tools/arxiv_fetch.py`):** Queries `all:disimplicial` and `au:Soulignac AND (all:disimplicial OR all:elimination)` return only `1403.1628v1`.
- **Theses & web search (2015–2026):** Francisco J. Soulignac's PhD thesis (UBA, 2010, *On proper and Helly circular-arc graphs*) and Martiniano Eguía's Licentiate thesis (UBA, 2013, *Grafos biclique irreducibles*, advised by Soulignac) both predate the 2015 paper. No 2015–2026 paper settling recognition of `PDED` surfaced.
- **Local dedup (`targets/*/TARGET.md`, `RESULTS.md`):** `0` hits for `dmtcs.2131`, `disimplicial`, `1403.1628`. Strictly **distinct** from `targets/eguia-dmtcs626-dom-arboricity-bound/` (*DMTCS* **15**(1):55–74, 2013, hereditary biclique-Helly graphs / domination digraph arboricity bound) and `targets/gst-1210.7269-star-chordal/` (Soulignac, star/biclique coloring).
- **Independent Gate 2 novelty check:** Pending (`notes/` intentionally left clean for Gate 2).

## Verification
- Standalone pure-integer script: [verify.py](verify.py) (`548` lines, `5593` AST nodes, SHA-256 `d9fce94d0bfc74fe1288bdff4a04925ebf283cda35335d61516d554cf7498935`, `sha8=d9fce94d`, runtime `9.96–10.92`s, stdlib `ast`/`signal`/`sys` only, zero `ImportFrom`/floats/division/pow/`random`, `PYTHONHASHSEED=1,2` deterministic `RC=[0,0]`, `DET=True`).
- Command: `.venv/bin/python -B -W error -u targets/eguia-soulignac-dmtcs2015-disimplicial-elim/verify.py`
- **Promotion receipt (`2027-01-02T00:30:43Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 9; blind Pass-1 `audit-1` `PASS` [0 blockers, 3 non-blocking nits], Gate 3 `watch-1` `G3_PASS` `2027-01-02T00:29:30Z`, `verify.py` `d9fce94d`).
