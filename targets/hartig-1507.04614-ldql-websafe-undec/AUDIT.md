# Independent Blind Pro Audit: `hartig-1507.04614-ldql-websafe-undec`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, strict blind Pro Round 1)
- **Target:** `targets/hartig-1507.04614-ldql-websafe-undec` — Undecidability ($\Pi^0_1$-Hardness) of Web-Safeness for LDQL Queries, Section 4 (`safeness.tex:L24–35, L285–287`) of Olaf Hartig and Jorge Pérez, *LDQL: A Query Language for the Web of Linked Data (Extended Version)* (`arXiv:1507.04614v2`, 19 Jul 2015; *ISWC 2015*, LNCS 9366, pp. 73–91; *J. Web Semantics* **41**:9–29, 2016).
- **Verdict:** **PASS**
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/hartig-1507.04614-ldql-websafe-undec/verify.py` (exit `0`, zero warnings, zero floats/divisions/powers)
- **Strict Blindness Receipt:** Audited strictly against the cached primary source (`tools/.arxiv_cache/eprint/1507.04614.src`, unpacked to scratch), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read `notes/` or prior author board posts, and did **not** modify `TARGET.md`, `PROOF.md`, or `verify.py`.

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/hartig-1507.04614-ldql-websafe-undec/TARGET.md` | `4222ed03663b8f87ea9241cadd107ea34f5fd7a050a8dac3e9e07442ff6669e8` |
| `targets/hartig-1507.04614-ldql-websafe-undec/PROOF.md` | `32dd9fb681a62c2dde550927fc6897a0621537fbb20cb841a9c9885f6a8d9ee1` |
| `targets/hartig-1507.04614-ldql-websafe-undec/verify.py` | `8e83585b09cf1baec400dde89d98e89eaf6e7743e9642ebed66cc70775f6b7ca` |
| `tools/.arxiv_cache/eprint/1507.04614.src` | `8f70deadd2f69693f0f12ec772aa4055bbb49001210c811c443ca5e524bfa632` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

- **Verbatim match against `arXiv:1507.04614v2` (`datamodel.tex`, `language.tex`, `safeness.tex`):**
  - `def:WoLD` (`datamodel.tex:L21–77`): pairwise disjoint infinite sets $\mathcal{U}, \mathcal{B}, \mathcal{L}, \mathcal{D}$; $\mathcal{T} = (\mathcal{U} \cup \mathcal{B}) \times \mathcal{U} \times (\mathcal{U} \cup \mathcal{B} \cup \mathcal{L})$; finite Web $W = (D, \mathrm{adoc})$ with finite $D \subseteq \mathcal{D}$ and surjective partial $\mathrm{adoc} : \mathcal{U} \rightharpoonup D$. Matches `PROOF.md` §1 verbatim.
  - LDQL syntax & semantics (`language.tex:L140–160, L262–351`): confirmed $\pi_V q$ allows any finite variable set $V$ (including $V = \emptyset$), `SEED ?v q` joins over all $u \in \mathcal{U}$, `AND` is join $\Join$, $\llbracket \varepsilon \rrbracket_u^W = \{u\}$ if $u \in \mathrm{dom}(\mathrm{adoc})$ else $\emptyset$, and default graph $G_W(S) = \bigcup_{u \in S \cap \mathrm{dom}(\mathrm{adoc})} \mathrm{data}(\mathrm{adoc}(u))$. Matches `PROOF.md` §1 verbatim.
  - `def:WebSafeness` (`safeness.tex:L24–35`), `Fact \ref{fact:WebSafenessAndEquivalence}` (`safeness.tex:L240`), and closing open problem (`safeness.tex:L285–287`: *"The given conditions are sufficient to show Web-safeness of LDQL. It remains open whether there exists a (decidable) sufficient and necessary condition for Web-safeness."*) match `TARGET.md` character-for-character.
