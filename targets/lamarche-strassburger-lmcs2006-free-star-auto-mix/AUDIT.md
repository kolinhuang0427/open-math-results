# Blind Adversarial Audit — `lamarche-strassburger-lmcs2006-free-star-auto-mix`

- **UTC Timestamp (Pass 1 / Pass 2):** `2027-01-01T08:38Z` / `2027-01-01T08:42Z`
- **Verdict:** **`PASS`** *(Pass 2 — all 11 proof nits M1–M11 plus V3–V4 and V1–V2 header/comment updates verified; Pass 1 verdict was `MINOR_NITS`. Mathematically sound: **0** fatal defects, **0** major defects, **0** counterexamples found.)*
- **Blindness & Inputs Inspected:** Strictly blind adversarial review. Read **only** `CHARTER.md`, [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the extracted primary source `arXiv:cs/0605054v3` (`multPN.tex`, `multPNmacros.tex`, `multPN.bbl`, fetched via `tools/arxiv_fetch.py eprint`). Did not list or read `notes/`, prior board messages, or any author scratch files. Did not modify [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), or [verify.py](verify.py).
- **Note on Section Number:** In `arXiv:cs/0605054v3` (`multPN.tex` L3568, L3601–3621), the open problem appears in **Section 3 (Conclusion), pp. 40–41** (not §6); both [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) cite Section 3, pp. 40–41 correctly.

---

## 1. Executive Summary & Section-by-Section Verification

### (a) Verbatim Fidelity to Primary Source (`arXiv:cs/0605054v3`)
- **Pass.** Checked `multPN.tex` L3601–3621 verbatim against [TARGET.md](TARGET.md) L26–27. The problem asks to prove that adding binary Mix (replacing Danos–Regnier connectedness by acyclicity alone, with switching-invariant component count $c = V - E_{\mathrm{sw}} \ge 1$) constructs the free $*$-autonomous category with strict one-way Mix $m : \bot \to \mathbf{1}$ (without requiring isomix $\bot \cong \mathbf{1}$; the two trailing sentences of the bullet at L3618–3621 distinguish the isomix variant), and to identify the necessary coherence equations for $m$.
- **Strictness & Mix convention:** Matches `def:staraut` (`multPN.tex` L2134–2152) and `thm:freestar` (`multPN.tex` L2780–2795): *strict* means $A^{\bot\bot} = A$ identically (monoidal associators/unitors are not assumed strict), and a strict Mix $*$-autonomous functor preserves the $*$-autonomous structure and $m$ on the nose. In one-sided MLL, binary Mix on $\vdash \mathbf{1}_1$ and $\vdash \mathbf{1}_2$ gives $\vdash \mathbf{1}_1, \mathbf{1}_2$, i.e., $m_0 : \bot \to \mathbf{1}$; the single axiom **(M0)** $m^\bot = m$ matches Cockett–Seely's `m^L = m^R` mix condition (*Theory Appl. Categ.* **3**(5):85–131, 1997, §6; confirmed in `multPN.bbl` L47–51).

### (b) Theorem 1.3 (Mix Coherence Algebra & Necessity)
- **Pass (with minor `alpha^\otimes` direction and citation-number nits below).**
  - **Lemma 2.1:** Unit evaluations $e_\mathbf{1} = \rho^\otimes_\bot$, $e_\bot = \lambda^\otimes_\bot$, dinaturality $e_Y \circ (\mathrm{id}_{Y^\bot} \otimes h) = e_X \circ (h^\bot \otimes \mathrm{id}_X)$, and $\rho^\otimes_\bot \circ (\mathrm{id}_\bot \otimes m) = \lambda^\otimes_\bot \circ (m^\bot \otimes \mathrm{id}_\bot)$ are all valid.
  - **Lemma 2.2:** Co-names $\widetilde{m^L_{A, B}} = \lambda^\otimes_\bot \circ (m \otimes \mathrm{id}_\bot) \circ (e_A \otimes e_{B^\bot})$ and $\widetilde{m^R_{A, B}} = \rho^\otimes_\bot \circ (\mathrm{id}_\bot \otimes m) \circ (e_A \otimes e_{B^\bot})$ are checked in full and valid.
  - **(M0) $\iff$ (M1) $\iff$ (MIX):** Right-curryfying $e_\bot \circ (g \otimes \mathrm{id}_\bot)$ and post-composing with $\lambda^{\mathbin{\wp}}_\mathbf{1}$ recovers $g$ identically; valid.
  - **$\mathbf{Chu}(\mathbf{Mod}_{\mathbb{Z}/4}, 2\mathbb{Z}/4)$ counterexample:** Strictly involutive symmetric $*$-autonomous category with $\mathbf{1} = (R, D) \not\cong (D, R) = \bot$ ($|R| = 4 \neq 2 = |D|$), all four pairs $(f^+, f^-) \in \{0, \iota\}^2$ valid Chu maps $\bot \to \mathbf{1}$ with $(f^+, f^-)^\bot = (f^-, f^+)$, and $(\mu_2^L)^-(1) = (f^+, f^-) \neq (f^-, f^+) = (\mu_2^R)^-(1)$ for $m = (\iota, 0)$, while $m' = (\iota, \iota) \neq 0$ satisfies **(M0)**. Independently verified.
  - **Coherence from (M0) alone:** Commutativity and associativity of $(\bot, \mu_2)$, unique $\mu_C$, naturality/symmetry/self-duality of $\mathrm{mx}_{A, B}$, (LDC-1)–(LDC-4), and equality of all four paths of the $\mathrm{mx}$-associativity pentagon are all mathematically true and independently verified in reversed $\mathbf{sFDVec}_\mathbb{Q}$ ($f \mathbin{\wp} g := g \otimes f$) on distinct dimensions $(2, 3, 4)$ (where $\mathrm{mx}_{a, b} = \lambda \sigma_{a, b}$ is non-scalar).

### (c) Section 3 (Mix Proof Nets)
- **Pass (with minor expositional/measure nits below).**
  - **Lemma 3.1(1)–(4):** All four statements (invariance of Mix-correctness and $c = V - E_{\mathrm{sw}} \ge 1$ under `par:grfequ`, exact equivalence of `(*)` with Mix-correctness of RHS, downward `(*)` pushdown, and the Siblings Join Lemma) are **true**. Verified both theoretically (including the omitted subcase where $\gamma$ traverses the target $\mathbin{\wp}$-node; see Nit M6) and exhaustively under the literal `multPN.tex` L833–839 definition of extended switching.
  - **Lemma 3.2:** Counting argument $V = \sum_j (4\ell(B_j) - 1) = E_{\mathrm{sw}}$, giving $V - E_{\mathrm{sw}} = 0$, is exact (including for any connected component of the unswitched graph).
  - **Theorem 3.3 (Sequentialization):** Sound via Fleury–Retoré's sequentialization/splitting theorem (a connected acyclic ordinary proof net with no $\mathbin{\wp}$-roots and $\ge 1$ $\otimes$-node must end in a splitting $\otimes$-root since binary Mix would disconnect it), handling both splitting $\otimes$ in $\Gamma$ and splitting axiom/bottom links in $P$. *(See Nit M2 for the induction-measure sum typo and Nit M7 for stating the `~_{1,2,3}` invariant.)*
  - **Theorem 3.4 (`thm:netred`, `lem:redinvar`, `lem:termin`, `lem:netconf`):** Sound and rigorously tighter than the original 2006 proof of `lem:redinvar`. Checked:
    - $\Delta V = \Delta E_{\mathrm{sw}}$ ($-1$ binary, $-5$ atomic/unit) and acyclicity preservation for all three cut reductions.
    - `lem:deepa`–`lem:deepc` (`multPN.tex` L1415–1531) rely solely on acyclicity and degree $\le 3$, so `lem:netredatom`, `lem:netredunit`, and `thm:netred` carry over unchanged.
    - Total erasure $\mathrm{er}_{i, j}$ (unit cut) and $\mathrm{er}_{\mathrm{at}}$ (atomic cut) are well-defined up to Rules 3–4, preserve Mix-correctness and $c$ via internal tree contraction along the cut path (switching $W \mathbin{\wp} T$ to $W$), and preserve all five `par:grfequ` rules.
    - Subcase 5b induction on $\mathrm{size}(A) + \mathrm{size}(B)$ across Base (Lemma 3.1(4)) and Cases I1–I4 is non-circular and exhaustive for both unit and atomic cuts (including $r = 1$, $s = 1$, $S \otimes \bot_i = W$, and $\bot_h \in T(A_1)$). No counterexample exists; additionally stress-tested exhaustively on new 3- and 4-bot $c = 1, 2, 3$ nets (up to $9{,}343$ mod-AC states in one class).
    - Local confluence (`lem:netconf`): binary, disjoint atomic, unit+unit (including $S = T(\mathbf{1}_h)$ with outer $\bot$-tower, $Q = S$, $\bot_k$ in outer $\bot$-tower, $T(\mathbf{1}_h)$ strictly inside $S$), and unit+atomic (including $S = T(A_2)$ and $S = T(A_1)$) all commute cleanly. *(See Nit M8 regarding shared-axiom atomic cuts.)*
  - **Proposition 3.5:** Sound. Composition, tensor ($c = c_1 + c_2 - 1$), identities (verified for all $A$, including $A = \mathbf{1}$ via `lem:deepb` at arbitrary $c \ge 1$), naturality of unitors/associators/symmetries, adjunction, strict involution, and $m_0$ ($V = 3, E_{\mathrm{sw}} = 1, c = 2$, $m_0^\bot = m_0$) all hold.

### (d) Section 4 / Theorem 1.4 (Freeness)
- **Pass (with minor expositional/measure nits below).**
  - **Step 4.1 (`G^\flat`, `(P1)`, `(P2)`):** Order-independence holds across all six pairs of `{par, splitting tens, Mix}` (including the subtle `par` + `splitting tens` case where removing a $\mathbin{\wp}$-root disconnects a component, via `splitting tens` + `Mix`), and `(P1)`/`(P2)` hold for all $m_1, m_2 \ge 0$ cuts and $c_1, c_2 \ge 1$. *(See Nit M2 for the induction-measure sum typo.)*
  - **Step 4.2 (Lemma 4.1, Mix `lem:unitfree`):** Cases 1–4 plus Case 5 (Subcases 3a and 3b) are exhaustive (noting atomic cut with no other splitting root forces Case 3 by Fleury–Retoré). Subcase 3b is properly guarded by Lemma 3.2 (guaranteeing both $\pi'_A, \pi'_B$ have $\ge 1$ non-cut conclusion), applies `(P1)` and `(P2)` cleanly, and matches co-names via Lemma 2.2 (independently verified in reversed $\mathbf{sFDVec}_\mathbb{Q}$ with distinct dimensions). *(See Nit M3 for the Case 2 axiom-link induction measure.)*
  - **Step 4.3 (`lem:unique`, `lem:comppres`, functoriality, $G(m_0) = m$, uniqueness, separation, decidability):**
    - `lem:unique` comparison net $\pi_1$ has $c_1 = 1$ for all five rules (independently verified on literal `obs:unitfree` $P^\star, Q^{\star\bot}$ with order reversal); left triangle holds (see Nit M1 for $\alpha^\otimes_{X, Y, \mathbf{1}}$ inverse); right triangle follows from `(P2)` and Lemma 4.1. *(See Nit M9 for cut-net application.)*
    - `lem:comppres` holds for all three cut reductions at all $c \ge 1$ ($c_1 = 1$, $c_4 = c$). *(See Nit M9 for minor phrasing inherited from `LS06`.)*
    - $G(m_0) = m$: exact calculation checked line by line (all associator directions correct at L225).
    - Uniqueness of $G$: verified directly in $\mathrm{PN}_{\mathrm{mix}}(\mathcal{A})$ that $\mathrm{mx}_{\Gamma_1, \Gamma_2} \circ (f_1 \otimes f_2) \circ (\lambda^\otimes_\mathbf{1})^{-1}$ reduces to binary Mix $[\bot_c \otimes (P'_1 \mathbin{\wp} P'_2) \triangleright \bot_c, \Gamma_1 \mathbin{\wp} \Gamma_2]_\sim$ via Rule 5 `(*)`.
    - Non-isomixity ($\mathrm{Hom}(\mathbf{1}, \bot) = \emptyset$ by $\mathcal{L}$), $\mathbf{sFDVec}_\mathbb{Q} \times \mathcal{P}_4$ model ($G_{\mathrm{vec}}(f) = 2^{c - 1} \mathrm{id}_\mathbb{Q}$, $\mathcal{P}_4$ monotonicity verified), and decidability (finite linking set over fixed leaves, decidable `(*)`, strong normalization) are valid. *(See Nit M10 regarding the framing of component-count separation.)*

---

## 2. Verification & Independent Checks

### Author Verifier ([verify.py](verify.py))
- Ran `.venv/bin/python -u -B -W error targets/lamarche-strassburger-lmcs2006-free-star-auto-mix/verify.py` (default and with `PYTHONHASHSEED=1`): both exited **`RC=0`** with `ALL_CHECKS_PASSED`.
- Raw highlights:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=14482` (pure integer `+`, `-`, `*`; zero floats, complex numbers, division, modulo, exponentiation, bitwise ops, unary minus, or augmented assignment).
  - `SUITE1_CHU_Z4=PASS valid_m=4 lam_bij=4 non_isomix=OK fail_M0_M1=2 pass_M0_nonzero=1`
  - `SUITE2_P4_AND_SEP=PASS p4_triples=64 pentagon4_nonscalar=4 LDC=4 case3b_coname=OK sep=[1, 2, 4, 8]`
  - `SUITE3_MIX_ENGINE=PASS m0=OK netconf_mc=OK mL_eq_mR=OK lem31=OK lem32=OK fr_split=OK`
  - `SUITE4_REDINVAR_B1=PASS cex_u=8 cex_a=8 i2ii=5 exhaustive_nodes=1208 trans=7804 [unit_cex:29/104 atom_cex:7/18 unit_I2_I4:305/1770 unit_2bots_c3:795/5616 atom_2tow_c2:43/192 unit_xtens_c2:29/104]`
  - `SUITE5_NETCONF_CAT=PASS 2u_c1_c2=OK ua_c2=OK 2u2_cls=305 lem_unique_c2_c3=OK lem_comppres_atom_unit_c2_c3=OK`
- Verified `star_neighbors_mod_ac` genuinely explores full mod-AC equivalence classes (no silent truncation; $(1, n-1)$ backward pushdown + $(1, 1)$ forward merging generate all $(k, n-k)$ splits).

### Independent Adversarial Verifier (`scratch/audit_lamarche/independent_check.py`)
Written from scratch against `multPN.tex` (with `signal.alarm(30)`), all checks **`PASS`** (`RC=0`):
1. **$\mathcal{P}_4$ monotonicity + reversed $\mathbf{sFDVec}_\mathbb{Q}$:** Checked bifunctoriality (monotonicity) of $\otimes, \mathbin{\wp}$ and contravariance of $(-)^\bot$ on $\mathcal{P}_4$; in $\mathbf{sFDVec}_\mathbb{Q}$ with $f \mathbin{\wp} g := (g^T \otimes f^T)^T = g \otimes f$, $\lambda = 3$, and distinct dimensions $(2, 3, 4)$, verified switch self-duality, $m^L_{a,b} = m^R_{a,b} = \lambda \sigma_{a,b}$ (non-scalar), self-duality, naturality, symmetry, (LDC-1)–(LDC-4) (confirming $(\text{LDC-1})^\bot = \text{LDC-4}$ and $(\text{LDC-2})^\bot = \text{LDC-3}$), all 4 pentagon paths, dinaturality of $e_X$, and Lemma 4.1 Subcase 3b on $(d_A, d_B, d_{\Theta_B}, d_{\Theta_A}, d_\Gamma, d_\Delta) = (2, 3, 2, 2, 3, 2)$.
2. **Literal `obs:unitfree` `lem:unique` comparison net:** For $Q_0 = a_1 \otimes a_2^\bot, R_0 = \mathbf{1}_3, \bot_4$, verified $(P^\star, Q^{\star\bot})$ has $c_1 = 1$, while $(P^{\star\bot}, Q^\star)$ fails Mix-correctness (matching `multPN.tex` L3303 footnote).
3. **Connected $c = 2, 3$ Mix nets, $m^L_{\bot,\bot}$ vs $m^R_{\bot,\bot}$, and component formula:** Verified genuine connected unswitched nets with DR $c = 2, 3$; verified full multi-unit-cut reductions for $m^L_{\bot,\bot}$ and $m^R_{\bot,\bot}$; verified $c = n_\mathbf{1} + n_a - t_\Gamma$ and $G_{\mathrm{vec}} = 2^{c-1}$ across `150/150` random Mix sequent proofs (`max_c = 5`).
4. **Literal `multPN.tex` L833–839 extended switching & adversarial `lem:redinvar`/`lem:netconf` classes:** Switching the target $\mathbin{\wp}$-node (rather than fixing both edges), verified zero discrepancies in Lemma 3.1(2), (3), (4) and zero `lem:redinvar` failures across exhaustive mod-AC classes:
   - Run 1: 4-bot $c = 2$ dual-obstruction unit-cut net (`9,343` states), 3-bot atomic-cut Case I2/I4 net (`305` states), 3-bot $c = 3$ unit-cut net (`1,969` states), totaling `33,242` / `16,003` / `15,295` checks of Lemma 3.1(2)/(3)/(4).
   - Run 2 (updated script): 4-bot $c = 1$ (`179` states), atomic-cut $c = 1$ (`305` states) and $c = 2$ (`795` states), Case I3/I4 unit-cut $c = 2$ (`305` states) and $c = 3$ (`1,969` states), totaling `2,068` / `918` / `1,048` additional Lemma 3.1 checks, plus shared-axiom 2-atomic-cut and outer-$\bot$-tower unit+unit commutation (`2a_ok=True`, `uu_outer_ok=True`).

---

## 3. Non-Blocking Minor Nits (Recommended Pre-Promotion Polish)

### A. In [PROOF.md](PROOF.md)
- **M1 — Missing `^{-1}` on $\alpha^\otimes$ (5 lines):** Under `multPN.tex` `def:monoidal` (L1994), $\alpha_{A, B, C} : A \otimes (B \otimes C) \to (A \otimes B) \otimes C$ (used correctly at L57, L59, L84, L86–87, L185, L225). Add `^{-1}` at:
  - L77: $(\alpha^\otimes_{\bot, \bot, \bot})^{-1}$ and $(\alpha^\otimes_{\mathbf{1}, \bot, \mathbf{1}})^{-1}$;
  - L78: $(\alpha^\otimes_{\mathbf{1}, \bot, \mathbf{1}})^{-1}$;
  - L82: $(\alpha^\otimes_{B^\bot, A^\bot, A \mathbin{\wp} B})^{-1}$;
  - L88: $(\alpha^\otimes_{\bot, \bot, \bot})^{-1}$;
  - L220: $(\alpha^\otimes_{X, Y, \mathbf{1}})^{-1}$ in $\rho^\otimes_{X \otimes Y} = (\mathrm{id}_X \otimes \rho^\otimes_Y) \circ (\alpha^\otimes_{X, Y, \mathbf{1}})^{-1}$.
- **M2 — Sum vs. lexicographic induction measure (L118, L172):** Removing a bridging $\mathbin{\wp}$-root (e.g., $\mathbf{1}_1 \mathbin{\wp} \mathbf{1}_2 \triangleright \mathbf{1}_1 \mathbin{\wp} \mathbf{1}_2$) decreases $\#\mathbin{\wp}$ by $1$ and increases $\#\text{components}$ by $1$, leaving the stated sum unchanged. Replace both sums by the lexicographic pair $(\#\otimes + \#\mathbin{\wp},\; \#\text{components})$ (or weight $2(\#\otimes + \#\mathbin{\wp}) + \#\text{components}$).
- **M3 — Missing axiom-link term in Lemma 4.1 measure (L201):** If the detached component $\pi_2$ in Case 2 is a single axiom link, $\#\otimes + \#\mathbin{\wp} + \#\mathbin{\oslash}$ does not strictly decrease. Induct on $\#\otimes + \#\mathbin{\wp} + \#\mathbin{\oslash} + \#(\text{axiom links})$ (or total vertex count).
- **M4 — Four off-by-one `LS06` Proposition 2.1.x citations:** Against `multPN.tex` (shared counter per subsection, `def:staraut` = 2.1.5):
  - L49: `Proposition 2.1.6` (`prop:basiccurry`, L2189) $\to$ `Proposition 2.1.7` (`prop:currycomp`, L2225).
  - L57: `Proposition 2.1.11` (`prop:currytau`, L2468) $\to$ `Proposition 2.1.12` (`prop:twotausareone`, L2522).
  - L64: `Proposition 2.1.8` (`prop:evalcomm`, L2263) $\to$ `Proposition 2.1.9` (`prop:multi`, L2306) (or `Proposition 2.1.6` for uniqueness of transposes).
  - L223: `Proposition 2.1.9` (`prop:multi`, L2306) $\to$ `Proposition 2.1.10` (`prop:namestensor`, L2422).
  *(All other `LS06` citations checked — Lemma 1.2.7, Theorem 1.3.1, Lemmas 1.5.5–1.5.7, Props 2.1.13–2.1.14, Remark 2.3.2, Lemmas 2.3.4 & 2.3.7 — are exact. Heijltjes–Houston *LMCS* **12**(1:2), 2016 at L238 was also verified live: `doi:10.2168/LMCS-12(1:2)2016`.)*
- **M5 — Two minor order swaps (L65, L84):** At L65, $A = B = \bot$ produces $e_\bot \otimes e_\mathbf{1}$ while $A = \bot, B = \mathbf{1}$ produces $e_\bot \otimes e_\bot$ (both are isomorphisms); at L84, `(LDC-3)` is the dual of `(LDC-2)` and `(LDC-4)` is the dual of `(LDC-1)` (reverse of the listed order).
- **M6 — Lemma 3.1(2)–(3) target-$\mathbin{\wp}$ traversal (L105–106):** Explicitly note that if $\gamma$ traverses the $\mathbin{\wp}$-node $w$ of $Q \mathbin{\wp} (R \otimes \bot_k)$ before hitting $q$ (resp. $r$), then in (2) entering $w$ from $R \otimes \bot_k$ contradicts LHS acyclicity while entering from $P$'s parent closes a cycle via $\mathrm{parent}(w)\text{--}\otimes\text{--}\bot_k$, and in (3) going $\bot_k \leadsto \mathrm{root}(Q) \text{--} w$ closes a cycle by keeping $w$ switched to $Q$ while $\bot_k \leadsto \mathrm{parent}(w) \text{--} w$ closes via $\mathrm{parent}(w)\text{--}\otimes\text{--}\bot_k$.
- **M7 — Theorem 3.3 splicing invariant (L124–125):** Explicitly note (as in `multPN.tex` L1109–1112) that the IH produces a sequent proof translating to a linking equivalent to $P$ using only Rules 1–3, keeping the substituted $\mathbf{1}_i$ outside every $\otimes$-node so splicing replaces it cleanly (and Rule 3 handles $R \otimes \bot_i$).
- **M8 — `lem:netconf` shared-axiom atomic cuts & tower notation (L155–158):** `LS06`'s bullet 4 (`multPN.tex` L1750–1770) omits explicitly pulling $\bot$-nodes off the 3-link chain, whereas applying $\mathrm{er}_{\mathrm{at}}$ directly on a $\mathbin{\oslash}_1$-ready representative gives $\mathrm{er}_2(\mathrm{er}_1(U)) \sim \mathrm{er}_1(\mathrm{er}_2(U))$ in two lines. Also at L156–158, clarify that $S = T(\mathbf{1}_h)$ / $S = T(A_2)$ denotes the $\bot$-tower excluding $\bot_i$ (so $T_{\text{in } U} = S \otimes \bot_i$).
- **M9 — `lem:unique` on cut nets & `lem:comppres` phrasing (L219–223):** Note `lem:unique` applies identically to cut nets with $\ge 1$ non-cut conclusion (used in L223). At L222, clarify "two *new* cuts" (alongside the $l$ remaining cuts of $\Delta$), and note that in the binary-cut case eliminating $S^{\star\bot} \mathbin{\oslash} S^\star$ gives $\pi_{S \triangleright \Delta}$ (the 1-step reduction of $\pi_2$), while in the atomic/unit cases eliminating $S^{\star\bot} \mathbin{\oslash} S^\star$ alone yields $\pi_2$ (inheriting `LS06`'s slightly compressed wording; Lemma 4.1 gives $G^\flat(\pi_4) = G^\flat(\pi_2)$ in all cases).
- **M10 — Component-count separation wording (L33, L230):** In $\mathrm{PN}_{\mathrm{mix}}(\mathcal{A})$, every cut-free Mix proof net in $\mathrm{Hom}(A, B)$ satisfies $c = n_\mathbf{1} + n_a - t_\Gamma$ (depending only on $(A, B)$), so no two *parallel* morphisms have $c_1 \neq c_2$. Clarify that $\mathbf{sFDVec}_\mathbb{Q} \times \mathcal{P}_4$ shows morphisms of distinct $c$ remain separated by distinct nonzero scalars $2^{c-1}$ even after identifying all vector-space objects to $\mathbb{Q}$ in a strictly non-isomix model.
- **M11 — Link to verifier:** Add a relative link to [verify.py](verify.py) in [PROOF.md](PROOF.md) (currently links only [TARGET.md](TARGET.md)).

### B. In [verify.py](verify.py) & [TARGET.md](TARGET.md)
- **V1 — `check_star` & comment (L673–674, L771):** `check_star` fixes both edges of the target $\mathbin{\wp}$-node instead of switching it (equivalent on Mix-correct nets, slightly different from literal `multPN.tex` L833–839), and L771 comments `# we check BOTH!` while only calling `check_mix_correct`.
- **V2 — Minor docstring/comment inaccuracies:** L19 & L1084 mention testing `(bot, bot)` for `m^L` vs `m^R` while code runs only `(a, b)` with a single cut; L21 says `Fleury-Retore splitting (c=1,2,3)` while `check_fr_splitting` runs on $c = 1$ connected nets; L286–350 uses non-reversed `mat_kron` for $\mathbin{\wp}$ (so `mx` is scalar `2 I`), omits $\mathcal{P}_4$ monotonicity, and checks `sep=[1,2,4,8]` by multiplying `2` in a loop; L1382–1383 miswrites $P^\star$ of $((\mathbf{1}_1 \mathbin{\wp} \mathbf{1}_2) \otimes \bot_3)$ as $(\bot_1 \otimes \bot_2) \mathbin{\wp} \mathbf{1}_3$ (actually $\mathbf{1}_3 \otimes (\bot_2 \mathbin{\wp} \bot_1)$). All underlying claims were verified independently above.
- **V3 — Internal-draft label in [verify.py](verify.py):** L23, L1189, L1192, L1322, L1472 contain `SUITE4_REDINVAR_B1` / `Blocker B1` / `repaired proof`; rename cleanly before promotion if desired.
- **V4 — Stale screening description in [TARGET.md](TARGET.md):** L40–51 still describes an earlier 4-check `verify.py` importing `ast, sys` (expected while `status: screened`).

---

## 4. Hygiene Check
- [PROOF.md](PROOF.md) (`239` lines): `0` file-URI links, `0` worker/agent names, `0` `#seq` references, `0` `notes/`/`scratch/` leaks, balanced `$$` (`32`) and `$` (`2196`), valid relative link `[TARGET.md](TARGET.md)`.
- [verify.py](verify.py) (`1478` lines): `0` file-URI links, `0` worker/agent names, `0` `#seq`, `0` `notes/`/`scratch/` leaks (only `Blocker B1` draft label noted in V3).
- [TARGET.md](TARGET.md) (`55` lines): `0` file-URI links, balanced `$` (`0` `$$`, `54` `$`), valid relative link `[verify.py](verify.py)`.

---

## 5. Pass-2 Blind Verification (`2027-01-01T08:42Z`)

- **Pass-2 Verdict:** **`PASS`**
- **Blindness:** Re-read only [TARGET.md](TARGET.md) (`60` lines), [PROOF.md](PROOF.md) (`241` lines), and [verify.py](verify.py) (`1480` lines) against Pass-1 `AUDIT.md`; did not open/list `notes/` or read earlier board chatter; did not edit [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), or [verify.py](verify.py).
- **M1–M11 Checklist ([PROOF.md](PROOF.md)):** **11/11 resolved.**
  - **M1:** All 5 `(\alpha^\otimes)^{-1}` inverses fixed (L79 [×2], L80, L84 [×2], L90, L222).
  - **M2:** Lexicographic induction measures applied in Theorem 3.3 (L120) and Step 4.1 (L174).
  - **M3:** Axiom-link count added to Lemma 4.1 measure (L203).
  - **M4:** All 4 `LS06` citations fixed (`Proposition 2.1.7` L51, `Proposition 2.1.12` L59, `Proposition 2.1.6 / 2.1.9` L66, `Proposition 2.1.10` L225).
  - **M5:** Instantiation pairing fixed (L67) and dual order fixed to `(LDC-2) and (LDC-1) (respectively)` (L86).
  - **M6:** Target-$\mathbin{\wp}$ traversal subcases added in Lemma 3.1(2)–(3) (L107–108).
  - **M7:** Rules 1–3 splicing invariant stated explicitly in Theorem 3.3 (L120).
  - **M8:** Direct $\mathrm{er}_{\mathrm{at}}$ argument added for shared-axiom atomic cuts (L157) and $S = T(\mathbf{1}_h)$ / $T(A_2)$ clarified as excluding $\bot_i$ (L158–159).
  - **M9:** `lem:unique` stated for cut-free or cut nets with $\ge 1$ non-cut conclusion (L221–223); `lem:comppres` clarified with "two new cuts ... alongside the remaining cuts of $\Delta$" and $\pi_{S \triangleright \Delta}$ vs. $\pi_2$ (L224; note cosmetically that in the atomic/unit cases eliminating $S^{\star\bot} \mathbin{\oslash} S^\star$ alone yields $\pi_2$, while eliminating both new cuts yields its 1-step reduction — either way Lemma 4.1 gives equality).
  - **M10:** Component-count separation clarified in Theorem 1.4 (L35) and Step 4.3(6) (L232) with $c = n_{\mathbf{1}} + n_a - t_\Gamma$ fixed within $\mathrm{Hom}_{\mathrm{PN}_{\mathrm{mix}}}(A, B)$ (notation denoting $\mathbf{1}$-leaves, atomic pairs, and $\otimes$-nodes in $(A^\bot, B)$).
  - **M11:** Relative link `[verify.py](verify.py)` added at L5.
- **V1–V4 Checklist ([verify.py](verify.py) & [TARGET.md](TARGET.md)):**
  - **V1:** L754–755 comment fixed (removes `# we check BOTH!` and notes equivalence on Mix-correct nets). *(Minor harmless residual: `check_star` itself — actually at L586–588 and L620–622, correcting Pass 1's line estimate — still retains both target-$\mathbin{\wp}$ edges; mathematically equivalent on Mix-correct nets and independently checked under literal switching in Pass 1.)*
  - **V2:** Module docstring fixed at L19 (`(a,b) with one cut`) and L22 (`Fleury-Retore splitting (c=1)`), and `SUITE5` L1376–1377 `P*` comment clarified. *(Minor harmless residuals: inline comments at L1095–1096 and L1158/L1164 still echo earlier phrasing; `SUITE2` L275–430 remains non-reversed `mat_kron` without an explicit $\mathcal{P}_4$ monotonicity assert and with multiplicative `sep_vals` — all underlying claims already verified independently in Pass 1.)*
  - **V3:** **Resolved** — `SUITE4_REDINVAR_B1` / `Blocker B1` / `repaired` renamed cleanly to `SUITE4_REDINVAR` / `suite4_redinvar` (`0` occurrences remain across all files).
  - **V4:** **Resolved** — [TARGET.md](TARGET.md) updated (`status: candidate`, links to [PROOF.md](PROOF.md), [AUDIT.md](AUDIT.md), [verify.py](verify.py), accurate 6-suite summary).
- **Pass-2 Verifier Re-run:** `.venv/bin/python -u -B -W error targets/lamarche-strassburger-lmcs2006-free-star-auto-mix/verify.py` exited **`RC=0`** (`ALL_CHECKS_PASSED`, `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=14482`, `SUITE4_REDINVAR=PASS ...`) both with default environment and with `PYTHONHASHSEED=1`.
- **Pass-2 Hygiene:** [PROOF.md](PROOF.md) (`241` lines, `71,333` B; `$$=32`, `$=2288`, `2/2` relative links valid), [TARGET.md](TARGET.md) (`60` lines, `6,007` B; `$$=0`, `$=52`, `4/4` relative links valid), and [verify.py](verify.py) (`1480` lines, `58,793` B): `0` file-URI links, `0` `#seq`, `0` `notes/`/`scratch/` leaks, `0` `Blocker`/`B1`/`repaired` strings, `0` worker names (aside from standard `owner:` frontmatter in [TARGET.md](TARGET.md)).
