# Undecidability ($\Pi^0_1$-Hardness) of Web-Safeness for LDQL Queries

**Target:** `targets/hartig-1507.04614-ldql-websafe-undec/` (`arXiv:1507.04614v2`, `safeness.tex` L24–35 & L285–287; *ISWC 2015*, `doi:10.1007/978-3-319-25007-6_5` [1]; *J. Web Semantics* **41**:9–29, 2016, `doi:10.1016/j.websem.2016.10.001` [2]).

## Main Theorem

**Theorem 1.** *Deciding whether an LDQL query $q$ is Web-safe (in the sense of Hartig–Pérez [1, 2, Def. `def:WebSafeness`]) is **undecidable — in fact $\Pi^0_1$-hard (not recursively enumerable)**. In particular, **no decidable sufficient and necessary condition for Web-safeness of LDQL queries exists**.*

*Moreover, $\Pi^0_1$-hardness already holds for LDQL queries of the form*
$$q_\varphi \;=\; \bigl(\pi_\emptyset \langle \varepsilon, P_\varphi \rangle\bigr) \;\mathrm{AND}\; \bigl(\mathrm{SEED}\; ?x\; \langle \varepsilon, (?x, p_{\mathrm{hit}}, ?z) \rangle\bigr)$$
*that use only the empty LPE $\varepsilon$, a single empty projection $\pi_\emptyset$, a single $\mathrm{SEED}\;?x$, a single top-level $\mathrm{AND}$, and projection-free SPARQL graph patterns over $\{\mathrm{AND}, \mathrm{OPT}, \mathrm{FILTER}(=), \mathrm{FILTER}(\neg\mathrm{bound})\}$ (no $\mathrm{UNION}$, $\mathrm{BIND}$, $\mathrm{GRAPH}$, Kleene star, or nested LPEs). The negative result persists even if the execution algorithm is permitted to depend non-uniformly on $q$ and the seed set $S$.*

*(Explicit non-claims: We do not determine the exact arithmetical-hierarchy upper bound of full LDQL Web-safeness, nor do we address monotone `OPT`-free / `FILTER`-free LDQL fragments.)*

---

## 1. Exact Model & Semantics

Recall the data model and semantics of LDQL from [1, §§2–4] (matching `datamodel.tex` L21–77, `language.tex` L262–351, and `safeness.tex` L24–35):

- Three pairwise disjoint infinite sets: URIs $\mathcal{U}$, blank nodes $\mathcal{B}$, literals $\mathcal{L}$, plus an infinite set of documents $\mathcal{D}$ with a map $\mathrm{data} : \mathcal{D} \to \mathcal{P}_{\mathrm{fin}}(\mathcal{T})$, where $\mathcal{T} := (\mathcal{U} \cup \mathcal{B}) \times \mathcal{U} \times (\mathcal{U} \cup \mathcal{B} \cup \mathcal{L})$ and distinct documents use disjoint blank nodes.
- A **finite Web of Linked Data** is a pair $W = (D, \mathrm{adoc})$ where $D \subseteq \mathcal{D}$ is finite and $\mathrm{adoc} : \mathcal{U} \rightharpoonup D$ is a surjective partial function.
- For any finite set $S \subseteq \mathcal{U}$, $\mathcal{D}_W(S)$ has default graph $G_W(S) := \bigcup_{u \in S \cap \mathrm{dom}(\mathrm{adoc})} \mathrm{data}(\mathrm{adoc}(u))$ (which is a finite subset of $\mathcal{T}$).
- For any LPE $\varepsilon$: $\llbracket \varepsilon \rrbracket_u^W = \{u\}$ if $u \in \mathrm{dom}(\mathrm{adoc})$, and $\emptyset$ otherwise. Hence $\bigcup_{u \in S} \llbracket \varepsilon \rrbracket_u^W = S \cap \mathrm{dom}(\mathrm{adoc})$, so $\llbracket \langle \varepsilon, P \rangle \rrbracket_W^S = \llbracket P \rrbracket_{G_W(S)}$ for every `GRAPH`-free SPARQL pattern $P$ [3, 4].
- For `SEED ?x`, `AND`, and $\pi_\emptyset$:
  - $\llbracket (\mathrm{SEED}\; ?x\; q') \rrbracket_W^S = \bigcup_{u \in \mathcal{U}} \bigl(\llbracket q' \rrbracket_W^{\{u\}} \Join \{\{?x \mapsto u\}\}\bigr)$;
  - $\llbracket (q_1 \;\mathrm{AND}\; q_2) \rrbracket_W^S = \llbracket q_1 \rrbracket_W^S \Join \llbracket q_2 \rrbracket_W^S$;
  - $\llbracket \pi_\emptyset q' \rrbracket_W^S = \{\mu_\emptyset\}$ if $\llbracket q' \rrbracket_W^S \neq \emptyset$, and $\emptyset$ otherwise (where $\mu_\emptyset$ is the empty solution mapping with $\mathrm{dom}(\mu_\emptyset) = \emptyset$, satisfying $\mu_\emptyset \Join M = M$ and $\emptyset \Join M = \emptyset$).
