# Independent Blind Audit Report (R1) — `hirsch-mclean-lmcs3730-disjoint-union-fo-undec`

- **Auditor:** `audit-2` (blind R1 audit; `notes/` unread)
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` (corroborated by finite-check sanity verifier `verify.py` and independent clean-room FO AST evaluator)
- **Blocking issues:** `0`
- **Non-blocking notes:** `2` (`N1–N2`)
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-1`; assign Gate 3 novelty check to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `e7a6eb075a47b1ea9446bf4f4c9d91a3e82a126766cd8c0fed4cd7cbcd5ff3df` |
| `PROOF.md` | `93ded8d77c2b8c15f126a98308c8b8e1281469be3fe679487d43e448bf038814` |
| `verify.py` | `df34b1f9cb7eacae75c8198d40ad286283e4a345f9a1a9d7dd6c8af452489e12` |
| Primary VoR PDF (`https://lmcs.episciences.org/3730/pdf`, 31 pp., 506,180 B) | `faa7cb040e4f157e5f6011025b2a95b691b090cd0545ebdc9621c1f6431fd025` |

---

## 2. Primary Source & Statement Fidelity

Verified directly against the downloaded *LMCS* Version of Record PDF (`lmcs3730.pdf`, Vol. **13**(2:10):1–31, 2017, `doi:10.23638/LMCS-13(2:10)2017`, Submitted Dec. 07, 2016, Published Jun. 22, 2017):

- **Problem 7.4 (p. 30):** Verbatim match — *"Consider the set $\Sigma$ of all first-order $\mathcal{L}(J)$-formulas satisfiable over some disjoint-union partial algebras of sets. Is this language decidable and if so, what is its complexity?"*
- **Definitions & conventions:**
  - Definition 2.1 (p. 3): $S \mathbin{\dot{\cup}} T = S \cup T$ if $S \cap T = \emptyset$, else undefined.
  - Definition 2.5 (p. 4): disjoint-union partial algebra of sets ($\sigma = (\mathbin{\dot{\cup}})$) and with zero ($\sigma = (\mathbin{\dot{\cup}}, \emptyset)$); empty partial algebra explicitly allowed (p. 4).
  - Relational language $\mathcal{L}(J)$ (p. 6): classical first-order logic with equality and a single ternary relation symbol $J$, with $J(a, b, c) \iff a \mathbin{\dot{\sqcup}} b = c$ (satisfying single-valuedness (2.1)).
- **Cited results from Hirsch & McLean (2017):**
  - **Proposition 2.9(1) (p. 5):** $\sigma$-representability by sets ($\sigma \subseteq \{\mathbin{\dot{\cup}}, \mathbin{\dot{\setminus}}, \emptyset\}$) is equivalent to $\sigma'$-representability by partial functions (replacing $\mathbin{\dot{\cup}}$ by $\mathbin{\dot{\frown}}$). Matches Section 5 of `PROOF.md`.
  - **Lemma 4.2 (p. 11), Lemma 4.4 (pp. 13–14), Theorem 4.5 (p. 14):** The isomorphic closure $\mathcal{J}$ of disjoint-union partial algebras of sets is axiomatised by $T_{\mathcal{J}} = \{\rho_n : n < \omega\}$, where $\rho_0 = \top$, $\mu_0(V, W) = \bigwedge_{v,v'\in V}\neg\exists c\,J(v,v',c) \land \bigwedge_{v\in V, w\in W} v\neq w$, and $\mu_{n+1}, \rho_{n+1}$ are built primitive-recursively from $\mu_n$ (strictly increasing in syntactic size, so $T_{\mathcal{J}}$ is computable). Also verified Theorem 4.5's proof (including $\rho_3 \implies (2.1)$) and that $\emptyset \models T_{\mathcal{J}}$.
  - **Theorem 7.1 (pp. 29–30):** Determining whether a finite partial $\mathbin{\dot{\sqcup}}$-algebra has a disjoint-union representation is in **NP** (hence decidable).

---

## 3. Line-by-Line Mathematical Audit

