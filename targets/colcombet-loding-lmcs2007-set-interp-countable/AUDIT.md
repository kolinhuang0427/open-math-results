# Blind Adversarial Audit — `colcombet-loding-lmcs2007-set-interp-countable`

- **Target:** `targets/colcombet-loding-lmcs2007-set-interp-countable/`
- **Auditor:** `audit-1` (strictly blind Pro P1 #1; read only `TARGET.md`, `PROOF.md`, `verify.py`, canonical *LMCS* VoR PDF `lmcs:2221`, and external literature `arXiv:1205.1775` / Rabinovich–Rubin *LICS 2012* for consistency)
- **Verdict:** **`PASS`** (Theorem 1 and Corollary 1 are mathematically sound and complete; 5 minor non-blocking nits listed in Section 6)

---

## 1. Primary Source & Statement Audit

Canonical Version of Record fetched directly from `https://lmcs.episciences.org/2221/pdf` (`426,661` bytes, `36` pages, SHA-256 `6d19c999151489eadd95c88fdec0b7ac20fde6db61fa6238713d85a02c545193` — exact match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/colcombet-loding-lmcs2007-set-interp-countable/TARGET.md)).

- **Verbatim open question (§2, p. 8):** Matches word-for-word: *"In general, the relation between set interpretations and finite set interpretations is not yet understood. In particular, we do not know whether the countable structures obtainable by sets interpretations from trees coincide with the structures obtainable by finite sets interpretations from trees."*
- **Definitions (§2.1–2.3, pp. 4–8):** Deterministic $\Sigma$-labeled binary trees (`t : dom(t) -> Sigma`, prefix-closed `dom(t)`, `u1 in dom(t) => u0 in dom(t)`, relational signature `(S_0, S_1, (P_a)_{a in Sigma})`), 1-dimensional injective finite sets interpretations (WMSO formulas, free variables ranging over finite subsets) vs. sets interpretations (full MSO formulas, free variables ranging over arbitrary subsets, including nullary relations $r_j \in \mathbb{N}$), and parity tree automata (Theorem 2.1, p. 5) match [PROOF.md](file:///Users/kolin/Documents/open-math/targets/colcombet-loding-lmcs2007-set-interp-countable/PROOF.md) §1–§2 faithfully.
- **Cited results from the primary source:** Proposition 2.4 (p. 7, composition $I_1 \circ I \circ I_2$ of FO $\circ$ finite-sets $\circ$ WMSO interpretations) and Proposition 3.1 + §3.2–3.3 (pp. 9–10, equivalence of finite sets / sets interpretations on $\Delta_1, \Delta_2$ with injective automatic / tree-automatic / $\omega$-automatic / $\omega$-tree-automatic structures) were verified verbatim against the VoR PDF.
- **Easy converse direction (§1):** On deterministic binary trees, finiteness is MSO-definable via König's Lemma (prefix closure contains no infinite path, §2.2 p. 4), so every finite sets interpretation of a tree $t$ is a countable sets interpretation of $t$.
- **Boundary cases:** Empty domain $\mathcal{D} = \emptyset$ (and empty tree $\mathrm{dom}(t) = \emptyset$, non-purely-binary or finite $t$, $r_j = 0$ nullary relations, $N = 0$ empty signature) are all handled cleanly by padding $t$ to the complete binary tree $\hat{t}$ with $\bot$ and relativizing quantifiers.

---

## 2. Line-by-Line Verification of Theorem 1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/colcombet-loding-lmcs2007-set-interp-countable/PROOF.md) §2–§6)

### 2.1 Observation 1 & Lemma 1 (Singular Closure & Multiple Skeleton)
- **Observation 1:** Verified airtight. Because $\mathcal{L}(u, q)$ is defined as a family of *subsets* $Y \subseteq N^u$ (not runs), splicing any distinct $Y' \neq (T_{u, q})|_{N^{ud}}$ from $\mathcal{L}(ud, \rho(ud))$ yields a strictly distinct accepted set in $\mathcal{L}(u, q)$, contradicting $|\mathcal{L}(u, q)| = 1$. Does not require $(u, q)$ to be useful; guarantees well-definedness of $\mathrm{step}_d(w, q) \in Q_{\mathrm{sing}}(wd)$ and finiteness of $\Sigma'$.
- **Lemma 1(1):** Verified airtight. Prefix-closedness of $M(X, \rho)$ follows immediately by splicing two distinct sets at $v$ into $(X|_{N^u}, \rho|_{N^u})$. The chain-or-antichain extraction on an infinite branching set $B \subseteq M(X, \rho)$ is self-contained and exact; in the chain case $b_0 \sqsubset b_1 \sqsubset \cdots$, taking off-chain children $w_{k+1} \in \{b_k 0, b_k 1\} \setminus \mathrm{Pref}(b_{k+1})$ produces an infinite antichain in $M(X, \rho)$ (necessarily excluding $\varepsilon$, so $\rho_{\mathbf{c}}(\varepsilon) = q^{\mathrm{in}}$). Because $\{N^{w_k}\}$ are pairwise disjoint, every infinite branch enters at most one $N^{w_k}$, so all $2^{\aleph_0}$ spliced runs $\rho_{\mathbf{c}}$ are valid and accepting and produce pairwise distinct sets $X_{\mathbf{c}} \in \mathcal{D}$, contradicting $|\mathcal{D}| \le \aleph_0$.
- **Lemma 1(2):** Verified airtight across all edge cases ($M = \emptyset$, $M$ finite, single infinite ray with $B = \emptyset$, and finite branches off $B$). Every $w \in M(X, \rho)$ with $|M(X, \rho) \cap N^w| < \infty$ has a $\sqsubseteq$-minimal finite-subtree ancestor $a \sqsubseteq w$; either $a = \varepsilon$ or the parent $p$ of $a$ has an infinite sibling subtree $N^{a'}$, forcing $p \in B$. This simultaneously establishes finiteness and prefix-closedness of $F_0$ and the border dichotomy (singular vs. single infinite ray with all off-ray siblings singular).

### 2.2 Claim 2.1, Claim 2.2, & Lemma 2 (Ray Automaton & Local Cantor–Bendixson Selector)
- **Claim 2.1 (`(C1) ∧ (C2)` injectivity):** Verified airtight. Allowing $q_i^{\mathrm{sib}} \in Q_{\mathrm{sing}}(s_{i+1})$ with $\mathrm{rep}(s_{i+1}, q_i^{\mathrm{sib}}) = r_i$ preserves both completeness (any accepting run's sibling state has a canonical representative) and injectivity (fixed points of $\mathrm{rep}$ uniquely represent $T_{s_{i+1}, r_i}$). If $Y(u, \mathbf{a}) = Y(u, \mathbf{a}')$ diverged at a first index $i$ ($d_i \neq d'_i$), then $v'_{i+1} = s_{i+1}$ would satisfy $Y(u, \mathbf{a}')|_{N^{v'_{i+1}}} = T_{s_{i+1}, r_i}$, contradicting **(C2)** for $\mathbf{a}'$ at $i + 1$.
- **Claim 2.2 (Deterministic parity $\omega$-word automaton $\mathcal{M}$):** Verified airtight. Every lookup needed by $\mathcal{N}_{1, q}$ ($\hat{t}(v_i)$, $Q_{\mathrm{sing}}(v_i(1-d_i))$, $\mathrm{rep}(v_i(1-d_i), \cdot)$) and by $\mathcal{B}_{\mathrm{bad}}$ ($Q_{\mathrm{sing}}(v_j)$, $b(v_j, \cdot)$, $\mathrm{step}_d(v_j, \cdot)$, $\mathrm{rep}(v_j(1-d_j), \cdot)$) is explicitly stored in $t'(v_j)$. The equivalence for $Y(u, \mathbf{a})|_{N^{v_i}} = T_{v_i, q'}$ holds via induction and Observation 1. Safra–Piterman determinization plus priority reversal $p \mapsto 2k' - p$ preserves parity and converts `limsup`/max-parity to `liminf`/min-parity even acceptance over a common range $\{0, \dots, 2k\}$.
- **Lemma 2(1) (Countability & scatteredness of $K_{v, p, 2m}$):** Verified airtight. For $(v, p) \in V_{\mathrm{reach}}$, prepending a reachability prefix $\mathbf{a}_0$ injects $K_{v, p, 2m}$ into $\mathcal{W}(u, q)$ (countable by Claim 2.1). Crucially, although $K_{v, p, 2m}$ is a **non-closed $G_\delta$ set**, the Cantor–Bendixson derivative $Z^{(\alpha+1)} = \{x \in Z^{(\alpha)} : \forall w \sqsubset x,\; |[w] \cap Z^{(\alpha)}| \ge 2\}$ is decreasing and stabilizes at some $\alpha_0 < \omega_1$ on countable $Z$. Assuming $S = Z^{(\alpha_0)} \neq \emptyset$, the Cantor tree $\{w_\sigma\}_{\sigma \in \{0, 1\}^*}$ forces strictly increasing lengths $|w_{\sigma b}| > |z_\sigma| \ge |w_\sigma|$ and a priority-$2m$ state at the end of every $w_\sigma$, while determinism ensures no state of priority $< 2m$ ever appears on any limit $\mathbf{a}_\eta = \bigcup_n w_{\eta|_n}$ ($\eta \in \{0, 1\}^\omega$), giving an injection $\{0, 1\}^\omega \hookrightarrow K_{v, p, 2m}$ and contradicting countability.
- **Lemma 2(2) (Isolating cylinder, rank drop $\beta + 1 > \beta$, and `best_{2m}`):** Verified airtight across **all** edge cases:
  - When $\Omega_{\mathcal{M}}(p) \ge 2m$, $K_{v, p, 2m} = \bigsqcup_{\gamma \in \Gamma} \gamma \cdot K_{v_\gamma, p_\gamma, 2m}$ (with $K_{v_\gamma, p_\gamma, 2m} = \emptyset$ whenever $\Omega_{\mathcal{M}}(p_\gamma) < 2m$), and pairwise disjointness of clopen cylinders $\gamma \cdot \Gamma^\omega$ carries transfinite induction to $K_{v, p, 2m}^{(\beta)} = \bigsqcup_\gamma \gamma \cdot K_{v_\gamma, p_\gamma, 2m}^{(\beta)}$ and $\mathrm{rk}_{v, p, 2m}(\gamma \cdot \mathbf{a}') = \mathrm{rk}_{v_\gamma, p_\gamma, 2m}(\mathbf{a}')$.
  - Inside an isolating cylinder $[\mathbf{a}|_{[i_0, i^*)}]$ (including the $i^* = i_0$ empty-prefix case), for every $j \ge i^*$, $\beta_{2m}(v_{j+1}, p_{j+1}) = \beta + 1$, whereas every competing $\gamma' \neq \mathbf{a}(j)$ has $\mathrm{rk}(\mathbf{b}) < \beta \iff \mathrm{rk}(\mathbf{b}) + 1 \le \beta$ for all $\mathbf{b} \in K_{v_{\gamma'}, p_{\gamma'}, 2m}$. Taking $\sup\{\mathrm{rk} + 1\}$ handles $\beta = 0$ ($\sup \emptyset = 0 < 1$), successor ordinals ($\le \beta < \beta + 1$), and **limit ordinals** (e.g., $\beta = \omega$ with competing branches of all finite ranks $0, 1, 2, \dots$ gives $\sup\{n + 1\} = \omega < \omega + 1$) with **zero ties**.
  - **Subtle edge case checked (rays traced by `best_{2m}` that are NOT in $K_{w, p, 2m}$):** On a non-constant tree, a valid tag $c = (\mathsf{ray}, p, 2m)$ with $\gamma_j = \mathrm{best}_{2m}(v_j, p_j) \neq \bot$ for all $j \ge 0$ can trace a ray $\mathbf{a} \notin K_{w, p, 2m}$ (e.g., staying at priority $2m + 1$ forever with $\beta_{2m} = \omega$ along the ray while off-ray branches have finite ranks $n + 1 < \omega$). Verified that §5 item 2 handles this **without assuming $\mathbf{a} \in K_{w, p, 2m}$**: because $|\Gamma| = 4|Q| \ge 4 > 1$, strict maximality forces $\beta_{2m}(v_{j+1}, p_{j+1}) > 0 \implies K_{v_{j+1}, p_{j+1}, 2m} \neq \emptyset$ at each step $j$ independently, yielding a witness $\mathbf{a}_0 \cdot \gamma_j \cdot \mathbf{b} \in \mathcal{W}(u, q)$ and hence $r_j \in Q_{\mathrm{sing}}(v_j(1 - d_j))$. Thus $U_{w, c} = Y(w, \mathbf{a})$ is still well-defined and child-closed, and domain soundness is guaranteed by $A_\delta(u, c)$ in §6.

### 2.3 Lemma 3 & Section 6 (Canonical Tag System & Explicit WMSO Interpretation)
- **Lemma 3 (1)–(3):** Verified airtight. Child-closure is exact for both $(\mathsf{sing}, q)$ and $(\mathsf{ray}, p, 2m)$ tags. Completeness splits into singular border, Subcase A (hitting a singular subtree along $\pi_u$), and Subcase B (applying Lemma 2(2)); extensions below distinct $u \in \mathrm{Border}(F_0)$ lie in disjoint subtrees $N^u$. Canonical minimal $F_X$ is finite and prefix-closed by child-closure and completeness, and $X \mapsto (F_X, b_X, c_X)$ is injective.
- **Disjoint slot embedding $t'''$:** Verified airtight. $\iota(u) \in \{00, 01\}^*$ has `0` at every even index $0, 2, \dots, 2|u| - 2$, whereas $\iota(v) \cdot 1 \cdot s$ has `1` at even index $2|v|$; pairwise disjointness across all $(u, s)$ and disjointness from $\mathrm{im}(\iota)$ hold unconditionally.
- **WMSO formulas (`WellFormed`, `Propagate`, `Canonical`, `InDomain`, $\Phi'_{R_j}$):** Verified airtight across all edge cases:
  - `Orig`, `Root`, `Child_0`, `Child_1`, `Slot_s` are FO-definable; $x \sqsubseteq y$ is WMSO-definable (reflexive when $x = y$, finite ancestor set witnessing falsity when $x \not\sqsubseteq y$).
  - `WellFormed(Z)` excludes $Z = \emptyset$ and unused slots outside $\{\mathrm{code}_0, \mathrm{code}_1\} \cup \{\mathrm{code}_c : c \in \mathcal{C}\}$, and handles $F = \emptyset$ ($\mathrm{Brd}(Z) = \{\varepsilon\}$).
  - `Propagate` on $F \supseteq \mathrm{Int}(Z)$ works cleanly when $F = \mathrm{Int}(Z)$, $\mathrm{Int}(Z) = \emptyset$, or $F = \emptyset$.
  - `Canonical(Z)` uses finite universal set quantification over partitions $\{S_c\}_{c \in \mathcal{C}}$ of $(\mathrm{Int}(Z) \cup \mathrm{Brd}(Z)) \cap N^w$; clause (ii) enforces $\mathrm{Int}(Z) \subseteq F_{X(Z)}$ (using `eq(u, c, c_u)` rather than syntactic tag identity), while `WellFormed(Z)` + child-closure gives $F_{X(Z)} \subseteq \mathrm{Int}(Z)$, and clause (i) enforces $<_{\mathcal{C}}$-minimality on $\mathrm{Brd}(Z)$.
  - `InDomain(Z)` and $\Phi'_{R_j}(Z_1, \dots, Z_{r_j})$ handle shared infinite branches, repeated arguments ($Z_1 = Z_2$, via independent `Propagate` variables per coordinate $i$), $F = \emptyset$, and $r_j = 0$ (Boolean constants).

---

## 3. Verification of Corollary 1 ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/colcombet-loding-lmcs2007-set-interp-countable/PROOF.md) §7) & Literature Consistency

- **Regular trees & $\Delta_2$ (§7 items 1–4):** Verified airtight. Replacing $V_{\mathrm{reach}}$ by $V'_{\mathrm{reach}} = \{(v, p) : p \in P_{\mathrm{used}}(\tau(v))\}$ preserves countability/scatteredness of $K_{v, p, 2m}$, transition-closure, and (via $t'(v') = t'(v)$) the off-ray singularity check $r \in Q_{\mathrm{sing}}(v(1-d)) = Q_{\mathrm{sing}}(v'(1-d))$ of §5 item 2 (see Nit 2). Hence $t''$ and $t'''$ are regular complete binary trees; $t'''$ is WMSO-interpretable in $\Delta_2$ via finite ancestor-chain runs of its deterministic top-down automaton; Proposition 2.4 + Proposition 3.1 yield tree-automaticity of $I(t)$ and collapse of countable injectively $\omega$-tree-automatic structures to tree-automatic structures.
- **Unary tree $\Delta_1$ (§7 item 5):** The construction and conclusion are sound: for every $X \in \mathcal{D}$, $X \subseteq 0^*$; picking any $X \in \mathcal{D}$ and accepting run $\rho$ gives useful $(0^0 1, \rho(0^0 1))$ with $\mathcal{L}(0^0 1, \rho(0^0 1)) = \{\emptyset\}$, so $c_\emptyset$ exists and is identical for all $k \ge 0$, forcing $F_X = \{0^0, \dots, 0^{L-1}\}$ ($L \ge 0$) and constant $t''(0^n)$; stride-$M$ coding $Z_1(X)$ is injective (including $L = 0$) and WMSO-definable in $(\mathbb{N}, \mathrm{succ})$, and for every tuple in $(\mathcal{D}')^{r_j}$, $X(Z_i)|_{N^{0^k 1}} = \emptyset$ guarantees $A_j(0^k 1, \mathrm{tag}_1(0^k 1), \dots, \mathrm{tag}_{r_j}(0^k 1)) = A_j(0^0 1, c_\emptyset, \dots, c_\emptyset)$ even if a propagated tag $\mathrm{tag}_i(0^k 1) \neq c_\emptyset$. (One locally overbroad quantifier in the opening sentence of item 5 — *"for all $k \ge 0$ and $q \in Q$"* instead of *"useful $(0^k 1, q)$"* — does not invalidate any subsequent step; see Nit 1.)
- **Literature consistency check:**
  - Verified directly against **Finkel & Todorčević** (*Automatic Ordinals*, `arXiv:1205.1775v1`, p. 5, Thm 3.1 First Case), which notes that by **Niwiński** (*MFCS 1991*), countable regular $\omega$-tree languages admit regular finite-tree representations, making countable injectively $\omega$-tree-automatic structures tree-automatic (with ordinals $< \omega^{\omega^\omega}$, matching Delhommé 2004). Thus Corollary 1 on $\Delta_2$ is 100% consistent with known literature (see Nit 4), while Theorem 1 goes strictly beyond Niwiński's regular-tree theorem by handling **arbitrary non-regular trees $t$** of arbitrary countable CB rank $< \omega_1$.
  - Verified directly against **Rabinovich & Rubin** (*Interpretations in Trees with Countably Many Branches*, *LICS 2012*, pp. 551–560; PDF pp. 2, 8–10): `TARGET.md` and `PROOF.md` §9 accurately quote Problem 5.1 (*"If $A$ is countable and set-interpretable in (not necessarily scattered) tree $T$, is $A$ finite-set interpretable in $T$?"*) and accurately distinguish same-tree Problem 5.1 (and scattered-tree rank bounds in Corollary 5.3, which restrict to scattered $T$ of rank $\le \alpha$) from Theorem 1 (which relabels $t$ to a complete binary tree $t'''$, answering Colcombet–Löding's class-level question on p. 8).

---

## 4. Verification of [verify.py](file:///Users/kolin/Documents/open-math/targets/colcombet-loding-lmcs2007-set-interp-countable/verify.py)

Ran `.venv/bin/python -B -W error -u targets/colcombet-loding-lmcs2007-set-interp-countable/verify.py` (exit `0`):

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

- Exact match to `TARGET.md`; independent AST inspection confirms `4491` AST nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `unaryops <= ['Not', 'USub']`, zero floats/complex/`AugAssign`, `open_calls == 1`.
- Scope honesty: `verify.py` is a concrete finite-model sanity verifier for the paper's baselines and the proof's combinatorial mechanisms (disjoint slot coding, canonical minimal trees, and WMSO border evaluation on rank-2 regular and non-regular Thue–Morse examples); it does not implement Safra–Piterman determinization or Rabin's tree theorem, which is transparently disclosed in `TARGET.md` and `PROOF.md` §9.
- Minor non-core baseline typo noted in Nit 5 (`check_theorem_4_1_shadow_bounds` uses `h = 2 * q - 1` instead of $2^{|Q|} - 1$).

---

## 5. Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent script (`/tmp/audit_cl2007/cleanroom_audit.py`, removed after run) verifying:
1. Independent AST audit of `verify.py` (`4491` nodes, exact allowed imports/ops).
2. Multi-priority deterministic parity automaton $\mathcal{M}$ (`2m in {0, 2}`, priority drops below $2m$, rank-3 slices with genuine `best_{2m} = bot` ties outside isolating cylinders and strict rank-drop selection inside isolating cylinders), plus a non-constant-tree depth-$n$ ghost ray ($\beta_0 = \omega > n + 1$ at every depth $n$, staying at priority $1$ forever so $\mathbf{a} \notin K_{w, p, 2m}$ while $K_{v_{n+1}, p_{n+1}, 0} \neq \emptyset$ at every step).
3. Full `WellFormed`, `Canonical` (clauses (i) and (ii) with duplicate equivalent tags `eq(0, 1) = 1`, over-expanded trees, and $F_X = \emptyset$), `Propagate`, and $\Phi'_{\mathrm{inf}}$ (`|X ∩ Y| = ∞` on shared infinite branches and repeated arguments $Z_1 = Z_2$) across all $49$ ordered pairs of $7$ canonical elements.
4. Deeper disjoint slot check (depth $\le 6$, $h = 4$: `127` original nodes, `2032` disjoint slots) and $\Delta_1$ stride-$M$ coding bijection/decoding across $L = 0..5$ (`126` coded elements).

Verbatim clean-room stdout (exit `0`):

```text
CLEANROOM_AST_OK nodes=4491 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub']
CLEANROOM_CB_AND_GHOST_RAY_OK words=6 ghost_depths=10
CLEANROOM_CANON_PROP_REL_OK elems=7 pairs=49
CLEANROOM_SLOTS_DELTA1_OK orig=127 slots=2032 delta1_coded=126
CLEANROOM_ALL_PASSED
```

---

## 6. Minor Non-Blocking Nits (Optional Polish)

1. **`PROOF.md` §7 item 5 (overbroad quantifier for non-useful states on $\Delta_1$):** Line 254 writes *"$\mathcal{L}(0^k 1, q) \subseteq \{\emptyset\}$ for all $k \ge 0$ and $q \in Q$"*. For an arbitrary parity automaton $\mathcal{A}_\delta$ recognizing $\hat{\delta}(X)$, an unreachable/non-useful state $q \in Q$ can accept nonempty subsets on an all-$\bot$ subtree. Restrict to **useful** $(0^k 1, q)$ (which is all the very next sentence uses for $q = \rho(0^0 1)$), or note in §2 that deleting all $(\bot, 1)$-transitions from $\Delta$ preserves $\mathcal{D}$ and makes the statement hold for every $q \in Q$. Also explicitly note in §7 item 5: (a) when $\mathcal{D} = \emptyset$, $\delta'(Z) := \bot$ directly on $\Delta_1$; (b) `Canonical` on the spine checks off-spine mismatches via the constant table $\mathrm{eq}(0^0 1, \mathrm{child}_1(0^0, c), c_\emptyset)$; and (c) in $\Phi'_{R_j}$, $A_j(0^k 1, \mathrm{tag}_1(0^k 1), \dots, \mathrm{tag}_{r_j}(0^k 1)) = A_j(0^0 1, c_\emptyset, \dots, c_\emptyset)$ holds because $X(Z_i) \subseteq 0^*$ gives $U_{0^k 1, \mathrm{tag}_i(0^k 1)} = \emptyset = U_{0^k 1, c_\emptyset}$ even if $\mathrm{tag}_i(0^k 1) \neq c_\emptyset$.
2. **`PROOF.md` §7 item 2 ($V'_{\mathrm{reach}}$ check for §5 item 2):** Adding one clause noting that $t'(v') = t'(v)$ implies $Q_{\mathrm{sing}}(v(1 - d)) = Q_{\mathrm{sing}}(v'(1 - d))$ makes the carry-over of §5 item 2's well-definedness from $V_{\mathrm{reach}}$ to $V'_{\mathrm{reach}}$ completely explicit.
3. **`PROOF.md` §2 (`\mathcal{D} = \emptyset` and Corollary 1 on $\Delta_1$):** §2's opening fallback fixes $t''' := \Delta_2$ for $\mathcal{D} = \emptyset$; adding "(or $t''' := \Delta_1$ when proving Corollary 1 for $t = \Delta_1$)" keeps the $\mathcal{D} = \emptyset$ branch uniform.
4. **`PROOF.md` §1 / §9 (additional literature attribution for Corollary 1 on $\Delta_2$):** Alongside Bárány–Kaiser–Rubin (2008) for $\Delta_1$ and Rabinovich–Rubin (LICS 2012) for same-tree interpretations, note that for $t = \Delta_2$ the tree-automaticity of countable injectively $\omega$-tree-automatic structures is also consistent with Niwiński (MFCS 1991, as applied in Finkel–Todorčević, `arXiv:1205.1775`), whereas Theorem 1 resolves the general non-regular tree case.
5. **`verify.py` line 135 (baseline Theorem 4.1 shadow-height formula):** `check_theorem_4_1_shadow_bounds()` sets `h = 2 * q - 1` instead of Colcombet–Löding p. 11's $2^{|Q|} - 1$ (`int_pow_pure(2, q) - 1`). Purely a historical baseline sanity check unused by `PROOF.md`.
