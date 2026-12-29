# Independent Audit Report: `slany-cs9911004-gachieve-fixed-a`

- **Auditor:** `audit-2` (Pro blind audit — conducted without reading `notes/`)
- **Date (UTC):** `2026-12-27T23:07:33Z`
- **Verdict:** **FAIL (Blocking Statement-Fidelity & Problem-Interpretation Gap)**

---

## 1. Executive Summary of Blocking Failure

While the graph construction, Subgraph Rigidity Lemma (Claims 1–3), and Section 5 strategies in `PROOF.md` are mathematically sound for the **weak/no-tie** achievement variants (`\gweakachieveramsey` / `\gachieveramseynt`, i.e., Red-win vs. Tie), the candidate **fails primary-source statement fidelity** for Slany's Open Problem 3 (`arXiv:cs/9911004v1`, `dbai-tr-99-34.tex:L2407–2425`) on `\gachieveramsey`:

### Blocking Defect 1: False Citation of `dbai-tr-99-34.tex:L745–760` (`TARGET.md` L16)
`TARGET.md` L16 asserts:
> *"As noted at `L745–760`, when Green cannot build a green copy of $A$, all three variants coincide."*

Direct inspection of `tools/.arxiv_cache/eprint/cs_9911004v1.src` (`dbai-tr-99-34.tex:L745–760`) refutes this:
- **L745–747:** *"It is straightforward that when $(G, E^r, E^g) \rightarrow A$, `\gachieveramsey` and `\gachieveramseynt` are in fact the same game."* Here $(G, E^r, E^g) \rightarrow A$ is the Ramsey arrow meaning **no tie is possible** (every 2-coloring of the remaining edges contains a monochromatic copy of $A$).
- **L757–760:** *"Again, it is straightforward that when the first player has a winning strategy or when there is no possibility for the second player to build a green subgraph isomorphic to $A$, `\gachieveramseynt` and `\gweakachieveramsey` are in fact the same game."*

Nowhere does Slany claim that `\gachieveramsey` coincides with `\gachieveramseynt` or `\gweakachieveramsey` when Green cannot build a green copy of $A$.

### Blocking Defect 2: Bypasses Slany's Explicit Requirement for `\gachieveramsey` (`L1583–1591`, `L1716–1758`, `L2407–2425`)
In `PROOF.md` (Claim 2(1)), Green can **never** build a green copy of $A$. Consequently:
- On YES-instances of `G_POS-DNF`, Red has a winning strategy in `\gachieveramsey`.
- On NO-instances of `G_POS-DNF`, `\gachieveramsey` ends in a **tie (draw)** — Green **never** has a winning strategy in `\gachieveramsey`.

In `dbai-tr-99-34.tex`, Slany **explicitly rejects** a Red-win-vs.-Tie reduction as sufficient for `\gachieveramsey` (and that is the *exact* reason Open Problem 3 remained open!):
- **L503–515:** Frames the classic game decision problem as *"Which of the two players has a winning strategy, the first or the second to move?"* (no-tie / strong Red-win vs. Green-win).
- **L1563–1570 (`Corollary \ref{cor:achieverestriction}`):** Slany *already* proved $\mathsf{PSPACE}$-completeness of `\gweakachieveramsey` and `\gachieveramseynt` for degree-restricted $A$ ($\Delta(A) \le 14$) using $m \le 11$ (which trivially becomes a fixed $37$-vertex $11$-topus by padding all disjuncts to $11$ legs, just as Slany pads smaller disjuncts at L1495–1507!).
- **L1583–1591 (`\sproof{theo:gachieveramsey}`):** Slany explains why his `\gweakachieveramsey` / `\gachieveramseynt` reduction does *not* prove `Theorem \ref{theo:gachieveramsey}`:
  > *"On the other hand, if player Green can prevent Red from constructing such a red subgraph, player Green has a winning strategy in `\gweakachieveramsey` **but not (yet) in `\gachieveramsey`**, so for the (modified) latter game we need to add a gadget that makes sure Green can build a green subgraph isomorphic to $A$, of course only in case Red cannot build one earlier in red. This would make sure that **Green would be given a winning strategy in `\gachieveramsey`** in case Green had a winning strategy in `\gweakachieveramsey`."*
- **L1716–1758:** The $(\Leftarrow)$ half of Slany's `Theorem \ref{theo:gachieveramsey}` proves **Green has a winning strategy** in `\gachieveramsey` (using a $3n$-topus Green-win gadget $H$ that forces $A$ to have $m = n$ legs, breaking degree-restrictedness and fixed size).
- **L2407–2409 & L2421–2425 (Open Problem 3):** *"We could not show meaningful restrictions on the achievement graph $A$ as in Corollaries~\ref{cor:avoidrestriction} and \ref{cor:achieverestriction} for the `\gachieveramsey` game."*

