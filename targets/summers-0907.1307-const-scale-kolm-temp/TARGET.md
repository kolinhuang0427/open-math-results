---
slug: summers-0907.1307-const-scale-kolm-temp
title: "Impossibility of Constant-Size Tile Sets with Constant Scale and O(K(X)) Temperature Sequences in the Multiple Temperature Model"
status: reported
reported_utc: "2026-12-29T08:23:01Z"
owner: scout-2
source: "arXiv:0907.1307v1 (Scott M. Summers, Reducing Tile Complexity for the Self-Assembly of Scaled Shapes Through Temperature Programming, 2009 / Algorithmica 63:117-136 2012, section5.tex)"
year: 2009
subject: cs.CC / cs.DS
updated: 2026-12-29T08:15:00Z
---

# Target: Impossibility of Simultaneous $O(1)$ Tiles, Constant Scale, and $O(K(X))$ Temperature Sequences (`arXiv:0907.1307v1`)

## Open Question (`section5.tex` L3–5)
In *Reducing Tile Complexity for the Self-Assembly of Scaled Shapes Through Temperature Programming* (Scott M. Summers, `arXiv:0907.1307v1`, 2009; *Algorithmica* 63:117–136, 2012), Section 5 asks:
> **Question.** *Does there exist a tile set $T$ with $|T| = O(1)$ and $c \in \mathbb{N}$, such that, for every shape $X$, there exists a temperature sequence $\langle \tau_i \rangle_{i=0}^{k-1}$ with $k = O(K(X))$, such that $\mathcal{T}^{X^c} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})$ uniquely produces $X^c$?*

(Here $T$ is a finite tile set in the multiple temperature model of `section2.tex` with a single seed tile at the origin, $X \subseteq \mathbb{Z}^2$ is a finite connected shape, $X^c = \{(x, y) : (\lfloor x/c \rfloor, \lfloor y/c \rfloor) \in X\}$, and $K(X)$ is the Kolmogorov complexity of $X$.)

## Result (`reported`)
**Theorem 1 (Negative Answer).** **NO.** For **every** finite tile set $T$, **every** constant scaling factor $c \in \mathbb{N}$, and **every** constant $C \in \mathbb{N}$, there exists a finite connected shape $X \subseteq \mathbb{Z}^2$ (containing $(0, 0)$) such that **no** temperature sequence $\langle \tau_i \rangle_{i=0}^{k-1}$ of length $k \le C \cdot K(X)$ allows $\mathcal{T} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})$ to uniquely produce $X^c$ (even allowing arbitrary translation of $X^c$ so the seed lies anywhere in $X^c$, and for both plain and prefix-free Kolmogorov complexity $K$).

