# Blind Adversarial Audit Report: `bergstra-ponse-0807.3648-wm-conditional-binary`

- **Auditor:** `n2-audit-13` (temporary blind Neon auditor, `gemini-4-neon-2-high`; `notes/` not consulted in R1 or R2)
- **Date (UTC):** `2026-12-29`
- **R1 Verdict:** `FAIL` (1 localized blocking verification-receipt defect B1 + 7 minor nits N1–N7; 0 proof gaps)
- **R2 Final Verdict:** **PASS** *(B1 and nits N1–N5, N7 verified closed against the full `git diff`; 0 remaining blocking defects; harmless cosmetic residuals only)*
- **Label:** `"written proof, internally audited"`
- **Blocking defects (R2):** **None**
- **Target files modified by auditor:** None (`TARGET.md`, `PROOF.md`, `verify.py` left untouched; patched by `n2-audit-9` in R2)

---

## 0. R2 Delta Verification (`2026-12-29`, re `#1680`)

### Updated Artifact SHA-256 Hashes (R2)

- `targets/bergstra-ponse-0807.3648-wm-conditional-binary/TARGET.md` (67 lines):
  `9c9fe4642f603e4f712cbe68998a8a49eb2161853a4a2e6f201644e621cff1b8`
- `targets/bergstra-ponse-0807.3648-wm-conditional-binary/PROOF.md` (283 lines):
  `712cbbd64500c3f7a23edf38de35b4b4c635888a6eb7100821c0ba97992a1ca6` (matches `TARGET.md` L33)
- `targets/bergstra-ponse-0807.3648-wm-conditional-binary/verify.py` (774 lines):
  `bf60ab298b594373f2bbcaba174fabe9d195c9e38295c89732394a8087e6c877` (matches `TARGET.md` L34)

### Blocking Defect & Nit Closure (Verified Directly Against Full `git diff`)

- **B1 (`CLOSED`):**
  - `PROOF.md` L276 (item 3) and `verify.py` L319–320 (comment-only) now accurately state the check: `64` Boolean assignments on the `6` words of length $\le 2$ over `('a', 'b')` with constant tail $T$ or $F$ (`128` tables $g$) across all `7` states in $\mathcal{Q}$ and all `4` atom pairs (`3,584` checks), plus `74` forms / `2,701` pairs over `('a', 'b')` and `14` forms / `91` pairs over `('a', 'b', 'c')`, noting `v_0 = c` when `B = \bot`.
  - `PROOF.md` L278 (item 5) now clarifies that Lemma 5 is proved purely analytically (Step 6 directly enumerates the 18 depth-0/depth-2 candidate shapes asserted by Lemma 5), and that the `c(t) = 2` test is a `1,120`-term slice (`binaries[:7] × c1_sample[:20] × c0_list[:8]`).
- **Nits closed:** N1 (distinct vs. list-entry counts `202/210`, `590/602`, `302/314`, `36/40`, `100/104` in `PROOF.md` L274, L279); N2 (`Lemma 3.2` + `Proposition 3.3` uniqueness, L26); N3 (closed-term completeness and closed-substitution evaluation phrasing in `PROOF.md` L39/L41 and `TARGET.md` L23); N4 (`T_{\mathrm{Val}}, F_{\mathrm{Val}}` axiom note at L94; Lemma 3.2 / Prop. 3.3 / associativity of leaf replacement at L129); N5 (`+ \leftrightarrow T, - \leftrightarrow F` at L144; derivation-tree `c(t)` inequalities at L186/L192/L220; pairwise distinct `x, y, z` at L267); N7 (`pp. 25–30` in `TARGET.md` L13; `Scope & Non-Claims` subsections added to both `PROOF.md` L281–283 and `TARGET.md` L64–67).
- **Tiny harmless residuals (non-blocking):** Lemma 2's `A, X, Y` metavariable names (L119) and N6's non-comment `verify.py` hygiene items (L187, L422, L675–681, L730–754) were intentionally left untouched so executable `verify.py` code remains identical; `PROOF.md` L39's trailing phrase *"since `CP_wm` axioms are valid in every $\mathbb{A} \in \mathrm{wm}$"* refers to closed substitution instances; `PROOF.md` L278 writes `$c(t) = 1$ (`230`)` where `c1_closed` technically also includes a few $c(t) = 0$ degenerations (so $c(t) \le 1$).

