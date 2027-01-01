# Independent Blind Adversarial Audit: `brunet-pous-mfcs2016-nka-literate`

- **Target:** [TARGET.md](TARGET.md)
- **Proof audited (Pass 2):** [PROOF.md](PROOF.md) (`275` lines; Pass 1 audited `272` lines)
- **Verifier audited:** [verify.py](verify.py) (unchanged from Pass 1; SHA-256 `ba6b86b03d2ebf5c3204747a29dae7a65cedb17622286174832297e41a029500`, `12009` AST nodes, `1440` lines)
- **Primary sources verified:**
  1. Paul Brunet and Damien Pous, *"A Formal Exploration of Nominal Kleene Algebra"*, *41st International Symposium on Mathematical Foundations of Computer Science (MFCS 2016)*, *LIPIcs* Vol. 58, Article No. 22, pp. 22:1–22:13, 2016 (`doi:10.4230/LIPIcs.MFCS.2016.22`; compiled VoR PDF `536,945` B, `13` pp., SHA-256 `146ba8f44224350242f27b54ac4d456413f58e24ceee23e4995cb7424991eb96`).
  2. Dexter Kozen, Konstantinos Mamouras, and Alexandra Silva, *"Completeness and Incompleteness in Nominal Kleene Algebra"*, Cornell CIS Technical Report, Nov. 14, 2014 (`hdl:1813/38143`; compiled PDF `23` pp., SHA-256 `e12e1026c7998e365cea33def7127640e1c4c3b2c621f56c8af3c7a2634d1755`, **KMS14**).
- **Verdict (Pass 2):** **`PASS`** — **`0` blockers** (both Pass-1 mathematical blockers B1–B2 and Nits N1–N4 cleanly resolved; `0` blockers in [verify.py](verify.py)), **`1` optional non-blocking nit** (Pass-1 Nit 5).

---

## 1. Executive Summary

The overall proof architecture in [PROOF.md](PROOF.md) — finite-orbit conservativity (Lemma 2), rigidification via `expand`/`collapse` modulo stabilizers $H_i$ (Lemma 3), pure-KA signature expansion for variable exposure (Lemma 4), rigid canonical scope computation `canon_scopes` (Lemma 5), support-refined Boolean-atom completeness over $\mathrm{AL}_{\mathcal{O}}$ (Theorem 2), and the stabilizer-sum delimiter encoding $\varphi$ with block decoder `dec` (Theorem 3) — is genuinely deep, well-engineered, and **completely sound across Lemmas 1–4, Proposition 1, and Theorem 3** (and independently stress-tested by a clean, non-tautological pure-integer verifier [verify.py](verify.py)).

However, a line-by-line adversarial check uncovered **two real mathematical proof blockers** inside Lemma 5 and Theorem 2:

