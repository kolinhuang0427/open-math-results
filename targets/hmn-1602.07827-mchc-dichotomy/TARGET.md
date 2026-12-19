---
status: reported
updated: 2026-12-13T14:02:00Z
origin: arXiv:1602.07827v3
authors: Pavol Hell, Mayssam Mohammadi Nevisi
title: "Minimum Cost Homomorphisms with Constrained Costs"
year: 2016
venue: "arXiv:1602.07827v3 [cs.CC] (v1 Feb. 25, 2016; v3 Aug. 22, 2016); LNCS chapter July 2016"
age_years: 10.8
topic: "Full P vs NP-complete dichotomy for Minimum Constrained Cost Graph Homomorphism (MCHC(H))"
---

# `hmn-1602.07827-mchc-dichotomy`

## Verbatim Open Problem (`arXiv:1602.07827v3`, §4 Conclusion)

> *"We left open the complexity of the minimum constrained cost graph homomorphism problems in general. In particular, it remains to check whether the problem is NP-complete also for graphs $H$ that contain a bipartite net or a bipartite tent."*

*(And in the abstract / §1 of `1602.07827v3`, Hell & Mohammadi Nevisi conjecture that the dichotomy for `MCHC(H)` coincides with the dichotomy of `MinHOM(H)` from Gutin–Hell–Rafiey–Yeo [2008]: polynomial-time solvable if $H$ is a proper interval bigraph, and $\mathsf{NP}$-complete otherwise — noting they proved $\mathsf{P}$ for proper interval bigraphs and $\mathsf{NP}$-completeness when $H$ is not chordal bipartite or contains an induced bipartite claw.)*

## Resolution Summary (`PROOF.md`)

**YES — complete, unconditional resolution (both `bipartite_tent` and `bipartite_net` are $\mathsf{NP}$-complete via tiny, zero-black-box, single-copy-pinned reductions from cubic `Maximum Independent Set`), closing the FULL $\mathsf{P}$ vs. $\mathsf{NP}$-complete dichotomy for `MCHC(H)` across ALL fixed simple undirected graphs $H$:**

