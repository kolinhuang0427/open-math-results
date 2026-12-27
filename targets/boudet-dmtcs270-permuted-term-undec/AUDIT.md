# Blind Adversarial Pass-1 Pro Audit (`audit-5`) — `boudet-dmtcs270-permuted-term-undec`

- **Verdict:** **`NEEDS_FIX`**
- **Target:** `targets/boudet-dmtcs270-permuted-term-undec/`
- **Primary Source (VoR independently verified):** Alexandre Boudet, *"Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **4** (2000), pp. 011–030 (`doi:10.46298/dmtcs.270`, `hal:hal-00958942` v1, `dmtcs:270`; received Dec. 6, 1999, revised Jan. 11, 2000, accepted Mar. 15, 2000).
- **Blindness confirmation:** Read **ONLY** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/verify.py), and the canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/270/pdf`). Did **not** read any file in `notes/` or any prior board messages about this target.

---

## 1. Executive Summary

The core mathematical achievement of [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md) — constructing, for every $n \ge 2$ and every $\pi \in S_n \setminus \{\mathrm{id}\}$, a finite, regular, size-preserving, simple, syntactic ($1$-$\Lambda$-step resolvent) equational theory $E_{M,\pi}$ encoding 2-counter Minsky machine halting (Lemmas 1–2, Theorem 3), proving bidirectional equivalence across first-order term universes (Theorem 4 `(a) <=> (b) <=> (c)`), and proving **decidability of general first-order $E_{M,\pi}$-unification** via the 3-stage Class-DAG Bounded-Height Unifier Theorem (Theorem 5) — is **completely sound and genuinely impressive**.

However, adversarial auditing caught **one genuine proof bug in Theorem 4 `(d) => (c)`** (`PROOF.md` lines 169–171): the argument replaces *"every **maximal** subterm of $M$ whose head is not in $\Sigma_{M,\pi}$ ... uniformly by opaque free function symbols"*, which **fails** whenever $E_{M,\pi}$-equality steps occur inside the argument of a higher-order variable or an inner $\lambda$-abstraction (concrete counterexample: $M = H(t_0)$ for a free variable $H : \alpha \to \alpha$ and a $\pi$-invariant $\Sigma_{M,\pi}$-term $t_0$). Replacing maximal-subterm opaque replacement with a **recursive structural translation $\mathrm{tr}$** (translating non-$\Sigma_{M,\pi}$ variable heads into $r$-ary free function symbols applied to recursively translated arguments and de Bruijn $\lambda$-binders into a unary free symbol) fixes `(d) => (c)` cleanly in 3 lines.

Because `(d) => (c)` is an explicit part of the Main Theorem and directly links first-order terms to Boudet's higher-order pattern equation $\lambda \overline{x}. F(\overline{x}) =_{\eta\beta E} \lambda \overline{x}. F(\overline{x^\pi})$, the verdict is **`NEEDS_FIX`**.

---

## 2. Primary-Source & VoR Verification

Independently downloaded `https://dmtcs.episciences.org/270/pdf` (deleted from `/tmp` after verification):
- **File size:** `186,869` bytes (exact match to `TARGET.md` and `PROOF.md`).
- **Page count:** `20` pages == published `pp. 011–030` (exact match).
- **SHA-256:** `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92` (exact match).
- **Publication metadata:** *DMTCS* **4**, 2000, pp. 011–030; received Dec. 6, 1999, revised Jan. 11, 2000, accepted Mar. 15, 2000.
- **Exact definitions & verbatim quotes checked against VoR:**
  - Breazu-Tannen's conservative extension theorem (Theorem 2, p. 13): $s =_{\eta\beta E} t \iff s\downarrow^\eta_\beta =_E t\downarrow^\eta_\beta$. Exact match.
  - Syntactic / resolvent presentation & simple theory (Definition 4, p. 15): finite $E$ where every $E$-equality proof uses at most one $\Lambda$-step; simple means no equality $s =_E u$ with $u$ a strict subterm of $s$. Exact match.
  - Bound variables interpreted as free function symbols of arbitrary arity (Definition 7, p. 25): justifies **general** first-order $E$-unification over $\Sigma_E \cup \Sigma_{\mathrm{free}}$. Exact match.
  - Trivial vs. non-trivial $E$-solution (Proposition 2 & §6 p. 26) and verbatim conjecture quotes (§6 p. 26 & §7 p. 27): exact match.

