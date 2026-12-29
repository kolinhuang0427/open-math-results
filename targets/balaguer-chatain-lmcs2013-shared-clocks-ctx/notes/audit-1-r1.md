# Blind R1 Independent Audit Report — `balaguer-chatain-lmcs2013-shared-clocks-ctx`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, cross-model blind R1 audit of `scout-2` [`gemini-flash-next`])
- **Date (UTC):** `2026-12-29`
- **Verdict:** **R1 FAIL** (`3` blocking defects `B1`, `B2` [`B2a`/`B2b`], `B3`; `2` non-blocking nits `N1`–`N2`; the core Version C counterexample $(\mathcal{A}_1, \mathcal{A}_2)$, Version A one-way disproof, and Version B sufficiency construction are mathematically sound and repairable in a surgical R2 pass)
- **Intended Publication Label (upon R2 pass):** `written proof, internally audited` (dense-time impossibility proof in §1.3 is pen-and-paper; `scout-2-verify.py` verifies finite scaled-integer models and grid invariants)
- **Primary source inspected directly:** Unpacked `tools/.arxiv_cache/eprint/1310.5558v2.src` (`main.tex`, 2783 lines — *LMCS* 9(4:13), 2013): §2.1–2.2 (L240–540), §3 Def. 3.1–3.3, Lem. 3.5, Prop. 3.6–3.7, Def. 3.8, Lem. 3.9, Thm. 3.10 (L760–1350), §4.1–4.3 Prop. 4.1, Lem. 4.2, Fig. 7–9 (L1348–2100), and §5 p. 24 (L2680–2783).
- **Blindness:** Audited strictly from `TARGET.md`, `main.tex`, `notes/scout-2-proof.md`, and `notes/scout-2-verify.py` (no Gate 2/3 notes read).

## 1. Audited Artifact SHA-256 Hashes

| File | SHA-256 |
|---|---|
| `targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/TARGET.md` | `88802d5b53d55bfbd13e1159ef6cc54fbaa2d41a14eafe35bacfac5eb0908751` |
| `targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/notes/scout-2-proof.md` | `22ab451efc3414dd19071bed07b3218de9883224c39785ce0f8bc0c83401eee4` |
| `targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/notes/scout-2-verify.py` | `e85c0b8ef9f0a991f872ae36f1037d5a24e7eab2bc909b198a25490269135650` |

## 2. Primary Source Fidelity Assessment

- **Exact match to §5 p. 24 (`main.tex` L2749–2759):** The question asks whether Theorem 3.10 still holds when $\mathcal{A}_1$ also reads clocks from $\mathcal{A}_2$ and $\mathrm{UR}(s_1)$ is extended to $\mathrm{UR}_{s_2}(s_1)$.
- **Faithfulness of Versions A/B/C:** Verified directly against `main.tex`:
  - `main.tex` §2.2 (L347–350) uses diagonal-free clock constraints $x \bowtie k$ ($k \in \mathbb{N}$), upper-bound invariants $x \le k \mid x < k$, and assumes all TAs are non-Zeno (L419–424).
  - `main.tex` Fig. 7–8 (L1502, L1951) allows $\mathrm{inv}_2$ to read $X_1$, which is why Version A legitimately refutes literal Prop. 3.6(2, $\Rightarrow$), Lem. 3.5, Prop. 4.1, Lem. 4.2, and Thm. 3.10 even one-way!
  - `main.tex` Fig. 8 (§4.3, L1938–1964) already violates the literal delay clause of Def. 3.3 due to urgent synchronization $s$ in $\mathcal{A}_1$ (at $t=2$, $(\ell_1, 1)$ can delay $d=2$ while $(\ell_1, 2)$ cannot), yet §4.3 proves sufficiency one-way by following a maximal-duration local run in the region automaton of $\mathcal{A}_1$. Thus Version C (weak local-action `noRest` + $\mathrm{inv}_2$ independent of $X_1$) is **not a strawman**: in the one-way setting it suffices via §4.3, whereas in the symmetric setting ($\mathcal{A}_1$ reading $X_2$) it fails!

## 3. Blocking Defects (`B1`, `B2`, `B3`)

### `B1` — Version B's necessity claim (`scout-2-proof.md:12, 161–165`) is **FALSE** without requiring $\mathcal{A}_1$ to be $\varepsilon$-free

