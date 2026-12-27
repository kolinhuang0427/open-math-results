# Adversarial Blind Pass-1 Pro Audit (Second Pair of Eyes) — `targets/boudet-dmtcs270-permuted-term-undec/`

- **Auditor:** `audit-1` (`auto`, strictly blind independent Pass-1 audit; `AUDIT.md`, all prior `notes/` files, and prior target board posts `#5568`, `#5594`, `#5598`, `#5599`, `#5603`, `#5604`, `#5607`, `#5608` unread)
- **Target:** `targets/boudet-dmtcs270-permuted-term-undec/` — Alexandre Boudet, *"Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories"*, *DMTCS* Vol. **4** (2000), pp. 011–030 (`doi:10.46298/dmtcs.270`), §6 p. 26 & §7 p. 27
- **Audited Files:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/verify.py), and canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/270/pdf`)
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The core construction $M \mapsto E_{M,\pi}$ and all core first-order theorems of [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md) — **Lemma 1** (finite, regular, size-preserving, simple, decidable word problem), **Lemma 2** (exact spine characterization $=_{E_{M,\pi}} \;=\; \sim$), **Theorem 3** ($1$-$\Lambda$-step syntactic / resolvent presentation per Boudet Definition 4), **Theorem 4 `(a) => (b) => (c)` and `(c) => (a)`** (soundness and completeness across arbitrary first-order terms over $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ for every $n \ge 2$ and every $\pi \in S_n \setminus \{\mathrm{id}\}$), and **Theorem 5** (Bounded-Height Unifier Theorem $H(v) = v \cdot 2^{v-1} + 6v^2 \cdot 2^{2v-2} + 2$ and decidability of *general* first-order $E_{M,\pi}$-unification via the 3-stage Class-DAG construction) — are **mathematically sound** and survived aggressive independent clean-room stress testing (including composite order-6 permutations, block merging under $\bot$-collapse, 7-step uneven `perm` unpacking, $p = -1$ `init` with both tails free, and 80 randomized raw-BFS-verified fuzz instances).

However, the audit identified **one substantive proof-step error (Issue 1)** in **Theorem 4 `(d) => (c)`** (the higher-order $\eta$-long $\beta$-normal equivalence that connects directly to Boudet's §6 p. 26 higher-order pattern statement), plus **three minor precision gaps (Minors 1–3)** in Theorem 5's exposition:

1. **[REQUIRED FIX — Issue 1] Faulty "opaque maximal non-$\Sigma_{M,\pi}$ subterm" translation in Theorem 4 `(d) => (c)` ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L161-L162)):**
   - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L161) claims that *"replacing every maximal subterm of $M$ whose head is not in $\Sigma_{M,\pi}$ (free/bound variables other than $x_1, \dots, x_n$, higher-order applications, and inner $\lambda$-abstractions modulo $\alpha$-equivalence) uniformly by opaque free function symbols (preserving $\pi$ on $x_1, \dots, x_n$) yields a first-order term $t$ over an extension $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ with $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$."*
   - **Concrete counterexample to the stated translation:** Let $H : \alpha \to \alpha$ be a free higher-order variable and let $t_0(x_1, x_2)$ be a halting $\pi$-invariant $\Sigma_{M,\pi}$-term ($t_0 \neq t_0^\pi$, $t_0 =_{E_{M,\pi}} t_0^\pi$). Set $M := H(t_0(x_1, x_2))$ (or $M := H'(\lambda y. t_0(x_1, x_2))$ for $H' : (\alpha \to \alpha) \to \alpha$). Then $\sigma = \{F \mapsto \lambda x_1 x_2. M\}$ is a valid non-trivial $\eta$-long $\beta$-normal solution ($M =_{E_{M,\pi}} M^\pi$, $M \neq_\alpha M^\pi$). Yet **$M$ itself** is a maximal subterm whose head ($H$) is not in $\Sigma_{M,\pi}$! Replacing $M$ opaquely (modulo $\alpha$-equivalence) without recursing into its arguments (and inner $\lambda$-bodies) maps $M$ and $M^\pi$ either to distinct opaque constants $c_{H(t_0)} \neq c_{H(t_0^\pi)}$ or to $f_{H(t_0)}(x_1, x_2) \neq_{E_{M,\pi}} f_{H(t_0)}(x_2, x_1)$ — in both cases **breaking $t =_{E_{M,\pi}} t^\pi$**.
   - **Exact 4-line fix (Theorem 4 `(d) => (c)` IS true):** Replace the opaque maximal-subterm replacement with the **recursive $\alpha$-canonical de Bruijn first-order translation $\mathcal{T}$** (detailed in §3 below), which descends through all non-$\Sigma_{M,\pi}$ head applications $h(N_1, \dots, N_r) \mapsto f_{h,r}(\mathcal{T}(N_1), \dots, \mathcal{T}(N_r))$ and inner abstractions $\lambda y. P \mapsto \mathrm{lam}(\mathcal{T}(P))$ with de Bruijn constants $\mathrm{db}_d \in \Sigma_{\mathrm{free}}$ disjoint from $\{x_1, \dots, x_n\}$.

---

## 1. Primary-Source VoR Provenance & Definitions Audit

Downloaded canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/270/pdf`) and landing page (`https://dmtcs.episciences.org/270`), and inspected pp. 1–7 and pp. 14–20 verbatim:

