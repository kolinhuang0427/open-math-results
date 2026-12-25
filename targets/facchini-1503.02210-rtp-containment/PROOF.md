# Proof: Containment of Regular Tree Patterns Is `PSPACE`-Complete

## Theorem

Let $\mathrm{RTP}$ be the positive forward fragment of Regular XPath without disjunction and union (Facchini–Hirai–Marx–Sherkhonov, `arXiv:1503.02210v2`, June 6, 2015; *LMCS* **11**(2:4), 2015):
$$\phi ::= p \mid \top \mid \phi \land \phi \mid \langle \alpha \rangle \phi, \qquad \alpha ::= \downarrow \mid {?}\phi \mid \alpha ; \alpha \mid \alpha^*,$$
and let $\mathrm{RTP}^{\neg,\vee}$ extend $\mathrm{RTP}$ with negated atomic labels $\neg p$, node disjunction $\phi \lor \phi$, and path union $\alpha \cup \alpha$ (still disallowing negation of modal formulas $\langle\alpha\rangle\phi$). Over finite unranked trees — both single-labeled (XML) trees and multi-labeled trees — the containment problem is **`PSPACE`-complete** for:

1. node containment ($\phi \subseteq \psi$),
2. unary path containment ($\alpha \subseteq^1 \beta$), and
3. binary path containment ($\alpha \subseteq^2 \beta$),

for $\mathrm{RTP}$ as well as $\mathrm{RTP}^\neg$, $\mathrm{RTP}^\vee$, and $\mathrm{RTP}^{\neg,\vee}$.

This resolves the open problem in Section 5 (p. 23) of *LMCS* **11**(2:4):1–25 (2015) in favor of `PSPACE`.

> **Remark (Why `PSPACE` rather than `EXPTIME`):** Unlike full Regular XPath (where negation of $\langle\alpha\rangle\phi$ introduces universal path modalities $[\downarrow^*](\langle\downarrow\rangle 0 \land \langle\downarrow\rangle 1)$ that force alternating polynomial-space recursion trees of exponential depth), in $\mathrm{RTP}^{\neg,\vee}$ the left-hand side $\phi$ contains only existential modalities $\langle\alpha\rangle$ and the negated right-hand side $\neg\psi$ contains only universal child modalities $[\downarrow]$ with no $\langle\downarrow\rangle$. Consequently, at any AST node $\langle\alpha\rangle\chi$ of $\phi$, at most one recursive thread stays at that AST node while every test filter $?\eta$ and target $\chi$ strictly decreases AST depth. This collapses the decision procedure from `APSPACE` (`EXPTIME`) to `NPSPACE` (`PSPACE`).

---

## Part 1: Upper Bound (`PSPACE`) for $\mathrm{RTP}^{\neg,\vee}$

We give a self-contained `NPSPACE` decision procedure for node containment $\phi \subseteq \psi$ in $\mathrm{RTP}^{\neg,\vee}$ (requiring no translation to $\mathrm{ECTL}$ or external black boxes). By Immerman–Szelepcsényi ($\mathrm{coNPSPACE} = \mathrm{NPSPACE}$) and Savitch's theorem ($\mathrm{NPSPACE} = \mathrm{PSPACE}$), node containment is in `PSPACE`.

Here a finite tree is $T = (N, E, r, \rho)$ with $N$ finite and nonempty, root $r$, child relation $E$, and labeling $\rho : N \to 2^{\Sigma}$ (with $|\rho(v)| = 1$ in the single-labeled case and $\rho(v)$ finite, possibly empty, in the multi-labeled case). We denote by $\Sigma_{\phi,\psi} \subseteq \Sigma$ the finite set of label symbols occurring in $\phi$ or $\psi$, and by $|\phi|, |\psi|$ the number of AST nodes of $\phi, \psi$ respectively. Since all formulas are forward, $\phi \subseteq \psi$ holds iff there is no finite tree $T$ with root $r$ such that $T, r \models \phi$ and $T, r \not\models \psi$ (indeed, if $T, v \models \phi$ and $T, v \not\models \psi$, the rooted subtree $T.v$ satisfies $T.v, v \models \phi$ and $T.v, v \not\models \psi$).

### Lemma 1 (Finite Label Alphabet)

Fix a fresh label $z \in \Sigma \setminus \Sigma_{\phi,\psi}$. Define the finite alphabet of node label sets:
$$\mathcal{L}_{\mathrm{SL}} := \{\{p\} : p \in \Sigma_{\phi,\psi}\} \cup \{\{z\}\} \quad\text{(single-labeled)}, \qquad \mathcal{L}_{\mathrm{ML}} := 2^{\Sigma_{\phi,\psi}} \quad\text{(multi-labeled)}.$$
Then $\phi \not\subseteq \psi$ iff there exists a finite tree $T = (N, E, r, \rho)$ with $\rho(v) \in \mathcal{L}$ for all $v \in N$ such that $T, r \models \phi$ and $T, r \not\models \psi$.

*Proof.* ($\Leftarrow$) Immediate. ($\Rightarrow$) Given a finite counterexample $(T, r)$, define $T' = (N, E, r, \rho')$ by setting $\rho'(v) := \rho(v) \cap \Sigma_{\phi,\psi}$ in the multi-labeled case, and in the single-labeled case setting $\rho'(v) := \rho(v)$ if $\rho(v) \subseteq \Sigma_{\phi,\psi}$ and $\rho'(v) := \{z\}$ otherwise. For every $v \in N$ and every $p \in \Sigma_{\phi,\psi}$, we have $p \in \rho'(v) \iff p \in \rho(v)$. By simultaneous structural induction on node subformulas $\theta$ and path subformulas $\alpha$ of $\phi$ and $\psi$, we have $T', v \models \theta \iff T, v \models \theta$ and $\llbracket\alpha\rrbracket_{T'} = \llbracket\alpha\rrbracket_T$. $\square$

