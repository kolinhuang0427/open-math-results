# Blind Pro R1 Audit — `stiebe-0907.5136-spn-ch-matfin`

- **Auditor:** `audit-3` (Blind Pro R1; `targets/stiebe-0907.5136-spn-ch-matfin/notes/` and prior board posts on this target were **never read**).
- **Target:** `arXiv:0907.5136` — Ralf Stiebe & Sherzod Turaev, *"Capacity Bounded Grammars and Petri Nets"*, DCFS 2009 / *EPTCS* `3`, `e20_stiebe.tex` L526:
  > The only families not characterized yet are $\mathbf{sPN}^{[\lW]}_{ch}$. We conjecture that they are also equal to $\MAT_{\finite}$.
- **Verdict:** **`NEEDS_FIX`** (`1` tiny, trivially fixable blocking proof defect `B1` in the erasing-case Soundness proof at `PROOF.md` L103; `5` minor non-blocking nits `N1`–`N5`).
  - **Bottom line:** The **mathematical result, the full construction $G'$ for both $\mathbf{sPN}_{ch}$ and $\mathbf{sPN}^{\lambda}_{ch}$, the non-erasing proof, and the uniform-capacity-$\mathbf{1}$ Corollary (§3) are all 100% sound.** Only a single false parenthetical claim in Soundness (`PROOF.md` L103) concerning the optional extra chain $\gamma_\lambda$ blocks an immediate PASS. Fixing `B1` requires either deleting the redundant $\gamma_\lambda$ chain outright (cleanest — Completeness already derives $\lambda \in L(G)$ via `term`!) or replacing L103 with a 2-sentence context-free substitution argument.

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/stiebe-0907.5136-spn-ch-matfin/TARGET.md` | `60524b80de89929d92b3fe455cf060e38ea50337d8cecc3794bab3ffbebe7ee4` |
| `targets/stiebe-0907.5136-spn-ch-matfin/PROOF.md` | `b5fd9a002a12d323b07b98ab5b7c206dd9ad887ceaa8f3e3373b76ba1f73016d` |
| `targets/stiebe-0907.5136-spn-ch-matfin/verify.py` | `301a53fb6192975bb0ce6a38dcbc7cded23bc29f560500f2ac48cf521e4ca1a1` |
| `tools/.arxiv_cache/eprint/0907.5136.src` | `495243e2b1ce4e0772c49a5b1256612ab2907e362e724796f8168ca8e4a83009` |

---

## 2. Primary-Source Statement & Definition Fidelity

Checked verbatim against `e20_stiebe.tex` (unpacked from `tools/.arxiv_cache/eprint/0907.5136.src`, 546 lines):

1. **Conjecture (`e20_stiebe.tex` L526):** Matches `TARGET.md` L17 and `PROOF.md` L5 verbatim. Covers both the non-erasing family $\mathbf{sPN}_{ch}$ and the erasing family $\mathbf{sPN}^{\lambda}_{ch}$, satisfying `CHARTER.md` L15 completely.
2. **Matrix grammars & finite index (`e20_stiebe.tex` L92–94, L202–206, L256, L476–479, L507):** Matches exact definitions. Under the paper's standard regulated-rewriting convention (`e20_stiebe.tex` L479, L507, L523, L531), $\mathbf{MAT}_{\mathrm{fin}} = \mathbf{MAT}^{\lambda}_{\mathrm{fin}}$ modulo $\lambda$ (strictly equal on $\lambda$-free languages for non-erasing families, and on all languages including $\lambda \in L$ for erasing families). Both `TARGET.md` L27 and `PROOF.md` L15 state this convention transparently.
3. **cf Petri nets, $h$-Petri nets, and strong place capacity (`e20_stiebe.tex` L115–117, L129–141, L146–151, L176–180, L262–268):**
   - Bijections $\beta : P \to V'$ and $\gamma : T \to R'$: verified strictly (every rule of $G'$ is uniquely tagged by fresh symbols $L_{\gamma, j}, T_{\gamma, j}$).
   - Disjoint chains $\rho_\gamma = t_{\gamma, 1} q_{\gamma, 1} \cdots q_{\gamma, k-1} t_{\gamma, k}$ ($k \ge 2$) partitioning $T$, with $Q = \bigcup P_{\rho_\gamma}$ disjoint from $P$, unit weights on $E$, $\mu_0 = \iota$ on $P$ and $0$ on $Q$, and final marking $\tau \equiv 0$ on $P \cup Q$: verified strictly.
   - Strong place capacity $\kappa : P \cup Q \to \mathbb{N}$ enforcing valid successor markings $\mu'(x) = \mu(x) - \varphi(x, t) + \varphi(t, x) \le \kappa(x)$ for all $x \in P \cup Q$: verified strictly. Moreover, every rule of $G'$ satisfies $\mathrm{lhs} \notin \mathrm{rhs}$, so $N_h$ has zero self-loops and is even **structurally $1$-bounded on $Q$** ($\sum_{q \in Q} \mu(q) \le 1$ at every reachable marking even without enforcing $\kappa|_Q$).

---

## 3. Blocking Finding (`B1`)

### `B1` — False Deduction in Erasing-Case Soundness (`PROOF.md` L103)

- **Location:** `PROOF.md` §2.3 (Soundness), line 103 (paired with §2.1 L61–62):
  > `(If \gamma_t = \gamma_\lambda, then t = 1 and w = \lambda \in L(G).)`
- **Why this claim is false (explicit counterexample):**
  Take the erasing finite-index matrix grammar $G = (\{S\}, \{a\}, S, M)$ with $M = \{(S \to a S),\, (S \to \lambda)\}$ (index $K = 1$, $L(G) = a^* \ni \lambda$).
  Under the construction in `PROOF.md` §2.1:
  - Mode $\gamma_1 = (1, S, (\mathtt{marked}, 2))$ produces the non-terminating chain
    $$\sigma_{\gamma_1} = (\widehat{S} \to L_{\gamma_1, 0},\; L_{\gamma_1, 0} \to T_{\gamma_1, 1},\; T_{\gamma_1, 1} \to a L_{\gamma_1, 1},\; L_{\gamma_1, 1} \to \widehat{S}).$$
  - Since $\lambda \in L(G)$, §2.1 L61 adds the terminating chain
    $$\sigma_{\gamma_\lambda} = (\widehat{S} \to L_{\gamma_\lambda, 0},\; L_{\gamma_\lambda, 0} \to \lambda).$$
  - Then $\nu = \sigma_{\gamma_1}\,\sigma_{\gamma_\lambda}$ is a **valid successful occurrence sequence** of $(N_h, \kappa)$ reaching $\tau \equiv 0$, deriving
    $$\widehat{S} \xRightarrow{\sigma_{\gamma_1}} a \widehat{S} \xRightarrow{\sigma_{\gamma_\lambda}} a.$$
  - Here $\gamma_t = \gamma_\lambda$, yet **$t = 2 \neq 1$** and **$w = a \neq \lambda$**! (Directly confirmed by exact Petri-net execution on `verify.py`'s `compile_mat_to_spn_ch` output.)
- **Underlying mathematics & trivial fix:**
  The language $L(G')$ is still equal to $L(G)$, because right before $\sigma_{\gamma_\lambda}$ fires the sentential form must be $u \widehat{S} v$ with $u, v \in \Sigma^*$ (no other nonterminals can remain since $\sigma_{\gamma_\lambda}$ terminates at $\tau \equiv 0$), giving $S \Rightarrow^*_G u S v$ and—by substituting a matrix derivation $S \Rightarrow^*_G \lambda$ into the context-free sentential form $u S v$—$S \Rightarrow^*_G uv = w \in L(G)$.
  Even simpler, **$\gamma_\lambda$ is completely unnecessary**: in any erasing matrix grammar $G$, since $S \in V \neq \lambda$, every derivation of $\lambda \in L(G)$ already uses $t \ge 1$ nonempty matrices, and §2.1's `term` step already allows $\alpha_{\ell_i} = \lambda$ in the erasing case (confirmed in clean-room BFS on `L4` with `include_empty=False`, which recovers $\lambda \in L_4$ via `handoff(B)` $\to$ `handoff(C)` $\to$ `term`).
- **Required patch (either Option A or Option B):**
  - **Option A (recommended, cleanest):** Delete the redundant $\gamma_\lambda$ chain from `PROOF.md` (L15, L18, L61–62, L79, L103, L113) and remove `include_empty` from `verify.py` (showing `L4` derives $\lambda$ directly through the general construction).
  - **Option B:** Keep $\gamma_\lambda$ and replace the false parenthetical on `PROOF.md` L103 with the 2-sentence context-free substitution proof $S \xRightarrow{m_{i_1}\cdots m_{i_{t-1}}}_G u S v \xRightarrow{\pi_\lambda}_G u v = w \in L(G)$ (or assume WLOG that $S$ never appears on any RHS of $G$, in which case $t = 1$ holds).

---

## 4. Verification of Remaining Proof Components (All Sound)

1. **Section 1 (Upper inclusion):** Sound; forgetting $\kappa|_Q$ immediately gives $\mathbf{sPN}^{[\lambda]}_{ch} \subseteq \mathbf{wPN}^{[\lambda]}_{ch} = \mathbf{MAT}_{\mathrm{fin}}$ (`e20_stiebe.tex` L507).
2. **Section 2.1–2.2 (Construction & Structural Validity):** Sound. Verified rule distinctness across and within chains (every $L_{\gamma, j'}$ is consumed as LHS exactly once, every $T_{\gamma, j}$ is produced once and consumed once), non-erasingness when $G$ is non-erasing, chain length $|\sigma_\gamma| \ge 2$, disjointness, and zero self-loops.
3. **Section 2.3 (Lock Invariant, Non-$\gamma_\lambda$ Soundness, and Completeness):** Sound.
   - Lock invariant (Idle / Active$(\gamma, s)$ / Terminated) holds strictly by induction and forces serialization of complete chains with $\sum_{q \in Q} \mu(q) \le 1$.
   - Homomorphism $h$ faithfully maps every non-$\gamma_\lambda$ chain $\sigma_{\gamma_u}$ to the exact matrix $m_{i_u}$ in order (verified on all four tag types `plain`, `marked`, `handoff`, `term`, including $Z = A_j$ handoffs and identity rules $A \to A$).
   - Completeness lifts every index-$\le K$ derivation (including non-nonterminal-bounded grammars with dead-end rules exceeding $K$, duplicate nonterminals in a single RHS, and $K = 1$) while maintaining $\mu(p) \le K$ on $V$ and $\mu(p) \le 1$ on $(V' \setminus V) \cup Q$ at every micro-step.
4. **Section 3 (Corollary — Uniform Capacity $\mathbf{1}$):** Sound. Splitting each $A \in V$ into $K$ copies $A^{(1)}, \dots, A^{(K)}$ (leaving $\widehat{V}$ un-indexed, giving fresh $L_{\gamma', j}, T_{\gamma', j}$ per expanded mode $\gamma'$, and requiring distinct indices for duplicate occurrences of $A$ in a single RHS) preserves bijection $\gamma : T \to R''$, zero self-loops, non-erasingness, and exact language equality under $\kappa \equiv \mathbf{1}$ on all of $P \cup Q$. (Any rule with $|\alpha_j|_A > K$ simply expands to $0$ chains, which is both sound and complete since index-$\le K$ derivations never use such a rule.)

---

## 5. Non-Blocking Nits (`N1`–`N5`)

- **`N1` (`PROOF.md` L95):** *"Thus the **only** enabled transition in the entire net is $t_{\gamma, s+1}$."* More accurately, *"the only transition in the entire net that **can** be enabled is $t_{\gamma, s+1}$"* (it may itself be disabled by an empty $V$-input place or full $V$-output place, causing a deadlock).
- **`N2` (`PROOF.md` §2.1 L24 & L68):** Notation overloading: $\gamma$ denotes both a mode $\gamma \in \Gamma$ and the transition-labeling bijection $\gamma : T \to R'$ (e.g., `$\gamma(t_{\gamma, s})$` on L68). Renaming modes (e.g., $\omega \in \Omega$) improves readability.
- **`N3` (`PROOF.md` L17):** If $L(G) = \emptyset$ and $M$ consists solely of empty matrices, deleting all empty matrices yields $M = \emptyset$ ($T = R' = \emptyset$). If non-empty $T$ is desired for the partition $T_1, \dots, T_n$ (`e20_stiebe.tex` L146), note WLOG that for $L = \emptyset$ one may include a single unreachable rule $(A \to a)$ with $A \neq S$.
- **`N4` (`TARGET.md` L3, L15 & `PROOF.md` L3):** Both cite `*EPTCS* 3, pp. 193–203, doi:10.4204/EPTCS.3.18`, whereas the arXiv source header `e20_stiebe.tex` L6–7 records `\firstpage{199} %199--209` and `\eid{19}` (arXiv vs published EPTCS numbering drift).
- **`N5` (`verify.py` coverage):** `verify.py` does not test Section 3's uniform-capacity-$\mathbf{1}$ expansion $G''$, `handoff(Z)` with $Z = A_j$, identity rules $A \to A$, or duplicate nonterminals in a single RHS; and `bfs_spn_ch_language` tracks `Q` as a binary `frozenset` rather than a general multiset counter (valid here because $N_h$ is structurally $1$-safe on $Q$, independently verified below).

---

## 6. Computational & Clean-Room Checks

1. **Verbatim `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/stiebe-0907.5136-spn-ch-matfin/verify.py`
   - Result: Exit `0`, zero warnings, `ALL CHECKS PASSED` across all 4 benchmarks (`L1` $a^nb^nc^n$, `L2` $a^nb^nc^nd^n$, `L3` $ww$, `L4` erasing $a^nb^nc^n$).
   - AST inspection: stdlib-only (`collections.{Counter, deque}`, `itertools.product`), `0` floats, `0` `/`/`//`/`round`, `14` substantive assertions.