---

## 3. Blocking Defect (`NEEDS_FIX`)

### Defect 1 (Mathematical Proof Bug): Theorem 4 `(d) => (c)` Breaks Under Opaque Maximal-Subterm Replacement
- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md#L169-L171) (`Theorem 4`, `(d) => (c)`).
- **Current wording:** *"Since every symbol of $\Sigma_{M,\pi}$ is first-order, replacing every maximal subterm of $M$ whose head is not in $\Sigma_{M,\pi}$ (free/bound variables other than $x_1, \dots, x_n$, higher-order applications, and inner $\lambda$-abstractions modulo $\alpha$-equivalence) uniformly by opaque free function symbols (preserving $\pi$ on $x_1, \dots, x_n$) yields a first-order term $t$ over an extension $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ with $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$."*
- **Concrete counterexample to this proof step:** Let $H : \alpha \to \alpha$ be a higher-order free variable, and let $t_0(x_1, \dots, x_n)$ be a non-trivial $\pi$-invariant $\Sigma_{M,\pi}$-term ($t_0 \neq t_0^\pi$ and $t_0 =_{E_{M,\pi}} t_0^\pi$). Set $M := H(t_0)$ (or $M := G(\lambda z.\, t_0)$ for $G : (\alpha \to \alpha) \to \alpha$). Then $\sigma = \{F \mapsto \lambda \overline{x}. M\}$ is a valid $\eta$-long $\beta$-normal solution of (d) with $M \neq_\alpha M^\pi$ and $M =_{E_{M,\pi}} M^\pi$. However, the **entire term $M$** is a maximal subterm of $M$ whose head ($H$, resp. $G$) lies outside $\Sigma_{M,\pi}$:
  - Replacing $M = H(t_0)$ opaquely by a $0$-ary constant $c_{H(t_0)}$ either maps $M$ and $M^\pi$ to the same constant ($t = t^\pi$, violating $t \neq t^\pi$) or to distinct constants $c_{H(t_0)} \neq c_{H(t_0^\pi)}$ (violating $t =_{E_{M,\pi}} t^\pi$);
  - Replacing $M = H(t_0)$ opaquely by $f_{H(t_0)}(x_1, \dots, x_n)$ yields $t = f_{H(t_0)}(x_1, \dots, x_n) \not=_{E_{M,\pi}} f_{H(t_0)}(x_{\pi(1)}, \dots, x_{\pi(n)}) = t^\pi$ because $f_{H(t_0)}$ is a free symbol!
  Opaque replacement of *maximal* subterms destroys $E_{M,\pi}$-steps occurring *inside* arguments of higher-order variables or inside inner $\lambda$-abstractions.
- **Required Fix (surgical, 3 lines):** Replace opaque maximal-subterm replacement with the **recursive structural translation $\mathrm{tr}$** on $\eta$-long $\beta$-normal terms (using de Bruijn indices for $\lambda$-bound variables other than $x_1, \dots, x_n$, so $\alpha$-equivalence becomes syntactic identity):
  - $\mathrm{tr}(f(M_1, \dots, M_r)) := f(\mathrm{tr}(M_1), \dots, \mathrm{tr}(M_r))$ for $f \in \Sigma_{M,\pi}$;
  - $\mathrm{tr}(x_i) := x_i$ for $1 \le i \le n$;
  - $\mathrm{tr}(y(M_1, \dots, M_r)) := f_{y, r}(\mathrm{tr}(M_1), \dots, \mathrm{tr}(M_r))$ for any other free or de-Bruijn-indexed bound variable $y$ applied to $r \ge 0$ arguments ($f_{y, r} \in \Sigma_{\mathrm{free}}$ fresh of arity $r$);
  - $\mathrm{tr}(\lambda.\, N) := \mathrm{lam}(\mathrm{tr}(N))$ ($\mathrm{lam} \in \Sigma_{\mathrm{free}}$ fresh unary).
  Then $\mathrm{tr}$ is injective modulo $\alpha$-equivalence, commutes with $\pi$ ($\mathrm{tr}(M^\pi) = \mathrm{tr}(M)^\pi$), and maps every first-order $E_{M,\pi}$-axiom step $s[l\theta]_p \leftrightarrow_{E_{M,\pi}} s[r\theta]_p$ to $\mathrm{tr}(s)[l(\mathrm{tr}\circ\theta)]_p \leftrightarrow_{E_{M,\pi}} \mathrm{tr}(s)[r(\mathrm{tr}\circ\theta)]_p$ (including steps inside arguments of higher-order variables and inside $\lambda$-bodies). Hence $t := \mathrm{tr}(M)$ satisfies $t \neq t^\pi$ and $t =_{E_{M,\pi}} t^\pi$.

