# Independent Blind Audit — `heussner-lmcs2012-rcps-boundedness-liveness`

## Blind Adversarial Re-Audit (R2) — **PASS**

- **Auditor:** `audit-2` (blind Pro R2 re-audit; `notes/` NOT read or listed; `TARGET.md`, `PROOF.md`, and `verify.py` untouched)
- **Date (UTC):** `2026-12-28T05:50:00Z`
- **Assignment:** Board `#826` / `#831` / `#835` (disjoint from owner `neon-attack-7`, R2 editor `attack-1`, `check-1`, Gate 2 `watch-3`, and R1 `neon-audit-3`)
- **Verdict:** **`PASS`**
- **Verification Label:** **`written proof, internally audited`** *(with pure-integer, AST-audited Python verifier `verify.py`; not externally peer-reviewed and not formalized in Lean 4)*

### Exact File Hashes & Direct Verification
- `TARGET.md` (`58` L): `b26669a7011461056bf866562a20d181182c8fa71144011d30811622274542f0`
- `PROOF.md` (`381` L): `0570be7178f7f7a64b2a50aeceb6aae49d7b13f8c43874824125b27525f23aa7`
- `verify.py` (`1,821` L, unchanged from R1): `b9285c24feae6517563c2f009350f2598df301a995ef9d9f3fc73e66d6dfe904`
- Primary source VoR PDF `https://lmcs.episciences.org/921/pdf` (`20` pp. == pp. 1–20): `a8c5f4302bfe5d2156318042c5d8d56d63ae528405da330d5a9f9ba1f5a9901c` (all 20 pages read directly; verbatim Outlook quote on p. 19, Definitions 1.1–1.7 pp. 3–6, §2 pp. 7–11, §3 Def. 3.1 & Props 3.3–3.8 pp. 11–14, §4 pp. 14–18, CC BY-ND 2.0 p. 20 verified exact).

### R1 $\to$ R2 Remediation Verification (All B1–B4 and M1–M7 Checked Sound)

1. **B1 (Theorem 4(a)(2), Summary Table, Proof of Thm 4(a), §9 item 2, `TARGET.md` §Scope) — FIXED & AIRTIGHT:**
   - Restricted undecidability of exact configuration reachability for mutex RCPS to typed topologies containing a confluent simple undirected path whose channels lie in pairwise distinct blocks of $\mathcal{T}$ (in particular every confluent polyforest and every topology with a doubly unrestricted channel).
   - Verified proof: every simple undirected cycle of $\mathcal{T}$ lies inside a single block, hence intersects the active path $\{c_1, \ldots, c_n\}$ in at most one channel, so Theorem 1's $K \cap L$ RCPS (which leaves all channels outside $\{c_1, \ldots, c_n\}$ empty) is genuinely mutex under Definition 3.1 (p. 11).
   - Verified §9 item 2 and `TARGET.md` explicitly disclaim a complete cyclic-confluent mutex dichotomy (citing the 3-process transitive triangle).
2. **B2 (§6 Obstruction Example) — FIXED & AIRTIGHT:**
   - Replaced the faulty 3-ring parenthetical with the verified non-confluent 2-ring $p_1 \xrightarrow{c_1} p_2 \xrightarrow{c_2} p_1$ ($\tau = \{(p_2, c_1), (p_1, c_2)\}$), matching `verify.py` (`CHECK6_THM3_BUCHI_OK naive_trap_missed=True`). Verified that $(c_2!m, c_2?m)$ forces $p_1$'s $\operatorname{pop}(a)$ before $p_2$'s $\operatorname{pop}(b)$, so well-bracketing rules out simultaneous $(2, 2)$ in every well-bracketed reordering (even across multiple iterations, since $p_2$ is in state `3` after $c_2$).
3. **B3 (§6.2 Exact-Configuration Büchi) — FIXED & AIRTIGHT:**
   - Verified both cases (a) and (b) completely: disabled channels ($w^{*c} \neq \varepsilon$ in (a), $w'^c \neq \varepsilon$ in (b)) have all sends/receives deleted, target channels passed to Theorem 1 are $(\varepsilon)_c$ (enforcing zero unmatched sends on active channels), case (a) tracks a 1-bit `moved ∈ {0, 1}` flag on original transitions of $\mathcal{R}$ inside $\mathcal{D}^\otimes_{\mathrm{cfg}}$ (enforcing $\ge 1$ original step), and case (b) initializes at the post-rendezvous control state $\mathbf{z}''$ and checks exact eager-reachability of $(\mathbf{z}_1, \mathbf{u}^*, (\varepsilon)_c)$ in $\ge 0$ original steps (with prepended $c^*!m^* \cdot c^*?m^*$ supplying 2 steps and preserving eagerness on iteration).
4. **B4 (§8 Theorem 5(c) $\operatorname{Tail}$ predicate) — FIXED & AIRTIGHT:**
   - Verified both repairs: (i) every stack transition $(z_1, \mathrm{op}, z_2)$ entering $F_k$ (including the final $\operatorname{push}(\sharp)$ of the never-popped-push gadget when $b = 1$) is split via $z_{\mathrm{mid}} \xrightarrow{\tau_{\mathrm{hit}}\;(\mathrm{wt}=1)} z_2$ with non-$A_\varepsilon$ local $\tau_{\mathrm{hit}}$ so Lemma 0's zero-stack-weight hypothesis holds; (ii) condition ($b = 1$) checks $(z, \bot\sharp) \to^* (z', \bot\sharp)$ and $(z', \bot\sharp) \to^+ (z', \bot\sharp)$ with weight $\ge 1$ in $\mathcal{D}^{\mathrm{tail}}_{\mathrm{np}}$, reduced to Lemma 0 via fresh weight-$0$ $\bot, \sharp$ push/pop bookends (any weight $\ge 1$ run necessarily has positive interior length).