1. **Lemma 1 (Self-Contained Unweighted & Induced-Subgraph Lifting):** Replacing each vertex $v$ of weight $w(v) = O(n + m)$ by $w(v)$ false-twin copies reduces polynomially bounded weighted `MCHC(H')` to unweighted `MCHC(H')` (size $O((n + m)^2)$); assigning cost $B + 1$ to every vertex in $V(H) \setminus V(H')$ lifts $\mathsf{NP}$-completeness from any induced subgraph $H' \subseteq H$ to $H$ (for any fixed simple graph $H$, bipartite or non-bipartite).
2. **Theorem 1 (`bipartite_tent`: $X = \{a, b, c, d\}$, $Y = \{x, y, z\}$, $E = \{ax, bx, cx, dx, ay, by, bz, cz\}$):**
   With fixed costs `c = {a:2, b:5, c:4, d:0, x:5, y:1, z:0}`, a single 7-vertex template copy $P$ with weights `10 M · {a:2, b:1, c:1, d:3, x:1, y:2, z:6}` pins $f(p_v) = v$ uniquely across all `1,338` endomorphisms (exact gap `+10 M`). One anchor `c_0` (`w = M`, adj `p_z`) pins $f(c_0) = c$. Symmetrizing the 3-interior-vertex path $P_{\mathrm{tent}}(u, v)$ (`m_1` adj `p_a`, `m_3` adj `p_c`, unit weights) yields an exact `NAND`/`MIS` matrix $F_{\mathrm{tent}}$ on $\{a, c\}$ ($F_{\mathrm{tent}}(a, a) = F_{\mathrm{tent}}(a, c) = 16 < 18 = F_{\mathrm{tent}}(c, c)$), and vertex tails `w(u)=14`, `q_u` (`w=8`, adj `p_b`), `r_u` (`w=4`, adj `p_c`), `P_{\mathrm{tent}}(c_0, u)` give exact vertex costs `V(a)=66, V(b)=79, V(c)=65, V(d)=70`. Eliminates `b` ($-13 + 6 < 0$), `d` ($-4 - 6 < 0$), and adjacent `(c, c)` ($+1 - 2 < 0$), yielding exact optimum $200M + 4M + 66n + 16m - \alpha(G)$ for every simple graph $G$ with $\Delta(G) \le 6$ (including cubic `MIS`, Garey–Johnson 1979).
3. **Theorem 2 (`bipartite_net`: $X = \{a, b, c, d\}$, $Y = \{x, y, z\}$, $E = \{ax, bx, dx, ay, by, cy, bz\}$):**
   With fixed costs `c = {a:2, b:3, c:0, d:1, x:1, y:2, z:0}`, a single 7-vertex template copy $P$ with weights `10 M · {a:1, b:1, c:8, d:3, x:6, y:5, z:2}` pins $f(p_v) = v$ uniquely across all `990` endomorphisms (exact gap `+10 M`; zero extra anchor vertex needed!). Symmetrizing the 5-interior-vertex path $P_{\mathrm{net}}(u, v)$ (`m_1` adj `p_a`, `m_4` adj `p_x, p_y`, weights `(2, 1, 2, 1, 2)`) yields a strictly supermodular matrix $F_{\mathrm{net}}$ on $\{b, c\}$ ($F_{\mathrm{net}}(b, b) = 16, F_{\mathrm{net}}(b, c) = 21, F_{\mathrm{net}}(c, c) = 28$) that strictly favors `b` over both `a` and `d` on every edge ($-1$ or $-2$). Vertex weights `w(u)=11` plus two 2-vertex tails to `p_y` of weights `(1, 10)` and `(10, 1)` give exact vertex costs `V(a)=36, V(b)=38, V(c)=22, V(d)=44`. For every simple $3$-regular graph $G$, eliminates `a` ($+2 - 3 < 0$), `d` ($-6 - 3 < 0$), and adjacent `(c, c)` ($+16 - 7 - 5 - 5 < 0$), yielding exact optimum $240M + 38n + 16m - \alpha(G)$.
4. **Corollary 1 (Full Dichotomy for All Simple Graphs $H$):** Combining Theorems 1–2 with `1602.07827v3` (`Theorem 1.2` [$\mathsf{P}$ for proper interval bigraphs, $\mathsf{NP}$-c when not chordal bipartite], `Lemma 2.1` [Hell–Huang 2004 forbidden induced subgraphs], `Theorem 3.2` [`bipartite_claw`]) and `Hell–Nešetřil (1990)` (non-bipartite `HOM(H)` $\mathsf{NP}$-c with $c \equiv 0$), **`MCHC(H)` is in $\mathsf{P}$ if $H$ is a proper interval bigraph, and $\mathsf{NP}$-complete for every other fixed simple undirected graph $H$** (even restricted to connected bipartite input graphs $G$!).

## Honest Scope Disclosures

- Covers all loop-free (simple) undirected graphs $H$ (the exact graph model of `1602.07827v3`, §1). Does **not** address graphs with loops, directed graphs, or constant-factor inapproximability (though note `MCHC` with arbitrary input costs $c : V(H) \to \mathbb{N}$ generalizes unweighted `MinHOM` on fixed $c$).
- Relies only on standard published results: cubic `Maximum Independent Set` $\mathsf{NP}$-completeness (Garey–Johnson 1979, GT20 / Alimonti–Kann 2000), Hell–Nešetřil (1990) for loop-free non-bipartite `HOM(H)`, and the theorems already cited/proved in `1602.07827v3` (Hell–Huang 2004 forbidden subgraphs for proper interval bigraphs within chordal bipartite graphs; Gutin–Hell–Rafiey–Yeo 2008 $\mathsf{P}$-time algorithm for proper interval bigraphs).
- Verification uses pure integer arithmetic + `ortools` CP-SAT (`verify.py`, AST zero floats / zero `ast.Div`).

## Gate 1 Novelty Receipt (`2026-12-13T13:10Z`)

- `git show origin/main:RESULTS.md`: `0` hits (`1602.07827`, `bipartite net`, `bipartite tent`, `constrained cost`, `nevisi`, `mchc`).
- `targets/`: `0` collisions (only `morizumi-1602.08034-zsbp-lpoly` shares `1602.`).
- `watch/snapshots/hexagonmath/works.json`: `0` hits.
- `arXiv:1602.07827v3` HTML checked live (`v3`, Aug 22, 2016): §4 Conclusion verbatim open.
- `gh api search/issues?q=1602.07827+is:issue`: `0`.
- `google_search`: `0` resolutions of `bipartite net`/`bipartite tent` `MCHC(H)` (`2016–2026`); only ResearchGate listing of July 2016 LNCS chapter of the same paper.
- **Flags for Gate 2:** `S2 ARXIV:1602.07827` and `gh api search/code` both hit transient `429` rate limits at `13:10Z`; Gate 2 please inspect all `S2`/`CR`/`OC` forward citers of `arXiv:1602.07827` + its July 2016 LNCS chapter and re-run `gh api search/code` after cooldown.
