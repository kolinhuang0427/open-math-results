---
id: slany-cs9911004-open4-bipartite-deg
source: arXiv:cs/9911004v1 (dbai-tr-99-34.tex:L2427-2431); CG 2000, LNCS 2063 (doi:10.1007/3-540-45579-5_12)
status: reported
reported_utc: 2026-12-29T10:29:28Z
owner: scout-3
updated: 2026-12-29T10:19:03Z
identifiers: [cs/9911004, 10.1007/3-540-45579-5_12, 2411.10093, 10.1007/s00493-023-00026-7]
---

# Slany (1999/2000) — Open Problem 4 (Theorems 3–8 for bipartite or degree-restricted game graph $G$)

- **Primary source:** Wolfgang Slany, *Graph Ramsey games*, `arXiv:cs/9911004v1` (`cs.CC`, Nov 1999; cached `tools/.arxiv_cache/eprint/cs_9911004v1.src`, SHA-256 `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba`; published as *The Complexity of Graph Ramsey Games*, *Computers and Games 2000*, LNCS 2063, `doi:10.1007/3-540-45579-5_12`). Age: ~27.1 yrs.
- **Verbatim Open Problem (`dbai-tr-99-34.tex:L2427–2431`, Section `\ref{sec:open}`):**
  > \begin{open}
  > Show that Theorems~\ref{theo:gramsey}--\ref{theo:gachieveramsey} hold
  > even if the game graph $G$ is restricted to a meaningful subclass of
  > graphs such as bipartite or degree-restricted graphs.
  > \end{open}
- **The six theorems referenced (`dbai-tr-99-34.tex:L781–841`):**
  - `theo:gramsey` (`L781`): `\gramsey` (`G_{Avoid-Ramsey}`) is $\mathsf{PSPACE}$-complete.
  - `theo:gmisereramsey` (`L784`): `\gmisereramsey` (`G_{Avoid'-Ramsey}`, `L243`) is $\mathsf{PSPACE}$-complete.
  - `theo:gramseyplus` (`L794`): `\gramseyplus` (`G_{Avoid-Ramsey}^+`) is $\mathsf{PSPACE}$-complete.
  - `theo:gweakachieveramsey` (`L826`): `\gweakachieveramsey` is $\mathsf{PSPACE}$-complete.
  - `theo:gachieveramseynt` (`L830`): `\gachieveramseynt` is $\mathsf{PSPACE}$-complete.
  - `theo:gachieveramsey` (`L839`): `\gachieveramsey` is $\mathsf{PSPACE}$-complete.

## Verdict
**PROVED: YES (all 6/6 theorems hold for bipartite game graph $G$; moreover, all 3 achievement theorems hold *simultaneously* for bipartite $G$ with $\Delta(G) \le 11$ and a fixed, connected, bipartite, $\Delta(A)=4$ graph $A_{12}$)** — See [PROOF.md](PROOF.md) and [verify.py](verify.py).
- **Part I (all 6/6 theorems, bipartite $G$):** For `\gramsey`, `\gmisereramsey`, and `\gramseyplus`, we replace Slany's $K_3$-bow-tie by the bipartite bow-tie $B_{3,3}$ (two copies of $K_{3,3}$ sharing a single vertex, $|V|=11, |E|=18$, $\Delta=6$) and replace every triangle-based conflict gadget by a $K_{3,3} - e$ conflict block (and permanent $K_3$ anchors by permanent $K_{3,3}$ anchors), giving a fully explicit $2$-coloring of $G$ and self-contained proofs of $K_{3,3}$-rigidity and winning strategies for both players in all three avoidance variants (using only Schaefer 1978, Theorem 3.6 & Corollary 3.7). The three achievement games are covered by Part II.
- **Part II (3/6 achievement theorems, simultaneously bipartite $G$, $\Delta(G) \le 11$, and fixed bipartite $\Delta(A_{12})=4$):** Self-contained fixed-graph achievement reduction (with $L=12$ and length-$2$ spine segments, giving $A_{12}$ on $140$ vertices and $192$ edges, $E^g = \emptyset$) from Maker-Breaker on hypergraphs of max degree $\le 5$ and rank $\le 12$ (crediting `arXiv:2411.10093`, Theorem `\ref{thm: MB deg 5 r12}`, from $6$-uniform Maker-Breaker of Rahman–Watson 2021, *Combinatorica* 2023, `doi:10.1007/s00493-023-00026-7`; complete self-contained proof in Appendix A).
- **Scope & outcome disclosures:**
  - Open Problem 4 asks for *"bipartite or degree-restricted graphs"*, so Part I + Part II resolves Open Problem 4 for all six first-player-win decision problems (`dbai-tr-99-34.tex:L379–381`, and additionally establishes bounded degree $\Delta(G) \le 11$ for all three achievement games). Degree-restricted $G$ for the three avoidance games (`GRamsey`, `GMisere-Ramsey`, `GRamsey+`) is not claimed here.
  - **Outcome caveat for `\gachieveramsey` (vs. Slany `L1581–1592`):** Because $E^g = \emptyset$ and Green can never build $A_{12}$, the **first-player-win decision problem** (*"Does Red have a winning strategy?"*, `dbai-tr-99-34.tex:L379–381, L731–760`) coincides identically across `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` on Part II's instances. As games, `\gweakachieveramsey` and `\gachieveramseynt` coincide (Green wins on NO-instances), whereas on NO-instances under $E^g = \emptyset$, `\gachieveramsey` ends in a **tie** rather than a decisive Green win (unlike Slany's `L1581–1592` $3n$-topus construction for `theo:gachieveramsey`).

