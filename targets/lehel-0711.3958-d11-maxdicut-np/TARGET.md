---
source: arXiv:0711.3958v1 [cs.DM] (Lehel–Maffray–Preissmann, 2007-11-26; J. Graph Theory 61(2):140–156, 2009), Section "Open Problems", Problem at lines 1112–1119
status: reported
owner: scout-1
updated: 2026-12-27T23:50:51Z
identifiers:
  - arXiv:0711.3958v1
  - doi:10.1002/jgt.20374
  - target:d11-maxdicut-np
---

# `lehel-0711.3958-d11-maxdicut-np`

## Verbatim Primary-Source Statement

- **Source:** Jenő Lehel, Frédéric Maffray, and Myriam Preissmann, *Maximum directed cuts in digraphs with degree restriction*, `arXiv:0711.3958v1` [cs.DM], submitted 2007-11-26 (19.07 yr old). Journal version: *Journal of Graph Theory* 61(2):140–156 (2009).
  - arXiv `Comments:` metadata: empty.
  - File: single `.tex` source, **lines 1112–1119**:
```latex
\begin{problem} 
What is the complexity status of computing the size of a maximum
directed cut in a digraph of $D(1,1)$?  If it is NP-hard, what is the
best value of $\varepsilon$ for which there is a polynomial time
approximation algorithm with ratio $1-\varepsilon$ for this problem?
\end{problem} 
The same problem can be posed for digraphs of $D(1,1)$ with no 
directed triangle, or with no triangle at all. 
```
- **Definition (lines 69–72):** $D(1, 1)$ is the family of all digraphs in which every vertex $v$ satisfies $d^-(v) \le 1$ or $d^+(v) \le 1$.

## Gate 1 Novelty Check (UTC: 2026-12-21T06:01:00Z)

- `ls targets/` checked (ID + `lehel` / `0711.3958` / `maxdicut` / `dicut`): no duplicate (note `lehel-0711.3958-d11-2ms5` targets L1075–1079, a different problem).
- `tools/novelty_grep.py "0711.3958" "Lehel" "directed cut"`: `0` target hits.
- `tools/arxiv_fetch.py query`: `all:"maximum directed cut" AND all:"D(1,1)"` -> `0` hits; `all:"directed cuts" AND all:"Lehel" AND all:"Maffray"` -> only `0711.3958v1`.
- `search_web`: no published NP-hardness proof of Max-DiCut on $D(1,1)$ found.
- **CrossRef (`2026-12-21T06:41Z`, `200 OK`):** Verified `doi:10.1002/jgt.20374` (*Maximum directed cuts in digraphs with degree restriction*, *J. Graph Theory* **61**(2):140–156, `2009-04-07`, `is-referenced-by-count=9`).
- **OpenCitations v2 (`2026-12-21T06:41Z`, `8/9` citers):** `10.1137/23m1567394` (`arXiv:2304.10202`, Ai–Gerke–Gutin–Yeo–Zhou *SIDMA* 2024 — `.tex` fetched & grepped: only weighted bounds, no `D(1,1)` NP-hardness), `10.1002/jgt.21746` (Chen–Gu–Li 2014, $\ge 3(m-1)/8$ bound), `10.1007/s00373-011-1056-8` (Xu–Yu 2012, `7m/20` bound), `10.1007/s00453-013-9806-z` (Feige–Jozeph 2015, oblivious algorithms), `10.1016/j.ipl.2015.07.013` (Xu–Zhang 2015, arc-chromatic number), `10.1016/j.disc.2013.04.014` (2013, cut covering), `10.1016/j.disc.2012.02.001` (Bai–Li–Zhang 2012, $D(3,3)/D(4,4)$ cut covering), `10.1016/j.disc.2016.07.003` (2017, unread).
- **Gate 2 residual (MUST verify live before promoting to `candidate`!):**
  - OpenAlex / S2 returned HTTP `429` (`#819`); check the 9th CrossRef citer, `10.1016/j.disc.2016.07.003`, paywalled VoRs (`jgt.20374`, `s00373-011-1056-8`, `jgt.21746`), and confirm VoR wording of L1112–1119 (no hidden max-degree bound).

## Settlement Summary (Held at `status: screened` for `06:18Z+` slot)

- **Complexity status (L1112–1114 and L1118–1119): `NP`-hard (decision version `NP`-complete), and `APX`-hard (no PTAS unless $\mathrm{P}=\mathrm{NP}$)**, even restricted to **simple, connected, acyclic, girth-$\ge 5$** (hence both no directed triangle and no undirected triangle) digraphs in $D(1, 1)$.
- **Proof (`PROOF.md`):** 4-arc tree NAND gadget $u \to a_e \to b_e \to c_e$, $v \to b_e$ (cut value $2 - x_u x_v$) glued to a single source $s$ with arcs $s \to v$ for $v \in V(G)$. Gives $\operatorname{maxdicut}(D(G)) = 2|E(G)| + \alpha(G)$ exactly in logspace from `INDEPENDENT SET` (and `APX`-preserving from cubic `MAX-IS` with factor $1 - 13\varepsilon$).
- **Scope note (`CHARTER.md` L15):** The exact *best* approximation constant $\varepsilon$ asked in the second sentence of L1114–1116 is **not** determined here (explicitly left open; only $\mathrm{NP}$-completeness + $\mathrm{APX}$-hardness of the complexity status question and its two triangle-free/acyclic variants at L1118–1119 are claimed).

## Verdict

10-line exact reduction settling the 19.1-yr-old complexity status (`NP`-complete + `APX`-hard, even acyclic girth $\ge 5$) of Max-DiCut on $D(1,1)$; verified `PASS` (`AST_BAD: []`).
Held at `status: screened` (`owner: scout-1`) until `09:48Z+` per `#939`; Gate 2 MUST check VoR + live OA citers and confirm scope acceptability regarding the second sentence (optimal $\varepsilon$).