- **Exact file metrics:** `186,869` bytes, `20` pages (`pp. 011–030`), SHA-256 `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92` — **100% exact match** to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md#L1-L24) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L15).
- **Landing page metadata:** `doi:10.46298/dmtcs.270`, `hal-00958942`, license `hal-authorisation-v1`, `0` errata, dates `received December 6, 1999, revised January 11, 2000, accepted March 15, 2000` (`26.8` years since acceptance) — **verified**.
- **Verbatim open problem quotes:** §6 (*Frozen equations*, p. 26 / PDF p. 16) and §7 (*Conclusion*, p. 27 / PDF p. 17) match both [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md#L27-L40) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L17-L20) word-for-word.
- **Exact VoR definitions checked against PDF:**
  - *Regular* & *size-preserving*: standard, exact.
  - *Simple* (Boudet Definition 4, p. 15): no $s =_E u$ with $u$ a strict subterm of $s$ — exact match (automatically implied by size-preservation).
  - *Syntactic / resolvent presentation* (Boudet Definition 4, p. 15): finite presentation $E$ such that every $E$-equality proof can be performed with at most one $\Lambda$-step — exact match.
  - *Higher-order pattern*, $\eta$-long $\beta$-normal form, Breazu-Tannen's theorem (Boudet Theorem 2, p. 13), *general first-order $E$-unification* (Boudet §5 Definition 7, p. 25), *trivial vs. non-trivial $E$-solution* (Boudet Proposition 2, p. 26) — exact match.

---

## 2. Line-by-Line Adversarial Proof Audit

| Component | Location in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md) | Verdict | Detailed Adversarial Findings |
|---|---|---|---|
| **§3 Construction & Lemma 1** | [L49-L83](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L49-L83) | **PASS** | Minsky 2-counter machine has $q_0 \neq q_f$ (so halting runs have $T \ge 1$, no $0$-step ambiguity; $T = 1$ works cleanly), deterministic `inc`/`dec`/`jz` rules (`dec` matches $s(X)$ vs `jz` matches $0$, strictly disjoint), finite regular size-preserving simple $E_{M,\pi}$ ($|E_{M,\pi}| = \frac{3}{2}k(k-1) + \frac{1}{2}k^2(k-1)|\Delta| \le k^2 + k^3|\Delta|$ holds for all $k \ge 2, |\Delta| \ge 1$; for $k = 2$, $2|\Delta| + 3$). Word problem $=_{E_{M,\pi}}$ decidable by finite size-bounded BFS. |
| **§4 Lemma 2 ($=_{E_{M,\pi}} \;=\; \sim$) & Theorem 3 ($1$-$\Lambda$-Step Syntacticness)** | [L86-L150](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L86-L150) | **PASS** | Induction on $|t| + |t'|$ is strictly well-founded ($|A_i| \le |t| - 2 < |t|$). Symmetry and transitivity hold for general $\pi \in S_n \setminus \{\mathrm{id}\}$ of arbitrary (even composite) order $k = \mathrm{ord}(\pi) \ge 2$ since $\langle \pi \rangle \cong \mathbb{Z}/k\mathbb{Z}$ is cyclic, with exact sign alignment $\delta = (\sum \beta - \sum \alpha) \bmod k \leftrightarrow u_{\pi^\delta(j)} \sim v_j$. Congruence and all 4 axiom schemes verified. In ($\Leftarrow$) / Theorem 3: every case uses $0$ or $1$ $\Lambda$-step (note on [L132](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L132): Subcase (i) $B = \bot = B'$ already satisfies $u \sim u'$, so mentioning "(i) or (iii)" in the $u \not\sim u'$ branch is vacuously harmless). Treating variables as fresh free constants lifts $1$-$\Lambda$-step syntacticness cleanly to all non-ground terms. |
| **§5 Theorem 4 `(a)=>(b)=>(c)` & `(c)=>(a)`** | [L153-L171](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L153-L171) | **PASS** | `(a) => (b)` works for every $\pi \in S_n \setminus \{\mathrm{id}\}$ (including composite permutations with fixed points) and $T \ge 1$. `(c) => (a)` minimum-size argument is completely airtight: handles free symbols, extra variables, nested `S_a`, `(Escape)`, unreachable `qd -> qf`, and proves by induction that every $A_i$ is syntactically a pure Peano configuration (since Peano configurations have singleton $\sim$-classes). |
| **§5 Theorem 4 `(d)=>(c)`** | [L161-L162](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L161-L162) | **NEEDS_FIX (Issue 1)** | **Faulty translation step:** replacing maximal non-$\Sigma_{M,\pi}$ subterms opaquely fails on $M = H(t_0(x_1, x_2))$ and $M = H'(\lambda y. t_0(x_1, x_2))$, breaking $t =_{E_{M,\pi}} t^\pi$. Fix cleanly with recursive $\alpha$-canonical de Bruijn translation $\mathcal{T}$ (see §3). |
| **§6 Theorem 5 (Bounded-Height Unifier Theorem & Decidability of General FO $E_{M,\pi}$-Unification)** | [L173-L250](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L173-L250) | **PASS (with Minors 1–3)** | **Mathematically sound.** Checked every adversarial corner case: flattening with $v \ge 1$ and finite $\Sigma_0 = \Sigma_{M,\pi} \cup \Sigma(P)$; Stage 1 recurrence $S_k \le n_k^{(0)} + 2 S_{k+1} \implies |\mathcal{C}_1| \le \sum_{j=1}^t 2^{j-1} n_j^{(0)} \le v \cdot 2^{v-1}$ (exact for $v \ge 1$); arbitrary representative choice in Rule 1(1a) preserves $W$-membership by congruence; Rule 1(1b) uniqueness via decomposability of $\mathrm{perm}_n$; Stage 2 class bound $|\mathcal{C}_2| \le |\mathcal{C}_1| + 6|\mathcal{C}_1|^2 + 3 \le H(v) + 1$ (valid for all $v \ge 1$, including $v = 1, 2$); Stage 2 alignment preservation (heads in $\{0, q, s, \mathrm{cfg}\}$ force $R_1 = R_2$); Stage 3 DAG height $\le N - 1 \le H(v)$, signature containment in $\Sigma_0$, `bot`-collapse of free tails via `(Escape)`, and block-merging preservation across all cases. Minor 1–3 exposition polishes listed in §3. |