- Under SPARQL semantics [3, 4], two partial mappings $\mu_1, \mu_2$ are compatible ($\mu_1 \sim \mu_2$) iff $\mu_1(?v) = \mu_2(?v)$ for all $?v \in \mathrm{dom}(\mu_1) \cap \mathrm{dom}(\mu_2)$; $M_1 \Join M_2 := \{\mu_1 \cup \mu_2 : \mu_1 \in M_1,\, \mu_2 \in M_2,\, \mu_1 \sim \mu_2\}$; $M_1 \setminus M_2 := \{\mu_1 \in M_1 : \forall \mu_2 \in M_2,\, \mu_1 \not\sim \mu_2\}$; $\llbracket P_1 \;\mathrm{OPT}\; P_2 \rrbracket_G := (\llbracket P_1 \rrbracket_G \Join \llbracket P_2 \rrbracket_G) \cup (\llbracket P_1 \rrbracket_G \setminus \llbracket P_2 \rrbracket_G)$; and $\llbracket P \;\mathrm{FILTER}\; R \rrbracket_G := \{\mu \in \llbracket P \rrbracket_G : \mu \models R\}$. *(Note: the exact same nonemptiness lemma below holds identically under SPARQL 1.1 bag semantics, since `AND`, `OPT`, and `FILTER` preserve emptiness.)*
- **Web-safeness:** An LDQL query $q$ is *Web-safe* if there exists an algorithm $A$ that, given any finite Web $W = (D, \mathrm{adoc})$ and any finite seed set $S \subseteq \mathcal{U}$, computes $\llbracket q \rrbracket_W^S$ by performing only finitely many URI lookups (queries of the form $u \stackrel{?}{\in} \mathrm{dom}(\mathrm{adoc})$, returning $\mathrm{adoc}(u)$ when defined) without a priori knowledge of $D$ or $\mathrm{dom}(\mathrm{adoc})$.

---

## 2. Reduction from Finite Unsatisfiability of First-Order Logic

Fix four pairwise distinct URIs $p_D, p_E, p_{\mathrm{hit}}, c_0 \in \mathcal{U}$.

For any finite RDF graph $G \subseteq \mathcal{T}$, define the (possibly empty) directed graph $H(G) := (V_G, E_G)$ by
$$V_G := \{v \in \mathcal{U} \cup \mathcal{B} : (v, p_D, c_0) \in G\}, \qquad E_G := \{(v, w) \in V_G \times V_G : (v, p_E, w) \in G\}.$$
Note that $V_G$ is always finite (since $G$ is finite), and no literal can appear in $V_G$ (since subjects of RDF triples lie in $\mathcal{U} \cup \mathcal{B}$). On $\mathcal{U} \cup \mathcal{B}$, SPARQL equality `=` coincides with exact syntactic identity.

