# Independent Blind Pro Pass-1 Audit (#2): `colcombet-loding-lmcs2007-set-interp-countable`

- **Auditor:** `audit-3` (independent second strictly blind Pro verifier; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, canonical *LMCS* **3**(2:4) 2007 VoR PDF, and `arXiv:1205.1775v1`; `AUDIT.md`, all other `notes/` files, and prior board summaries completely unread)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`** *(Zero blocking defects; proof is mathematically airtight across arbitrary non-regular trees, non-closed $G_\delta$ slices, limit ordinals $\beta < \omega_1$, shared-tail synchronized relations, and regular/$\Delta_2$/$\Delta_1$ corollaries; **3 minor non-blocking nits** recorded below.)*

---

## Executive Summary

I attempted to break every component of [PROOF.md](../PROOF.md) adversarially — specifically targeting non-closed $G_\delta$ slices $K_{v, p, 2m}$, limit-ordinal CB ranks ($\beta = \omega$), greedy rays that follow $\mathrm{best}_{2m}$ forever while failing parity in $\mathcal{M}$, shared-infinite-ray synchronized relations $\Phi_{R_j}$, empty skeletons $F_X = \emptyset$, and regular/$\Delta_1$ edge cases in Corollary 1. **Every single attack failed to break the proof:**

1. **Primary-source fidelity (*LMCS* **3**(2:4) 2007):** VoR PDF matches exactly (`426,661` B, `36` pp., SHA-256 `6d19c999151489eadd95c88fdec0b7ac20fde6db61fa6238713d85a02c545193`). The verbatim §2 p. 8 quote, the definition of "trees" (§2.1 p. 4: finite or infinite deterministic binary $\Sigma$-labeled trees with $u1 \in \mathrm{dom}(t) \implies u0 \in \mathrm{dom}(t)$), Definition 2.2 (pp. 5–6), and the converse inclusion (finite sets interpretations $\subseteq$ countable sets interpretations via König's lemma / MSO definability of finiteness on deterministic trees, §2.2 p. 4) all match verbatim.
2. **Lemma 1 (Finite-branching multiple skeleton) & Observation 1 (Singular closure):** 100% airtight. Padding to $\hat{t}$ and applying Rabin's tree theorem gives parity tree automata valid on arbitrary non-regular trees. Splicing on useful nodes gives $|\mathcal{L}(u, q)| \le |\mathcal{D}| \le \aleph_0$; infinite branching $B$ extracts an infinite antichain in $M(X, \rho)$ (never containing $\varepsilon$), giving $2^{\aleph_0}$ elements of $\mathcal{D}$; $F_0$ is cleanly finite and prefix-closed with the exact singular-or-single-ray border dichotomy.
3. **Lemma 2 (Ray automaton $\mathcal{M}$ & local Cantor–Bendixson ranking on non-closed $G_\delta$ slices):** 100% airtight — including two remarkably subtle stress tests:
   - *Non-closed $G_\delta$ scatteredness:* Although $K_{v, p, 2m}$ is $G_\delta$ (not closed), the self-contained Cantor-tree proof only needs each limit $\mathbf{a}_\eta = \bigcup_{n \ge 0} w_{\eta|_n}$ to belong to $K_{v, p, 2m}$ (not to the kernel $S = Z^{(\alpha_0)}$). By determinism of $\mathcal{M}$, matching elements of $S \subseteq K_{v, p, 2m}$ on arbitrarily long prefixes enforces $\forall j \ge 0,\; \Omega_{\mathcal{M}}(p_j) \ge 2m$, while ending each $w_{\eta|_n}$ at a state of priority $2m$ (strictly increasing lengths) enforces $\exists^\infty j,\; \Omega_{\mathcal{M}}(p_j) = 2m$, yielding $2^{\aleph_0}$ elements in $K_{v, p, 2m}$, contradiction.
   - *Limit ordinals & the crucial $+1$ in $\beta_{2m}$:* At a limit ordinal $\beta = \omega$, a competing branch with finite ranks $0, 1, 2, \dots$ has $\sup\{\mathrm{rk}\} = \omega$ (which would tie without $+1$!), whereas defining $\beta_{2m}(v, p) := \sup\{\mathrm{rk}(\mathbf{a}) + 1 : \mathbf{a} \in K_{v, p, 2m}\}$ yields $\beta_{2m}(v_{j+1}, p_{j+1}) = \beta + 1 = \omega + 1 > \omega \ge \beta_{2m}(v_{\gamma'}, p_{\gamma'})$ strictly for **every** ordinal $\beta < \omega_1$ (zero, successor, or limit).
   - *Spurious limit-ordinal escape rays (soundness check):* Can a ray tag $c = (\mathsf{ray}, p, 2m)$ follow $\mathrm{best}_{2m} \neq \bot$ forever (so $\mathrm{valid}(w, c) = 1$) while **failing** $\mathcal{M}$'s parity condition (so $\mathbf{a} \notin K_{w, p, 2m}$)? **YES** — at a limit ordinal $\lambda = \omega$, an odd-priority state $p_{\mathrm{odd}}$ ($\Omega = 2m + 1$) branching off to rank-$j$ sub-automata on `1` while staying in $p_{\mathrm{odd}}$ on `0` has $\beta_{2m}(0^{j+1}, p_{\mathrm{odd}}) = \omega > j + 1 = \beta_{2m}(0^j 1, p_j)$ for every $j \ge 0$, so $\mathrm{best}_{2m}$ follows $0^\omega$ forever even though $0^\omega \notin K$! **Crucially, `PROOF.md` is 100% immune to this trap:** (i) §5 proves $r \in Q_{\mathrm{sing}}(v(1 - d))$ purely from the one-step witness $\beta_{2m}(v_\gamma, p_\gamma) > 0 \implies K_{v_\gamma, p_\gamma, 2m} \neq \emptyset$ (never falsely claiming the greedy trace lies in $K$), so $U_{w, c}$ is still well-defined and child-closed; (ii) membership $X(Z) \in \mathcal{D}$ is verified directly by `InDomain(Z)` via the exact table $A_\delta(u, c)$, rejecting any spurious trace outside $\mathcal{D}$; and (iii) uniqueness uses `Canonical(Z)` + exact `eq(u, c_1, c_2)` over all valid tags.
4. **Lemma 3 & §6 (Canonical minimal tagged trees, cross-tag `eq`, synchronized relations, disjoint slot coding):** 100% airtight. All coding slots $\iota(u) \cdot 1 \cdot s$ are pairwise disjoint and disjoint from $\iota(\{0, 1\}^*)$; $F_X = \emptyset$ ($\mathrm{Border}(\emptyset) = \{\varepsilon\}$) works cleanly in every WMSO formula; `Canonical(Z)` uniquely selects $(F_X, b_X, c_X)$ even when distinct tags in $\mathcal{C}$ denote equal subtrees; and `Propagate` + $A_j(u, \mathrm{tag}_1(u), \dots, \mathrm{tag}_{r_j}(u))$ evaluates arbitrary synchronized MSO relations even when multiple rays share an infinite non-regular tail.
5. **Corollary 1 (Regular trees, $\Delta_2$, $\Delta_1$) & Prior-art framing:** 100% sound. Enlarging $V_{\mathrm{reach}}$ to $V'_{\mathrm{reach}} = \{(v, p) : p \in P_{\mathrm{used}}(\tau(v))\}$ preserves transition-closure, countability/scatteredness, AND the one-step $r \in Q_{\mathrm{sing}}(v(1 - d))$ witness property while making $t''$ and $t'''$ regular. The distinction from Rabinovich–Rubin (*LICS 2012*, same-tree Problem 5.1 vs. Colcombet–Löding's class-of-trees question) is stated accurately.

---

## Minor Non-Blocking Nits

1. **Untrimmed $\mathcal{A}_\delta$ on $(\bot, 1)$ in Corollary 1, item 5 ($\Delta_1$ case, `PROOF.md` L265):**
   - `PROOF.md` L265 states: *"so every $X \in \mathcal{D}$ satisfies $X \subseteq 0^*$ and $\mathcal{L}(0^k 1, q) \subseteq \{\emptyset\}$ for all $k \ge 0$ and $q \in Q$."*
   - For an arbitrary untrimmed parity tree automaton $\mathcal{A}_\delta$ recognizing $\hat{\delta}$, $\mathcal{L}(0^k 1, q) \subseteq \{\emptyset\}$ is guaranteed automatically only for **useful** states $q$ (an unreachable non-useful state $q \in Q$ could in principle accept a non-empty subset on an all-$\bot$ subtree). Simply deleting all transitions of $\Delta$ on letter $(\bot, 1)$ (which does not change $\mathcal{D}$ because $\hat{\delta}(X)$ already enforces $\forall x \in X\,(\hat{t}(x) \neq \bot)$) makes $\mathcal{L}(0^k 1, q) \subseteq \{\emptyset\}$ hold literally for **all** $q \in Q$ (and guarantees every valid tag $c$ at $0^k$ satisfies $(U_{0^k, c})|_{N^{0^k 1}} = \emptyset$). Note that even without this normalization, $\rho(0^k 1)$ IS useful so $c_\emptyset$ exists and $F_X \subseteq 0^*$ holds unconditionally.
2. **Odd-depth `#` labels in the top-down automaton description (`PROOF.md` §7 item 3, L263):**
   - L263 describes the deterministic top-down automaton recognizing $t'''$ as *"tracking the $\tau$-type at even depths and emitting $\#$ once a $1$ occurs at an even index"*. More precisely, odd-depth nodes along $\{00, 01\}^*$ (i.e., after reading `0` at an even index) **also** carry label `#` (while preserving $\tau$ in the state so their `0`- and `1`-children at even depth receive $\mathrm{left\_type}(\tau)$ and $\mathrm{right\_type}(\tau)$), whereas reading `1` at an even index transitions to an absorbing `#`-emitting sink state.
3. **Symmetric citation for the $\Delta_2$ special case of Corollary 1 (`PROOF.md` L30, `TARGET.md` L38):**
   - Corollary 1 explicitly notes that its $\Delta_1$ case recovers Bárány–Kaiser–Rubin (*STACS 2008*) for countable injectively $\omega$-automatic structures. For completeness and symmetry, it should also note that its $\Delta_2$ special case (*every countable injectively $\omega$-tree-automatic structure is tree-automatic*) was already observed via Niwiński (1991) (cf. Finkel–Todorčević, *Automatic Ordinals*, `arXiv:1205.1775v1`, 2012, Proof of Theorem 3.1, First Case, p. 5 — noting that Niwiński's theorem applies only to regular trees / $\Delta_2$, whereas Theorem 1 handles arbitrary non-regular trees).

---

## Detailed Verification Checklist

### 1. Canonical Primary Source & Prior Art
- **VoR PDF fetched:** `https://lmcs.episciences.org/2221/pdf` (`HTTP/2 200`), `426,661` B, `36` pp., SHA-256 `6d19c999151489eadd95c88fdec0b7ac20fde6db61fa6238713d85a02c545193` (exact match to `TARGET.md`).
- **Exact definitions verified from VoR pp. 4–10:**
  - §2.1 p. 4: trees = partial $t : \{0, 1\}^* \to \Sigma$ with prefix-closed domain ($u1 \in \mathrm{dom}(t) \implies u0 \in \mathrm{dom}(t)$), binary successor relations $S_0, S_1$, unary label predicates $(P_a)_{a \in \Sigma}$.
  - §2.2 pp. 4–5: WMSO vs. MSO, MSO-definability of finiteness on deterministic trees, Theorem 2.1 (`[Tho97]`).
  - §2.3 pp. 5–8: Definition 2.2 (finite sets interpretations vs. sets interpretations), Example 2.3, Proposition 2.4 (p. 7: $I_1 \circ I \circ I_2$ for FO $I_1$, WMSO $I_2$), §2 p. 8 verbatim open problem.
  - §3 pp. 8–10: Proposition 3.1 (p. 9: finite sets interpretable in $\Delta_1 / \Delta_2 \iff$ word-/tree-automatic; p. 10: sets interpretable in $\Delta_1 / \Delta_2 \iff$ injectively $\omega$-/$\omega$-tree-automatic).
- **External papers verified:**
  - `arXiv:1205.1775v1` (Finkel–Todorčević, May 8, 2012, `141,853` B, 11 pp.): confirmed p. 5 First Case derives tree-automaticity of countable injectively $\omega$-tree-automatic ordinals (structures) via Niwiński (1991), restricted to $\Delta_2$ / regular tree languages.
  - Rabinovich–Rubin (*LICS 2012*, pp. 551–560) & Bárány–Kaiser–Rubin (*STACS 2008*): confirmed framing in `TARGET.md` / `PROOF.md` §9 is accurate.

### 2. Target `verify.py` Run & Independent Clean-Room Verification

**Target verifier command:**
```text
.venv/bin/python -B -W error -u targets/colcombet-loding-lmcs2007-set-interp-countable/verify.py
```
**Exit code:** `0`. **Verbatim stdout:**
```text
EXAMPLE_2_3_OK nodes=31 pairs=961 pref=98 s0=15 s1=15 el=341
THM_4_1_SHADOW_BOUNDS_OK q_range=1..3 checked=3
THM_4_3_POWERSET_ATOMS_OK total_elems=31 total_atoms=10
OMEGA_BRANCHING_OK single_cum=6 double_cum=126
CODING_DISJOINT_OK orig=31 slots=248
RANK2_DELTA2_OK elems=31 pairs=961
NONREG_THUEMORSE_OK elems=21 pairs=441
AST_SELF_AUDIT=PASS nodes=4491
ALL_CHECKS_PASSED
```

**Independent zero-shared-code clean-room script** (`/tmp/cleanroom_lmcs2007.py`, deleted after run; runtime `< 1s`, exit `0`; checks: independent AST audit of `verify.py` (`open_calls == 1`, pure `+-*`); rank-$\omega$ ordinal arithmetic demonstrating both (a) a spurious limit-ordinal escape ray rejected by $A_\delta$ and (b) why the $+1$ in $\beta_{2m} = \sup\{\mathrm{rk}+1\}$ breaks a rank-$\omega$ tie strictly ($\omega + 1 > \omega$); a non-regular Fibonacci-word-steered tree with 21 elements including 3 empty-skeleton ($F_X = \emptyset$) elements sharing the same infinite non-regular ray and an infinite synchronized Büchi relation $\exists^\infty w\,(w \in X_1 \wedge w \notin X_2)$ evaluated across all $441$ ordered pairs via finite border table $A_R$; and injectivity/round-trip decoding of Corollary 1's $\Delta_1$ stride-$M$ encoding across $252$ finite tagged codes):
```text
CLEANROOM_AST_OK bad=[] open_calls=1
CLEANROOM_RANK_OMEGA_OK spurious_rejected=True tie_without_plus1=True strict_with_plus1=True
CLEANROOM_SHARED_RAY_SYNC_OK elems=21 empty_F=3 pairs=441 sync_true=196 delta1_stride_codes=252
```

### 3. Repository & Hygiene Checks
- `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, and all other files in `notes/` untouched; `0` `__pycache__`; `0` `CONTESTED.md`.
- Balanced LaTeX delimiters and zero body leaks (`scout-1` appears only in `TARGET.md` YAML frontmatter `owner: scout-1`):
  - `TARGET.md`: raw/stripped `$$ = 0`, `$ = 164`.
  - `PROOF.md`: raw/stripped `$$ = 34`, `$ = 2224`, `leaks = []`.
- `tools/gen_index.py` `parse_target_md` parses cleanly (`slug='colcombet-loding-lmcs2007-set-interp-countable'`, `status='candidate'`, `identifiers=['doi:10.2168/LMCS-3(2:4)2007', 'arXiv:cs/0703039v2', 'lmcs:2221']`).