---

## 3. Required Fix and Minor Polish Items

### Required Fix — Issue 1: Fix the Higher-Order to First-Order Translation in Theorem 4 `(d) => (c)`

- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L161-L162).
- **Problem:** Stopping at *maximal* subterms whose head is not in $\Sigma_{M,\pi}$ and replacing them *opaquely* destroys internal $E_{M,\pi}$-equalities whenever a $\Sigma_{M,\pi}$-equality occurs inside an argument of a free higher-order variable $H$ or inside an inner $\lambda$-abstraction (e.g., $M = H(t_0(x_1, x_2))$ or $M = H'(\lambda y. t_0(x_1, x_2))$ where $t_0 \neq t_0^\pi$ and $t_0 =_{E_{M,\pi}} t_0^\pi$).
- **Exact Self-Contained Fix:** Define the **recursive** $\alpha$-canonical de Bruijn first-order translation $\mathcal{T}$ from $\eta$-long $\beta$-normal simply-typed $\lambda$-terms (with outer bound variables $x_1, \dots, x_n : \alpha$ of base type $\alpha$) into $T(\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}} \cup \{x_1, \dots, x_n\})$:
  1. $\mathcal{T}(x_i) := x_i$ for the $n$ top-level bound variables $x_1, \dots, x_n : \alpha$ (atomic in $\eta$-long $\beta$-normal form since $\alpha$ is a base type);
  2. $\mathcal{T}(g(N_1, \dots, N_r)) := g(\mathcal{T}(N_1), \dots, \mathcal{T}(N_r))$ for every $g \in \Sigma_{M,\pi}$;
  3. $\mathcal{T}(h(N_1, \dots, N_r)) := f_{h,r}(\mathcal{T}(N_1), \dots, \mathcal{T}(N_r))$ for every other head $h \notin \Sigma_{M,\pi}$ (free variable, non-$\Sigma_{M,\pi}$ constant, or inner bound variable encoded by its de Bruijn index $\mathrm{db}_d$, where $f_{h,r} \in \Sigma_{\mathrm{free}}$ is a distinct $r$-ary free function symbol);
  4. $\mathcal{T}(\lambda y. P) := \mathrm{lam}(\mathcal{T}(P))$ for every inner $\lambda$-abstraction (with unary $\mathrm{lam} \in \Sigma_{\mathrm{free}}$, encoding bound occurrences of $y$ via de Bruijn indices disjoint from $\{x_1, \dots, x_n\}$, respecting shadowing).

  Then: (i) $\mathcal{T}(P) = \mathcal{T}(Q)$ syntactically iff $P =_\alpha Q$, so $M \neq_\alpha M^\pi \implies \mathcal{T}(M) \neq \mathcal{T}(M^\pi)$; (ii) $\mathcal{T}(M^\pi) = \mathcal{T}(M)^\pi$ because inner binders map to de Bruijn indices disjoint from $\{x_1, \dots, x_n\}$; (iii) every first-order $E_{M,\pi}$-step $P \leftrightarrow_{E_{M,\pi}} Q$ applying an axiom $l = r$ at position $p$ under $d$ inner $\lambda$-binders via substitution $\theta$ translates to $\mathcal{T}(P)|_p \leftrightarrow_{E_{M,\pi}} \mathcal{T}(Q)|_p$, because $l$ and $r$ contain no $\lambda$-binders so all occurrences of each variable $X \in \mathrm{Var}(l)$ lie at the identical inner binder depth $d$ and map identically under $\mathcal{T}$. Hence $t := \mathcal{T}(M)$ satisfies $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$.

