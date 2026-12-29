# Independent Pro Audit (R2) — `maffray-1309.0435-pyramid-free-prisms-lgbs`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R2)** — **0 blocking defects** (R1 `B1` and all R1 nits `N1`–`N4` completely closed), **2 minor non-blocking nits (`R2-N1`–`R2-N2`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/maffray-1309.0435-pyramid-free-prisms-lgbs/verify.py` (exit `0`, empty stderr, `PASS`)
- **Audited Artifacts & SHA-256 Digests (R2):**
  - `targets/maffray-1309.0435-pyramid-free-prisms-lgbs/TARGET.md`: `9d1774695727fbcf876505c407f7e5537f2412de6181eb8e475a5b161d1a0eed` (`9d177469`, 37 lines, 2,902 bytes, trailing NL)
  - `targets/maffray-1309.0435-pyramid-free-prisms-lgbs/PROOF.md`: `91d4f0b30035e55c04774593d2aade910ea19f7151d0742120501d56e26b4400` (`91d4f0b3`, 150 lines, 25,605 bytes, trailing NL)
  - `targets/maffray-1309.0435-pyramid-free-prisms-lgbs/verify.py`: `0fed921b1b8dd19c7c231d997eb95afd4cc8e79c135dc69bb58e8174572676c2` (`0fed921b`, 720 lines, 25,086 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1309.0435.src` (`Reco-artemis-new.tex`): `4439b6a4a0cf98d52f08449b3702e461fe89f92e265632a5d40da8dcb0b32793` (`4439b6a4`, 33,615 bytes)
  - Prior R1 audit digest (superseded): `AUDIT.md` R1 `ffc2b390` (`FAIL` on `B1`).

---

## 1. Primary-Source Statement Fidelity & Resolution of R1 Findings

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/1309.0435.src` (`Reco-artemis-new.tex`):
- **Section 9 Conclusion table (`Reco-artemis-new.tex:L1694–1719`):** Matches `TARGET.md:L19–23` verbatim. The three `?` cells in column `Graphs with no pyramid` are `LGBS$K_4$` (`L1714`), `Odd prism` (`L1715`), and `Even prism` (`L1716`).
- **Definitions (`PROOF.md:L4–8`):** Pyramid (`L293–307`), Prism / Odd prism / Even prism (`L131–138`), and $\mathrm{LGBS}\,K_4$ (`L860–903`, `L895–903`, `L1176–1194`) match `Reco-artemis-new.tex` verbatim. Note that in pyramid-free graphs, `Prism` ($O(n^5)$) and `LGPS$K_4$` ($O(n^{20})$) are polynomial (`L1712–1713`), which is fully consistent with the proof: `G_Odd`/`G_Even` can contain mixed-parity/opposite-parity prisms and `G_LGBS` can contain non-bipartite $\mathrm{LGPS}\,K_4$ subgraphs.
- **Closure of R1 `B1` (`PROOF.md:L29–103, L138–150`, `TARGET.md:L26–32`):** **CLOSED.** All unverified Bienstock (1991/1992) triangle-free assumptions and Gate-3-verification placeholders have been removed and replaced by a **100% self-contained linear-size polynomial-time reduction directly from `3SAT`** (`Lemma 2` + `G_Odd`/`G_Even`/`G_LGBS` + explicit $m=0$ witnesses), producing a single connected pyramid-free graph of $O(n+m)$ vertices and edges.
- **Closure of R1 `N1`–`N4`:**
  - `N1`: **CLOSED.** Fixed `"four distinct basic triangles"` at `PROOF.md:L6, L113, L131` (explicitly noting that $|T_x \cap T_y| \le 1$, that $T_a, T_b, T_c, T_d$ are pairwise vertex-disjoint in $G_{\mathrm{LGBS}}$, forcing $|E(R_{xy})| \ge 1$ inside $G_{\mathrm{LGBS}}$); `has_lgbs_k4` generalized in `verify.py:L229–278` to allow length-$0$ rungs, with unit tests on the $9$-vertex shared-corner $\mathrm{LGBS}\,K_4$ graph $F_9$ (`True`) and the $6$-vertex octahedron $L(K_4)$ (`False`).
  - `N2`: **CLOSED.** `PROOF.md:L14` precisely states the $\mathrm{LGBS}\,K_4$ `NP` witness (six pairwise vertex-disjoint chordless paths $R_{xy}$ of length $\ge 0$ with $v_{xy} = v_{yx}$ for length $0$, inter-path edges restricted to the four basic triangles `Reco-artemis-new.tex:L902–903`, and the four triangle-parity equations in $R$).
  - `N3`: **CLOSED.** Exact linear $|V|, |E|$ formulas are proved for all three reductions (`PROOF.md:L141–149`) and verified both analytically and computationally.
  - `N4`: **CLOSED.** `Reco-artemis-new.tex` line ranges corrected to `L860–903` and `L1176–1194` (`PROOF.md:L6`).

---

## 2. Independent Line-by-Line Mathematical Verification (R2)

- **Definitions & NP Membership (`PROOF.md:L3–14`):** **PASS.** Every $\mathrm{LGPS}\,K_4$ has four distinct basic triangles ($|T_x| = 3$, $|T_x \cap T_y| \le 1$); every bipartite subdivision $R$ of $K_4$ is triangle-free hence proper; and the four triangle-parity equations generate the $\mathbb{F}_2$-cycle space of $K_4$ (every $4$-cycle in $K_4$ is the symmetric difference of two $3$-cycles), so all cycles of $R$ are even $\iff$ all four triangle sums are even.
- **Lemma 1 — Claw-Free / 2-Cut Pyramid-Freeness Criterion (`PROOF.md:L16–27`):** **PASS.** Airtight: $T \subseteq W$, apex $y \notin W$ (claw-free), so $Q_1, Q_2, Q_3$ from $y \in V(H)$ to $T \subseteq W$ are vertex-disjoint outside $\{y\}$ and each hits $S$, contradicting $|S| = 2$.
- **Lemma 2 — Self-Contained `3SAT` $\le_p$ Triangle-Free `Induced Odd/Even Path` (`PROOF.md:L29–103`):** **PASS.** Independently verified every vertex, edge, color class, and forcing step:
  1. *2-coloring & triangle-freeness:* Every edge of $H(\Phi) - \{o\}$ connects $\chi = 0$ to $\chi = 1$ (including all $16$ distinct edges of $G(x_i)$: top $C_6$, bottom $C_6$, and the full $K_{2,2}$ cross-block $\{t_i, t'_i\} \times \{f_i, f'_i\}$; connectors $e_i, e'_i, w'_n c_1, g_j$; positive slots $c_j - \ell_{j,p} - d_j$ plus $\ell_{j,p}\{f_i, f'_i\}$; negative slots $c_j - y_{j,p} - \ell_{j,p} - z_{j,p} - d_j$ plus $\ell_{j,p}\{t_i, t'_i\}$). Every slot has distinct fresh vertices, so repeated or complementary literals never create parallel edges. Since $N_{H-\{o\}}(u_1) = \{t_1, \alpha_1\} \not\ni u'_1$, $u_1 u'_1 \notin E(H(\Phi))$, so $o$ lies in no triangle and $H(\Phi)$ is **triangle-free** and connected. Both $s = w_n$ and $t = d_m$ are distinct vertices of color $0$, so $st \notin E(H(\Phi))$.
  2. *Exact counts:* $|V(H(\Phi))| = 12n + 2(n-1) + (5m+2r) + (m-1) + 1 = 14n + 6m + 2r - 2$ and $|E(H(\Phi))| = 16n + 4(n-1) + (12m+2r) + 1 + 2(m-1) + 2 = 20n + 14m + 2r - 3$.
  3. *Parity equivalence:* In bipartite $H(\Phi) - \{o\}$, $\chi(s) = \chi(t) = \chi(u_1) = 0$ and $\chi(u'_1) = 1$, so every $s$-$t$ path avoiding $o$ has even length while every $s$-$t$ path containing $o$ has length $\text{even} + 2 + \text{odd} \equiv 1 \pmod 2$.
  4. *$(\Rightarrow)$ Soundness:* Given a satisfying assignment $\xi \in \{0, 1\}^n$, the constructed vertex subset induces a chordless $s$-$t$ path passing through $o$ (checked all 6 edge classes: no $K_{2,2}$ chords, no clause-to-variable chords, no intra-gadget chords).
  5. *$(\Leftarrow)$ Completeness (Claim A & Claim B):* Checked without assuming which of $\{s, t\}$ each path $Q, Q'$ reaches. Deleting $o$ gives vertex-disjoint, mutually anticomplete induced paths $Q$ (from $u_1$) and $Q'$ (from $u'_1$) ending at $\{w_n, d_m\}$. Common-Neighbor Exclusion is exact; the $K_{2,2}$ edges $t_i f_i, t'_i f'_i$ (together with $t_i f'_i, t'_i f_i$) make both $f_i, f'_i$ common neighbors of $t_i, t'_i$ (and vice versa), closing the subdivision shortcut that would exist without $K_{2,2}$. Claim A induction holds cleanly for all $n \ge 1$ (including $n = 1$ and unused variables), forcing $Q$ to terminate at $w_n = s$ and $Q'$ to step across $w'_n - c_1$ toward $t = d_m$. In Claim B, every vertex of $\bigcup_{i=1}^n \{t_i, t'_i, f_i, f'_i\}$ plus $w'_n$ is either already visited before $c_1$ or excluded from $V(P)$, trapping the suffix of $Q'$ inside $H(\Phi)[U]$, where $\{\ell_{j,1}, \ell_{j,2}, \ell_{j,3}\}$ separates $c_1$ from $d_m$ for every $j = 1, \dots, m$, forcing every clause $C_j$ to be satisfied by $\xi$.
  6. *$H^+(\Phi)$ leaf flip (`L35`, `L103`):* Adding degree-$1$ vertex $s^+$ adjacent only to $s = w_n$ preserves connectivity and triangle-freeness, satisfies $s^+ t \notin E(H^+(\Phi))$, adds $+1$ to $|V|$ and $|E|$, and maps induced $s$-$t$ paths bijectively to induced $s^+$-$t$ paths with length $+1$ (flipping parity).
- **Main Reductions (`G_Odd`, `G_Even`, `G_LGBS`) & Concluding Sizes (`PROOF.md:L105–150`):** **PASS.**
  - Exact triangle counts ($2, 2, 4$), $\mathrm{LGPS}\,K_4$-freeness of `G_Odd`/`G_Even`, Lemma 1 pyramid-freeness, forced short rungs, bijection on the remaining rung through $H$, and all four root-graph triangle parities ($6, 8, |E(P)|+8, |E(P)|+8$) are airtight.
  - Exact linear sizes verified:
    - $G_{\mathrm{Odd}}(H(\Phi), s, t)$: $+6$ vertices, $+10$ edges $\implies |V| = 14n+6m+2r+4$, $|E| = 20n+14m+2r+7$.
    - $G_{\mathrm{Even}}(H^+(\Phi), s^+, t)$: $+8$ vertices, $+12$ edges on $H^+ \implies |V| = 14n+6m+2r+7$, $|E| = 20n+14m+2r+10$.
    - $G_{\mathrm{LGBS}}(H^+(\Phi), s^+, t)$: $+14$ vertices, $+21$ edges on $H^+ \implies |V| = 14n+6m+2r+13$, $|E| = 20n+14m+2r+19$.
  - $m = 0$ edge cases (`G_Odd(P_4, v_0, v_3)`, `G_Even(P_3, v_0, v_2)`, `G_LGBS(P_3, v_0, v_2)`): all three are connected, triangle-free base graphs with non-adjacent terminals and exact required path parities ($3, 2, 2$), producing connected pyramid-free YES-instances (and $\mathrm{LGPS}\,K_4$-free for the first two).

---

## 3. Non-Blocking Nits (R2)

- **`R2-N1` (`PROOF.md:L38`, non-normative parenthetical remark):** Cites `arXiv:1309.0435`, `"Theorem 11, L1422–1585"`. In `Reco-artemis-new.tex`, `\newtheorem{theorem}{Theorem}[section]` (`L11`) numbers theorems by section, so `\label{thm:pinpc}` (`L1422`, Section 8 `NP-complete problems`) compiles as **Theorem 8.1** (it is the 11th theorem/lemma overall only if counted flat across sections). Purely cosmetic; Lemma 2 is 100% self-contained from `3SAT`.
- **`R2-N2` (`verify.py:L141–143`, general-graph helper `exists_disjoint_anticomplete_paths`):** When `v in adj[u]`, `L141–143` attempts the length-$1$ rung `parities + [1]` and, if `solve(...)` returns `False`, falls through to the DFS (`L144–169`) instead of returning `False` immediately (unlike `has_pyramid` at `L192–195`, which properly returns `False`). On a general graph where `u` and `v` are adjacent *and* also joined by a longer path avoiding `bad_int` (tested explicitly on `G_bug2`: triangles $A, B$ with rungs $a_2-x_2-b_2$, $a_3-x_3-b_3$, edge $a_1 b_1$, plus $a_1-y_1-y_2-y_3-b_1$), `verify.has_prism(G_bug2, "even")` returns `True` despite the chord $a_1 b_1$. **Zero impact on `verify.py` correctness:** on every graph tested by `verify.py` (`G_Odd`, `G_Even`, `G_LGBS`, `F9`, `LK4`, and $m=0$ witnesses), whenever `v in adj[u]` for an endpoint pair `(u, v)`, every neighbor of `u` already lies in `all_ends <= bad_int`, so the fallback DFS loop executes zero iterations. Verified directly by patching `L141–143` to `return solve(...)` and re-running the full `verify.py` suite (`G_bug2=False` and identical full `PASS`).

---

## 4. Computational & Clean-Room Verification (R2)

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/maffray-1309.0435-pyramid-free-prisms-lgbs/verify.py`
   - Result: exit `0`, empty stderr, `PASS: part1_gadgets=35(stats={'odd': 7, 'even': 17, 'both': 8, 'none': 3}), part2_lgbs_unit_m0=True, part3_lemma2_3sat=60(sat=53,unsat=7), part4_e2e_3sat_gadgets=5, lemma1=True, pyramid_free=True, odd_even_lgbs_exact=True, ast_clean=True` (duration ~46s).
   - External AST & file check: `nodes=6364`, stdlib-only imports `['ast', 'itertools', 'random']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=1` (exact even-degree sum `// 2`), `ast.Pow=0`, `ast.Mod=9`, `asserts=62`, all 3 files have trailing LF (`\n`).
2. **Independent clean-room verification (exit `0`):**
   - Re-implemented `build_H_clean` directly from `PROOF.md`'s text (no code shared with `verify.py`), enforcing zero parallel edges, proper 2-coloring of $H - \{o\}$, exact $|V|, |E|$, triangle-freeness, and unconstrained exhaustive induced-path DFS verifying `SAT == odd_path` and `odd <-> visits o` across 11 targeted edge cases including **unused variables** ($n=2, 3$ with $x_1$, $x_2$, or $x_1, x_3$ omitted from all clauses), all-negative clauses, complementary/repeated literals, and 1-var/2-var UNSAT cores (`11/11 PASS`).
   - Independently verified the $m = 0$ gadgets (`G_Odd(P_4)`, `G_Even(P_3)`, `G_LGBS(P_3)`) for triangle counts and Lemma 1 conditions (`CLEAN_GADGETS_M0: PASS`).
   - Patched `exists_disjoint_anticomplete_paths` (`L141–143` returning immediately on `v in adj[u]`), confirmed `G_bug2` is rejected (`False`), and re-ran the full `verify.py` `main()` suite with identical `PASS` (`PATCHED_VERIFY_ALL_PASS`).

---

## 5. Gate 3 Caveats

- Disjoint Gate 3 should double-check post-2005 / post-2013 induced-subgraph, Truemper-configuration, prism-detection, and pyramid-free graph literature (e.g., Chudnovsky, Trotignon, Maffray, Vušković, Spirkl, Scott, Seymour, Abrishami, Cook, Hajebi, Lévêque, Penev, Chudnovsky–Lo–Maffray–Trotignon–Vušković, and papers citing `doi:10.1137/S0895480104442522` / `arXiv:1309.0435` / `arXiv:1309.0971` up to Dec 2026) for any published resolution of `Odd prism`, `Even prism`, or `LGBS K_4` detection in pyramid-free graphs (including whether any paper already gave a direct `3SAT` reduction to triangle-free `Induced Odd/Even Path(H, s, t)`).