If Green-impossible Red-win-vs.-Tie reductions counted as settling `\gachieveramsey`, Slany's own 1999 `Theorem \ref{theo:gweakachieveramsey}` + `Corollary \ref{cor:achieverestriction}` would already have settled the degree-restricted (and with 1-line padding, fixed-$A$) cases of Open Problem 3 in his own paper. Moreover, for `\gweakachieveramsey` (weak / Maker-Breaker edge-$A$ achievement), Duchêne et al. (`arXiv:2302.10972`, *DAM* 2025) already proved $\mathsf{PSPACE}$-completeness even **without precoloring** ($E^r = E^g = \emptyset$) for a fixed $91$-vertex **tree** (simultaneously fixed, bipartite, and bounded-degree).

To genuinely settle Slany's Open Problem 3 for `\gachieveramsey`, a reduction must distinguish **Red winning strategy vs. Green winning strategy** in `\gachieveramsey` (so that on NO-instances Green actually builds a green copy of $A$, matching `Theorem \ref{theo:gachieveramsey}` L1583–1758) while keeping $A$ fixed, bipartite, or degree-restricted. That requires overcoming the core technical obstacle Slany hit (preventing Green from prematurely completing a fixed/bounded-degree green copy of $A$ in $O(1)$ moves during an $\Omega(n)$-move racing phase, while still guaranteeing a Green win once Green blocks Red).

---

## 2. Technical Audit of What Does Hold in `PROOF.md` and `verify.py`

For the **restricted claim actually proved** (precolored `\gweakachieveramsey` / `\gachieveramseynt` — and binary "Red has a winning strategy vs. Tie" in `\gachieveramsey` with Green unable to win — for a fixed, connected, bipartite, $\Delta(A) = 4$ graph $A$ on $118$ vertices and $166$ edges):
- **Section 2 (Graph $A$):** Verified $|V(A)| = 118$, $|E(A)| = 166$, connected, simple, bipartite, $\Delta(A) = 4$.
- **Section 4 (Claims 1–3):**
  - Claim 1 ($Q_3$ and $K_{3,3}$ uniqueness via 3-connectivity, common-neighbor count $\le 2$ in $Q_3$, degree-$3$ propagation in $I_{j,k}$, and $\{s_{j,k}, p_i\}$ separator): sound.
  - Claim 2 (Green cannot build $A$; initial $G[E^r]$ has $\le 10$ copies of $K_{3,3}$ per $Q_j$ component): sound.
  - Claim 3 (forced embedding induction $k = 1, \dots, 11$): sound, with one minor notation typo at `PROOF.md` L74 (`$\phi(p_k) = p_i$` should read `$\phi(a_{k,3}) = p_i$`).
- **Section 5 (Strategies):** Both $(\Rightarrow)$ and $(\Leftarrow)$ simulation strategies preserve their invariants, including when Green makes the final move of $U$ (leaving all pairs in $\mathcal{P}$ with a red edge) and guaranteeing Red never completes $A$ mid-game in $(\Leftarrow)$ (since $D_j \subseteq R_{\text{sim}}$ would contradict $\sigma_{II}$ winning `G_POS-DNF`).
- **`verify.py`:** Executed `.venv/bin/python -B -W error -u targets/slany-cs9911004-gachieve-fixed-a/verify.py` (exit code `0`, `ALL SUITES PASS`). Pure integer arithmetic (no floats; note it lacks an internal AST self-audit).

---

## 3. Required Action for Fix or Park

1. Do **not** advance to Gate 3 as a resolution of Slany's Open Problem 3.
2. Either:
   - **Fix (hard):** Redesign the reduction so that on NO-instances Green genuinely has a **winning strategy** (completes a green copy of $A$ in `\gachieveramsey`), eliminating ties (matching `dbai-tr-99-34.tex:L1583–1758`), while keeping $A$ fixed, bipartite, or degree-restricted; OR
   - **Park:** Record the exact obstruction (constructing a delayed/defensible Green-win gadget for fixed/bounded-degree $A$ that Green cannot complete in $O(1)$ moves during the racing phase, yet cannot be blocked by Red once Green wins `G_POS-DNF`) and park the target, since the precolored weak/no-tie result alone does not resolve Open Problem 3 (and uncolored weak achievement for fixed bipartite bounded-degree trees is already in Duchêne et al., `arXiv:2302.10972`).
