# Independent Pro Audit Report (R1, Blind) — `richoux-1011.4744-nonhom-coboolean-csp`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, independent blind R1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Primary source:** Florian Richoux, *Complexity of Homogeneous Co-Boolean Constraint Satisfaction Problems*, `arXiv:1011.4744v1` (`tools/.arxiv_cache/eprint/1011.4744.src`, gzipped `paper.tex`, 654 lines)
- **Target statement (`paper.tex:591–595`, Section 4 Concluding Remarks):**
  > A natural extension of this work would be the study of the complexity of $\mathrm{CSP}(\mathrm{graph}\; F)$ where $F$ is a set of unary functions not necessary sharing anymore the same co-domain $\{0, 1\}$, *i.e.* non-homogeneous co-Boolean functions where co-domains of functions $f \in F$ are independent.
- **Audited file SHA-256 digests:**
  - `TARGET.md`: `e7fcd208bd94cbe6de9d5d8cb5e209c20bdc44c2b815824f80303feaf1469714`
  - `PROOF.md`: `c963d6e15dd2ac2acf18cb2b116dc272dd753aa71d7f36d7dafd304201edfd4a`
  - `verify.py`: `7500d552074deb24772856f8ff380a6a78a83ad9247f1718851f25a5d17290d2`
  - `tools/.arxiv_cache/eprint/1011.4744.src`: `7eb5b57990e41792418739063ace92419368347bd11ec2dc16a44ff1fe94235f`
- **Verdict:** **FAIL (`NEEDS_FIX`, surgical repair only)**
  - **Bottom line:** The **core mathematical result and construction are 100% sound** — Lemma 1 (core reduction), Theorem 1 (codomain bijection graph $\Gamma$ and multi-sorted Boolean equivalence $\mathcal{M}(G_0)$), Lemma 2's 5-step Boolean `3-WNU` construction, and Lemma 3's elementary Horn + `2-SAT` + $\mathbb{F}_2$-elimination algorithm all survived adversarial mathematical inspection and clean-room computational testing.
  - **Why R1 fails:** Two linked blocking defects (`B1`, `B2`) in Theorem 2's intractability paragraph (`PROOF.md:133–138` and `TARGET.md:27`) — a false mixed-sort Taylor-extension claim (`B1`) and a misquoted theorem number `BJK05 Theorem 4.14` (`B2`) — both of which vanish cleanly under a 5-line surgical repair that makes the intractability proof completely elementary (relying only on `Schaefer-78` + `Jeavons-98` + `Geiger-68` or `BJK05 Corollary 7.3` on a single 2-element sort $S_{r^*}$!).

---

## 1. Primary Source & Statement Fidelity Check

Inspected `paper.tex` (654 lines) directly from `tools/.arxiv_cache/eprint/1011.4744.src`:

1. **Verbatim open problem (`paper.tex:591–595`, Section 4):** Matches `TARGET.md:20` verbatim.
2. **Definitions (`paper.tex:125–390`):**
   - Co-Boolean unary function $f : D \to D$ with $|\mathrm{im}(f)| = 2$, $\mathrm{graph}\; f = \{(x, f(x)) : x \in D\}$, $\mathrm{graph}\; F = \{\mathrm{graph}\; f : f \in F\}$, equality/pp-definitions (`L251`), cores (`L267–281`), and `lemma:coregraph` / `lem:corecst` (`L354–390`) match `PROOF.md` §1 accurately.
3. **Homogeneous special-case check (`s = 1`, `TARGET.md:29`):**
   - Verified against `paper.tex:516–567` (`Theorem th:dicho`): when all $f \in G_0$ share codomain $\{0, 1\}$, $s = 1$, and $0 \in N_{\mathrm{neg}}$ holds iff some $f \in G_0$ satisfies $f(0) = 1, f(1) = 0$, which is precisely the negation of Richoux's condition $a \preceq b$ (`paper.tex:523`). Thus Theorem 2 recovers `Theorem th:dicho` verbatim for $s = 1$.

---

## 2. Blocking Defects (Must Fix Before PASS)

### `B1` — False Mixed-Sort Taylor Extension Claim in Theorem 2 (`PROOF.md:136`)