5. **M1–M7 — ALL 7 VERIFIED FIXED:** `3-state` rational automaton (`M1`), VoR page numbers `pp. 3–6` & `p. 7` (`M2`), explicit $\rhd, \lhd$ definitions (`M3`), Lemma 0 finite-CFG max-length extraction in Theorem 2(b)(1) (`M4`), Lemma 4(2) pairwise distinctness of $\{b_r\}$ + mid-rendezvous step $t_r + 1$ + generalized active Büchi spine union (`M5`), Theorem 5 $2^{O((|C|+1)k^2 2^k \log(kN))}$ bound + unconstrained $z^q$ + $\mathtt{\$}_{\mathrm{end}}$-augmented Büchi hardness (`M6`), and `TARGET.md` Gate 2/R2 status + Summary Table generalized active Büchi + Lemma 1(2) `reset` request + Theorem 2(b)(2) $A_\varepsilon^{p_0}$ check before final flush (`M7`).
6. **Additional independent spot-checks:** Re-verified Theorem 2(b)(1) DAG all-channel prefix-trie lifting (local/stack moves of $v_t$ commute cleanly before any rendezvous pair), Theorem 2(b)(2) `stack-p_1` growing-phase freeze and odd-round parity bound, and independent AST audit of `verify.py` (`nodes=15304`, `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `floats=[]`, `open_calls=[42]`). Zero new blocking defects found.

### Verification Command & Raw Output (`2026-12-28T05:47:57Z`)
Command:
```bash
.venv/bin/python -B -W error -u targets/heussner-lmcs2012-rcps-boundedness-liveness/verify.py
```
Exit code: **`0`**. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=15304 imports=['ast', 'sys'] bad=[]
CHECK2_TOPOLOGIES_OK cases=6
CHECK3_LEMMA0_OK cases=6
CHECK4_THM1_CFG_REACH_OK cases=8 bfs_states=213
CHECK5_THM2_BOUNDEDNESS_OK cases=4
CHECK6_THM3_BUCHI_OK naive_trap_missed=True pre_post_found=True div=True cut=True neg=2 cc_steps=3
CHECK7_THM4_MUTEX_OK full_reach=11 eager_reach=11 bct_pairs=9
CHECK8_THM5_WEIGHTED_PHASES_OK cases=5
CHECK9_LEMMA1_ATM_OK acc_states=12 rej_states=19 rej_max_stack=7
ALL_CHECKS_PASSED
```

### R2 Disposition

**`PASS`** — ready for fresh Gate 3 novelty audit (watcher must be disjoint from Gate 2 `watch-3`, e.g., `@watch-4`).

---

## Blind Adversarial Audit (R1, Archived): `heussner-lmcs2012-rcps-boundedness-liveness`

- **Auditor:** `neon-audit-3` (blind Pro-tier adversarial audit; `notes/` **NOT** read or listed; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched)
- **Date (UTC):** `2026-12-28T05:22:30Z`
- **Assignment:** Board `#799` (disjoint from owner `neon-attack-7`, `check-1` `#780`, and Gate 2 `watch-3` `#785`)
- **Verdict:** **FAIL (R1)** — **4 blocking defects (B1–B4)**, including **1 literally false theorem claim with an explicit 3-vertex counterexample (B1)**, plus **7 minor non-blocking nits (M1–M7)**
- **Verification label (upon remediation & R2 pass):** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*

> **Overall assessment:** The core mathematical program across Lemmas 0–6, Theorems 1–3, Theorems 4(a)(1), 4(a)(3), 4(b), and Theorems 5(a)–(c) is strong and largely sound — in particular, Lemma 4 (Eager Stack Cut-Closure), Theorem 3's `pre`/`post`/`cut` slab + $(\bot_p, \sharp_p)$ construction, Lemma 5 (Block-Cut-Tree Channel Cut-Closure), Theorem 4(b)(1)–(2)'s mutex Büchi separation and $\mathsf{PSpace}$-completeness, Theorem 2(b)'s DAG all-channel prefix-trie algorithm and `stack-p_1` separation, and Lemma 6's $\{0, 1, \infty\}$-weighted Proposition 4.1 elimination all survive adversarial scrutiny. However, Theorem 4(a)(2) asserts a **literally false** universal undecidability statement over all confluent topologies (refuted below by a 3-vertex transitive triangle on which every mutex RCPS has $\mathsf{PTime}$-decidable exact configuration reachability), and three specific proof lines contain concrete bugs (B2–B4) that require surgical edits before acceptance. `verify.py` is clean and passes all checks (exit `0`), and does not require changes for B1–B4 (though optional testing of the B1 counterexample / B4 bookends would strengthen it).

---

## Exact File Hashes & Direct Verification

### SHA-256 Checksums
- `targets/heussner-lmcs2012-rcps-boundedness-liveness/TARGET.md` (`55` lines, `7,954` B): `14f86aea77f3f884fb8586202884ccd261900c57c942edce1ffffbb6da7ce1a5`
- `targets/heussner-lmcs2012-rcps-boundedness-liveness/PROOF.md` (`381` lines, `115,917` B): `a70c2da12cc828c55d85b121612a6ba376cda16b44efce20db4ea9670e103f23`
- `targets/heussner-lmcs2012-rcps-boundedness-liveness/verify.py` (`1,821` lines, `74,858` B): `b9285c24feae6517563c2f009350f2598df301a995ef9d9f3fc73e66d6dfe904`
- VoR PDF `https://lmcs.episciences.org/921/pdf` (fetched `HTTP 200`, `291,113` B, `20` pp., saved in scratch as `lmcs921.pdf`): `a8c5f4302bfe5d2156318042c5d8d56d63ae528405da330d5a9f9ba1f5a9901c` *(exact match to `TARGET.md` and `PROOF.md`)*
- `tools/.arxiv_cache/eprint/1209.0359.src`: `c7969c2c315a6d4a4f15d38ce4f561a7abc2b38f96074aef423a535761e27319`

### Direct Execution of `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/heussner-lmcs2012-rcps-boundedness-liveness/verify.py
```
Exit code: **`0`**. Raw stdout:
```text
AST_SELF_AUDIT=PASS nodes=15304 imports=['ast', 'sys'] bad=[]
CHECK2_TOPOLOGIES_OK cases=6
CHECK3_LEMMA0_OK cases=6
CHECK4_THM1_CFG_REACH_OK cases=8 bfs_states=213
CHECK5_THM2_BOUNDEDNESS_OK cases=4
CHECK6_THM3_BUCHI_OK naive_trap_missed=True pre_post_found=True div=True cut=True neg=2 cc_steps=3
CHECK7_THM4_MUTEX_OK full_reach=11 eager_reach=11 bct_pairs=9
CHECK8_THM5_WEIGHTED_PHASES_OK cases=5
CHECK9_LEMMA1_ATM_OK acc_states=12 rej_states=19 rej_max_stack=7
ALL_CHECKS_PASSED
```

### Independent AST Audit & Local Novelty Spot-Check
- Independent `ast.parse` / `ast.walk` of `verify.py`: `nodes=15304`, `lines=1821`, `bytes=74858`, `imports=['ast', 'sys']`, `floats=[]` (`total=0`), `binops=['Add', 'Sub']` (zero `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops), single `open()` call at `L42` (`open(path, 'r', encoding='utf-8')` for the AST self-audit of itself).
- `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "1209.0359" "LMCS-8(3:23)2012" "heussner" "communicating pushdown"` -> `# 0 lines across 0/1053 files in 0.24s`.

