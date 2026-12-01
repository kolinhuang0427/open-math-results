# Blind Pro Gate 3 Adversarial Audit: `meier-1103.0853-alc-osat-disjunction`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-2.md` was **not** read)
- **Date (UTC):** `2026-12-01`
- **Target:** [`targets/meier-1103.0853-alc-osat-disjunction/`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/TARGET.md)
- **Verdict:** **PASS** (`0` blocking defects; `2` tiny non-blocking editorial nits; honest paywall/API disclosures confirmed for `RESULTS.md`)

---

## 1. Primary Source, Definitions, and Prior-Art Audit

Checked [`tools/.arxiv_cache/eprint/1103.0853/report.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1103.0853/report.tex) verbatim against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/PROOF.md), [`notes/watch-5-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/notes/watch-5-prior-art.md), and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/notes/novelty-gate2-watch-6.md):

1. **Citation & Verbatim Open Problems (`report.tex` `L123–125, L1233, L1317–1322, L1327`):**
   - Arne Meier and Thomas Schneider, *"Generalized Satisfiability for the Description Logic $\mathcal{ALC}$"*, `arXiv:1103.0853v1` (2011); *TAMC 2011*, LNCS **6648**:552–562; *Theoretical Computer Science* **505**:55–73 (2013), `DOI:10.1016/j.tcs.2013.02.009`.
   - `Introduction` (`L123–125`): leaves *"only two single cases with non-matching upper and lower bound."*
   - `Theorem \ref{thm:starSAT_onequantifier}` (`L1233`) & `Table \ref{tbl:overview}` (`L1317, L1322`): *"$\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ are $\mathsf{P}$-hard for $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$ and in $\mathsf{EXPTIME}$."*
   - `Conclusion` (`L1327`): *"only the fragments emerging around ontologies with existential quantifier and disjunction as only allowed connective resisted a full classification."*
   - Checked Post's lattice between $\mathsf{I}_0 = [\{\bot\}]$ and $\mathsf{V} = [\{\lor, \bot, \top\}]$: the clones containing $\mathsf{I}_0$ inside $\mathsf{V}$ are exactly $\{\mathsf{I}_0, \mathsf{I}, \mathsf{V}_0, \mathsf{V}\}$, with $\mathsf{I}_0, \mathsf{I}$ already $\mathsf{P}$-complete (`L1317`), so settling $\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ for $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$ completes the **entire** classification of `arXiv:1103.0853` / *TCS* 2013.
2. **Exact Model Match (`report.tex` `L135–199, L268, L355–371, L1265`):**
   - **ABox syntax (`L147–148`):** Explicitly permits arbitrary $B$-$\{\exists\}$-concepts $C(x)$ and role assertions $R(x, y)$ (and even if restricted to atomic concepts, `C, D` in $\mathcal{FL}_0$-$\mathrm{SUBS}$ are atomic or equivalently flattened via GCIs).
   - **Interpretation & no-UNA (`L151–152`):** Nonempty domain $\Delta^{\mathcal{I}} \neq \emptyset$, $\cdot^{\mathcal{I}} : \mathsf{IND} \to \Delta^{\mathcal{I}}$ without a unique-name assumption (matching `PROOF.md` `L42`; moreover, even under UNA, a single bisimilar clone $w_0'$ of $w_0$ with $p^{\mathcal{I}'} = w_0' \neq w_0 = a^{\mathcal{I}'}$ and $R_{\mathrm{kill}}^{\mathcal{I}'} = \{(w_0', w_0)\}$ yields an identical proof).
   - **$\mathcal{FL}_0$-$\mathrm{SUBS}$ (`L86–89, L1265–1273`):** `report.tex` itself uses $\mathsf{EXPTIME}$-completeness of $\mathcal{FL}_0$-subsumption over $\{\land, \forall\}$ (without $\top$, citing `[bbl05, hof05]`) in `Lemma \ref{lem:TCSAT_forall_E0_hardness}` (`L1265`). *(Even if $\top$ appeared, setting $\top^\circ := \bot$ would still land strictly inside $\{\lor, \bot, \exists\}$.)*
