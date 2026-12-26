# Blind Adversarial Audit (Pass 1): `kudlek-1207.7149-upda-1way`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *EPTCS* 88 / `arXiv:1207.7149v1` VoR PDF and landing page; did NOT read `notes/`)
- **Target:** `targets/kudlek-1207.7149-upda-1way/`
- **Verdict:** **`PASS`** (zero blocking defects; 4 minor non-blocking expository nits recorded below)

---

## 1. Primary Source & VoR Metadata Verification

Fetched `https://arxiv.org/pdf/1207.7149`, verified `https://doi.org/10.4204/EPTCS.88.7` (`HTTP 302 -> http://arxiv.org/abs/1207.7149v1`), and visually inspected all `8` pages of the compiled VoR PDF:
- **Bytes / Pages / SHA-256:** `84,546` bytes, `8` pages, SHA-256 `3835f3317a426730038615c6d6bd26c3047e277aa82eebdd7f74665cc37a0eba` — exact match with `TARGET.md`.
- **Venue / Dates / License:** Manfred Kudlek, *"On the Existence of Universal Finite or Pushdown Automata"*, *DCM 2011*, *EPTCS* **88**, pp. 79–86 (2012), `arXiv:1207.7149v1` (submitted `2012-07-31 02:06:56 UTC`), arXiv non-exclusive distribution license; p. 79 footnote confirms Manfred Kudlek passed away June 18, 2012 prior to publication.
- **Exact Verbatim Conjecture (VoR §6 *Outlook*, p. 85, visually verified):**
  > *"Further research has to be done on encoding and decoding device. Our conjecture is that 1-way deterministic are not sufficient for the existence of a universal pushdown automaton."*
  Directly follows the sentence on *"2-way deterministic pushdown transducers"*, confirming the omitted noun phrase `[pushdown transducers]`.
- **Ambient Definitions (VoR §2–§4, pp. 79–84, visually verified):** Kudlek defines PDTs/DPDTs (p. 80) and adopts quasi-lettering normal form while also illustrating length-2 pushes ($T_1, T_2, T_3$); considers both $R(M)\#w$ and reversed $w\#R(M)$ (p. 81); notes that unlike FSTs, PDTs do not preserve $\mathbf{CF}$; and builds a 2-way PDT universal PDA in §4 (pp. 83–84). `TARGET.md` and `PROOF.md` match the VoR cleanly and strengthen the negative theorem by dropping any inverse-decoder or $\tau(\mathbf{CF}) \subseteq \mathbf{CF}$ assumption.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1. Section 1 (Definitions & Endmarker / Acceptance Models)
- Allows optional explicit endmarker $\dashv$ (making the impossibility strictly stronger than the markerless model; in a deterministic markerless `1-DPDT`, all applicable $\lambda$-moves after reading the final input symbol execute before reaching a no-$\lambda$ reading/halting step $t_{\mathrm{read}}$).
- Allows arbitrary bounded-length pushes/outputs and final-state or empty-stack acceptance.

