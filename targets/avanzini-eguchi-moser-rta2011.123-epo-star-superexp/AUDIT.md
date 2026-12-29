# Independent Hostile Pro R1 Audit: `avanzini-eguchi-moser-rta2011.123-epo-star-superexp`

- **Auditor:** `@audit-2` (hostile, strictly blind Pro R1 audit; `notes/` and `novelty-gate2*` unread)
- **Date (UTC):** 2026-12-29
- **Primary source checked:** Canonical *LIPIcs* VoR PDF of Martin Avanzini, Naohi Eguchi, and Georg Moser, *A Path Order for Rewrite Systems that Compute Exponential Time Functions*, *RTA 2011*, *LIPIcs* Vol. 10, pp. 123–138 (`DOI:10.4230/LIPIcs.RTA.2011.123`, SHA-256 `aa98e4e6d002b5415e417157aee4fa5603d192984f7825e18c022bd431b07d5c`, all 16 pages read directly)
- **Verdict:** **PASS** (`0` blocking defects; `5` minor nits `N1`–`N5`; strict L15 completeness satisfied across all $K \ge 1$ in the exact *RTA 2011* constructor-TRS innermost-rewriting setting)
- **Classification label:** `"written proof, internally audited"`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/verify_epo_k.py`

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Size / Lines / Trailing NL |
|---|---|---|
| `targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/TARGET.md` | `6f78624d7831c3ac1c82a81e1f515a40712f7846d5ac68fb299c2b8a59b24ee6` | 5,797 B / 57 lines / `True` |
| `targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/PROOF.md` | `eb8c69ac4526d946b107f3b6356095096cb75b58c037f883f73d5fba2c4ca1d4` | 46,328 B / 327 lines / `True` |
| `targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/verify_epo_k.py` | `cee4ca51e4deebd8d16414d56bcc997e89702dda571c56274a3b558ad038d706` | 36,122 B / 954 lines / `True` |
| `LIPIcs.RTA.2011.123.pdf` (canonical *LIPIcs* VoR) | `aa98e4e6d002b5415e417157aee4fa5603d192984f7825e18c022bd431b07d5c` | 628,258 B / 16 pages |

## 2. Exact Statement Fidelity, $K = 1$ Faithfulness & L15 Completeness

- **Primary-source verbatim open problem (*RTA 2011*, Section 7 *Conclusion*, p. 137):**
  > *"Based on our characterisation of the class of exponential time function through the order $\mathrm{EPO}^\star$, it is a natural question whether this approach easily generalises to any super-exponential function $2_k$, for $k \in \mathbb{N}$. We studied the possiblity for such generalisations, for instance to the class of double-exponential time functions to some extent. We soon realised that any sound generalisation of $\mathrm{EPO}^\star$ to this class quickly becomes technically much more involved, if possible at all."*
- **Exact *RTA 2011* setting verified:**
  - *RTA 2011* Theorem 3.4 (p. 126), Theorem 6.2 (p. 133), and Theorem 6.9 (p. 136) work over **finite constructor TRSs under innermost rewriting** ($\to_{\mathrm{i}}^{\mathcal{R}}$), and *RTA 2011* Example 3.6 (p. 127, $\mathcal{R}_d$) explicitly shows full (non-innermost) rewriting breaks even $K = 1$. `PROOF.md` matches this exact setting and explicitly discloses Example 3.6.
- **Exact $K = 1$ equivalence verified rule-by-rule against *RTA 2011* Definitions 3.1–3.2 & Lemma 3.3 (p. 126):**
  - At $K = 1$, every $f \in \mathcal{D}$ has $\mathrm{lev}(f) = 1$, giving two tiers ($0$ = normal, $1$ = safe).
  - For basic $l = f(\vec{s}_0; \vec{s}_1) \in \mathcal{B}$, *RTA 2011* Lemma 3.3 implies $s \unrhd_{\mathrm{epo}^\star} t \iff s \unrhd_{/\sim} t$ on constructor terms $s \in T(\mathcal{C}, \mathcal{V})$, so $l \succ^\#_0 t$ coincides identically with $l \rhd_{\mathrm{epo}^\star} t$.
  - Since every $h \in \mathcal{D}$ has $\mathrm{lev}(h) = 1 > 0$, (TC) at $K = 1$ forces every tier-$0$ argument on the RHS to lie in $T(\mathcal{C}, \mathcal{V})$, and (OC) rules (1)–(4) coincide identically with *RTA 2011* Definition 3.2 clauses (1)–(3) (verified directly on *RTA 2011* Example 1.1 $\mathcal{R}_{\mathrm{fib}}$ and Example 3.6 $\mathcal{R}_d$).
- **L15 completeness:** **PASS.** Settles the open question affirmatively for **every** integer $K \ge 1$ simultaneously (soundness for $\mathrm{rc}^{\mathrm{i}}_{\mathcal{R}}(n) \le 2_K(O(n^\ell))$, $\mathrm{NTIME}(2_K(\mathrm{poly}(n)))$, and confluent $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$; completeness via finite orthogonal constructor TRSs for all of $\mathrm{FDTIME}(2_K(\mathrm{poly}(n)))$).

## 3. Hostile Line-by-Line Mathematical Audit

### A. Section 2 — Structural Lemmas (L69–92)
- **Lemma 2.1 (Defined-subterm invariant):** Sound. Checked that (OC) derives $l \succ^{\mathrm{oc}} u$ for every defined subterm $u$ of $r$ (even when $u$ sits inside a non-safe tier $> d$ of another defined symbol, since rule (1) has no defined subterms, rules (3)–(4) require $l \succ^{\mathrm{oc}} t'$ whenever $t' \notin T(\mathcal{C}, \mathcal{V})$, and tiers $\le d$ in rule (4) are strictly in $T(\mathcal{C}, \mathcal{V})$). Checked that $\mathrm{etier}_{\tau_l}(g(\vec{u}_0;\dots;\vec{u}_q)) = \max(\{q\} \cup \{\mathrm{etier}(u) : u \in \vec{u}_q\})$ properly dominates non-safe arguments $\vec{u}_a$ ($a < q$) whenever (TC) holds (explicitly invoked in Subclaim A).
- **Lemma 2.2 (Depth and NF preservation):** Sound. Structural induction on $r$ gives $\mathrm{dp}(r\sigma) \le |r| - 1 + \mathrm{dp}(l\sigma) < \ell + \mathrm{dp}(l\sigma)$ for all $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$, lifting through any context $C$. Constructor-TRS root discipline ensures $t\sigma \in \mathrm{NF}(\mathcal{R})$ for $t \in T(\mathcal{C}, \mathcal{V})$ with $\sigma(x) \in \mathrm{NF}(\mathcal{R})$.

### B. Section 3 — Soundness, Theorem 3.2 & Lemma 3.3 (L94–245)
- **Mixed-radix ordinal $\rho_{\vec{B}}(t)$ & bounds $M_j, B_a^*, B_a^+, \Delta_a, S_j$:** Sound. Checked $0 \le \rho_{\vec{B}}(t) < \Omega_j(\vec{B})$, $2 \le B_0^+ \le \dots \le B_{j-1}^+$, $B_a \le B_a^* \le B_a^+$, and Lemma 3.1 monotonicity. Verified that in case $f \sim g$ at tier $d$, even when $|\vec{t}_d| > |\vec{s}_d|$ (up to $\ell$), $i < \min(|\vec{s}_d|, |\vec{t}_d|)$ with $s_{d,i} \triangleright_{/\sim} t_{d,i}$ guarantees the base-$B_d^+$ tier-$d$ sum strictly decreases by at least $1$, while proper prefix drops (`A11`) are correctly blocked by (OC) rule (4).
- **Direct $\to_{\mathrm{i}}^{\mathcal{R}}$ induction (no $\bot$-completion):** Sound and strictly cleaner than *RTA 2011* Definition 5.8, avoiding any non-linear pattern interference with stuck terms. Verified:
  - Initialization $I_a(t) < B_a^*$ from $D_{\le a}(t) < B_a$.
  - Base case $r_0 = 0$: $\mathrm{rk}(f) = 0$ and $\mathrm{dp}(u) = 0$ for all non-safe arguments force $r \in T(\mathcal{C}, \mathcal{V})$, hence $r\sigma \in \mathrm{NF}(\mathcal{R})$ and $\mathrm{dh}(t) = 1 \le S_j$.
  - **Subclaim A:** Sound (quantified over all $c \in \{1,\dots,j-1\}$ simultaneously during structural induction on $u$). Innermost evaluation guarantees all arguments normalize before a root step at $h(\vec{w}')$ ($q = \mathrm{lev}(h) \le c < j$); outer IH bounds $s_{\mathrm{root}} \le M_q \le M_c$. Caught one harmless display typo (**N1**: L167 omits `1 +` from $\mathrm{dp}(h(\vec{w}')) = 1 + \max_w \mathrm{dp}(w')$, while $1 + (\max_w |w|)(\ell M_c + 1) + \ell M_c = (\max_w |w| + 1)(\ell M_c + 1) \le |u|(\ell M_c + 1)$ still holds identically; also verified $\mathrm{ar}(h) = 0$).
  - **Subclaim B:** Sound across all 4 structural cases. For $\mathrm{lev}(g) = j$, admissibility rules out $\mathrm{lev}(g) > j$, and both $f \succ g$ and $f \sim g$ preserve $I_b(g(\vec{w}')) < B_b^*$ sequentially for $b = 1, \dots, j - 1$ and strictly drop $\rho_{\vec{B}^+}(g(\vec{w}')) \le r_0 - 1$. Crucially, we adversarially tested nesting constructor duplication `c(h(u; v), h(u; v))` into tier 1 feeding `g(u; c(x, y); w) -> g(u; x; g(u; y; w))` and confirmed depth (not tree size) governs the recursion, keeping runtime strictly within $2_2(\mathrm{poly}(n))$.
- **Lemma 3.3 (No tower collapse) & Theorem 1:** Verified every inequality (T1)–(T5), every exponent count in $\Omega_a \le 2_a(O_a Q_a)$ and $\Omega_j \le 2_{j-1}(O_j Q_j)$ (all $a + 1$ resp. $j + 1$ factors via (T3)), $B_a^+ \le 2_a(K_a Q_{a+1})$, and $M_j \le 2_j(C_j Q_j)$ across all $j \in \{1, \dots, K\}$. Verified DAG term-graph simulation matches *RTA 2011* Theorem 6.2 (with memoized DAG equality for non-linear LHS/pattern checks and $\mathrm{poly}(s) \le (2_K(p(n)))^c \implies \text{total time} \le 2_K((c+1)p(n))$ by (T4)).

### C. Section 4 — Orthogonal Completeness, Theorem 2 (L248–308)
- **TM simulation & output reversal:** Sound. Single-work-tape + write-only-output-tape simulation (quadratic slowdown absorbed by (T4)), `q_rev` reversing `O` ($f(w)^R$) onto `O2` ($f(w)$) then self-looping in `q_halt`, taking $\le 2T(|w|) + 2 \le 2_K(p_0(|w|) + 2)$ steps (checked $n = 0$ and $T = 0$).
- **`ed` exact value lemma:** Verified $L(m_0,\dots,m_{d-1}; N) = m_{d-1} + \sum_{i=0}^{d-2} m_i N (N+1)^{d-2-i}$ is strictly invariant under carry steps (including $N = 0$), drops by $1$ on innermost `ed^{(2^a)}`, and evaluates to $N(N+1)^{d-1}$ at $(N,\dots,N)$, giving `clock1(w)` $= 2^{a n(n+1)^{d-1} + b}$ and `sim` applying `step` $2_K(a n(n+1)^{d-1} + b) \ge 2T(n) + 2$ times.
- **Compatibility & Orthogonality:** Checked (TC) and (OC) rule-by-rule for `ed`/`sim1`, `clock1`, `step_p`/`clock_p` ($2 \le p \le K - 1$), `step` (including left/right moves, blank `e`, `q_rev`, `q_halt`), `projO2`, `sim`, `run`, and $K = 1$ unary `run1(x) -> run(x,\dots,x,x)` at `rk = 3`. All rules are finite, constructor, left-linear, and pairwise non-overlapping (orthogonal $\implies$ confluent by Rosen's theorem; innermost-terminating by Theorem 1).

## 4. Verification Script, AST Audit & Clean-Room Adversary Checks

- **Command executed:** `.venv/bin/python -B -W error -u targets/avanzini-eguchi-moser-rta2011.123-epo-star-superexp/verify_epo_k.py`
- **Outcome:** Exit code `0`, empty stderr, printed `ALL_SUITES_PASS`:
  - `AST_SELF_AUDIT=PASS`: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add']`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=8794`.
  - Suite 1: `K=1,2,3` $\times$ `d=1,2,3` complete TRSs, nested `lev=2 -> lev=1`, and non-linear LHS all PASS.
  - Suite 2: All `11` adversarial collapse/bypass rules (`A1`–`A11`) rejected.
  - Suite 3: Exact `ed` outputs, `K=1,2,3` clocks/TM simulations, `I_1 < B_1^*` + strict $\rho_{\vec{B}^+}$ decrease on nested `lev=2 -> lev=1`, and tower inequalities PASS.
- **External AST audit:** `nodes=8794`, `imports=['ast', 'sys']` (pure stdlib), `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=0` (explicit `require`), trailing NL `True` on `TARGET.md`, `PROOF.md`, `verify_epo_k.py`.
- **Independent clean-room adversary tests run by auditor:**
  1. Full 5-arg `cfg(q, L, R, O, O2)` TM with `q_rev` reversal and `a=2, b=2, d=2` at $K = 2$: accepted by `check_trs_epo_k`, exact `clock1([]) = 4`, `clock1([1]) = 64`, and forward output `run([1, 0, 1]) = [0, 1, 0]` (with $a=1, b=0, d=1$) in `785` steps (`PASS`).
  2. Binary-tree depth-vs-size exploit `f(S(u); v; w) -> f(u; c(h(u; v), h(u; v)); w)` feeding `g(u; c(x, y); w) -> g(u; x; g(u; y; w))`: accepted by `EPO*_2`, verified `I_1 < B_1^*` and strict $\rho_{\vec{B}^+}$ decrease on every edge for $n_0 = 0, 1$, and exact output $32$ in `80` steps for $n_0 = 2$ (`PASS`).
  3. Zero-ary defined symbol `z0()`, stuck defined subterm `stuck(u)`, and non-linear LHS `f(S(u); S(u); w)` at $K = 2$: accepted and cleanly terminates (`PASS`).
  4. $K = 3$ adversarial collapse rules (`lev=3` into tier 2, `lev=2` with tier-3 safe var into tier 2): both rejected with `TC_fail` (`PASS`).
  5. *RTA 2011* Examples 1.1 (`R_fib`) and 3.6 (`R_d`): both accepted at $K = 1$ (`PASS`).

## 5. Minor Non-Blocking Nits (`0` Blocking)

- **N1 (`PROOF.md` L167 missing `1 +` in intermediate depth display):** In Subclaim A, when $h(\vec{w}') \notin \mathrm{NF}(\mathcal{R})$ with $\mathrm{ar}(h) \ge 1$, $\mathrm{dp}(h(\vec{w}')) = 1 + \max_w \mathrm{dp}(w')$; the intermediate expression omits `1 +`. Including `1 +` gives $D_{\le c}(l\sigma) + (\max_w |w|)(\ell M_c + 1) + (\ell M_c + 1) = D_{\le c}(l\sigma) + (\max_w |w| + 1)(\ell M_c + 1) \le D_{\le c}(l\sigma) + |u|(\ell M_c + 1)$, so the bound holds verbatim.
- **N2 (`PROOF.md` L240–245 output encoding precision):** For string functions $f : \Sigma^* \to \Sigma^*$ encoded with unary constructors (`e`, `B_c`), unfolding the output DAG to write $f(w)$ onto the output tape takes $O(\mathrm{dp}(t)) = O(2_K(\mathrm{poly}(n)))$ time; for general branching-constructor outputs $t \in T(\mathcal{C}, \mathcal{V})$ (e.g., *RTA 2011* Example 3.6), Theorem 1 outputs the shared-DAG representation of normal forms, matching *RTA 2011* Theorem 6.2 & Avanzini–Moser (*RTA 2010*).
- **N3 (`PROOF.md` L224, L230 minor citation to (T2) at $a = 1$ / $j = 2$):** (T2) is stated for $a \ge 2$ (`L207`), whereas L224 ($a = 1$) and L230 ($j - 1 = 1$) invoke it at height $1$, where $2^m \cdot 2_1(u) = 2_1(u + m)$ holds with equality.
- **N4 (`PROOF.md` L299 vs L261 & `verify_epo_k.py` TM variant):** At $K = 1$, unary `run1(x) -> run(x,\dots,x,x)` at `rk = 3` (noted parenthetically at L299) matches *RTA 2011* Def 6.1's unary `f(s)` syntax; `verify_epo_k.py` tests a simpler 3-arg reversing `cfg(q, L, R)` TM with $a = 1, b = 0$ (auditor independently verified the full 5-arg `cfg` + `q_rev` + $a = 2, b = 2, d = 2$ construction).
- **N5 (`TARGET.md` frontmatter stale & verifier filename):** `TARGET.md` still has `status: screened` and references the screening script `verify.py` rather than `verify_epo_k.py`. Also note `PROOF.md` defines $\succ_{\mathrm{epo}^\star_K}$ directly on constructor rules $l \to r$ ($l \in \mathcal{B}$) rather than on arbitrary terms $T(\mathcal{F}, \mathcal{V})$ (sufficient for constructor-TRS compatibility and identical to $\mathrm{EPO}^\star$ on constructor rules at $K = 1$).

## 6. Gate 2 / Gate 3 Novelty & Prior-Art Caveats

- **CRITICAL — Check Eguchi & Avanzini–Moser follow-ups (2011–2026):** Because `PROOF.md` Section 6 notes `429`/`500` residuals at Gate 1, Gate 2/3 MUST thoroughly inspect:
  1. **Naohi Eguchi (2015)**, *EPTCS* 183 (`doi:10.4204/EPTCS.183.3` — one of the two OpenCitations citers of `LIPIcs.RTA.2011.123`) and all other 2011–2026 papers by **Naohi Eguchi**, **Martin Avanzini**, **Georg Moser**, **Carsten Fuhs**, **Nao Hirokawa**, **Jean-Yves Marion**, **Romain Péchoux**, and **Emmanuel Hainry** on path orders for elementary / double-exponential / $k$-fold exponential time (`EPO*`, `POP*`, `LMPO`, `EPO`, safe nested recursion, tiered path orders).
  2. `arXiv:1010.1128` (the technical report [3] of *RTA 2011*) and any journal version of *RTA 2011* (`10.4230/LIPIcs.RTA.2011.123`) to verify whether the authors later resolved or narrowed Section 7's open question.