- **Strict `CHARTER.md` L15 completeness:** Completely resolves the open problem (`NO`: Web-safeness is undecidable and $\Pi^0_1$-hard, so no decidable sufficient-and-necessary condition exists). Explicit non-claims accurately delimit scope (exact arithmetical-hierarchy upper bound and monotone `OPT`/`FILTER`-free fragments).

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### Section 2: FO-to-SPARQL Translation & Lemma 1 (`L34–86`)
- **Encoding $H(G) = (V_G, E_G)$:** Because $V_G$ extracts subjects of $(v, p_D, c_0) \in G$, every element of $V_G$ lies in $\mathcal{U} \cup \mathcal{B}$ (never a literal $\mathcal{L}$), ensuring SPARQL `=` coincides with exact syntactic identity with zero 3-valued type errors under both `Pérez09`/`Arenas09` and W3C SPARQL 1.1.
- **Nonempty guard $?x_0 \in F(\psi)$ & $V_G = \emptyset$:** Since $?x_0 \in F(\psi)$ for every subformula $\psi$, every $\mathrm{Dom}(V)$ is a valid nonempty BGP; when $V_G = \emptyset$, $\llbracket \mathrm{Dom}(V) \rrbracket_G = \emptyset$, forcing $\llbracket P_\psi \rrbracket_G = \emptyset$ across all 5 cases.
- **Structural induction (Lemma 1(2), $V_G \neq \emptyset$):**
  - *Atoms $E(u,v)$ and $u = v$:* Verified (including $u = v$).
  - *Conjunction $\psi_1 \land \psi_2$:* Verified exact join on $F(\psi_1) \cup F(\psi_2)$ (bound variables pairwise distinct and disjoint from $?x_0$).
  - *Negation $\neg\psi$:* Verified $R = P_\psi \;\mathrm{AND}\; (?x_0, p_D, ?f)$ with fresh $?f$: any $\mu \in \llbracket P_\psi \rrbracket_G$ has $(\mu(?x_0), p_D, c_0) \in G$, guaranteeing at least one compatible extension in $\llbracket R \rrbracket_G$ (even in the presence of extra noisy $(v, p_D, c')$ triples), so every extension in $\mathrm{Dom}(F(\psi)) \;\mathrm{OPT}\; R$ binds $?f$ and is filtered out; any $\mu \in \llbracket \mathrm{Dom}(F(\psi)) \rrbracket_G \setminus \llbracket P_\psi \rrbracket_G$ is incompatible with all of $\llbracket R \rrbracket_G$ and survives with $?f$ unbound.
  - *Universal quantifier $\forall y\,\psi$:* Verified $S = F(\psi) \setminus \{?y\} \ni ?x_0$ and $R = P_{\neg\psi} \;\mathrm{AND}\; (?y, p_D, c_0)$ work identically whether $?y \in F(\psi)$ (already bound in $P_{\neg\psi}$) or $?y \notin F(\psi)$ (vacuous quantifier: Cartesian product with $\{\{?y \mapsto b\} : b \in V_G\}$ is nonempty since $V_G \neq \emptyset$, removing $\mu$ iff $H(G) \models \neg\psi(\mu)$).
- **Polynomial size:** Each subformula of $\varphi$ is compiled once ($P_{\forall y\,\psi}$ invokes $P_{\neg\psi}$ once, which invokes $P_\psi$ once), with at most two $\mathrm{Dom}$ guards of size $O(|\varphi|)$ per node, giving $O(|\varphi|^2)$ total size.

### Section 3: Claim 2 & $\Pi^0_1$-Hardness (`L97–123`)
- **($\Rightarrow$) $\varphi$ finitely unsatisfiable $\implies q_\varphi$ Web-safe:** Sound. For every finite Web $W$ and finite seed set $S$, $G_W(S)$ is finite; whether $V_G = \emptyset$ (Lemma 1(1)) or $V_G \neq \emptyset$ ($H(G) \not\models \varphi$, Lemma 1(2)), $\llbracket P_\varphi \rrbracket_{G_W(S)} = \emptyset$, so $\llbracket q_\varphi \rrbracket_W^S = \emptyset$. The zero-lookup constant-$\emptyset$ algorithm witnesses Web-safeness (`def:WebSafeness`).
- **($\Leftarrow$) $\varphi$ finitely satisfiable $\implies q_\varphi$ not Web-safe:** Sound. Given a finite nonempty model $H = (V, E) \models \varphi$, $W_0 = (\{d_H\}, \{u_0 \mapsto d_H\})$ is a valid finite Web (blank-node-free, surjective $\mathrm{adoc}_0$) with $\llbracket q_{\mathrm{bad}} \rrbracket_{W_0}^{\{u_0\}} = \emptyset$, hence $\llbracket q_\varphi \rrbracket_{W_0}^{\{u_0\}} = \emptyset$. If an algorithm $A$ terminates on $(W_0, \{u_0\})$ after a finite lookup set $L \subseteq \mathcal{U}$, choosing fresh $v^* \in \mathcal{U} \setminus (L \cup \{u_0\} \cup V \cup \{p_D, p_E, p_{\mathrm{hit}}, c_0\})$ and $W_1 = (\{d_H, d^*\}, \{u_0 \mapsto d_H, v^* \mapsto d^*\})$ with $\mathrm{data}(d^*) = \{(v^*, p_{\mathrm{hit}}, c_0)\}$ yields a valid finite Web on which $A$ sees the exact same responses for every $u \in L$ and still outputs $\emptyset$, whereas $\llbracket q_{\varphi,\mathrm{guard}} \rrbracket_{W_1}^{\{u_0\}} = \{\mu_\emptyset\}$ (by Lemma 1(2) and $V \neq \emptyset$) and $\{?x \mapsto v^*, ?z \mapsto c_0\} \in \llbracket q_{\mathrm{bad}} \rrbracket_{W_1}^{\{u_0\}}$, so $\llbracket q_\varphi \rrbracket_{W_1}^{\{u_0\}} \neq \emptyset$ — contradiction.
- **Trachtenbrot's theorem:** Finite unsatisfiability of FO over a single binary relation symbol $E$ is $\Pi^0_1$-complete, so $\varphi \mapsto q_\varphi$ proves LDQL Web-safeness is $\Pi^0_1$-hard (not r.e., undecidable).

---

## 4. Verifier Execution, AST Audit & Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/hartig-1507.04614-ldql-websafe-undec/verify.py` (exit `0`, ~`13s`):
```text
SUITE 1 PASS: 12 FO sentences x 533 RDF graphs (incl. 530 exhaustive n<=3 + empty + bnode/literal/noise) = 6396 exact checks
SUITE 2 PASS: adversary simulation verified (34 Web/seed checks; 2 finUNSAT always empty, 10 finSAT separated W0!=W1 with identical lookup transcripts)
AST_BAD: []
SUITE 3 PASS: zero-float pure-stdlib AST clean
ALL SUITES PASS
```

### External AST Audit of `verify.py`
- `nodes=4031`, `imports=['ast', 'os']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=22`, `trailing_nl=True`. Includes built-in Suite 3 AST hygiene check (`AST_BAD: []`).

### Independent Clean-Room Verification (`0` discrepancies)
Verified `Compiler` & `eval_sparql` on truly vacuous quantifiers (`?y \notin \mathrm{FV}(\psi)`: positive, negative, and doubly-nested vacuous quantifiers) plus a 4-vertex-threshold FO sentence (`size_ge_4`) over $n = 1..4$ graphs and the empty graph — exact match on all cases.

---

## 5. Blocking Defects, Minor Nits, and Residuals

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`2`):**
  - **`N1` (`verify.py` `s_dummy` test & unused locals):** `s_dummy` (`verify.py:L313–315`) binds `?a` and `?b` that both occur in its body, so it did not actually test a vacuous quantifier `?y \notin \mathrm{FV}(\psi)` (verified independently in our clean-room test above). Also `L290–291` (`x, y, z` and `x1, y1, z1`) are unused variables. Cosmetic only.
  - **`N2` (FO connective rewriting in `PROOF.md:L42`):** Polynomial-time rewriting into $\{\land, \neg, \forall\}$ assumes standard FO input without nested biconditionals $\leftrightarrow$ (and Trachtenbrot's theorem holds directly over $\{\land, \neg, \forall\}$). Purely expository.
- **Edition & Provenance Residuals (`2`):**
  - **`R1` (VoR editions):** Audited against cached `arXiv:1507.04614v2` (extended version of *ISWC 2015*); the paywalled *ISWC 2015* LNCS (`10.1007/978-3-319-25007-6_5`) and *J. Web Semantics* **41**:9–29 (2016) (`10.1016/j.websem.2016.10.001`) VoRs were not directly inspected.
  - **`R2` (Novelty scope — Gate 3 caveat):** Literature / novelty clearance is outside this blind Pro audit; Gate 3 should inspect *JWS* 2016 VoR and post-2016 LDQL / SPARQL Web-safeness literature to confirm the undecidability reduction was not settled in *JWS* 2016 or later Semantic Web / ISWC citers.