### 2.2. Lemma 1 (Uniform Periodic Structure of $\tau(z 0^m)$)
- **Valley-time pigeonhole (`PROOF.md` lines 31–44):** Since $\tau(z 0^m)$ is defined for all $m \ge 0$, the infinite deterministic run $\mathcal{R}$ on $z 0^\omega$ cannot enter a $\lambda$-loop or dead state and reads infinitely many `0`s. The valley sequence $t_{\mathrm{start}} \le t_1 < t_2 < \cdots$ satisfies $|\gamma(t_1)| \le |\gamma(t_2)| \le \cdots$ and $|\gamma(t)| \ge |\gamma(t_k)|$ for all $t \ge t_k$. Thus from $t_{k_1}$ onward, $\mathcal{R}$ never inspects stack cells strictly below height $|\gamma(t_{k_1})|$, so the entire relative suffix — including relative heights, valley times, and the first returning valley $t_{k_2}$ with $(q(t_{k_2}), X(t_{k_2})) = (q^*, X^*)$ — is uniquely determined by $(q^*, X^*) \in Q_T \times \Delta_T$ alone. Because $\mathcal{R}$ cannot enter a $\lambda$-loop above height $|\gamma(t_{k_1})|$, $P \ge 1$ is forced.
- **Reading configuration at $m = m_0 + j P$ (`PROOF.md` lines 45–50):** Choosing $t_{\mathrm{read}} \in [t_{k_1}, t_{k_2})$ canonically (e.g., the first reading step in $[t_{k_1}, t_{k_2})$), $T$ has no applicable $\lambda$-move at $t_{\mathrm{read}}$ and stands in $(q_{\mathrm{read}}, \gamma_{\mathrm{bot}} \alpha^j \beta_{\mathrm{read}})$ with emitted prefix $u_{\mathrm{pre}} v_{\mathrm{cyc}}^j$, where $v_{\mathrm{cyc}}$ is a cyclic rotation of $v$ and $(P, q_{\mathrm{read}}, \beta_{\mathrm{read}}, \alpha, v_{\mathrm{cyc}})$ depends solely on $(q^*, X^*)$.
- **Endmarker popping analysis (`PROOF.md` lines 52–68):**
  - *Case 1* (halts in $\beta_{\mathrm{read}}$ or $\alpha = \lambda$): post-$\dashv$ output is constant $w_{\mathrm{end}}$, giving $(P, v_{\mathrm{cyc}}, \lambda)$.
  - *Case 2* (pops all of $\beta_{\mathrm{read}}$ into $q_1$ atop $\gamma_{\mathrm{bot}} \alpha^j$, $\alpha \neq \lambda$): during $\lambda$-moves from $(q, \alpha)$, temporary pushes onto $\alpha$ do not inspect below $\alpha$ until the entire copy of $\alpha$ is popped; divergence inside $\alpha$ cannot occur on the orbit $q_1, q_2, \dots$ because $\tau(z 0^{m_0 + jP})$ is defined for all $j \ge 0$. Both Subcase 2a (halts in $\alpha$ at $q_{s_0 + 1}$, giving $(P, v_{\mathrm{cyc}}, \lambda)$) and Subcase 2b (enters cycle of period $D \in \{1, \dots, |Q_T|\}$ and output $w_{\mathrm{cyc}}$, giving $(D P, v_{\mathrm{cyc}}^D, w_{\mathrm{cyc}})$) depend solely on $(q^*, X^*)$ — including the edge case $|\gamma(t_{k_1})| = 1$ ($\gamma_{\mathrm{bot}} = \lambda$, empty stack at base -> $w_{\mathrm{bot}} = \lambda$).
  - Hence $|\mathcal{F}_T| \le |Q_T| \cdot |\Delta_T|$ is exact and completely independent of $z$. **Verified.**

### 2.3. Lemma 2 (Uniform Step-Size Lemma for $A V^r B W^r C \in L$)
- **CNF conversion & $\lambda$ handling (`PROOF.md` lines 74–79):** Since $\mathbf{CF}$ is closed under inverse homomorphism, $L' = h^{-1}(L)$ depends only on $(L, V, W)$. A CNF grammar $G$ for $L' \setminus \{\lambda\}$ ($g = |V_G| \ge 1$) satisfies $A \alpha^r B \beta^r C \in L(G) \iff A V^r B W^r C \in L$ for all $r \ge 1$ because $|A \alpha^r B \beta^r C| \ge 2r \ge 2 > 0$. Both final-state and empty-stack `1-NPDA`s recognize CFLs, so $L = L(U)$ is handled uniformly.
- **Marked-leaf skeleton & off-chain purity (`PROOF.md` lines 81–87):** Marking all $L_0$ leaves of $A, B, C$ plus the **last** $\alpha$ and **first** $\beta$ gives $K_{\mathrm{mark}} = L_0 + 2$ marked leaves, $L_0 + 1$ branching nodes in $\mathcal{M}$, and at most $2 K_{\mathrm{mark}} - 1 = 2 L_0 + 3$ maximal unbranching chains (exact even when $A = B = C = \lambda$, where $K_{\mathrm{mark}} = 2$ yields $\le 3$ chains). Even when $B = \lambda$, the marked last $\alpha$ and first $\beta$ separate the two maximal unmarked runs ($\alpha^{r-1}$ and $\beta^{r-1}$), guaranteeing: (1) every off-chain subtree is pure-$\alpha$ or pure-$\beta$; (2) along any single unbranching chain, all left off-chain children share one type and all right off-chain children share one type (otherwise the marked last $\alpha$ or first $\beta$ would force a branching node inside the chain).
- **Two-step shrinking & exactness of reverse re-insertion (`PROOF.md` lines 88–99):**
  - Step 1 shrinks lowest deep pure subtrees (height $g + 1$ -> yield $\le 2^g$, pump $1 \le a + b \le 2^g - 1 < M_1$).
  - Step 2 shrinks unbranching chains of length $\ge g + 1$ ($\le g$ off-chain subtrees of yield $\le 2^{g-1} < 2^g$, pump $1 \le a + b \le g 2^g = M_1$).
  - Core bound: $r_1 + r_2 \le 2 + (2 L_0 + 3) g 2^g = R_{\mathrm{core}}$ (branching nodes have 0 off-chain children; marked leaves have 0 children).
  - **Zero double-counting check:** Because Step 1 excises inner pure-subtree contexts *before* Step 2 excises enclosing chain contexts, each Step 2 context $\Delta_{\mathrm{out}}$ stores the already-shrunken subtree $v_{\mathrm{shrunk}}$ (whose counts $(a_{\mathrm{out}}, b_{\mathrm{out}})$ exclude $\Delta_{\mathrm{in}}$). Reversing the excision sequence inserts $1 + k_{\mathrm{out}}$ copies of $\Delta_{\mathrm{out}}$ and then inserts $1 + k_{\mathrm{in}}$ copies of $\Delta_{\mathrm{in}}$ at the *single* canonical node $w_{\mathrm{in}}$ inside the innermost copy of $\Delta_{\mathrm{out}}$, yielding exact additive increments $\sum_j k_j a_j$ and $\sum_j k_j b_j$ in $(\dagger)$.