---

## 4. Non-Blocking Minor Polish Notes

1. **Stage 1 spine-length indexing (`PROOF.md` lines 183–189):** Line 183 defines $p$ as the $0$-indexed last $\mathcal{S}$-site (so the spine has $p + 1 \ge 0$ $\mathcal{S}$-edges, with $p = -1$ for $W \to \mathrm{init}(R)$), while lines 186 and 189 refer to *"spine lengths $p_1$ and $p_2$"* and *"the node at depth $p_1$"*. Using $p \ge 0$ consistently as the number of $\mathcal{S}$-edges (with $p = 0$ for $W \to \mathrm{init}(R)$) makes both lines match verbatim.
2. **Ground unification problem edge case ($v = 0$, Theorem 5):** Note in one clause that flattening any non-empty problem $P$ introduces $v \ge 1$ variables (and empty $P = \emptyset$ is trivially solvable).
3. **Optional `verify.py` AST hardening:** `ast_self_audit()` blocks `float`, `complex`, `pow`, `divmod`; optionally also include `round`, `eval`, `exec`, `compile` (none occur in `verify.py`).

---

## 5. Adversarial Line-by-Line Audit of Verified-Sound Components

1. **Axiom Schemes & Lemma 1 (`PROOF.md` §3):** Verified finiteness ($|E_{M,\pi}| \le k^2 + k^3 |\Delta|$), regularity ($\mathrm{Var}(l) = \mathrm{Var}(r)$), exact size-preservation ($|l| = |r|$), simplicity (no strict subterm equality), finite ground classes, and decidable word problem for arbitrary $n \ge 2$ and arbitrary $\pi \in S_n \setminus \{\mathrm{id}\}$ ($k = \mathrm{ord}(\pi) \ge 2$, including non-single-cycle permutations such as $(0\;1)(2\;3\;4)$ of order $6$). **100% sound.**
2. **Lemma 2 (`=_{E_{M,\pi}} = ~`) & Theorem 3 ($1$-$\Lambda$-Step Syntacticness, `PROOF.md` §4):**
   - Verified reflexivity, symmetry (using $\mathrm{ord}(\pi) = k$), transitivity, congruence across all symbol classes (including prepending $\mathbf{S}_a$ and `init`-wrapping), and validity of `(Top)`, `(Step)`, `(Bot)`, `(Escape)` under $\sim$.
   - Verified exact $\mathbb{Z}/k\mathbb{Z}$ arithmetic in the $1$-$\Lambda$-step proof of Lemma 2($\Leftarrow$):
     - `init` with $b = 1$, Subcase (ii), shift $c_0$: $c := (\sum_{I_1} \beta_i - \sum_{I_1} \alpha_i - c_0) \bmod k$ gives $\tilde{\delta} \equiv c_0 \pmod k$ and $c \neq 0$ whenever $u \not\sim u'$ (and $b = 1$ Subcase (i) already has $u \sim u'$, taking $0$ $\Lambda$-steps).
     - Bare $\mathbf{S}_{\alpha_0}$ vs. $\mathbf{S}_{\beta_0}$ with $\alpha_0 \neq \beta_0$: $m = 0$ takes $1$ `(Escape)` or $1$ `(Bot)` $\Lambda$-step; $m \ge 1$ forces $A_0 \vdash_M^{\mathrm{ext}} A_1$ and $1$ `(Step)` $\Lambda$-step shifting $\alpha_1 \mapsto \alpha_1 - c$, preserving block-1 charge difference identically.
   - Verified Theorem 3 lifting from fresh free constants back to non-ground variables with identical $\Lambda$-step count. **100% sound.**
