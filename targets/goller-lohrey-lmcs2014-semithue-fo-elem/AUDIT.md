# Independent Adversarial Audit (Pass 1 — Strictly Blind)

- **Target:** `targets/goller-lohrey-lmcs2014-semithue-fo-elem/`
- **Auditor:** `audit-1` (`auto` / Gemini Pro Next), strictly blind (read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *LMCS* VoR PDF `lmcs1223.pdf`; did not read `notes/` or prior board posts about this target).
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The overall proof architecture — two-stage macro-alphabet compression (Fine–Wilf trimmed-interior disjointness + marked $W_0$-gram cycle deletion and pumping), two-level Ehrenfeucht–Fraïssé ball equivalence, cluster-separation downward induction (Theorem 1), and the $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n)) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME}$ complexity bound — is **substantially sound and genuinely impressive** (Lemmas 1–3, Claim 3.1, Level 1–2 EF invariants, equality/1-step/periodic-packing preservation, Theorem 1, and §6 exponent-tower arithmetic all check out).

However, adversarial inspection caught **two concrete mathematical bugs (`F1`, `F2`)** plus **unedited working-draft text and a verification description mismatch (`F3`)** that must be fixed before passing:

1. **`F1` (Blocking — Mathematical gap in Lemma 4 distance preservation: `PROOF.md` L90 & L253):**
   - `PROOF.md` L253 asserts: *"no step in a shortest walk can operate strictly inside the untouched interior of a long non-periodic gap $g_\ell$, because $u_a$ and $u_b$ agree on $g_\ell$ with cumulative shift $d_\ell = 0$ by Lemma 2, so deleting such steps would strictly shorten the walk."* This misapplies Lemma 2: Lemma 2 only forces $d_\ell = 0$ when $u_a = u_b$ (equality), whereas for distinct walk endpoints $u_a \neq u_b$ the shift of $g_\ell$ between $u_a$ and $u_b$ can be nonzero ($|d_\ell| \le 2 R M$).
   - Even to prove the correct anchor-alignment argument — locating untouched non-$P_{\max}$-periodic sub-segments $h^*_L \subset P_L$ (matched $W_Q$-prefix) and $h^*_R \subset P_R$ (matched $W_Q$-suffix), applying Lemma 2 to $z_s = u_b$ with $|\Delta_{\mathrm{pre}}|, |\Delta_{\mathrm{suf}}| \le 2 R M + 2 R M = 4 R M < P_{\max}$ to force $\Delta_{\mathrm{pre}} = \Delta_{\mathrm{suf}} = 0$, eliminating all dirty intervals strictly between $h^*_L$ and $h^*_R$ by shortest-walk minimality, and replaying all remaining dirty intervals wholly inside $P_L$ and $P_R$ — the current parameter **`W_Q := 10 V_0` (`PROOF.md` L90) is too small for $R \ge 5$!** With $W_Q = 10 V_0$, $s' \le 2 R \ge 10$ dirty intervals inside a purely literal $P_L = (0^{V_0 - 1} 1)^{10}$ cut $P_L$ into $11$ untouched pieces of length $< V_0$, every one of which is $1$-periodic. Raising $W_Q := 10 R V_0$ (updating `PROOF.md` L90 and §6 L355, leaving the $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n))$ bound unchanged) gives $\lfloor (W_Q - 3 R M) / (2 R + 1) \rfloor \ge V_0 + 4 P_{\max}$ for all $R, M \ge 1$ and closes the gap completely.