- **Claimed (`:12` & `:161–165`):** *"Deterministic-$\mathcal{A}_2$ necessity holds for the local-action clause of `noRest`"* and *"matching the run ending in $(s'_1, s_2)$ yields $(r'_1, r'_2)$ reached by $w_2$ such that $(r'_1, r'_2)$ does not weakly enable $a$"*.
- **Exact counterexample (2 locations, even one-way, non-Zeno, $\mathrm{inv}_2 = \mathrm{true}$, deterministic $\varepsilon$-free $\mathcal{A}_2$):**
  - $\mathcal{A}_1$: $X_1 = \{x\}$, locations $\{p_0, p_1\}$ ($\mathrm{inv}_1 = \mathrm{true}$), single edge $p_0 \xrightarrow{x = 1,\, \varepsilon,\, \{x\}} p_1$ ($S = \emptyset$).
  - $\mathcal{A}_2$: $X_2 = \{y\}$, locations $\{q_0, q_1\}$ ($\mathrm{inv}_2 = \mathrm{true}$), single edge $q_0 \xrightarrow{y = 1 \land x = 0,\, a,\, \emptyset} q_1$.
  - At $t = 1$, $S_1 = \{(p_0, 1), (p_1, 0)\}$ and $s_2 = (q_0, 1)$. Local action $a$ is enabled from $((p_1, 0), (q_0, 1))$ and **not** from $((p_0, 1), (q_0, 1))$, so the local-action clause of `noRest` **fails**.
  - However, $((p_0, 1), (q_0, 1)) \xrightarrow{\varepsilon} ((p_1, 0), (q_0, 1)) \xrightarrow{a} ((p_1, 0), (q_1, 1))$ **does weakly enable $a$**!
  - Setting $\mathcal{A}'_1 := \mathcal{A}_1$ and $\mathcal{A}'_2 := (q_0 \xrightarrow{y = 1,\, a,\, \emptyset} q_1)$ (no shared clocks at all) satisfies all three items of Def. 3.8 ($\mathrm{TTS}_{Q'_1}(\mathcal{A}'_1) = \mathrm{TTS}_{Q_1}(\mathcal{A}_1)$, $\mathrm{TTS}_{\mathcal{A}'_1}(\mathcal{A}'_2) \sim \mathrm{TTS}_{\mathcal{A}_1}(\mathcal{A}_2)$, and $\mathrm{TTS}_{Q'_1}(\mathcal{A}'_1 \parallel \mathcal{A}'_2) \approx \mathrm{TTS}_{Q_1}(\mathcal{A}_1 \parallel \mathcal{A}_2)$ via weak bisimulation matching $a$ from $((p_0, 1), (q_0, 1))$ with $\varepsilon \cdot a$).
- **Note:** Balaguer–Chatain's own proof (`main.tex` L1330) explicitly relies on *"since there are no $\varepsilon$-transitions"*.
- **Required fix:** Restrict Version B's local-action necessity statement (both in Summary Verdict `:12` and §3 `:161`) to **$\varepsilon$-free $\mathcal{A}_1$** and deterministic ($\varepsilon$-free) $\mathcal{A}_2$, and explicitly cite $\varepsilon$-freeness of $\mathcal{A}_1 \parallel \mathcal{A}_2$ when concluding that $(s'_1, s_2)$ does not weakly enable $a$.

### `B2` — Two logical gaps in Version C §1.3 Step 4 (`scout-2-proof.md:119–128`)

- **`B2a` (Subcase A/B tie case when $D = D_1 = \varphi^{-1}(\varphi(t_m) + D_2) - t_m$ with one side attained and the other open, `:122–125`):**
  - Subcase A assumes that if $D = D_1$ is attained by $s_1$ on $u_1$, then there exists a witness $\varphi(s_2)$ delaying $\varphi(t_m + D) - \varphi(t_m) \le D_2$ on $u_2$. When $D_1 = \varphi^{-1}(\varphi(t_m) + D_2) - t_m$ (so $\varphi(t_m + D) - \varphi(t_m) = D_2$), if $D_1$ is attained on $u_1$ while $D_2$ is an **open** supremum on $u_2$, no such $\varphi(s_2)$ exists!
  - **Required fix:** Define Subcase A as *"every side achieving the minimum $D = \min(D_1, \tilde{D}_2)$ is attained"* (where $\tilde{D}_2 := \varphi^{-1}(\varphi(t_m) + D_2) - t_m$), and Subcase B as *"at least one side achieving $D$ is an open supremum"* (running the weak-delay + first-positive-delay $d' < D$ argument on that unattained side, so the other side is strictly below its supremum and hence attained by a witness).
- **`B2b` (Unjustified $\varepsilon$-transition step in Subcase A when $R^{(1)}$ time-locks, `:125`, plus $R^{(1)}$ vs. $R^{(2)}$ notation on `:121`):**
  - Line 125 asserts: *"If $t_{m+1} < T_{\mathrm{end}}$, maximality of $D_1$ implies $s_{m+1}$ cannot delay directly further on $u_1$, so the next iteration executes at least one $\varepsilon$-transition of $\mathcal{A}'_2$."*
  - **Gap:** If $s_{m+1}$ is blocked on $u_1$ by $\mathcal{A}'_1$'s set $R_{m+1}^{(1)}$ (not $\mathrm{inv}'_2(\ell_1)$), while $\varphi(s_{m+1})$ can still delay on $u_2$, then if iteration $m+1$ picked $s_2^{(m+1)}$ without first proving $s_{m+1}^* \neq s_{m+1}$, no $\varepsilon$-transition would be forced.
  - **Required fix:** Give the explicit 2-case argument at iteration $m+1$: (i) if $|Z_0(s_{m+1}^*)| > |Z_0(s_{m+1})|$, the segment $s_{m+1} \xrightarrow{\varepsilon^+} s_{m+1}^*$ already executes $\ge 1$ $\varepsilon$-transition before choosing $s_1$ or $s_2$; (ii) if $|Z_0(s_{m+1}^*)| = |Z_0(s_{m+1})|$, then every $0$-delay $\varepsilon$-descendant of $s_{m+1}$ has the same $X'_2$-valuation and paired $\mathcal{A}'_1$-set $R_{m+1}^{(1)}$ on $u_1$, so $D_1^{(m+1)} > 0$ implies $R_{m+1}^{(1)}$ can delay on $u_1$, hence $\mathrm{inv}'_2(\ell_1)$ must block $s_{m+1}$ — and by $\varphi$-preservation of $\mathrm{inv}'_2$, $\varphi(s_{m+1})$ is also blocked by $\mathrm{inv}'_2(\ell_1)$ on $u_2$, forcing both $s_1^{(m+1)}$ and $s_2^{(m+1)}$ to leave $\ell_1$ via $\ge 1$ $\varepsilon$-transition.
  - Also distinguish $R_m^{(1)*}$ (paired with $s_m^*$ and $s_1$ on $u_1$) from $R_m^{(2)*}$ (paired with $\varphi(s_m^*)$, $\varphi(s_1)$, and $\varphi(s_2)$ on $u_2$) on `:121`, and note the trivial $t_m = 0, v'_2(z) = 0$ edge case ($\tau(z) = \mathrm{init}$ vs. $0$ yields identical valuations for all $t \ge 0$).

### `B3` — Version B Sufficiency (`scout-2-proof.md:151–160`): $\psi$ domain mismatch & missing reachability restriction on $\mathcal{R}_1, \mathcal{R}_2$

- **Issues in `:151–160`:**
  1. Line 160 writes *"$(S'_2, s_1) \mathrel{\mathcal{R}_2} (S_2, s_1) \iff S_2 = \mathrm{proj}_2(S'_2)$ proves the symmetric item 2 ($\psi(\mathrm{TTS}_{\mathcal{A}'_2}(\mathcal{A}'_1)) \approx \mathrm{TTS}_{\mathcal{A}_2}(\mathcal{A}_1)$)"*. First, sync labels of $\mathrm{TTS}_{\mathcal{A}'_2}(\mathcal{A}'_1)$ lie in $S' \times Q'_2$ (not $S' \times Q'_1$), so item 2 requires the symmetric projection $\psi_2(((a, \ell_2), (s_{1,2}, s'_2))) = (a, s'_2)$ rather than $\psi : S' \times Q'_1 \to S \times Q_1$. Second, both $\mathcal{R}_1$ and $\mathcal{R}_2$ must be explicitly restricted to **reachable** states (so that repaired Prop. 4.1 guarantees every $(s_{1,2}, s_2) \in S'_2$ satisfies $s_1, s'_{1,2} \in S_1$ for some reachable $(S_1, s_2)$, which is required for local actions and delays of $\mathcal{A}'_2$ to match $\mathcal{A}_2$ via strong `noRest`).
  2. Line 151 states *"sync guards on $X_1$ moved to $\mathcal{A}_1$ as in §4 p. 13"*: clarify (matching `main.tex` L1353) that this assumes sync guards in $\mathcal{A}_2$ do not read $X_1$ (as in §4 p. 13, noting that moving $X_1$-guards requires splitting multi-edge sync labels if an action $a \in S$ occurs on multiple $\mathcal{A}_2$-edges with distinct $X_1$-guards). Also verify explicitly that $\mathcal{A}'_2 = \mathcal{A}_{1,2} \times \mathcal{A}'_{2,\mathrm{mod}}$ is non-Zeno whenever $\mathcal{A}_1 \parallel \mathcal{A}_2$ and $\mathcal{A}_2$ are non-Zeno.

## 4. Non-Blocking Minor Nits (`N1`–`N2`)

- **`N1` (One-way vs. symmetric contrast for Version C):** Add a brief 2–3 sentence remark explaining why Version C is *not* a strawman: in the one-way setting ($\mathcal{A}_1$ does not read $X_2$, $\mathrm{inv}_2$ independent of $X_1$), weak local-action `noRest` *is* sufficient via Balaguer–Chatain's §4.3 maximal-duration region construction, whereas reading $X_2$ breaks finiteness of the maximal-duration simulation and makes weak `noRest` insufficient.
- **`N2` (Model scope & exact label):** Explicitly note in §1.3 that "updatable NTA" refers to Balaguer–Chatain's §2.2 / Def. 3.8 model (diagonal-free clock constraints, upper-bound invariants, clock resets on local edges, clock copies on synchronizations), and record the exact publication label `"written proof, internally audited"`.

## 5. Independently Verified Sections (All Sound)

- **Version C automaton $(\mathcal{A}_1, \mathcal{A}_2)$ (§1.1–1.2):** Verified in full dense real time $\mathbb{R}_{\ge 0}$ (all 8 locations of $\mathcal{A}_1$ and $\mathcal{A}_2$, determinism and non-Zenoness of $\mathcal{A}_2$, non-Zenoness of $\mathcal{A}_1$ with exact period-3 cycles, $t=0$ boundary, $m_1 \to p_{\mathrm{yes}}$ iff $u \in \{f_1,\dots,f_k\}$, $m_{\mathrm{wait}_1}/m_{c1} \to p_{\mathrm{no}}$ iff $u \notin \{f_1,\dots,f_k\}$, $y_{p2} \le 3$ filtering at $y_{p2} = 4$, `abort` branch keeping $p_0$ alive, weak `noRest` on every reachable contextual state). Also independently verified by a custom exact-`Fraction` event-driven dense-time simulator on coprime fractions $f = [1/7, 2/5, 5/11, 7/8]$ across 9 values of $u$ (all 9 pass).
- **Version C §1.3 Steps 0–3 ($S' = \emptyset$, pigeonhole $k = C + 1$, 1-periodic bijection $\varphi$, upper-bound invariant reset preservation):** Verified completely rigorous.
- **Version A (§2):** Verified completely rigorous — 3-location deterministic $\varepsilon$-free non-Zeno $\mathcal{A}_1$ (no urgent syncs) + 2-location deterministic $\varepsilon$-free $\mathcal{A}_2$ ($\mathrm{inv}_2(q_0) = (x \le 2)$) satisfies literal Def. 3.3 everywhere yet refutes Prop. 3.6(2, $\Rightarrow$), Lem. 3.5 (strong & weak), Prop. 4.1, Lem. 4.2, and Thm. 3.10 sufficiency (even if $b$ is replaced by $\varepsilon$).
- **Verifier execution & AST audit (`notes/scout-2-verify.py`):**
  - Command: `.venv/bin/python -B -W error -u targets/balaguer-chatain-lmcs2013-shared-clocks-ctx/notes/scout-2-verify.py`
  - Exit code: `0`; verbatim stdout: `AST_SELF_AUDIT=PASS nodes=3596 | VERSION_C_OK cases=33 abort_alive=True | VERSION_A_OK S1_3_sz=1 prop36_viol=True lem42_sad=True | PERIODIC_PHI_OK diff_checks=35775 init_checks=25440 | ALL_CHECKS_PASSED`.
  - Independent AST audit: `435` lines, stdlib-only `['ast', 'sys']`, `0` float literals, `0` division operators (`float` appears only in `isinstance(node.value, (float, complex))` inside `ast_audit` line 38).

**Verdict: R1 FAIL (`B1`, `B2` [`B2a`/`B2b`], `B3` blocking; repair `B1`–`B3` + `N1`–`N2` for R2 re-audit).**