- **Location:** `PROOF.md:135–136` (Theorem 2, *Proof of intractability*):
  > conversely, any $\mathbf{p} \in \mathrm{Pol}(\mathcal{M}(G_0))$ extends to a polymorphism of $\mathcal{U}$ by setting $p(x_1, \dots, x_t) = x_1$ on mixed-sort tuples (since all relations of $\mathcal{U}$ respect the sort typing of every coordinate). Thus $\mathcal{U}$ has a Taylor polymorphism iff $\mathcal{M}(G_0)$ has a uniform Taylor polymorphism.
- **Why it is false (explicit counterexample):**
  Take $s = 2$, $S_1 = \{0, 1\}$, $S_2 = \{2, 3\}$, and $\mathbf{p} = (\mathrm{maj}_3, \mathrm{maj}_3)$. Extending $\mathbf{p}$ by $p(a, b, c) = a$ on mixed-sort tuples gives a polymorphism of $\mathcal{U}$, **but NOT a Taylor operation on $U$**: for $x = 0 \in S_1$ and $y = 2 \in S_2$, any coordinate-1 Taylor identity $p(x, u_2, u_3) = p(y, v_2, v_3)$ ($u_i, v_i \in \{x, y\}$) evaluates to $p(0, u_2, u_3) = 0 \neq 2 = p(2, v_2, v_3)$ for all 16 choices of $(u_2, u_3, v_2, v_3) \in \{0, 2\}^4$! (Directly confirmed in scratch.)
- **Impact:** Although only the ($\Rightarrow$) direction is used in the contradiction, the proof explicitly derives a false `iff` from an invalid mixed-sort projection extension.

### `B2` — Incorrect Citation `Bulatov–Jeavons–Krokhin (2005, Theorem 4.14)` (`PROOF.md:133, 137`; `TARGET.md:27`)