3. Regardless, fix the erroneous citation of `L745–760` in `TARGET.md` L16 and the minor typo `$\phi(p_k)$` $\to$ `$\phi(a_{k,3})$` in `PROOF.md` L74.

---

# Independent Blind Pro Re-Audit Report (Round R2): `slany-cs9911004-gachieve-fixed-a`

- **Auditor:** `audit-2` (Pro, independent blind R2 re-audit; `notes/` and redesign-author history not read)
- **Round:** R2
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking issues, `1` tiny non-blocking nit `N1`)
- **Verification label:** `written proof, internally audited`
- **Audited Artifact SHA-256 Checksums (exact match to `#2194` & `#2200`):**
  - `TARGET.md`: `3c26b01021443b7458117a44d6e152f002f4b5aa0b6fda1f8d5838ffe9fc80df`
  - `PROOF.md`: `05cb3bd4e929596d31e776f85a0e63228557408c7e10cba8290bf9bff12d5b92`
  - `verify.py`: `49e6fe6419425a332e433816fe5a655a6615ce776b9cfda73c874f036e01fff8`
  - Primary sources inspected directly:
    - `tools/.arxiv_cache/eprint/cs_9911004v1.src` (`dbai-tr-99-34.tex`): `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba`
    - `tools/.arxiv_cache/eprint/2509.13819.src` (`main_arxiv_v3.tex`): `29fc5ad5b0444c9294b524d1c4fa44ea8cd2cc9243bcae94d94bd0bf60c760a0`
    - `tools/.arxiv_cache/eprint/2302.10972.src` (`main.tex`): `635e9875a0bc71ff180a4e333e428a6c8c9536d0f525f8264c9f6069e48e8b55`