- **Sign balancing & single-variable degenerate case (`PROOF.md` lines 100–113):** For $r > (M_1 + 1) R_{\mathrm{core}}$, $\sum (a_j + b_j) \ge 2r - R_{\mathrm{core}} > M_1 R_{\mathrm{core}}$ forces $t > R_{\mathrm{core}} \ge |r_2 - r_1| = |\sum (a_j - b_j)|$, ruling out all $a_j > b_j$ and all $a_j < b_j$. Either some $a_j = b_j \ge 1$ ($d = a_j \le M_1$) or $a_{j_1} > b_{j_1}$ and $a_{j_2} < b_{j_2}$ give $d = a_{j_1} b_{j_2} - a_{j_2} b_{j_1} \in [1, M_1^2]$ ($a_{j_1} b_{j_2} \ge (b_{j_1}+1)(a_{j_2}+1) \ge a_{j_2} b_{j_1} + 1$). Single-variable cases ($W = \lambda$ or $V = \lambda$) work identically with $L_0 + 1$ marked leaves ($\le 2 L_0 + 1$ chains, including $L_0 = 0$). **Verified.**

### 2.4. Theorem 1 & Corollary 2
- **Theorem 1 (`PROOF.md` lines 117–133):** $\mathcal{F}_T \neq \emptyset$ (else $\tau(R(M_1)\# 0^m)$ is not total), $M^* \ge 1$ depends solely on $(T, U)$ (completely independent of $A_N, B_N, C_N, R(M_N)$). Picking prime $N > M^*$ yields $\gcd(P', N) = 1$, forcing $S_N = r^* + N \mathbb{N}$ (infinite, minimum gap $N \ge 2$). Both $(V, W) = (\lambda, \lambda)$ ($S_N \in \{\emptyset, \mathbb{N}\}$) and $(V, W) \neq (\lambda, \lambda)$ ($N \mid d \le M^* < N$) yield immediate contradictions. **Verified.**
- **Corollary 2 (`PROOF.md` lines 137–149):** Running $T$ on $0^\omega$ fixes a single $(P, v_{\mathrm{cyc}}, \alpha)$ independent of $N$. For $s_N = \# R(M_N)\dashv$ of fixed length $L_N$: either popping into $\alpha^j$ stays bounded in $j$ (giving $(P, v_{\mathrm{cyc}}, \lambda)$), or at the first position $i^*$ where popping is unbounded in $j$, for all $j > c_1(N)$ the finite prefix up to $i^*$ emits a fixed string and leaves a fixed finite stack suffix $\eta_N$ atop $\gamma_{\mathrm{bot}} \alpha^{j - c_1(N)}$; the unbounded $\lambda$-chain at $i^*$ must pop all of $\eta_N$ in fixed steps into a fixed state $q_1 \in Q_T$ and cannot halt or stop on $\lambda$-moves inside $\alpha$ (else popping depth at $i^*$ would be bounded), so its $\pi_\alpha$-orbit cycles with period $D \in \{1, \dots, |Q_T|\}$ and output $w_{\mathrm{cyc}}$ (at most $|Q_T|$ possible cycles, depending solely on $T$), popping all remaining $\alpha$'s down to $\gamma_{\mathrm{bot}}$ and finishing $s_N$ with a fixed $C_N$. **Verified.**

### 2.5. Minor Non-Blocking Expository Nits (No Fix Required)
1. `PROOF.md` line 58: when defining the partial transition map $\pi_\alpha$ for arbitrary $q \in Q_T$, a third outcome (*"diverges in a $\lambda$-loop inside $\alpha$"*) can exist for unreachable $q \in Q_T$, though it cannot occur along the orbit $q_1, q_2, \dots$ because $\tau(z 0^{m_0 + jP})$ is defined for all $j \ge 0$.
2. `PROOF.md` line 45: choosing $t_{\mathrm{read}} \in [t_{k_1}, t_{k_2})$ canonically (e.g., the *first* reading step in $[t_{k_1}, t_{k_2})$) makes the functional dependence of $(P', V, W)$ on $(q^*, X^*)$ (and hence $|\mathcal{F}_T| \le |Q_T| |\Delta_T|$) completely explicit.
3. `PROOF.md` line 16 vs Kudlek p. 80: Kudlek's general (non-quasi-lettering) DPDT allows bounded-length input/stack prefixes; standard finite-control buffering reduces any such machine to single-symbol input and single-top-symbol inspection, so Theorem 1 applies to both normal-form and general DPDTs.
4. `PROOF.md` line 145: Corollary 2's summary of the prefix up to $i^*$ omits explicit naming of the bounded stack suffix $\eta_N$ accumulated on $s_N[0 \dots i^* - 1]$ before the unbounded $\lambda$-chain pops $\eta_N$ into $q_1$; the conclusion is completely valid and was stress-tested in clean-room check (c) below.

---

## 3. Verification Script, AST Audit, Hygiene, and Clean-Room Tests

1. **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/kudlek-1207.7149-upda-1way/verify.py` exited `0` with verbatim output:
   - `AST_SELF_AUDIT=PASS nodes=7092`
   - `LEMMA_1_AND_COR_2_OK dpdts=3`
   - `LEMMA_2_CNF_OK balanced_steps=(3, 1, 1)`
   - `LK_POSITIVE_OK tested=9`
   - `THEOREM_1_PRIME_OK cases=765`
   - `ALL_CHECKS_PASSED`
   Zero `__pycache__` in `targets/kudlek-1207.7149-upda-1way/`.
2. **Independent AST audit of `verify.py`:**
   - `AST_IMPORTS`: `ast`, `pathlib`, `sys`.
   - `AST_BINOPS`: `['Add', 'Mult', 'Sub']` only (zero `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops).
   - `AST_AUGOPS`: `[]`.
   - `AST_UNOPS`: `['Not', 'USub']`.
   - `AST_BAD`: `[]` (zero `float`/`complex` literals or banned names/calls).
3. **`TARGET.md` & `PROOF.md` hygiene:**
   - `tools.gen_index.parse_target_md(Path("targets/kudlek-1207.7149-upda-1way/TARGET.md"))` succeeded cleanly (`contested=False`, `status='candidate'`, `identifiers=['doi:10.4204/EPTCS.88.7', 'arxiv:1207.7149']`).
   - `TARGET.md`: `$$=0` (even), `$=104` (even), `## Scope and Non-Claims`: `True`, zero leaks (`file://`, `notes/`, `## Literature Check`, API telemetry all `False`).
   - `PROOF.md`: `$$=30` (even), `$=1158` (even), `## Scope and Non-Claims`: `True`, zero leaks.
4. **Independent zero-shared-code clean-room stress tests (run in `/tmp/audit_kudlek/clean_room.py`, then removed):**
   - `CLEAN_ROOM_DPDT_A_PUSH_IN_POP=OK` (1-DPDT with $\lambda$-moves inside `0`-loop AND temporary stack pushes inside the $\alpha$-popping period-$2$ orbit).
   - `CLEAN_ROOM_DPDT_B_EMPTY_STACK_GAMMA_BOT_EMPTY=OK` (empty-stack acceptance with $\gamma_{\mathrm{bot}} = \lambda$, popping $\bot$).
   - `CLEAN_ROOM_COR2_DELAYED_UNBOUNDED_POP=OK` (Corollary 2 delayed unbounded pop at $i^* > 0$ after pushing $\eta_N = PQ$ and popping $c_1(N) = 2$ copies of $\alpha$).
   - `CLEAN_ROOM_LEMMA2_NESTED_S1_IN_S2_EMPTY_ABC=OK step1=2 step2=17 total_excs=19` (explicitly constructed tree with deep pure-$\alpha$ off-chain subtree shrunk in Step 1 *inside* a long unbranching chain shrunk in Step 2, $A = B = C = \lambda$, simultaneously re-inserted with nonzero multiplicities $k_j \in \{1, 2\}$ — exact additive yield, zero double-counting).
   - `CLEAN_ROOM_LEMMA2_SINGLE_VAR_EMPTY_ABC=OK step1=0 step2=8 total_excs=8` (degenerate single-variable case $A = B = C = \lambda$, $K_{\mathrm{mark}} = 1$).
   - `ALL_CLEAN_ROOM_KUDLEK_CHECKS_PASSED`.

---

## 4. Final Verdict

**`PASS`** — Complete, self-contained, and rigorous resolution of Kudlek's conjecture (EPTCS 88, 2012, §6, p. 85) with clean exact-integer verification and zero blocking defects. Ready for Gate 3.