### R2 Script Execution

- **Command:** `.venv/bin/python -B -W error -u targets/bergstra-ponse-0807.3648-wm-conditional-binary/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  STEP1_WM_EQ_PAPER=(210, 602, 314)
  STEP2_AXIOMS=(14, 6)
  STEP3_VA_AND_SEP=(3584, 74, 2701, 14, 91)
  STEP5_BOUNDED_TC12=(14, 230, 1120)
  STEP6_EXHAUSTIVE_CASES=(40, 104, 32, 32, 32, 768)
  ALL_CHECKS_PASSED
  ```
  (Executable code of `verify.py` unchanged; R1 clean-room checks in §7 remain fully valid.)

---

## 1. Audited Artifact SHA-256 Hashes

- `targets/bergstra-ponse-0807.3648-wm-conditional-binary/TARGET.md` (62 lines):
  `21a9d7280830f58f4e30a978737a2da4253d30d329e61c8bc9dba8600c94806c`
- `targets/bergstra-ponse-0807.3648-wm-conditional-binary/PROOF.md` (279 lines):
  `06fe4d0df0c2ca7d617ce4e4212c11ecb3589326b1f56d5aa6595630a262fb9d` (matches `TARGET.md` L33)
- `targets/bergstra-ponse-0807.3648-wm-conditional-binary/verify.py` (773 lines):
  `69734c92d10139306e8127b96fb2f1b4dd7db7ced2f4151064a2436ab30a96c5` (matches `TARGET.md` L34)

Primary-source copies independently fetched and verified verbatim:
- `arXiv:0807.3648v5` [cs.LO] (v1 submitted 23 Jul 2008, `18.43 yr` $\approx$ `18.4 yrs`; v5 submitted 19 Feb 2010, `16.86 yr` $\approx$ `16.9 yrs`) — `main.tex` (118,805 bytes, 3,477 lines):
  `a5e28c97ed0853c65ed0041773aa2704cb1f5a921b91e4ce61fc5ba244c91b9f`
- Cached `0807.3648.pdf` (43 pp., pp. 25 and 30 inspected to verify pagination and note the PDF text-extraction glyph swap `⊳`/`⊲` vs. LaTeX `\lef = \triangleleft`, `\rig = \triangleright`).

---

## 2. Blocking Defect

### B1 — Overstated / Inaccurate Verification-Receipt Claims in `PROOF.md` §5 (L276, L278) & `verify.py` L319

Although the proof of the Main Theorem is entirely analytic and does not depend logically on `verify.py`, `PROOF.md` §5 makes two literal claims about what `verify.py` executes that contradict the actual code:

1. **Depth-4 vs. length-$\le 2$ VA table claim (`PROOF.md` L276; `verify.py` L319):**
   `PROOF.md` L276 states: *"all 3 axioms checked on all admissible finite transition tables up to depth 4 over $\{0, 1\}$"* (and `verify.py` L319 says *"reachable along words of length <= 4 over ('a', 'b')"*). In reality, `verify.py` L322–374 enumerates the `64` Boolean assignments on the `6` words of length **$\le 2$** (`words2`) with a constant tail `T` or `F` (i.e., `128` functions `g`, not all $2^{30}$ tables of depth $\le 4$), across all `7` states in $\mathcal{Q}$ and all `4` atom pairs `(a, b)` over `('a', 'b')` (`64 * 2 * 7 * 4 = 3584`). (Note also the atom-label notation `('a', 'b')` / `('a', 'b', 'c')` in `verify.py` vs. `\{0, 1\}` / `\{0, 1, 2\}` in `PROOF.md` L276.)
