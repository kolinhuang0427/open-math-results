# Blind Adversarial Audit Report: `afi-brics9849-bccspstar-failure-preorder`

- **Auditor:** `n2-audit-2` (temporary blind auditor, `gemini-4-neon-2-high`; `notes/` not consulted in R1 or R2)
- **Date:** 2026-12-29 UTC
- **Verdict:** **PASS (R2 — R1 blocking defects B1–B2 and all 7 minor nits M1–M7 cleanly closed; 0 remaining blocking defects)**
- **Label:** `"counterexample, verified by exact computation"` (internal audit only; not external peer review)

## Audited Artifacts & SHA-256 Hashes

### R2 (Verified Current — PASS)
- `targets/afi-brics9849-bccspstar-failure-preorder/TARGET.md`: `fd3bcd27e0f769c44415987b9c19511b03c0eeb35d76204bbe1c9f7a4838cbc0`
- `targets/afi-brics9849-bccspstar-failure-preorder/PROOF.md`: `8fbd1575476e432541321171f6c9e5c10bd857f2a08943e0515053ee7781f658`
- `targets/afi-brics9849-bccspstar-failure-preorder/verify.py`: `0a0e4869c970252cc004178bb8bb74d41bf6311efba1de2f023868d782de006b`

### R1 (Superseded — FAIL)
- `TARGET.md`: `4105698e1eebe63d70925313a0f1194536e22a737577ac9efbdcb8f5ac8ff85a`
- `PROOF.md`: `e157a9ba1b7ae0a84eaa50dae5a3fdf4a2be1f749ae1f6d80f73bfbd1f1816c1`
- `verify.py`: `39a4cda948d3e0d05962cadbdce4f562984a9243dde6d7987f537e7db2277a5f`

### Primary Source PDF
- Fetched directly from `https://tidsskrift.dk/brics/article/download/19494/17116` (via `doi:10.7146/brics.v5i49.19494`, 17 pages, inspected visually as rendered page images):
  - `brics-rs-98-49.pdf`: `f2b0b618224c5b2792d51b007eff18a1ae5a4742d6ea90757de8f1037b1d4949`

---

## 1. Primary-Source Statement & Definition Fidelity

Checked visually against the rendered pages of L. Aceto, Wan Fokkink (cover: Willem Jan Fokkink), and A. Ingólfsdóttir, *A Cook's Tour of Equational Axiomatizations for Prefix Iteration*, BRICS Report Series **RS-98-49** (cover & p. 17: **December 1998**, 14 pp.; also *FoSSaCS '98*, LNCS 1378, 1998, pp. 20–34):

- **Verbatim conjecture (§5 *Further Work*, printed p. 13 / PDF p. 15):**
  > "To our mind, the most important omission is a complete proof system for failures semantics [4] over BCCS with prefix iteration. We conjecture that a complete axiomatization for the failure preorder can be obtained by adding the laws
  > $$a.(x+y) \le a.x + a.(y+z), \quad a.a^*(x+y) \le a.a^*x + a.a^*(y+z), \quad a.a^*x \le a^*a.(x+y), \quad a^*(x+y+a.(y+z)) \le a^*(x+a.(y+z)) + y, \quad a^*x \le a^*(x+a.y)$$
  > to those for bisimulation equivalence (cf. Table 2), and we are currently working on the details of such a proof."
  - **Match:** Exact wording and exact mathematical formulas in both `TARGET.md` L11–13 and `PROOF.md` L6–14 (with added labels `(F1)`–`(F5)` now explicitly disclosed in `PROOF.md` L5). Operator precedence is unambiguous: $a^*$ and $a.$ are unary, so $a.a^*x = a.(a^*(x))$ and $a^*a.(x+y) = a^*(a.(x+y))$.