3. **Prior-Art & Disclosures (`notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`):**
   - Zero prior resolutions across 2011–Nov 2026 (`9` S2 citers, `5` OC citers, Meier's March 2026 survey `arXiv:2603.05055v1`, `arXiv:1205.0722v1`, `novelty_grep.py`, `isitsolved_watch.py`, GitHub, Zenodo).
   - Carry standard non-peer-review label plus paywalled ScienceDirect *TCS* **505**:55–73 / Springer *TAMC 2011* LNCS 6648 PDFs, Meier 2011 PhD thesis PDF not directly downloaded, and OpenAlex `429` / empty DBLP API disclosures into `RESULTS.md`.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

Independently verified every step of [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/PROOF.md) (`L1–56`) from scratch:

1. **Upper Bound (`L19`):** $\mathrm{OSAT}_\exists(B) \le_m^{\log} \mathrm{OCSAT}_\exists(B) \le_m^{\log} \mathrm{OCSAT}_{\{\exists,\forall\}}(\mathsf{BF}) \in \mathsf{EXPTIME}$ (`report.tex` `L190, L1233`). **Sound.**
2. **Step 1 (`L24–32`, De Morgan Dualization $\mathrm{SUBS}_\forall(\{\land\}) \le_m^{\log} \mathrm{SUBS}_\exists(\{\lor\})$):**
   - For $\overline{\mathcal{I}}$ defined by $(A')^{\overline{\mathcal{I}}} = \Delta^{\mathcal{I}} \setminus A^{\mathcal{I}}$ and $R^{\overline{\mathcal{I}}} = R^{\mathcal{I}}$, structural induction verifies $x \in (E^\circ)^{\overline{\mathcal{I}}} \iff x \notin E^{\mathcal{I}}$ across atoms, $\land \mapsto \lor$, and $\forall R \mapsto \exists R$.
   - Since $\overline{\overline{\mathcal{I}}} = \mathcal{I}$ on the signature, $\mathcal{I} \models E \sqsubseteq F \iff \overline{\mathcal{I}} \models F^\circ \sqsubseteq E^\circ$ and $C^{\mathcal{I}} \subseteq D^{\mathcal{I}} \iff (D^\circ)^{\overline{\mathcal{I}}} \subseteq (C^\circ)^{\overline{\mathcal{I}}}$.
   - Hence $(\mathcal{T}, C, D) \in \mathrm{SUBS}_\forall(\{\land\}) \iff (\mathcal{T}^\circ, D^\circ, C^\circ) \in \mathrm{SUBS}_\exists(\{\lor\})$ in deterministic logspace. **100% airtight.**
3. **Step 2 (`L34–52`, Killer-Role ABox Reduction $\overline{\mathrm{SUBS}_\exists(\{\lor\})} \le_m^{\log} \mathrm{OSAT}_\exists(\{\lor, \bot\})$):**
   - Constructs $\mathcal{T}_{\mathrm{kill}} = \mathcal{T}^\circ \cup \{\exists R_{\mathrm{kill}}. C^\circ \sqsubseteq \bot\}$ and $\mathcal{A} = \{D^\circ(a), R_{\mathrm{kill}}(p, a)\}$ using only $\{\lor, \bot, \exists\}$ in deterministic logspace.
   - **($\Rightarrow$):** Given $\mathcal{I} \models \mathcal{T}^\circ$ and $w_0 \in (D^\circ)^{\mathcal{I}} \setminus (C^\circ)^{\mathcal{I}}$, setting $a^{\mathcal{I}'} = p^{\mathcal{I}'} = w_0$ and $R_{\mathrm{kill}}^{\mathcal{I}'} = \{(w_0, w_0)\}$ leaves $\mathcal{T}^\circ, D^\circ, C^\circ$ untouched (as $R_{\mathrm{kill}}$ is fresh), satisfies $D^\circ(a)$ and $R_{\mathrm{kill}}(p, a)$, and yields $(\exists R_{\mathrm{kill}}. C^\circ)^{\mathcal{I}'} = \emptyset = \bot^{\mathcal{I}'}$ (since the sole $R_{\mathrm{kill}}$-successor anywhere in $\Delta^{\mathcal{I}'}$ is $w_0 \notin (C^\circ)^{\mathcal{I}'}$). Thus $\mathcal{I}' \models \mathcal{O}$ while allowing $(C^\circ)^{\mathcal{I}'}$ to be nonempty elsewhere.
   - **($\Leftarrow$):** Given $\mathcal{I} \models (\mathcal{T}_{\mathrm{kill}}, \mathcal{A})$, set $w_0 := a^{\mathcal{I}}$: then $\mathcal{I} \models \mathcal{T}^\circ$, $w_0 \in (D^\circ)^{\mathcal{I}}$, and $(p^{\mathcal{I}}, w_0) \in R_{\mathrm{kill}}^{\mathcal{I}}$ forces $w_0 \notin (C^\circ)^{\mathcal{I}}$ (else $p^{\mathcal{I}} \in (\exists R_{\mathrm{kill}}. C^\circ)^{\mathcal{I}} \subseteq \bot^{\mathcal{I}} = \emptyset$).
   - **100% airtight.** (Cleanly explains why adding an ABox jumps complexity from $\mathsf{P}$-complete `TCSAT_\exists(V)` to $\mathsf{EXPTIME}$-complete `OSAT_\exists(V_0)` / `OCSAT_\exists(V_0)`: $R_{\mathrm{kill}}(p, a)$ localizes the killer axiom to $a^{\mathcal{I}}$!)
4. **Step 3 (`L54–56`, $\mathrm{OCSAT}_\exists$ Transfer & Arbitrary Finite Base $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$):**
   - $\mathcal{O} \mapsto (\mathcal{O}, D^\circ)$ reduces $\mathrm{OSAT}_\exists(\{\lor, \bot\}) \le_m^{\log} \mathrm{OCSAT}_\exists(\{\lor, \bot\})$ since $D^\circ(a) \in \mathcal{A}$ guarantees $(D^\circ)^{\mathcal{I}} \neq \emptyset$ in every model of $\mathcal{O}$.
   - For any finite base $B$ with $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$, since $\lor, \bot \in [B]$ each have fixed $O(1)$-size $B$-circuits, Tseitin/gate-flattening via fresh atomic concepts $X_s$ with GCI definitions $X_s \equiv \mathrm{op}_B(X_{s_1}, \dots, X_{s_r})$ and $X_{\exists R. s} \equiv \exists R. X_s$ (replacing $D^\circ(a)$ with $X_{D^\circ}(a)$ and query $D^\circ$ with $X_{D^\circ}$) yields a deterministic logspace equisatisfiable reduction to $\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ (extending `Lemma 4` / `lem:Base_Independence` explicitly to ABox assertions and covering $[B] = \mathsf{V}$ via $\{\lor, \bot\} \subseteq \{\lor, \bot, \top\}$). **100% airtight.**

---

## 3. Direct Execution & AST Audit of Verification Scripts

Ran both scripts directly in `.venv/bin/python` and audited their ASTs:

1. **[`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/verify.py) (`344` lines):**
   - **Raw execution:** Exit code `0` (`0.39s` wall, `0.26s` user):
     - `Suite 0`: self-AST purity check PASSED.
     - `Suite 1`: base-independence TBox+ABox gate flattening over alternative $\mathsf{V}_0$-base $\{\mathrm{or}_3, \bot\}$ PASSED (both SAT and UNSAT).
     - `Suite 2`: exhaustive 1–2-world equivalence `FL0-SUBS <-> SUBS(V_2) <-> ~OSAT(V_0) <-> ~OCSAT(V_0)` across `10` instances PASSED.
     - `Suite 3`: 3-world localized $R_{\mathrm{kill}}$ isolation stress test (`C^\circ` true at $w_1, w_2$ while killed at $a^{\mathcal{I}} = w_0$) PASSED.
     - Final line: `ALL VERIFICATION SUITES PASS`.
   - **External AST audit:** `lines=344`, `floats=[]`, `divs=[]`, `imports=[(18,['ast']), (19,['itertools']), (20,['sys'])]`, `froms=[]`, `calls=[(27,'open')]` (self-AST check only). Clean pure integer/bitmask logic.
2. **[`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/meier-1103.0853-alc-osat-disjunction/notes/indep_check_check-2.py) (`302` lines):**
   - **Raw execution:** Exit code `0` (`3.70s` wall, `2.72s` user):
     - `[1/3]` Step 1 De Morgan & quantifier structural duality verified across all $n = 1, 2$ interpretations PASS.
     - `[2/3]` Step 2 killer-role reduction & OCSAT transfer verified across valid/invalid $\mathcal{FL}_0$ instances PASS.
     - `[3/3]` Step 3 Tseitin circuit base-independence $B = \{\mathrm{or}_3, \bot\}$ PASS (`1w=1, 2w=352` models).
     - Final line: `ALL INDEPENDENT CHECKS PASSED`.
   - **External AST audit:** `lines=302`, `floats=[]`, `divs=[]`, `imports=[]`, `froms=[(7,'itertools',['product'])]`, `calls=[]`. Completely clean.

---

## 4. Non-Blocking Editorial Nits

1. `PROOF.md` `L56`: noting explicitly (a) that for $[B] = \mathsf{V}$, viewing $\mathcal{O}$ in $\mathrm{OSAT}_\exists(\{\lor, \bot, \top\})$ matches `Lemma 4`'s literal `[B_1] = [B_2]` statement, and (b) that if $\bot \in [B]$ is realized by a $k$-ary ($k \ge 1$) constant-0 $B$-circuit rather than a 0-ary constant, its inputs are wired to a single fresh dummy atomic concept $X_{\mathrm{dum}}$, makes the circuit-flattening step even more explicit.
2. `notes/indep_check_check-2.py` `L206`: contains a harmless no-op guard (`if False else True`); the `OCSAT` witness condition is already enforced inside `models_ontology` (`L187`) and directly in `verify.py` (`L294–298`).