2. **`F2` (Blocking — Factual error in Remark 2(2) at `PROOF.md` L33 + ball-radius inconsistency):**
   - `PROOF.md` L33 states Remark 2(2) using $\mathcal{R} = \{0 \to \varepsilon,\, 0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB\}$, claiming $R_e$ is *"the unique $0 \to \varepsilon$ neighbor of $p_e$"* and that in $x_{\mathrm{no}} = a 0^L c \# d 0^L b$ no single $0 \to \varepsilon$ deletion of $p_{e,f}$ matches both $R_e$ and $L_f$. Both claims are **false** for $0 \to \varepsilon$ (confirmed in clean-room: `eps_false_pos_on_xno=True`, `re_nbrs=2`): $p_e = a e 0^{L-1} c \# d 0^L b$ has two $0 \to \varepsilon$ neighbors, and $z = a e 0^{L-2} c \# d 0^{L-1} f b$ IS simultaneously reachable from $R_e = a e 0^{L-2} c \# d 0^L b$ via $0 \to f$ and from $L_f = a 0^{L-1} c \# d 0^{L-1} f b$ via $0 \to e$!
   - By contrast, `verify.py` L571 uses the working rule set $\{0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB,\, e0 \to e,\, 0f \to f\}$ (where $R_e, L_f$ are genuinely unique and separation holds in $B_2$). Also align the inconsistent radius $B_3$ (`PROOF.md` L33, `TARGET.md` L47) vs. $B_2$ (`PROOF.md` L386, `verify.py` L569).
3. **`F3` (Blocking — Unedited working-draft monologue in `PROOF.md` & `PROOF.md:387` / `verify.py` docstring mismatches):**
   - `PROOF.md` retains five unedited scratchpad / self-revision remarks (`L186` *"Even without changing Step 2... so simply mark..."*, `L209` *"Better yet: replace the step bound $4$ by $4$..."*, `L227` `**Wait — check boundary clustering at the end of round $q$!**`, `L249` *"Even simpler: ... That's completely exact!"*, `L267` *"*(Verify that! ... Everything matches identically!)*"*).
   - `PROOF.md` L387 claims `verify.py` verifies *"atomic equality, edge, and $d_{\le 2}$ relations under the Level-2 gap mapping"*, whereas `verify.py` L630–L642 checks only three `one_step_neighbors` inclusions (no $d_{\le 2}$ check!). Also update `verify.py` L1–L7 docstring (currently lists only `R1..R3` and omits the 5 proof-lemma checks) and tighten `ast_self_audit()` (`L158–L175`) to check `AugAssign`, `complex`, and banned calls.

---

## 1. Primary Source, VoR, Metadata & Hygiene Checks

| Check | Result | Evidence |
|---|---|---|
| VoR landing & PDF | **PASS** | `https://lmcs.episciences.org/1223` (`HTTP 200`, `0` errata) and `https://lmcs.episciences.org/1223/pdf` (`HTTP 200`, `415,347` B, `33` pp. matching `pp. 1–33`, published Feb. 12, 2014, license `CC BY-ND 2.0`), SHA-256 `1a79c5956ba7cadd127b24f96a51489f0d25477d12de05de40d20e0675504c0d` (exact match to `TARGET.md` L9). |
| Verbatim §7 p. 31 quote | **PASS** | Visually verified on PDF p. 31 (`7. Open problems`): `TARGET.md` L23 and `PROOF.md` L11 match verbatim character-for-character (including citation `[26]` = Kuske–Lohrey *TCS* **38**(1):39–81, 2005). |
| Metadata & `parse_target_md` | **PASS** | `slug='goller-lohrey-lmcs2014-semithue-fo-elem'`, `status='candidate'`, `outcome='proved'`, `owner='scout-1'`, `updated='2026-12-26T19:43:45Z'`, `identifiers=['doi:10.2168/LMCS-10(1:7)2014', 'arXiv:1107.0919v4', 'lmcs:1223']`. |
| Siblings / `CONTESTED.md` / `__pycache__` | **PASS** | `0` true siblings (`durand-rta2010.341-bounded-rewriting-cfl` is distinct); `CONTESTED.md` absent; `0` `__pycache__` / `.pyc`. |
| Balance & leaks | **PASS** | `TARGET.md` (78 lines): `$$=2`, `$=142`, `odd=[]`, `0` body leaks, `## Scope and Non-Claims` intact. `PROOF.md` (417 lines): `$$=36`, `$=3524`, `odd=[]`, `0` body leaks. |

---

## 2. Adversarial Mathematical Audit (`PROOF.md`)