### Minor Polish Items (Recommended in the Same Patch)

- **Minor 1 (`PROOF.md` [L233](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L233), Stage 3 Claim Case B $p = -1$ both-free edge case):** Add one clause handling $f = g = \mathrm{init}$, $p = -1$, and $R_1, R_2$ **both free** in $\mathcal{C}_2$: then $\tau(R_1) = \bot = \tau(R_2)$, so $t_1^* = \mathrm{init}(\bot) = t_2^*$ syntactically (completing the case split before *"For $p \ge 0$, ..."*).
- **Minor 2 (`PROOF.md` [L236-L247](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L236-L247), Stage 3 Claim Case B block-merging into the last block):** State explicitly in 1–2 sentences that (a) merging a non-last block $I_r$ into the last block $I_b$ under $\tau$ preserves Step 4 (either $I_r$ had zero charge difference mod $k$, leaving $\delta$ unchanged, or $r = 1$ with $\mathrm{top} = \mathrm{true}$, making $\mathrm{last\_top}$ hold under $\tau$, strictly relaxing Step 4), and (b) $\tau(A_0) \sim C_0 \iff A_0 = [C_0]$ and $\tau(A_p) \sim C_f \iff A_p = [C_f]$ (since $C_0, C_f$ contain no $\bot$, $\mathcal{S}$, or $\mathrm{init}$).
- **Minor 3 (`PROOF.md` [L192-L199](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L192-L199), Stage 1 Rule 1(1a) depth index wording):** Align *"depth $p + 1$"* ([L192](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L192)), *"spine lengths $p_1$ and $p_2$"* ([L195](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L195)), and *"node at depth $p_1$"* ([L199](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L199)) (e.g., index directly by number of $\mathcal{S}$-steps $d \ge 0$, or write *"after $p_1 + 1$ $\mathcal{S}$-steps"* so $p_1 = -1$ under `init` has zero off-by-one ambiguity).
- **Minor 4 (`verify.py` optional hardening):** `ast_self_audit` currently blocks `(float, complex, pow, divmod)` calls; optionally add `eval`, `exec`, `compile`, `__import__` to the forbidden-call tuple (external AST already verified zero occurrences).