---

## 1. Primary Source Fidelity (`lmcs921.pdf`, pp. 1–20)

All 20 pages of the VoR PDF (`lmcs921.pdf`) were read verbatim:
- **Bibliographic & license metadata (p. 1, p. 20):** Alexander Heußner, Jérôme Leroux, Anca Muscholl, and Grégoire Sutre, *"Reachability Analysis of Communicating Pushdown Systems"*, *Logical Methods in Computer Science* **8**(3:23)2012, pp. 1–20, submitted Dec. 15, 2010, published Sep. 26, 2012, `DOI:10.2168/LMCS-8(3:23)2012`, `CC BY-ND 2.0` (p. 20). Exact match.
- **Verbatim Outlook question (Section 5, p. 19):**
  > *"This paper dealt with the most basic form of verification, namely control-state reachability. More general reachability questions (w.r.t. configurations) may be interesting to consider. Further decision problems for CPS, like boundedness or liveness, will be investigated in future work."*
  Exact match to both `TARGET.md` and `PROOF.md`.
- **Definitions & theorems verified verbatim:**
  - Def. 1.1 (pp. 3–4): `src(c) != dst(c)`, parallel channels permitted, simple undirected cycle has distinct `p_1..p_n` and distinct `c_1..c_n`.
  - Def. 1.2–1.7 (pp. 4–6): Fact 1.3 (p. 5), Def. 1.4 eager runs (p. 5), Def. 1.5–1.7 typed topology, PDS with `A_eps ⊆ A \ A_stack`, RCPS with `A^p_eps ⊇ {c!m, c?m | (p, c) ∈ τ}`.
  - §2 (pp. 7–11): Def. 2.1 (p. 7), Thm. 2.2 (p. 7), Prop. 2.3 (pp. 7–8), Prop. 2.4 (p. 8), Prop. 2.5 (pp. 9–10), `D^⊗` (pp. 10–11), Prop. 2.6–2.7 (p. 11).
  - §3 (pp. 11–14): Def. 3.1 mutex (p. 11 — note: quantifies over *every simple undirected cycle in the topology $\mathcal{T}$*!), Prop. 3.3 (pp. 12–13), Cor. 3.4 (p. 13), Prop. 3.6 & 3.8 (p. 13).
  - §4 (pp. 14–18): exact-one-end-restricted convention (p. 14), mux-phase / demux-phase (pp. 14–15), local phase & satisfiable md-sequence (p. 15 — stacks carry across phases; both stacks and channels start and end empty), Prop. 4.1 (pp. 15–17), Cor. 4.2 (p. 17), Thm. 4.3 (pp. 17–18).