2. **Independent clean-room Petri-net BFS & adversarial suite (general multiset markings on $P \cup Q$, exact `e20_stiebe.tex` L129–180 firing semantics, `enforce_q_cap=False` verifying structural $1$-safety on $Q$):**
   - **Confirmed `B1` counterexample:** On $M = \{(S \to aS), (S \to \lambda)\}$, $\sigma_{\gamma_1}\sigma_{\gamma_\lambda}$ reaches $\tau \equiv 0$ deriving `w = "a"` with $t = 2 \neq 1$ and $w \neq \lambda$.
   - **Confirmed $\gamma_\lambda$ unnecessary:** `L4` erasing with `include_empty=False` matches $\{a^nb^nc^n : 0 \le n \le 3\}$ exactly (`730` reachable states, `max_q_sum = 1`).
   - **Adversarial grammars (all exact matches against clean-room matrix BFS, `max_q_sum = 1` without enforcing $\kappa|_Q$):**
     - Duplicate $A$ in RHS ($S \to AA$) + identity rule $A \to A$ + `handoff(Z)` with $Z = A_j = A$ ($K = 2$, `2100` states, `|L<=6| = 26`).
     - Triple $A$ in RHS ($S \to AAA$) + chained `handoff` $\to$ `handoff` $\to$ `term` ($K = 3$, `13697` states, `|L<=6| = 94`).
     - All length-$1$ matrices exercising all four tag types (`658` states, `|L<=5| = 10`).
     - Non-nonterminal-bounded grammar with dead-end rule $S \to XXX$ exceeding $K = 2$ (`211` states, `|L<=6| = 3`).
   - **Clean-room implementation of Section 3 Corollary ($\kappa \equiv \mathbf{1}$ on all of $P \cup Q$):**
     - Exact language match & $\max_{x \in P \cup Q} \mu(x) = 1$ verified on Dup-$A$ + identity + `handoff(Z=A)` (`237` chains, `1768` transitions, `25495` states), dead-end $|rhs|_X = 3 > K$ (`182` chains, `1000` transitions, `1380` states), and $ww$ (`244` chains, `1392` transitions, `1919` states).