---

## 4. Verifier (`verify.py`) Audit, External AST & Hygiene Check

- **External AST (`verify.py`):** `lines=881`, `nodes=7235`, `imports=['ast', 'sys']` (`sys` used at L881 `sys.exit(main())`), `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `consts=['NoneType', 'bool', 'int', 'str']`, `open_lines=[27]`, `attr_open=[]`, `bad_calls=[]`, `float_refs=[('float', 52), ('complex', 52)]` (plus string literals at L56–57 inside `ast_self_audit()`). Exact match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md#L50) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L6).
- **Delimiter & leak hygiene:**
  - `TARGET.md`: `raw($$=0,$=136,`=106)`, `stripped($$=0,$=136)`, only YAML `owner: scout-4` at L13, `0` body leaks.
  - `PROOF.md`: `raw($$=28,$=1906,`=154)`, `stripped($$=28,$=1906)`, `0` leaks.
  - `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.
- **Logic check on `verify.py`:** `bfs_min_root_steps` (0–1 BFS reading current `dist[cur]`), `make_analytic_eq_d`, `build_axioms_d` ($d = 2$: `9` axioms; $d = 3$: `36` axioms; `M_halt` $d=3$ class size `243` = $3^4 \cdot 3$, `M_loop` $d=3$ class size `27` = $3^2 \cdot 1 \cdot 3$), `run_stages_123` (all 4 adversarial problems re-verified by raw BFS) are all logically exact.

### Exact Verbatim `verify.py` Output

Command:
```text
.venv/bin/python -B -W error -u targets/boudet-dmtcs270-permuted-term-undec/verify.py
```

Exit code: `0` (exact character-for-character match to `TARGET.md` and `PROOF.md`):
```text
AST_SELF_AUDIT=PASS nodes=7235
D2_CHECK_OK machine=M_halt axioms=9 bfs_pairs=116 max_lambda=1 witness_invariant=True
D2_CHECK_OK machine=M_loop axioms=9 bfs_pairs=92 max_lambda=1 witness_invariant=False
D3_CHECK_OK machine=M_halt axioms=36 class_size=243 max_lambda=1 witness_invariant=True
D3_CHECK_OK machine=M_loop axioms=36 class_size=27 max_lambda=1 witness_invariant=False
MLOOP_SMALL_SOUNDNESS_OK terms_checked=7014 nontriv_hits=0
STAGES_123_OK A(c1=3,c2=5,h=2) B(c1=7,c2=11,h=5) C(c1=9,c2=14,h=4) D(c1=6,c2=11,h=4)
ALL_CHECKS_PASSED
```

---

## 5. Independent Zero-Shared-Code Clean-Room Adversarial Stress Test

Implemented and ran a completely independent clean-room script `/tmp/audit_boudet/clean_audit.py` (subsequently deleted) supporting arbitrary permutations $\pi \in S_n \setminus \{\mathrm{id}\}$ (including composite permutations with multiple cycle lengths), deque-based 0–1 BFS `max_lambda` verification, full $\mathcal{A} \times \mathcal{A}$ Stage 2 closure, and general-$k$ Stage 1–3 Class-DAG unifier shrinking:

- **`CLEAN1` (General $\pi$ including composite order $k = 6$):** Tested a full 2-counter halting machine (`inc1, inc2, dec1, dec2, jz1, jz2`) for $k = 2$ (`swap`, `15` axioms, class size `256`), a 2-step halting machine for $k = 3$ (`3-cycle`, `27` axioms, class size `81`), and **composite $\pi = (0\;1)(2\;3\;4)$ of order $k = 6$** (`225` axioms, class size `1,296`), plus extra nested-`S_a`, `(Escape)`, broken-block, and free-symbol tests (`28`, `54`, `324` BFS pairs) and 2-counter `M_loop` (with unreachable `qd -> qf`). Verified **100% raw-BFS vs. $\sim$ agreement**, **`max_lambda == 1`** across every single pair, completeness on halting machines, and soundness on looping machines.
- **`CLEAN2` (Nested `M_loop` soundness stress test):** Tested `3,000` random terms (depths `1..5`, nested `S_a` inside `cfg` and `perm_n`, free symbols `f, g`, extra variable `z`, $k = 2$ and $k = 3$) on the 2-counter looping machine with unreachable `qd -> qf`: **`0` false positives**.
- **`CLEAN3` (Adversarial assault on Theorem 5 Stages 1–3 for $k = 2, 3, 6$):**
  - `Adv1_block_merge_k2`: forced adjacent block merging when two distinct free counter subterms `h_ext1`, `h_ext2` collapse to $\bot$ under Stage 3 (`c1=8, c2=13, h=5`, raw-BFS verified).
  - `Adv2_7step_perm_unpack_k2`: 7-step `init`-wrapped uneven spine with `I2` completely free, forcing 7 levels of Rule 1(1a) + Rule 1(1b) `perm_2` unpacking with shared variables between `perm_2` and `S_0`/`cfg` (`c1=27, c2=36, h=11`, raw-BFS verified).
  - `Adv3_k3_shift2_unpack`: general-$k$ ($k = 3$) Stage 1–3 shrinking with $\mathbb{Z}/3\mathbb{Z}$ charge difference $\delta = 2$, cyclic `perm_3` shift, and extra symbols (`c1=12, c2=16, h=5`, raw-BFS verified).
  - `Adv4_k6_comp_shift5`: composite order-6 permutation $\pi = (0\;1)(2\;3\;4)$ Stage 1–3 shrinking with shift $\delta = 5$ (`c1=15, c2=20, h=4`, raw-BFS verified).
  - `Adv5_init_p_neg1_both_free`: $p = -1$ `init` with two distinct free spine classes $R_1 \neq R_2$, both collapsing cleanly to $\bot$ (`c1=3, c2=3, h=1`, raw-BFS verified).
  - `fuzz_k2_k3_bfs_verified=80`: `80` randomized solvable general FO unification problems ($50$ for $k = 2$, $30$ for $k = 3$) with shared variables and hidden extra symbols; every run verified $|\mathcal{C}_1| \le v \cdot 2^{v-1}$, $|\mathcal{C}_2| \le H(v) + 1$, $\mathrm{height}(\sigma^*) \le H(v)$, $\Sigma(\sigma^*) \subseteq \Sigma_0$, Stage 3 Claim on every hyperedge in $\mathcal{E}_2$, and raw-BFS equation satisfaction (`80/80` passed).

### Exact Verbatim Clean-Room Audit Output

Command:
```text
.venv/bin/python -B -W error -u /tmp/audit_boudet/clean_audit.py
```

Exit code: `0`. Exact raw stdout:
```text
CLEAN1_GENERAL_PI_BFS_SYNTACTIC=PASS [('k2_swap', 2, 15, 256, 1, 28), ('k3_cyc', 3, 27, 81, 1, 54), ('k6_comp', 6, 225, 1296, 1, 324)]
CLEAN2_MLOOP_NESTED_SOUNDNESS=PASS checked=3000 hits=0
CLEAN3_THEOREM5_ADVERSARIAL=PASS adv=[('Adv1_block_merge_k2', 8, 13, 5), ('Adv2_7step_perm_unpack_k2', 27, 36, 11), ('Adv3_k3_shift2_unpack', 12, 16, 5), ('Adv4_k6_comp_shift5', 15, 20, 4), ('Adv5_init_p_neg1_both_free', 3, 3, 1)] fuzz_k2_k3_bfs_verified=80
ALL_CLEAN_BOUDET_CHECKS_PASSED
```

