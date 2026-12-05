# Independent Blind Audit Report: `chen-0506059-er-qcsp-conp`

- **Auditor:** `audit-10` (strictly blind Pro adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary LaTeX sources `arXiv:cs/0506059v1` and `arXiv:1704.01914`).
- **Date (UTC):** `2026-12-05`
- **Verdict:** **`PASS`** (0 blocking defects; 6 minor non-blocking expository/citation/docstring notes below).

---

## 1. Primary-Source Verification

### 1.1 Hubie Chen (`arXiv:cs/0506059v1`, `paper.tex`)
- **Conjecture (§8.2, `paper.tex` L2464–2468):** Verbatim quote in `PROOF.md` L17–18 and `TARGET.md` L13 matches `paper.tex` word-for-word.
- **Model & definitions (`paper.tex` L501–695):** Extended constraints $(y_1 = d_1) \wedge \dots \wedge (y_m = d_m) \Rightarrow R(x_1, \dots, x_k)$ ($m \ge 0$), $\mathrm{QCSP}^\exists(\Gamma)$, $\mathrm{QCSP}^\exists_t(\Gamma)$ ($\le t$ non-empty blocks), and the convention "$\mathrm{QCSP}^\exists_t(\Gamma) \in \mathsf{coNP}$ for all $t \ge 2$" (`paper.tex` L1862–1864) match `PROOF.md` §1.
- **Theorem 3.7 (`thm:hom-equivalent`, `paper.tex` L1189–1240):** Confirmed verbatim. For homomorphically equivalent relational structures over a finite vocabulary, $\mathrm{QCSP}^\exists(\mathbf{B})$ and $\mathrm{QCSP}^\exists(\mathbf{B}')$ uniformly (block-count non-increasingly, poly-time) reduce to each other; when the core domain has size $1$, $\mathrm{QCSP}^\exists(\Gamma) \in \mathsf{P}$ (`paper.tex` L1198–1211).

### 1.2 Dmitriy Zhuk (`arXiv:1704.01914`, JACM 2020 LaTeX source)
All definitions and theorems invoked in `PROOF.md` §2 were verified line-by-line against the primary source (`AWF_COMP.tex` includes `preamble.tex`, `definitions_short.tex`, `algorithm_pc.tex`, `proof_ismvl.tex`, `Definitions.tex`, `AbsCenterPCLinearProperty.tex`, `auxstatements.tex`, `Finiteness2.tex`, `Main.tex`):
- **Special idempotent WNU:** `definitions_short.tex` L10–13 matches `PROOF.md` L40. (For any finite idempotent WNU of arity $k \ge 2$, iterating $w^{(r)}$ to an idempotent power $r \ge 2$ of $g(x, y) = w(x, \dots, x, y)$ yields a special idempotent WNU of arity $m = k^r \ge 4 \ge 3$.)
- **Instance properties:** `1-consistent` (`definitions_short.tex` L159), `path` & `connects` (L145–152), `cycle-consistent` (L160–164), `linked` (L172–174), `fragmented` (L181–187), and `irreducible` (L190–202) all match `PROOF.md` L45–50 verbatim.
- **Fact Z1 (`Theorem NextReduction`, `proof_ismvl.tex` L9–20):** Matches `PROOF.md` L53–57 verbatim.
- **Fact Z2 (`Theorem AbsorptionCenterStep`, `proof_ismvl.tex` L329–334 / `Main.tex` L1027–1032):** Matches `PROOF.md` L58 verbatim.
- **Fact Z3 (`Theorem PCStepThm`, `proof_ismvl.tex` L344–353 / `Main.tex` L1034–1043):** Matches `PROOF.md` L59 verbatim. Confirmed that when no $D_j$ has a nontrivial binary absorbing subuniverse or nontrivial center, any proper congruence $\sigma$ on $D_i$ with $(D_i; w)/\sigma$ PC automatically avoids binary absorption/center on the quotient (`proof_ismvl.tex` L60–67; `Main.tex` L199–201).
- **Arbitrary constraint arity & subinstance restriction:** Confirmed in `Definitions.tex` L12–20, Remark 1 (`definitions_short.tex` L236–243), Remark 2 (L258–262), and `Main.tex` L1027–1054. For any fixed finite CSP instance $\Theta_{Y_{\mathrm{sub}}}$ on $n$ variables over $(D; w)$, all relations of arity $\le n$ preserved by $w$ form a finite constraint language $\Gamma_{\le n}$, and `AbsorptionCenterStep`/`PCStepThm` require neither bounded arity independent of $n$ nor `CheckWeakerInstance` (which is only needed for `LinearStep`, not used in `PROOF.md`).

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Theorem A (`PROOF.md` §3, L66–131)
- **Well-definedness & Base Case (L68, L80):** $H(d, \Sigma, n) \in \{1, \dots, d^n\}$ is well-defined and monotone non-decreasing in $\Sigma$ (using $\sum_i |D_i| \le \Sigma$). When $d = 1$ or $\Sigma = n$, $\prod_i D_i$ is a singleton, giving $H_1(n) = H(d, n, n) = 1 = C_1 n^1$. Early exit if some $S_{y_0} = \emptyset$ (L84) gives $|Y_0| = 1$.
- **Lemma 1 (Affine Coset Lemma, L72–76):** Checked in full (including $k = 0$, non-distinct primes $p_j$, and $m \ge 3$ so $m - 2 \ge 1$). With $p_j \mid (m - 1)$, $m \mathbf{a}_0 = \mathbf{a}_0$ in $L$, so $W = U - \mathbf{a}_0$ is non-empty and additively closed in finite $L$, hence a subgroup; Lagrange's theorem bounds any strictly descending chain of non-empty cosets by $\Omega(|L|) = k$. **Sound.**
- **Case 1a (L87) & Case 1b (L88–89):**
  - Case 1a shrinks $D_i \leftarrow \mathrm{pr}_i(S_{y_1}) \subsetneq D_i$ (a non-empty proper subuniverse), costing $1 + H(d, \Sigma - 1, n)$.
  - Case 1b takes a shortest closed path $x_i = z_0 - S_{y_1} - \dots - S_{y_\ell} - z_\ell = x_i$ failing to connect $a$ to $a$. Because $a \in R_0 \setminus R_\ell$, $(z_0, R_0) \ne (z_\ell, R_\ell)$, and excising any repeated state $(z_r, R_r) = (z_s, R_s)$ ($0 \le r < s \le \ell$, $(r,s) \ne (0,\ell)$) yields a strictly shorter failing closed path (both boundary cases $r = 0, s < \ell$ and $r > 0, s = \ell$ hold). Thus $\ell + 1 \le n(2^d - 1)$, so $|Y_{\mathrm{cyc}}| \le \ell < n(2^d - 1)$. Induction on $r$ proves $a \notin D'_i = \mathrm{pr}_i(\bigcap_{y \in Y_{\mathrm{cyc}}} S_y)$, yielding either empty intersection or a valid $\Sigma$-decrease. **Sound.**
- **Case 2 (L91–99):**
  - Restricting $\mathbf{X}'$ to variables appearing in at least one constraint of $\mathbf{C}'$ preserves non-fragmented, non-linked, and non-subdirect, and forces $|\mathbf{X}'| \ge 2$ (for $|\mathbf{X}'| = 1$, 1-consistency forces $\mathrm{Sol}(\Theta') = D_x$ subdirect).
  - Because $\Theta$ is cycle-consistent and every $C' \in \mathbf{C}'$ is a projection of a constraint of $\Theta$, $\Theta'$ is cycle-consistent; hence $\sim_x = \mathrm{LinkedCon}(\Theta', x)$ is a congruence of $(D_x; w)$ (see Non-Blocking Note 1 below).
  - Non-fragmented + non-linked + induced bijections $D_u/\sim_u \xrightarrow{\sim} D_v/\sim_v$ force every $x \in \mathbf{X}'$ to satisfy $|D_x/\sim_x| \ge 2$, hence every $\sim_x$-class has size $\le d - 1$.
  - Spanning-tree constraints $Y_{\mathrm{tree}}$ ($|Y_{\mathrm{tree}}| \le n - 1$) force any $\mathbf{t} \in \bigcap_{y \in Y_1} S_y$ with $t_i = a$ to satisfy $\mathbf{t}|_{\mathbf{X}'} \in \prod_{x \in \mathbf{X}'} E'_x$, while $Y_{\mathrm{block}}$ ($|Y_{\mathrm{block}}| \le H_{d-1}(|\mathbf{X}'|) \le H_{d-1}(n)$) forces $\mathbf{t}|_{\mathbf{X}'} \in \bigcap_{q=1}^r \widetilde{C}'_q = \emptyset$, contradiction. Thus $a \notin D'_i$, giving $|Y_0| \le (n - 1) + H_{d-1}(n) + H(d, \Sigma - 1, n)$. **Sound.**
- **Case 3 (L101–112):**
  - Exhaustively splits into (3a) some $D_i$ has nontrivial binary absorption or center, and (3b) no $D_j$ has nontrivial binary absorption or center, and some $D_i$ has a proper PC congruence $\sigma$ (whose class $B \subsetneq D_i$ is a non-empty proper subuniverse by idempotence).
  - Shrinking $D_i \leftarrow B$ and applying the inner IH yields $Y_{\mathrm{sub}} \ne \emptyset$ ($|Y_{\mathrm{sub}}| \le H(d, \Sigma - 1, n)$) such that $\Theta_{Y_{\mathrm{sub}}}$ has no solution on $\mathbf{D}$ with $x_i \in B$.
  - Crucially, passing from $\Theta$ to the subinstance $\Theta_{Y_{\mathrm{sub}}}$ on the same domains $\mathbf{D}$ preserves 1-consistency, cycle-consistency, irreducibility (hereditary by definition and Zhuk Remark 1 / `ExpandedConsistencyLemma`), and the domain-only hypothesis of (3b). Applying Fact Z2 or Fact Z3 to $\Theta_{Y_{\mathrm{sub}}}$ proves $\bigcap_{y \in Y_{\mathrm{sub}}} S_y = \emptyset$ directly at zero additional constraint cost. **Sound.**
- **Case 4 (L114–125):**
  - By exhaustiveness with Case 3 and Fact Z1, every $i$ with $|D_i| \ge 2$ admits a proper congruence $\sigma_i$ with $(D_i; w)/\sigma_i \cong (\mathbb{Z}_{p_i}; x_1 + \dots + x_m)$, and idempotence forces $m \equiv 1 \pmod{p_i}$.
  - Every $\sigma_i$-class has size $\le \max(1, |D_i| - 1) \le d - 1$ (since $d \ge 2$).
  - For each $Y \subseteq \mathcal{Y}$, $\mathrm{Sol}_L(Y) = \pi_\sigma(\bigcap_{y \in Y} S_y)$ is closed under the $m$-ary sum in $L \cong \prod_{i:|D_i|\ge 2} \mathbb{Z}_{p_i}$ ($k \le n$ factors). Each loop step adds $Y_{\mathbf{a}}$ of size $\le H_{d-1}(n)$ eliminating $\mathbf{a} \in U_r$, strictly shrinking $U_r$. By Lemma 1, the non-empty chain $U_0 \supsetneq \dots \supsetneq U_{\ell-1}$ has $\ell - 1 \le k \le n$, so $\ell \le n + 1$ and $|Y^{(\ell)}| \le (n + 1) H_{d-1}(n)$. **Sound.**
- **Closing the Recurrence (L127–131):**
  - Verified algebraically: additive step in Cases 1–3 is $\le n(2^d - 1) + H_{d-1}(n)$; terminating cost (Early exit, $\Sigma = n$, Case 4) is $\le (n + 1) H_{d-1}(n)$ (since $H_{d-1}(n) \ge 1$). At most $n(d - 1)$ decreases of $\Sigma$ yield
    $$H_d(n) \le n^2(d - 1)(2^d - 1) + (nd + 1) H_{d-1}(n) \le n^2 d \cdot 2^d + (nd + 1) C_{d-1} n^{d-1} \le C_d n^d$$
    using $n^2 \le n^d$ ($d \ge 2, n \ge 1$) and $nd + 1 \le (d + 1) n$. **Sound.**

### 2.2 Theorem B (`PROOF.md` §4, L135–181)
- **Lemma 2 (L142–146):** Applying $w \in \mathrm{Pol}(\Gamma)$ pointwise to $m$ winning Skolem strategies for $\Phi_{\mathbf{x}_1^{(q)}, \mathbf{y}_1}$ works because every extended constraint guard depends solely on universal variables $(\mathbf{y}_1, \dots, \mathbf{y}_{s-1})$, hence activates identically across all $q = 1, \dots, m$ and for $\sigma^*$. Handles repeated variables, cross-block variables, empty guards, and empty strategies cleanly. **Sound.**
- **Lemma 3 (L148–154):** Sharing $Y_2, \dots, Y_{s-1}$ across disjoint copies $X_2^{(j)}, \dots, X_s^{(j)}$ is logically exact because Skolem functions for $X_r^{(j)}$ depend on the exact same universal prefix $Y_2, \dots, Y_{r-1}$ in both $\Phi^{(1)}$ and $\Phi_{\mathbf{x}_1, \mathbf{y}_1^{(j)}}$, and the existential copies are pairwise disjoint. **Sound.**
- **Theorem B(1) (L156–174):**
  - Core reduction via Chen Theorem 3.7 handles $|D'| = 1$ ($\in \mathsf{P} \subseteq \mathsf{coNP}$) and $|D'| \ge 2$ (block-preserving poly-time reduction to $\mathrm{QCSP}^\exists_t(\Gamma')$).
  - Padding $X_1$ and/or $X_s$ with $\emptyset$ gives $s \le \lceil t/2 \rceil + 1$ (exact for all $t \ge 1$, including $s = 1$).
  - Certificate size and verifier runtime are polynomial for fixed $t, \Gamma'$: $N_{s-1} \le (C_{d_0} N_0)^{(d_0 + 1)^{s-1}}$ holds (see Non-Blocking Note 3 below), guards only shrink, and the final $\Phi^{(s-1)}$ is decided in deterministic poly-time by Bulatov (2017) / Zhuk (2017/2020) (with empty-relation constraints handled directly).
  - Soundness and completeness follow directly by induction on rounds $r = 1, \dots, s - 1$ using Theorem A, Lemma 2, and Lemma 3. **Sound.**
- **Theorem B(2) (L176–180):**
  - If $\mathsf{P} = \mathsf{NP}$, $\mathsf{PH} = \mathsf{P} = \mathsf{coNP}$, so $\mathrm{QCSP}^\exists_t(\Gamma) \in \mathsf{coNP}$.
  - If $\mathsf{P} \ne \mathsf{NP}$, $\mathrm{CSP}(\Gamma) \in \mathsf{P} \implies \mathrm{CSP}(\Gamma') \in \mathsf{P} \implies \Gamma'$ admits an idempotent WNU polymorphism (Bulatov 2017; Zhuk 2017/2020; Maróti–McKenzie 2008), so Theorem B(1) applies. **Sound.**

---

## 3. Independent Mechanical & Adversarial Verification

1. **Original verifier execution:**
   - Command: `.venv/bin/python -u targets/chen-0506059-er-qcsp-conp/verify.py`
   - Result: Exit code `0`, output:
     ```
     1. Recurrence H_d(n) <= C_d*n^d & Step 4 Affine Coset Lemma: PASS
     2. Exhaustive 378 3-WNU Helly scan (max=6 < 9) & special WNU algebras (T_3, wnu3_hyb, A_4): PASS
     3. Constructive Theorem A Helly witness extraction (A_4 Step 4 + T_3 Step 1b): PASS
     4. Exact multi-block QCSP^exists_5 verification (Lemma 1, Lemma 2, coNP soundness & completeness): PASS
     PASS
     ```
2. **AST exact-arithmetic check on `verify.py`:**
   - Float literals (`ast.Constant` with `isinstance(v, float)`): `0`
   - `float()` calls: `0`
   - True division operators (`ast.Div`): `0`
   - Confirmed `verify.py`'s bitmask Helly characterization (`L284–296`, testing $\bigcap_{t \in T} \mathrm{cl}(T \setminus \{t\}) = \emptyset$) and Burnside count ($378$ $S_3$-classes of symmetric 3-WNU operations on $\{0, 1, 2\}$) are mathematically exact.
3. **Independent adversarial stress tests (executed in scratch):**
   - **Lemma 1 on mixed primes:** Exhaustively checked all 66 two-element seeds in $\mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_2$ under $m = 7$-ary sum ($7 \equiv 1 \pmod 2, \pmod 3$): every closure is a subgroup coset (`PASS`).
   - **Theorem A Case 2 exact spanning-tree construction:** Constructed a 4-variable cycle-consistent, non-irreducible, non-fragmented, non-linked instance over $(\mathbb{Z}_2^2; x \oplus y \oplus z)$ and verified that $Y_{\mathrm{tree}} \cup Y_{\mathrm{block}}$ strictly eliminates $a = 0$ from $D_0$ (`PASS`).
   - **Theorem A Case 3 (binary absorption onto non-singleton $\mathbb{Z}_2$-affine subuniverse):** Constructed a 3-element special 3-WNU algebra `w_abs01` with binary absorbing $\{0, 1\}$ and a 4-variable, 5-constraint cycle-consistent, linked, irreducible unsatisfiable instance; verified shrinking $D_0 \to \{0, 1\}$ gives $Y_{\mathrm{sub}}$ already unsatisfiable on $\{0, 1, 2\}^4$ (`PASS`).
   - **Theorem A pure Case 1b (without prior 1a):** Verified shortest failing closed-path witness extraction on a 1-consistent `T_3` shift-cycle instance (`PASS`).

---

## 4. Non-Blocking Notes (Expository / Citations / Docstrings)

None of the following affects correctness of Theorem A, Theorem B, or the verification result:

1. **`PROOF.md` L95 (Case 2 congruence justification):** States *"Because $w$ preserves every $C' \in \mathbf{C}'$, it preserves all binary projections and path compositions, so $\sim_x$ is a congruence of $(D_x; w)$."* Strictly speaking, applying $w$ to $m$ pairs $(u_q, v_q) \in {\sim_x}$ witnessed by closed paths $P_1, \dots, P_m$ requires combining them into a single closed path $P = P_1 \cdots P_m$ using cycle-consistency of $\Theta'$ (inherited from $\Theta$, i.e., Zhuk's `Lemma LinkedConIsCon`, `Definitions.tex` L269–285).
2. **`PROOF.md` L99 (monotonicity of $H_{d-1}$):** Uses $H_{d-1}(|\mathbf{X}'|) \le H_{d-1}(n)$ without explicitly noting that $H_{d-1}(n') \le H_{d-1}(n)$ follows by padding with $n - n'$ singleton subuniverses (by idempotence of $w$), or alternatively bounding directly via $H_{d-1}(|\mathbf{X}'|) \le C_{d-1} |\mathbf{X}'|^{d-1} \le C_{d-1} n^{d-1}$.
3. **`PROOF.md` L169 (induction invariant for size blowup):** The stated bound $N_{s-1} \le (C_{d_0} N_0)^{(d_0 + 1)^{s-1}}$ is completely true for $a = d_0 + 1 \ge 3$ (exact unrolling gives $N_r \le C_{d_0}^{(a^r - 1)/(a - 1)} N_0^{a^r} \le (C_{d_0} N_0)^{a^r}$), though a naive induction using $(C_{d_0} N_0)^{a^{r-1}}$ directly picks up an extra factor of $C_{d_0}$ unless the sharper invariant $C_{d_0}^{(a^r - 1)/(a - 1)} N_0^{a^r}$ is stated.
4. **`PROOF.md` L4, L11, L177 (Chen `paper.tex` numbering slips):** Because Chen's `paper.tex` shares a single counter across `definition`/`obs`/`theorem` (`paper.tex` L75–84), lines 616–689 are **Definitions 2.7–2.9** and **Observation 2.10** (not "Definitions 2.6–2.7" and "Observation 2.8"). (Note also that under `PROOF.md` L15's extended prefix allowing ending in $\forall$, a formula belongs to $\Sigma_{t+1}^P \subseteq \mathsf{PH}$, whereas under Chen's exact prefix ending in $\exists X_s$, Observation 2.10 gives $\Sigma_t^P \cup \Pi_t^P$; both collapse to $\mathsf{P} = \mathsf{coNP}$ if $\mathsf{P} = \mathsf{NP}$.)
5. **`PROOF.md` L40 (special WNU arity $m \ge 3$):** Worth noting explicitly that if Maróti–McKenzie Lemma 4.7 yields a special 2-WNU $w_2$, then $w_4(x_1, x_2, x_3, x_4) := w_2(w_2(x_1, x_2), w_2(x_3, x_4))$ is a special idempotent 4-WNU (ensuring $m \ge 3$).
6. **`verify.py` docstrings & Test 2/Step 2 coverage (`verify.py` L10–20, L523–534, L605–607, L827, L837, L886, L904):** Comments/prints in section 4 refer to `Lemma 1`/`Lemma 2` instead of `PROOF.md`'s `Lemma 2`/`Lemma 3`; the top docstring lists `maj+abs2`, `abs01_aff`, `Step 2`, and `wnu3_hyb (n=3)` in section 3, whereas `extract_helly_witness_step1_to_4` uses a brute-force fallback in place of Step 2's spanning-tree extraction, and Test 2 (`fam_t3`) triggers Step 1a via `R_sub1`/`R_sub2` before Step 1b. All of these cases were independently confirmed in our scratch tests above.