- **Locations:** `PROOF.md:133`, `PROOF.md:137`, `TARGET.md:27`.
- **Issue:** Both files cite `Bulatov–Jeavons–Krokhin (2005, Theorem 4.14)` for *"no Taylor polymorphism $\implies$ `NP`-complete"*. In Bulatov–Jeavons–Krokhin (*SIAM J. Comput.* **34**(3):720–742, 2005), Section 4 treats cores and constants (Theorems 4.4 and 4.7), while the NP-completeness factor criterion is **Corollary 7.3** (Section 7: if a finite idempotent algebra has a factor whose term operations are all essentially unary/projections, its CSP is NP-complete); connecting "no Taylor polymorphism" to `BJK05` Corollary 7.3 further relies on Taylor (1977) / Hobby–McKenzie (1988, Theorem 9.6).
- **Recommended single surgical fix closing BOTH `B1` and `B2` cleanly:**
  Notice that Lemma 2's 5-step proof (`PROOF.md:83–109`) **never uses uniformity of $\mathbf{p}$ or Taylor identities** — it uses **solely** that every induced Boolean clone $\mathcal{C}_r$ ($1 \le r \le s$) is strictly larger than the projection clone $I_2$!
  1. State Lemma 2 directly as: *"If $\mathcal{C}_r \neq I_2$ for every sort $r \in \{1, \dots, s\}$, then $\mathrm{Pol}(\mathcal{M}(G_0))$ contains a Boolean `3-WNU` tuple $\mathbf{w} \in \{\land_3, \lor_3, \mathrm{maj}_3, \mathrm{xor}_3\}^s$."* (Also include the 4-line self-contained proof of Post's classification step: if $f \in \mathcal{C}_r$ is idempotent and non-self-dual, picking $a$ with $f(\bar a) = f(a)$ and identifying coordinates of $a=0$ to $x$ and $a=1$ to $y$ yields $\land$ or $\lor$; otherwise $\mathcal{C}_r \subseteq SD_2$, whose only non-projection subclones are $D_2, L_2, SD_2$.)
  2. In Theorem 2 (*Proof of intractability*): if $\mathcal{M}(G_0)$ has no Boolean `3-WNU`, then by Lemma 2 there exists a single sort $r^* \in \{1, \dots, s\}$ with $\mathcal{C}_{r^*} = I_2$. Hence every polymorphism of $\mathcal{U}$ restricts on the 2-element sort $S_{r^*}$ to a projection! Therefore the 2-element subalgebra $(S_{r^*}; \mathrm{Pol}(\mathcal{U})|_{S_{r^*}})$ has only projections, so **every** Boolean relation on $S_{r^*}$ (in particular `3-SAT` / `1-in-3 SAT`) is preserved by $\mathrm{Pol}(\mathcal{U})$ and thus pp-definable in $\mathcal{U}$ (Geiger 1968 / Bodnarchuk–Kaluzhnin–Kotov–Romov 1969; or directly by `BJK05` **Corollary 7.3** applied to the 2-element subalgebra $S_{r^*}$). By `Jeavons (1998)` (`th:jeavons` in `1011.4744`) and `Schaefer (1978)`, $\mathrm{CSP}(\mathcal{U})$ — and hence $\mathrm{CSP}(\mathrm{graph}\; F)$ — is **`NP`-complete**!
  This eliminates Taylor terms, Hobby–McKenzie, the misquoted `Theorem 4.14`, AND the false mixed-sort $x_1$-extension completely!

---

## 3. Non-Blocking Nits (Recommend Fixing in the Same Pass)

- **`N1` (`PROOF.md:55–57`, Theorem 1 Step 2):** Explicitly note: (i) when $v$ is fixed to $d$, a self-constraint $f_i(v) = v$ is checked directly ($f_i(d) = d$, else reject) and dropped; (ii) terminal constant leaves $c_{i, d}$ are not re-processed by the fixed-variable rule (guaranteeing $\le |V| + |\mathcal{I}|$ steps); (iii) in bullet 4 ($O(v) = \{B\}$, $h(B) = \{d\}$), if $w$ is a constant leaf $c_{h, d'}$, reject if $d \neq d'$ and otherwise drop the constraint.
- **`N2` (`verify.py:534–557`):** The random Theorem 1 loop only verifies `1 <= len(R) <= 4` and self-duality, rather than running the actual Step 1–3 reduction against brute-force $\mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'})$ satisfiability (recommend adding an end-to-end random reduction test to `verify.py` alongside fixing `B1`/`B2`).
- **`N3` (`PROOF.md:134`):** When noting $\mathrm{CSP}(\mathcal{U}) \equiv_p \mathrm{CSP}(\mathcal{M}(G_0))$, mention in one phrase that for $\mathcal{U} \le_p \mathcal{M}(G_0)$ any variable constrained to two distinct sorts $S_r \cap S_{r'} = \emptyset$ makes the instance immediately `UNSAT`, and any unconstrained variable is dropped.

---

## 4. Verification of Sound Proof Components

1. **Lemma 1 (`PROOF.md:9–16`):** Sound. Minimum-range unary polymorphism $p \in \mathrm{Pol}(\mathrm{graph}\; F)$ satisfies $p(f(x)) = f(p(x))$, hence $p(\mathrm{graph}\; f) = \mathrm{graph}(f|_{D'})$ with $|f(D')| \le 2$; constants are absorbed into $\mathrm{graph}\; \mathrm{cst}_{D'}$ (pp-interdefinable with singleton constants via `BJK05` Theorems 4.4 and 4.7).
2. **Theorem 1 (`PROOF.md:22–68`):** Sound.
   - ($\le_p$) Spanning-tree orientation of $\Gamma$ realizes both forward and inverse edge bijections via $\exists u\,(f(u)=x \land h(x)=y)$, pp-defining $R$, $C_b^{(r)}$, and $\mathrm{NEQ}^{(r)}$ ($r \in N_{\mathrm{neg}}$).
   - ($\ge_p$) Monotonicity of $O(v)$ holds until $v$ is fixed; distinct 2-element sets intersect in $\le 1$ element; on termination, every constraint $h(v) = w$ on $v \in Y$ ($|O(v)| = 1$) is a bijection $h|_{B_v} : B_v \to B_h$ (an edge of $\Gamma$), and every $u \in X$ ($O(u) = \emptyset$) translates to a single $R$-constraint. Verified end-to-end on 250 random instances in clean-room scratch.
3. **Lemma 2 (`PROOF.md:81–109`):** Sound. Verified Post's lattice claim exhaustively in scratch (`|D_2|=4, |L_2|=4, |SD_2|=8, <maj3, xor3> = <pix> = SD_2`) plus the 4-line proof for non-self-dual idempotent operations, and verified all 5 composition steps algebraically and exhaustively.
4. **Lemma 3 (`PROOF.md:111–129`):** Sound. Identity $(\star)$ $q((x_1, y_1, z_1), (x_2, y_2, z_2)) = (x_1 \land x_2, y_2, z_1)$ establishes both the Cartesian product decomposition $P|_{x = x_0} = P^{\mathrm{maj}}_{x_0} \times P^{\mathrm{aff}}_{x_0}$ and the double-application projection validity $q((x, y, z), q((x^*, y_0, z_0), (x, y, z))) = (x^*, y, z)$ — which even holds automatically when constraints contain repeated variables in any of the three sort groups!

---

## 5. Verification Execution & Independent Clean-Room Checks

1. **Existing `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/richoux-1011.4744-nonhom-coboolean-csp/verify.py`
   - Exit code: `0`
   - Verbatim stdout:
     ```text
     PASS: lemma2_identities=OK, lemma3_random_instances=60 (sat=30, unsat=30), thm1_coupled_and_neg_cycle=OK, ast_clean=True
     ```
   - External AST audit: stdlib-only imports (`ast`, `itertools`, `random`), `0` float literals, `0` `ast.Div` nodes, `0` `float()` calls.
2. **Independent clean-room tests (auditor scratch):**
   - Confirmed Post's lattice counts (`|D_2| = 4`, `|L_2| = 4`, `|SD_2| = 8 = |\langle \mathrm{maj}_3, \mathrm{xor}_3 \rangle| = |\langle \mathrm{pix} \rangle|`) — **PASS**.
   - Confirmed `B1` counterexample: mixed-sort $x_1$-extension of $(\mathrm{maj}_3, \mathrm{maj}_3)$ fails all 16 coordinate-1 Taylor identities on $(0, 2) \in S_1 \times S_2$ — **CONFIRMED DEFECT**.
   - Implemented the full Theorem 1 Steps 1–3 propagation & multi-sorted translation algorithm from scratch and verified exact satisfiability agreement against brute-force $\mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'})$ across **250** random non-homogeneous co-Boolean instances (`sat = 67, unsat = 183`) — **100% MATCH**.

---

## 6. Completeness (`CHARTER.md`) & Re-Audit Checklist

- **Completeness:** Gives a complete, explicit `P` vs `NP`-complete dichotomy for non-homogeneous co-Boolean $\mathrm{CSP}(\mathrm{graph}\; F)$ on every finite domain $D$, answering Richoux's Section 4 open question (`arXiv:1011.4744v1`, `L591–595`).
- **Caveat for Gate 3 (after R2 pass, disjoint watcher excluding G2 `watch-4`):** Note that multi-sorted Boolean CSP dichotomies (e.g., Bulatov–Jeavons 2003, CP 2003) are classical; Gate 3 should confirm that no published paper already proved the reduction from non-homogeneous co-Boolean $\mathrm{CSP}(\mathrm{graph}\; F)$ (or cited `1011.4744` to settle its Section 4 non-homogeneous extension).
- **To clear R2 audit (minimal surgical diff):**
  1. Fix `B1` + `B2`: Strengthen Lemma 2's hypothesis to *"every sort $r$ has $\mathcal{C}_r \neq I_2$"* (adding the 4-line non-self-dual $\implies \land/\lor$ argument), and rewrite Theorem 2's intractability proof directly via the resulting single sort $r^*$ with $\mathcal{C}_{r^*} = I_2$ using `Geiger 1968 / BKKR 1969 + Jeavons 1998 + Schaefer 1978` (or `BJK05 Corollary 7.3` on the 2-element subalgebra $S_{r^*}$), removing the false mixed-sort $x_1$-extension and the misquoted `BJK05 Theorem 4.14` across `PROOF.md` and `TARGET.md`.
  2. Clean up `N1–N3` (and add an end-to-end Theorem 1 random-instance equivalence check to `verify.py`).


---

# Independent Pro Audit Report (R2 Delta Re-Audit, Blind) — `richoux-1011.4744-nonhom-coboolean-csp`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, strictly blind R2 delta audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Audited file SHA-256 digests (R2):**
  - `TARGET.md`: `67a52fae66f15ce50dbdc85c21bf8b3d2d81694730d22a402bff6afec40c9c37` (`67a52fae`)
  - `PROOF.md`: `f5174a281258d8152c9c69ffdbfdba4aeb747ea9a7d58cf4b5d8b161df887ea0` (`f5174a28`)
  - `verify.py`: `a459ee61da42a6d88785131c103d23cd55c3e7812c9205f61e8b02d46718889f` (`a459ee61`)
  - `tools/.arxiv_cache/eprint/1011.4744.src`: `7eb5b57990e41792418739063ace92419368347bd11ec2dc16a44ff1fe94235f` (`7eb5b579`)
- **R2 Verdict:** **PASS** — **0 blocking defects, 0 nits**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/richoux-1011.4744-nonhom-coboolean-csp/verify.py` (exit `0`, AST-clean stdlib-only `['ast', 'itertools', 'random']`, `0` float/complex literals, `0` `/`, `//`, `**`)

## R2 Delta Verification Checklist

1. **`B1` (Closed — `PROOF.md:81–94, 130–140`, `TARGET.md:27`):**
   - Lemma 2 is cleanly restated under the exact hypothesis $\forall r \in \{1, \dots, s\},\; \mathcal{C}_r \neq I_2$, with a verified 4-line self-contained proof of the non-self-dual $\implies \land/\lor$ step (coordinate identification $a_j = 0 \mapsto x$, $a_j = 1 \mapsto y$ on $a$ with $f(\bar a) = f(a)$, where idempotency guarantees $a \notin \{\mathbf{0}, \mathbf{1}\}$, yielding $g(0,1) = g(1,0) \in \{0,1\}$) followed by Post's lattice on $I_2 \subsetneq \mathcal{C}_r \subseteq SD_2$ ($D_2, L_2, SD_2$) and the 5-step `3-WNU` construction.
   - The false mixed-sort $x_1$-extension / Taylor `iff` claim is completely removed; Theorem 2's intractability proof uses only the sound restriction direction $\mathrm{Pol}(\mathcal{U}) \to \mathrm{Pol}(\mathcal{M}(G_0))$, yielding $p|_{S_{r^*}^t} \in \mathcal{C}_{r^*} = I_2$ on the single 2-element sort $S_{r^*}$.
2. **`B2` (Closed — `PROOF.md:130–140`, `TARGET.md:27, 31`):**
   - The misquoted `BJK05 Theorem 4.14` reference is completely removed across `PROOF.md` and `TARGET.md`.
   - Intractability is proved cleanly and elementarily on the 2-element sort $S_{r^*}$: every polymorphism of $\mathcal{U}$ restricts on $S_{r^*}$ to a projection, hence preserves `1-in-3 SAT` ($R_{1/3} \subseteq S_{r^*}^3$), which is pp-definable in $\mathcal{U}$ by Geiger (1968) / BKKR (1969), giving `NP`-completeness via Jeavons (1998, `th:jeavons` in `arXiv:1011.4744v1`) + Schaefer (1978), equivalently Bulatov–Jeavons–Krokhin (2005) **Corollary 7.3** applied to the 2-element subalgebra $(S_{r^*}; \mathrm{Pol}(\mathcal{U})|_{S_{r^*}})$.
3. **`N1` (Closed — `PROOF.md:56–62`):**
   - Explicitly handles self-constraints $f_i(v) = v$, fixed $v$ with terminal-leaf target $c_{j, d'}$, non-reprocessing of terminal constant leaves (guaranteeing $\le |V| + |\mathcal{I}|$ termination), and constant $h|_B$ with terminal-leaf or self-loop targets.
4. **`N2` (Closed — `verify.py:174–200, 533–731`):**
   - Verifies the non-self-dual $\implies \land/\lor$ coordinate-identification argument exhaustively over all 64 idempotent ternary Boolean operations (`56` non-SD + `8` in $SD_2$).
   - Implements the full Theorem 1 Steps 1–3 propagation and multi-sorted translation algorithm end-to-end and verifies 100% agreement with brute-force $\mathrm{CSP}(\mathrm{graph}\; G_0 \cup \mathrm{graph}\; \mathrm{cst}_{D'})$ across 100 random instances (`sat=35, unsat=65`).
   - Verbatim stdout:
     ```text
     PASS: lemma2_identities=OK (incl. 56 non-SD + 8 SD2), lemma3_random_instances=60 (sat=30, unsat=30), thm1_coupled_and_neg_cycle=OK, thm1_e2e_random=100 (sat=35, unsat=65), ast_clean=True
     ```
5. **`N3` & Checksums (Closed — `PROOF.md:134–136`, `TARGET.md:36–37`):**
   - Explicitly handles conflicting-sort (`UNSAT`) and unconstrained (dropped) variables in $\mathrm{CSP}(\mathcal{U}) \le_p \mathrm{CSP}(\mathcal{M}(G_0))$.
   - SHA-256 digests recorded in `TARGET.md:36–37` match `PROOF.md` (`f5174a28`) and `verify.py` (`a459ee61`) verbatim.