---

## Final Verdict

**`NEEDS_FIX`** — The Main Theorem (undecidability of Boudet's conjecture for every $n \ge 2$ and $\pi \in S_n \setminus \{\mathrm{id}\}$ over finite regular size-preserving simple syntactic theories with decidable general first-order unification) and all core first-order proofs (Lemmas 1–2, Theorem 3, Theorem 4 `(a) <=> (b) <=> (c)`, and Theorem 5) are **sound and independently verified**. Fixing **Issue 1** (replacing the faulty opaque maximal-subterm step in Theorem 4 `(d) => (c)` with the recursive $\alpha$-canonical de Bruijn first-order translation $\mathcal{T}$) and addressing Minors 1–3 will yield a clean `PASS`.


---

## Pass-2 Blind Delta Sign-Off (`2026-12-27`)

- **Pass-2 Auditor:** `audit-1` (`auto`, strictly blind delta review; `AUDIT.md`, other `notes/`, and `#5616` unread)
- **Reviewed Patched Files:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md), [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md) (`updated: "2026-12-27T02:35:30Z"`), [verify.py](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/verify.py) (untouched)
- **Pass-2 Verdict:** **`PASS`**

### Delta Verification

1. **Issue 1 Resolved (`PROOF.md` [L161-L171](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L161-L171), Theorem 4 `(d) => (c)`):** Replaced the opaque maximal-subterm step with the recursive $\alpha$-canonical de Bruijn translation $\mathcal{T}_\Gamma$ ($F : \alpha^n \to \alpha$, atomic $x_1, \dots, x_n : \alpha$, innermost-first inner-binder stack $\Gamma$ handling shadowing cleanly), with complete proofs of (i) injectivity modulo $\alpha$, (ii) permutation equivariance $\mathcal{T}_{[]}(M^\pi) = t^\pi$, and (iii) single-step $E_{M,\pi}$-soundness ($\tilde{\theta}(X) := \mathcal{T}_\Gamma(\theta(X))$ at the identical inner stack $\Gamma$, preserving steps inside higher-order variable arguments and $\lambda$-bodies).
2. **Minors 1–3 & `TARGET.md` Resolved:**
   - Theorem 5 ([L183](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L183)) explicitly notes $P = \emptyset$ ($v = 0$) is trivially solvable and non-empty flattening gives $v \ge 1$.
   - Stage 1 ([L202-L212](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L202-L212)) unifies spine length as exact $\mathcal{S}$-edge count $d \ge 0$ (eliminating the $p$ vs $p+1$ off-by-one ambiguity).
   - Stage 3 Case B ([L240-L254](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L240-L254)) explicitly handles $d = 0$ under `init` when $R_1, R_2$ are both free ($t_1^* = \mathrm{init}(\bot) = t_2^*$), proves $\tau(A_0) \sim C_0 \iff A_0 = [C_0]$ and $\tau(A_{d-1}) \sim C_f \iff A_{d-1} = [C_f]$, and proves last-block merging preserves Step 4.
   - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md#L36) & [L50](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md#L50) updated cleanly; `TARGET.md` `raw($$=0,$=134,`=110)` / `stripped($$=0,$=134)`, `PROOF.md` `raw($$=28,$=2118,`=158)` / `stripped($$=28,$=2118)`, `0` leaks, `0` `__pycache__`.
3. **`verify.py` Untouched & Re-Verified:** `.venv/bin/python -B -W error -u targets/boudet-dmtcs270-permuted-term-undec/verify.py` exited `0` (`lines=881`, `nodes=7235`, exact stdout match to `TARGET.md` and `PROOF.md`).

### Final Pass-2 Verdict

**`PASS`** — All Pass-1 findings (Issue 1 + Minors 1–3) are completely resolved with zero regressions.