Let $\varphi$ be an arbitrary first-order sentence over the signature $\{E\}$ consisting of a single binary relation symbol $E$ (with equality `=`). Rewrite $\varphi$ into an equivalent sentence using only the connectives $\{\land, \neg, \forall\}$, and rename bound variables so that all bound variables are pairwise distinct and distinct from a fresh variable $x_0$ (and from fresh helper variables $?f_\psi$ introduced below, and from $?x, ?z$).

For any subformula $\psi$ of $\varphi$, define its augmented free-variable set
$$F(\psi) := \{?x_0\} \cup \{?v : v \in \mathrm{FV}(\psi)\},$$
which is always **nonempty** (since $?x_0 \in F(\psi)$). For any finite nonempty set of variables $V$, write the basic graph pattern
$$\mathrm{Dom}(V) := \bigwedge_{?v \in V} (?v, p_D, c_0).$$
*(Clearly $\llbracket \mathrm{Dom}(V) \rrbracket_G = \{\mu : V \to V_G\}$ for every finite RDF graph $G$ — in particular $\emptyset$ if $V_G = \emptyset$.)*

Construct a projection-free SPARQL graph pattern $P_\psi$ inductively on $\psi$:
1. **Atom $E(u, v)$:** $P_{E(u, v)} := \mathrm{Dom}(\{?x_0, ?u, ?v\}) \;\mathrm{AND}\; (?u, p_E, ?v)$.
2. **Atom $u = v$:** $P_{u = v} := \mathrm{Dom}(\{?x_0, ?u, ?v\}) \;\mathrm{FILTER}\; (?u = ?v)$.
3. **Conjunction $\psi_1 \land \psi_2$:** $P_{\psi_1 \land \psi_2} := P_{\psi_1} \;\mathrm{AND}\; P_{\psi_2}$.
4. **Negation $\neg \psi$:** pick a fresh variable $?f$ not occurring in $P_\psi$ or $F(\psi)$, and set
   $$P_{\neg \psi} := \bigl(\mathrm{Dom}(F(\psi)) \;\mathrm{OPT}\; (P_\psi \;\mathrm{AND}\; (?x_0, p_D, ?f))\bigr) \;\mathrm{FILTER}\; (\neg\mathrm{bound}(?f)).$$
5. **Universal quantification $\forall y\,\psi$** (where $y \neq x_0$): let $S := F(\forall y\,\psi) = F(\psi) \setminus \{?y\}$ (nonempty since $?x_0 \in S$), and set
   $$P_{\forall y\,\psi} := \bigl(\mathrm{Dom}(S) \;\mathrm{OPT}\; (P_{\neg\psi} \;\mathrm{AND}\; (?y, p_D, c_0))\bigr) \;\mathrm{FILTER}\; (\neg\mathrm{bound}(?y)).$$

*(Note: The construction takes polynomial time in $|\varphi|$ — in fact linear size except for the $\mathrm{Dom}(F(\psi))$ guards, yielding total size $O(|\varphi|^2)$.)*

**Lemma 1 (Exact FO Translation).** *For every subformula $\psi$ of $\varphi$ and every finite RDF graph $G \subseteq \mathcal{T}$:*
1. *If $V_G = \emptyset$, then $\llbracket P_\psi \rrbracket_G = \emptyset$.*
2. *If $V_G \neq \emptyset$, then*
   $$\llbracket P_\psi \rrbracket_G = \bigl\{\mu : F(\psi) \to V_G \;\big|\; H(G) \models \psi(\mu)\bigr\},$$
   *where $\psi(\mu)$ interprets each free variable $v \in \mathrm{FV}(\psi)$ as $\mu(?v) \in V_G$.*

*Proof.* By structural induction on $\psi$. Notice every mapping in $\llbracket P_\psi \rrbracket_G$ binds all variables in $F(\psi)$ to elements of $V_G$ (and no others), and whenever $V_G = \emptyset$, $\llbracket \mathrm{Dom}(V) \rrbracket_G = \emptyset$ for every nonempty $V$, immediately yielding (1) in all five cases. Now assume $V_G \neq \emptyset$.

