# Blind Pro R1 Audit — `basaldella-terui-lmcs2010-ludics-church-rosser`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Date:** `2026-12-29`  
**Audited Files (verified SHA-256):**
- [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/TARGET.md): `1c0bda88c79c1d4bff5938763cf5f2cd6721c5fa1bae9673da4a6b138f2281db`
- [`notes/attack-2-proof.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-proof.md): `a2d9437eaf4fe7fb849f6a699a07ded6a079e31d25b431c801cb6d7c38979c9c`
- [`notes/attack-2-verify.py`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-verify.py): `24f332706f100a3842c24f2520ff20fd62c42c37838b1c2cd16d06f75b08b149`
- **Primary Source Inspected Verbatim:** Michele Basaldella and Kazushige Terui, *"On the meaning of logical completeness"*, *LMCS* **6**(4:11), 2010, `arXiv:1011.1625v2` (`meaningfinalfinal.tex`, ll. 470–1600, and `lmcs.cls` ll. 442–463).

## Verdict: **R1 PASS** — `written proof, internally audited` (`0` blocking defects, `3` minor non-blocking nits `N1–N3`)

**Summary Assessment:** The proof cleanly, rigorously, and comprehensively resolves the verbatim open question of Basaldella and Terui (§1.3, p. 10, `meaningfinalfinal.tex` L1404–1407): full Church–Rosser **fails (`NO` / disproved)** on the coinductive calculus $\mathcal{D}$ of `Definition 1.1` across every standard contextual cut-reduction semantics (branch-selecting head reduction $\rightharpoonup$, finite-step contextual $\longrightarrow_{\mathrm{BT}}^*$ and $\longrightarrow_{\mathrm{rep}}^*$, strongly convergent transfinite $\Longrightarrow_{\mathrm{BT}}^\infty$ and $\Longrightarrow_{\mathrm{rep}}^\infty$, strongly convergent transfinite $\beta\Omega$-reduction $\Longrightarrow_{\beta\Omega}^\infty$, and productive coinductive parallel reduction $\Rightarrow_1^*$), paired with sharp positive boundary theorems: full Church–Rosser **holds** on finite designs $\mathcal{D}_{\mathrm{fin}}$ under $\longrightarrow_{\mathrm{BT}}$ (Theorem 3), and normal-form invariance $\llbracket D \rrbracket = \llbracket E \rrbracket$ + Unique Normal Forms (`UN`) hold on all of $\mathcal{D}$ (Theorem 4). All strict L15 scope boundaries and non-claims are cleanly respected.

---

## 1. Primary-Source Fidelity Check (`meaningfinalfinal.tex`)

- **Open problem (`meaningfinalfinal.tex` L1404–1407):** Verbatim match (*"Associativity corresponds to a weak form of the Church-Rosser property: the normal form is the same even if we do not follow the head reduction strategy. In this paper we are not concerned with the full Church-Rosser property, and leave it as an open question."*).
- **Syntax & definitions verified verbatim:**
  - `Definition 1.1` (`designs`, L542–570): coinductive 3-sorted grammar ($P ::= \Omega \mid \Bigwedge\{S_i : i \in I\}$, $S ::= N_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle$, $N ::= x \mid \sum_{a \in A} a(\vec{x}_a). P_a$) with arbitrary index sets $I$ and countable variable set $\mathcal{V}$ (no finiteness constraint on $\mathsf{fv}(D)$).
  - Identity-free definition (L663–670): a variable $x$ is an *identity* only when occurring inside brackets $\langle \dots, x, \dots \rangle$, **not** as a head variable $x \mid \overline{a}\langle \dots \rangle$. Confirmed that $K_1 = a(\vec{u}).(u_1 \mid \overline{a}\langle \vec{K}_0 \rangle)$ in Theorem 2 is genuinely identity-free.
  - Commented conjunction-preserving cut rule `Q /\ ((Sum a(x).P_a) | b<N>) -> Q /\ P_b[N/x]` confirmed verbatim at `meaningfinalfinal.tex` L1074–1083.
  - `Definition 1.7` ($\nondet$, L1066), `Example 1.8(3)` (L1110), `Definition 1.9` ($\llbracket \cdot \rrbracket$, L1197), `Lemma 1.10` (`l-facts`, L1232), and `Theorem 1.12` (`t-assoc`, L1395) all match verbatim. (See minor numbering nit `N1` below for `Lemma 1.3` / `Definition 1.4` / `Definition 1.5`.)

---

## 2. Theorem-by-Theorem Mathematical Audit

1. **Proposition 0 (Branch-selecting head reduction $\rightharpoonup$): PASS.**
   - `Example 1.8(3)` yields $P \rightharpoonup \maltese$ and $P \rightharpoonup \Omega$ (both irreducible under $\rightharpoonup$ and any contextual closure of it, and $\maltese \neq \Omega$) over any signature with $|A| \ge 2$.
2. **Theorem 1 (Contraction + Infinite $\Bigwedge$, Versions 1a, 1b, 1c): PASS.**
   - **Version 1a** ($\mathsf{ar}(a) \ge 1$, open depth-6 witness $D = (a(z). \Bigwedge_{k \in \mathbb{N}} (y_k \mid \overline{a}\langle z \rangle)) \mid \overline{a}\langle N \rangle$):
     - Confirmed $D \in \mathcal{D}$ strictly obeys `Definition 1.1` (arity padding via closed cut-free $K_0$ preserves every invariant when $\mathsf{ar}(a) > 1$).
     - Confirmed $D \longrightarrow^2 D_1$ (cut-free, $\Omega$-free normal form) and $D \longrightarrow^1 D_2$.
     - Confirmed invariant $\mathcal{C}$: every non-$\Omega$ positive subdesign $U$ of $E \in \mathcal{C}$ ($E$, $S_k$, $S'_k$, $\Bigwedge\{R_{\mathrm{in}}\}$, $\maltese$) has $\llbracket U \rrbracket \neq \Omega$ (so $\longrightarrow_\Omega$ is completely inapplicable — omitted $\Omega$-components in partial sums are already $\Omega$ and excluded by $P \neq \Omega$); every cut redex $R_{\mathrm{in}}$ sits at exact fixed depth $4$ (independent of $k$); every single step of $\longrightarrow_{\mathrm{rep}}$, $\longrightarrow_{\mathrm{BT}}$ (including idempotent self-loops $S_{k_0} \longrightarrow_{\mathrm{BT}} S_{k_0}$ and non-erasing $S_{k_0} \wedge S'_{k_0}$), or $\longrightarrow_{\beta\Omega}$ removes at most $1$ index from $U(E)$.
     - Strong convergence **(SC1)** ($\lim_{m \to \omega} d_m = 4 \neq \infty$) forces every strongly convergent sequence from $D_2$ to have finite ordinal length $\alpha < \omega$, leaving $U(E_\alpha)$ infinite $\neq \emptyset = U(D_1)$. Hence finite-step CR, strongly convergent transfinite CR, and strongly convergent transfinite $\beta\Omega$-CR all fail.
   - **Version 1b** ($\mathsf{ar}(a) \ge 1, \mathsf{ar}(e) \ge 2$, closed witness $D_{\mathrm{closed}}$):
     - Confirmed $\mathsf{fv}(D_{\mathrm{closed}}) = \emptyset$, $K_k$ pairwise distinct (3-sorted depth $3k+1$, closed, cut-free, identity-free), every redex $R_{\mathrm{in}}$ at exact fixed depth $5$, zero subdesigns with $\llbracket U \rrbracket = \Omega$.
   - **Version 1c** ($\mathsf{ar}(a) \ge 1, \mathsf{ar}(e) \ge 2$, finitely generated deterministic $D_{\mathrm{det}}$):
     - Confirmed $D_{\mathrm{det}}$ is deterministic and finitely generated, $D_{\mathrm{det}} \longrightarrow^2 P_{\mathrm{det}}[N'/z]$ (cut-free), while every finite $\longrightarrow_{\mathrm{BT}}$ / $\longrightarrow_{\mathrm{rep}}$ sequence from $P_{\mathrm{det}}[N/z]$ modifies at most finitely many positions per conjunct, leaving infinitely many copies of $R_{\mathrm{in}}$ (at depths $4, 7, 10, \dots$).
3. **Theorem 2 (Closed Linear Deterministic Collapsing Tower $T$): PASS.**
   - Over any non-trivial signature ($|A| \ge 2$ or $\mathsf{ar}(a) \ge 1$), $T$, $T_A$, $T_B$ are closed, total, linear, deterministic, identity-free, and finitely generated.
   - Verified exact 3-sorted contraction depths $d_k = 3k + 4 \to \infty$ for $T \Longrightarrow^\omega T_A$ and $d_k = 3k + 1 \to \infty$ for $T \Longrightarrow^\omega T_B$, with $T^{(k)} \equiv_{3k} T_A$ and $U^{(k)} \equiv_{3k} T_B$.
   - Verified $T_A \neq T_B$, single-step invariance $T_A \longrightarrow_{\mathrm{BT}} E \implies E = T_A$ (including non-erasing via $T_A \wedge T_A = T_A$), limit-ordinal invariance via `Lemma 1.3` (`l-equiv`) even inside full nondeterministic $\mathcal{D}$, and productive coinductive parallel non-confluence ($T \Rightarrow_1 T_A, T_B$ with $T_A, T_B$ fixed points). Properly does not claim $\beta\Omega$-non-confluence for $T$ (since $\llbracket T_A \rrbracket = \llbracket T_B \rrbracket = \Omega$).
4. **Theorem 3 (Full Church–Rosser of $\longrightarrow_{\mathrm{BT}}$ on $\mathcal{D}_{\mathrm{fin}}$): PASS.**
   - Audited Lemmas 3.1–3.4 line by line:
     - $\Omega$ has zero outgoing $\longrightarrow_{\mathrm{BT}}$ steps and $\Omega \Rightarrow_1 Q \iff Q = \Omega$, so $\Rightarrow_1$ and $D^*$ preserve $\mathcal{D}_{\mathrm{fin}}$ (finite $\sum$-support).
     - Lemma 3.1 (reflexivity and $\wedge$-closure): exact for $\Omega$, $\maltese$, and overlapping finite $\mathbf{S}_1, \mathbf{S}_2$.
     - Lemma 3.2 (sandwich $\longrightarrow_{\mathrm{BT}} \subseteq \Rightarrow_1 \subseteq \longrightarrow_{\mathrm{BT}}^*$): Phase 1 accumulates all $Q_{i,j}$ via idempotent `And-Ctx` ($W = W \wedge S_i \longrightarrow_{\mathrm{BT}}^* W \wedge Q_{i,j}$); Phase 2 absorbs each $S_r$ via $Z_r \wedge Q_{r,1} = Z_r$ (since $Q_{r,1} \in \mathcal{Q}_r$ is a non-$\Omega$ sub-conjunct of $T$). $\Omega$-absorption case handled cleanly via $Z = \Bigwedge(\mathbf{S} \setminus \{S_{i_0}\}) \neq \Omega$.
     - Lemma 3.3 (Simultaneous Substitution Lemma): capture-avoiding via $\alpha$-equivalence, handles newly created cuts ($x \mid \overline{b}\langle \vec{M} \rangle$ under $[N/x]$ reduced via **(P-App)**), and resolves substitution-induced conjunct collisions ($S_1\sigma = S_2\sigma = T$) cleanly via $\mathcal{Q}'_T := \{Q\sigma' : S\sigma = T, Q \in \mathcal{Q}_S\}$ (finite, nonempty).
     - Lemma 3.4 (Takahashi Triangle $D \Rightarrow_1 D' \implies D' \Rightarrow_1 D^*$): handles both **(P-App)** and **(P-Cut)** subcases, $\Omega \in \mathcal{Q}_{S_0}$ forcing $S_0^* = \Omega$ and $D^* = \Omega$, and idempotent collapse $\bigwedge_{Q \in \mathcal{Q}_S} S^* = S^*$ (crucially using $\mathcal{Q}_S \neq \emptyset$).
5. **Theorem 4 (Normal-Form Invariance & $\mathsf{UN}$ on full $\mathcal{D}$): PASS.**
   - **(Cut)** via `Lemma 1.10(2)`, **(And-Ctx)** via `Lemma 1.10(3)`, **(Sum-Ctx)** via `Definition 1.9`.
   - **(App-0)** / **(App-$k$)**: injective renaming $\rho : \mathcal{V} \xrightarrow{\sim} \mathcal{V} \setminus \{y_0\}$ cleanly avoids the infinite-$\mathsf{fv}$ freshness obstruction, commutes with substitution, $\rightharpoonup$, and $\llbracket \cdot \rrbracket$, and invokes Associativity (`Theorem 1.12`) validly.
   - Cut-free fixed-point proof ($\llbracket N \rrbracket = N$) verified across all 5 clauses of `Lemma 1.3` (`l-equiv`), giving `UN` on full $\mathcal{D}$.
6. **Section 5 (Strict L15 Scope & Non-Claims): PASS.**
   - Explicitly leaves open strict set-replacement $\longrightarrow_{\mathrm{rep}}$ on non-terminating $\mathcal{D}_{\mathrm{fin}}$, unboundedly parallel $\beta\Omega$-reduction, and degenerate signatures ($|A| = 0$ or $|A|=1, \mathsf{ar}(a) = 0$).

---

## 3. Minor Non-Blocking Nits (`N1–N3`)

- **`N1` (Primary-source environment numbering off by 1 in §1.1, [`attack-2-proof.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-proof.md#L16-L24) & passim):** Under `lmcs.cls` (ll. 442–455), `defi`, `lem`, `thm`, `exa`, `exas` share a single section counter. In `meaningfinalfinal.tex` (and the published LMCS VoR), `\label{l-equiv}` (L820) is **Lemma 1.3** (cited as `Lemma 1.2`), `\label{conj binary}` (L871) is **Definition 1.4** (cited as `Definition 1.3`), and `\label{conj extension}` (L905) is **Definition 1.5** (cited as `Definition 1.4`). Citations `1.7`–`1.12` are exact.
- **`N2` (Verifier `PYTHONHASHSEED`-dependent step count, [`attack-2-verify.py`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-verify.py#L536), [#L785](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-verify.py#L785), [#L1351-L1356](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-verify.py#L1351-L1356)):** `bt_path_to_dev`, `takahashi_bt_path`, and the `T7` 2-step cap (`e2s = list(step_pos(E, "bt"))[:2]`) iterate over unsorted `set`/`frozenset` objects, so `verified_bt_steps` varies across runs with random `PYTHONHASHSEED` (`3077` in `#3979`, `3106` in `#3980`, `3136` in our run below). Every step is still verified via `verify_bt_path`; sorting before slicing/iterating would make the count deterministic. (Minor comment mismatch on l. 1351: comment says `capped at 10` while code caps `T7` at `2`.)
- **`N3` (Expositional clarity in Theorems 2 & 3):** In Theorem 2(3), the coinduction relation $\mathcal{R}$ is written for the nullary case $T_A = (a.T_A)\mid\overline{a}$; for positive arity, include the finite subdesigns of $K, K_0, K_1$ in $\mathcal{R}$. In Theorem 3, the 3-sorted distinction between predesign parallel reduction $S \Rightarrow_1^{\mathrm{pre}} Q$ (rules **(P-App)**/**(P-Cut)**) and positive parallel reduction $\Bigwedge \mathbf{S} \Rightarrow_1^{\mathrm{pos}} D'$ (rule **(P-And)**) is implicit via $\Bigwedge\{S\} = S$ and guarantees zero circularity in Lemmas 3.3–3.4.

---

## 4. Verifier Execution & Independent Adversarial Checks

1. **Author verifier executed verbatim:**
   ```text
   .venv/bin/python -B -W error -u targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/attack-2-verify.py
   ```
   Exit code `0` (72s), verbatim stdout:
   ```text
   AST_SELF_AUDIT=PASS nodes=11661
   THEOREM1_COUNTEREXAMPLES=PASS open=9 closed=6 det=6
   THEOREM2_COLLAPSING_TOWER=PASS steps_A=12 steps_B=12
   THEOREM3_FINITE_CR_BT=PASS suite=8 takahashi_edges=55 verified_bt_steps=3136 joined_2step=325
   THEOREM4_NF_INVARIANCE=PASS cases=6 edges=197
   ALL_CHECKS_PASSED
   ```
   Audited `ast_self_audit` (stdlib `ast`/`sys` only, zero floats/complex/division/pow/mod), `canon` (compositional $\alpha$-canonicalization via placeholder levels), `step_pos`/`step_neg`, `verify_bt_path` (asserts every single `-->_BT` transition), and `norm_design`.
2. **Independent adversarial checks by `audit-1`:**
   - Multi-argument simultaneous substitution with variable capture & name swap (`e(x, y).(x|a<y> /\ y|a<x> /\ z|e<x,y>) | e<N1, N2>` with free `y` in `N1` and free `x` in `N2`): all `7` 1-step `-->_BT` reducts joined at `dev(D)` via verified `-->_BT` paths and preserved `[[.]]`.
   - Nested `Sum` bound-variable capture + $\Omega$-producing branch under simultaneous substitution: all `11` 1-step `-->_BT` reducts joined at `dev(D)` and preserved `[[.]]`.
   - Verified Section 5.1's `T8` strict set-replacement collision split (`len == 1` vs `len == 2`).

**Final Label:** `written proof, internally audited` (not external peer review / not Lean 4).