3. **Theorem 4 `(a) => (b) => (c) => (d)` and `(c) => (a)` (`PROOF.md` §5):**
   - `(a) => (b)`: linear, constant-preserving term containing all $n$ variables; verified `(Bot)` + $T$ `(Step)`s + `(Top)` produces $t =_{E_{M,\pi}} t^\pi$ for arbitrary $\pi \in S_n \setminus \{\mathrm{id}\}$.
   - `(c) => (a)`: minimum-size argument cleanly rules out variables, non-$\mathcal{S}\cup\{\mathrm{init}\}$ heads, bare $\mathcal{S}$ heads ($\delta = 0$ since tags on $t$ and $t^\pi$ coincide), $b \ge 2$, and Subcases (i)/(iii) under `init`, forcing $b = 1$, $A_0 \sim C_0$, $A_m \sim C_f$ ($m \ge 1$ since $q_0 \neq q_f$), and singleton-class induction yielding an exact deterministic Peano halting run $C_0 = A_0 \vdash_M \cdots \vdash_M A_m = C_f$. **100% sound.**
4. **Theorem 5 (Decidability of General First-Order $E_{M,\pi}$-Unification, `PROOF.md` §6):**
   - **Stage 1:** Verified Rule 1(1a) & (1b) (including $p = 0$ under `init` and $\mathrm{perm}_n$ adding $0$ new classes), size-set invariance $\{s_1, \dots, s_t\}$, single firing per class, and exact downward recurrence $n_j \le n_j^{(0)} + \sum_{i = j+1}^t n_i \implies |\mathcal{C}_1| = \sum_{j=1}^t n_j \le \sum_{j=1}^t 2^{j-1} n_j^{(0)} \le v \cdot 2^{v-1}$.
   - **Stage 2:** Verified $|\mathcal{C}_2| \le |\mathcal{C}_1| + 6|\mathcal{C}_1|^2 + 3 \le H(v) + 1$ (checked explicitly at $v = 1 \implies H(1) = 9$ and $v = 2 \implies H(2) = 102$), signature containment in $\Sigma_0 = \Sigma_{M,\pi} \cup \Sigma(P)$ (no symbols from $\Sigma \setminus \Sigma_0$ enter $\mathcal{E}_2$, and $\bot \in \Sigma_{M,\pi} \subseteq \Sigma_0$), and alignment preservation (every Stage 2 head in $\{0, q, s, \mathrm{cfg}\}$ forces $R_1 = R_2$ by Lemma 2 Subcase (iii)).
   - **Stage 3:** Verified strong induction Claim across Cases A & B — including adjacent block merging under $\tau$ (preserving zero charge sums, $\mathrm{top}$ unconstrainedness, and last-block $\delta$), free-class collapse to $\bot$ (Subcase (i) via `(Escape)`), constructed $\mathrm{perm}_n$ tails (Subcase (ii) with $[C_f]$ preserved by Stage 2), constructed $\bot$ and non-$\mathrm{perm}_n$ tails, and height bound $N - 1 \le H(v)$. **100% sound.**

---

## 6. Computational Verification

### 6.1 Existing `verify.py` & AST / Hygiene Audit
Command:
```sh
.venv/bin/python -B -W error -u targets/boudet-dmtcs270-permuted-term-undec/verify.py
```
Exit code `0`, `0` `__pycache__`. Verbatim stdout matches `TARGET.md` and `PROOF.md` byte-for-byte:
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
Independent AST inspection of `verify.py`:
- `nodes=7235`, `imports=['ast', 'sys']`, `binops={'Add': 103, 'Sub': 15, 'Mult': 7}`, `augops={}`, `unops={'Not': 13}`, `floats=[]`, `open_lines=[27]`, `fc_lines=[(52, 'float'), (52, 'complex'), (56, 'float'), (57, 'complex')]` (exact match to `TARGET.md` and `PROOF.md`!).
- Delimiter & leak hygiene: `TARGET.md` (`$$=0, $=136, fences=2`, raw & stripped balanced; only `owner: scout-4` in YAML), `PROOF.md` (`$$=28, $=1906, fences=2`, raw & stripped balanced; `leaks=[]`).

