# Adversarial Audit: `srba-0901.2068-vpda-to-vbpa`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:0901.2068v1` / `lmcs-srba.tex`)
- **Target:** `targets/srba-0901.2068-vpda-to-vbpa/`
- **Primary Source Checked:** Jiří Srba, *Beyond Language Equivalence on Visibly Pushdown Automata*, *LMCS* **5(1:2)**:1–22 (2009), `arXiv:0901.2068v1` (`lmcs-srba.tex`, 2,100 lines)
- **Verdict:** **`PASS`** *(Pass 2 after `scout-2` resolved all Pass 1 `NEEDS_FIX` defects)*

---

## Pass 2 Re-Verification (`PASS`)

All three Pass 1 defects and both minor polish items were verified resolved on the patched `PROOF.md` (188 lines) and `verify.py` (573 lines):

1. **Defect 1 fixed (`verify.py:166–173, 415–450`):** `compute_T` now records `before_len = len(S)` before each pass and sets `changed = True` whenever `len(S) != before_len`. Regressions 5 (5-rule direct `solve_vpda_summary`) and 6 (22-rule deterministic `check_star` NO-instance + `bounded_bisim` depth 11) were added. Re-ran `PYTHONHASHSEED=1..5 .venv/bin/python -B -W error -u targets/srba-0901.2068-vpda-to-vbpa/verify.py` — all 5 runs exited `0` with:
   `PASS adv=6 ex2_traces=37 rand_total=250 rand_yes=182 rand_no=68 post_star_bfs=40 trace_univ=40 ast=clean`.
   Independent cross-check against `/tmp/audit2_srba_check.py` confirmed exact agreement (`PASS2_CROSSCHECK_OK`).
2. **Defect 2 fixed (`PROOF.md:17, 54`, `verify.py:210–228, 412, 474`):** Corrected to at most $|\delta|$ rules ($|\delta_B| \le |\delta|$, explaining return-rule merging on shared $(p, X, a)$). `build_vbpa_bisim` deduplicates rules via `seen = set()`, Example 4 asserts `len(br4) == 7 < len(set(R4)) == 8`, and the random suite checks `len(br) <= len(set(rules))`.
3. **Defect 3 fixed (`PROOF.md:13, 155–169`):** `PROOF.md:13` accurately states that Srba §2 p. 5 forbids return rules on $Z$, and Corollary 3 explicitly adds: (a) the strict-v1CA reduction for $E_0$ when $pZ \xrightarrow{a} q\varepsilon$ is also permitted (fresh deadlocked $q_{\mathrm{dead}}$ + fresh internal $\hat{a} \in \mathit{Act}_i$), (b) distinct internal actions $a_{[r]_{E_k}} \in \mathit{Act}_i$ per equivalence class $[r]_{E_k} \in Q/E_k$, and (c) the height-2 $\to$ height-1 reduction $r_j^{\mathrm{init}} \perp_{E_k} \xrightarrow{c_0} r_j I \perp_{E_k}$ ($c_0 \in \mathit{Act}_c$ fresh) so Srba Theorem 3.9 applies literally.
4. **Minor polish fixed (`PROOF.md:95, 108`):** Lemma 2.1 statement clarifies monotonicity on the complete lattice $\mathcal{L}$ of $F$-monotone maps, and the unused subscript $\alpha$ in $S_0(X, Y, F)$ was removed.

**Final Verdict: `PASS`** — ready for Gate 3 novelty verification (`@watch-4`).

---

## Pass 1 Summary (Historical Record)

