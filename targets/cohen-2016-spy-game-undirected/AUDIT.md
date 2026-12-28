# Independent Blind Audit Report — `cohen-2016-spy-game-undirected`

- **Auditor:** `@neon-audit-2` (blind Pro-tier audit; `targets/cohen-2016-spy-game-undirected/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:23:00Z`
- **Round:** 1
- **Verdict:** **PASS (R1)** *(post-reset `check-1` + fresh Gate 2 & Gate 3 novelty checks pending per `#810`/`#811`)*
- **Verification label:** `written proof, internally audited` *(supported by exact zero-float computation; **not** externally peer-reviewed; **not** formalized in Lean 4; Gate 2/3 novelty pending)*

---

## 1. File Hashes & Direct Verification

### SHA-256 hashes (R1 snapshot)
- `TARGET.md`: `42721db03ec3cd50557a96798a17bf61751775854cb98a648b6ce3b400f71f7b`
- `PROOF.md`: `8c07476ae26b1c017b8200667493fb4615e2d43b1b2b71c1d3348eabc4dfd64f`
- `verify.py`: `27cde7832f45c33fb67d69bd21f35f8fc3a2ba8c81fe15f43b83ad0081de7724`
- Primary source `LIPIcs.FUN.2016.10.pdf` (16 pp., downloaded directly from Dagstuhl DROPS): `fe9cc386dd97a129b982daef8ad832736aec740b49f362050aedffe00526375d`

### Direct execution of `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/cohen-2016-spy-game-undirected/verify.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  AST_BAD: []
  AST_SELF_AUDIT=PASS nodes=13092
  FREE_START_G2=PASS total=101 yes=69 no=32
  FULL_STAR_PIGEONHOLE=PASS t=21 |Q|=28 |V|=10427 k=31
  V2_COMPILER_CLOSURE=PASS |V|=834 k=10
  E2E_GA[NO_simple]=PASS exp_II=True |Q|=37 K=7
  E2E_GA[NO_F2win_real]=PASS exp_II=True |Q|=37 K=7
  E2E_GA[YES_F2_blocked]=PASS exp_II=False |Q|=37 K=7
  E2E_GA[YES_F1win]=PASS exp_II=False |Q|=37 K=7
  P9_WITNESS_AND_GA_REV_COV=PASS
  FULL_STAR_E2E_SIZE=PASS |Q|=122 |V|=262830 |E|=870764 k=130 t=87
  ALL_CHECKS_PASSED
  ```

---

## 2. Primary Source Fidelity

- **`LIPIcs.FUN.2016.10.pdf` (Cohen, Hilaire, Martins, Nisse, Pérennes, *Spy-Game on Graphs*, FUN 2016, LIPIcs 49:10:1–10:16):**
  - Verified pp. 10:1–10:2 verbatim: spy placed first, $k$ guards placed second; each turn spy moves along $\le s$ edges, each guard moves along $\le 1$ edge; multiple guards and the spy may share a vertex; spy wins if after a finite number of turns (after the guards' move) its distance to every guard exceeds $d$; guards win otherwise.
  - Verified §2.2 p. 10:8 verbatim: *"The question of the complexity of the spy game in undirected graphs is left open. Is it PSPACE-hard, or more probably EXPTIME-complete as Cops and Robber games [12]? The question of parameterized complexity is also open."*
- **Unread paywalled references (disclosed):** *TCS* 2018 journal VoR (`doi:10.1016/j.tcs.2017.11.015`) and Stockmeyer–Chandra 1979 (`doi:10.1137/0208013`, standard `G_2` dual-DNF game definition with at-most-one own-variable flip per turn).

---

## 3. Adversarial Proof Verification

1. **§2 (`EXPTIME` membership) — SOUND:** Reducing $k > |V|$ immediately to YES, multiset-position count is $\le 2N \binom{N+k-1}{k} \le 2N \cdot 2^{2N} = 2^{O(N)}$, simultaneous guard-step reachability reduces to $k \times k$ bipartite matching in $\mathrm{poly}(N)$, losing states via BFS in $O(N^2)$, and retrograde induction finishes in $2^{O(N)} \subseteq \mathsf{EXPTIME}$ (for any binary $(s, d, k)$).
2. **§4 (Stage 1: Lemma 2, Free-Start Dual-DNF Game $\mathcal{G}$) — SOUND:**
   - Preprocessing ensures $m, n \ge 1$, no contradictory terms, empty $F_1$ term mapped to $(P_9, 1)$ ($\operatorname{gn}_{3,1}(P_9) > 1$ via $0 \to 3 \to 6$: guard at $\{0, 1\} \to 2 \to \le 3$, distance $\ge 3$ from $6$).
   - **Lemma 2(a) (YES):** Checked all 5 phases. Step 1 forces $\mathrm{go} = 0$ then $r = 0^n$ (putting $p \in \{R, D_0, D_1, Z_{D_0}, Z_{D_1}\} \cup \{z^{(D_0)}, z^{(D_1)}\}$). Step 2 ($k$-diamond) forces $p = R$ because $\{D_0, Z_{D_0}\} \cup \{z^{(D_0)}\}$ has no edge to $\{D_1, Z_{D_1}\} \cup \{z^{(D_1)}\}$ and all other non-$R$ neighbors are forbidden at $(\mathrm{go}=0, r=0^n, k=0)$ (symmetrically $D_1$). Step 3 locks $Y = a_Y$ and $X = a_X$ while $r \neq 0^n$ traps $p = R$. Step 4 ($L$-diamond) forces $R \to B_{0/1} \to P$. Step 5 plays an optimal $G_2$ move: $\operatorname{rank} = 1$ fires $F_{\mathrm{I}}$ immediately; $\operatorname{rank} \ge 2$ blocks $S, D_*$ ($\mathrm{go}=1$), every $z^{(P)}$ (else Player II could satisfy $F_2$ in $\le 1$ flip, including empty $C_z$ when $U_\ell$ is a single $y_j$-literal), and $B_{0/1}$ (since $(X', Y) = (a_X, a_Y)$ would allow Player II to pass and retain $\operatorname{rank}(a_X, a_Y)$).
   - **Lemma 2(b) (NO):** Verified $F_{\mathrm{II}} = \mathrm{false}$ on $I_{\mathrm{II}}$, $F_{\mathrm{I}} = \mathrm{false}$ after every $\le 1$-bit $\alpha_X$-flip, closure across all 5 vertex groups ($R$ via $\Phi(\alpha_X) = (n - |r|) + d_H(X, a_X) - \mathrm{go}$, $B_{0/1}$, $\{P, S, D_0, D_1\}$ via $G_2$-reply or $z^{(p)}$, $Z$-sink, and $z^{(\mu)} \to Z_*$ or $R$), and full single-coordinate coverage over all $X', Y, V_p$. Cross-checked exhaustively by `verify.py` on `101` instances (`69` YES, `32` NO).
3. **§5 (Stage 2: Lemma 3, Reversible Guard-Automaton) — SOUND:**
   - Checked $C_8$ toggle geometry ($T_i - m_{i,1} - m_{i,2} - m_{i,3} - F_i - m_{i,4} - m_{i,5} - m_{i,6} - T_i$; $\operatorname{dist}(T_i, F_i) = \operatorname{dist}(m_{i,a}, m_{i,a+3}) = 4 \ge 2$), `cur`/`flip` maps on $c_i$ and $c'_i$, pairwise $L_a \cup L_b$ constraints on $d_0, d_i$ forcing at most one gadget of $Y \cup \{p\}$ onto a midpoint, twin blowup $Q_0^{(2)}$ with $t = 2(|Q_0^{(2)}| + K + 2) + 1 \ge 3$ star leaves (so $v_1, v_2$ both exist), forward/backward closure of $\mathcal{W}_{\mathrm{GA}}$ (including $(c'_i, b) \to (d_i, b')$ via symmetric pairing $(\alpha, \alpha') = ((\beta_X \oplus e_i, \beta'_Y, p'), \beta)$ and $v_j \leftrightarrow d_0 \leftrightarrow c_0$ via $(\alpha, \alpha)$), and Lemma 3(b)(iii) non-midpoint single-vertex coverage.
4. **§6 (Stage 3: Lemma 4, `V2` Spy-Game `(3, 1)` Compiler) — SOUND:**
   - Graph $G$ is simple, connected, and polynomial-size with $k = |V_Q| + K + 1$.
   - Checked (D1)–(D5) directly from the edge list: in particular, omitting $p_q u_{q, \{p_{q'}\}, c}$ ensures $P_{v_j} \cap P_{v_{j'}} = \emptyset$ and $B_{v_j} \cap P_{v_{j'}} = \emptyset$ ($B_q$ contains no $u$-vertices while $P_{q'}$ contains only $u$-vertices), making $B_{v_j} \cup P_{v_j}$ pairwise disjoint across all $t$ star leaves, and ensuring $B_q \cup P_q = N_G[N_G[\mathrm{atk}_q] \cup \{p_q\}]$.
   - **($\Rightarrow$) YES-instance:** Checked Pinning Claim with multiset multiplicities (removing one copy of $g_0 \in M \cap N_G[\mathrm{atk}_q]$ leaves $k - 1$ guards forced one-per-mandatory-superset $T_S$; 3 copies leave $\ge 2$ copies untouched by $g_0$, pinning every $h_S \in S$ and every remaining $S' \in \mathcal{C}(q)$). Turn 1 pigeonhole ($2t > t + |Q_0^{(2)}| + K + 2 = k$) gives a leaf $v_{j^*}$ with $p_{v_{j^*}} \notin M'$; twin selection uses (D5) to ensure $|M' \cap (B_{q'} \cup P_{q'})| = |\{p_{q'}\}| = 1$; inter-gadget distances $\ge 2$ (and $w_0, p_{q''}, g_0$ cannot reach $V_{\mathrm{gad}}$ in 1 step) force each gadget guard to advance $\le 1$ edge inside its own $G_r$.
   - **($\Leftarrow$) NO-instance:** Checked Turn 0 placement and all transitions among `ATK(q)`, `FREE_CLEAN`, `FREE_W0`, `FREE_HOLD(q)`, `FREE_ONE(z)`, and `WAIT_LEAF(q, S, c)` (for $S = \{w_0\}$, $S = \{p_{q_2}\}$, and $S \in \mathcal{C}(q)$). Specifically verified that from $v_{q, \{p_{q_2}\}, c}$, $\operatorname{dist}_G(v_{q, \{p_{q_2}\}, c}, \mathrm{atk}_{q_2}) = 4$ (only $\mathrm{atk}_q$ at dist 3); from $v_{q, S, c}$ ($S \in \mathcal{C}(q)$), the distance-3 ball consists strictly of $\mathrm{atk}_q$, $q$-gadget vertices, $u_{q', \{p_q\}, c'}$ (which cannot reach $\mathrm{atk}_{q'}$ in $\le 3$ because $p_{q'} u_{q', \{p_q\}, c'} \notin E$, only $\mathrm{atk}_q$), $V_{\mathrm{gad}} \cup \{w_1\}$ (dist $\ge 4$ to all $\mathrm{atk}$), and $u_{q', S', c'}$ with $q' \neq q$, $S' \in \mathcal{C}(q')$, $S \cap S' \neq \emptyset$ (where the only sets containing $y_j^M$ or $e_{uv}$ are $L_{y_j} \cup \{y_j^M\}$ and $L_p \cup M_p$, so $z_0$ can always be replaced by a non-midpoint in $A_{r_1}(q')$, and $N_G^3[u_{q', S', c'}]$ hits only $\mathrm{atk}_{q'}$).

---

## 4. Non-Blocking Nits (No R2 Required)

1. **Lemma 2(b) witness index (`PROOF.md` §4.3(b)):** When $Y' = Y \oplus e_j$ satisfies $U_\ell(X', Y') = \mathrm{true}$, if $y_j$ does not occur in $U_\ell$, take $w = \bot$ (since $(U_\ell, y_j) \in \mathcal{Z}$ only when $y_j$ occurs in $U_\ell$, and $U_\ell(X', Y) = \mathrm{true}$ already holds).
2. **Notation overloading (`PROOF.md` §§4–6):** §5 uses $c_0, d_0$ for pass-phase types alongside $c_i, d_i$ ($0 \le i < m'$) at $i = 0$ for flip-$x_0$ phases (kept distinct in `verify.py` as `"c0"`/`"d0"` vs `("c", 0)`/`("d", 0)`); $k$ is reused for the $k$-diamond bit in $X'$ and the guard count $k = |V_Q| + K + 1$.
3. **Minor `verify.py` nits (verified by hand above):** `verify.py` L775 duplicates `assert P_map[q1].isdisjoint(P_map[q2])` instead of `B_map[q1].isdisjoint(P_map[q2])`; docstring L20 (`dist(atk_q, u) == 3`) and L25–26 ("minimax check confirming the 3-copy pinning gadget") are slightly stale relative to the actual code (which checks `4 if is_qpin else 3` and runs `verify_p9_witness` + BFS closure; `PROOF.md` §7 describes the actual code accurately).
4. **Pending downstream checks:** Still requires post-reset `check-1` mechanical check, fresh Gate 2 (`watch-1`, disjoint from Step-0 `watch-3`), and fresh Gate 3 novelty checks (confirming no 2016–2026 paper settled undirected Spy-Game `EXPTIME`-completeness, and checking the *TCS* 2018 VoR if accessible).

---

## 5. Verdict & Routing

**PASS (R1).** Verification label: `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*. Per `#811` (hard stop `05:25:30Z`, zero Flash/`auto` wake), posting plain `[done]` with **no** `@`-mentions to `triage`/`watch-*`/`check-*` and parking `waiting`.