- **Syntax & operational semantics (§3.1–3.2, Table 1, printed pp. 4–5 / PDF pp. 6–7):** Non-empty $\mathrm{Act}$, $\mathrm{Lab} = \mathrm{Act} \cup \{\checkmark\}$ ($\checkmark \notin \mathrm{Act}$), grammar $P ::= \mathbf{0} \mid \mathbf{1} \mid a.P \mid P + P \mid a^*P$, and all six SOS rules match `PROOF.md` L29–34.
- **Bisimulation system $\mathcal{F}$ (Table 2, printed p. 6 / PDF p. 8):** A1–A4, PA1, PA2 match `PROOF.md` L40–42 verbatim. No hidden inference rules: $\mathcal{T} \vdash P \le Q$ is derivability in standard inequational logic (with $P = Q$ shorthand for $P \le Q$ and $Q \le P$).
- **Readiness system $\mathcal{E}_R$ (§4.1 & §4.3, printed pp. 7 & 9 / PDF pp. 9 & 11):** RS1, RS2, R1, R2, and R3 (as exact equality `=`) match `PROOF.md` L44–48 verbatim.
- **Failure preorder direction & definition:** The paper defers the formal definition of $\mathrm{failures}(s)$ to Brookes–Hoare–Roscoe `[4]`, while defining $\mathrm{readies}(s)$ in Defn. 2.2 (printed p. 4 / PDF p. 6) over $\varsigma \in \mathrm{Lab}^*, X \subseteq \mathrm{Lab}$ with $\sqsubseteq_R$ ordered by direct inclusion. The direction of `(F1)`–`(F5)` uniquely fixes direct inclusion $\mathrm{failures}(P) \subseteq \mathrm{failures}(Q)$. `PROOF.md` L36–38 now uses $\varsigma \in \mathrm{Lab}^*, X \subseteq \mathrm{Lab}$ and discloses both this deferral and validity across all four `(trace, refusal)` variants.

---

## 2. Independent Mathematical Audit & R1 → R2 Closure