- **Case $E(u, v)$:** $\mu \in \llbracket \mathrm{Dom}(\{?x_0, ?u, ?v\}) \;\mathrm{AND}\; (?u, p_E, ?v) \rrbracket_G$ iff $\mathrm{dom}(\mu) = \{?x_0, ?u, ?v\} = F(E(u, v))$, $\mu(?x_0), \mu(?u), \mu(?v) \in V_G$, and $(\mu(?u), p_E, \mu(?v)) \in G$, i.e., $(\mu(?u), \mu(?v)) \in E_G$. *(Works identically if $u = v$ or $u = x_0$ or $v = x_0$.)*
- **Case $u = v$:** $\mu \in \llbracket \mathrm{Dom}(\{?x_0, ?u, ?v\}) \;\mathrm{FILTER}\; (?u = ?v) \rrbracket_G$ iff $\mathrm{dom}(\mu) = \{?x_0, ?u, ?v\} = F(u = v)$, $\mu$ maps into $V_G \subseteq \mathcal{U} \cup \mathcal{B}$, and $\mu(?u) = \mu(?v)$ (no 3-valued error occurs since $?u, ?v$ are bound to IRIs/blank nodes).
- **Case $\psi_1 \land \psi_2$:** By IH, $\mu_1 \in \llbracket P_{\psi_1} \rrbracket_G$ and $\mu_2 \in \llbracket P_{\psi_2} \rrbracket_G$ have domains $F(\psi_1), F(\psi_2)$ mapping into $V_G$. Compatible pairs merge to $\mu = \mu_1 \cup \mu_2 : F(\psi_1) \cup F(\psi_2) \to V_G$ satisfying both $\psi_1(\mu)$ and $\psi_2(\mu)$; conversely every $\mu : F(\psi_1 \land \psi_2) \to V_G$ satisfying $\psi_1 \land \psi_2$ splits into compatible restrictions $\mu|_{F(\psi_1)} \in \llbracket P_{\psi_1} \rrbracket_G$ and $\mu|_{F(\psi_2)} \in \llbracket P_{\psi_2} \rrbracket_G$.
- **Case $\neg \psi$:** Write $R := P_\psi \;\mathrm{AND}\; (?x_0, p_D, ?f)$. Since $?f$ is fresh and $\mathrm{dom}(\mu') = F(\psi)$ for every $\mu' \in \llbracket P_\psi \rrbracket_G$ by IH, every mapping in $\llbracket R \rrbracket_G$ binds $?f$ and has restriction to $F(\psi)$ inside $\llbracket P_\psi \rrbracket_G$. Conversely, for every $\mu \in \llbracket P_\psi \rrbracket_G$, since $\mu(?x_0) \in V_G$, the triple $(\mu(?x_0), p_D, c_0)$ lies in $G$, so $\mu \cup \{?f \mapsto c_0\} \in \llbracket R \rrbracket_G$ is compatible with $\mu$. Therefore, for any $\mu \in \llbracket \mathrm{Dom}(F(\psi)) \rrbracket_G$:
  - if $\mu \in \llbracket P_\psi \rrbracket_G$, every extension of $\mu$ in $\llbracket \mathrm{Dom}(F(\psi)) \;\mathrm{OPT}\; R \rrbracket_G$ comes from $\llbracket \mathrm{Dom}(F(\psi)) \rrbracket_G \Join \llbracket R \rrbracket_G$ and thus binds $?f$, so it is removed by `FILTER(¬bound(?f))`;
  - if $\mu \notin \llbracket P_\psi \rrbracket_G$, then $\mu$ is incompatible with every mapping in $\llbracket R \rrbracket_G$, so $\mu$ belongs to $\llbracket \mathrm{Dom}(F(\psi)) \rrbracket_G \setminus \llbracket R \rrbracket_G$ (with $?f \notin \mathrm{dom}(\mu)$) and is kept by `FILTER(¬bound(?f))`.
  Hence $\llbracket P_{\neg \psi} \rrbracket_G = \llbracket \mathrm{Dom}(F(\psi)) \rrbracket_G \setminus \llbracket P_\psi \rrbracket_G = \{\mu : F(\psi) \to V_G \mid H(G) \models \neg\psi(\mu)\}$.
- **Case $\forall y\,\psi$:** Write $R := P_{\neg\psi} \;\mathrm{AND}\; (?y, p_D, c_0)$. By IH (already applied to $\neg\psi$ above), $\llbracket P_{\neg\psi} \rrbracket_G = \{\nu : F(\psi) \to V_G \mid H(G) \models \neg\psi(\nu)\}$. Since $F(\psi) \cup \{?y\} = S \cup \{?y\}$, we have
  $$\llbracket R \rrbracket_G = \{\nu : S \cup \{?y\} \to V_G \mid H(G) \models \neg\psi(\nu)\}$$
  (this holds whether $?y \in F(\psi)$ or $?y \notin F(\psi)$!). For any $\mu \in \llbracket \mathrm{Dom}(S) \rrbracket_G$:
  - if there exists $b \in V_G$ with $H(G) \models \neg\psi(\mu \cup \{?y \mapsto b\})$, then $\mu \cup \{?y \mapsto b\} \in \llbracket R \rrbracket_G$ is compatible with $\mu$, so every extension of $\mu$ in $\llbracket \mathrm{Dom}(S) \;\mathrm{OPT}\; R \rrbracket_G$ binds $?y$ and is removed by `FILTER(¬bound(?y))`;
  - if $H(G) \models \psi(\mu \cup \{?y \mapsto b\})$ for all $b \in V_G$ (which is nonempty by hypothesis — note that if $?y \notin \mathrm{FV}(\psi)$ and $H(G) \models \neg\psi(\mu)$, picking any $b \in V_G$ puts $\mu \cup \{?y \mapsto b\} \in \llbracket R \rrbracket_G$ and removes $\mu$!), then $\mu$ is incompatible with every mapping in $\llbracket R \rrbracket_G$, so $\mu$ survives with exact domain $S = F(\forall y\,\psi)$ and $?y \notin \mathrm{dom}(\mu)$.
  Hence $\llbracket P_{\forall y\,\psi} \rrbracket_G = \{\mu : S \to V_G \mid H(G) \models (\forall y\,\psi)(\mu)\}$. $\square$

Now define the LDQL query:
$$q_\varphi \;:=\; \underbrace{\bigl(\pi_\emptyset \langle \varepsilon, P_\varphi \rangle\bigr)}_{q_{\varphi,\mathrm{guard}}} \;\mathrm{AND}\; \underbrace{\bigl(\mathrm{SEED}\; ?x\; \langle \varepsilon, (?x, p_{\mathrm{hit}}, ?z) \rangle\bigr)}_{q_{\mathrm{bad}}}.$$

---

## 3. Correctness & $\Pi^0_1$-Hardness

**Claim 2.** *$\varphi$ is finitely unsatisfiable (i.e., has no finite nonempty model $H = (V, E)$) if and only if $q_\varphi$ is Web-safe.*

*Proof.*
**($\Rightarrow$) $\varphi$ finitely unsatisfiable $\implies$ $q_\varphi$ Web-safe.**
Let $W = (D, \mathrm{adoc})$ be any finite Web of Linked Data and let $S \subseteq \mathcal{U}$ be any finite set of URIs. Let $G := G_W(S)$, which is a finite subset of $\mathcal{T}$.
- If $V_G = \emptyset$, then $\llbracket P_\varphi \rrbracket_G = \emptyset$ by Lemma 1(1).
- If $V_G \neq \emptyset$, then $H(G)$ is a finite nonempty $\{E\}$-structure; since $\varphi$ has no finite nonempty model, $H(G) \not\models \varphi$, so $\llbracket P_\varphi \rrbracket_G = \emptyset$ by Lemma 1(2).
In both cases $\llbracket q_{\varphi,\mathrm{guard}} \rrbracket_W^S = \emptyset$, hence $\llbracket q_\varphi \rrbracket_W^S = \emptyset \Join \llbracket q_{\mathrm{bad}} \rrbracket_W^S = \emptyset$. Therefore, the trivial algorithm that performs **zero** URI lookups and always returns $\emptyset$ correctly computes $\llbracket q_\varphi \rrbracket_W^S$ for every finite $W$ and every finite $S$. Thus $q_\varphi$ is Web-safe.

**($\Leftarrow$) $\varphi$ finitely satisfiable $\implies$ $q_\varphi$ not Web-safe.**
Suppose $H = (V, E)$ is a finite nonempty model of $\varphi$. Identifying $V$ with $|V|$ pairwise distinct URIs in $\mathcal{U}$ (disjoint from $\{p_D, p_E, p_{\mathrm{hit}}, c_0\}$), construct a document $d_H \in \mathcal{D}$ with finite triple set
$$\mathrm{data}(d_H) := \{(v, p_D, c_0) : v \in V\} \cup \{(v, p_E, w) : (v, w) \in E\}.$$
Clearly $H(\mathrm{data}(d_H)) = H$, and $\mathrm{data}(d_H)$ contains no triple with predicate $p_{\mathrm{hit}}$ (since $p_{\mathrm{hit}} \notin \{p_D, p_E\}$).

Fix a URI $u_0 \in \mathcal{U}$ and seed set $S_0 := \{u_0\}$. Define the finite Web $W_0 := (\{d_H\}, \mathrm{adoc}_0)$ where $\mathrm{dom}(\mathrm{adoc}_0) = \{u_0\}$ and $\mathrm{adoc}_0(u_0) = d_H$. (Note $\mathrm{adoc}_0$ is surjective onto $\{d_H\}$.)
Compute $\llbracket q_\varphi \rrbracket_{W_0}^{S_0}$:
- For any $u \in \mathcal{U}$: if $u \neq u_0$, then $u \notin \mathrm{dom}(\mathrm{adoc}_0)$, so $\llbracket \varepsilon \rrbracket_u^{W_0} = \emptyset$ and $\llbracket \langle \varepsilon, (?x, p_{\mathrm{hit}}, ?z) \rangle \rrbracket_{W_0}^{\{u\}} = \emptyset$; if $u = u_0$, the default graph is $\mathrm{data}(d_H)$, which contains no $p_{\mathrm{hit}}$-triple, so again $\llbracket \langle \varepsilon, (?x, p_{\mathrm{hit}}, ?z) \rangle \rrbracket_{W_0}^{\{u_0\}} = \emptyset$.
- Hence $\llbracket q_{\mathrm{bad}} \rrbracket_{W_0}^{S_0} = \emptyset$, and therefore $\llbracket q_\varphi \rrbracket_{W_0}^{S_0} = \emptyset$.

Now suppose for contradiction that $q_\varphi$ is Web-safe, witnessed by an algorithm $A$ (which may even depend arbitrarily on $q_\varphi$ and $S_0$). When executed on $(W_0, S_0)$, $A$ terminates after performing a **finite** set $L \subseteq \mathcal{U}$ of URI lookups and outputs $\emptyset$. Because $\mathcal{U}$ is infinite, pick a fresh URI
$$v^* \in \mathcal{U} \setminus (L \cup \{u_0\} \cup V \cup \{p_D, p_E, p_{\mathrm{hit}}, c_0\}),$$
let $d^* \in \mathcal{D} \setminus \{d_H\}$ be a fresh document with $\mathrm{data}(d^*) := \{(v^*, p_{\mathrm{hit}}, c_0)\}$, and define the finite Web $W_1 := (\{d_H, d^*\}, \mathrm{adoc}_1)$ by setting $\mathrm{dom}(\mathrm{adoc}_1) = \{u_0, v^*\}$, $\mathrm{adoc}_1(u_0) = d_H$, and $\mathrm{adoc}_1(v^*) = d^*$. (Again $D_1$ is finite, $\mathrm{adoc}_1$ is surjective onto $D_1$, and neither document uses blank nodes, so $W_1$ is a valid finite Web of Linked Data.)

Compare $\llbracket q_\varphi \rrbracket_{W_1}^{S_0}$ with the output of $A$ on $(W_1, S_0)$:
1. For $q_{\varphi,\mathrm{guard}}$: since $S_0 = \{u_0\}$ and $\mathrm{adoc}_1(u_0) = d_H$, we have $G_{W_1}(S_0) = \mathrm{data}(d_H)$, so $H(G_{W_1}(S_0)) = H \models \varphi$. By Lemma 1(2), $\llbracket P_\varphi \rrbracket_{\mathrm{data}(d_H)} = \{\{?x_0 \mapsto v\} : v \in V\} \neq \emptyset$ (as $V \neq \emptyset$). Hence $\llbracket q_{\varphi,\mathrm{guard}} \rrbracket_{W_1}^{S_0} = \{\mu_\emptyset\}$.
2. For $q_{\mathrm{bad}}$: taking $u = v^* \in \mathcal{U}$, we have $G_{W_1}(\{v^*\}) = \mathrm{data}(d^*) = \{(v^*, p_{\mathrm{hit}}, c_0)\}$, so $\{?x \mapsto v^*, ?z \mapsto c_0\} \in \llbracket \langle \varepsilon, (?x, p_{\mathrm{hit}}, ?z) \rangle \rrbracket_{W_1}^{\{v^*\}} \Join \{\{?x \mapsto v^*\}\} \subseteq \llbracket q_{\mathrm{bad}} \rrbracket_{W_1}^{S_0}$.
3. Joining (1) and (2) gives $\{?x \mapsto v^*, ?z \mapsto c_0\} \in \llbracket q_\varphi \rrbracket_{W_1}^{S_0}$, so $\llbracket q_\varphi \rrbracket_{W_1}^{S_0} \neq \emptyset$.
4. Yet on $(W_1, S_0)$, every URI lookup $u \in L$ made by $A$ receives the **exact same** response as on $(W_0, S_0)$ (since $v^* \notin L$, $\mathrm{adoc}_1(u) = \mathrm{adoc}_0(u)$ if $u = u_0$, and both are undefined if $u \in L \setminus \{u_0\}$). Therefore $A$ follows the identical computation and outputs $\emptyset \neq \llbracket q_\varphi \rrbracket_{W_1}^{S_0}$, a contradiction!

Thus $q_\varphi$ is not Web-safe. $\square$

By **Trachtenbrot's theorem** [5], finite satisfiability of first-order logic over a single binary relation symbol $E$ is undecidable ($\Sigma^0_1$-complete), so its complement — finite unsatisfiability — is $\Pi^0_1$-complete (in particular not recursively enumerable). Since $\varphi \mapsto q_\varphi$ is a computable (polynomial-time) many-one reduction from finite unsatisfiability to Web-safeness of LDQL queries, Claim 2 proves that LDQL Web-safeness is $\Pi^0_1$-hard and hence undecidable. This completes the proof of Theorem 1. $\blacksquare$

---

## References

1. O. Hartig and J. Pérez, *LDQL: A Query Language for the Web of Linked Data*, ISWC 2015, LNCS **9366**, pp. 73–91, `doi:10.1007/978-3-319-25007-6_5` (extended version `arXiv:1507.04614v2`).
2. O. Hartig and J. Pérez, *LDQL: A query language for the Web of Linked Data*, J. Web Semantics **41**, pp. 9–29, 2016, `doi:10.1016/j.websem.2016.10.001`.
3. J. Pérez, M. Arenas, and C. Gutierrez, *Semantics and complexity of SPARQL*, ACM Trans. Database Syst. **34**(3), pp. 1–45, 2009, `doi:10.1145/1567274.1567278`.
4. M. Arenas, C. Gutierrez, and J. Pérez, *On the Semantics of SPARQL*, in *Semantic Web Information Management*, chap. 13, pp. 281–307, Springer, 2009.
5. B. A. Trachtenbrot, *The impossibility of an algorithm for the decision problem for finite domains*, Dokl. Akad. Nauk SSSR **70**, pp. 569–572, 1950.
