# Proof: $\mathsf{EXPTIME}$-Completeness of $\mathrm{OSAT}_\exists(B)$ and $\mathrm{OCSAT}_\exists(B)$ for $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$ (`arXiv:1103.0853`)

## 1. Definitions and Exact Scope

Following `arXiv:1103.0853v1` (`report.tex L133–199`), let $\mathsf{CONC}$, $\mathsf{ROLE}$, and $\mathsf{IND}$ be sets of atomic concepts, roles, and individuals. An **interpretation** $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$ has a nonempty domain $\Delta^{\mathcal{I}} \neq \emptyset$, maps $A \in \mathsf{CONC}$ to $A^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}}$, $R \in \mathsf{ROLE}$ to $R^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}} \times \Delta^{\mathcal{I}}$, and $a \in \mathsf{IND}$ to $a^{\mathcal{I}} \in \Delta^{\mathcal{I}}$ (without unique-name assumption). Concepts are evaluated by:
- $\bot^{\mathcal{I}} = \emptyset$, $\top^{\mathcal{I}} = \Delta^{\mathcal{I}}$, $(C_1 \lor C_2)^{\mathcal{I}} = C_1^{\mathcal{I}} \cup C_2^{\mathcal{I}}$, $(C_1 \land C_2)^{\mathcal{I}} = C_1^{\mathcal{I}} \cap C_2^{\mathcal{I}}$,
- $(\exists R.\, C)^{\mathcal{I}} = \{x \in \Delta^{\mathcal{I}} \mid \exists y \in \Delta^{\mathcal{I}}\colon (x, y) \in R^{\mathcal{I}} \land y \in C^{\mathcal{I}}\}$,
- $(\forall R.\, C)^{\mathcal{I}} = \{x \in \Delta^{\mathcal{I}} \mid \forall y \in \Delta^{\mathcal{I}}\colon (x, y) \in R^{\mathcal{I}} \implies y \in C^{\mathcal{I}}\}$.

An **ontology** $\mathcal{O} = (\mathcal{T}, \mathcal{A})$ consists of a TBox $\mathcal{T}$ of general concept inclusions $E \sqsubseteq F$ and an ABox $\mathcal{A}$ of assertions $C(a)$ or $R(a, b)$. An interpretation $\mathcal{I}$ satisfies $\mathcal{O}$ ($\mathcal{I} \models \mathcal{O}$) iff $E^{\mathcal{I}} \subseteq F^{\mathcal{I}}$ for all $(E \sqsubseteq F) \in \mathcal{T}$, $a^{\mathcal{I}} \in C^{\mathcal{I}}$ for all $C(a) \in \mathcal{A}$, and $(a^{\mathcal{I}}, b^{\mathcal{I}}) \in R^{\mathcal{I}}$ for all $R(a, b) \in \mathcal{A}$. For $\mathcal{Q} = \{\exists\}$ and Boolean clone $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$ ($\mathsf{V}_0 = [\{\lor, \bot\}]$, $\mathsf{V} = [\{\lor, \bot, \top\}]$):
- $\mathrm{OSAT}_{\exists}(B)$ asks whether a given $B$-$\{\exists\}$-ontology $\mathcal{O}$ has a model $\mathcal{I} \models \mathcal{O}$;
- $\mathrm{OCSAT}_{\exists}(B)$ asks whether a given pair $(\mathcal{O}, C_0)$ has a model $\mathcal{I} \models \mathcal{O}$ with $C_0^{\mathcal{I}} \neq \emptyset$.

## 2. Main Theorem and Proof

**Theorem.** *Let $B$ be any finite set of Boolean operators such that $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$. Then both $\mathrm{OSAT}_{\exists}(B)$ and $\mathrm{OCSAT}_{\exists}(B)$ are $\mathsf{EXPTIME}$-complete under $\le_m^{\log}$ reductions.*

*Proof.*
**Upper bound ($\in \mathsf{EXPTIME}$):** Established in `arXiv:1103.0853v1 Theorem 32(2)` (`thm:starSAT_onequantifier`, `L1233`) via $\mathrm{OSAT}_{\exists}(B) \le_m^{\log} \mathrm{OCSAT}_{\exists}(B) \le_m^{\log} \mathrm{OCSAT}_{\{\exists, \forall\}}(\mathsf{BF}) \in \mathsf{EXPTIME}$.

**Lower bound ($\mathsf{EXPTIME}$-hard) for the canonical base $B_0 = \{\lor, \bot\}$ ($\mathsf{V}_0$):**
We reduce from $\overline{\mathcal{FL}_0\text{-}\mathrm{SUBS}}$, i.e., the complement of $\mathrm{SUBS}_{\forall}(\{\land\})$. By Hofmann (`[hof05, Thm. 7.6]`, cited at `arXiv:1103.0853 L1265`), $\mathrm{SUBS}_{\forall}(\{\land\})$ is $\mathsf{EXPTIME}$-complete (and since $\mathsf{coEXPTIME} = \mathsf{EXPTIME}$, its complement is $\mathsf{EXPTIME}$-complete under $\le_m^{\log}$). Let $(\mathcal{T}, C, D)$ be an arbitrary instance of $\mathrm{SUBS}_{\forall}(\{\land\})$.