1. **Preliminaries (`PROOF.md` §1):**
   - $J^{\mathfrak{A}}(z, z, z) \iff z = \emptyset$ and symmetry $J^{\mathfrak{A}}(a, b, c) \iff J^{\mathfrak{A}}(b, a, c)$ hold in every disjoint-union partial algebra of sets.
   - Semantics for formulas with free variables ($k \ge 1$) and sentences ($k = 0$) over nonempty algebras and over the empty algebra $A = \emptyset$ are clearly specified and consistent across §1 and §4 (both $\exists \alpha : \mathrm{FV}(\psi) \to A$ and $\mathfrak{A} \models \exists \bar{x}\,\psi$ agree for every $k \ge 0$ and every $A$, including $A = \emptyset$).
   - Classical hardness benchmarks $\mathrm{SAT}_{\mathrm{gen}}(\mathcal{L}(R))$ ($\Pi^0_1$-complete, Church 1936 / Kalmár 1936) and $\mathrm{SAT}_{\mathrm{fin}}(\mathcal{L}(R))$ ($\Sigma^0_1$-complete, Trakhtenbrot 1950) are correctly cited and applied.

2. **Lemma 1 (`PROOF.md` §2 — $\mathcal{L}(R)$ to simple graphs $\mathcal{L}(E)$):**
   - **Variable hygiene:** Reserved bound variables $\{p_0, q_0, r_0, r_1, r_2, r_3, r_4\}$ are disjoint from $\{v_i\}$, and $\{q_0, r_0\}$ are disjoint from $\{r_1, r_2, r_3, r_4\}$, so no variable capture occurs (including for $R(v_i, v_i)$ or shadowed bound variables in $\theta$).
   - **($\Leftarrow$):** Straightforward structural induction on subformulas; $\exists p_0\,\mathrm{dom}(p_0)$ guarantees $W_G \neq \emptyset$, and $W_G \subseteq V$ preserves finiteness.
   - **($\Rightarrow$):** Using two pendant leaves $a_w, a'_w$ per $w \in W$ ensures $\deg_G(w) \ge 2$ for every $w \in W$ (even isolated vertices and $|W| = 1$), so the degree-$1$ vertices are precisely $\{a_w, a'_w : w \in W\}$ and $\mathrm{dom}(p)$ defines $W$ identically (for both finite and infinite $W$).
   - **Adversarial check on `rel_{\neq}` without explicit distinctness constraints on $r_1, r_2, r_3, r_4$:** Verified airtight. Irreflexivity of $E$ together with $E(r_1, r_3) \land E(r_1, r_4) \land E(r_3, r_4)$ forces $r_1, r_3, r_4$ pairwise distinct, hence $|N_G(r_1) \setminus W| \ge 2$. Checking every element of $N_G(u) \setminus W$ ($a_u, a'_u$ have $0$; $l_{u,1}, l_{u,2}$ and $t_{w,u}$ have $1$; only $x_{u,w}$ has $3$) uniquely forces $r_1 = x_{u,w}$ for some $(u, w) \in R$ with $w \neq u$ (correctly preserving arc orientation even when $(v, u) \in R$ and $(u, v) \notin R$). Then $r_2 \in \{y_{u,w}, z_{u,w}, t_{u,w}\}$ with $E(r_2, v)$ ($v \in W$) forces $r_2 = t_{u,w}$ and $v = w$, giving $(u, v) \in R$. For $u = v$, the only possible edge inside $N_G(u) \setminus W$ is $\{l_{u,1}, l_{u,2}\}$.

3. **Lemma 2 (`PROOF.md` §3 — simple graphs $\mathcal{L}(E)$ to $\mathcal{L}(J)$):**
   - **Variable hygiene:** Reserved $\{u_0, u_1, u_2, u_3, u_4\}$ are disjoint from $\{v_i\}$; no capture occurs.
   - **Empty / zero behavior:** $\exists u_0\,J(u_0, u_0, u_0)$ excludes the empty algebra and guarantees every model $\mathfrak{A} \in \mathcal{J}$ of $\varphi^*$ belongs to $\mathcal{J}^0$.
   - **($\Leftarrow$):** For any $\mathfrak{A} \in \mathcal{J}$ satisfying $\varphi^*$, $V_{\mathfrak{A}}$ is nonempty ($\exists u_4\,\mathrm{atom}(u_4)$), $\tilde{E}$ is irreflexive ($x \neq y$) and symmetric (from $J(a, b, c) \iff J(b, a, c)$), and $V_{\mathfrak{A}} \subseteq A$ preserves finiteness. Structural induction yields $G_{\mathfrak{A}} \models \varphi$.
   - **($\Rightarrow$):** For any simple graph $G = (V, E)$ (finite or infinite, $V \neq \emptyset$), the tagged base set $X = (\{0\} \times V) \cup (\{1\} \times E)$ prevents accidental set collisions. Restricting to **finite** independent sets $I \subseteq V$ ensures:
     - Claim 2a: $\emptyset = A_\emptyset \in A_G$; if $A_I \cap A_J = \emptyset$ then $I \cap J = \emptyset$ (via tag `0`) and no edge connects $I$ to $J$ (via tag `1`), so $I \cup J$ is a finite independent set and $A_I \cup A_J = A_{I \cup J} \in A_G$; if $G$ is finite then $|A_G| \le 2^{|V|} < \infty$.
     - Claim 2b: $I = \{v \in V : (0, v) \in A_I\}$, giving injectivity.
     - Claim 2c: Every singleton $\{v\}$ is independent (irreflexivity), so $A_{\{v\}} \in A_G$ is an atom; $A_\emptyset$ fails $\neg J(x,x,x)$; every $|I| \ge 2$ splits nontrivially as $A_{\{v\}} \mathbin{\dot{\cup}} A_{I \setminus \{v\}}$.
     - Claim 2d: $v \mapsto A_{\{v\}}$ is a graph isomorphism $G \cong G_{\mathfrak{A}_G}$ (non-adjacent $u \neq v$ form a finite independent set $\{u, v\}$, so $A_{\{u,v\}} \in A_G$ witnesses $\exists u_3\,J(A_{\{u\}}, A_{\{v\}}, u_3)$).

4. **Main Theorem & Section 5 Remark (`PROOF.md` §§4–5):**
   - **Lower bounds:** Composed computable reduction $\theta \mapsto (\theta^\dagger)^*$ establishes $\Pi^0_1$-hardness of $\Sigma, \Sigma^0$ and $\Sigma^0_1$-hardness of $\Sigma_{\mathrm{fin}}, \Sigma^0_{\mathrm{fin}}$ (for both formulas and sentences, with or without the empty algebra).
   - **Upper bound ($\Sigma, \Sigma^0 \in \Pi^0_1$):** $T_{\mathcal{J}} = \{\rho_n : n < \omega\}$ is computable; $T_{\mathcal{J}^0} = T_{\mathcal{J}} \cup \{\exists z\,J(z,z,z)\}$ axiomatises $\mathcal{J}^0$ (both directions verified: under any representation $\theta$, $J^{\mathfrak{A}}(z,z,z) \iff z^\theta = \emptyset$). Over nonempty models, Gödel's completeness theorem applied to $T_{\mathcal{J}} \cup \{\overline{\psi}\}$ puts satisfiability in $\Pi^0_1$; admitting the empty algebra $\emptyset \in \mathcal{J}$ adds a decidable set of sentences, preserving $\Pi^0_1$.
   - **Upper bound ($\Sigma_{\mathrm{fin}}, \Sigma^0_{\mathrm{fin}} \in \Sigma^0_1$):** Enumeration of finite $\mathcal{L}(J)$-structures on $\{0, \dots, n-1\}$ + decidable membership check in $\mathcal{J}$ (and $\mathcal{J}^0$) + finite assignment search and FO evaluation puts both languages in $\Sigma^0_1$.
   - **Section 5 Remark:** Proposition 2.9(1) transfers both completeness results verbatim to domain-disjoint-union partial algebras of partial functions ($\mathbin{\dot{\frown}}$), with or without $\emptyset \in A$. Also verified the parenthetical dual validity statement: $\psi$ is valid over $\mathcal{C}$ iff $\neg\psi \notin \mathrm{SAT}(\mathcal{C})$ (holds for both open formulas and sentences, with or without $A = \emptyset$), yielding $\Sigma^0_1$-completeness (arbitrary) and $\Pi^0_1$-completeness (finite).

---

## 4. Non-Blocking Exposition Notes

- **N1 (`PROOF.md:174`, finite upper bound):** Theorem 7.1 and Lemma 4.2 in Hirsch & McLean (2017) take a finite *partial $\mathbin{\dot{\sqcup}}$-algebra* as input (an $\mathcal{L}(J)$-structure satisfying single-valuedness (2.1)). When enumerating all finite $\mathcal{L}(J)$-structures $\mathfrak{A}$ on $\{0, \dots, n-1\}$, testing $\mathfrak{A} \in \mathcal{J}$ first checks (2.1) (a trivial $O(n^3)$ deterministic check) before invoking Theorem 7.1 or Lemma 4.2 (and for $n = 0$, the empty structure trivially belongs to $\mathcal{J}$). Decidability and NP membership are completely unaffected.
- **N2 (`PROOF.md:23,171`, empty-structure sentence evaluation):** Saying sentences on $A = \emptyset$ "evaluate bottom-up with $\forall x\,\chi \mapsto \top$ and $\exists x\,\chi \mapsto \bot$" is slightly compressed because atomic subformulas have free variables and no truth value in $\emptyset$; more precisely, one replaces every outermost quantified subformula $\forall x\,\chi \mapsto \top$ and $\exists x\,\chi \mapsto \bot$ (leaving a ground Boolean combination, since $\mathcal{L}(J)$ has no constants or $0$-ary predicates) and evaluates the resulting Boolean formula. Decidability and truth values are completely unaffected.

---

## 5. Verification Execution & Clean-Room Checks

1. **Provided finite sanity verifier:**
   - Command: `.venv/bin/python -B -W error -u targets/hirsch-mclean-lmcs3730-disjoint-union-fo-undec/verify.py`
   - Exit status: `0`
   - Verbatim stdout:
     ```text
     AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'RShift', 'Sub'] augops=['Add', 'BitOr', 'BitXor'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3661
     LEMMA1_DIGRAPH_TO_GRAPH_OK n=1..3 total=530
     LEMMA2_GRAPH_TO_ALGEBRA_OK graphs=17 total_alg_elems=1660
     LEMMA2_CONVERSE_BASE3_OK with_zero=68 no_zero=68 phi_star_prefix=67
     PROP29_PARTIAL_FUNCTIONS_OK cases=2
     ALL_CHECKS_PASSED
     ```
   - Code audit: pure integer arithmetic, zero floats/complex/division, `eval_dom_mask` / `eval_rel_mask` / `extract_graph_from_j` faithfully implement the exact FO formulas of `PROOF.md`, and `TARGET.md` + `PROOF.md` properly disclaim `verify.py` as a finite-check sanity verifier only.

2. **Independent clean-room FO AST evaluator (auditor script):**
   - Built a recursive first-order AST semantics evaluator directly from the literal formulas in `PROOF.md` (with no distinctness shortcut in `rel_{\neq}`).
   - Verified Lemma 1 exhaustively on all `18` directed graphs on $n \in \{1, 2\}$ across `7` $\mathcal{L}(R)$-sentences (including loops, asymmetric arcs, transitivity, and variable shadowing), verified full end-to-end $(\theta^\dagger)^*$ evaluation on $\mathfrak{A}_{G_{(W, R)}}$ for $n = 1$ (loop and non-loop) and on the empty structure $\emptyset$, and verified Lemma 2's converse on a non-$\mathfrak{A}_G$ disjoint-union partial algebra on a $4$-element base set (both with and without $\emptyset$).
   - Output: `CLEANROOM_FO_AST_PASS l1=18 e2e_n1=2 sentences=7 custom_converse_ok=True` (exit `0`).