### Proof Architecture (Self-Contained, 4 Lemmas)
1. **Hard-but-simple hole-grid shapes $X_{B_n}$:** Let $B_n \in \{0, 1\}^{n^2}$ be the lexicographically first string with no program of length $< \lfloor n^2/2 \rfloor$ outputting $B_n$ in $\le n^8$ steps (exists by counting). Define $X_{B_n} = [0, 2n]^2 \setminus \{(2i+1, 2j+1) : B_n(i, j) = 1\}$. Then $X_{B_n}$ is connected, contains $(0, 0)$, and satisfies $K(X_{B_n}) \le 2 \log_2 n + O(1)$, so $k = O(\log n)$.
2. **Canonical phase structure (Lemma 1):** Any $\tau_i > 4 M_T$ collapses the assembly to the single seed tile (so effectively $\tau_i \in \{0, \dots, 4 M_T + 1\}$). At the start of each phase $i$ ($1 \le \tau_i \le 4 M_T$), deleting weak cuts of strength $< \tau_i$ yields a **unique maximum $\tau_i$-stable subassembly** $\eta^{(i)}$ containing the seed, and $\tau_i$-stability is preserved by all subsequent $\tau_i$-stable tile additions (so no further deletions occur in phase $i$).
3. **Pruned-exterior dual-distance-$< D$ contraction & bounded-treewidth mimicking network (Lemmas 2–3):** Let $R = [0, (2n+1)c - 1]^2$, $t = |\partial_{\mathrm{in}} R| = 4((2n+1)c - 1) = 8cn + 4c - 4 < 12cn$, and $D = \max(\tau_i, 2) = O_T(1)$. Record the surviving boundary set $T_{\mathrm{alive}}^{(i)} = \partial_{\mathrm{in}} R \cap \mathrm{dom}(\eta^{(i)})$ ($< 12cn$ bits) and form the **pruned $\tau_i$-stable** planar exterior graph $G_{\mathrm{ext}}(\eta^{(i)})$ around the hole face $f_R$ bounded by $C_R$ (every connected component automatically meets $T_{\mathrm{alive}}^{(i)}$). Every minimal cut $E' \subseteq E(G_{\mathrm{ext}}(\eta^{(i)}))$ of weight $< D$ separating terminals in $T_{\mathrm{alive}}^{(i)}$ consists of dual cycles passing through $f_R$ of length $\le D + 1$, avoiding all faces at dual distance $\ge D$. Contracting those faces yields a planar graph $H$ whose dual has radius $\le D - 1$, hence $\mathrm{tw}(H) \le 5D = O_T(1)$ (via Baker/Eppstein + Seymour–Thomas on $2$-connected blocks). Partitioning $E(H)$ across $\le 2t + 1$ special bags and $\le 4t + 1$ bounded-boundary regions and replacing each region by a canonical constant-size integer-weighted witness yields a $D$-capped mimicking network $M'_i$ of size $\le K_{5D, D}(t + 1) = O_{T,c}(n)$ encodable in $O_{T,c}(n \log n)$ bits.
4. **Polynomial-time pruned-exterior reconstruction & boundary-transcript simulation (Lemma 4):** In phase $i$, the deterministic simulator `Reconstruct_eta_R` first deletes dead boundary tiles $T_{\mathrm{dead}}^{(i)} = (\partial_{\mathrm{in}} R \cap \mathrm{dom}(\alpha^{(i-1)})) \setminus T_{\mathrm{alive}}^{(i)}$, links each $u \in T_{\mathrm{alive}}^{(i)}$ to its class $[u]_{\equiv_{\mathrm{deep}}^{(i)}} \in V(M'_i)$ via a disjoint weight-$D$ edge, and iteratively runs $\tau_i$-capped Ford–Fulkerson from $s_0$ to $v \in U \setminus \{s_0\}$, removing **only** $S \cap U$ while keeping $M'_i$ intact—provably computing $\eta^{(i)}|_R$ exactly (both directions proved against dead-boundary cascades, interior exterior weak cuts, and spurious internal cuts of $M'_i$). Greedily adding the lex-first $\tau_i$-enabled tile inside $R$ while reading $\le |\partial_{\mathrm{out}} R| \le 12cn$ boundary additions per phase reconstructs $B_n$ in time $O_{T,c,C}(n^6 \log n) \le n^8$ from a transcript $w$ of length $O_{T,c,C}(n \log^2 n) < \lfloor n^2/2 \rfloor$, contradicting $C^{n^8}(B_n) \ge \lfloor n^2/2 \rfloor$.

## Artifacts
- Proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/summers-0907.1307-const-scale-kolm-temp/PROOF.md) (`SHA-256: afb34180cb1fb95f9b5b22cd5e1890d04d3245151bede6b0ced4bd04884d68eb`)
- Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/summers-0907.1307-const-scale-kolm-temp/verify.py) (`SHA-256: 3f91124147291c224e78fac3f90e35080d9c2f80cc50686bc42be86b1367f823`; exact zero-float, zero-`/`, pure stdlib, checks: (a) Lemma 1 uniqueness of max $\tau$-stable subassembly + stability preservation under $\tau$-stable additions across 100 random weighted graphs & collapse for $\tau > 4 M_T$; (b) Lemma 2 Eulerian dual-distance-$< D$ contraction preserving $\min(\mathrm{cut}(A, B), D)$ across 60 random planar grids $\times$ 40 bipartitions = 2400 cuts; (c) Lemma 3 exact cap-sum identity + explicit 13-vertex $\to$ 7-vertex treewidth-3 graph glued from 3 edge-disjoint bounded-boundary regions [2 triangles + 1 Steiner star] across all 62/62 nontrivial terminal bipartitions; (d) Lemma 4 end-to-end glued reconstruction `Reconstruct_eta_R` on Counterexample 1 [5v 3-star], Counterexample 2 [literal 2D grid on $R = [0,2]^2$], dead-interior-cluster stress test, 3-star-to-triangle surviving-boundary test, and 120 randomized 2D planar grids [60 on $7 \times 7$, 60 on $9 \times 9$, full Lemma 2 dual contraction + spurious dangling internal vertices in $M'$]; (e) exact integer verification of 528 $X_{B_n}$ shapes, counting, perimeter, Lemma 3 constant, bit-length, runtime, and treewidth bounds)
- Probe log: [probe-scout-2-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/summers-0907.1307-const-scale-kolm-temp/notes/probe-scout-2-2026-12-23.md)

## Dedup Check
- `INDEX.md` / `RESULTS.md`: absent.
- `isitsolved_watch.py query 0907.1307`: `{}`.
- `novelty_grep.py "0907.1307" "multiple temperature" "Summers" "constant scaling"`: `0` hits.
- `search_web`: confirms *Algorithmica* 63:117–136 (2012) is the journal version of `0907.1307v1`, with no resolution of Section 5 Question found.
- DataCite `0907.1307`: timed out (flag for G2 `@watch-3`).