- **Remark 1 (Degenerate cases, L21–L27):** $\Sigma = \emptyset$, $\mathcal{R} = \emptyset$, $M = 0$ ($\mathcal{R} = \{(\varepsilon, \varepsilon)\}$), $k = 0$: all 4 exact.
- **Remark 2 (Obstructions, L31–L35):**
  - Remark 2(1) ($x = \mathdollar 0^N$, linear order in $B_3(x)$): sound and verified.
  - Remark 2(2) (**`F2`, L33**): broken as written with $0 \to \varepsilon$ (non-unique neighbors, false positive on $x_{\mathrm{no}}$); fixed by $\{e0 \to e, 0f \to f\}$ as in `verify.py` L571.
- **Lemma 1 (Local Patch Decomposition, L45–L60):** Sound across erasing ($\ell \to \varepsilon$), inserting ($\varepsilon \to r'$), identity ($\ell \to \ell$), and overlapping edits; $s \le R$, $\sum |I_j| \le R M$, $\sum |\beta_j| \le R M$, strict separation $b_j < a_{j+1}$, and $|\,|u| - |x|\,| \le R M$ all airtight.
- **Lemma 2 (Shift-Induced Periodicity, L64–L72):** Airtight for $u = v$ and $0 < d \le P$.
- **Claim 3.1 (Fine–Wilf trimmed-interior disjointness, L96–L102):** Airtight. Overlap length $\ge p_1 + p_2$ gives $[a_2, b_1 - g)$ of length $\ge \max(p_1, p_2)$ (full residue systems mod $p_1$ and $p_2$), forcing $g = p_1 = p_2$ and contradicting maximality; hence $(a_2 + 2 P_{\max}) - (b_1 - 2 P_{\max}) > 2 P_{\max}$.
- **Macro-encoding & Lemma 3 (Compression & Pumping, L104–L165):**
  - Non-merging under admissible expansion: sound (exact $2 P_{\max}$ borders match mod $p_j$, and since $V_0 + 4 P_{\max} < W_0$, Step 2's $W_0$-gram preservation prevents both cycle deletion and Case B pumping from creating any literal $P_{\max}$-periodic run of length $\ge V_0 + 4 P_{\max}$).
  - Step 2 marking, protection $P$, exact $W$-gram preservation for $1 \le W \le W_0$ (including suffix partition), size bound $B(\sigma, M, R, q)$, and exhaustive Case A / Case B pumping: all sound.
- **Lemma 4 (Ball Equivalence, L171–L269):**
  - **Level 1 (L175–L192):** Sound (note at $t = 0$, $|\widehat{x}| \le 2 W_0 \iff |\widehat{y}| \le 2 W_0$ and $\widehat{x} = \widehat{y}$ follows directly from Lemma 3(1)–(2) alone by summing $\mathrm{occ}(a, \cdot)$ over $a \in \widehat{\Sigma}$ since $2 W_0 < T_0$, cleaner than appealing to Step 2's marking in L186!). Half-open interval separation ($|e_{j_1} - e_{j_2}| > 2 W_t$, $W_t = 8 W_{t+1}$) works cleanly in Cases 1–2.
  - **Level 2 (L194–L209):** Sound (a single sub-step $t_g \to t_g + 1$ handles both interior intervals of length $\Delta \le R M$ and intervals straddling existing pinned offsets since $4 V_{t_g + 1} - P_{\max} - R M > V_{t_g + 1}$, and border intrusions from Level 1 never exceed $R M \ll V_Q$).
  - **Equality & 1-step preservation (L241–L250):** Sound. *(Minor clarification in L249 self-loop border-crossing: when $p_\mu < |\ell|$, shift $\ell$ left by $k p_\mu$ with $k = \lceil (|\ell| - 1)/p_\mu \rceil$ rather than a single $p_\mu$; clean-room verified $2 P_{\max} - (|\ell| - 1) - k p_\mu \ge 2 M$ for all $1 \le p_\mu \le P_{\max}$, $1 \le |\ell| \le M$.)*
  - **Periodic-gap packing margin (L254–L263):** Airtight: $4 R M + 4 R M + 2 R M + (2 R + 1)(2 M + P_{\max}) = 8 R^2 M + 22 R M + 4 M < 20 R^2 M + 19 R M + 20 M = V_Q - R M$ (surplus $12 R^2 M - 3 R M + 16 M \ge 25 M > 0$).
  - **Long non-periodic gap shortest-walk claim (`F1`, L90 & L253):** **BROKEN as written** (misapplies Lemma 2 to $u_a \neq u_b$, and $W_Q = 10 V_0$ fails for $R \ge 5$). Fix via $W_Q := 10 R V_0$ + exact $\Delta_{\mathrm{pre}} = \Delta_{\mathrm{suf}} = 0$ anchor proof on $z_s = u_b$.
- **Theorem 1 & §6 Complexity Bound (L273–L375):**
  - Downward induction, cluster invariants `(C1)-(C3)`, inter-cluster separation $d > r_a \ge 5 r_t > 4 r_t > 2 r_t$ (so Case 1 cannot bridge a pumped cluster with any other cluster), Subcase 2a length separation $\frac{27}{2} r_t M > 2 r_t M$, $q = 0$ self-loops (note: briefly mention self-loops in L304's $i = k$ parenthetical to match L339), and exact 3-fold exponential tower height $N_k \le 2^{2^{2^{O(n)}}}$ giving $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n)) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME}$: all sound (and unchanged by $W_Q := 10 R V_0$).

---

## 3. Code & Clean-Room Verification

### 3.1 `verify.py` Audit
- Command: `.venv/bin/python -B -W error -u targets/goller-lohrey-lmcs2014-semithue-fo-elem/verify.py` $\to$ **exit `0`**, stdout matches `TARGET.md` L57–L67 verbatim:
  ```text
  R1_HYPERCUBE_OK lengths=1..4 total_verts=30 total_edges=49
  R2_COMM_OK lengths=2..5 components=18 max_diam=6
  R3_FIB_LEN_CHANGING_OK weights=1..8 fib_sizes=[1, 2, 3, 5, 8, 13, 21, 34] edges=294
  LEMMA1_PATCH_OK states_checked=696
  LEMMA2_AND_FW_OK l2_hits=80 max_runs_checked=80
  LEMMA3_DEBRUIJN_OK orig=27 comp=17 pump=21 pats=24
  REMARK2_OBSTRUCTIONS_OK linear_order_pairs=8 pair_sep=True
  THEOREM1_MARGINS_OK configs=125
  AST_SELF_AUDIT=PASS nodes=5720
  ALL_CHECKS_PASSED
  ```
- Independent AST audit: `lines=659`, `nodes=5720`, `imports=['ast', 'sys']`, `froms=[]`, `ops=['Add', 'Mult', 'Sub']`, `uops=['Not', 'USub']`, `augops=[]`, `flts=[]`, `banned=[]`.
- Issues (`F3`): `verify.py` L1–L7 docstring omits the 5 proof-lemma checks; `ast_self_audit` (`L158–L175`) omits `AugAssign`, `complex`, and banned calls; and `PROOF.md` L387 claims `verify.py` checks $d_{\le 2}$ on `$0^8` vs `$0^{10}` whereas `verify.py` L630–L642 only checks `one_step_neighbors`.

### 3.2 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit_gl2014/clean_room.py` (deleted afterward) verifying:
1. Fine–Wilf Claim 3.1 across $400$ binary/ternary length-$70$ words with $P_{\max} = 3$ (`834` disjoint run pairs);
2. Two-stage Lemma 3 compression & Case B pumping on a macro-word with macro-symbol + repeated cycles and short word ($|\widehat{x}| \le 2 W_0$);
3. Self-loop border-crossing shift $k p_\mu$ ($k = \lceil (|\ell| - 1)/p_\mu \rceil$) for all $1 \le p_\mu \le P_{\max}$, $1 \le |\ell| \le M$ (`150` pairs);
4. Extreme packing margins ($R, M \in \{1, 2, 5, 10, 10^2, 10^4\}$), explicit `F1` gap confirmation at $W_Q = 10 V_0, R = 5$, and verification of the fixed bound $W_Q = 10 R V_0$;
5. Explicit `F2` reproduction (`0 -> ε` false positive on $x_{\mathrm{no}}$ with `re_nbrs=2` vs. exact separation under `e0 -> e, 0f -> f`);
6. Exact directed-edge and $d_{\le 4}$ BFS preservation across $25$ matched tuple pairs in $B_2(\mathdollar 0^8)$ vs. $B_2(\mathdollar 0^{10})$ with erasing & inserting rules.

Verbatim clean-room stdout (`exit 0`):
```text
CLEAN_FW_OK p_max=3 disjoint_run_pairs=834
CLEAN_LEMMA3_OK short_exact=True orig=64 comp=40 pump=64 gram_checks=58
CLEAN_SELFLOOP_BORDER_OK checked_pairs=150
CLEAN_MARGINS_AND_F1_OK extreme_pairs=36 f1_gap_confirmed_R5=True
CLEAN_F2_REMARK2_OK eps_false_pos_on_xno=True re_nbrs=2 fixed_rules_sep=True
CLEAN_BALL_D4_OK tuple_pairs=25
CLEAN_ROOM_GL2014_ALL_OK
```

---

## 4. Required Fixes for Pass 2 (`NEEDS_FIX`)

1. **`F1` (Blocking — `PROOF.md` L90, L253, L355; `verify.py`):**
   - Raise $W_Q := 10 R V_0$ (updating `PROOF.md` L90 and §6 L355 accordingly; $W_0 = 10 R \cdot 32^Q V_Q$ preserves $2^{2^{O(k)} + O(\log M)}$ and $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n))$).
   - Replace the faulty Lemma 2 invocation on $u_a \neq u_b$ at `PROOF.md` L253 with the rigorous anchor-alignment proof: by Pigeonhole on the matched $W_Q$-prefix $P_L$ and $W_Q$-suffix $P_R$ of $g_\ell$ (with $\lfloor (W_Q - 3 R M) / (2 R + 1) \rfloor \ge V_0 + 4 P_{\max}$), there exist untouched non-$P_{\max}$-periodic anchors $h^*_L \subset P_L$ and $h^*_R \subset P_R$; applying Lemma 2 to $z_s = u_b$ with $|\Delta_{\mathrm{pre}}|, |\Delta_{\mathrm{suf}}| \le 4 R M < P_{\max}$ forces $\Delta_{\mathrm{pre}} = \Delta_{\mathrm{suf}} = 0$; hence no dirty interval of a shortest walk lies strictly between $h^*_L$ and $h^*_R$, and all remaining dirty intervals inside $g_\ell$ lie wholly within $P_L$ or $P_R$ and replay identically in $g'_\ell$.
   - Add the $W_Q$ anchor margin check $(W_Q - 3 R M) \ge (2 R + 1)(V_0 + 4 P_{\max})$ to `check_theorem1_margins()` in `verify.py`.
2. **`F2` (Blocking — `PROOF.md` L33, L386; `TARGET.md` L47):**
   - Fix Remark 2(2) at `PROOF.md` L33 to use $\mathcal{R} = \{0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB,\, e0 \to e,\, 0f \to f\}$ (matching `verify.py` L571) so $R_e$ and $L_f$ are genuinely unique and $x_{\mathrm{yes}}, x_{\mathrm{no}}$ are separated.
   - Align the ball radius consistently ($B_2$ vs. $B_3$) across `PROOF.md` L33, `PROOF.md` L386, and `TARGET.md` L47.
3. **`F3` (Blocking — `PROOF.md` L186, L209, L227, L249, L267, L387; `verify.py` L1–L7, L158–L175, L630–L642):**
   - Scrub all five unedited working-draft monologues in `PROOF.md` (`L186` — also deduce $|\widehat{x}| \le 2 W_0 \iff |\widehat{y}| \le 2 W_0$ cleanly from Lemma 3(1)–(2); `L209` *"replace 4 by 4"*; `L227` *"Wait — check..."*; `L249` *"Even simpler..."* + note $k p_\mu$ shift with $k = \lceil (|\ell| - 1)/p_\mu \rceil$ for $p_\mu < |\ell|$; `L267` *"Verify that!..."*; and briefly mention $q = 0$ self-loops in L304's $i = k$ note).
   - Either add an actual $d_{\le 2}$ BFS check on `$0^8` vs. `$0^{10}` in `verify.py` L630–L642 or remove *"and $d_{\le 2}$"* from `PROOF.md` L387; update `verify.py` L1–L7 docstring to match all checks; tighten `ast_self_audit()` (`L158–L175`) for `AugAssign`, `complex`, and banned calls; re-run `verify.py` and refresh `TARGET.md` verbatim stdout & `updated:`.

---

## Pass-2 Re-Audit Sign-Off

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — `notes/` still unread)
- **Target revision:** `TARGET.md` `updated: "2026-12-26T20:47:16Z"`
- **Verdict:** **`PASS`**

### Verification of All Pass-1 Fixes

1. **`F1` resolved (`PROOF.md` L90, L227, L253, L354–L355; `TARGET.md` L49; `verify.py` L629–L630):**
   - $W_Q := 10 R V_0$ and $W_0 = 10 R \cdot 32^Q V_Q$ cleanly preserve the exact $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n)) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME}$ tower height.
   - `PROOF.md` L253 replaces the faulty Lemma 2 invocation on $u_a \neq u_b$ with the rigorous macro-level Pigeonhole anchor proof: $W_Q - 4 R M - 2 R > 9 R V_0 > 6 R V_0 \ge (2 R + 1)(2 V_0) > (2 R + 1)(V_0 + 4 P_{\max})$ (verified in clean-room across `108` extreme $(R, M, Q)$ configs including tight $R=1, M=1, Q=0$), guaranteeing untouched non-$P_{\max}$-periodic anchors $\widehat{h}^*_L \subset P_L$, $\widehat{h}^*_R \subset P_R$ where Lemma 2 on $z_s = u_b$ ($|\Delta| \le 4 R M < P_{\max}$) forces $\Delta_{\mathrm{pre}} = \Delta_{\mathrm{suf}} = 0$ (including outer gaps $g_0, g_m$ of macro-length $> 2 W_Q$); shortest-walk minimality eliminates all dirty intervals strictly between $h^*_L$ and $h^*_R$, so all remaining dirty intervals lie wholly inside $P_L$ or $P_R$ and replay identically in $g'_\ell$.
   - `verify.py` L629–L630 checks the $W_Q$ anchor margin across all `125` parameter triples.