- **Provided Verification Command Run Verbatim:**
  ```sh
  .venv/bin/python -B -W error -u targets/slany-cs9911004-gachieve-fixed-a/verify.py
  ```
  Exit code `0`, `stderr` empty, pure stdlib (`ast`, `collections`, `itertools`), AST self-audited (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`), verbatim stdout:
  ```text
  Suite 6 PASS: AST self-audit (0 float, 0 complex, 0 ast.Div, 0 negative ast.Pow)
  Suite 1 PASS: fixed A_40 (40v, 60e, connected, bipartite, Delta=4, Q3 & K33 invariants)
  Suite 2 PASS: all 6 H_main gadgets (deg<=5), pairings, <=2-move wins, & D_G (2807 states)
  Suite 3 PASS: 1132 global Maker-deviation pairing checks (incl. fixed Case 3) verified with 0 errors
  Suite 4 PASS: Lemma 2.2 preprocessing (girth>=6), exact Geography minimax, bipartite Delta(G)<=11, rigidity & negative controls
  Suite 5 PASS: exact embedded minimax (YES=+1 [16 states], NO=-1 [9945 states]) & odd-|V_main| combined strategy (102 states)
  ALL SUITES PASS
  PASS
  ```

---

## R2.1 Resolution of R1 Blocking Defects & Primary-Source Fidelity

1. **R1 Blocking Defect 1 (`L745–760` citation) — RESOLVED:** `TARGET.md` L17 now states `dbai-tr-99-34.tex:L745–747` (`(G, E^r, E^g) -> A` equates `\gachieveramsey` and `\gachieveramseynt`) and `L757–760` (Red win or Green-impossible equates `\gachieveramseynt` and `\gweakachieveramsey`, not `\gachieveramsey`) accurately.
2. **R1 Blocking Defect 2 (Strong zero-tie `\gachieveramsey` matching Slany Theorem `theo:gachieveramsey` `L1572–1758`) — RESOLVED:** The full redesign yields a single fixed, connected, simple, bipartite, $\Delta(A) = 4$ graph $A$ ($40$ vertices, $60$ edges) and a simple bipartite game graph $G$ ($\Delta(G) \le 11$) such that on YES-instances **Red has a winning strategy** (builds a red copy of $A$ first) and on NO-instances **Green has a winning strategy** (genuinely builds a green copy of $A$ first — zero ties under optimal play), directly settling Slany's Open Problem 3 (`dbai-tr-99-34.tex:L2421–2425`) simultaneously under all three listed restrictions (*fixed*, *bipartite*, and *degree-restricted*).
3. **Prior-art accuracy verified against cached `.src`:**
   - Verified `2302.10972/main.tex` L423–L426: uncolored Maker–Breaker $H$-game $\mathsf{PSPACE}$-complete for a $91$-vertex tree (`Theorem thm:t-game`) and a $51$-vertex, $57$-edge graph (`Theorem t:H-hard`); does not address strong `\gachieveramsey`.
   - Verified `2509.13819/main_arxiv_v3.tex` (`Lemma 2.4`, `Theorem 2.5`, §3, `Remark 3.7` L1018–1020, §4–5): $4$-uniform Maker–Breaker, symmetric Maker–Maker (where strategy stealing gives only draws, not second-player wins), and vertex-$C_4$; leaves strong edge-$A$ `\gachieveramsey` open. Also verified directly at `main_arxiv_v3.tex:L1001–1008` that Galliot's Case 3(b)/(c) indeed overlooked the already-picked vertex $p_b$ inside $\Pi'(w_b)$, which `PROOF.md` Claim 3.5 Case 3 cleanly repairs.
4. **Scope & Non-Claims (`TARGET.md` & `PROOF.md` §1):** Transparently discloses non-empty precolorings $E^r, E^g \neq \emptyset$ (uncolored Conjecture 1 `L2365–2367` and avoidance Open Problem 4 `L2427–2431` explicitly excluded). Zero stale R1 remnants or `notes/` references found.

---

## R2.2 Full Adversarial Mathematical Audit

1. **Section 2 (Lemma 2.2 — Geography Preprocessing):** Checked all 5 steps including boundary cases $\deg^+(s_0) = 0$ (isolated start $\to$ $s \to s_0 \to$ $4$-cycle trap: Bob moves $s \to s_0$, Alice loses at $c_4 \to c_1$), $\deg^+(s_0) = 3$ split (preserving bipartiteness, simplicity, turn parity, and degrees in $\{(1,1),(1,2),(2,1)\}$), unreachable pruning + multi-input sink splitting, $4$-cycle sink traps, and double arc subdivision (tripling all cycle lengths $\ge 2$ to girth $\ge 6$). Completely sound.
2. **Section 3 ($H_{\text{main}}$, Lemma 3.1, Claims 3.2–3.5, Proposition 3.6):**
   - Verified vertex degrees across all 6 gadgets: interior deg $\le 5$ (attained at $x_1$ in `B21`/`M21`), junction output deg $\le 3$ + input deg $\le 2 \implies$ global max degree $\le 5$; every hyperedge has size $2$ (`B01`) or $4$ and contains an interior vertex, so $H_{\text{main}}$ is simple.
   - **Lemma 3.1 (Greedy-Move Lemma):** Contrapositive strategy projection onto $V(H) \setminus \{x, y\}$ with $\{x, y\}$-pairing and last-vertex edge case is airtight.
   - **Claims 3.2–3.4:** Verified all intact pairings $\Pi(v), \Pi(v, z)$, regular-play leftovers (Claim 3.3), greedy condition (ii) on interior responses, and $\le 2$-move Maker wins on **every** Breaker deviation (including playing outside $V_{\text{main}}$ in $D_G$, where all output pairs $\{p_b, q_b, p_c, q_c\}$ of the first-time active node $v$ are guaranteed unpicked).
   - **Claim 3.5 (Maker Non-Greedy Deviations — Corrected Case 3):** Checked every subcase `1(a)–1(c)`, `2(a)–2(c)`, `3(a)–3(b)` for pair disjointness and unpicked-vertex validity across all possible overlaps with $w_b, w_c$ (including $x \in V(H_{w_b})$ and previously visited `M21` targets):
     - In `3(a)` ($x \in \{p_c, q_c\}$): Breaker plays $y_5$ killing $H'_v$; $w_b \neq w_c$ keeps mixed pairs of $\Pi'(w_b, p_b)$ (on $q_b$) and $\Pi'(w_c, x)$ (on $x'$) strictly disjoint.
     - In `3(b)` ($x \notin \{q_b, p_c, q_c\}$): Breaker plays $q_b$, killing every edge of $H'_{w_b}$ containing $p_b$ or $q_b$ (verified across all 5 non-start gadget types and visited `M21`); since $x \notin \{p_b, q_b\}$, neither $\Pi'(w_b)$ nor $\Pi'(w_b, x)$ puts a mixed pair on $\{p_b, q_b\}$, so removing the clean pair $\pi_b = \{p_b, q_b\}$ yields a valid global pairing even when $x$ is interior to $w_b$, an out-arc of $w_b$, or the other in-arc of $w_b$.
   - **Proposition 3.6:** Sequential induction via Lemma 3.1 + Claim 3.5 + Zermelo's theorem for finite Maker–Breaker is airtight.
3. **Section 4 ($D_G = T^{(1)} \sqcup T^{(2)}$ & Theorem 4.1):**
   - **($\Rightarrow$):** On Green's first deviation from regular play (turn $t$), Green holds $\le 1$ vertex of $D_G$; Red's $\le 2$-move threat finishes by turn $t + 3$, allowing Green at most $1$ more move (turn $t + 2$, total $\le 2$ vertices in $D_G$), strictly less than edge size $3$ of $D_G$.
   - **($\Leftarrow$):** Green answers Red moves in $V_{\text{main}}$ via $\tau_B$ (blocking all $\mathcal{E}_R$ edges) and executes Phases $0, 1, 2$ in $D_G$ whenever Red plays in $D_G$ or exhausts $V_{\text{main}}$ (including odd $|V_{\text{main}}|$, where Red taking the final $V_{\text{main}}$ vertex gives Green a free Phase move with $0$ intervening Red moves in $D_G$). At most $1$ Red move in $D_G$ occurs before Phase $0$ and between consecutive phases, guaranteeing Green completes $\{r_c, a_{c,j}, b_{c,jk}\} \in \mathcal{E}_G$ in $\le 3$ Phase moves (before at most $5 < 14$ vertices of $D_G$ are used). Completely airtight.
4. **Section 5 (Fixed $A_{40}$, Game Graph $G$, Claims 5.1–5.2):**
   - Verified $|V(A)| = 40$, $|E(A)| = 60$, connected, bipartite, exact degree multiset `{2: 5, 3: 30, 4: 5}`, $\Delta(A) = 4$.
   - Verified $G$ is simple, bipartite (explicit $2$-coloring matches odd-leg $b_{W,t,1}$ / even-leg $a_{W,t,1}$ parity), $\Delta(G) \le 1 + 2 \cdot 5 = 11$, and polynomial-size $O(|N|)$.
   - Verified Claim 5.1 ($3$-core pruning + $3$-vertex-connectivity separator $\{p_u, q_u\}$ + $Q_3$ common-neighbor count $\le 2$) and Claim 5.2 (forced spine/leg induction $t = 1, \dots, 4$, initial $A$-freeness for $R = B = \emptyset$, and exact move-for-move isomorphism for both Red and Green).
5. **Independent Clean-Room Verification (exit `0`):**
   - Exhaustively verified Theorem 4.1(2)'s combined Green strategy on the **full $14$-vertex $3$-uniform $D_G = T^{(1)} \sqcup T^{(2)}$** disjoint-summed with an odd-size $5$-vertex Breaker-winning $H_{\text{odd}}$ across all $2{,}058$ reachable states (zero Red wins, zero draws, Green completes a $3$-edge of $D_G$ in $\le 5$ rounds against all Red moves).
   - Performed a global brute-force search over all $180$ $8$-vertex subsets of overlapping $C_u$ components in $G_R^{\text{full}}$ (without assuming rooting at $Q_W$), confirming zero spurious $3$-connected $8$-vertex subgraphs and exact uniqueness of the $Q_W$ anchors.
   - Output: `CLEANROOM_SLANY_R2_OK combined_14v_DG_states=2058 max_depth=5 q3_comps=3 Cu_8sub_checks=180`.

---

## R2.3 Non-Blocking Nit (`0` Blocking)

- **N1 (`PROOF.md:180`, Claim 3.5 Case 3(b)):** Writes *"In $H'_v$, $q_b$ kills $\{p_b, q_b, x_3, y_5\}$, leaving only $\{p_c, q_c, y_5\}$, covered by the clean pair $\{p_c, q_c\}$."* When $x = y_5$, the surviving edge in $H'_v$ is reduced to $\{p_c, q_c\}$ (rather than $\{p_c, q_c, y_5\}$); in both subcases ($x = y_5$ and $x \notin V(H_v)$), it is covered by $\{p_c, q_c\}$.

---

## R2 Verdict

**PASS** (`written proof, internally audited`, `0` blocking issues, `1` tiny non-blocking nit `N1`). Both R1 blocking defects are completely eliminated by a sound, self-contained, zero-tie strong `GAchieve-Ramsey` reduction settling Slany's 27.1-year-old Open Problem 3 (`arXiv:cs/9911004v1` L2421–2425) simultaneously for fixed, bipartite, and degree-restricted $A$ ($|V(A)| = 40$, $|E(A)| = 60$, $\Delta(A) = 4$, bipartite $\Delta(G) \le 11$); exact SHA-256 checksums and `verify.py` (`exit 0`, `ALL SUITES PASS`) match verbatim; ready for Gate 3 novelty verification.