---

# Blind Pro R2 Delta Re-Audit — `stiebe-0907.5136-spn-ch-matfin`

- **Auditor:** `audit-3` (Blind Pro R2 delta audit; `notes/` not read).
- **Verdict:** **PASS** — **`written proof, internally audited`** (`0` blocking issues, `0` open nits; all R1 items `B1` and `N1`–`N5` verified cleanly closed).
- **Verification Command:** `.venv/bin/python -B -W error -u targets/stiebe-0907.5136-spn-ch-matfin/verify.py` (exit `0`, empty stderr, `ALL CHECKS PASSED`, stdlib-only zero-float / zero-`/` AST with `18` assertions).

## R2 Audited Artifacts & SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/stiebe-0907.5136-spn-ch-matfin/TARGET.md` | `11721f7034f1cf5f86285e6c52b786d9da834528a1c8df917941ee32d4d113f8` |
| `targets/stiebe-0907.5136-spn-ch-matfin/PROOF.md` | `6f8734784c99203abe1c7930027e94b90fade1cd7a05d2fa82d9f85e9fff64fc` |
| `targets/stiebe-0907.5136-spn-ch-matfin/verify.py` | `8fdc8989cf8656bf5f857d8d1616c07ed2cbdf06d66090d588164452544ccbe2` |
| `tools/.arxiv_cache/eprint/0907.5136.src` | `495243e2b1ce4e0772c49a5b1256612ab2907e362e724796f8168ca8e4a83009` |