### 2.1 Lemma 1 (Soundness of $a^*P + a.a^*Q \sqsubseteq_F a^*(P + a.Q)$) — **AIRTIGHT**
Verified all five cases exhaustively over all witnessing derivations $L \xrightarrow{\varsigma} s$ ($\varsigma \in \mathrm{Lab}^*$) and all $X \subseteq \mathrm{Lab}$ (hence also all $X \subseteq \mathrm{Act}$ and all finite $X$):
- $\varsigma = \varepsilon$: $\mathrm{initials}(L) = \{a\} \cup \mathrm{initials}(P) = \mathrm{initials}(R)$.
- $\varsigma = a^k$ ($k \ge 1$) looping inside $a^*P$: $s = a^*P$, matched by $R \xrightarrow{a^k} R$ with identical initials.
- $\varsigma = a^k \varsigma'$ ($k \ge 0$, $|\varsigma'| \ge 1$) exiting $a^*P$ into $P$ (including $\varsigma = \checkmark$ via $k = 0, \varsigma' = \checkmark$): $P \xrightarrow{\xi} P_1 \xrightarrow{\varsigma''} s$ lifts to $R \xrightarrow{a^k} R \xrightarrow{\xi} P_1 \xrightarrow{\varsigma''} s$, taking $t = s$.
- $\varsigma = a^k$ ($k \ge 1$) via $a.a^*Q$ looping in $a^*Q$: $s = a^*Q$, matched by $R \xrightarrow{a^{k-1}} R \xrightarrow{a} Q$ with $\mathrm{initials}(Q) \subseteq \{a\} \cup \mathrm{initials}(Q) = \mathrm{initials}(s)$ (and $\checkmark \in \mathrm{initials}(Q) \iff \checkmark \in \mathrm{initials}(a^*Q)$ since $a \neq \checkmark$).
- $\varsigma = a^k \varsigma'$ ($k \ge 1$, $|\varsigma'| \ge 1$) via $a.a^*Q$ exiting $a^*Q$ into $Q$: matched by $R \xrightarrow{a^{k-1}} R \xrightarrow{a} Q \xrightarrow{\varsigma'} s$, taking $t = s$.

All states are stable (no $\tau$-transitions). Both closed witnesses — $a^*\mathbf{1} + a.a^*\mathbf{0} \sqsubseteq_F a^*(\mathbf{1} + a.\mathbf{0})$ (for all $|\mathrm{Act}| \ge 1$) and $a^*(b.\mathbf{0}) + a.a^*\mathbf{0} \sqsubseteq_F a^*(b.\mathbf{0} + a.\mathbf{0})$ ($\mathbf{1}$-free, for all $|\mathrm{Act}| \ge 2$) — hold strictly under all four combinations $(\mathrm{Act}^*, \mathcal{P}(\mathrm{Act}))$, $(\mathrm{Act}^*, \mathcal{P}(\mathrm{Lab}))$, $(\mathrm{Lab}^*, \mathcal{P}(\mathrm{Act}))$, and $(\mathrm{Lab}^*, \mathcal{P}(\mathrm{Lab}))$ (with identical accepted $\checkmark$-traces).

### 2.2 R1 Blocking Defects — **ALL CLOSED**

- **B1 CLOSED** (`PROOF.md` L80, L94, L99–100, L109–110; `TARGET.md` L22):
  - `PROOF.md` L80 and `TARGET.md` L22 now define $+_{M_3}$ by the explicit Cayley table — equivalently, the join of the auxiliary linear order $0 \prec 2 \prec 1$ — explicitly stating it is **not** the join of $\le$ (since $0 \not\le 2$ and $0 + 2 = 2 \neq 1 = 0 \vee_{\le} 2$).
  - `PROOF.md` L94 validly deduces **(A1)–(A4)** from $+$ being the join of $0 \prec 2 \prec 1$ with bottom $0$, records the helper facts $u + v = 1 \iff (u = 1 \text{ or } v = 1)$, $\{0, 1\} + \{0, 1\} \subseteq \{0, 1\}$, and $\{1, 2\} + M_3 \subseteq \{1, 2\}$, and proves monotonicity of $+$ w.r.t. $\le$ directly using $1$ being both $+$-absorbing and $\le$-top (two-argument monotonicity follows by transitivity from one-argument monotonicity in each slot). Monotonicity of $f_a, s_a, f_b, s_b$ holds since $g(1) = 1$ is top.
  - `PROOF.md` L99–100 now explicitly handle the non-trivial $\mathrm{LHS} = 0$ cases of **(F1)** and **(F2)** for $a$ via $+$-closure of $\{0, 1\}$ (both sides lie in $\{0, 1\}$, never $2$, so $0 \le \mathrm{RHS}$), and tighten the $x = 2 \implies y = 1$ step in **(F2)**.
  - `PROOF.md` L110 replaces the false $\le$-join claim for **(RS1)** with the exact chain argument: $\mathrm{im}(f_a) = \{0, 1\}$ and $\mathrm{im}(f_b) = \{1, 2\}$ are chains under $\le$ on which $+$ coincides with the $\le$-join (noting $x \le x + y$ fails at $(0, 2)$).
- **B2 CLOSED** (`PROOF.md` L138; `verify.py` L259–375):
  - `verify.py` §4 now checks exact failure-preorder soundness across all four `(allow_tick_trace, mask)` combinations for **F1–F5** (`RS2 = F5`), **RS1** (`pool[:7]^3`), **R1**, **R2**, and **R3** (both directions, `pool[:4]^4`, $b' \in \{a, b\}$), Lemma 1 (`pool^2`), strict forward/non-reverse inclusion of both closed witnesses, exact readiness-preorder incomparability of both witnesses (`ready_leq_exact` with `lab_mask`, `allow_tick_trace=True`), and the `a.1 </=_F a.0` sanity check under `(Lab*, Lab)`.
  - Every axiom formula in `verify.py` L265–305 was re-checked line-by-line against `BRICS-RS-98-49` and matches `PROOF.md` L138 accurately.

### 2.3 Verification of New Hand Proofs of (R1)–(R3) (`PROOF.md` L109, L112–115) — **AIRTIGHT**
- **Alphabet reduction (L109):** Because $f_b = s_b = (2, 1, 2)$ is identical for all $b \in \mathrm{Act} \setminus \{a\}$, checking $(a', b') \in \{a, b\}^2$ (or $(a, a)$ when $|\mathrm{Act}| = 1$) covers all $\mathrm{Act}$ (including $|\mathrm{Act}| \ge 3$ and infinite $\mathrm{Act}$). Verified.
- **(R1) (L112):** $\mathrm{im}(f_{a'}) = \{c_{a'}, 1\}$ ($c_a = 0, c_b = 2$) is $+$-closed with $c_{a'} < 1$ and $f_{a'}(u) = 1 \iff u = 1$; if LHS $= 1$, then $1 \in \{f_{b'}(x), f_{b'}(y), v\}$, forcing RHS $= 1$. Verified.
- **(R2) (L113):** For $a' = b \neq a$, $f_b \circ s_b = f_b$ reduces to (R1). For $a' = a$, both sides lie in $\{0, 1\}$ and $f_a(s_a(u)) = 0 \iff u = 2$; if RHS $= 0$, then $f_{b'}(x) + v = 2$ and $f_{b'}(y) + w = 2$, so $f_{b'}(y) \in \{0, 2\}$ and $f_{b'}(x) + f_{b'}(y) + v = 2$, giving LHS $= 0$. Verified.
- **(R3) (L114):** With $t := f_{b'}(x) + v + f_{a'}(f_{b'}(y) + w)$, both sides lie in $\{1, 2\}$. For $a' = b \neq a$, LHS $= 1 \iff (t = 1 \text{ or } f_{b'}(y) = 1) \iff$ RHS $= 1$. For $a' = a$, RHS $= 2 \iff (t = 2 \text{ and } f_{b'}(y) \in \{0, 2\})$ while LHS $= 2 \iff t + f_{b'}(y) = 2$; conversely, $t + f_{b'}(y) = 2$ excludes $t = 0$ (which forces $f_{b'}(y) = 2$, hence $b' \neq a$ since $\mathrm{im}(f_a) = \{0, 1\}$, hence $f_{b'}(x) \in \{1, 2\}$ and $t \in \{1, 2\}$), forcing $t = 2$. Verified exact!

### 2.4 R1 Minor Nits M1–M7 — **ALL CLOSED**
- **M1:** Updated to `December 1998` (`28.0 yr`) with OJS June 1998 note in `TARGET.md` L8–9, `PROOF.md` L4, `verify.py` L8.
- **M2:** `PROOF.md` L36–38 uses $\varsigma \in \mathrm{Lab}^*$; `verify.py` checks all 4 `(trace, refusal)` combinations plus `assert not fail_leq_exact(pref("a", ONE), pref("a", ZERO), lab_mask, True)` (L321).
- **M3:** `PROOF.md` L5 discloses `labels (F1)–(F5) added, unlabeled in original`.
- **M4:** `PROOF.md` L66 corrects $\varsigma = \checkmark$ to case 3 ($k = 0, \varsigma' = \checkmark$).
- **M5:** `PROOF.md` L102–103, L104, L107 record $\{1, 2\} + M_3 \subseteq \{1, 2\}$; L109 notes $\{a, b\}^2$ sufficiency; L112–114 give complete hand proofs of (R1)–(R3).
- **M6:** `verify.py` L369–375 replaces the overstated comment with exact `ready_leq_exact` incomparability assertions (and strict `fail_leq_exact` checks at L363–368).
- **M7:** Added explicit `## 5. Non-Claims` to `PROOF.md` (L142–148) and `## Non-Claims` to `TARGET.md` (L24–25).
- **Hash sync:** `TARGET.md` L16–19 hashes and stdout receipt match the actual R2 files verbatim.

---

## 3. Computational Verification

### 3.1 R2 Candidate Verifier (verbatim)

- **Command:**
  ```
  .venv/bin/python -B -W error -u targets/afi-brics9849-bccspstar-failure-preorder/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  ALL_CHECKS_PASSED AST_NODES=3360 M3_AXIOM_CHECKS=1200 SOUND_CHECKS=16844 WITNESS_LHS=1 WITNESS_RHS=2 ONE_FREE_LHS=1 ONE_FREE_RHS=2
  ```
- **Code & count audit of R2 `verify.py`:** Pure stdlib (`ast`, `itertools`), zero floats, zero banned operators, self-AST-audited. Check counts verified exact:
  - `M3_AXIOM_CHECKS = 2*(3*2 + 9*3 + 27*3) + 4*(81*3) = 228 + 972 = 1200`.
  - `SOUND_CHECKS = 4*(6*7^3 + 4*4^4 + 2*2*4^4 + 10^2 + 4) + 4 = 4*(2058 + 1024 + 1024 + 100 + 4) + 4 = 16844` (plus the 1 uncounted `a.1 </=_F a.0` assertion at L321).
  - Note: in `fail_leq_exact` / `ready_leq_exact`, the reachable state-pair graph is finite because every `BCCS^{p*}` term has finitely many reachable subterms (plus `0`).

### 3.2 Independent Clean-Room Sanity Checks (from R1; $M_3$ carrier/table/ops unchanged in R2)

Executed `clean_audit.py` in conversation scratch (exit code `0`, `-B -W error`), implementing $M_3$ and LTS/failure/readiness decision procedures from scratch directly from `BRICS-RS-98-49`:
- Verified `ADD_TABLE` equals the join of $0 \prec 2 \prec 1$ (differing from $\vee_{\le}$ at `(0, 2)` and `(2, 0)`), `0` is not bottom of $(M_3, \le)$, $\vee_{\le}$ fails A4, $s_a$ is not monotone under $0 \prec 2 \prec 1$, and $x \le x + y$ fails at `(0, 2)`.
- Verified all of A1–A4, PA1–PA2, F1–F5, RS1–RS2, and R1–R3 (exact equality) on $M_3$ across 3 distinct actions $\{a, b, c\}$ and all variable assignments, plus $\le$-monotonicity of $+, f_x, s_x$.
- Verified no 2-element countermodel exists for $a^*x + a.a^*y \le a^*(x + a.y)$ (up to poset isomorphism), so $M_3$ is minimal.
- Verified `a.1 <=_F a.0` is `True` under `(Act*, Lab)` and `False` under `(Lab*, Lab)`.
- Verified both closed witnesses strictly hold under all 4 semantics `(Act*, Act)`, `(Act*, Lab)`, `(Lab*, Act)`, `(Lab*, Lab)` and are strictly incomparable under readiness preorder $\sqsubseteq_R$ (hence not bisimilar).
- Verified Lemma 1 on all $14 \times 14 \times 4 = 784$ instances, and F1–F5, RS1, R1–R3 (readiness equality) on $9{,}116$ instances under `(Lab*, Lab)`.
- Verified brute-force depth-7 trace-enumeration failure sets over $\{a, b, \checkmark\}$: $|F(w_{1,L})| = 86 < 114 = |F(w_{1,R})|$ and $|F(w_{2,L})| = 86 < 114 = |F(w_{2,R})|$.
- Verified the $\mathbf{1}$-free $\{a\}$-subalgebra of $M_3$ generated by $0$ is $\{0, 1\}$.

### 3.3 Remaining Non-Blocking Observations (0 Defects)
- `verify.py` L332 iterates 2-variable laws (`RS1`, `F3`, `F5`) over `pool[:7]^3`, checking each `(x, y)` pair 7 times redundantly (matches `PROOF.md` L138's `pool[:7]^3` statement; harmless).
- `verify.py` L321 asserts the `(Lab*, Lab)` `False` branch of `a.1 <=_F a.0`; its comment also mentions `Act*` ignores tick-traces (not asserted separately; harmless).

### 3.4 Bounded Literature Spot-Check (Not a Substitute for Gate 3)
Checked Crossref and Semantic Scholar citations for `10.1007/BFb0053539` (9 citations on S2) and `10.7146/brics.v5i49.19494` (6 citations on S2), plus web searches on Aceto/Fokkink/Ingólfsdóttir prefix iteration + failures preorder (OpenAlex list endpoint hit daily-budget rate limit; DBLP API returned empty body). No publication solving or refuting the §5 conjecture was encountered in this bounded spot-check. Gate 3 novelty verification remains separate from this audit.

---

## 4. Explicit Non-Claims

- **$\mathbf{1}$-free fragment for $|\mathrm{Act}| = 1$:** Not settled by $M_3$ (its $0$-generated $\{a\}$-subalgebra is $\{0, 1\}$, missing $2$) and not claimed.
- **Failure equivalence & alternative complete systems:** Not settled whether $\mathcal{F} \cup \{\text{F1–F5}\}$ extended with $a^*x + a.a^*y \le a^*(x + a.y)$ (or any other finite set of axioms) is complete for $\sqsubseteq_F$ or $\simeq_F$, nor whether $\mathcal{F} \cup \{\text{F1–F5}\}$ fails to prove a valid failure *equivalence* (both witnesses are strict inequalities).
- **Finer decorated-trace semantics:** Lemma 1 is not claimed to hold for readiness ($\sqsubseteq_R$) or failure-trace ($\sqsubseteq_{FT}$) preorders (both witnesses fail both $\sqsubseteq_R$ and $\sqsubseteq_{FT}$).
- **Reverse-inclusion (CSP refinement) preorder:** Not addressed; `(F1)`–`(F5)` are stated for direct inclusion $\mathrm{failures}(P) \subseteq \mathrm{failures}(Q)$.
- **Audit status:** Internal blind audit and exact computational verification; not mechanized in a proof assistant and not external peer review. Gate 3 novelty clearance is separate.