### Step 1: De Morgan dualization to $\mathrm{SUBS}_{\exists}(\{\lor\})$
For every $\{\land, \forall\}$-concept $E$, define the $\{\lor, \exists\}$-concept $E^{\circ}$ recursively by
$$A^{\circ} := A', \qquad (E_1 \land E_2)^{\circ} := E_1^{\circ} \lor E_2^{\circ}, \qquad (\forall R.\, E_1)^{\circ} := \exists R.\, E_1^{\circ},$$
where $A' \in \mathsf{CONC}$ is a fresh atomic concept corresponding bijectively to $A$. Define $\mathcal{T}^{\circ} := \{F^{\circ} \sqsubseteq E^{\circ} \mid (E \sqsubseteq F) \in \mathcal{T}\}$.

Given any interpretation $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$, define its atomic complement $\overline{\mathcal{I}} = (\Delta^{\mathcal{I}}, \cdot^{\overline{\mathcal{I}}})$ by $(A')^{\overline{\mathcal{I}}} := \Delta^{\mathcal{I}} \setminus A^{\mathcal{I}}$ and $R^{\overline{\mathcal{I}}} := R^{\mathcal{I}}$. By structural induction on $E$, using De Morgan's law $\neg(X \land Y) \equiv \neg X \lor \neg Y$ and quantifier duality $\neg(\forall R.\, X) \equiv \exists R.\, (\neg X)$, we have for every $x \in \Delta^{\mathcal{I}}$:
$$x \in (E^{\circ})^{\overline{\mathcal{I}}} \iff x \notin E^{\mathcal{I}}.$$
Since $\overline{\overline{\mathcal{I}}} = \mathcal{I}$ (restricted to the concepts in $\mathcal{T}, C, D$), it follows that $\mathcal{I} \models E \sqsubseteq F \iff \overline{\mathcal{I}} \models F^{\circ} \sqsubseteq E^{\circ}$ and $C^{\mathcal{I}} \subseteq D^{\mathcal{I}} \iff (D^{\circ})^{\overline{\mathcal{I}}} \subseteq (C^{\circ})^{\overline{\mathcal{I}}}$. Hence
$$(\mathcal{T}, C, D) \in \mathrm{SUBS}_{\forall}(\{\land\}) \iff (\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}) \in \mathrm{SUBS}_{\exists}(\{\lor\}).$$

### Step 2: ABox killer-role reduction to $\mathrm{OSAT}_{\exists}(\{\lor, \bot\})$
Choose a fresh role $R_{\mathrm{kill}} \in \mathsf{ROLE}$ not occurring in $\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}$ and two individual names $p, a \in \mathsf{IND}$. Construct the $\{\lor, \bot, \exists\}$-ontology $\mathcal{O} = (\mathcal{T}_{\mathrm{kill}}, \mathcal{A})$ by
$$\mathcal{T}_{\mathrm{kill}} := \mathcal{T}^{\circ} \cup \{ \exists R_{\mathrm{kill}}.\, C^{\circ} \sqsubseteq \bot \}, \qquad \mathcal{A} := \{ D^{\circ}(a),\; R_{\mathrm{kill}}(p, a) \}.$$
This transformation runs in deterministic logspace and uses only $\{\lor, \bot, \exists\}$.

**Claim:** $(\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}) \notin \mathrm{SUBS}_{\exists}(\{\lor\}) \iff \mathcal{O} \in \mathrm{OSAT}_{\exists}(\{\lor, \bot\})$.