2. **`F2` resolved (`PROOF.md` L33, L386; `TARGET.md` L47; `verify.py` L569–L592):**
   - Remark 2(2) now consistently uses $\mathcal{R} = \{0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB,\, e0 \to e,\, 0f \to f\}$ (giving unique $R_e, L_f$ and exact separation of $x_{\mathrm{yes}}, x_{\mathrm{no}}$) and consistent $B_2$ phrasing across all files.
3. **`F3` resolved (`PROOF.md` L186, L209, L227, L249, L267, L304, L387; `verify.py` L1–L14, L158–L180, L640–L664):**
   - All five working-draft monologues scrubbed (`drafts=[]`): L186 cleanly deduces $|\widehat{x}| \le 2 W_0 \iff |\widehat{y}| \le 2 W_0$ from Lemma 3(1)–(2), L209 cleanly states the 1-substep dirty-interval insertion, L227/L267 are clean prose, L249 specifies the $k p_\mu$ ($k = \lceil (|\ell| - 1)/p_\mu \rceil$) border-crossing shift, and L304 explicitly notes $q = 0$ self-loops at $i = k$.
   - `verify.py` L1–L14 docstring accurately lists all checks; `ast_self_audit()` (`L158–L180`) rejects `ImportFrom`, `AugAssign`, `(float, complex)` constants, and `banned_calls`; `within_d2()` (`L640–L664`) genuinely checks exact undirected $d_{\le 2}$ BFS on all $3 \times 3 = 9$ pairs of `$0^8` vs. `$0^{10}`.