Note that $|\mathcal{L}_{\mathrm{SL}}| = |\Sigma_{\phi,\psi}| + 1$ (so elements take $O(\log(|\Sigma_{\phi,\psi}| + 1))$ bits) and $|\mathcal{L}_{\mathrm{ML}}| = 2^{|\Sigma_{\phi,\psi}|}$ (so elements take $|\Sigma_{\phi,\psi}| \le |\phi| + |\psi|$ bits). Note also that $\mathcal{L}_{\mathrm{SL}}$ and $\mathcal{L}_{\mathrm{ML}}$ are both nonempty even when $\Sigma_{\phi,\psi} = \emptyset$.

---

### Lemma 2 (Thompson NFA Representation and Closure Set $\operatorname{At}(\psi)$)

For every path expression $\alpha$ of $\mathrm{RTP}^{\neg,\vee}$, the standard Thompson construction yields a finite automaton $\mathcal{N}(\alpha) = (Q_\alpha, q_0^\alpha, q_{\mathrm{acc}}^\alpha, \delta_\alpha)$ with transitions $(q, \lambda, q') \in \delta_\alpha$ labeled by $\lambda \in \{\varepsilon, \downarrow\} \cup \{{?}\eta : {?}\eta \text{ occurs directly in } \alpha\}$:

- $\alpha = \downarrow$: two states $s, t$, transition $(s, \downarrow, t)$.
- $\alpha = {?}\eta$: two states $s, t$, transition $(s, {?}\eta, t)$.
- $\alpha = \alpha_1 ; \alpha_2$: disjoint union of $\mathcal{N}(\alpha_1), \mathcal{N}(\alpha_2)$ with $(q_{\mathrm{acc}}^{\alpha_1}, \varepsilon, q_0^{\alpha_2})$, start $q_0^{\alpha_1}$, accept $q_{\mathrm{acc}}^{\alpha_2}$.
- $\alpha = \alpha_1 \cup \alpha_2$: disjoint union plus fresh $s, t$ with $(s, \varepsilon, q_0^{\alpha_i})$ and $(q_{\mathrm{acc}}^{\alpha_i}, \varepsilon, t)$ ($i=1,2$).
- $\alpha = \alpha_1^*$: $\mathcal{N}(\alpha_1)$ plus fresh $s, t$ with $(s, \varepsilon, q_0^{\alpha_1})$, $(s, \varepsilon, t)$, $(q_{\mathrm{acc}}^{\alpha_1}, \varepsilon, q_0^{\alpha_1})$, $(q_{\mathrm{acc}}^{\alpha_1}, \varepsilon, t)$.

By straightforward structural induction on $\alpha$:
1. $|Q_\alpha| \le 2|\alpha|$ (in every case: $2 \le 2\cdot 1$; $|Q_1|+|Q_2| \le 2|\alpha_1|+2|\alpha_2| < 2(1+|\alpha_1|+|\alpha_2|)$; $2+|Q_1|+|Q_2| \le 2(1+|\alpha_1|+|\alpha_2|)$; $2+|Q_1| \le 2(1+|\alpha_1|)$).
2. Define a **run of $\mathcal{N}(\alpha)$ in a tree $T$** to be a finite sequence $(q^{(0)}, v^{(0)}), (q^{(1)}, v^{(1)}), \dots, (q^{(m)}, v^{(m)})$ ($m \ge 0$) with $q^{(i)} \in Q_\alpha$ and $v^{(i)} \in N(T)$ such that for each $0 \le i < m$ there is a transition $(q^{(i)}, \lambda_i, q^{(i+1)}) \in \delta_\alpha$ satisfying:
   - $v^{(i+1)} = v^{(i)}$ if $\lambda_i = \varepsilon$;
   - $v^{(i+1)} = v^{(i)}$ and $T, v^{(i)} \models \eta$ if $\lambda_i = {?}\eta$;
   - $(v^{(i)}, v^{(i+1)}) \in E(T)$ if $\lambda_i = \downarrow$.
   Then for all $u, w \in N(T)$, $(u, w) \in \llbracket\alpha\rrbracket_T$ iff there exists a finite run of $\mathcal{N}(\alpha)$ in $T$ from $(q_0^\alpha, u)$ to $(q_{\mathrm{acc}}^\alpha, w)$.
3. For each state $q \in Q_\alpha$ and node formula $\chi$, write $T, v \models \langle\alpha, q\rangle\chi$ iff there exists a finite run of $\mathcal{N}(\alpha)$ in $T$ from $(q, v)$ to $(q_{\mathrm{acc}}^\alpha, w)$ for some $w \in N(T)$ with $T, w \models \chi$. In particular, $T, v \models \langle\alpha, q_0^\alpha\rangle\chi \iff T, v \models \langle\alpha\rangle\chi$.

Now define the **finite atom set** $\operatorname{At}(\psi)$ and the embedding $\iota_\psi$ of node subformulas of $\psi$ into $\operatorname{At}(\psi)$ (sending $\langle\alpha\rangle\chi \mapsto \langle\alpha, q_0^\alpha\rangle\chi$ and fixing $\top, p, \neg p, \psi_1 \land \psi_2, \psi_1 \lor \psi_2$) by recursion on the subformulas of $\psi$:
- $\operatorname{At}(\top) = \{\top\}$, $\operatorname{At}(p) = \{p\}$, $\operatorname{At}(\neg p) = \{\neg p\}$;
- $\operatorname{At}(\psi_1 \land \psi_2) = \{\psi_1 \land \psi_2\} \cup \operatorname{At}(\psi_1) \cup \operatorname{At}(\psi_2)$;
- $\operatorname{At}(\psi_1 \lor \psi_2) = \{\psi_1 \lor \psi_2\} \cup \operatorname{At}(\psi_1) \cup \operatorname{At}(\psi_2)$;
- $\operatorname{At}(\langle\alpha\rangle\chi) = \{\langle\alpha, q\rangle\chi : q \in Q_\alpha\} \cup \operatorname{At}(\chi) \cup \bigcup_{{?}\eta \in \delta_\alpha} \operatorname{At}(\eta)$.

Notice that distinct occurrences of subformulas (if needed) are distinguished syntactically, and $|\operatorname{At}(\psi)| \le 2|\psi|$ (each $\top, p, \neg p, \land, \lor$ node contributes $1 < 2$, and each $\langle\alpha\rangle\chi$ node contributes $|Q_\alpha| \le 2|\alpha|$ plus the atoms of its strict subformulas $\chi$ and $\eta$).

Define the **rank** $\operatorname{rk} : \operatorname{At}(\psi) \to \mathbb{N}$ by:
- $\operatorname{rk}(\top) = \operatorname{rk}(p) = \operatorname{rk}(\neg p) = 0$;
- $\operatorname{rk}(\psi_1 \land \psi_2) = \operatorname{rk}(\psi_1 \lor \psi_2) = 1 + \max(\operatorname{rk}(\psi_1), \operatorname{rk}(\psi_2))$;
- $\operatorname{rk}(\langle\alpha, q\rangle\chi) = 1 + \max\big(\{\operatorname{rk}(\iota_\psi(\chi))\} \cup \{\operatorname{rk}(\iota_\psi(\eta)) : (q_1, {?}\eta, q_2) \in \delta_\alpha\}\big)$.

This is well-defined because $\chi$ and every $\eta$ appearing as a top-level test transition of $\mathcal{N}(\alpha)$ are strict subformulas of $\langle\alpha\rangle\chi$.

*(In the rest of the proof we suppress $\iota_\psi$ and write $\psi_1, \psi_2, \chi, \eta$ directly for their images in $\operatorname{At}(\psi)$.)*

---

### Local Saturation and $\operatorname{Next}$

A subset $F \subseteq \operatorname{At}(\psi)$ is **locally saturated with respect to $L \in \mathcal{L}$** if:
1. $\top \notin F$;
2. for every $p \in F$, $p \notin L$; and for every $\neg p \in F$, $p \in L$;
3. for every $(\psi_1 \land \psi_2) \in F$, either $\psi_1 \in F$ or $\psi_2 \in F$;
4. for every $(\psi_1 \lor \psi_2) \in F$, both $\psi_1 \in F$ and $\psi_2 \in F$;
5. for every $\langle\alpha, q\rangle\chi \in F$:
   - if $q = q_{\mathrm{acc}}^\alpha$, then $\chi \in F$;
   - if $(q, \varepsilon, q') \in \delta_\alpha$, then $\langle\alpha, q'\rangle\chi \in F$;
   - if $(q, {?}\eta, q') \in \delta_\alpha$, then either $\eta \in F$ or $\langle\alpha, q'\rangle\chi \in F$.

Define the universal child obligation:
$$\operatorname{Next}(F) := \{\langle\alpha, q'\rangle\chi \in \operatorname{At}(\psi) : \langle\alpha, q\rangle\chi \in F \text{ and } (q, \downarrow, q') \in \delta_\alpha\}.$$

A **validly $F$-decorated tree** is a pair $(T, F_T)$ where $T = (N, E, r, \rho)$ is a finite tree with $\rho(v) \in \mathcal{L}$ for all $v \in N$, and $F_T : N \to 2^{\operatorname{At}(\psi)}$ assigns to every $v \in N$ a set $F_T(v)$ that is locally saturated with respect to $\rho(v)$ and satisfies $\operatorname{Next}(F_T(v)) \subseteq F_T(c)$ for every edge $(v, c) \in E$.

---

### Lemma 3 (Refutation Soundness)

If $(T, F_T)$ is a validly $F$-decorated tree, then for every $v \in N(T)$ and every $\xi \in F_T(v)$, we have $T, v \not\models \xi$.

*Proof.* By induction on $\operatorname{rk}(\xi)$.
- $\operatorname{rk}(\xi) = 0$: By (1), $\xi \neq \top$. If $\xi = p$, then $p \notin \rho(v)$ by (2), so $T, v \not\models p$. If $\xi = \neg p$, then $p \in \rho(v)$ by (2), so $T, v \not\models \neg p$.
- $\xi = \psi_1 \land \psi_2$: By (3), $\psi_i \in F_T(v)$ for some $i \in \{1, 2\}$. Since $\operatorname{rk}(\psi_i) < \operatorname{rk}(\xi)$, the IH gives $T, v \not\models \psi_i$, so $T, v \not\models \psi_1 \land \psi_2$.
- $\xi = \psi_1 \lor \psi_2$: By (4), both $\psi_1, \psi_2 \in F_T(v)$, so by the IH $T, v \not\models \psi_1$ and $T, v \not\models \psi_2$, hence $T, v \not\models \psi_1 \lor \psi_2$.
- $\xi = \langle\alpha, q\rangle\chi$: Suppose for contradiction that there exist $v_0 \in N(T)$, $q_0 \in Q_\alpha$, and a finite accepting run $(q_0, v_0), (q_1, v_1), \dots, (q_m, v_m)$ of $\mathcal{N}(\alpha)$ in $T$ with $\langle\alpha, q_0\rangle\chi \in F_T(v_0)$, $q_m = q_{\mathrm{acc}}^\alpha$, and $T, v_m \models \chi$. Choose such a pair $(v_0, \text{run})$ minimizing the length $m \ge 0$ (for fixed $\alpha, \chi$).
  - If $m = 0$, then $q_0 = q_{\mathrm{acc}}^\alpha$, so $\chi \in F_T(v_0)$ by (5). Since $\operatorname{rk}(\chi) < \operatorname{rk}(\langle\alpha, q_0\rangle\chi)$, the outer IH yields $T, v_0 \not\models \chi$, contradiction.
  - If $m > 0$, let $(q_0, \lambda_0, q_1) \in \delta_\alpha$ be the first transition:
    - $\lambda_0 = \varepsilon$ ($v_1 = v_0$): by (5), $\langle\alpha, q_1\rangle\chi \in F_T(v_0)$, giving a shorter valid run of length $m - 1$, contradiction.
    - $\lambda_0 = {?}\eta$ ($v_1 = v_0$, $T, v_0 \models \eta$): by (5), either $\eta \in F_T(v_0)$ (contradicting $T, v_0 \models \eta$ by the outer IH since $\operatorname{rk}(\eta) < \operatorname{rk}(\langle\alpha, q_0\rangle\chi)$) or $\langle\alpha, q_1\rangle\chi \in F_T(v_0)$ (giving a shorter run of length $m - 1$, contradiction).
    - $\lambda_0 = \downarrow$ ($(v_0, v_1) \in E(T)$): then $\langle\alpha, q_1\rangle\chi \in \operatorname{Next}(F_T(v_0)) \subseteq F_T(v_1)$, giving a shorter run of length $m - 1$ from $(q_1, v_1)$, contradiction. $\square$

*(Notice that the minimum-length argument handles arbitrary $\varepsilon$-cycles and zero-step test loops such as $({?}\eta)^*$ or $(\downarrow^*)^*$ without any acyclicity assumption.)*

---

### Lemma 4 (Composition of Decorated Trees)

1. **Monotonicity:** If $T_1 = (N_1, E_1, r_1, \rho_1)$ is a rooted subtree of $T = (N, E, r, \rho)$ sharing the root $r = r_1$ (i.e., $N_1 \subseteq N$, $E_1 \subseteq E$, and $\rho_1 = \rho|_{N_1}$), then for every $\theta \in \mathrm{RTP}^{\neg,\vee}$ and every $v \in N_1$, $T_1, v \models \theta \implies T, v \models \theta$, and for every path formula $\alpha$ of $\mathrm{RTP}^{\neg,\vee}$, $\llbracket\alpha\rrbracket_{T_1} \subseteq \llbracket\alpha\rrbracket_T$.
   *Proof.* Immediate simultaneous structural induction: $\mathrm{RTP}^{\neg,\vee}$ uses only $p, \neg p, \top, \land, \lor, \langle\alpha\rangle, \downarrow, {?}\eta, ;, \cup, {}^*$, and labels of nodes in $N_1$ are unchanged. $\square$
2. **Root fusion:** If $(T_1, F_{T_1})$ and $(T_2, F_{T_2})$ are validly $F$-decorated trees with disjoint node sets, $\rho_1(r_1) = \rho_2(r_2) = L$, and $F_{T_1}(r_1) = F_{T_2}(r_2) = F$, then the root fusion $T_1 \oplus T_2$ (with root $r$, $\rho(r) = L$, $F_T(r) = F$, and $\rho, F_T$ inherited from $T_1, T_2$ on all other nodes) is a validly $F$-decorated tree.
   *Proof.* Local saturation holds at $r$ (since $F$ is saturated w.r.t. $L$) and at every non-root node (inherited). Every edge $(r, c)$ comes from some $T_i$, so $\operatorname{Next}(F_T(r)) = \operatorname{Next}(F) = \operatorname{Next}(F_{T_i}(r_i)) \subseteq F_{T_i}(c) = F_T(c)$; all other edges are inherited. $\square$
3. **Child attachment:** If $(T_1, F_{T_1})$ and $(T_2, F_{T_2})$ are validly $F$-decorated trees with disjoint node sets and $\operatorname{Next}(F_{T_1}(r_1)) \subseteq F_{T_2}(r_2)$, then the tree $T$ obtained by adding the edge $(r_1, r_2)$ (keeping root $r_1$ and all labels and $F$-values unchanged) is a validly $F$-decorated tree.
   *Proof.* Local saturation is unchanged at every node; the only new edge $(r_1, r_2)$ satisfies $\operatorname{Next}(F_{T_1}(r_1)) \subseteq F_{T_2}(r_2)$ by assumption. $\square$

---

### The `NPSPACE` Algorithm

Given $\phi, \psi \in \mathrm{RTP}^{\neg,\vee}$, precompute $\mathcal{N}(\alpha)$ for every path subformula $\alpha$ appearing in $\phi$ or $\psi$, and $\operatorname{At}(\psi)$. Define the nondeterministic recursive procedure `Solve(theta, F, L)` with precondition that $F \subseteq \operatorname{At}(\psi)$ is locally saturated with respect to $L \in \mathcal{L}$:

- **`theta = T`:** accept.
- **`theta = p`:** accept iff $p \in L$.
- **`theta = ¬p`:** accept iff $p \notin L$.
- **`theta = theta_1 ∧ theta_2`:** call `Solve(theta_1, F, L)`; if it accepts, call `Solve(theta_2, F, L)` and accept iff the second call accepts.
- **`theta = theta_1 ∨ theta_2`:** nondeterministically choose $i \in \{1, 2\}$ and return `Solve(theta_i, F, L)`.
- **`theta = ⟨α⟩χ`:** initialize $q := q_0^\alpha$, $F_{\mathrm{cur}} := F$, $L_{\mathrm{cur}} := L$, $\mathrm{step} := 0$, and $M_\alpha := |Q_\alpha| \cdot 2^{|\operatorname{At}(\psi)|} \cdot |\mathcal{L}|$. While $\mathrm{step} \le M_\alpha$, nondeterministically execute one of:
  - **(A)** If $q = q_{\mathrm{acc}}^\alpha$, return `Solve(χ, F_cur, L_cur)`.
  - **(B)** Pick $(q, \varepsilon, q') \in \delta_\alpha$; set $q := q'$, $\mathrm{step} := \mathrm{step} + 1$.
  - **(C)** Pick $(q, {?}\eta, q') \in \delta_\alpha$; call `Solve(η, F_cur, L_cur)` (reject if it rejects); set $q := q'$, $\mathrm{step} := \mathrm{step} + 1$.
  - **(D)** Pick $(q, \downarrow, q') \in \delta_\alpha$; guess $L_{\mathrm{next}} \in \mathcal{L}$ and $F_{\mathrm{next}} \subseteq \operatorname{At}(\psi)$ such that $F_{\mathrm{next}}$ is locally saturated w.r.t. $L_{\mathrm{next}}$ and $\operatorname{Next}(F_{\mathrm{cur}}) \subseteq F_{\mathrm{next}}$; set $q := q'$, $F_{\mathrm{cur}} := F_{\mathrm{next}}$, $L_{\mathrm{cur}} := L_{\mathrm{next}}$, $\mathrm{step} := \mathrm{step} + 1$.
  If the loop exits with $\mathrm{step} > M_\alpha$, reject.

To decide $\phi \not\subseteq \psi$: nondeterministically guess $L \in \mathcal{L}$ and a set $F \subseteq \operatorname{At}(\psi)$ containing $\iota_\psi(\psi)$ that is locally saturated with respect to $L$, and run `Solve(φ, F, L)`.

---

### Proof of Correctness (Soundness & Completeness)

**Soundness:** We prove by structural induction on $\theta$ (subformula of $\phi$) that whenever `Solve(theta, F, L)` has an accepting run (for $F$ locally saturated w.r.t. $L$), there exists a validly $F$-decorated finite tree $(T, F_T)$ with root $r$ such that $\rho_T(r) = L$, $F_T(r) = F$, and $T, r \models \theta$.

- Base cases $\top, p, \neg p$: take the single-node tree $T = (\{r\}, \emptyset, r, r \mapsto L)$ with $F_T(r) = F$.
- $\theta = \theta_1 \land \theta_2$: by IH obtain $(T_1, F_{T_1})$ and $(T_2, F_{T_2})$ with root label $L$ and root set $F$; take their root fusion $T = T_1 \oplus T_2$. By Lemma 4(2) it is validly $F$-decorated, and by Lemma 4(1) $T, r \models \theta_1 \land \theta_2$.
- $\theta = \theta_1 \lor \theta_2$: immediate from the IH on the chosen disjunct.
- $\theta = \langle\alpha\rangle\chi$: fix an accepting execution of the `while` loop visiting $(q^{(0)}, F^{(0)}, L^{(0)}), \dots, (q^{(s)}, F^{(s)}, L^{(s)})$ with $(q^{(0)}, F^{(0)}, L^{(0)}) = (q_0^\alpha, F, L)$ and terminating via option (A) with $q^{(s)} = q_{\mathrm{acc}}^\alpha$. We show by backward induction on $i = s, s-1, \dots, 0$ that there exists a validly $F$-decorated finite tree $(T^{(i)}, F_{T^{(i)}})$ with root $r^{(i)}$ such that $\rho(r^{(i)}) = L^{(i)}$, $F_{T^{(i)}}(r^{(i)}) = F^{(i)}$, and $T^{(i)}, r^{(i)} \models \langle\alpha, q^{(i)}\rangle\chi$.
  - Base $i = s$: option (A) succeeded, so by the outer IH on $\chi$ (strictly smaller than $\langle\alpha\rangle\chi$) there is a validly $F$-decorated tree $(T^{(s)}, F_{T^{(s)}})$ rooted at $(L^{(s)}, F^{(s)})$ satisfying $\chi$, hence satisfying $\langle\alpha, q_{\mathrm{acc}}^\alpha\rangle\chi$ via the $0$-step run.
  - Step $i < s$:
    - Option (B) ($\varepsilon$): take $(T^{(i)}, F_{T^{(i)}}) := (T^{(i+1)}, F_{T^{(i+1)}})$; prepending $(q^{(i)}, r^{(i+1)})$ witnesses $\langle\alpha, q^{(i)}\rangle\chi$.
    - Option (C) (${?}\eta$): by the outer IH on $\eta$ (strictly smaller than $\langle\alpha\rangle\chi$), there is a validly $F$-decorated tree $(T_\eta, F_{T_\eta})$ rooted at $(L^{(i)}, F^{(i)})$ satisfying $\eta$. Fuse $T_\eta$ with $T^{(i+1)}$ at their roots (both have $(L^{(i)}, F^{(i)})$!). By Lemma 4(2) the result $T^{(i)}$ is validly $F$-decorated; by Lemma 4(1) $T^{(i)}, r^{(i)} \models \eta$ and $T^{(i)}, r^{(i)} \models \langle\alpha, q^{(i+1)}\rangle\chi$, so prepending $(q^{(i)}, r^{(i)})$ witnesses $T^{(i)}, r^{(i)} \models \langle\alpha, q^{(i)}\rangle\chi$.
    - Option (D) ($\downarrow$): create a single-node tree $S = (\{r^{(i)}\}, \emptyset, r^{(i)}, r^{(i)} \mapsto L^{(i)})$ with $F_S(r^{(i)}) = F^{(i)}$, and attach $T^{(i+1)}$ as a child of $r^{(i)}$ to form $T^{(i)}$. Since $F^{(i)}$ is locally saturated w.r.t. $L^{(i)}$ and $\operatorname{Next}(F^{(i)}) \subseteq F^{(i+1)}$, Lemma 4(3) shows $(T^{(i)}, F_{T^{(i)}})$ is validly $F$-decorated. Since $T^{(i)}.r^{(i+1)} = T^{(i+1)}$ still satisfies $\langle\alpha, q^{(i+1)}\rangle\chi$, prepending $(q^{(i)}, r^{(i)}) \xrightarrow{\downarrow} (q^{(i+1)}, r^{(i+1)})$ witnesses $T^{(i)}, r^{(i)} \models \langle\alpha, q^{(i)}\rangle\chi$.
  At $i = 0$, $T^{(0)}, r^{(0)} \models \langle\alpha, q_0^\alpha\rangle\chi$, i.e., $T^{(0)}, r^{(0)} \models \langle\alpha\rangle\chi$.

Finally, if the top-level algorithm accepts for some $(L, F)$ with $\iota_\psi(\psi) \in F$, we obtain a validly $F$-decorated finite tree $(T, F_T)$ with $T, r \models \phi$ and $\iota_\psi(\psi) \in F_T(r)$. By Lemma 3, $T, r \not\models \psi$, so $\phi \not\subseteq \psi$. $\square$

**Completeness:** Suppose $\phi \not\subseteq \psi$. By Lemma 1, there is a finite tree $T = (N, E, r, \rho)$ with $\rho(v) \in \mathcal{L}$ for all $v \in N$ such that $T, r \models \phi$ and $T, r \not\models \psi$. Define for each $v \in N$:
$$F_T(v) := \{\xi \in \operatorname{At}(\psi) : T, v \not\models \xi\}.$$
It is immediate from the semantics of $\mathrm{RTP}^{\neg,\vee}$ and Lemma 2 that $F_T(v)$ is locally saturated with respect to $\rho(v)$ for every $v \in N$, that $\operatorname{Next}(F_T(v)) \subseteq F_T(c)$ for every $(v, c) \in E$ (if $T, c \models \langle\alpha, q'\rangle\chi$ and $(q, \downarrow, q') \in \delta_\alpha$, then $T, v \models \langle\alpha, q\rangle\chi$), and that $\iota_\psi(\psi) \in F_T(r)$.

We prove by structural induction on $\theta$ (subformula of $\phi$) that for every $v \in N$, if $T, v \models \theta$ then `Solve(theta, F_T(v), ρ(v))` has an accepting execution.
- $\top, p, \neg p, \theta_1 \land \theta_2, \theta_1 \lor \theta_2$: immediate from the semantics and IH.
- $\theta = \langle\alpha\rangle\chi$: since $T, v \models \langle\alpha\rangle\chi$, by Lemma 2 there is a finite accepting run $(q^{(0)}, v^{(0)}), \dots, (q^{(m)}, v^{(m)})$ of $\mathcal{N}(\alpha)$ in $T$ with $q^{(0)} = q_0^\alpha$, $v^{(0)} = v$, $q^{(m)} = q_{\mathrm{acc}}^\alpha$, and $T, v^{(m)} \models \chi$. Consider the sequence of triples $\tau_i := (q^{(i)}, F_T(v^{(i)}), \rho(v^{(i)}))$ for $i = 0, \dots, m$. Whenever $\tau_i = \tau_j$ for some $0 \le i < j < m$ (never deleting the final index $m$, since $F_T$ tracks $\psi$ rather than $\chi$), delete $\tau_{i+1}, \dots, \tau_j$ and replace the representative node at slot $i$ by $v^{(j)}$ (keeping the entering transition into $v^{(i)}$ valid because $\operatorname{Next}(F_T(v^{(i-1)})) \subseteq F_T(v^{(i)}) = F_T(v^{(j)})$ and $F_T(v^{(j)})$ is locally saturated w.r.t. $\rho(v^{(j)}) = \rho(v^{(i)})$, and keeping the leaving transition from $v^{(j)}$ to $v^{(j+1)}$ valid). Repeating yields a sequence $(\tau'_0, v'_0), \dots, (\tau'_s, v'_s)$ whose prefix $\tau'_0, \dots, \tau'_{s-1}$ consists of pairwise distinct triples, hence $s \le |Q_\alpha| \cdot 2^{|\operatorname{At}(\psi)|} \cdot |\mathcal{L}| = M_\alpha$, with $\tau'_0 = (q_0^\alpha, F_T(v), \rho(v))$, $q'_s = q_{\mathrm{acc}}^\alpha$, and $v'_s = v^{(m)}$ satisfying $T, v'_s \models \chi$. Every transition $(q'_i, \lambda'_i, q'_{i+1})$ satisfies the loop rule: if $\lambda'_i = {?}\eta$, then $T, v'_i \models \eta$, so by IH `Solve(η, F_T(v'_i), ρ(v'_i))` accepts; if $\lambda'_i = \downarrow$, then by the shortcutting invariant above $\operatorname{Next}(F_T(v'_i)) \subseteq F_T(v'_{i+1})$ and $F_T(v'_{i+1})$ is locally saturated w.r.t. $\rho(v'_{i+1})$. At step $s \le M_\alpha$, option (A) invokes `Solve(χ, F_T(v'_s), ρ(v'_s))`, which accepts by IH.

At the root $r$, guessing $L = \rho(r)$ and $F = F_T(r)$ causes the algorithm to accept. $\square$

### Space Analysis

At any instant, the recursion stack of `Solve` has depth at most $\operatorname{depth}(\phi) \le |\phi|$:
- `theta_1 ∧ theta_2` calls `Solve(theta_1, ...)` and reuses the frame space before calling `Solve(theta_2, ...)`, with both $\theta_1, \theta_2$ strictly smaller than $\theta$.
- `⟨α⟩χ` executes transitions (B) and (D) iteratively in place; calls to (C) (`η`) and (A) (`χ`) strictly decrease AST depth, and (C) frees its frame before the loop continues.

Each stack frame stores:
- a pointer to the current AST node $\theta$ of $\phi$: $O(\log |\phi|)$ bits;
- $q \in Q_\alpha$: $O(\log(2|\phi|))$ bits;
- $F_{\mathrm{cur}} \subseteq \operatorname{At}(\psi)$: $|\operatorname{At}(\psi)| \le 2|\psi|$ bits;
- $L_{\mathrm{cur}} \in \mathcal{L}$: $O(\log(|\Sigma_{\phi,\psi}| + 1))$ bits (single-labeled) or $|\Sigma_{\phi,\psi}| \le |\phi| + |\psi|$ bits (multi-labeled);
- the step counter $0 \le \mathrm{step} \le M_\alpha = |Q_\alpha| \cdot 2^{|\operatorname{At}(\psi)|} \cdot |\mathcal{L}|$: $O(|\phi| + |\psi|)$ bits.

Local saturation of a guessed $F_{\mathrm{next}}$ w.r.t. $L_{\mathrm{next}}$ and inclusion $\operatorname{Next}(F_{\mathrm{cur}}) \subseteq F_{\mathrm{next}}$ are checked in $O(|\psi|^2)$ time using $O(|\psi|)$ scratch bits (by scanning each atom in $F_{\mathrm{next}}$ and its outgoing transitions in $\mathcal{N}(\alpha)$). Thus the total nondeterministic space is
$$O\big(|\phi| \cdot (|\phi| + |\psi|)\big).$$
Since $\mathrm{coNPSPACE} = \mathrm{NPSPACE} = \mathrm{PSPACE}$ (Immerman–Szelepcsényi and Savitch), node containment for $\mathrm{RTP}^{\neg,\vee}$ is in **`PSPACE`**.

---

## Part 2: Path Containment (`⊆¹`, `⊆²`) in `PSPACE`

Proposition 2.6 (p. 8) of *LMCS* **11**(2:4) applies to all `RXPath` expressions in which negation is restricted to labels — hence to $\mathrm{RTP}$, $\mathrm{RTP}^\neg$, $\mathrm{RTP}^\vee$, and $\mathrm{RTP}^{\neg,\vee}$ — over both single-labeled and multi-labeled trees:
- **(i)** $\alpha \subseteq^2 \beta \iff \alpha \subseteq^1 \beta$.
- **(ii)** For any fresh label $p \in \Sigma$ occurring in neither $\alpha$ nor $\beta$, $\alpha \subseteq^2 \beta \iff \langle\alpha\rangle\langle\downarrow\rangle p \subseteq \langle\beta\rangle\langle\downarrow\rangle p$. (In the ($\Leftarrow$) direction, given $(n, m) \in \llbracket\alpha\rrbracket_T \setminus \llbracket\beta\rrbracket_T$, we first relabel any existing occurrences of $p$ in $T$ to a fresh label $q \notin \Sigma_{\alpha,\beta} \cup \{p\}$, which preserves both $(n, m) \in \llbracket\alpha\rrbracket_T$ and $(n, m) \notin \llbracket\beta\rrbracket_T$, and then attach a new leaf $x$ labeled $\{p\}$ as a child of $m$.)
- **(iii)** $\phi \subseteq \psi \iff {?}\phi \subseteq^2 {?}\psi \iff {?}\phi \subseteq^1 {?}\psi$.

Notice that $\langle\alpha\rangle\langle\downarrow\rangle p$ and ${?}\phi$ stay within the exact same fragment ($\mathrm{RTP}$, $\mathrm{RTP}^\neg$, $\mathrm{RTP}^\vee$, or $\mathrm{RTP}^{\neg,\vee}$) and grow by $O(1)$ symbols. Therefore $\subseteq^1$ and $\subseteq^2$ are also in `PSPACE` (and inherit `PSPACE`-hardness from node containment via (iii)).

---

## Part 3: Matching Lower Bound (`PSPACE`-Hardness)

Every Conditional Tree Pattern ($\mathrm{CTP}$) formula is directly an $\mathrm{RTP}$ formula, since the conditional descendant axis $(\downarrow; {?}\phi)^* ; \downarrow$ is built solely from $\downarrow, {?}\phi, ;, {}^*$ without $\lor, \cup, \neg$. Hence `PSPACE`-hardness of node containment for $\mathrm{RTP}$ (and therefore for $\mathrm{RTP}^\neg, \mathrm{RTP}^\vee, \mathrm{RTP}^{\neg,\vee}$, and via Proposition 2.6(iii) (p. 8) for $\subseteq^1$ and $\subseteq^2$) over both single-labeled and multi-labeled trees follows immediately from Theorem 4.5 (Section 4.2, p. 18) of *LMCS* **11**(2:4).

For complete self-containment, we record the direct reduction to $\mathrm{RTP}$ node containment in three short polynomial-time steps (also checked numerically in `verify.py`):

1. **Proposition A (RHS disjunction elimination for $\mathrm{RTP}$):** Let $\phi, \delta_1, \dots, \delta_k$ ($k \ge 1$) be satisfiable $\mathrm{RTP}$ node formulas, and pick two fresh labels $a, b$ occurring in none of them. For any $\mathrm{RTP}$ formula $\iota$, write $\iota^b := \langle\downarrow\rangle(b \land \langle\downarrow\rangle \iota)$, and set $\gamma := \bigwedge_{\ell=1}^k \delta_\ell^b$. Define $\phi' \in \mathrm{RTP}$ enforcing a single path $m_0 \to m_1 \to \dots \to m_{2k-1}$ of $a$-nodes with $\gamma$ attached at every $m_i$ for $i \in \{1, \dots, k-1\} \cup \{k+1, \dots, 2k-1\}$ and $\phi^b$ attached at $m_k$ (and nothing extra at $m_0$), and define:
   $$\psi' := \big\langle(\downarrow; {?}a)^*\big\rangle\Big(a \land \delta_1^b \land \big\langle\downarrow\big\rangle\big(a \land \delta_2^b \land \cdots \land \langle\downarrow\rangle(a \land \delta_k^b)\cdots\big)\Big) \in \mathrm{RTP}.$$
   Then $\phi \subseteq \bigvee_{j=1}^k \delta_j \iff \phi' \subseteq \psi'$ (both single-labeled and multi-labeled):
   - ($\Rightarrow$) If $T, r \models \phi'$, then $m_k \models \phi^b$, so some $b$-child of $m_k$ has a child satisfying $\phi$ and hence some $\delta_j$ ($1 \le j \le k$), giving $m_k \models \delta_j^b$. Starting $(\downarrow; {?}a)^*$ at $m_{k-j+1}$ ($1 \le k-j+1 \le k$) matches $\delta_i^b$ at $m_{k-j+i}$ for every $1 \le i \le k$ (at $i = j$ we are at $m_k$; for $i \neq j$ we are in $\{1, \dots, 2k-1\} \setminus \{k\}$, where $\gamma$ holds).
   - ($\Leftarrow$) Suppose $T, r \models \phi$. Fix witness trees $T_\ell, r_\ell \models \delta_\ell$ for each $\ell = 1, \dots, k$ (using the same labeling discipline as $T$). Before assembling $T'$, eliminate any incidental occurrences of the fresh labels $a, b$ from $T$ and every $T_\ell$ (replacing them with a third fresh label $z$ in the single-labeled case, or removing $a, b$ from node label sets in the multi-labeled case); since neither $a$ nor $b$ occurs in $\phi, \delta_1, \dots, \delta_k$, this preserves $T, r \models \phi$ and $T_\ell, r_\ell \models \delta_\ell$. Build $T'$ with spine $m_0 \to \dots \to m_{2k-1}$ all labeled $\{a\}$: attach a fresh $\{b\}$-child whose sole child is a copy of $T_\ell$ at each $m_i$ ($i \in \{1,\dots,2k-1\} \setminus \{k\}$) and each $\ell \in \{1,\dots,k\}$; attach a single fresh $\{b\}$-child whose sole child is $T$ at $m_k$. Clearly $T', m_0 \models \phi'$, so by assumption $T', m_0 \models \psi'$. Thus there is a path $u_1 \to \dots \to u_k$ of $a$-nodes reachable from $m_0$ with $u_i \models \delta_i^b$ for all $1 \le i \le k$. Because $a$ is fresh and was eliminated from $T$ and all $T_\ell$, the only $a$-nodes in $T'$ are $m_0, \dots, m_{2k-1}$, so $u_i = m_{s+i-1}$ for some $0 \le s \le k$. Since $m_0$ has no $b$-child, $u_1 \neq m_0$, so $1 \le s \le k$. Setting $j := k - s + 1 \in \{1, \dots, k\}$ gives $u_j = m_k$, so $T', m_k \models \delta_j^b$. Because $m_k$ has a single $\{b\}$-child whose sole child is $r$, we obtain $T, r \models \delta_j$. $\square$

2. **Negated-label elimination (Proposition 4.4, pp. 15–18):** Every $\mathrm{CTP}^\neg$ containment $\phi \subseteq \psi$ reduces in `PTIME` to $\phi^\bullet \subseteq \bigvee \Delta$ with $\phi^\bullet$ and all $\delta \in \Delta$ in $\mathrm{CTP} \subseteq \mathrm{RTP}$ (and trivially satisfiable — note that any unsatisfiable $\delta \in \Delta$ is dropped, and Proposition 4.4's $\delta$'s are all satisfiable; indeed, in the corridor-tiling instance each formula is satisfiable by a single path of length $O(n)$, or we check unsatisfiability of $\mathrm{TP}^\neg$ formulas in `PTIME` since a $\mathrm{TP}^\neg$ path formula is satisfiable iff no node carries both $p$ and $\neg p$, and on single-labeled trees at most one positive label $p$). Applying Proposition A produces pure $\mathrm{RTP}$ formulas $\phi', \psi'$ in `PTIME`.

3. **Corridor tiling to $\mathrm{TP}^\neg$ containment (Chlebus 1986; cf. Theorem 4.5, pp. 18–19):** (If $\bar{b} = \bar{t}$ and $1$-row tilings are allowed, decide whether $\bar{b}$ obeys $H$ directly in `PTIME` before reducing; otherwise a tiling has $k \ge 2$ rows.) Given a width-$n$ corridor tiling instance $(D, H, V, \bar{b}, \bar{t}, n)$ (with $n$ in unary), encode a tiling as a path word $u_1 \sharp u_2 \sharp \cdots \sharp u_k \$$ where $|u_j| = n$, $u_1 = \bar{b}$, $u_k = \bar{t}$ (so consecutive vertically aligned tiles are at distance $n + 1$, since $\sharp$ separates rows). Let $\phi \in \mathrm{TP}$ enforce a path starting with $\bar{b}\sharp;\downarrow^*;\bar{t}\$$ (or $\bar{b}\sharp;\downarrow^+;\bar{t}\$$, matching Theorem 4.5 (p. 19) since the delimiter $\sharp$ sits immediately before $\bar{t}$), and let $\Delta \subseteq \mathrm{TP}^\neg$ detect (starting with $\downarrow^*$): (0) a node strictly before $\$$ ($\downarrow^+; {?}\$$) labeled by neither any $d \in D$ nor $\sharp$ (which in particular forbids any earlier $\$$, making the final $\$$ unique); (1a) for each $0 \le i \le n-1$ and each delimiter $e \in \{\sharp, \$\}$ ($2n$ separate $\mathrm{RTP}^\neg$ disjuncts), $\sharp$ followed by $i+1$ child steps to $e$ (row too short); (1b) $n+1$ consecutive nodes satisfying $\neg\sharp \land \neg\$$ (row too long); (2) adjacent tiles $(d_1, d_2) \notin H$; (3) tiles $(d_1, d_2) \notin V$ at distance $n+1$. (Notice $\downarrow^* \equiv (\downarrow)^*$ and $\downarrow^+ \equiv \downarrow; \downarrow^*$. The $\neg\$$ guard in (1b) and the $\$$ check in (1a) ensure the final row $u_k\$$ is checked cleanly, fixing the minor omission in Theorem 4.5 (p. 19), and using $\downarrow^*$ instead of $\downarrow^+$ ensures the initial row $u_1 = \bar{b}$ is also checked by (2) and (3).) Then $\phi \subseteq \bigvee \Delta$ iff no corridor tiling exists. (All formulas in $\{\phi\} \cup \Delta$ are satisfiable on single-labeled trees — and for multi-labeled trees, add the Proposition 4.3 (p. 15) disjuncts $\langle\downarrow^*\rangle(p \land q)$ for distinct labels $p, q \in D \cup \{\sharp, \$\}$ to $\Delta$.) Combining steps 3 → 2 → 1 gives a `PTIME` reduction from the `PSPACE`-complete corridor tiling problem to pure $\mathrm{RTP}$ node containment on both single-labeled and multi-labeled trees.

Combining Parts 1, 2, and 3 establishes `PSPACE`-completeness in all cases. $\blacksquare$