1. **Broken induction measure in Theorem 2 ([PROOF.md](PROOF.md#L181-L185)):** Theorem 2 inducts on $K := \max(|e_1|_\nu, |e_2|_\nu)$ and immediately re-invokes Lemma 5A, claiming *"canonicalization never increases $\nu$-height"*. This claim is **false**: the expression
   $$e = \nu x.\,\Bigl(\bigl(\nu y.\,(l_2(y)\cdot l_3(x,y))\bigr)\cdot\bigl(\nu z.\,(l_3(x,z)\cdot l_2(z))\bigr)\Bigr)$$
   has $|e|_\nu = 2$, whereas its unique canonically scoped equivalent $\nu a_0.\,(l_2(a_0)\cdot\nu a_1.\,(l_3(a_1,a_0)\cdot\nu a_2.\,(l_3(a_1,a_2)\cdot l_2(a_2))))$ has $\nu$-height **$3 > 2$** (confirmed computationally). Calling Lemma 5A inside the induction therefore breaks well-foundedness of the induction on $K$.
2. **Invalid "fully exposed" invariant in Lemma 5 / Claim 5A and missing justification in Claim 5B ([PROOF.md](PROOF.md#L134), [PROOF.md](PROOF.md#L149), [PROOF.md](PROOF.md#L170)):**
   - Claim 5A does **not** preserve Lemma 4's recursive *"fully exposed"* condition (`L111–L112`): starting from $\nu z.\,\nu x.\,(l_0(z)\cdot(l_0(z)+l_1(x))^\star\cdot l_0(z))$, Lemma 4 yields the summand $\nu z.\,\nu x.\,(l_0(z)l_0(z)^\star l_1(x)(l_0(z)+l_1(x))^\star l_1(x)l_0(z)^\star l_0(z))$, whose Claim 5A rewrite $\nu z.\,(l_0(z)l_0(z)^\star \cdot \nu x.(l_1(x)(l_0(z)+l_1(x))^\star l_1(x)) \cdot l_0(z)^\star l_0(z))$ has inner body $t' = l_1(x)(l_0(z)+l_1(x))^\star l_1(x)$ in which $z \in \mathrm{FV}(t')$ occurs *only* inside a star.
   - At [PROOF.md](PROOF.md#L149), the parenthetical claim *"no free occurrence of $x$ lies inside any starred factor $f$"* is false for interior starred factors (e.g., $(l_0(z)+l_1(x))^\star$ above).
   - At [PROOF.md](PROOF.md#L170), Claim 5B deduces that $a_d$ occurs in $\gamma$'s subword purely from $a_d \in \mathrm{FV}(\nu a_{d+1}.t'')$, which fails without invoking *bound-variable exposure* for $a_d$ (counterexample if $a_d$ is unexposed: $\nu a_0.(l_0(a_0)\cdot\nu a_1.(l_1(a_1)(l_2(a_0))^\star l_3(a_1)))$ on its $0$-iteration word $l_0(\alpha)l_1(\beta)l_3(\beta)$, where $\mathrm{close}(\alpha)=0 < 2 = q(\alpha)$).

Both blockers have clean, self-contained repairs (Section 5) without changing Theorem 3 or the main results.

---

## 2. Primary-Source & Literature Alignment

Checked directly against the compiled published VoR PDF of Brunet–Pous (*MFCS 2016*, `13` pp., SHA-256 `146ba8f4...`) and KMS14 (`23` pp., SHA-256 `e12e1026...`):

- **Brunet–Pous metadata (VoR p. 22:1):** Title, authors (`Paul Brunet`, `Damien Pous`), venue (*41st International Symposium on Mathematical Foundations of Computer Science (MFCS 2016)*, LIPIcs Vol. 58, Article No. 22, pp. 22:1–22:13, 2016), DOI `10.4230/LIPIcs.MFCS.2016.22`, and license (`Creative Commons License CC-BY`) all match [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) verbatim.
- **Verbatim open question (VoR p. 22:12, Section 5 *Future work*):**
  > We leave two questions for future work. First, is it possible to reduce the literate theory of nominal Kleene algebra to that of atomic nominal Kleene algebra? If not, is there a free language theoretic model for which we could obtain decidability?
  > Second, is there a free relational model for our literate theory?

  Matches [TARGET.md](TARGET.md#L27-L28) verbatim.
- **Exact scope & decidability citations:**
  - Question 1 (both sentences) is targeted; Question 2 (free relational model) is explicitly left open, and the Section 4 state-transformer property $\nu a.(R\cdot S) \subseteq (\nu a.R)\cdot(\nu a.S)$ matches VoR p. 22:12 verbatim.
  - VoR page-image inspection of pp. 22:5–22:9 confirms every cited figure, table, definition, lemma, and VoR typographical slip noted in [PROOF.md](PROOF.md): Figs. 1–7, Table 1 (p. 22:8), Definitions 1–17, Lemmas 9, 13, 16, 18, 19, the printed `\bowtie` glyph (extracted as `&` in PDF text) on pp. 22:5 & 22:8, and the VoR typos `(e+f)·e = (e·g)+(f·g)` (Fig. 1(c), p. 22:5), `e·0 = e`, `0·e = e` (Fig. 3(a), p. 22:7), and `e·⊥_A = e`, `⊥_A·e = e` (Fig. 3(b), p. 22:7).
  - Decidability of $\mathrm{NKAnspu}$ follows from VoR Section 3.2 (p. 22:9: *"Thanks to the decidability result for $\mathbb{E}\langle\mathcal{A}\rangle \cap \mathbb{U} \cap \mathbb{C}$ [5], this ensures that all atomic theories are decidable"*, where [5] is Kozen–Mamouras–Petrişan–Silva, *ICALP 2015*, pp. 286–298) together with Lemma 13 and Fig. 7.
- **KMS14 verification:** Checked directly in KMS14 (`hdl:1813/38143`, `23` pp.): KA axioms (p. 3), nominal axioms Eq. (1) (p. 5), congruence rule Eq. (16) (p. 19), alternative language model $\mathrm{AL}$ (Section 3.3, Lemma 3.5, Theorem 3.6, pp. 9–12, Eq. (4) p. 11), and completeness proof architecture (Sections 4.1–4.5, pp. 15–22, Lemma 4.2, Proposition 4.3, Claim 4.4). Crucially, KMS14 runs variable exposure + scope configuration + stack renaming **once before induction** (Sections 4.1–4.3, yielding $I(e_1) = I(e_2)$) and then proves Proposition 4.3 (p. 21) by induction on $\nu$-height **without re-canonicalizing** — which directly informs the repair to Blocker 1 below.
- **Prior-art preemption check:** Web search found no published resolution of Brunet–Pous MFCS 2016 Question 1 (literate-to-atomic reduction or free literate language model).

---

## 3. Line-by-Line Mathematical Audit of [PROOF.md](PROOF.md)

1. **Section 1 ([PROOF.md](PROOF.md#L11-L35), Setup, nominal axioms, `extract` conservativity):**
   - Verified from Brunet–Pous axioms (1)–(3) (p. 22:3) that $\natural(l)$ is automatically the unique least support $\mathrm{supp}(l)$, that $[(i, \bar{u})]_{H_i}$ bijectively parameterizes $\mathcal{O}_i$ with commuting left $\mathrm{FinPerm}(\mathbb{A})$ and right $H_i$ actions, that $\mathrm{NKAnsu}$ matches KMS14's equational system verbatim, and that `extract` gives conservativity of $\mathrm{NKAnmu}[\mathcal{L}]$ over $\mathrm{NKAnmpu}[\mathcal{L}]$ (checked all congruence, distributivity, star-induction, and nominal cases). **Sound.**
2. **Lemma 1 ([PROOF.md](PROOF.md#L42-L48), Table 1 reduction to $\mathrm{NKAnmpu}[\mathcal{L}]$):**
   - Verified `push` elimination of $\langle\pi\rangle$ (including closure of $\mathrm{NKAnmpu}[\mathcal{L}]$ under $\pi \mathbin{\&} -$, nominal axioms (1) and (3) for Fig. 4(a), and (6b) $\mapsto$ (6a)), `extract` for $0$, typed erasure/retyping, typed `extract` for $\bot_A$ (verified $\mathrm{NKAmt}[\mathcal{L}] \vdash \bot_A^\star = \mathrm{id}_A$ via `(2b)+(1c)+(3b)`), and the $\mathcal{L} = \emptyset$ edge case. **Sound** (see Nit 2 for unequal types in `NKAmt`/`NKAnmt`).
3. **Lemma 2 ([PROOF.md](PROOF.md#L50-L60), Finite-orbit conservativity):**
   - Verified equivariance and freshness preservation of $\rho_{\mathcal{O}}$, stability of positive $\mathrm{NKAnmpu}[\mathcal{L}]$ (Definition 10, p. 22:6), and `extract` back to $\mathrm{NKAnmpu}[\mathcal{O}]$ (plus $\mathcal{O} = \emptyset$ remark). **Airtight.**
4. **Proposition 1 ([PROOF.md](PROOF.md#L76-L86), Closure and soundness of $\mathrm{AL}_{\mathcal{O}}$):**
   - Verified capture-free substitution $w[\beta/x]$ preserves distinctness modulo $H_i$, $\mathrm{FinPerm}(\mathbb{B})$-closure, complete idempotent semiring structure (associativity, arbitrary distributivity, star fixpoints), $\mathrm{FV}(w) \cap \mathbb{A} \subseteq \mathrm{FV}(e)$, and axioms (5b), (6a), (6e) (including $x = y$ and $y \notin \mathrm{FV}(u)$ edge cases). **Airtight.**
5. **Lemma 3 ([PROOF.md](PROOF.md#L88-L107), Rigidification `expand`/`collapse`):**
   - Verified $\mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\mathrm{expand}(e)) = q^{-1}(\mathrm{AL}_{\mathcal{O}}(e))$ across every operator, paying special attention to $q^{-1}(\nu x.A) = \nu x.q^{-1}(A)$ (both $x \notin \mathrm{FV}(u)$ and $x \in \mathrm{FV}(u)$, confirming coordinatewise $[x/\beta]$ preserves pairwise distinctness and inverts $[\beta/x]$ modulo $H_i$ because $\beta \notin \mathrm{FV}(u)$ and $x \notin \mathrm{FV}(w')$). Verified `collapse` equivariance, freshness preservation, and $\mathrm{collapse}(\mathrm{expand}(e)) = e$ by $+$-idempotence. **Airtight.**
6. **Lemma 4 ([PROOF.md](PROOF.md#L109-L131), Exposing free and bound variables):**
   - Verified the pure-KA star-induction proof of $(x_1 + \cdots + x_n)^\star = \sum_{s \text{ signature}} T(s)$ across Cases 1, 2, 3a ($u = \varepsilon$), and 3b ($u \neq \varepsilon$, checking every gap including the merged gap $B_m(s)^\star \cdot x_i \cdot B_{m+1}(s)^\star \le B_{m+1}(s')^\star$), as well as the structural induction on $e$. **Airtight** (see Nit 1 for "free occurrences" wording at `L111`).
7. **Lemma 5 & Theorem 2 ([PROOF.md](PROOF.md#L133-L209)):**
   - **Blockers 1 and 2 found** (detailed with counterexamples and repairs in Section 5 below).
   - Independently verified all remaining components of Theorem 2: base case $K = 0$, finiteness of $\Gamma_F$, regularity of $L_S$, $\mathrm{FV}(g_j) = S_j$, well-definedness/freshness/equivariance/derivation-preservation/recovery of the substitution $\sigma$ ([PROOF.md](PROOF.md#L205-L214)), and extension from finite-orbit $\mathcal{O}$ to arbitrary effective $\mathcal{L}$ via Lemma 2. **All remaining components are airtight.**
8. **Section 4 / Theorem 3 ([PROOF.md](PROOF.md#L216-L263), Stabilizer-sum delimiter encoding $\varphi$ & decidability):**
   - Verified soundness ($\Rightarrow$): exact group-theoretic check of $\tau = \pi_l^{-1} \circ \pi^{-1} \circ \pi_{\pi(l)}$ fixing $r_i$, inducing $\alpha \in H_i$, renaming $\tau(d_i) \to d_i$ via `(6a)` (since $d_i, \tau(d_i) \notin \natural(r_i)$), bijection of $H_i$ under left multiplication by $\alpha$, witness independence, exact freshness $\mathrm{FV}(\varphi(l)) = \natural(l)$, and derivation preservation.
   - Verified reflection ($\Leftarrow$): nonemptiness of $\mathrm{enc}(v)$, exact left-to-right decoding $\mathrm{dec}(w) = v$ for all $w \in \mathrm{enc}(v)$ (including $k_i = 0$ adjacent blocks where $\delta_q \neq \delta_{q+1}$ guarantees maximal run length $i_q + 2$), and structural induction $\mathrm{AL}(\varphi(e)) = \bigcup_{v \in \mathrm{AL}_{\mathcal{O}}(e)} \mathrm{enc}(v)$ (checked concatenation $\mathbb{B}$-disjointness and $\nu x$ with both $x \in \mathrm{FV}(v)$ and $x \notin \mathrm{FV}(v)$).
   - Verified reduction $\ll$ of all 8 literate theories in Table 1 to $\mathrm{NKAnspu}$ and resulting decidability. **Section 4 is 100% airtight.**

---

## 4. Mechanized Verification & Hygiene Audit

- Executed `.venv/bin/python -u -B -W error targets/brunet-pous-mfcs2016-nka-literate/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: both exited `RC=0` with byte-identical stdout, zero warnings, and zero `__pycache__`:
  ```text
  AST_AUDIT=PASS nodes=12009
  SUITE1_ORBIT_PHI=PASS eqv=32 fresh=11 wit=13 c3_neg=OK push=OK
  SUITE2_AL_DECODE_DISJOINT=PASS cases=19 eq_pairs=2 disj_pairs=166 bad_dec=9 axioms=OK
  SUITE3_RIGIDIFY=PASS checked=12 neg_stab=OK
  SUITE4_CANON_SCOPES=PASS words=7 neg_pos=OK nonrigid_ambig=OK
  SUITE5_ATOMS_AND_STRIP=PASS atoms=4 sigma=8 lem4_sigs=309
  SUITE6_EXTRACT_AND_LEMMA1=PASS checked=12
  ALL_CHECKS_PASSED
  ```
- SHA-256 (`ba6b86b03d2ebf5c3204747a29dae7a65cedb17622286174832297e41a029500`, prefix `ba6b86b0`), AST node count (`12009`), and line count (`1440`) match [TARGET.md](TARGET.md#L39) and [PROOF.md](PROOF.md#L10) verbatim.
- Full inspection of all `1440` lines of [verify.py](verify.py): stdlib-only imports (`ast`, `signal`), runtime self-AST audit, `signal.alarm(30)`, zero `float`/`complex`/`/`/`**`/`pow`, zero CLI flags, zero tautological assertions or hardcoded answers; includes genuine negative controls (`C_3` odd transposition, 9 malformed decoder inputs, incomplete `C_3`/`S_3` stabilizer sums, reversed `pos` tie-break, non-rigid `S_2` ambiguity) and exact $\mathrm{FinPerm}(\mathbb{B})$-orbit canonicalization (`canon_word` over all $\prod H_i$ representatives). **0 blockers in [verify.py](verify.py).**
- Lint of [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md): zero absolute host paths, zero internal pipeline leaks, balanced `$` (`2626` / `38`) and `$$` (`28` / `0`), relative links only.

---

## 5. Blockers (Must Fix Before `PASS`)

### Blocker 1 — False "canonicalization never increases $\nu$-height" claim breaks Theorem 2's induction ([PROOF.md](PROOF.md#L181-L185))
- **Location:** [PROOF.md](PROOF.md#L181-L185) (Theorem 2 proof).
- **Issue:** Theorem 2 inducts on $K := \max(|e_1|_\nu, |e_2|_\nu)$ and immediately calls Lemma 5A on $e_1, e_2$, claiming *"note canonicalization never increases $\nu$-height, since it only distributes, moves, deletes, renames, and expands stars of $\nu$-free/lower-height terms"*. This claim is **false**. Explicit counterexample:
  $$e \;=\; \nu x.\,\Bigl(\bigl(\nu y.\,(l_2(y)\cdot l_3(x,y))\bigr)\cdot\bigl(\nu z.\,(l_3(x,z)\cdot l_2(z))\bigr)\Bigr)$$
  has $\nu$-height $|e|_\nu = 2$, while its unique canonically scoped equivalent
  $$\mathrm{canon}(e) \;=\; \nu a_0.\,\Bigl(l_2(a_0)\cdot\nu a_1.\,\bigl(l_3(a_1,a_0)\cdot\nu a_2.\,(l_3(a_1,a_2)\cdot l_2(a_2))\bigr)\Bigr)$$
  has $\nu$-height $|\mathrm{canon}(e)|_\nu = \mathbf{3} > 2$ (verified directly against `eval_al`, `canon_scopes`, and `build_canon_expr` in [verify.py](verify.py); the same phenomenon occurs even in atomic NKA via $\nu x.((\nu y.\,yxy)\cdot(\nu z.\,zxz))$). Calling Lemma 5A inside an induction on $\max(|e_1|_\nu, |e_2|_\nu)$ therefore breaks termination/well-foundedness of the induction.
- **Minimal fix:** Decouple canonicalization from the induction on $\nu$-height (mirroring KMS14 §4.3 + Proposition 4.3, pp. 19–22):
  1. **Stage 1 (once, before the induction):** Apply Lemma 5A once to $e_1, e_2$ (with $F_0 = \mathrm{FV}(e_1) \cup \mathrm{FV}(e_2)$ and stack variables $a_0, a_1, \dots \in \mathbb{A} \setminus F_0$) to obtain finite nonempty sums $\tilde{e}_1, \tilde{e}_2$ of canonically scoped $\nu^\star$-strings. Define the rigid $\nu$-string interpretation $I_{\mathrm{rig}} : \mathcal{E}^+\langle\mathcal{O}_{\mathrm{rig}}\rangle \cap \mathcal{U} \cap \mathcal{C} \to \wp(\mathcal{O}_{\mathrm{rig}}^\nu)$ identically to KMS14 §3.2 (p. 6). By Claim 5B (`canon_scopes`), every word $w \in \mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\tilde{e}_i)$ uniquely reconstructs the rigid $\nu$-string $\xi \in I_{\mathrm{rig}}(\tilde{e}_i)$ generating it (its intervals $[\mathrm{first}, \mathrm{close}]$, opening order $\prec$, and stack variables $a_{\mathrm{depth}-1}$), so $\mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\tilde{e}_1) = \mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\tilde{e}_2) \implies I_{\mathrm{rig}}(\tilde{e}_1) = I_{\mathrm{rig}}(\tilde{e}_2)$.
  2. **Stage 2 (induction on $K = \max(|h_1|_\nu, |h_2|_\nu)$, without re-calling Lemma 5A):** Prove simultaneously over all finite-orbit rigid $\mathcal{O}_{\mathrm{rig}}$ and all stack-numbered $h_1, h_2 \in \mathcal{E}^+\langle\mathcal{O}_{\mathrm{rig}}\rangle \cap \mathcal{U} \cap \mathcal{C}$ (every $\nu$-binder at nesting depth $d+1$ binds $a_d$, with $\mathrm{FV}(h_i) \subseteq F_0$) that
     $$I_{\mathrm{rig}}(h_1) = I_{\mathrm{rig}}(h_2) \implies \mathrm{NKAnmpu}[\mathcal{O}_{\mathrm{rig}}] \vdash h_1 = h_2.$$
     - *Base case $K = 0$:* classical KA completeness + `extract`.
     - *Inductive step $K = k + 1$:* enumerate all depth-$(k+1)$ subexpressions $\nu a_k.f_1, \dots, \nu a_k.f_m$, form the support-refined Boolean atoms $G_1, \dots, G_N$ of $\{I(f_1), \dots, I(f_m)\} \cup \{L_S : S \subseteq F\}$ (with $g_j \in \mathcal{E}^+\langle\Gamma_{S_j}\rangle$, $\mathrm{FV}(g_j) = S_j$), rewrite $\nu a_k.f_i = \sum_{j \in J_i} \nu a_k.g_j$, introduce fresh rigid orbits $\widetilde{\mathcal{Y}}_j$ of arity $d_j = |S_j \setminus \{a_k\}|$, and replace every depth-$(k+1)$ $\nu a_k.g_j$ by $y_j(s_{j,1}, \dots, s_{j,d_j})$ to obtain $h'_1, h'_2$. Then $\max(|h'_1|_\nu, |h'_2|_\nu) \le k$ **strictly** decreases, stack numbering at depth $\le k$ is preserved identically, and syntactic stripping of depth-$(k+1)$ subterms $\nu a_k.u \mapsto y_j(\bar{s}_j)$ ($u \in G_j$) gives $I_{\mathrm{rig}}(h'_1) = I_{\mathrm{rig}}(h'_2)$ directly (KMS14 Claim 4.4(ii), p. 22) with no re-canonicalization. Apply the IH to get $\mathrm{NKAnmpu}[\mathcal{O}'_{\mathrm{rig}}] \vdash h'_1 = h'_2$, then apply $\sigma$ (handling both $a_k \in S_j$ via $\nu c.(\pi \mathbin{\&} g_j)$ and, if $a_k \notin S_j$ is not excluded by an invariant, $\sigma(y_j(\bar{z})) := \pi \mathbin{\&} g_j$ with `(6e)` recovering $g_j = \nu a_k.g_j$) to obtain $\mathrm{NKAnmpu}[\mathcal{O}_{\mathrm{rig}}] \vdash h_1 = h_2$.

### Blocker 2 — Lemma 5's "fully exposed" invariant is not preserved by Claim 5A, and Claim 5B's `L170` step omits the exposure hypothesis ([PROOF.md](PROOF.md#L134), [PROOF.md](PROOF.md#L149), [PROOF.md](PROOF.md#L170))
- **Location:** [PROOF.md](PROOF.md#L134), [PROOF.md](PROOF.md#L149), and [PROOF.md](PROOF.md#L170).
- **Issues:**
  1. [PROOF.md](PROOF.md#L134) defines *canonically scoped* as a property of a *"fully exposed $\nu^\star$-string $t$"* (Lemma 4, `L111–L112`), but Claim 5A does **not** preserve full exposure for outer variables inside inner scopes. Explicit counterexample: from $e = \nu z.\,\nu x.\bigl(l_0(z)\cdot(l_0(z)+l_1(x))^\star\cdot l_0(z)\bigr)$, Lemma 4 produces the summand $t_0 = \nu z.\,\nu x.\bigl(l_0(z)l_0(z)^\star l_1(x)(l_0(z)+l_1(x))^\star l_1(x)l_0(z)^\star l_0(z)\bigr)$, and Claim 5A rewrites $t_0$ to
     $$t = \nu z.\,\Bigl(l_0(z)l_0(z)^\star \cdot \nu x.\bigl(l_1(x)(l_0(z)+l_1(x))^\star l_1(x)\bigr) \cdot l_0(z)^\star l_0(z)\Bigr).$$
     Here the body $t' = l_1(x)(l_0(z)+l_1(x))^\star l_1(x)$ of $\nu x$ has $z \in \mathrm{FV}(t')$ occurring *only* inside $(l_0(z)+l_1(x))^\star$, violating Lemma 4(i)–(ii).
  2. [PROOF.md](PROOF.md#L149) asserts in parentheses *"by full exposure no free occurrence of $x$ lies inside any starred factor $f$"*, which is false for interior starred factors (e.g., $(l_0(z)+l_1(x))^\star$ inside $\nu x$ above contains $x$ free).
  3. [PROOF.md](PROOF.md#L170) (Proof of Claim 5B) deduces that $a_d$ occurs in $\gamma$'s subword solely from $a_d \in \mathrm{FV}(\nu a_{d+1}.t'')$. Without invoking exposure of $a_d$ in $t'$, this implication is false (e.g., $t_{\text{bad}} = \nu a_0.(l_0(a_0)\cdot\nu a_1.(l_1(a_1)(l_2(a_0))^\star l_3(a_1)))$ has $a_0 \in \mathrm{FV}(\nu a_1.\cdots)$, yet its $0$-iteration word $l_0(\alpha)l_1(\beta)l_3(\beta)$ has $\mathrm{close}(\alpha) = 0 < 2 = q(\alpha)$).
- **Minimal fix:**
  1. Define **bound-variable exposure** (matching KMS14 §4.1, p. 15): a $\nu^\star$-string $t$ is *bound-variable exposed* if for every $\nu v.t'$ inside $t$, the leftmost and rightmost free occurrences of $v$ in $t'$ lie outside every starred subexpression of $t'$ (possibly inside nested $\nu$-subexpressions of $t'$), and inductively every summand inside every starred subexpression of $t$ is bound-variable exposed. Note that every fully exposed $\nu^\star$-string (Lemma 4) is bound-variable exposed, and explicitly note in Claim 5A that every delimiter move under the Barendregt convention preserves bound-variable exposure (since no delimiter crosses a star boundary, no letter moves, and no occurrence of $v$ leaves $\nu v$'s scope).
  2. Replace *"fully exposed"* with *"bound-variable exposed"* in Lemma 5 (`L134`, `L137`, `L147`, `L168`).
  3. Fix [PROOF.md](PROOF.md#L149) to state that if the *rightmost* top-level factor $f$ immediately left of $)_x$ is a starred expression, then $x \notin \mathrm{FV}(f)$ holds automatically by bound-variable exposure (since the rightmost free occurrence of $x$ in $\nu x$'s scope cannot lie inside a starred expression), so $)_x$ never stops at a starred factor.
  4. Close [PROOF.md](PROOF.md#L170): because $t$ is bound-variable exposed and $\nu a_{d+1}.t''$ is the *last* top-level factor of $t'$ containing $a_d$ free, the rightmost free occurrence of $a_d$ in $t'$ lies inside $t''$ outside every starred subexpression; since $t''$ is a $\nu^\star$-string (containing no $+$ outside starred subexpressions), that occurrence of $a_d$ is instantiated in *every* word generated by $\nu a_{d+1}.t''$, forcing $\beta$ to occur in $\gamma$'s subword at some index $\ge \mathrm{first}(w, \gamma)$, whence $\mathrm{first}(w, \gamma) \le \mathrm{last}(w, \beta) \le \mathrm{close}(w, \beta)$.

---

## 6. Non-Blocking Nits

1. **Free-occurrence phrasing in Lemma 4(i) ([PROOF.md](PROOF.md#L111)):** Change *"leftmost and rightmost occurrences of $a$ in $t$"* to *"leftmost and rightmost **free** occurrences of $a$ in $t$"* (handling shadowed bindings such as $(\nu a.l(a))^\star \cdot l(a)$).
2. **Unequal types in `NKAmt`/`NKAnmt` reduction ([PROOF.md](PROOF.md#L48)):** Explicitly note checking whether $e$ and $f$ share the same type $A$ first (mapping unequal types $e : A, f : B$ with $A \neq B$ to a fixed unequal pair, as in Brunet–Pous §3.2.2, p. 22:11, even when both extract to $\bot_A, \bot_B$).
3. **Positive orbit index for countably orbit-infinite $\mathcal{L}$ ([PROOF.md](PROOF.md#L221)):** Specify $i \in \mathbb{N}_{\ge 1}$ (matching $1 \le i \le m$ in the proof of Theorem 3, since Brunet–Pous p. 22:2 does not explicitly exclude $0 \in \mathbb{N}$).
4. **Active-cursor order in Claim 5A left-delimiter pass ([PROOF.md](PROOF.md#L144-L146)):** State explicitly that the pass moves the rightmost non-matching delimiter past the next factor $f$ (or keeps the active cursor on one $(_x$ until it passes $f$ or hits $x$, as in KMS14 §4.2, pp. 17–18), making termination of adjacent $(_x (_y$ swaps manifest when neither $x$ nor $y$ occurs in $f$.
5. **Optional [verify.py](verify.py) check after revising Theorem 2:** Adding a check for the $\nu$-height-increasing canonicalization witness $e = \nu x.((\nu y.(l_2(y)l_3(x,y)))\cdot(\nu z.(l_3(x,z)l_2(z))))$ and for syntactic $\nu$-string stripping $\mathrm{syn\_strip}_k(I_{\mathrm{rig}}(h)) = I_{\mathrm{rig}}(h')$ (updating SHA/AST/lines in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) if edited) would directly cover the revised Theorem 2 proof.

---

## 7. Pass-2 Re-Audit Addendum — **`PASS`** (`0` blockers, `1` optional nit)

Full blind line-by-line re-audit of the revised [PROOF.md](PROOF.md) (`275` lines), [TARGET.md](TARGET.md) (`45` lines), and [verify.py](verify.py) (`1440` lines) confirms that **both Pass-1 mathematical blockers (B1–B2) and all four textual nits (N1–N4) are completely and rigorously resolved**, with zero regressions:

1. **Pass-1 Blocker 1 resolved ([PROOF.md](PROOF.md#L159), [PROOF.md](PROOF.md#L177-L218)):**
   - The false *"canonicalization never increases $\nu$-height"* claim has been removed, and the remark at [PROOF.md](PROOF.md#L159) explicitly notes the Pass-1 counterexample $\nu x.((\nu y.\,l_2(y)l_3(x,y))\cdot(\nu z.\,l_3(x,z)l_2(z)))$ increasing $\nu$-height from $2$ to $3$.
   - Theorem 2 is cleanly split into two stages matching KMS14 §4.3 and Proposition 4.3 / Claim 4.4(ii) (pp. 19–22):
     - **Stage 1 ([PROOF.md](PROOF.md#L185-L187), one-shot canonicalization before induction):** Applies Claim 5A once to $e_1, e_2$ to obtain $\tilde{e}_1, \tilde{e}_2$, and uses Claim 5B (`canon_scopes`) to uniquely reconstruct the syntactic rigid $\nu$-string $\xi \in I_{\mathrm{rig}}(\tilde{e}_i)$ from any word $w \in \mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\tilde{e}_i)$ (verifying bijective correspondence with $B(w)$ via Condition (2), LIFO closing order for shared right endpoints, and non-shadowing from stack numbering), yielding $\mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\tilde{e}_1) = \mathrm{AL}_{\mathcal{O}_{\mathrm{rig}}}(\tilde{e}_2) \implies I_{\mathrm{rig}}(\tilde{e}_1) = I_{\mathrm{rig}}(\tilde{e}_2)$.
     - **Stage 2 ([PROOF.md](PROOF.md#L189-L215), induction on $K = \max(|h_1|_\nu, |h_2|_\nu)$ without re-canonicalization):** Inducts simultaneously over all finite-orbit rigid $\mathcal{O}'$ and stack-numbered $h_1, h_2$ ($\mathrm{FV}(h_i) \subseteq F_0$, depth-$(d+1)$ binders bind $a_d$). Verified every detail: base case $K = 0$ (classical KA + `extract`); inductive step $K = k + 1$ with support-refined Boolean atoms $G_j \subseteq L_{S_j}$ (including the $G_j = \{\varepsilon\}$ edge case at `L198`); strict $\nu$-height drop $\max(|h'_1|_\nu, |h'_2|_\nu) \le k$ and preservation of stack numbering; syntactic stripping $\mathrm{syn\_strip}_k(I_{\mathrm{rig}}(\hat{h}_i)) = I_{\mathrm{rig}}(h'_i)$; and the substitution $\sigma$ handling **both** $a_k \in S_j$ ($\nu c.(\pi \mathbin{\&} g_j)$ + `(6a)`) and $a_k \notin S_j$ ($\pi \mathbin{\&} g_j$ + `(6e)`), verifying well-definedness, freshness, equivariance, derivation preservation, and recovery in both cases.
   - Explicitly traced the Pass-1 height-$2 \to 3$ counterexample through Stage 1 + Stage 2: canonicalized once to height $3$, then stripped strictly $3 \to 2 \to 1 \to 0$ with zero height re-expansion. **100% airtight.**

2. **Pass-1 Blocker 2 resolved ([PROOF.md](PROOF.md#L133-L175)):**
   - **Bound-variable exposure** (matching KMS14 §4.1, p. 15) is cleanly defined at [PROOF.md](PROOF.md#L133-L138) as the invariant of Lemma 5 (noting immediate implication from Lemma 4's full exposure), replacing the over-strong *"fully exposed"* condition across Lemma 5 (`L140`, `L143`, `L151`, `L171`).
   - **Claim 5A Phases 1–4 ([PROOF.md](PROOF.md#L148-L157)):** Verified bottom-up active-cursor Phase 1 (including multi-nested `(_y (_z` runs before a common first letter $l_0$ and leading starred factors), Phase 2 tie-breaking sort, Phase 3 right-delimiter pass with the corrected rightmost-star observation (`L156`: *"whenever the rightmost top-level factor $f$ immediately left of $)_x$ is a starred expression, $x \notin \mathrm{FV}(f)$ holds automatically by bound-variable exposure"*), Phase 4 inner stars + stack renaming, and preservation of bound-variable exposure across all four phases. **100% airtight.**
   - **Claim 5B `L173`:** Explicitly closes the gap for the last nested $\nu$-factor $\nu a_{d+1}.t''$ using bound-variable exposure (placing the rightmost free occurrence of $a_d$ inside $t''$ outside all starred subexpressions), absence of $+$ outside stars in $\nu^\star$-strings, and non-shadowing of $a_d$ inside depth-$(d+2)$ scopes, rigorously forcing $\beta$ to occur in $\gamma$'s subword and hence $\mathrm{first}(w, \gamma) \le \mathrm{last}(w, \beta) \le \mathrm{close}(w, \beta)$. **100% airtight.**

3. **Pass-1 Nits N1–N4 resolved & hygiene verified:**
   - **N1** (`L111`): *"leftmost and rightmost **free** occurrences of $a$ in $t$"* — resolved.
   - **N2** (`L48`): unequal-type check $A = B$ in `NKAmt`/`NKAnmt` reduction — resolved.
   - **N3** (`L224`): positive orbit index $i \in \mathbb{N}_{\ge 1}$ — resolved.
   - **N4** (`L149–154`): Phase 1 bottom-up active-cursor termination order — resolved.
   - **Hygiene & verifier consistency:** [verify.py](verify.py) is unchanged (SHA-256 `ba6b86b03d2ebf5c3204747a29dae7a65cedb17622286174832297e41a029500`, `12009` AST nodes, `1440` lines; re-executed under `.venv/bin/python -u -B -W error`, `RC=0`, `ALL_CHECKS_PASSED`, zero `__pycache__`), matching [TARGET.md](TARGET.md#L39) and [PROOF.md](PROOF.md#L10). Both [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md) have zero absolute host paths, zero internal pipeline leaks, and balanced `$` (`2804` / `38`, even) and `$$` (`28` / `0`, even).

- **Final Pass-2 Verdict:** **`PASS`** (`0` blockers, `1` optional non-blocking nit — Pass-1 Nit 5).