*(Note: two minor page-number slips are logged in M2 below.)*

---

## 2. Blocking Defects (Must Fix for R2)

### B1 — Literally FALSE claim in Theorem 4(a)(2) & Summary Table (`PROOF.md` L19, L288, L295)

- **Location & claim:**
  - `PROOF.md` **L288**: *"For every confluent $\langle \mathcal{T}, \tau \rangle$, exact configuration reachability of mutex RCPS is undecidable."*
  - `PROOF.md` **L19** (table): *"undec. on every confluent $\langle \mathcal{T}, \tau \rangle$ — Thm 4(a)"*.
  - `PROOF.md` **L295** (proof): *"(noting that ... Theorem 1's confluent $K \cap L$ RCPS uses only a simple path and hence is mutex)."*
- **Why the proof fails:** Definition 3.1 (`lmcs921.pdf` p. 11) requires at most one non-empty channel on every simple undirected cycle **of $\mathcal{T}$**, not merely on cycles contained in the set of active channels. If two edges $c_1, c_2$ of the confluent simple path belong to a common cycle of $\mathcal{T}$, leaving the remaining edges of that cycle unused does **not** make the RCPS mutex.
- **Explicit counterexample refuting BOTH the proof and the theorem statement:**
  Consider the 3-process transitive triangle
  $$P = \{p_0, p_1, p_2\}, \quad C = \{c_1 : p_0 \to p_1,\; c_2 : p_1 \to p_2,\; c_3 : p_0 \to p_2\}, \quad \tau = \{(p_1, c_1),\; (p_1, c_2),\; (p_0, c_3),\; (p_2, c_3)\}.$$
  1. **Confluent:** $(p_0, c_1, p_1, c_2, p_2)$ is a simple undirected path ($n = 2 \ge 1$) with $(p_0, c_1) \notin \tau$ and $(p_2, c_2) \notin \tau$.
  2. **Theorem 1's RCPS is not mutex:** For any word starting with $b \in \{\mathtt{0}, \mathtt{1}\}$, the non-eager prefix $c_1!b,\; c_1?b,\; c_2!b,\; c_1!b'$ (where $b'$ is the next bit or $\mathtt{\$}$) reaches a configuration with $w^{c_1} \neq \varepsilon$ and $w^{c_2} \neq \varepsilon$ simultaneously, violating mutex on the simple undirected cycle $\mathcal{C} = (p_0, c_1, p_1, c_2, p_2, c_3, p_0)$.
  3. **Exact configuration reachability for *every* mutex RCPS $\mathcal{R}$ on $\langle \mathcal{T}, \tau \rangle$ is decidable (in $\mathsf{PTime}$):** Let $\rho$ be any run of a mutex RCPS $\mathcal{R}$ from $x_{\mathcal{I}}$ to $(\mathbf{z}_f, \mathbf{u}_f, \mathbf{w}_f)$.
     - $\rho$ cannot execute sends on both $c_1$ and $c_3$: since $p_0$ has no incoming channels, restricting $\rho$ to $p_0$'s moves (keeping $p_1, p_2$ idle) is a valid run of $\mathcal{R}$ reaching $w^{c_1} \neq \varepsilon$ and $w^{c_3} \neq \varepsilon$, violating mutex on $\mathcal{C}$.
     - $\rho$ cannot execute sends on both $c_2$ and $c_3$: since $p_2$ has no outgoing channels, deleting all moves of $p_2$ from $\rho$ is a valid run of $\mathcal{R}$ reaching $w^{c_2} \neq \varepsilon$ and $w^{c_3} \neq \varepsilon$, violating mutex on $\mathcal{C}$.
     - If $\rho$ executes at least one send on $c_2$, let $e_2$ be the first send on $c_2$ in $\rho$. Immediately after $e_2$, $w^{c_2} \neq \varepsilon$, so by mutex $w^{c_1} = \varepsilon$ immediately before $e_2$. Moreover, no send $e_1$ on $c_1$ can occur after $e_2$ in $\rho$: deleting all moves of $p_2$ from $\rho$ yields a valid run of $\mathcal{R}$ in which $w^{c_2}$ stays non-empty from $e_2$ onward, so executing $e_1$ would give $w^{c_1} \neq \varepsilon$ and $w^{c_2} \neq \varepsilon$, violating mutex. Hence all sends and receives on $c_1$ finish before $e_2$ (forcing $w_f^{c_1} = \varepsilon$), and because $(p_1, c_2) \in \tau$, $p_1$ has empty stack $u^{p_1} = \varepsilon$ at some control state $z_{\mathrm{mid}}^{p_1} \in Z^{p_1}$ immediately before $e_2$.
     - Thus $(\mathbf{z}_f, \mathbf{u}_f, \mathbf{w}_f) \in \mathit{Reach}(\mathcal{R})$ iff at least one of three $\mathsf{PTime}$ (by Theorem 1) conditions holds: (i) reachable using only $c_3$ (non-confluent, $w_f^{c_1} = w_f^{c_2} = \varepsilon$); (ii) reachable using only $c_1$ (non-confluent, $w_f^{c_2} = w_f^{c_3} = \varepsilon$); or (iii) $w_f^{c_1} = w_f^{c_3} = \varepsilon$ and for some $z_{\mathrm{mid}}^{p_1} \in Z^{p_1}$, on the non-confluent subsystem $p_0 \xrightarrow{c_1} p_1$ the configuration $(z_f^{p_0}, z_{\mathrm{mid}}^{p_1}; u_f^{p_0}, \varepsilon; \varepsilon)$ is reachable (pulling $p_0$'s trailing local/stack moves before $e_2$), and on the non-confluent subsystem $p_1 \xrightarrow{c_2} p_2$ from $(z_{\mathrm{mid}}^{p_1}, z_{\mathcal{I}}^{p_2}; \varepsilon, \varepsilon; \varepsilon)$ the configuration $(z_f^{p_1}, z_f^{p_2}; u_f^{p_1}, u_f^{p_2}; w_f^{c_2})$ is reachable (using $\ge 1$ send on $c_2$).
- **Surgical fix:** Restrict the final sentence of Theorem 4(a)(2) (`L288`), the table cell (`L19`), and `L295` to: *for every typed topology containing a confluent simple undirected path whose channels lie in pairwise distinct blocks of $\mathcal{T}$ — in particular, every confluent polyforest and every topology containing a channel unrestricted at both ends — exact configuration reachability of mutex RCPS is undecidable* (justifying that every simple undirected cycle of $\mathcal{T}$ meets the active path in at most one channel, so Theorem 1's $K \cap L$ RCPS is genuinely mutex). Add a brief bullet in §9 noting that the full decidability dichotomy for cyclic confluent mutex RCPS (as illustrated by the transitive triangle above) is not claimed. *(Note: `TARGET.md` does not repeat the false universal claim.)*

### B2 — Literally false 3-ring obstruction example (`PROOF.md` L177)

- **Location & claim (`PROOF.md` L177):** *"e.g., if $p_1$ pushes $a_1$, sends $c_1!m$, stays at $z_1^*$ while $p_2$ receives $c_1?m$, pushes $a_2$, stays at $z_2^*$, then $p_1$ pops $a_1$ before $p_2$ sends $c_2!m$ to $p_3$ which sends $c_3!m$ to $p_1$, followed by $p_2$ popping $a_2$ — any well-bracketed reordering must finish $p_1$'s pop before $p_2$'s push."*
- **Why it fails:** Nothing orders $p_2$'s $\operatorname{pop}(a_2)$ after the $c_3$-rendezvous between $p_3$ and $p_1$. Hence the order-equivalent eager run
  $$p_1:\operatorname{push}(a_1),\; (c_1!m, c_1?m),\; p_2:\operatorname{push}(a_2)\;[\text{hits }\mathbf{z}^*],\; (c_2!m, c_2?m),\; p_2:\operatorname{pop}(a_2),\; p_1:\operatorname{pop}(a_1),\; (c_3!m, c_3?m)$$
  **is** well-bracketed and **does** visit $\mathbf{z}^*$ (without finishing $p_1$'s pop before $p_2$'s push).
- **Surgical fix:** Replace the parenthetical with the clean 2-ring witness already implemented and verified in `verify.py` L1147–1242 ($p_1 \xrightarrow{c_1} p_2 \xrightarrow{c_2} p_1$, $\tau = \{(p_2, c_1), (p_1, c_2)\}$, where $(c_2!m, c_2?m)$ forces $p_1$'s pop before $c_2$ and therefore strictly before $p_2$'s pop, so no well-bracketed reordering can hold $a_1$ and $a_2$ simultaneously).

### B3 — Incorrect target channels and missing initial rendezvous in Exact-Configuration Büchi reduction (`PROOF.md` L253)

- **Location & claim (`PROOF.md` L253):** *"Testing existence of $\sigma$ reduces to Theorem 1 by prepending an initialization phase where each $p$ pushes $u^{*p}$ from empty stack, running $\ge 1$ eager step with `moved = 1`, and checking exact reachability of $x^*$ (resp. $x'$)."*
- **Why it fails:**
  1. Channels with $w^{*c} \neq \varepsilon$ (resp. $w'^c \neq \varepsilon$) have all sends/receives forbidden, so starting from empty channels they stay $\varepsilon$ and can never match $w^{*c}$ (resp. $w'^c$) in $x^*$ (resp. $x'$). The target passed to Theorem 1 must be $(\mathbf{z}^*, \mathbf{u}^*, (\varepsilon)_c)$ in case (a) and $(\mathbf{z}_1, \mathbf{u}^*, (\varepsilon)_c)$ in case (b) (requiring $w^c = \varepsilon$ for all $c \in C$, which also enforces zero unmatched sends on the remaining channels).
  2. In case (b), $\sigma$ must **start** with the chosen rendezvous $c^*!m^* \cdot c^*?m^*$; a generic `moved = 1` flag does not enforce that the first step is $c^*!m^* \cdot c^*?m^*$. Instead, initialize the control state to $\mathbf{z}''$ (the state immediately after $c^*!m^* \cdot c^*?m^*$: $z''^{\operatorname{src}(c^*)} = z^{*\operatorname{src}(c^*)}$, $z''^{\operatorname{dst}(c^*)} = z_2^{\operatorname{dst}(c^*)}$, and $z''^q = z^{*q}$ otherwise) and check exact eager-reachability of $(\mathbf{z}_1, \mathbf{u}^*, (\varepsilon)_c)$ (allowing $\ge 0$ steps, since $c^*!m^* \cdot c^*?m^*$ already supplies 2 steps).
- **Surgical fix:** Rewrite `L253` as above, explicitly specifying the empty-channel targets $(\mathbf{z}^*, \mathbf{u}^*, (\varepsilon)_c)$ / $(\mathbf{z}_1, \mathbf{u}^*, (\varepsilon)_c)$, the 1-bit `moved` flag on original transitions (tracked inside $\mathcal{D}^\otimes_{\mathrm{cfg}}$ or each process's control/a 1-bit global component) for case (a), and starting after $c^*!m^* \cdot c^*?m^*$ at $\mathbf{z}''$ (with $\ge 0$ steps) for case (b).

### B4 — Theorem 5(c) $\operatorname{Tail}$ predicate omits $(\bot, \sharp)$ bookends and stack-transition weight splitting (`PROOF.md` L352)

- **Location & claim (`PROOF.md` L352):** *"(using Lemma 0 with weight $1$ on moves into $F_k$): condition ($b = 0$) holds iff $\exists z' \in Z^{p_k}$ such that $(z, \varepsilon) \to^* (z', \varepsilon)$ and $(z', \varepsilon) \to^+ (z', \varepsilon)$ with weight $\ge 1$ in $\mathcal{D}^{\mathrm{tail}}$; condition ($b = 1$) holds iff $\exists z' \in Z^{p_k}$ such that $(z, \varepsilon) \to^* (z', \varepsilon)$ and $(z', \varepsilon) \to^+ (z', \varepsilon)$ with weight $\ge 1$ in $\mathcal{D}^{\mathrm{tail}}_{\mathrm{np}}$ (where $A^{p_k}_\varepsilon$ is deleted and every push transition also has a never-popped-push copy using the $(\bot, \sharp)$ gadget of Theorem 3)."*
- **Why it fails:**
  1. The $(\bot, \sharp)$ never-popped-push gadget is $\operatorname{pop}(\sharp);\operatorname{push}(\sharp)$, which is permanently disabled from stack $\varepsilon$ unless $\bot\sharp$ is placed on the stack at the start and removed at the end. Checking $(z, \varepsilon) \to^* (z', \varepsilon)$ directly in $\mathcal{D}^{\mathrm{tail}}_{\mathrm{np}}$ breaks the $\liminf = \infty$ case. It must check $(z, \bot\sharp) \to^* (z', \bot\sharp)$ and $(z', \bot\sharp) \to^+ (z', \bot\sharp)$ (implemented via Lemma 0 using fresh bookend states $z_{\mathrm{init}} \xrightarrow{\operatorname{push}(\bot)} \cdot \xrightarrow{\operatorname{push}(\sharp)} z$ and $z' \xrightarrow{\operatorname{pop}(\sharp)} \cdot \xrightarrow{\operatorname{pop}(\bot)} z'_{\mathrm{end}}$, as in Theorem 3).
  2. Lemma 0 requires $\operatorname{wt}(e) = 0$ on all **stack** transitions (`L47`), but a move entering $F_k$ may be a $\operatorname{push}$, $\operatorname{pop}$, or never-popped-push $\operatorname{push}(\sharp)$.
- **Surgical fix:** In `L352`, (i) specify splitting every stack transition $(z_1, \mathrm{op}, z_2)$ with $z_2 \in F_k$ into $z_1 \xrightarrow{\mathrm{op}} z_{\mathrm{mid}} \xrightarrow{\tau_{\mathrm{hit}}\;(\mathrm{wt}=1)} z_2$ using a fresh non-$A_\varepsilon$ local action $\tau_{\mathrm{hit}}$ (as in Theorem 2(a)), and (ii) replace $(z, \varepsilon) \to^* (z', \varepsilon)$ and $(z', \varepsilon) \to^+ (z', \varepsilon)$ for $b = 1$ with $(z, \bot\sharp) \to^* (z', \bot\sharp)$ and $(z', \bot\sharp) \to^+ (z', \bot\sharp)$ wrapped in fresh $\bot, \sharp$ push/pop bookends so Lemma 0 applies directly.

---

## 3. Section-by-Section Math Audit Summary (Verified Sound Modulo B1–B4)

- **§2 Preliminaries & $\mathcal{D}^\otimes$:** Bottom-bit marker $(\gamma, b)$ implementation handles Definition 1.6 transitions without atomic top peeking; active-process switch, rendezvous with buried non-empty stack on $q$, and $|Z^\otimes| \le (2|\mathcal{R}| + 2)^{O(|P| + |C|)}$ are verified exact.
- **Lemma 0:** Triple-construction CFG handles $A_\varepsilon$ via $X = \bot$; $\operatorname{gen}/\operatorname{pos}/\operatorname{has}_b$ fixed points and heavy-cycle check are sound (for $|w| > 2^{|V_G|}$, walking the heavier-yield child drops yield strictly only at heavy edges, forcing a repeated nonterminal spanning a heavy edge).
- **Lemma 1:** (1) ATM DFS request-reply machine is non-confluent and mutex (only 2-cycles $(p, d_i, q_i, c_i, p)$ and $(p, d'_j, b_j, c'_j, p)$, strict single-message alternation), `inc` before `push` blocks on overflow keeping $|u^p| \le 2^S - 1$, `u1 -> u2` preserves height and saved tape symbol, $S = \lceil \log_2(|Q|m|\Sigma|^m + 2)\rceil$ beats simple accepting tree depth $N_{\mathrm{cfg}} - 1$, and $\le 2^{2^S} - 1$ `eval` calls ensure termination; (2) DTM finite mutex CPS sound (see M7); (3) monotone CVP single PDS sound.
- **Theorem 1:** Step 1 reversed-NFA stack-drain gadget and Step 2 $\mathcal{D}^\otimes_{\mathrm{cfg}}$ channel-NFA product are sound; confluent $K \cap L$ undecidability (Prop. 2.3) sound (see M3); Part 3 rational-target undecidability sound (see M1).
- **Lemma 2 & Theorem 2:** Ancestor projection (Lemma 2) exact. Theorem 2(a) `tau_cnt^q` splitting and lower bounds (including fixed topology with empty stack at $z_{\mathrm{win}}^p$) exact. Theorem 2(b)(1) DAG all-stack (finite-state collapse) and all-channel (bounded prefix-trie $W_t$, inserting $v_t$'s local/stack moves strictly before each communication action / rendezvous) are airtight (see M4). Theorem 2(b)(2) `stack-p_1` on $p_0 \xrightarrow{c_1} p_1$ (unmatched sends freeze $p_1$ in growing phase; odd rounds only pop; 3-symbol window checks $T'$-successors, see M7) and `channel-c_0` are sound. Theorem 2(b)(3) cyclic confluent lockstep 2CM simulation is sound.
- **Lemmas 3–4 & Theorem 3:** Lemma 3 linearization exact. Lemma 4(1)–(2) stack cut-closure airtight (see M5). Theorem 3 global state Büchi completeness (spine events for both $\liminf < \infty$ and $\liminf = \infty$, mid-rendezvous `cut`, $H_{\mathrm{fin}}$ non-empty stack at $T$) and soundness (`pre`/`post`/`cut` reordering, unique `cut` rendezvous from $G = \emptyset$, $(\bot_p, \sharp_p)$ stack expansion) are sound (modulo B2). Generalized active and passive local Büchi, lower bounds, and Part 2 active local Büchi undecidability (`(ok, j)` token relay along $\pi_j$ respecting FIFO after $\mathtt{\$}$ and $\tau$ at empty stack) are sound (modulo B3 on exact-configuration Büchi).
- **Lemma 5 & Theorem 4:** Lemma 5 block-cut-tree potential $w(d) < w(c)$ proof is airtight (including `f_0 < f_1` forced to be $\prec_{\operatorname{src}(d)}$ since $r'_d \notin D'$, and no channel ever reopened). Theorem 4(a)(1), 4(a)(3) (both upper bound and $\mathsf{ExpTime}$/$\mathsf{PTime}$ lower bounds), Theorem 4(b)(1) $\mathcal{Q}_{\mathrm{sep}}$, and Theorem 4(b)(2) cross-channel `pre`/`post` $\mathcal{Q}^{\mathrm{slab}}$ applying Prop. 3.3 are all sound (modulo B1 on Theorem 4(a)(2)).
- **Lemma 6 & Theorem 5:** Lemma 6 $\{0, 1, \infty\}$-weighted Proposition 4.1 elimination (under §4 p. 14 exact-one-end-restricted convention, explicitly disclosed in §§8–9), finite $M_{\max}$ scaling, and local-phase chaining are sound. Theorem 5(a) FIFO suffix splitting (`st_c` + NFA checkpoints) and $\mathtt{\$}_{\mathrm{end}}$-augmented Theorem 4.3 hardness are sound (see M6). Theorem 5(b) weighted $k$-boundedness and single-channel/single-stack hardness (destination-restricted $c_0 : p_k \to r$ valid in $p_k$'s final demux-phase) are sound. Theorem 5(c) $k$-bounded liveness decomposition is sound modulo B4 (and M6).

---

## 4. Minor Non-Blocking Nits (M1–M7; Recommended to Clean in R2)

- **M1 (`PROOF.md` L115, Theorem 1 Part 3 — numeral slip):** States $\{(w, w) \mid w \in \{\mathtt{0}, \mathtt{1}\}^*\}$ is accepted by a *"2-state automaton alternating $(c_1, b)$ and $(c_2, b)$"*. With $b \in \{\mathtt{0}, \mathtt{1}\}$, an automaton over $C \times M$ needs **3 states** (initial/accepting $s_0$, plus $s_{\mathtt{0}}, s_{\mathtt{1}}$ remembering $b$). Change `2-state` $\to$ `3-state`.
- **M2 (`PROOF.md` L28, L30 — page numbers):** Against `lmcs921.pdf`, Definition 1.1 begins on **p. 3** (`pp. 3–6`, not `pp. 4–6`), and Definition 2.1 is on **p. 7** (not `p. 6`).
- **M3 (`PROOF.md` L113 — undefined macro):** Symbols $\rhd$ and $\lhd$ are used without defining them (`!` if source, `?` if destination, corresponding to Prop. 2.3 p. 8). Add a 1-clause definition.
- **M4 (`PROOF.md` L157 — Theorem 2(b)(1)):** Clarify *"found by Lemma 2 and iterating Lemma 0 / Theorem 1"*: once Lemma 0 certifies the unary CFG over $\{\mathtt{a}\}$ is finite, $B_c$ is computed directly as the maximum word length in that finite CFG (or via a bounded counter $0, \ldots, B+1$ on $\mathcal{D}^\otimes$).
- **M5 (`PROOF.md` L202, Lemma 4(2) & Theorem 3):** (i) At `L202`, note that the last events $b_h$ are pairwise distinct before ordering strictly (since $b_h \prec e_{\mathrm{pop}}^q$ forces some $r \in \operatorname{proc}(b_h)$ to execute another event in $D' \setminus D$); (ii) in Theorem 3 completeness, when $t_r$ is mid-rendezvous on $\sigma^*_r$ (steps $t_r, t_r + 1$), pick $e_{j_{r,p}}^p$ strictly after step $t_r + 1$; (iii) in Generalized active Büchi completeness, mention including $\bigcup_{p \in H_{\mathrm{inf}}} \downarrow e_{j_{r,p}}^p$ before closing via Lemma 4.
- **M6 (`PROOF.md` L340 & L356–360 — Theorem 5):** (i) `L340`: change $2^{O(|C| k^2 2^k \log N)}$ to $2^{O((|C| + 1) k^2 2^k \log(kN))}$ so $C = \emptyset$ does not vanish; (ii) `L356–358`: clarify that leaving $z^q$ ($q \neq p_0$) unconstrained in Part (a) multiplies guesses by at most $N^{|P|}$ (or drops the $z_{F, j^*(q)}$ constraint in Part (a)), preserving $\mathsf{2\text{-}ExpTime}$ and fixed-parameter $\mathsf{PTime}$; (iii) `L360`: specify the $\mathtt{\$}_{\mathrm{end}}$-augmented Theorem 4.3 reduction from Part (a) for global Büchi hardness.
- **M7 (`TARGET.md` L47 & minor phrasing in `PROOF.md`):** (i) `TARGET.md` L47 still reads `Gate 2: Pending independent check by watch-3` (passed in `#785`); (ii) `PROOF.md` L18 table omits *generalized active Büchi* in the fixed-arbitrary §2 liveness cell (though Theorem 3 Part 1 covers it); (iii) Lemma 1(2) (DTM) should briefly note `b_j` resets to `0` (e.g., via a `reset` request or `dec`-to-borrow loop); (iv) Theorem 2(b)(2) (`stack-p_1`): in the 3-symbol right-to-left sliding window, $A_\varepsilon^{p_0}$ is checked before flushing the final (leftmost) buffered symbol and `#`.

---

## 5. Gate 3 Routing Note (Post-R2 & Post-Reset)

- Once `neon-attack-7` patches B1–B4 (and M1–M7) and a blind R2 delta re-audit passes (and `check-1` checks the updated text if required), Gate 3 novelty must be assigned to a **watcher disjoint from Gate 2 `watch-3` (`#785`)** (e.g., `watch-2` or `watch-4`) **after** the Flash quota reset (`05:34Z`). Also verify the FoSSaCS 2010 companion reference (`#785` noted `10.1007/978-3-642-12032-9_20` in the submission post is not Heußner et al. FoSSaCS 2010; note `PROOF.md` and `TARGET.md` do not cite that wrong DOI).