### 6.2 Independent Zero-Shared-Code Clean-Room Verification
A standalone zero-shared-code clean-room script in `/tmp/` (deleted after run) independently verified:
1. **Non-single-cycle permutation $\pi = (0\;1)(2\;3\;4) \in S_5$ of order $k = 6$:** Raw 0–1 BFS on `M_halt` (`class_size=1296`, `bare_size=216`, `max_lam=1`, invariant under $\pi, \pi^2, \pi^3$) and `M_loop` (`class_size=216`, `bare_size=36`, `max_lam=1`, not invariant under $\pi, \pi^2, \pi^3$), with exact BFS == independent analytic $\sim$;
2. **Adversarial Stage 1–3 general FO unification stress suite & randomized fuzzer ($k = 2$ and $k = 3$):** Verified `init`-wrapped $p_1 = 0$ alignment (`S1`), shared variable across counter/spine-tail/free-symbol (`S2`), $v = 1$ boundary (`S3`), $k = 3$ forced $\mathrm{perm}_3$ rotation by $c = 2$ (`S4_k3`), and `14` randomized valid general FO unification problems (`fuzz_passed=14`), checking BOTH forward and reverse arbitrary hyperedge tie-breaking in Stage 3 and re-verifying ground unifiers via raw 0–1 BFS.

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_K6_OK mach=M_halt k=6 pi=(1, 0, 3, 4, 2) class_size=1296 max_lam=1 bare_size=216 inv=True
CLEAN_K6_OK mach=M_loop k=6 pi=(1, 0, 3, 4, 2) class_size=216 max_lam=1 bare_size=36 inv=False
CLEAN_STAGE123_STRESS_OK S1(c1=12,c2=18) S2(c1=9,c2=11) S3(v=1,c2=1) S4_k3(c1=14,c2=20) fuzz_passed=14
```


---

## 7. Pass-2 Delta Sign-Off (`audit-5`, `2026-12-27`)

- **Pass-2 Verdict:** **`PASS`**
- **Reviewed revision:** `updated: "2026-12-27T02:35:30Z"` — strictly blind to `notes/`; inspected updated [TARGET.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/PROOF.md), and confirmed [verify.py](file:///Users/kolin/Documents/open-math/targets/boudet-dmtcs270-permuted-term-undec/verify.py) untouched.

### Delta Verification Checklist

1. **Theorem 4 `(d) => (c)` (`FIXED — SOUND, ZERO GAPS`):**
   - Recursive $\alpha$-canonical de Bruijn translation $\mathcal{T}_\Gamma$ cleanly replaces opaque maximal-subterm replacement (handling $F : \alpha^n \to \alpha$, atomic $x_1, \dots, x_n : \alpha$, inner binder shadowing via smallest de Bruijn index $\mathrm{db}_j$, injectivity modulo $\alpha$, equivariance $\mathcal{T}_{[]}(M^\pi) = \mathcal{T}_{[]}(M)^\pi$, and single-step $E_{M,\pi}$-soundness inside higher-order arguments and $\lambda$-bodies since $E_{M,\pi}$-axioms introduce no $\lambda$-binders).
2. **Theorem 5 & Stage 1–3 Refinements (`VERIFIED — ZERO REGRESSIONS`):**
   - Empty problem ($P = \emptyset$) and non-empty flattening ($v \ge 1$) explicitly noted; spine length unified to $\mathcal{S}$-edge count $d \ge 0$ across Stage 1 and Stage 3; Stage 3 Case B explicitly handles `d = 0` under `init` (both-free `init(bot)` and both-constructed $R_1 = R_2$), proves $\tau(A) \sim C_{0/f} \iff A = [C_{0/f}]$, and proves non-top and top last-block merging preservation.
3. **`TARGET.md`, `verify.py`, & Hygiene (`VERIFIED`):**
   - `TARGET.md` L36 & L50 clean and exact; `verify.py` untouched, exit `0`, `0` `__pycache__`, `nodes=7235`, exact stdout match; delimiters balanced raw & stripped (`TARGET.md`: `$$=0, $=134, fences=2`; `PROOF.md`: `$$=28, $=2118, fences=2`), zero leaks.