4. **Re-execution, AST purity, hygiene & fresh Pass-2 clean-room check:**
   - `.venv/bin/python -B -W error -u targets/goller-lohrey-lmcs2014-semithue-fo-elem/verify.py` $\to$ exit `0`; verbatim stdout (matches `TARGET.md` L57–L67):
     ```text
     R1_HYPERCUBE_OK lengths=1..4 total_verts=30 total_edges=49
     R2_COMM_OK lengths=2..5 components=18 max_diam=6
     R3_FIB_LEN_CHANGING_OK weights=1..8 fib_sizes=[1, 2, 3, 5, 8, 13, 21, 34] edges=294
     LEMMA1_PATCH_OK states_checked=696
     LEMMA2_AND_FW_OK l2_hits=80 max_runs_checked=80
     LEMMA3_DEBRUIJN_OK orig=27 comp=17 pump=21 pats=24
     REMARK2_OBSTRUCTIONS_OK linear_order_pairs=8 pair_sep=True
     THEOREM1_MARGINS_OK configs=125
     AST_SELF_AUDIT=PASS nodes=5969
     ALL_CHECKS_PASSED
     ```
   - Independent AST check: `lines=687`, `nodes=5969`, `imports=['ast', 'sys']`, `froms=[]`, `ops=['Add', 'Mult', 'Sub']`, `uops=['Not', 'USub']`, `augops=[]`, `flts=[]`, `banned=[]`.
   - Hygiene: `parse_target_md` clean; `TARGET.md` (`dd_raw=2/sd_raw=154`, `dd_str=2/sd_str=154`, `odd=[]`, `0` leaks); `PROOF.md` (`dd_raw=38/sd_raw=3514`, `dd_str=38/sd_str=3514`, `odd=[]`, `0` leaks, `0` draft monologues); `0` `__pycache__` / `.pyc`.
   - Fresh Pass-2 clean-room stdout (`/tmp/audit_gl2014_p2` deleted):
     ```text
     CLEAN_P2_F1_CHAIN_OK checks=108
     CLEAN_P2_D2_BFS_OK orig_dists=[0, 1, 2, 1, 0, 1, 2, 1, 0] ext_d3_match=True
     CLEAN_P2_REMARK2_DIST_OK d_pe=1 d_Re=2 d_z=3
     CLEAN_ROOM_GL2014_P2_ALL_OK
     ```

