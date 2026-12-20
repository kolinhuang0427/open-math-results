# Independent Check Report — `check-1`

- **Target:** `targets/belkhir-0710.2419-games-mucalc-strict/`
- **Primary Source:** Walid Belkhir and Luigi Santocanale, *"The Variable Hierarchy for the Games $\mu$-Calculus"*, `arXiv:0710.2419v2` (23 pp.; *APAL* **161**(5):690–707, Feb 2010, `doi:10.1016/j.apal.2009.07.015`). Unpacked `tools/.arxiv_cache/eprint/0710.2419.src` and checked theorem/page numbering directly in `tools/.arxiv_cache/pdf/0710.2419.pdf` via PDFKit.
- **Checker:** `check-1` (independent of author `scout-2` and Gate 2 watcher `watch-3`).
- **VERDICT:** **PASS** (verbatim primary-source & PDF-numbering match, strict `CHARTER.md` L15 full settlement, airtight proof audit, clean-room exact check PASS incl. full `G_3` `ET(H, 2)` BFS, author `verify.py` exit `0` 5/5 `PASS` zero-float/zero-`/`; 3 minor non-blocking nits noted).

## 1. Primary-Source Statement Match, PDF Numbering & `CHARTER.md` L15

Verified verbatim against unpacked `.tex` files and compiled 23-page `0710.2419.pdf`:
- **Open question** (`introduction.tex` L242–264, p. 3): matches `TARGET.md` L24 verbatim ($\mathcal{L}_{n-1} \varsubsetneq \mathcal{L}_n$).
- **Hierarchy level eq. (1)** (`introduction.tex` L177–180, p. 3): matches `TARGET.md` L28 verbatim ($n \ge 0$).
- **PDF numbering confirmed verbatim:**
  - `parity-games.tex`: Definition 2.1, Definition 2.2, Theorem 2.3 (p. 7).
  - `entanglement.tex`: Definition 3.1, Proposition 3.2 (p. 9).
  - `weaksimul2.tex`: Definitions 3.3–3.4, Lemma 3.5, Lemma 3.6 (p. 10), Theorem 3.8 (p. 11).
  - `hierarchyth.tex`: Definition 4.1, Lemma 4.2 (p. 13), Proposition 4.3 (p. 14).
  - `ourgames.tex`: Proposition 5.1, Theorem 5.2 (p. 17; `k \in [n]` typo for `k \in [6]` at L71 confirmed).
  - `appendix.tex`: Lemma 6.3 (p. 20), Lemma 6.5 (p. 20), Lemmas 6.8–6.10 (p. 22), Proposition 6.11 (p. 23; `v_{i'',j''',k''}` at L311 and `Pos_E^{G_n}` at L433 typos confirmed).
- **`CHARTER.md` L15:** **PASS.** Full consecutive strictness $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ proved for all $n \ge 1$, with self-contained proofs of $\mathrm{Ent}(G_n) = n$ and `StrongSynch(G_n)`.

## 2. Independent Proof Audit (`PROOF.md`)