- **($\Rightarrow$):** Suppose $(\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}) \notin \mathrm{SUBS}_{\exists}(\{\lor\})$. Then there exists an interpretation $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$ with $\mathcal{I} \models \mathcal{T}^{\circ}$ and a witness $w_0 \in \Delta^{\mathcal{I}}$ such that $w_0 \in (D^{\circ})^{\mathcal{I}}$ and $w_0 \notin (C^{\circ})^{\mathcal{I}}$. Define an interpretation $\mathcal{I}'$ on the same domain $\Delta^{\mathcal{I}'} := \Delta^{\mathcal{I}}$ keeping all atomic concepts and all roles of $\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}$ identical to $\mathcal{I}$, and setting
  $$a^{\mathcal{I}'} := w_0, \qquad p^{\mathcal{I}'} := w_0, \qquad R_{\mathrm{kill}}^{\mathcal{I}'} := \{(w_0, w_0)\}.$$
  Because $R_{\mathrm{kill}}$ does not occur in $\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}$, we have $\mathcal{I}' \models \mathcal{T}^{\circ}$, $(D^{\circ})^{\mathcal{I}'} = (D^{\circ})^{\mathcal{I}}$, and $(C^{\circ})^{\mathcal{I}'} = (C^{\circ})^{\mathcal{I}}$. Furthermore:
  1. $a^{\mathcal{I}'} = w_0 \in (D^{\circ})^{\mathcal{I}'}$ and $(p^{\mathcal{I}'}, a^{\mathcal{I}'}) = (w_0, w_0) \in R_{\mathrm{kill}}^{\mathcal{I}'}$, so $\mathcal{I}' \models \mathcal{A}$.
  2. For every $x \in \Delta^{\mathcal{I}'}$, the only possible $R_{\mathrm{kill}}^{\mathcal{I}'}$-successor of $x$ is $w_0 \notin (C^{\circ})^{\mathcal{I}'}$; hence $(\exists R_{\mathrm{kill}}.\, C^{\circ})^{\mathcal{I}'} = \emptyset = \bot^{\mathcal{I}'}$, so $\mathcal{I}' \models \exists R_{\mathrm{kill}}.\, C^{\circ} \sqsubseteq \bot$.
  Thus $\mathcal{I}' \models \mathcal{O}$, proving $\mathcal{O} \in \mathrm{OSAT}_{\exists}(\{\lor, \bot\})$.

- **($\Leftarrow$):** Suppose $\mathcal{O} \in \mathrm{OSAT}_{\exists}(\{\lor, \bot\})$, witnessed by an interpretation $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}}) \models (\mathcal{T}_{\mathrm{kill}}, \mathcal{A})$. Set $w_0 := a^{\mathcal{I}} \in \Delta^{\mathcal{I}}$.
  1. Since $\mathcal{T}^{\circ} \subseteq \mathcal{T}_{\mathrm{kill}}$, $\mathcal{I} \models \mathcal{T}^{\circ}$.
  2. Since $D^{\circ}(a) \in \mathcal{A}$, $w_0 = a^{\mathcal{I}} \in (D^{\circ})^{\mathcal{I}}$.
  3. Since $R_{\mathrm{kill}}(p, a) \in \mathcal{A}$, $(p^{\mathcal{I}}, w_0) \in R_{\mathrm{kill}}^{\mathcal{I}}$. If $w_0 \in (C^{\circ})^{\mathcal{I}}$, then $p^{\mathcal{I}} \in (\exists R_{\mathrm{kill}}.\, C^{\circ})^{\mathcal{I}}$, contradicting $\mathcal{I} \models \exists R_{\mathrm{kill}}.\, C^{\circ} \sqsubseteq \bot$. Hence $w_0 \notin (C^{\circ})^{\mathcal{I}}$.
  Therefore $\mathcal{I}$ witnesses $(\mathcal{T}^{\circ}, D^{\circ}, C^{\circ}) \notin \mathrm{SUBS}_{\exists}(\{\lor\})$.

### Step 3: Transfer to $\mathrm{OCSAT}_{\exists}$ and arbitrary bases $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$
- **Transfer to $\mathrm{OCSAT}_{\exists}(\{\lor, \bot\})$:** By `arXiv:1103.0853 L190`, $\mathrm{OSAT}_{\exists}(\{\lor, \bot\}) \le_m^{\log} \mathrm{OCSAT}_{\exists}(\{\lor, \bot\})$ via $\mathcal{O} \mapsto (\mathcal{O}, D^{\circ})$: any model $\mathcal{I} \models \mathcal{O}$ satisfies $D^{\circ}(a) \in \mathcal{A}$, so $a^{\mathcal{I}} \in (D^{\circ})^{\mathcal{I}} \neq \emptyset$.
- **Arbitrary finite base $B$ with $[B] \in \{\mathsf{V}_0, \mathsf{V}\}$:** Since $\mathsf{V}_0 = [\{\lor, \bot\}] \subseteq [B]$, `arXiv:1103.0853 Lemma 4` (`lem:Base_Independence`, `L355–371`) directly gives $\mathrm{OSAT}_{\exists}(\{\lor, \bot\}) \le_m^{\log} \mathrm{OSAT}_{\exists}(B)$ and $\mathrm{OCSAT}_{\exists}(\{\lor, \bot\}) \le_m^{\log} \mathrm{OCSAT}_{\exists}(B)$: each connective $\lor, \bot$ is represented by a fixed $O(1)$-size $B$-circuit, and introducing one fresh atomic concept $X_s$ per subconcept node $s$ of $(\mathcal{T}_{\mathrm{kill}}, \mathcal{A}, D^{\circ})$ with GCI definitions $X_s \equiv \mathrm{op}_B(X_{s_1}, \dots, X_{s_r})$ (and replacing $D^{\circ}(a) \in \mathcal{A}$ by $X_{D^{\circ}}(a)$) computes an equisatisfiable $B$-$\{\exists\}$-ontology in deterministic logspace without formula-size blowup. $\blacksquare$
