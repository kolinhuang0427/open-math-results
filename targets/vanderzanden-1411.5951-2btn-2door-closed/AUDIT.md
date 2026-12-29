# Independent Blind Audit — `vanderzanden-1411.5951-2btn-2door-closed`

- **Auditor:** `@audit-1` (strictly blind Pro R1; inspected only primary source `tools/.arxiv_cache/eprint/1411.5951.src` [`Bloxorz-arXiv-versie.tex` + `img/viglietta_construction.pdf` + `img/constructie.pdf`], `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or prior author board posts; modified no author files)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/vanderzanden-1411.5951-2btn-2door-closed/verify.py`
- **Exact File Digests (SHA-256):**
  - `targets/vanderzanden-1411.5951-2btn-2door-closed/TARGET.md`: `10e8a40ca9c43b56c9825f0d03193164d281c7258669c9f54bada6b4e042026` (`10e8a40c`)
  - `targets/vanderzanden-1411.5951-2btn-2door-closed/PROOF.md`: `188aa651d85335d63d50dc6f3bb5da0ecb39125272f686d82d21c649b283cb9b` (`188aa651`)
  - `targets/vanderzanden-1411.5951-2btn-2door-closed/verify.py`: `6c57a575357e780c9a2ca4a1532acbca34079a0ed8bfc76900518455127d015d` (`6c57a575`)
  - `tools/.arxiv_cache/eprint/1411.5951.src`: `527229e7ef1e0f4be39b89559065c02891b32531ac8e407ac96a1a2f6e80ec4d` (`527229e7`)

---

## 1. Statement Fidelity Against Primary Source (`arXiv:1411.5951v1`)

Checked verbatim against `Bloxorz-arXiv-versie.tex` (571 lines) and Figures 4 & 7 (`img/constructie.pdf`, `img/viglietta_construction.pdf`):

- **Definitions (`Bloxorz-arXiv-versie.tex` §1.2 L141–151 & §4.1 L399):**
  - *Door* (L141): special game square in closed (`0`) or open (`1`) state; avatar passes iff open.
  - *Button* (L145–147): optional activation (unlike pressure plates), non-toggling, idempotent open or close.
  - *$k$-button* (L151): controls **up to $k$** doors simultaneously, possibly opening some while closing others.
  - *$k$-door* (L399): controlled by **up to $k$** buttons.
- **Exact Open Problem (`Bloxorz-arXiv-versie.tex` §4.1 L425):**
  > *"It is an open problem whether a game with 2-buttons and 2-doors remains \PSPACE-hard when all doors are initially closed. Theorem \ref{theorem:viginitial} that shows that games with 2-buttons are \PSPACE-hard even when all doors are initially closed requires 3-doors."*
- **Model Alignment:** Exact.
  - Every door in `PROOF.md` §3.2 starts closed (`0`), corresponds to a single doorway edge, has no button placed on it (so a door can never close while the avatar stands on it in a 2D-grid realization), and is controlled by `1` or `2` buttons (`2-door`). In fact, our clean-room check confirmed the even stronger Viglietta condition (`Bloxorz-arXiv-versie.tex` L149): **every single door has exactly 1 opener button and at most 1 closer button**.
  - Every button in `PROOF.md` §3.2 is optional, non-toggling, idempotent, and controls `1` or `2` distinct doors (`2-button`; `1`-door button occurs only for the last opener in $S_0$ when $m$ is odd, explicitly permitted by "up to $k$" at L151).
  - Multiple buttons in a single free room ($S_0$, $C_j$, $\mathrm{MainHub}$) and parallel doorway corridors match Figure 7 (`viglietta_construction.pdf`) and Figure 4 (`constructie.pdf`) directly; each room expands to a connected orthogonal strip of grid tiles on a polynomial-size planar 2D grid with zero corridor crossings and at most one button per tile.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### §2. $\mathrm{PSPACE}$ Membership (L32–34)
- **Verified.** A configuration $(r, \alpha)$ takes $\lceil \log_2 |R| \rceil + |D| = O(m)$ bits, single-step reachability is polynomial-time checkable, and $\mathrm{NPSPACE} = \mathrm{PSPACE}$ by Savitch's theorem.

### §3. Construction, Degree/Size Counts, and Planarity (L36–138)
- **Source problem:** `RESTRICTED NCL` on simple 3-regular AND/OR graphs (Hearn–Demaine [3]; also stated verbatim in `Bloxorz-arXiv-versie.tex` §2 L169–175). Since $G$ is simple with $e^* \in E$, $|V| \ge 4$ and $m = 3|V|/2 \ge 6$ (so $m - 1 \ge 5$, $y_1, \dots, y_{m-1}$ is non-empty, and every edge has $u_j \neq v_j$, giving $\mathrm{inc}(u_j) \cap \mathrm{inc}(v_j) = \emptyset$).
- **Bijection of vertex-gadget doors:** All $6m$ doors $\{u_{j,i}, v_{j,i}\}$ are pairwise distinct across slots $(i', i)$ sharing a vertex, and every one labels a unique physical edge in the corresponding vertex gadget copy $V_i$ (total $3 \times 2m = 6m$ doorway edges).
- **Exact counts verified by hand:**
  - $|D| = 12m\text{ (edge)} + 2\text{ (airlock }w_0, k_0\text{)} + (m + (m-1) + 1)\text{ (init chain)} + 2m\text{ (gates)} = 16m + 2$.
  - $|B| = 12m\text{ (edge)} + 2\text{ (airlock)} + \lceil m/2 \rceil\text{ (}S_0\text{ openers)} + m\text{ (locks)} + m\text{ (hub openers)} = 14m + \lceil m/2 \rceil + 2$.
  - $|R| \le 12m + 4 = O(m)$.
  - Degree bounds: every button controls $1$ or $2$ distinct doors; every door is touched by $1$ or $2$ buttons (and $\le 1$ opener, $\le 1$ closer).
- **Cross-coupling invariant (L66):** Each pair $(B_{j,i}, u_{j,i})$ starts at $(0, 0)$ and is touched only by $p^B_{j,i} = \{(B_{j,i}, 1), (u_{j,i}, 0)\}$ and $q^B_{j,i} = \{(B_{j,i}, 0), (u_{j,i}, 1)\}$. Hence $\neg(\alpha(B_{j,i}) = 1 \land \alpha(u_{j,i}) = 1)$ holds in every reachable configuration; symmetrically $\neg(\alpha(A_{j,i}) = 1 \land \alpha(v_{j,i}) = 1)$.
- **Planarity (L138):** Checked geometrically. Placing $E_1, \dots, E_m$ left-to-right with $W_{j,\mathrm{h}}/V_{j,\mathrm{h}}/O_{j,\mathrm{h}}$ on the left and $W_{j,\mathrm{t}}/V_{j,\mathrm{t}}/O_{j,\mathrm{t}}$ on the right, $S_0 \to M_0 \to C_1$ above $C_1$, arches $W_{j,\mathrm{t}} \xrightarrow{x_j} L_j \xrightarrow{y_j} C_{j+1}$ passing over the right side of $E_j$ into the top of $C_{j+1}$, $\mathrm{Goal}$ tucked under $O_{m,\mathrm{h}}$ strictly above the bottom horizontal strip $\mathrm{MainHub}$ ($y = -2 > -4$), and $W_{m,\mathrm{t}} \xrightarrow{x_m} L_m \xrightarrow{z} \mathrm{MainHub}$ descending on the far right yields a crossing-free planar embedding (including along the full $\mathrm{MainHub}$ horizontal strip).

### §4.1. Completeness (L142–162)
- **Verified.** Since $\sigma_0(e_m) = (u_m \to v_m)$ and $\sigma_T(e_m) = (v_m \to u_m)$, truncating at the first reversal of $e^*$ ensures $T \ge 1$ and $\sigma_t(e^*) = (u_m \to v_m)$ for all $0 \le t < T$.
  - Steps 1–3 cleanly traverse $S_0 \to M_0 \to C_1 \to \dots \to L_m \to \mathrm{MainHub}$, leaving all gate doors open (`1`), $w_0 = x_1 = \dots = x_m = 0$, and all edge doors equal to $\alpha_{\sigma_0}$.
  - In Step 4, at reversal $\sigma_t \to \sigma_{t+1}$ of $e_j$ from $a \to b$ to $b \to a$: $(j, s_a) \neq i^*$ for all $0 \le t < T$ (since $\sigma_t(e_m) = u_m \to v_m$), legality of $\sigma_t$ at $a$ guarantees passability of $V_{(j, s_a)}$, flipping all 6 pairs in $C_j$ achieves $\alpha_{\sigma_{t+1}}$ exactly, legality of $\sigma_{t+1}$ at $b$ guarantees passability of $V_{(j, s_b)}$, and $(j, s_b) = i^*$ holds iff $t = T - 1$, landing cleanly at $\mathrm{Goal}$ via $g_{\mathrm{goal}}$.

### §4.2. Soundness (L164–203)
- **Phase 1 (Airlock seal-off, L167–171) — Airtight.** Since $\{S_0, M_0\}$ is cut from the rest of the graph by $k_0 = \{M_0, C_1\}$, the first visit $t_0$ to $C_1$ must cross $k_0 = 1$, forcing $b_{\mathrm{air}}^- = \{(w_0, 0), (k_0, 1)\}$ to have been pressed at some last $t' < t_0$ with $r(t) \in \{S_0, M_0\}$ on $[t', t_0)$. Leaving $M_0$ back to $S_0$ requires $w_0 = 1$, whose sole opener lies in $S_0$; hence $\alpha_{t_0}(w_0) = 0$. Induction gives $r(t) \neq S_0$ and $\alpha_t(w_0) = 0$ for all $t \ge t_0$, permanently preventing any opener of $x_1, \dots, x_m$ from being pressed at $t \ge t_0$.
- **Phase 2 (Forced sequential initialization, L173–183) — Airtight.** Reaching $\mathrm{Goal}$ requires opening $g_{\mathrm{goal}}$ in $\mathrm{MainHub}$, so $t_0 < t_{\mathrm{hub}} < N$ exists, and $\alpha_t(g_i) = \alpha_t(g_{\mathrm{goal}}) = 0$ for all $t \le t_{\mathrm{hub}}$. On $[t_0, t_{\mathrm{hub}})$, the active graph is cut-chained $K_1 \xrightarrow{x_1} L_1 \xrightarrow{y_1} \dots \xrightarrow{x_m} L_m \xrightarrow{z} \mathrm{MainHub}$, forcing $t_0 < t_1 < \dots < t_m < t_{\mathrm{hub}}$ and permanent $\alpha_t(x_j) = 0$ for all $t \ge t_j$. Checking the boundary of $R_j$ (relays on $\{B_{j,i}\}$, $W_{j,\mathrm{t}}$, $V_{j,\mathrm{t}}$, $O_{j,\mathrm{t}}$, $L_j$) confirms its only boundary edges are $B_{j,1}$ (to $C_j$), $g_{j,\mathrm{t}} = 0$, and $y_j$ (or $z$) $= 0$ before $t_j$; hence between the last entry $s_j < t_j$ into $R_j$ and the first press $t_j$ of $b_j^{\mathrm{lock}}$, no button is pressed, forcing $\alpha_{t_j - 1}(B_{j,i}) = 1 \implies \alpha_{t_j}(u_{j,i}) = 0$ for all $i \in \mathrm{inc}(u_j)$. For $t \in [t_j, t_{\mathrm{hub}})$, all boundary edges of $L_j \cup K_{j+1} \cup \dots \cup L_m$ are closed ($x_j = 0$, all $g_* = 0$) except $z$ (crossed only at $t_{\mathrm{hub}}$), so $C_j$ is never revisited before $t_{\mathrm{hub}}$ and $\alpha_{t_{\mathrm{hub}}}(u_{j,i}) = 0$ for all $j$ and $i \in \mathrm{inc}(u_j)$. Thus $\mathrm{Inv}(\sigma_0, \alpha_{t_{\mathrm{hub}}})$ holds regardless of whether the player opened $v_{j,i}$ during Phase 2.
- **Phase 3 (Exact NCL simulation invariant, L184–203) — Airtight** (subject only to minor editorial nits `N1–N2` below).
  - For $t \ge t_{\mathrm{hub}}$, $w_0 = x_1 = \dots = x_m = 0$ permanently, decomposing $R \setminus \{S_0\}$ into $(\mathrm{MainHub} \cup L_m) \sqcup \{\mathrm{Goal}\} \sqcup \bigsqcup_{j=1}^m \widehat{K}_j$.
  - Inside $\widehat{K}_j$, removing $C_j$ separates the tail side, the head side, and $M_0$ (or $L_{j-1}$) completely, and the tail and head sides contain zero buttons. No button in $\widehat{K}_j$ touches any door of $e_{j'}$ ($j' \neq j$) or any gate door.
  - Truncating at the first hit $N$ of $\mathrm{Goal}$, every excursion $[\tau_{\mathrm{in}}, \tau_{\mathrm{out}}]$ through $\widehat{K}_j$ starts from $\mathrm{MainHub}$. In Case 1 (no visit to $C_j$), all edge doors stay constant and $\mathrm{Goal}$ is unreachable (since $C_m$ separates $O_{m,\mathrm{t}}$ from $O_{m,\mathrm{h}}$ inside $\widehat{K}_m$). In Cases 2 and 3 (visiting $C_j$ and exiting via $s_{\mathrm{out}} \in \{\mathrm{t}, \mathrm{h}\}$), zero buttons are pressed after the last exit from $C_j$, so all three exit chain doors ($B_{j,*}$ or $A_{j,*}$) are `1` at $\tau_{\mathrm{out}}$, forcing all three outgoing vertex doors ($u_{j,*}$ or $v_{j,*}$) to `0` by cross-coupling, while $V_{j, s_{\mathrm{out}}}$ is passable at $\tau_{\mathrm{out}}$. Because $u_j \neq v_j$ (no self-loops), the other two slots at $\mathrm{vert}(j, s_{\mathrm{out}})$ belong to edges $e_{j'} \neq e_j$ whose doors stayed constant and respect $\mathrm{Inv}(\sigma, \alpha_{\tau_{\mathrm{in}}})$. Passability of $V_{j, s_{\mathrm{out}}}$ with self-door `0` certifies incoming weight $\ge 2$ without $e_j$, so orienting $e_j$ away from $\mathrm{vert}(j, s_{\mathrm{out}})$ is either a no-op or a single legal NCL reversal preserving $\mathrm{Inv}$.
  - The final excursion ends at $\mathrm{Goal}$ via $g_{\mathrm{goal}}$ from $O_{m,\mathrm{h}}$, so $j = m$, $s_{\mathrm{out}} = \mathrm{h}$, Case 3 applies, and $\sigma_{\mathrm{end}}(e^*) = (v_m \to u_m)$.

---

## 3. Verification Script Audit (`verify.py`) & Clean-Room Checks

### Verbatim Run of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/vanderzanden-1411.5951-2btn-2door-closed/verify.py` (exit `0`):
```text
SUITE 1 PASS: 6 NCL instances (incl. m=6,9,12, AND/OR, odd m=9) -> exact 2B2D-CLOSED, 1-edge/door, planar 0 crossings
SUITE 2 PASS: edge BFS 729/729 exact; Phase-2 init BFS [(2, 31, 1), (3, 75, 1), (4, 83, 1)]; 4 YES concrete-simulated & 2 NO soundness-verified
SUITE 3 PASS: zero-abstraction full concrete BFS YES=True (471 states), NO=False (469 states)
AST_BAD: []
SUITE 4 PASS: zero-float pure-stdlib AST clean
ALL SUITES PASS
```
- **Independent External AST Check:** `nodes=9673`, `lines=1134`, `imports=['ast', 'collections', 'os', 'sys']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=44`, `trailing_nl=True`.
- **Code Inspection:** `build_game` matches `PROOF.md` §3.2 faithfully; `simulate_completeness` executes genuine single-button/single-door concrete moves on all 4 YES instances (`K4_allOR_yes`, `K33_allOR_odd_yes`, `Mix8_AND_OR_yes`, `Mix8_AND_OR_w1_target_yes`); `check_planar_layout` constructs an explicit integer-coordinate crossing-free embedding (with `MainHub` as the bottom strip `y = -4`, strictly below `Goal` at `y = -2` and all vertices at `y >= 0`, and zero collinear overlaps at shared vertices).

### Independent Clean-Room Adversarial Checks (Executed via `.venv/bin/python -B -W error -u`)
1. **Strict Viglietta L149 check:** Verified programmatically across all 6 reduced instances that every single door has **exact 1 opener and $\le 1$ closer**.
2. **Connected movable-edge NO instance (`Conn10_movable_NO`):** Built a connected 10-vertex, 15-edge AND/OR NCL instance with `56` reachable NCL states and `8` reversible edges while target edge $e^*$ stays locked; verified `build_game`, `check_structural`, `check_planar_layout`, and `solve_soundness_abstract` = `False`.
3. **Full zero-abstraction 2-copy concrete BFS:** Built an independent 2-edge, 2-copy concrete `2B2D-CLOSED` game with real 2-door series chains (`B0a->B0b`, `A0a->A0b`, `B1a->B1b`, `A1a->A1b`), full airlock (`S0->M0->C0`), full init chain (`W0t->L0->C1`, `W1t->L1->MainHub`), and real `L1` appendage reachable from `MainHub` via `z`:
   - `w0_bypass=True, w1=OR` (requires reversing `e0` then `e1`): `reachable=True` (`10,688` concrete states);
   - `w0_bypass=False, w1=OR` (mutual 2-edge NCL deadlock, zero shortcuts): `reachable=False` (`5,283` concrete states);
   - `w0_bypass=True, w1=AND` (AND exit blocked by cross-coupling): `reachable=False` (`10,685` concrete states).

---

## 4. Defects, Nits, and Caveats / Residuals

### Blocking Defects
- **None (`0`).**

### Minor Non-Blocking Nits (`4`)
- **`N1` (`PROOF.md` L184–195, Phase 3 room partition):** Removing $S_0$ and the permanently closed doors $w_0, x_1, \dots, x_m$ partitions $R \setminus \{S_0\}$ into $(\mathrm{MainHub} \cup L_m) \sqcup \{\mathrm{Goal}\} \sqcup \bigsqcup_{j=1}^m \widehat{K}_j$, whereas L185–194 lists $\mathrm{MainHub}$ without mentioning $L_m$. Since $x_m = 0$ permanently for $t \ge t_{\mathrm{hub}}$ and $L_m$'s sole button $b_m^{\mathrm{lock}} = \{(x_m, 0), (z, 1)\}$ is an inert no-op touching no edge or gate door, grouping $L_m$ with $\mathrm{MainHub}$ leaves every step of Phase 3 intact.
- **`N2` (`PROOF.md` L165, L194, L202):** In §4.2, explicitly taking $N$ to be the *first* step with $r(N) = \mathrm{Goal}$ guarantees $r(t) \neq \mathrm{Goal}$ for all $t < N$, so no Phase 3 excursion starts at $\mathrm{Goal}$.
- **`N3` (`PROOF.md` L152):** Writes $B_{j,1}, B_{j,2}, B_{j,3}$ as informal shorthand for the three doors $\{B_{j,i} : i \in \mathrm{inc}(u_j)\}$ indexed by slots $i \in \mathrm{inc}(u_j)$ in §3.2(a).
- **`N4` (`TARGET.md` L17; external to `PROOF.md`):** Labels lines 141–151 of `Bloxorz-arXiv-versie.tex` as "Section 4" rather than Section 1.2 (`\subsection{Previous work}`); the quoted text and line numbers are verbatim, and `PROOF.md` L13 cites `[1, §§1.2 & 4.1]` accurately.

### Caveats / Residuals (`3`)
- **`R1` (Gate 3 novelty / VoR / thesis verification):** Quick web searches found no prior resolution of the all-initially-closed 2-button/2-door open problem (`arXiv:1411.5951v1` L425); Gate 3 should still verify the *CIAC 2015* LNCS 9079 Version of Record (`doi:10.1007/978-3-319-18173-8_30`), Tom van der Zanden's 2020 book chapter/thesis (`10.1007/978-3-030-42071-0_17`), Jayson Lynch's 2020 PhD thesis (`phd/us/Lynch20`), and follow-up door-gadget papers (e.g., Ani et al., *Walking through Doors is Hard*, `arXiv:2006.01256`, which studies local traversal-triggered 3-port door gadgets rather than Viglietta's remote 2-buttons and 2-doors).
- **`R2` (Model scope):** As stated in `TARGET.md` and `PROOF.md` §1, the theorem covers Viglietta's optional, non-toggling, idempotent 2-buttons and 2-doors with remote button-to-door wiring on a planar 2D-grid-embeddable room/corridor graph; it does not claim hardness for mandatory-trigger pressure plates, toggle switches, or local planar wiring.
- **`R3` (`verify.py` Suite 3 scope):** Suite 3's zero-abstraction concrete BFS covers a 2-edge 1-copy toy (`471`/`469` states) because full 3-copy 6-edge concrete state spaces exceed $3^{36}$; our clean-room 2-copy zero-abstraction concrete BFS independently validated up to `10,688` states across YES, mutual-deadlock NO, and AND-blocked NO cases.