2. **Lemma 5 listed as verified (`PROOF.md` L278):**
   `PROOF.md` L278 claims `verify.py` verifies *"Lemma 5"*, whereas `verify.py` never tests Lemma 5 on arbitrary basic forms `B` (in Step 6, `make_ut_candidates()` and `make_uf_candidates()` directly enumerate the 18 depth-0/depth-2 shapes asserted by Lemma 5). (Additionally, L278's *"every generated $T_C^{1,2}(\{x, y, z\})$ term of $c(t) \le 2$ over a representative unary/binary basis"* should note that `c(t) = 2` at `verify.py` L540–552 checks a `1120`-term slice `binaries[:7] × c1_sample[:20] × c0_list[:8]`, not the full set.)

- **Clean fix:** Edit `PROOF.md` L274–278 (and `verify.py` L319) to accurately state what `verify.py` checks (and optionally add a direct Lemma 5 test), then refresh the SHA-256 hash in `TARGET.md` L33 (and L34 if `verify.py` is edited).

---

## 3. Nits (Non-Blocking)

- **N1 — Duplicate counts in `gen_bfs_up_to` (`PROOF.md` L274; `verify.py` L127–144, L633–634, L660–689):** `gen_bfs_up_to` combines all previous levels at every depth step, duplicating the depth-1 trees (`8` over 2 atoms, `12` over 3 atoms). Hence `210`, `602`, and `314` in `STEP1_WM_EQ_PAPER` are list lengths rather than *distinct* counts; the true distinct counts are **202** (74 `wm`-basic forms), **590** (**302** distinct `wm`-basic forms, `302 + 12 = 314`). Every distinct basic form of depth $\le 2$ *is* covered. Similarly, in Step 6, `40` and `104` represent `36` and `100` distinct trees (duplicating `v, neg v` and `v1, neg v1`, so `c22_ok = c20_ok = c02_ok = 32` instead of `8` distinct).
- **N2 — Wrong citation number (`PROOF.md` L26):** Cites "Proposition 3.3 of `0807.3648v5`" for existence of basic forms; in `main.tex`, existence is **Lemma 3.2** (L572–576), while **Proposition 3.3** (L628–632) is uniqueness of basic forms.
- **N3 — Loose open-term equivalence & interpretation phrasing (`PROOF.md` L39, L41; `TARGET.md` L23):** `PROOF.md` L39 adds the parenthetical *"equivalently, $\mathrm{CP}_{\mathrm{wm}} \vdash t_1 = t_2$"*; Theorem 7.1 proves completeness for *closed* terms, not $\omega$-completeness for open terms (only the sound $\Leftarrow$ direction is used in the disproof, and that is stated right after). Likewise, "valid in all $\mathbb{A} \in \mathrm{wm}$" (`PROOF.md` L39, L41; `TARGET.md` L23) should note that $\mathbb{A} \in \mathrm{wm}$ is a valuation algebra over $A$ (so open-term validity refers to closed substitution instances / quotient term algebra, since $\_\triangleleft\_\triangleright\_$ is evaluated on $T_C(A)$).
- **N4 — Minor citation/notation imprecision in Lemmas 1–3 (`PROOF.md` L92–94, L119, L129):**
  - L94 checks the VA and $\mathrm{wm}$ axioms on `(q, \tau)` without explicitly mentioning the trivial 1-line check that `T_{\mathrm{Val}}, F_{\mathrm{Val}}` satisfy $\mathrm{wm}$ axioms 1–3.
  - L119 writes *"Let $A, X, Y$ be basic forms over $A$"*, overloading the symbols $A$ (atom set) and $X$ (variable set).
  - L129 justifies preserving $\mathrm{bf}(u(\vec{S}))$ when replacing $u$ by $\mathrm{bf}(u)$ by *"$\mathrm{CP}$-soundness"*; strictly, preserving syntactic $\mathrm{bf}$ uses **Proposition 3.3** (uniqueness of basic forms) + Lemma 3.2, or associativity of leaf replacement (L194), or one can simply induct directly on $u \in T_C(\{v_1, \dots, v_m\})$.
- **N5 — Minor notation / inequality polish in §4 (`PROOF.md` L141–144, L186, L192, L220, L267):**
  - L141–144 switches $\varepsilon_i$ from $\{+, -\}$ to $\{T, F\}$ without explicitly writing the identification $+ \leftrightarrow T$, $- \leftrightarrow F$.
  - L186 writes `$c(u(s)) = c(s)$, $c(f(s_1, s_2)) = 1 + c(s_1) + c(s_2)$` (and L192 writes `$c(w(s_i)) = c(s_i)$`, L220 `$c(s_1) = c(\neg s_1)$`); since $c(t)$ is the *minimum* over derivation trees, these should be defined on derivation trees $D$ with inequalities $c(u(s)) \le c(s)$ and $c(f(s_1, s_2)) \le 1 + c(s_1) + c(s_2)$ (as L199 already writes).
  - L267 implicitly takes $x, y, z \in X$ pairwise distinct (standard, matching `main.tex` L2435).
- **N6 — Minor `verify.py` discrepancy & hygiene (`verify.py` L187, L422, L675–681, L730–754):**
  - L187 sets `v0 = b if (b == T or b == F) else c`, whereas `PROOF.md` L104 sets `v_0 = B if B in {T, F} else T` (both are valid; `cleanroom_bp0807.py` verified `PROOF.md`'s exact `T` choice).
  - L422 comment says *"Subcase 2b formula"* (internal draft wording).
  - L675–681 is a tautological `else: assert (...)` repeating the negation of the `if` condition.
  - L730–754 `ast_audit_self` does not explicitly check `ast.AugAssign` or banned builtins (`eval`, `exec`, `round`, `pow`, `divmod`), though manual inspection confirms none occur in `verify.py`.
- **N7 — Minor `TARGET.md` detail (`TARGET.md` L13, L61):** L13 says "pp. 26–30" while L17 cites p. 25 (both verified in `main.tex` and `0807.3648.pdf`). Also consider adding an explicit Non-Claims bullet in `TARGET.md` / `PROOF.md` covering $|A| \in \{2, 3, 4\}$, `T_C^{1,2}(A)` vs. `T_C^{1,2}(X)`, and paywalled TOCL 2011 VoR verification (note Crossref confirms `10.1145/1929954.1929958` is *ACM TOCL* 12(3), May 2011, 36 pp., `is-referenced-by-count: 10`).

---

## 4. Verbatim Primary-Source & Definition Fidelity

1. **Primary open question (`arXiv:0807.3648v5`, `main.tex` L2436–2438, §12, p. 30):**
   > `We leave it as an open question whether $(x\lef y\rig z)\in_{\wm}T^{1,2}_C(X)$.`
   
   With `\lef = \triangleleft`, `\rig = \triangleright` (`main.tex` L133–134). Exact match with `TARGET.md` L15 and `PROOF.md` L6.
2. **Secondary open question (`main.tex` L2089–2094, §12, p. 25):**
   > `Finally we observe that the conditional operator is definable with $\neg$ and $\leftand$ and one of $\tr$ and $\fa$ modulo memorizing valuation congruence. It remains an open question whether this is the case in weakly memorizing valuation congruence.`
   
   Because `x \leftand y = \neg(\neg x \leftor \neg y)`, `F = \neg T`, and $T_{TND}(X) \subseteq_{\mathrm{wm}} T_C^{1,2}(X)$ (`main.tex` L2211), refuting $(x \triangleleft y \triangleright z) \in_{\mathrm{wm}} T_C^{1,2}(X)$ indeed refutes this question as well (for $|A| \ge 5$).
3. **Definitions:** $\Sigma_{\mathrm{CP}}(A)$, $\mathrm{CP}$ (`CP1`–`CP4`, L495–502), $\neg$, $\circ$, $\wedge_\ell$, $\vee_\ell$ (L522, L537, L1849–1853), basic forms (Def. 3.1, L557–564), valuation algebras & $P/H$, $\partial_P(H)$ (L638–693), $\mathrm{wm}$ axioms (L794–831), $\equiv_{\mathrm{wm}}$ and $=_{\mathrm{wm}}$ (Def. 5.1, L885–897), `CPcr1`–`CPcr2` (L1190–1193), `CPwm1`–`CPwm2` (Thm. 7.1, L1278–1284), `wm`-basic forms (L1291–1308), and $T_C^{1,2}(X)$ (L2182–2188) all match `PROOF.md` §1 and `verify.py`.
4. **Published VoR check:** Crossref confirms `doi:10.1145/1929954.1929958` is *Proposition algebra*, *ACM Trans. Comput. Logic* 12(3), May 2011, 36 pp. The paywalled ACM PDF was not accessible (no free copy linked on Ponse's UvA page), so retention in the May 2011 VoR beyond `arXiv:0807.3648v5` (Feb 2010) is not directly verified (listed in §8).

---

## 5. Step-by-Step Mathematical Audit of `PROOF.md`

- **Lemma 1 (Exact Characterization of $=_{\mathrm{wm}}$ for $|A| \ge 2$, L49–113):**
  - *States & $\mathcal{W}$:* $\mathcal{Q}$ is closed under $\delta$, with $a \in M(\delta(q, a, v))$; the three clauses of $\mathcal{W}$ are exhaustive (since $a \in M \implies B \in \{T, F\}$) and idempotent.
  - *Soundness ($\Leftarrow$):* Preservation of ($\star$) under $\partial_a$ holds in all three cases (when $a \notin M, v = B$ and $c \in M$, instantiating $\mathrm{wm}$ axiom (3) with $(c, a, H)$ gives $y_c(\partial_a(H)) = B$ and $\partial_c(\partial_a(H)) = \partial_a(H)$ using $\partial_c(H) = H$). Induction on $S$ yields $S/H = \mathcal{W}(S, q)/H$ and $\partial_S(H) = \partial_{\mathcal{W}(S, q)}(H)$. Defining $S_1 \sim S_2$ by equality of both $S/H$ and $\partial_S(H)$ yields a congruence on $T_C(A)$ contained in $\equiv_{\mathrm{wm}}$, hence $\sim \subseteq =_{\mathrm{wm}}$. Combined with $\mathrm{CP}$ soundness (Thm. 4.1) and vacuous ($\star$) at $(\bot, \emptyset)$, $\mathcal{W}(S_1) \equiv \mathcal{W}(S_2) \implies S_1 =_{\mathrm{wm}} S_2$. **Airtight.**
  - *Completeness ($\Rightarrow$):* `adm_q(g)` is well-defined by recursion on $|\sigma|$, and induction on $|w|$ shows it is admissible at $q$. $\mathbb{A}_{\mathrm{wm}}$ satisfies all VA and $\mathrm{wm}$ axioms (checked on `T_{\mathrm{Val}}, F_{\mathrm{Val}}` and `(q, \tau)`). Cases 1–4 of the separation induction hold for every $q \in \mathcal{Q}$ and distinct $U, V$ valid at $q$: Case 1 uses $C[W] = W$; Case 2 uses $|A| \ge 2$ to pick $e \neq d$, setting $v_0 = B$ (if $B \in \{T, F\}$) else $T$, forcing $(U \circ e)/(q, \tau) = v_0$ and $(V \circ e)/(q, \tau) = \neg v_0$; Case 3 uses $C[W] = W \circ d_1$, noting $V'$ valid at $(\neg v_0, \{d_2\})$ cannot query $d_2$, so it either terminates and $d_1 \neq d_2$ gives $g(d_2 d_1) = v_0$ or queries $a \neq d_2$ giving $g(d_2 a) = v_0$ and flipping the sign permanently to $v_0$; Case 4 lifts $\tau_1$ at $q_1 = \delta(q, d, T)$ via $g(d w' c) := \tau_1(w', c)$ (checked using the strengthened invariant $\forall s, c,\, \tau_1(\rho_1(w') s, c) = \tau_1(w' s, c)$), yielding $\partial_d(q, \tau) = (q_1, \tau_1)$ and separating $C[U]$ from $C[V]$. **Airtight.**
- **Lemma 2 (Composition / Leaf-State, L118–124):** Checked by structural induction on basic forms; implies $\mathcal{W}(S[T \mapsto X, F \mapsto Y], q)$ depends on $S$ only through $\mathcal{W}(S, q)$ via state-tracked leaf replacement. **Airtight.**
- **Lemma 3 (Constant Closure, L126–129):** Verified (see N4 for citation wording). **Airtight.**
- **Leaf states $q_1, \dots, q_8$ & ($\dagger$) (L135–160):** Verified all 8 transitions from $q_0 = (\bot, \emptyset)$ and their leaves in all 4 trees of $\mathcal{T}$: $q_1 = (F, \{a_1\})$ ($\varepsilon_1$), $q_2 = (T, \{a_1\})$ ($\overline{\varepsilon_1}$), $q_5 = (F, \{c_1\})$ ($\varepsilon_2$), $q_6 = (T, \{c_1\})$ ($\overline{\varepsilon_2}$), with $\{a_0, b, c_0\} \cap \{a_1, c_1\} = \emptyset$. **Airtight.**
- **Lemma 4 (Structural Invariant, L161–168):** Properties (1)–(3) hold for all subtrees and are preserved by leaf replacement (since children of $a_0$ and $c_0$ are internal), and (4) holds by cases on $X$. **Airtight.**
- **Lemma 5 (Prefix Shape, L170–180):** Tracing $\mathcal{W}(B, q_T)$ past contracted nodes to the first uncontracted node $B_0$ (root $a_0$) exposes two $a_1$-children (Lemma 4(2)), neither contracted since $a_1 \notin \{b, a_0\}$ and $a_1 \notin \{a_0\}$, whose four grandchildren at $q_3, q_1, q_2, q_4$ must all normalize to leaves in $\{T, F\}$; symmetric at $q_F$. **Airtight.**
- **Main Theorem (L182–268):**
  - Term generation $V' = T_C^{1,2}(X)$, restriction to $\{x, y, z\}$ (replacing dummy variables outside $\{x, y, z\}$ by $T$), peeling outermost unary constructors on a minimal-binary-count derivation tree $D$, associativity of leaf replacement, and $\mathrm{bf}(u(\vec{P})) \equiv \mathrm{bf}(u)[\mathrm{bf}(\vec{P})]$: **Airtight** (see N5 for `=` vs `<=`).
  - Non-degeneracy of $B_r, B_f, S_1, S_2$; $\mathrm{root}(S_1) = \mathrm{root}(M) = b$; $U_T = \mathcal{W}(S_1, q_T)$ and $U_F = \mathcal{W}(S_1, q_F)$ (since $b \in M(q_T), M(q_F)$); split into 4 depth pairs via Lemma 5: **Airtight.**
  - *Leaf-Rigidity (L208–211):* Since $\mathrm{root}(S_1), \mathrm{root}(S_2), \mathrm{root}(M) \in \{a_0, b, c_0\}$ and $\{a_0, b, c_0\} \cap M(q) = \emptyset$ for $q \in \{q_1, q_2, q_5, q_6\}$, Lemma 2(2) forces $K \equiv k \in \{T, F\}$ and then $R_k \equiv \varepsilon$. **Airtight.**
  - *Cases `(2, 2)`, `(2, 0)`, `(0, 2)`:* Leaf-Rigidity at $q_1, q_2$ (resp. $q_5, q_6$) forces $G, H, R_T, R_F \in \{T, F\}$ with $G \neq H$ and $R_T \neq R_F$, collapsing $B_r[M]$ to $S_1[T \mapsto R_G, F \mapsto R_H]$ ($R_G \neq R_H$): contradicts minimality in `(2, 2)` (via $s_1$ or $\neg s_1$), and contradicts $\mathrm{root}(\mathcal{W}(\varepsilon_2 R, q_F)) = c_0$ in `(2, 0)` (resp. $a_0$ in `(0, 2)`). **Airtight.**
  - *Case `(0, 0)`:* Identity ($\ddagger$) collapses the outer $M$ along the $v_1 = u$ spine to $K_u$ while keeping inner $M$ intact inside $R_T[M], R_F[M]$. Both $K_{u_T}$ and $K_{u_F}$ must have root $v_2$ (otherwise Lemma 3 makes $\mathcal{W}(B_r[M], q) \in \{T, F\}$), and $\mathcal{W}(S_2, q_T), \mathcal{W}(S_2, q_F) \notin \{T, F\}$ (otherwise Lemma 3 again collapses to a constant). Hence $\mathrm{root}(\mathcal{W}(S_2, q_T)) = a_0$ and $\mathrm{root}(\mathcal{W}(S_2, q_F)) = c_0$, forcing $\mathrm{root}(S_2) = b$ and $\mathcal{W}(S_2, q_0) = V_T \triangleleft b \triangleright V_F$ with both $V_T, V_F$ of depth 2. Leaf-Rigidity at $q_1, q_2$ and $q_5, q_6$ forces $G_T, G_F, H_T, H_F, R_T, R_F \in \{T, F\}$ with $G_T \neq G_F$, $H_T \neq H_F$, $R_T \neq R_F$ (works whether $u_T = u_F$ or $u_T \neq u_F$). Substituting back forces $V_T \in \{\mathcal{W}(P, q_T), \mathcal{W}(\neg P, q_T)\}$ and $V_F \in \{\mathcal{W}(R, q_F), \mathcal{W}(\neg R, q_F)\}$, so $\mathcal{W}(\sigma_0(s_2)) \in \mathcal{T}$ with $c(s_2) < c(t)$, contradiction. **Airtight.**
  - Lift to $T_C^{1,2}(X)$ by setting variables outside $\{x, y, z\}$ to $T$: **Airtight.**

*(Remark: Even the 4-atom variant $P = a_0 \circ \neg d, Q = b, R = c_0 \circ \neg d$ satisfies $\{a_0, b, c_0\} \cap \{d\} = \emptyset$; using 5 distinct atoms is slightly less sharp than 4, though completely valid for $|A| \ge 5$.)*

---

## 6. Script Verification (`verify.py`)

- **Command executed:**
  ```text
  .venv/bin/python -B -W error -u targets/bergstra-ponse-0807.3648-wm-conditional-binary/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  STEP1_WM_EQ_PAPER=(210, 602, 314)
  STEP2_AXIOMS=(14, 6)
  STEP3_VA_AND_SEP=(3584, 74, 2701, 14, 91)
  STEP5_BOUNDED_TC12=(14, 230, 1120)
  STEP6_EXHAUSTIVE_CASES=(40, 104, 32, 32, 32, 768)
  ALL_CHECKS_PASSED
  ```
  (Matches `TARGET.md` L36–42 verbatim; zero warnings.)

---

## 7. Independent Clean-Room Sanity Checks

A fresh script (`cleanroom_bp0807.py` in the auditor scratch directory, reusing zero code from `verify.py`) was run with `.venv/bin/python -B -W error -u` (two runs; both exit `0`):
- **Run 1** (depth-3 `bf_f` + depth-1 `rt, rf` with full `P, R` for `(\ddagger)`):
  ```text
  CHECK1_OK distinct_d2_2=202 wmbf_2=74 distinct_d2_3=590 wmbf_3=302
  CHECK2_OK adm_checks=11114 sound_ok=14140 sep_all_q=3067 sep_rand=466
  CHECK3_OK l2=400 l5_t=(3001,2114) l5_f=(1007,112) lr=1200 c0=14 c1_wm=14 c1_wrap_wm=14
  CHECK4_DD_OK=300
  ```
- **Run 2** (with 25 depth-2 binary `wm`-basic forms for `c(t)=1` and 1,000 random `c(t)=2` compositions across both argument orders, plus 200 additional `(\ddagger)` checks):
  ```text
  CHECK1_OK distinct_d2_2=202 wmbf_2=74 distinct_d2_3=590 wmbf_3=302
  CHECK2_OK adm_checks=11114 sound_ok=14140 sep_all_q=3067 sep_rand=466
  CHECK3_OK l2=400 l5_t=(3001,2114) l5_f=(1007,112) lr=1200 c0=14 c1_wm=270 c1_wrap_wm=270 c2=1000
  CHECK4_DD_OK=200
  ```
- Verified explicit full $\tau$ tables of `adm_q(g)` up to word length 4 (11,114 admissibility checks + all 3 $\mathrm{wm}$ axioms), soundness (`14,140` checks of $(S/H, \partial_S(H)) = (\mathcal{W}(S, q)/H, \partial_{\mathcal{W}(S, q)}(H))$), exact `PROOF.md` L103–110 separation (strictly using `v_0 = T` when `B = \bot`) across **all 7 states** (`3,067` distinct pairs of depth $\le 2$ over 2 atoms) plus `466` random depth-$\le 4$ pairs over 3 and 5 atoms, Lemma 2 leaf-replacement (`400` trials), Lemma 5 directly on `4,000` random Lemma-4 trees (`3,001` $q_T$-prefix hits with `2,114` depth-2; `1,007` $q_F$-prefix hits with `112` depth-2; zero depth-1 or depth-$\ge 3$), Leaf-Rigidity (`1,200` checks at $q_1, q_2, q_5, q_6$, plus confirmed collapse failure at $q_3$), and Case `(0, 0)` identity ($\ddagger$) (`300` depth-3 + `200` depth-2 checks).

---

## 8. Scope and Non-Claims

- **Proved:** For any atom set $A$ with $|A| \ge 5$ (and distinct $x, y, z \in X$), $(x \triangleleft y \triangleright z) \notin_{\mathrm{wm}} T_C^{1,2}(X)$, and consequently conditional composition is not definable from $\neg$, $\wedge_\ell$, and one of $T, F$ modulo `=_{wm}` (`arXiv:0807.3648v5`, §12, pp. 25 & 30).
- **Not claimed / open residuals:**
  - Atom cardinalities $|A| \in \{2, 3, 4\}$ (note the paper's `|A| > 2` in Theorems 12.2–12.3 vs. `|A| >= 5` here; $|A| = 1$ is excluded by `0807.3648v5` §3).
  - Closed-term definability $T_C^{1,2}(A)$ vs. $T_C(A)$ (the open question is for $T_C^{1,2}(X)$; note `a \triangleleft b \triangleright c \in_{\mathrm{wm}} T_C^{1,2}(A)` for atoms `a, b, c`, while `P \triangleleft b \triangleright R \notin_{\mathrm{wm}} T_C^{1,2}(A)` with constants from $A$ allowed is neither claimed nor proved).
  - Direct inspection of the paywalled published *ACM TOCL* 12(3) (May 2011) VoR PDF (`doi:10.1145/1929954.1929958`); verbatim text was verified against `arXiv:0807.3648v5` (Feb 2010).
  - No Lean 4 formalization and no external peer review.
  - Full Gate 2/3 novelty sweep (beyond a brief web search turning up no prior solution; deferred to dedicated novelty watchers).