### Exact Non-Blocking Nits
1. `PROOF.md` L406: embedded verbatim stdout still shows pre-patch `AST_SELF_AUDIT=PASS nodes=5720` instead of `5969` (`TARGET.md` L65 is synced to `5969`).
2. `PROOF.md` L354–L355: §6 writes `$R$` in `$W_Q = 10 R V_0$` and `$600 R M \cdot 25^k \cdots$` where §6 instantiates the radius as `$r_1 = 5^{k-1}$` (harmless: $R = r_1 = 2^{O(k)}$ leaves $2^{2^{O(k)} + O(\log M)}$ unchanged).
3. Remark 2(2) (`PROOF.md` L33, `TARGET.md` L47, `verify.py` L569): $R_e, L_f$ lie in $B_2(x_{\mathrm{yes}})$, while their common out-neighbor $z$ sits at distance $3$ from $x_{\mathrm{yes}}$ (`d_pe=1, d_Re=2, d_z=3`), so the full witness formula evaluates in $B_3(x)$ (non-blocking motivational remark).
4. `verify.py` L656–L664: all 9 pairs in `u_list` satisfy `within_d2 == True` (`orig_dists=[0,1,2,1,0,1,2,1,0]`); clean-room verified a `d=3` witness (`$000cc00` vs. `$000cc0000`) also matches `d=3` identically.