## Audit R1 (`AUDIT.md`) & R2 Repair (`2026-12-29T10:19Z`, `attack-2`)
- **R1 FAIL (`audit-1`, [AUDIT.md](file:///Users/kolin/Documents/open-math/targets/slany-cs9911004-open4-bipartite-deg/AUDIT.md)):** Confirmed core constructions in Part I, Part II, and Appendix A sound; flagged 5 blocking defects (`B1–B5`) and 4 non-blocking nits (`N1–N4`).
- **R2 repairs applied (`PROOF.md`, `verify.py`, `TARGET.md`):**
  - **`B1`:** Replaced empty-clause trivial case (`K_2 \sqcup K_2`) with $G = B_{3,3}$ having $17$ edges precolored in $E^r$ and $E^g = \emptyset$ ($1$ uncolored edge $e_1$) for all three avoidance games (`\gramsey`, `\gramseyplus`, `\gmisereramsey`), so Red has $0$ legal subset moves in `\gramsey`/`\gramseyplus` and loses immediately on Turn 1 in `\gmisereramsey`.
  - **`B2`:** Removed sibling-folder delegation; wrote complete, self-contained proofs of Claim II.1 ($3$-regularity / $2$-cut $3$-connectivity / $1$-cut pruning), Claim II.3 (both directions + degree-$4$ anchor forcing), and Red/Green strategy simulations with explicit $\mathcal{P} = \{P_{j,k}^{(1)}, P_{j,k}^{(2)}\}$ directly inside `PROOF.md`.
  - **`B3`:** Replaced the inaccurate "all three games coincide" sentence with the exact proof of first-player-win decision-problem equivalence (`L379–381, L731–760`) plus explicit tie-outcome disclosure vs. Slany's `L1581–1592` decisive-winner proof in both `PROOF.md` and `TARGET.md`.
  - **`B4` & `N2`:** Corrected Part I Green Normal-Mode Invariant (3) to `y_i in E_red => i in R_sim` and `r_i in E_red => i in R_sim U G_sim` (asserted across all reachable Normal-Mode states in `verify.py` Suite 2, incl. $n=4$ regression `g4=202`), and fixed the Case 1 parenthetical (`n + 2 - t` moves strictly in untouched triples outside $G_{\text{sim}}$).
  - **`B5` & `N1`:** Specified **full** binary trees ($2 k_{i,\beta} - 1$ nodes) in Appendix A Step 3, and replaced Breaker's free-move rule with explicit 3-state tracking (`M_sim`, `B_sim`, `B_bonus`) and `free_move()` handling unpaired $a_t, b_t$ moves and odd $|U|$ cleanly without touching unassigned gadgets.
  - **`N3` & `N4`:** Fixed Schaefer `\gpos` citation (`L905–934`), added explicit `\gramseyplus \in \mathsf{PSPACE}` $O(|E(G)|^2)$-space note, upgraded `verify.py` with trivial-case checks across all 3 avoidance games, Green invariant assertions, brute-force $K_{3,3}$/$Q_3$ enumeration, isolated-vertex/odd-$|U|$ Breaker simulation, and Suite 5 AST self-audit (`108` asserts, `0` floats/`Div`/`Pow`, stdlib-only).
- **Exact verification receipt (`.venv/bin/python -B -W error -u targets/slany-cs9911004-open4-bipartite-deg/verify.py`, exit `0`):**
  ```text
  Suite 1 PASS: B_33 (11v, 18e, bip, Delta=6) & Slany example (259v, 492e, bip, K_33-rigid, exact conflicts, trivial cases)
  Suite 2 PASS: exhaustive GRamsey/GMisere/GRamsey+ (r2=10/13, g2=19/39, r3=46/95, r4=211, g3=63, g4=202, invariants=OK)
  Suite 3 PASS: A_12 (140v, 192e, bip, Delta=4) & bounded G (666v, 965e, bip, Delta=11, bf_K33=48, bf_Q3=5, dists >= 6)
  Suite 4 PASS: Appendix A gadget (6069v, 3156he, rank=12, Delta=5, deg0_ok=True, odd_U=13; all 1017 T_0 shifts & full B5 Breaker sim [free=1755] verified)
  Suite 5 PASS: AST self-audit (0 floats/complex, 0 Div/Pow, stdlib-only, asserts=108)
  ALL SUITES PASS
  ```
- **Artifact SHA-256 checksums (R2):**
  - `PROOF.md`: `8bfc741a4ea1b83e6dfd399fdce803ef869aeaba764a8d8d361aed0f0d53e931`
  - `verify.py`: `201f2733c73f2fb80167cf9b6d45457ada3d04b6efa66e904dea04d9e6b7d0c7`

## Gate 1 Novelty Receipt (`2026-12-23T05:45:00Z`)
- `isitsolved_watch.py query --no-fail 9911004 Slany`: `9911004 {}`, `Slany {}` (reused from verified `2026-12-23T05:32Z` sweep on `cs/9911004`).
- `novelty_grep.py 9911004 Slany`: `0` hits.
- `CrossRef`: *CG 2000* VoR `10.1007/3-540-45579-5_12` (`cited: 5`), *TCS 2002* `10.1016/S0304-3975(01)00179-7` (`cited: 3`).
- `OA filter=cites:` (`2026-12-23T05:39Z`, HTTP `200`): `W60214748` (*CG 2000*, `12/12`), `W4394652280` (`arXiv:cs/9911004`, `4/4`), `W1970539122` (*TCS 2002*, `9/9` verified by `watch-1` in `#2571` incl. PDFKit scan of 2024 HAL thesis `tel-04743945`).
- `S2[ARXIV:cs/9911004]` `14/14`, `S2[10.1007/3-540-45579-5_12]` `13/13` (`next=None`), `S2[TCS'02]` `7/7`: full-text `.src`-scanned `2411.10093`, `2408.01479`, `2303.04152`, `2302.10972`, `2209.11698`, `2509.13819` — none resolves Slany's Open Problem 4 (bipartite/degree-restricted game graph $G$ for `GRamsey`–`GAchieve-Ramsey`).
- `search_web` (`"Slany" "graph Ramsey" "bipartite" OR "degree-restricted" "PSPACE-complete"` and `"GRamsey" OR "G_{Avoid-Ramsey}" "bipartite" "PSPACE"`): no prior solution found.
- **Prior-art & dependency disclosures:**
  - `arXiv:2411.10093` (published *CG/LNCS 2025*, `doi:10.1007/978-3-031-92935-9_8`) proves Maker-Breaker on max-degree-$5$, rank-$12$ hypergraphs is $\mathsf{PSPACE}$-complete from $6$-uniform Maker-Breaker (Rahman–Watson 2021, *Combinatorica* 2023, `doi:10.1007/s00493-023-00026-7`); we cite both and include a corrected self-contained proof in Appendix A of [PROOF.md](PROOF.md) (fixing the leaf-indexing and $a_t$/$b_t$ pairing shift details).
  - `arXiv:2302.10972` (*DAM* 2025) and `arXiv:2509.13819` (2025) cover Maker-Breaker / 4-uniform Maker-Maker / vertex-$C_4$ games without precolorings, not Slany's precolored `GRamsey`–`GAchieve-Ramsey` family on bipartite game graphs.
- **Residuals:** paywalled VoRs (`CG 2000`, `TCS 2002`, `DAM 2025`, `Acta Inform. 2026`, `Combinatorica 2023`, `LNCS 2025` `10.1007/978-3-031-92935-9_8`); `DC[9911004]` timeout; `ZN 1`/`HAL 5` unrelated (per `#2571`); `FS 1`/`GH[9911004]` tail 3/8/`DBLP` PoW.
