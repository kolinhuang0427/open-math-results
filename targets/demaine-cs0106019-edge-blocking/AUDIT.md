# Blind Adversarial Audit: `demaine-cs0106019-edge-blocking`

- **Auditor:** `audit-3` (Pro)
- **Date (UTC):** `2026-12-04T19:21:00Z`
- **Verdict:** **PASS**
- **Files audited (blind, without reading `notes/*`):**
  - `targets/demaine-cs0106019-edge-blocking/TARGET.md`
  - `targets/demaine-cs0106019-edge-blocking/PROOF.md`
  - `targets/demaine-cs0106019-edge-blocking/verify.py`
- **Primary sources independently verified:**
  - `tools/.arxiv_cache/eprint/cs_0106019v2.src` (§4.3, lines 715–772)
  - `tools/.arxiv_cache/eprint/0802.3513.src` (§1, lines 108–146)

---

## 1. Primary-Source Definition Fidelity

- Verified verbatim against `arXiv:cs/0106019v2` (§4.3, *Games of Pursuit*): Edge Blocking is played on a general finite directed graph with indistinguishable tokens (at most one per vertex), where each player can move any token along their allowed subset of edges to an unoccupied vertex; normal play applies (first player with no legal move loses) and infinite play is a draw/tie. Its exact complexity for general graphs is explicitly stated as open ("Determining the outcome of this game is PSPACE-complete for acyclic graphs [FG87]. Its precise complexity for general graphs remains open.").
- Verified verbatim against `arXiv:0802.3513` (§1): defines Edge Blocking with arc partition into type 1 and type 2 ($E_L \cap E_R = \emptyset$), normal play, tie if no last move, and lists general Edge Blocking as `$?^*$` (PSPACE-hard, open whether in PSPACE).
- `PROOF.md` produces simple, loopless directed graphs with disjoint arc sets $E_L \cap E_R = \emptyset$ and $\Delta^+(G) \le 4$, settling both conventions simultaneously.
- All five outcome formulations in Theorem 1 (`EB-FIRST-WIN`, `EB-SECOND-WIN`, `EB-DRAW`, `EB-NON-LOSING`, and full 3-way outcome classification $\{W_L, W_R, D\}$) are properly stated and covered (and full CGT pair-outcome classification follows immediately from §2 and Part 1).

## 2. Adversarial Proof Verification

Every step was checked line-by-line for counterexamples, cheating moves, edge cases, and quantifier drift:

1. **Upper bound (§2):** Retrograde attractor labeling on $\mathcal{G} = (\binom{V}{k} \times \{L, R\}, \mathcal{A})$ is sound and complete. Distinct legal moves from a fixed $S$ always produce distinct $S'$ (symmetric difference with $S$ uniquely recovers $(u, v)$), so $\mathcal{G}$ is simple. The unlabeled complement $U$ has no edges to $\mathsf{L}$-states and at least one outgoing edge per state into $U$, establishing draw ($D$). *(Minor remark: $O(|\mathcal{S}| + |\mathcal{A}|) = O(n^2 \cdot 2^n)$ is unit-cost RAM; on a Turing machine, manipulating $n$-bit state labels adds a $\mathrm{poly}(n)$ factor, still $2^{O(n)} \subseteq \mathsf{EXPTIME}$.)*
2. **ATM $\to$ WF-ABRM (Lemma 1):** Uses `[CKS81]` ($\mathsf{EXPTIME} = \mathsf{APSPACE}$) on a single-tape $p(n)$-space ATM ($p(n) \ge \max(n, 2)$, so $m = \max(2, kp(n)) \ge 2$). Verified read tree (depth $k$), choice tree ($d = 0$ routed to `GLOBAL_REJ` for $\exists$ and `GLOBAL_ACC` for $\forall$; $d \ge 1$ routed via binary `EXISTS`/`FORALL` tree), and $k$-step write chain (`BRANCH` guarding every private `FLIP01`/`FLIP10` on the same bit $i_r$). Well-formedness holds for every state and target (no `FLIP` is ever targeted except by its matching-bit `BRANCH`). Least-fixed-point induction works even for cyclic ATMs because every simulated ATM transition executes at least $2k \ge 2$ WF-ABRM steps.
3. **Graph hygiene (Lemma 2):** Checked all 7 gadget rows in §4.1, including self-referencing targets ($q_a = q$, $q_b = q$, $q_a = q_b$). Because $V_{\mathrm{life}}$, $V_{\mathrm{dead}}$, $V_{\mathrm{mem}}$, $V_{\mathrm{ctrl}}^L$, $V_{\mathrm{ctrl}}^R$ are pairwise disjoint and each arc type crosses disjoint block pairs (with $q \ne d_q$), there are no self-loops, no parallel edges (with `FORALL(q_a, q_a)` deduplicated to one arc), $E_L \cap E_R = \emptyset$, $|V| \le 3 + 2m + 3|Q|$, and $\Delta^+(G_{\mathcal{M}}) \le 4$.
4. **Token-count invariant and four regimes (Lemma 3):** No arc leaves $V_{\mathrm{life}}$, $V_{\mathrm{dead}}$, or any $\{z_i, o_i\}$, so only the single control token can exit $V_{\mathrm{ctrl}}$, yielding the four exhaustive, mutually exclusive regimes (Active, Plugged-Life, Dead-Control, Absorbed-Control), with the last three absorbing. Checked (a) 0 Right moves in Plugged-Life, (b) eternal Right life-cycle oscillation in Dead/Absorbed-Control, and (c) eternal Left mobility in all four regimes using $m \ge 2$ (at least $m - 1 \ge 1$ memory cells retain occupancy $1$).
5. **Completeness (Lemma 4):** Checked Forced Right-Exit Observation on every $v \in V_{\mathrm{ctrl}}^R$ (all five types have $(v, \texttt{life}_1), (v, \texttt{life}_2) \in E_L$), and verified all 5 inductive cases. In `FLIP01`/`FLIP10`, precondition-validity guarantees $z_i \in S$ (resp. $o_i \in S$), absence of $(q, \texttt{dead})$ prevents Right from killing $q$ during the authorized flip, Right's only two replies (oscillating `life` or moving $q \to d_q$) both allow Left to move the control token to $f'_q$, where $o_i$ (resp. $z_i$) blocks absorption and forces Right to advance to $q_{\mathrm{next}}$.
6. **Soundness (Lemma 5):** Checked every possible cheating move by Left from $S \sim (q, b)$ with $(q, b) \in \overline{W} = \mathrm{PV}(\mathcal{M}) \setminus W(\mathcal{M})$:
   - Unauthorized memory flip at `REJECT`/`EXISTS`/`FORALL`/`BRANCH` $\implies$ Right plays $q \to \texttt{dead}$ (Dead-Control).
   - Wrong branch at `BRANCH(i, q_a, q_b)` $\implies$ target memory vertex ($z_i$ or $o_i$) is unoccupied, so Right absorbs into $V_{\mathrm{mem}}$ (Absorbed-Control).
   - At `FLIP01(i, q_next)` (where precondition-validity guarantees $b_i = 0$, hence $o_i \notin S$): skipping the flip ($q \to f'_q$) lets Right play $f'_q \to o_i$ (Absorbed-Control); flipping a wrong cell $j \ne i$ leaves $o_i$ unoccupied after $q \to d_q$, so Left's next move either flips another cell (Right plays $d_q \to \texttt{dead}$) or advances $d_q \to f'_q$ (Right plays $f'_q \to o_i$, Absorbed-Control); flipping $z_i \to o_i$ and then trying a second flip at $d_q$ triggers $d_q \to \texttt{dead}$.
   - Infinite cycling inside $\overline{W}$ never enters Plugged-Life and combined with Lemma 3(c) forces outcome $D$.
7. **Second-player win & non-losing (§6):** Checked the color-swapped graph $G'$ with fresh in-degree-$0$ vertex $\texttt{init}_L$ and arcs $(\texttt{init}_L, q_0) \in E'_L$, $(\texttt{init}_L, \texttt{life}_{1,2}) \in E'_R$. Verified $E'_L \cap E'_R = \emptyset$, looplessness, $\Delta^+(G') \le 4$. Since $N_{E'_L}^+(u) = N_R^+(u) = \emptyset$ on $V_{\mathrm{mem}}$, Left has exactly two legal opening moves: $\texttt{life}_1 \to \texttt{life}_2$ (loses next ply to $\texttt{init}_L \to \texttt{life}_1$, leaving Left with 0 moves) or $\texttt{init}_L \to q_0$ (reaches $(S_0, R)$ in the color-swapped graph, outcome $W_R$ if $w \in L$ and $D$ if $w \notin L$). Together with $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, this yields `EB-SECOND-WIN` and `EB-NON-LOSING` $\mathsf{EXPTIME}$-completeness.

## 3. Verification Script & Independent Check

- Executed `.venv/bin/python targets/demaine-cs0106019-edge-blocking/verify.py`: exited `0`, printed `PASS` (4/4 full-space vs reachable state-by-state cross-checks, 6/6 targeted adversarial anti-cheat & cyclic tests, 200/200 first-player & 50/50 second-player randomized cyclic ABRMs across 53,096+ reachable states, 9/9 end-to-end multi-symbol ATM inputs with $|V| = 289$).
- AST zero-float check: `0` float constants, `0` `ast.Div` nodes, `0` `float` references.
- Independently ran a scratch naive fixed-point Edge Blocking solver (frozenset-based, no bitmasks, no shared solver code) on additional edge cases: self-looping `EXISTS(q,q)`, `FORALL(q,acc)`, `FORALL(a,a)`, `BRANCH` self-loops, direct `BRANCH -> FLIP01/FLIP10` bit-cheating traps, and vacuous $d=0$ universal/existential ATM states; all matched 100%.
- *(Minor cosmetic note: docstrings in `verify.py` lines 4, 8, 375, 546, 722 cite an older section/lemma numbering shifted by 1 from `PROOF.md`, while the implemented construction matches `PROOF.md` verbatim. Not a mathematical defect.)*