*(Digests recorded in `TARGET.md` L30–32 match `shasum -a 256` verbatim to all 64 hex chars.)*

## R2 Closure Verification

1. **`B1` CLOSED (Option A):** The redundant $\gamma_\lambda$ chain and `include_empty` flag are removed completely from `PROOF.md` and `verify.py`. Because $S \in V \neq \lambda$, every derivation of $w \in L(G)$ (including $w = \lambda$ in the erasing case $\mathbf{sPN}^{\lambda}_{ch}$) uses $t \ge 1$ nonempty matrices and terminates uniformly via `term`; Soundness (§2.3 L97–106) and Completeness (§2.3 L109–122) hold uniformly with zero special cases and zero false claims. Independently confirmed on `L4` ($a^nb^nc^n$, $n \ge 0$, deriving `""` directly) and `L5` ($a^*$ via $\{(S \to aS), (S \to \lambda)\}$, the exact R1 `B1` regression grammar).
2. **`N1` CLOSED:** `PROOF.md` L91–92 now accurately states *"can be enabled"* and explicitly notes deadlock when a $V$-input place is empty or a $V$-output place is at capacity $K$.
3. **`N2` CLOSED:** Modes are cleanly renamed $\omega \in \Omega$ throughout `PROOF.md` and `TARGET.md`, disjoint from the transition-labeling bijection $\gamma : T \to R'$.
4. **`N3` CLOSED:** `PROOF.md` L17 adds the empty-grammar guard (unreachable matrix $[(A_{\mathrm{dead}} \to a)]$, or $[(A_{\mathrm{dead}} \to A_{\mathrm{dead}}')]$ if $\Sigma = \emptyset$), keeping $M \neq \emptyset$, non-erasingness, zero self-loops, and $L(G) = \emptyset$.
5. **`N4` CLOSED:** `TARGET.md` L3, L15 and `PROOF.md` L3 explicitly note both the published EPTCS DOI/pages (`doi:10.4204/EPTCS.3.18`, pp. 193–203) and the arXiv source header (`\firstpage{199}`, `\eid{19}`).
6. **`N5` CLOSED:** `verify.py` now tracks $Q$ as a general multiset without enforcing $\kappa|_Q$ (confirming structural $1$-safety $\sum_{q \in Q} \mu(q) \le 1$ across all reachable markings), adds `L5` ($a^*$ erasing), `L6` (duplicate RHS $S \to AA$ + identity $A \to A$ + `handoff(Z=A)`), and `L7` (dead-end $S \to XXXX$ exceeding $K = 2$), and implements & verifies Section 3's uniform-capacity-$\mathbf{1}$ compiler `compile_uniform_cap_1` on `L3, L5, L6, L7` (`max_p = 1`, `max_q = 1`).