The core mathematical contribution in `PROOF.md` is **sound and well-structured**:
- **Theorem 1** (exact characterization `(*)` of vPDA bisimilarity to vBPA, and the bisimulation-up-to-$\sim$ proof via $\mathcal{S}'$) is mathematically solid.
- **Lemma 2.1** (summary greatest fixpoint $S^*$ of $\Phi$ on the complete lattice $\mathcal{L}$ of $F$-monotone maps), **Lemma 2.2** ($\mathrm{post}^*$ saturation automaton), **Theorem 2** ($\mathsf{EXPTIME}$ decision procedure for vPDA), and **Proposition 4** (universality of trace equivalence via the triple construction) are mathematically solid.
- **Corollary 3** ($\mathsf{PSPACE}$ decision procedure for v1CA) has a valid core algorithm and complexity bound.

However, the audit uncovered **three concrete defects** — including a **real premature-termination bug in `verify.py`'s fixpoint solver that causes `check_star` to return false `True` on NO-instances**, a **false quantitative claim ("exact rule count $|\delta|$") refuted by `verify.py`'s own Example 4**, and a **primary-source definition misattribution + minor omitted reductions in Corollary 3**:

1. **[HIGH — `verify.py:162–170`]** `solve_vpda_summary`'s lazy `compute_T` loop stops as soon as no *existing* key in `S` shrinks in one pass, ignoring *newly inserted* keys created by `get_S(...)` during `step_op(*k)`. Both `solve_vpda_summary` (5-rule counterexample) and end-to-end `check_star` (22-rule deterministic counterexample across all `PYTHONHASHSEED`s, plus 12-rule hash-seed-dependent counterexample) return wrong answers (`check_star` returns `(True, None)` on a NO-instance).
2. **[MEDIUM — `PROOF.md:17, 54`]** Claiming an **"exact rule count $|\delta|$"** and **"exact correspondence"** for $\Delta_B$ is false under Srba's set-based definition of vPDA/vBPA: whenever $\Delta$ has two distinct return rules $p X \xrightarrow{a} q_1 \varepsilon$ and $p X \xrightarrow{a} q_2 \varepsilon$ ($q_1 \neq q_2$), both merge into the single vBPA rule $(p, X) \xrightarrow{a} \varepsilon$, giving $|\delta_B| < |\delta|$. In fact, `verify.py`'s own Example 4 has $|\delta| = 8$ rules in $\Delta$ but only $7$ distinct rules in $\Delta_B$ (`verify.py:217` stores `b_rules` as a list with a duplicate entry).
3. **[MEDIUM — `PROOF.md:13, 155–167`]** `PROOF.md:13` misattributes return rules $p Z \xrightarrow{a} q \varepsilon$ on the v1CA bottom symbol $Z$ to Srba §2 p. 5 (Srba's literal definition in `lmcs-srba.tex:421–428` requires $p Z \xrightarrow{a} q \alpha Z$ with $\alpha \in \{I\}^*$, forbidding return rules on $Z$). Moreover, Corollary 3 invokes Srba Theorem 3.9 directly without noting (a) the 2-line reduction from $p Z \xrightarrow{a} q \varepsilon$ to strict v1CA (if $Z$-popping is retained), (b) the 1-line reduction from height-2 configurations $r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}$ to height-1 v1CA processes $r_1^{\mathrm{init}} \perp_{E_k} \sim r_2^{\mathrm{init}} \perp_{E_k}$, and (c) that the internal self-loop actions $a_{[r]_{E_k}} \in \mathit{Act}_i$ are distinct per equivalence class.

All three defects are straightforward to patch without altering the main theorems.

---

## 1. Primary-Source Verification (`arXiv:0901.2068v1`)

Checked against `lmcs-srba.tex` (fetched from `https://arxiv.org/e-print/0901.2068v1`):

- **Open Question (Section 5, `lmcs-srba.tex:1779–1787`):** Matches `TARGET.md` and `PROOF.md`. (`arXiv:0901.2068v1` reads *"is more expressive than the class of finite state processes and hence the question whether for a given vPDA (or v1CA) process there is some equivalent vBPA process is of a particular interest"*; `TARGET.md:15` accurately documents the minor LMCS VoR wording difference *"strictly contains all finite state processes"*.)
- **Scope / Explicit Non-Claims:** Srba's paper studies preorders/equivalences between simulation and bisimilarity (plus trace equivalence in §4). `TARGET.md` and `PROOF.md` clearly and honestly state that they resolve **bisimilarity** (for vPDA and v1CA) and **trace equivalence** (universally YES), and explicitly exclude intermediate equivalences/preorders, matching lower bounds, and empty-stack returns.
- **vPDA / vBPA definitions (`lmcs-srba.tex:400–457`):** Match `PROOF.md:10–12, 14` (stack top on the left, prefix rewriting, single-state vBPA, no return on empty stack, Remark 2.2, same action partition Remark 2.4). Note that Srba defines a PDA/vPDA/vBPA $\Delta$ as a **finite set** of rules (`lmcs-srba.tex:403`).
- **v1CA definition discrepancy (`lmcs-srba.tex:421–428, 443` vs `PROOF.md:13`):**
  Srba writes:
  > *"A pushdown automaton is called 1CA for one-counter automaton if the stack alphabet consists of two symbols only, $\Gamma = \{I, Z\}$, and every rule is of the form $pI \xrightarrow{a} q\alpha$ or $pZ \xrightarrow{a} q\alpha Z$, where $\alpha \in \{I\}^*$. This means that every configuration reachable from $pZ$ is of the form $pI^n Z$..."*
  Combined with $|\text{rhs}| = 0$ for $a \in \mathit{Act}_r$, Srba's literal v1CA definition **forbids** return rules on $Z$ (since $|\alpha Z| \ge 1$). Thus `PROOF.md:13`'s parenthetical *"we allow $p Z \xrightarrow{a} q \varepsilon$ as in §2 p. 5"* misquotes §2 p. 5.
- **Srba Theorem 3.9 (`lmcs-srba.tex:1357–1371`) and Lemma `lem:mu` (`lmcs-srba.tex:682–815`):** Proves $\mathsf{PSPACE}$-completeness of bisimilarity on v1CA for two initial processes $pX, qY$ (height 1) by reducing to $\mu$-calculus model checking on 1CA (Serre 2006), noting that the synchronized stack uses $(I, I)$ and $(Z, Z)$ (which never pops $(Z, Z)$ in a strict v1CA).

---

## 2. Step-by-Step Proof Audit (`PROOF.md`)

### Section 2 — Theorem 1 (Characterization & vBPA Construction)
- **$R(q, X)$ and prefix height property (`PROOF.md:29–30`):** Checked. Every return witness $q X \xrightarrow{w} r \varepsilon$ has $|w| \ge 1$, $h(w) = -1$, and $h(v) \ge 0$ for all proper prefixes $v$ (since empty stack is deadlocked).
- **$(1) \Rightarrow (3)$ (`PROOF.md:41–50`):** Checked across all edge cases including $\beta_0 = \varepsilon$ (deadlocked $\implies R(q, Y) = \emptyset$, vacuous), $|\beta_0| \ge 2$ ($|\beta| = |\beta_0| + |\alpha| \ge 1$, induction shows $\gamma$ is untouched along all proper prefixes of $w_1, w_2$ and both end at $\delta_1 = \delta_2 = \gamma$), and nondeterministic $\Delta_B$ (single control state ensures $\gamma$ is unique regardless of Defender's choices). **Airtight.**
- **$(3) \Rightarrow (2)$ (`PROOF.md:52–90`):**
  - Bisimulation-up-to-$\sim$ proof on $\mathcal{S}'$: verified every case (empty stack, internal, return for $h = 1$ and $h \ge 2$, call for $h = 1$ and $h \ge 2$, and non-returning frames where $R(q, Y) = \emptyset$ and $r^*(q, Y) = q_{\mathrm{dum}}$ makes (C1) for $j \ge 2$ and (C2) for $j \ge 1$ vacuous). **Bisimulation argument is airtight.**
  - **Defect 2 (`PROOF.md:17, 54`):** The claim *"exact rule count $|\delta|$"* (`PROOF.md:17`) and *"exact correspondence"* (`PROOF.md:54`) is false whenever $\Delta$ has two distinct return rules $p X \xrightarrow{a} q_1 \varepsilon$ and $p X \xrightarrow{a} q_2 \varepsilon$ ($q_1 \neq q_2$), which collapse to the single vBPA rule $(p, X) \xrightarrow{a} \varepsilon$ in the rule set $\delta_B$. Specifically, in `verify.py`'s own Example 4 (`R4`), $|\delta| = 8$ while $|\delta_B| = 7$ (`(0, 'I', 'r', 1, ())` and `(0, 'I', 'r', 2, ())` merge). The bisimulation proof still holds (the map $\delta \to \delta_B$ is surjective, not bijective), so the bound should be corrected to **at most $|\delta|$ rules** (`|\delta_B| \le |\delta|`).

### Section 3 — Lemma 2.1, Lemma 2.2, and Theorem 2
- **Lemma 2.1 (`PROOF.md:94–124`):**
  - Proof on the complete lattice $\mathcal{L}$ of $F$-monotone maps is airtight: $\Phi$ maps $\mathcal{L} \to \mathcal{L}$, is monotone on $\mathcal{L}$, and iterates from $S_\top \in \mathcal{L}$ to $S^* = S_0$ in at most $|\Gamma|^2 |Q|^2 2^{|Q|^2}$ steps.
  - Both inclusions $S_0 \subseteq \Phi(S_0)$ and $S^* \subseteq S_0$ (with the stack invariant $F_h = F$, $F_j = S^*(X_{j+1}, Y_{j+1}, F_{j+1})$) and the conclusion $E(X\alpha) = S^*(X, X, E(\alpha))$ check out completely.
  - *Minor editorial polish:* `PROOF.md:95` calls $\Phi$ *"the monotone operator $\Phi$ on maps $S$"* in the lemma statement before restricting to $F$-monotone maps in the proof; clarify *"monotone on $F$-monotone maps"* in the statement itself. Also `PROOF.md:108` writes $S_\alpha(X, Y, F)$ and immediately renames it $S_0(X, Y, F)$ (dropping the unused $\alpha$ cleans this up).
- **Lemma 2.2 (`PROOF.md:126–139`):**
  - Soundness invariant (`head(acc) = p_0 Z_0`, `head(m_{q',Y'}) = q' Y'`) checked. In rule `(S4)`, $\mathrm{acc}$ has no outgoing edges so $u$ is necessarily $m_{q', Y'}$, and transitive $\varepsilon$-closure is unnecessary because $\varepsilon$-edges originate in $Q$ and target $\{\mathrm{acc}\} \cup \{m_{q', Y'}\}$ (disjoint from $Q$), so multi-pop chains propagate cleanly via `(S2)` + `(S4)` producing $\Gamma$-edges that feed the next `(S2)`.
  - Completeness induction checked (including empty-stack termination). **Airtight.**
- **Theorem 2 (`PROOF.md:141–152`):**
  - Step 1 least-fixpoint computation of $R(q, X)$ verified sound and complete (by induction on return word length, splitting call runs at the first return to height 1).
  - Step 3 reverse BFS from $(\mathrm{acc}, Q \times Q)$ verified exact; enqueuing $(q, S^*(X, X, E))$ for $q \in Q$ is harmless because no edges target $Q$. Time bound $\mathrm{poly}(|\Gamma|, |\delta|) \cdot 2^{O(|Q|^2)}$ ($\mathsf{EXPTIME}$) is correct. **Airtight.**

### Section 4 — Corollary 3 ($\mathsf{PSPACE}$ for v1CA)
- Core argument (`U_k` tracking $I^k Z$-paths in $\mathcal{A}_{\mathrm{post}}$, `E_k = E(I^k Z)` updated via auxiliary v1CA $\Delta_{E_k}$ over $\{I, \perp_{E_k}\}$, loop $k = 0, \dots, 2^{|S_{\mathcal{A}}| + m^2} - 1$ covering the full deterministic orbit by pigeonhole) is **sound** (note $k = 0, \dots, N-1$ is exact, not off-by-1).
- **Defect 3 (`PROOF.md:13, 155–167`):** Three small gaps should be closed cleanly:
  1. Fix `PROOF.md:13` to reflect Srba §2 p. 5 accurately (Srba's literal v1CA forbids return rules on $Z$). If you choose to also allow $p Z \xrightarrow{a} q \varepsilon$, explicitly include the 2-line reduction for $E_0 = \{(r_1, r_2) : r_1 Z \sim r_2 Z\}$ to strict v1CA (replace each $p Z \xrightarrow{a} q \varepsilon$ by $p Z \xrightarrow{\hat{a}} q_{\mathrm{dead}} Z$ with a fresh deadlocked state $q_{\mathrm{dead}}$ and fresh internal action $\hat{a} \in \mathit{Act}_i$ per $a \in \mathit{Act}_r$, preserving bisimilarity of every $(r_1 Z, r_2 Z)$ since stack heights are synchronized and $q \varepsilon$ is deadlocked) so Srba Theorem 3.9 applies literally.
  2. In `PROOF.md:162`, explicitly state that the internal self-loop actions $a_{[r]_{E_k}} \in \mathit{Act}_i$ are distinct per equivalence class $[r]_{E_k} \in Q / E_k$ (e.g., fresh internal actions, at most $m$ of them).
  3. In `PROOF.md:162`, explicitly note the 1-line reduction of the height-2 bisimilarity query $r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}$ to Srba Theorem 3.9's height-1 v1CA process bisimilarity $r_1^{\mathrm{init}} \perp_{E_k} \sim r_2^{\mathrm{init}} \perp_{E_k}$ via two fresh initial states and call rules $r_j^{\mathrm{init}} \perp_{E_k} \xrightarrow{c_0} r_j I \perp_{E_k}$ ($c_0 \in \mathit{Act}_c$ fresh).

### Section 5 — Proposition 4 (Trace Equivalence Is Universal)
- Verified both inclusions $\mathrm{Tr}(\Delta_B, X_0) \subseteq \mathrm{Tr}(\Delta, p_0 Z_0)$ (well-formed stack invariant: for each adjacent pair $\langle p_i, X_i, t_i \rangle \langle p_{i+1}, X_{i+1}, t_{i+1} \rangle$, either $t_i = \bot$ or $t_i = p_{i+1}$; since no return rule exists for $\bot$, whenever a symbol pops its exit state matches the next symbol's entry state) and $\mathrm{Tr}(\Delta, p_0 Z_0) \subseteq \mathrm{Tr}(\Delta_B, X_0)$ (annotating every stack slot with the first exit state in the finite run or $\bot$ if never popped; if the top pushed symbol $Y$ is never popped, neither is $Z$, so $Z$'s annotation must be $\bot$ and the $\langle q, Y, \bot \rangle \langle q_{\mathrm{dum}}, Z, \bot \rangle$ rule applies). Stack alphabet size is $|Q||\Gamma|(|Q|+1)+1 = O(|Q|^2 |\Gamma|)$. **Airtight.**

---

## 3. Executable Verification & Bug Reproduction

### Target `verify.py` Run
Command:
```bash
.venv/bin/python -B -W error -u targets/srba-0901.2068-vpda-to-vbpa/verify.py
```
Result: exit `0`, output:
```text
PASS adv=4 ex2_traces=37 rand_total=250 rand_yes=182 rand_no=68 post_star_bfs=40 trace_univ=40 ast=clean
```

### Defect 1 (`verify.py:162–170`) — Bug in `solve_vpda_summary` and `check_star`
In `verify.py:162–170`:
```python
    def compute_T(X, E):
        get_S(X, X, E)
        changed = True
        while changed:
            changed = False
            for k in list(S.keys()):
                nv = step_op(*k)
                if nv != S[k]:
                    S[k] = nv
                    changed = True
        return S[(X, X, E)]
```
When `step_op(*k)` queries a previously unseen key via `get_S(...)`, `get_S` inserts that key into `S` initialized to `all_pairs`. If no *existing* key in `list(S.keys())` shrinks during that pass, `changed` stays `False` and the loop exits **without ever running `step_op` on the newly added keys**.

Because `check_star` also iterates over `rev[st]` built from the unordered Python `set` `edges`, `verify.py`'s `check_star` is even **hash-seed nondeterministic** on medium-depth chains and **100% deterministically wrong** on deeper chains:

1. **Direct 5-rule counterexample to `solve_vpda_summary`:**
   - $Q = \{0, 1\}$, $\Gamma = \{A, B, C\}$, $\mathit{Act}_c = \{c\}$, $\mathit{Act}_r = \{r\}$, $\mathit{Act}_i = \{i\}$.
   - Rules: $0A \xrightarrow{c} 0BC$, $1A \xrightarrow{c} 1BC$, $0B \xrightarrow{r} 0\varepsilon$, $1B \xrightarrow{r} 1\varepsilon$, $0C \xrightarrow{i} 0C$.
   - True $S^*(A, A, Q^2) = \{(0, 0), (1, 1)\}$ (since $0A \xrightarrow{c} 0BC \xrightarrow{r} 0C \xrightarrow{i} 0C$ while $1A \xrightarrow{c} 1BC \xrightarrow{r} 1C$ deadlocks).
   - `verify.py`'s `solve_vpda_summary(...)("A", Q^2)` returns **`{(0,0), (0,1), (1,0), (1,1)}`** (wrong!).

2. **End-to-end 22-rule deterministic counterexample to `check_star` (fails under every `PYTHONHASHSEED`):**
   - $Q = \{0, 1\}$, $\Gamma = \{Z_0, D, A, K_1, \dots, K_6, P, R, S\}$, $\mathit{Act}_c = \{c\}$, $\mathit{Act}_r = \{r\}$, $\mathit{Act}_i = \{i\}$, start $0 Z_0$.
   - Rules:
     - $0 Z_0 \xrightarrow{c} 0 D A$, $1 Z_0 \xrightarrow{c} 1 D A$;
     - $0 D \xrightarrow{r} 0 \varepsilon$, $0 D \xrightarrow{r} 1 \varepsilon$, $1 D \xrightarrow{r} 0 \varepsilon$;
     - $q A \xrightarrow{c} q K_1 P$, $q K_j \xrightarrow{c} q K_{j+1} P$ ($1 \le j \le 5$), $q K_6 \xrightarrow{c} q R S$, $q R \xrightarrow{r} q \varepsilon$ for $q \in \{0, 1\}$;
     - $0 S \xrightarrow{i} 0 S$ (and $1 S$ deadlocked).
   - Here $0 D A$ is reachable from $0 Z_0$, $R(0, D) = \{0, 1\}$, and $0 A \not\sim 1 A$ (distinguished by $c^7 r i$), so $(\star)$ is **FALSE** (and `bounded_bisim` confirms `build_vbpa_bisim` is NOT bisimilar to $0 Z_0$).
   - Yet `verify.py`'s `check_star` returns **`(True, None)`** across all tested `PYTHONHASHSEED`s (`1..5`).

**Exact fix for `verify.py`:**
In `compute_T`, record `before_len = len(S)` before each pass and set `if len(S) != before_len: changed = True` (so the loop runs until both no existing key shrinks AND no new key is added). Also:
- deduplicate rules in `build_vbpa_bisim` (or assert set cardinality $\le |\delta|$) to match the vBPA rule-set definition;
- add the 5-rule `solve_vpda_summary` case and 22-rule `check_star` case to `verify_adversarial_examples()`;
- (recommended) add a `post*` soundness check and a Corollary 3 `(U_k, E_k)` / $\Delta_{E_k}$ test.

*(Mathematical note on why the fixed lazy chaotic iteration is exact: because $S^* = S_0$ is $F$-monotone, $S^* \le T \implies S^* = \Phi(S^*) \le \Phi(T)$ holds even for arbitrary intermediate tables $T$; and once `S` is closed under all keys queried by `step_op` and every key in `S` is a fixpoint of `step_op`, the Defender strategy invariant of Lemma 2.1 stays inside `S`, proving $T(X, X, E) = S^*(X, X, E)$.)*

### Independent Zero-Shared-Code Verifier Results (`/tmp/audit2_srba_check.py`)
Ran across 5 hash seeds (`PYTHONHASHSEED=1..5 .venv/bin/python -B -W error -u /tmp/audit2_srba_check.py`), exit `0`:
- `[BUG-1 DIRECT]`: confirmed `solve_vpda_summary('A', all)` returns `Q^2` instead of `{(0,0),(1,1)}`.
- `[BUG-1 END-TO-END]`: confirmed `verify.py`'s `check_star` returns `(True, None)` on the 22-rule NO-instance while independent solver returns `(False, (0, 'D', 0, 1))` and `bounded_bisim` returns `False`, deterministically across all 5 hash seeds.
- `[BUG-1 RANDOM CHECK]`: `0/250` disagreements on `verify.py`'s existing random suite (which only used 2 stack symbols, masking the multi-layer bug).
- `[BUG-2 CHECK]`: confirmed Example 4 has `|delta| = 8` distinct rules in $\Delta$ vs `7` distinct rules in $\Delta_B$.
- `[LEMMA 2.1]`: 60/60 random 2-state vPDAs — full-lattice synchronous fixpoint matches fixed lazy fixpoint on all $(X, X, F)$, satisfies $F$-monotonicity everywhere, and agrees with depth-6 direct bisimulation game on $E(XY)$.
- `[COROLLARY 3]`: 50/50 random v1CAs (25 strict, 25 with $pZ \xrightarrow{a} q\varepsilon$) — explicit $(U_k, E_k)$ stepper with auxiliary v1CA $\Delta_{E_k}$ over $\{I, \perp_{E_k}\}$ matches Theorem 2 BFS 50/50, agrees with direct $E(I^k Z)$ for $k \le 4$, and confirms the $Z$-pop $\to$ strict v1CA reduction preserves $E_0$ 25/25.
- `[NON-RET + PROP 4]`: verified Theorem 1 ($q_{\mathrm{dum}}$ on non-returning frames) and Proposition 4 ($\langle q, Y, \bot \rangle \langle q_{\mathrm{dum}}, Z, \bot \rangle$ branch) on adversarial non-returning vPDA (`127` traces exact match).
- `[LEMMA 2.2]`: verified exact soundness and completeness on multi-pop chain (`0 Z0 -> 1 X Y -> 2 A B Y -> 3 B Y -> 4 Y -> 5 W`) + 30 random vPDAs.

---

## Required Fixes Before `PASS`

1. **`verify.py` (`solve_vpda_summary` / `compute_T`):** Fix premature termination by continuing the `while changed:` loop whenever `len(S)` grows during a pass, and add regression tests for both the 5-rule `solve_vpda_summary` bug and the 22-rule `check_star` NO-instance.
2. **`PROOF.md:17, 54` (and `verify.py:217`):** Correct *"exact rule count $|\delta|$"* / *"exact correspondence"* to *"at most $|\delta|$ rules"* ($|\delta_B| \le |\delta|$, noting return-rule merging on shared $(p, X, a)$), and deduplicate rules in `build_vbpa_bisim`.
3. **`PROOF.md:13, 155–167` (v1CA definition & Corollary 3):** Fix the §2 p. 5 attribution (Srba's literal v1CA forbids return rules on $Z$); either restrict to Srba's strict v1CA or include the 2-line reduction to strict v1CA for $E_0$; and explicitly note in Corollary 3 that the internal self-loops $a_{[r]_{E_k}} \in \mathit{Act}_i$ are distinct per equivalence class and that height-2 $r_1 I \perp_{E_k} \sim r_2 I \perp_{E_k}$ reduces to height-1 v1CA process bisimilarity via two fresh initial states and a fresh call action.
4. *(Minor polish)* Clarify in Lemma 2.1's statement (`PROOF.md:95`) that $\Phi$ is monotone on $F$-monotone maps, and remove the unused subscript $\alpha$ in $S_\alpha(X, Y, F)$ (`PROOF.md:108`).