- **Preliminaries & (F1)/(F2):** $G_n$ has girth $6 \ge 4$ (subdivided complete digraph with self-loops on $n$ hubs, plus degree-1 draw leaves). Lemma 3.5 and eq. `(2)` give (F1) ($f(h) \in \{g, g'\}$ for $h \in \varsigma(g, g', h_0)$) and (F2) ($v_i R h \implies f(h) = v_i$, since $(v_i, v_{i,0,1})$ and $(v_i, w_{i,0,0})$ are distinct outgoing edges of $v_i$).
- **Theorem 1 ($\mathrm{ET}(H, n-1)$ win for Thief):**
  - Regions $L_i = S_i \cup Q_{i,i}$ and $B_{i,j} = Q_{i,j} \cup L_j$ ($j \neq i$) are pairwise disjoint for each fixed $i$ (preimages of disjoint subsets of $V_{G_n}$ under partial function $f$).
  - Macro-paths $\tau_{i,j}(h)$ have length $\ge 6$, end at $h' \in S_j \subseteq L_j$, and stay in $L_i$ ($i = j$) or $L_i \cup B_{i,j}$ ($i \neq j$).
  - Case $n = 1$: repeats $\tau_{0,0}$ with $C = \emptyset$.
  - Case $n \ge 2$: Initialization, Case 1 (Mode A, $m \ge 1$), Case 2 (Mode A, $m = 0$, handles self-loops $y_1 = h_j$), and Case 3 (Mode B, pigeonhole gives $|C \setminus L_j| \le n - 2$ so some $B_{j,\ell}$ is cop-free; $\delta = \mathrm{simp}(\gamma \cdot \tau_{j,\ell}(h_j))$ has $s \ge 1$ since $L_j \cap L_\ell = \emptyset$, avoids $C$ on $\{w_1, \dots, w_s\}$ even if $\tau_{j,\ell}$ revisits $u$, and yields Mode A or Mode B for $\ell$ even if $w_1 \in L_\ell \cap C'$).
- **Lemma 2 ($\mathrm{Ent}(G_n) = n$):** Hub-blocking uses $\le n$ cops and ends in $\le 6n + 5$ Thief moves; identity $\star$-weak simulation + Theorem 1 gives $\mathrm{Ent}(G_n) \ge n$.
- **Lemma 3 (`StrongSynch(G_n)`):** Reachability, bipartiteness, girth $6 > 4$, Claims A/B/C, and `StrongSynch` (1)–(2) all check out.
- **Corollary 4 ($\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$):** Sound for all $n \ge 1$ (see minor nit 1 below regarding $\tilde H \sim H$ when $p_\star^H \in Pos_E^H$).

## 3. Clean-Room Exact-Arithmetic Check (Before Reading `verify.py`)

Wrote and ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_belkhir.py` (zero floats, zero `/`):
- **CHECK 1:** Structure, bipartiteness, girth $= 6$, reachability, disjoint $L_i, B_{i,j}$ for $n = 1, 2, 3, 4$: **PASS**.
- **CHECK 2:** Independent exact Büchi solver for $\langle G_n, G_n \rangle$ verifying Claims A/B/C and `StrongSynch` (1)+(2) on $G_1$ (144 pairs) and $G_2$ (1,936 pairs): **PASS**.
- **CHECK 3:** Exact entanglement attractor solver confirming $\mathrm{Ent}(G_1) = 1$: **PASS**.
- **CHECK 4:** Exhaustive $\mathrm{ET}(H, n-1)$ Mode A/B Thief-strategy BFS against all generalized Cops replies (`G1_id:5`, `G2_id:306`, `G2_adv:414`, full 96-vertex `G3_id:20196`, full `G3_adv:34270`, adversarial sims with self-loops, hub-revisit bounce, split hub, and dummy vertex): **PASS**. Exit `0`, `CLEAN-ROOM BELKHIR CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

Read all 1,045 lines of `targets/belkhir-0710.2419-games-mucalc-strict/verify.py` after clean-room PASS:
- AST check enforces zero floats and zero `/` division; zero shortcuts or tautologies.
- Executed `.venv/bin/python -B -W error -u targets/belkhir-0710.2419-games-mucalc-strict/verify.py`: exit `0`, output:
  - `PASS [1/5] Structure of G_1..G_4 (bipartite, girth=6, reachable, region partition)`
  - `PASS [2/5] Exact <G_n, G_n> Buchi solver confirms StrongSynch(1)+(2) and Claims A/B/C for G_1 (144 pairs), G_2 (1936 pairs)`
  - `PASS [3/5] Exact Ent(G_1)=1 (full), Ent(core G_n)=n (n=1,2,3), and hub-blocking upper bound (n=1..4)`
  - `PASS [4/5] Exhaustive ET(H, n-1) Thief-strategy BFS on 16 full *-weak sims of G_1, G_2 (2119 Thief states, 0 dead ends)`
  - `PASS [5/5] Full G_3 *-weak-sim axioms (4 modes) + core ET(H, 2) BFS on 9 adversarial sims (13868 states, 0 dead ends; 8 also confirmed Ent>=3 by exact solver)`
  - `PASS`

## 5. Minor Non-Blocking Nits Noted

1. `PROOF.md` L150: in the game $\langle H, \tilde H \rangle$ of `parity-games.tex` L204–221, when $p_\star^H \in Pos_E^H$, Opponents could legally move left on $H$ (not solely right to $(p_\star^H, p_\star^H)$); however, adding a unary $Pos_A$-root $\tilde p_\star^H \to p_\star^H$ preserves semantics identically in every complete lattice, so **Theorem 2.3** (p. 7) directly establishes $\tilde H \sim H$ unconditionally (and `0710.2419v2` uses the same reduction at `hierarchyth.tex` L123–125).
2. `verify.py` L826 comment says `# 1. Identity simulations G_1, G_2, G_3` while L827 loops `for n in [1, 2]:` (`G_3` is verified in `[5/5]`).
3. Note `TARGET.md` L55 discloses unread `10.1016/j.apal.2009.07.015` VoR, `Santocanale08` HDR, `Lenzi 2010`, and `Clairambault 2013` for Gate 2/3.
