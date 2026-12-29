# Negative Resolution of Historic-Necessity Redundancy for Deliberative STIT (Balbiani–Herzig–Troquard 2007/2008)

**Target:** Philippe Balbiani, Andreas Herzig, and Nicolas Troquard, *Alternative axiomatics and complexity of deliberative STIT theories*, `arXiv:0704.3238v1` (`cs.LO`, 2007-04-24; *Journal of Philosophical Logic* 37(4):387–406, 2008, `doi:10.1007/s10992-007-9078-7`), **Conclusion** (p. 13).

## Exact Problem Statement

Section 4 (`\label{sec:unsettling}`, *"Historic necessity is superfluous in presence of two agents or more"*) shows that in multi-agent Chellas STIT ($\mathcal{L}_{\mathsf{CSTIT}}^{\mathsf{AGT}}$ with $|\mathsf{AGT}| \ge 2$), the historic necessity operator $\Box$ is explicitly definable by $\Box \varphi \leftrightarrow [1][0]\varphi$ (`Def(□)`), allowing $\Box$ to be eliminated as a primitive operator from the language and axiomatization.

For deliberative STIT ($\mathcal{L}_{\mathsf{DSTIT}}^{\mathsf{AGT}}$), whose syntax is
$$\varphi ::= p \mid \neg \varphi \mid (\varphi \land \varphi) \mid [i\text{ dstit}]\varphi \mid \Box \varphi \qquad (p \in \mathsf{ATM},\; i \in \mathsf{AGT})$$
(with standard abbreviations $\bot, \top, \lor, \to, \leftrightarrow$), the Conclusion states verbatim:

> We do not know whether the redundancy of historic necessity that we have established for the CSTIT in Section \ref{sec:unsettling} transfers to the deliberative STIT.

## Answer

**No.** For **every** nonempty set of agents $\mathsf{AGT}$ (in particular, every finite or infinite $\mathsf{AGT}$ with $|\mathsf{AGT}| \ge 2$, as well as $|\mathsf{AGT}| = 1$), the historic necessity operator $\Box$ is **not** definable in the $\Box$-free deliberative STIT language $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ over the class of $\text{BT}+\text{AC}$ models:

1. There exists no formula $\delta(p) \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ (even allowing arbitrary additional propositional parameters $q_1, \ldots, q_m \in \mathsf{ATM}$) such that $\Box p \leftrightarrow \delta(p)$ is valid in $\text{BT}+\text{AC}$ structures.
2. In fact, there exist two $\text{BT}+\text{AC}$ models $\mathcal{M}_1, \mathcal{M}_2$ built on the **exact same** $\text{BT}+\text{AC}$ frame (in which, for $|\mathsf{AGT}| \ge 2$, every agent has exactly $2$ distinct nonempty choices at the root moment $w_0$, every history is infinite, and distinct histories divide immediately at $w_0$ so even No Choice Between Undivided Histories holds) and an index $w_0/\hat{h}_0$ such that:
   - $\mathcal{M}_1, w_0/\hat{h}_0 \models \varphi \iff \mathcal{M}_2, w_0/\hat{h}_0 \models \varphi$ for **every** $\varphi \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$,
   - yet $\mathcal{M}_1, w_0/\hat{h}_0 \not\models \Box p$ and $\mathcal{M}_2, w_0/\hat{h}_0 \models \Box p$.
3. As an immediate corollary, Chellas' agency operator $[i\text{ cstit}]p$ is likewise not definable in $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ for any $i \in \mathsf{AGT}$ (since $\mathcal{M}_1, w_0/\hat{h}_0 \not\models [i\text{ cstit}]p$ while $\mathcal{M}_2, w_0/\hat{h}_0 \models [i\text{ cstit}]p$).
4. In particular, $\Box$ cannot be eliminated from $\mathcal{L}_{\mathsf{DSTIT}}^{\mathsf{AGT}}$ via any defining schema $\Box \varphi \leftrightarrow \delta(\varphi)$ analogous to `Def(□)` ($\Box \varphi \leftrightarrow [1][0]\varphi$) in Section 4.

---

## Proof

Recall from `arXiv:0704.3238v1` that a $\text{BT}+\text{AC}$ model is a tuple $\mathcal{M} = \langle W, <, \mathit{Choice}, V \rangle$ where:
- $\langle W, < \rangle$ is a nonempty tree-like partial order (if $w_1 < w_3$ and $w_2 < w_3$, then $w_1 = w_2$, $w_1 < w_2$, or $w_2 < w_1$);
- $\mathit{Hist}$ is the set of maximal linearly ordered subsets of $W$ (histories), and $H_w = \{h \in \mathit{Hist} : w \in h\}$;
- for each $i \in \mathsf{AGT}$ and $w \in W$, $\mathit{Choice}_i^w$ is a nonempty partition of $H_w$ into nonempty cells, satisfying **superadditivity** (independence of agents): for every function $s_w : \mathsf{AGT} \to 2^{H_w}$ with $s_w(i) \in \mathit{Choice}_i^w$ for all $i \in \mathsf{AGT}$, we have $\bigcap_{i \in \mathsf{AGT}} s_w(i) \neq \emptyset$;
- $V : \mathsf{ATM} \to 2^{W \times \mathit{Hist}}$ is a valuation function.

The semantic clauses at an index $w/h$ ($h \in H_w$) are:
- $\mathcal{M}, w/h \models p \iff w/h \in V(p)$;
- $\mathcal{M}, w/h \models \neg\varphi \iff \mathcal{M}, w/h \not\models \varphi$;
- $\mathcal{M}, w/h \models \varphi \land \psi \iff \mathcal{M}, w/h \models \varphi$ and $\mathcal{M}, w/h \models \psi$;
- $\mathcal{M}, w/h \models \Box \varphi \iff \mathcal{M}, w/h' \models \varphi$ for all $h' \in H_w$;
- $\mathcal{M}, w/h \models [i\text{ cstit}]\varphi \iff \mathcal{M}, w/h' \models \varphi$ for all $h' \in \mathit{Choice}_i^w(h)$;
- $\mathcal{M}, w/h \models [i\text{ dstit}]\varphi \iff \bigl(\forall h' \in \mathit{Choice}_i^w(h),\; \mathcal{M}, w/h' \models \varphi\bigr)$ and $\bigl(\exists h'' \in H_w,\; \mathcal{M}, w/h'' \not\models \varphi\bigr)$.

Fix a distinguished propositional atom $p \in \mathsf{ATM}$. (If $\mathsf{ATM}$ contains only one atom, the set $\mathsf{ATM} \setminus \{p\}$ is empty and the argument below works verbatim.)

---

### Construction of the Frame $\mathcal{F}$ and Models $\mathcal{M}_1, \mathcal{M}_2$

#### Case 1: $|\mathsf{AGT}| \ge 2$
Fix two distinct agents $0, 1 \in \mathsf{AGT}$. Define the index set $H := \{0, 1\}^{\mathsf{AGT}}$ of all functions $h : \mathsf{AGT} \to \{0, 1\}$.

1. **BT structure $\langle W, < \rangle$:** Let $W := \{w_0\} \cup (H \times \mathbb{Z}_{\ge 1})$ (with $w_0 \notin H \times \mathbb{Z}_{\ge 1}$), ordered by:
   - $w_0 < (h, t)$ for all $h \in H$ and $t \in \mathbb{Z}_{\ge 1}$;
   - $(h, t) < (h', t')$ iff $h = h'$ and $t < t'$.

   This is a strict partial order (irreflexive and transitive). For any $m_1, m_2 < m_3$, we must have $m_3 = (h, t')$ for some $h \in H$ and $t' \ge 1$, so $m_1, m_2 \in \{w_0\} \cup \{(h, t) : 1 \le t < t'\}$, which is linearly ordered. Hence $\langle W, < \rangle$ is a valid BT structure (moreover, rooted and serial: no maximal moments exist).

   For each $h \in H$, the set $\hat{h} := \{w_0\} \cup \{(h, t) : t \ge 1\}$ is a maximal linearly ordered subset of $W$, and every maximal chain in $W$ has this form (since any two distinct $h, h' \in H$ have incomparable elements $(h, t)$ and $(h', t')$). Thus $\mathit{Hist} = \{\hat{h} : h \in H\}$ and $H_{w_0} = \mathit{Hist}$, while $H_{(h,t)} = \{\hat{h}\}$ for every $t \ge 1$. Moreover, distinct histories $\hat{h} \neq \hat{h}'$ share no moment strictly after $w_0$, so they divide at $w_0$ (hence No Choice Between Undivided Histories holds vacuously at every moment).

2. **Choice function $\mathit{Choice}$:**
   - At $w_0$: for each $i \in \mathsf{AGT}$ and $b \in \{0, 1\}$, set $C_{i,b} := \{\hat{h} \in \mathit{Hist} : h(i) = b\}$, and define $\mathit{Choice}_i^{w_0} := \{C_{i,0}, C_{i,1}\}$.
     - Each $\mathit{Choice}_i^{w_0}$ is a partition of $\mathit{Hist}$ into $2$ disjoint cells.
     - Each cell $C_{i,b}$ is nonempty (since $|\mathsf{AGT}| \ge 2$, choose $h(i) = b$ and $h(j) = 0$ for all $j \neq i$; in fact $|C_{i,b}| \ge 2$).
     - **Superadditivity:** Let $s_{w_0} : \mathsf{AGT} \to 2^{\mathit{Hist}}$ satisfy $s_{w_0}(i) \in \mathit{Choice}_i^{w_0}$ for all $i \in \mathsf{AGT}$. Because $C_{i,0}$ and $C_{i,1}$ are disjoint and nonempty, each $i$ determines a unique bit $b_i \in \{0, 1\}$ with $s_{w_0}(i) = C_{i, b_i}$. Defining $h^* \in H$ by $h^*(i) := b_i$ for all $i \in \mathsf{AGT}$, we have $\hat{h}^* \in C_{i, b_i} = s_{w_0}(i)$ for every $i \in \mathsf{AGT}$, so $\hat{h}^* \in \bigcap_{i \in \mathsf{AGT}} s_{w_0}(i) \neq \emptyset$. *(Note: no Axiom of Choice is required beyond evaluating the uniquely determined $b_i$.)*
   - At every $m = (h, t)$ with $t \ge 1$: $H_m = \{\hat{h}\}$, so set $\mathit{Choice}_i^m := \{\{\hat{h}\}\}$ for all $i \in \mathsf{AGT}$, which is trivially a nonempty partition into nonempty cells satisfying superadditivity ($\bigcap_i \{\hat{h}\} = \{\hat{h}\} \neq \emptyset$).

   Hence $\mathcal{F} = \langle W, <, \mathit{Choice} \rangle$ is a valid $\text{BT}+\text{AC}$ frame (even with $|\mathit{Choice}_i^{w_0}| = 2$ for every agent $i \in \mathsf{AGT}$).

3. **Two valuations $V_1, V_2$ on $\mathcal{F}$:** Partition $\mathit{Hist}$ into two nonempty sets using the parity of agents $0$ and $1$:
   $$E_1 := \{\hat{h} \in \mathit{Hist} : h(0) = h(1)\}, \qquad E_0 := \{\hat{h} \in \mathit{Hist} : h(0) \neq h(1)\}.$$
   - In $\mathcal{M}_1 = \langle W, <, \mathit{Choice}, V_1 \rangle$, define $V_1(p) := \{(w_0, \hat{h}) : \hat{h} \in E_1\}$ and $V_1(q) := \emptyset$ for all $q \in \mathsf{ATM} \setminus \{p\}$.
   - In $\mathcal{M}_2 = \langle W, <, \mathit{Choice}, V_2 \rangle$, define $V_2(p) := \{(w_0, \hat{h}) : \hat{h} \in \mathit{Hist}\}$ and $V_2(q) := \emptyset$ for all $q \in \mathsf{ATM} \setminus \{p\}$.

*(Variant note: if $\mathsf{AGT}$ is infinite and a finite frame is desired, one may instead set $H := \{0, 1\}^2$, $\mathit{Choice}_0^{w_0} := \{C_{0,0}, C_{0,1}\}$, $\mathit{Choice}_1^{w_0} := \{C_{1,0}, C_{1,1}\}$, and $\mathit{Choice}_i^{w_0} := \{\mathit{Hist}\}$ for all $i \notin \{0, 1\}$. Our choice $H = \{0, 1\}^{\mathsf{AGT}}$ is strictly stronger because it also guarantees every agent has two distinct choices at $w_0$.)*

#### Case 2: $|\mathsf{AGT}| = 1$ (say $\mathsf{AGT} = \{0\}$)
Set $H := \{0, 1\}$, build $\langle W, < \rangle$ identically with $\mathit{Hist} = \{\hat{0}, \hat{1}\}$, and set $\mathit{Choice}_0^{w_0} := \{\mathit{Hist}\}$ (and $\mathit{Choice}_0^{(h,t)} := \{\{\hat{h}\}\}$). Let $E_1 := \{\hat{0}\}$, $E_0 := \{\hat{1}\}$, $V_1(p) := \{(w_0, \hat{0})\}$, $V_2(p) := \{(w_0, \hat{0}), (w_0, \hat{1})\}$, and $V_1(q) = V_2(q) := \emptyset$ for all $q \neq p$.

---

### Main Theorem (Undefinability of $\Box$ and $[i\text{ cstit}]$ in $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$)

Define the constant truth-assignment map $\operatorname{val} : \mathcal{L}_{\mathsf{DSTIT}}^{-\Box} \to \{0, 1\}$ recursively by:
- $\operatorname{val}(p) = 1$, and $\operatorname{val}(q) = 0$ for all $q \in \mathsf{ATM} \setminus \{p\}$;
- $\operatorname{val}(\neg\varphi) = 1 - \operatorname{val}(\varphi)$;
- $\operatorname{val}(\varphi \land \psi) = \min(\operatorname{val}(\varphi), \operatorname{val}(\psi))$;
- $\operatorname{val}([i\text{ dstit}]\varphi) = 0$ for all $i \in \mathsf{AGT}$.

For any formula $\varphi$ and model $\mathcal{M}_k$ ($k \in \{1, 2\}$), write $\llbracket \varphi \rrbracket_k := \{\hat{h} \in \mathit{Hist} : \mathcal{M}_k, w_0/\hat{h} \models \varphi\}$.

**Lemma 1.** *In both Case 1 and Case 2, for every formula $\varphi \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$:*
1. $\llbracket \varphi \rrbracket_1 \in \{\emptyset, E_0, E_1, \mathit{Hist}\}$, with $\llbracket \varphi \rrbracket_1 \in \{E_1, \mathit{Hist}\}$ if $\operatorname{val}(\varphi) = 1$ and $\llbracket \varphi \rrbracket_1 \in \{\emptyset, E_0\}$ if $\operatorname{val}(\varphi) = 0$.
2. $\llbracket \varphi \rrbracket_2 = \mathit{Hist}$ if $\operatorname{val}(\varphi) = 1$, and $\llbracket \varphi \rrbracket_2 = \emptyset$ if $\operatorname{val}(\varphi) = 0$.

*Proof.* By structural induction on $\varphi$.

- **Atoms:** For $p$, $\operatorname{val}(p) = 1$, $\llbracket p \rrbracket_1 = E_1$, and $\llbracket p \rrbracket_2 = \mathit{Hist}$. For $q \neq p$, $\operatorname{val}(q) = 0$ and $\llbracket q \rrbracket_1 = \llbracket q \rrbracket_2 = \emptyset$.
- **Negation ($\neg\varphi$):** Since $E_0, E_1$ partition $\mathit{Hist}$, complementation swaps $\emptyset \leftrightarrow \mathit{Hist}$ and $E_0 \leftrightarrow E_1$, so both (1) and (2) are preserved when $\operatorname{val}(\varphi)$ flips to $1 - \operatorname{val}(\varphi)$.
- **Conjunction ($\varphi \land \psi$):** The collection $\{\emptyset, E_0, E_1, \mathit{Hist}\}$ is a $4$-element Boolean algebra (hence closed under intersection), and because $\operatorname{val}(\varphi) = 1 \iff \hat{h}_0 \in \llbracket \varphi \rrbracket_1$ (fixing any $\hat{h}_0 \in E_1$) and $\operatorname{val}(\varphi) = 1 \iff \llbracket \varphi \rrbracket_2 = \mathit{Hist}$, both (1) and (2) are preserved under $\cap$.
- **Deliberative STIT ($[i\text{ dstit}]\varphi$):** We show $\llbracket [i\text{ dstit}]\varphi \rrbracket_1 = \llbracket [i\text{ dstit}]\varphi \rrbracket_2 = \emptyset$, matching $\operatorname{val}([i\text{ dstit}]\varphi) = 0$.
  - In $\mathcal{M}_2$, by IH $\llbracket \varphi \rrbracket_2 \in \{\emptyset, \mathit{Hist}\}$. If $\llbracket \varphi \rrbracket_2 = \emptyset$, no cell is contained in $\emptyset$ (every cell is nonempty). If $\llbracket \varphi \rrbracket_2 = \mathit{Hist}$, there is no $\hat{h}'' \in \mathit{Hist}$ outside $\llbracket \varphi \rrbracket_2$. In both cases $\llbracket [i\text{ dstit}]\varphi \rrbracket_2 = \emptyset$.
  - In $\mathcal{M}_1$, by IH $S := \llbracket \varphi \rrbracket_1 \in \{\emptyset, E_0, E_1, \mathit{Hist}\}$. The cases $S = \emptyset$ and $S = \mathit{Hist}$ give $\llbracket [i\text{ dstit}]\varphi \rrbracket_1 = \emptyset$ identically. Suppose $S \in \{E_0, E_1\}$, and let $\hat{h} \in \mathit{Hist}$ be arbitrary. We show $\mathit{Choice}_i^{w_0}(\hat{h}) \not\subseteq S$:
    - In Case 1 ($|\mathsf{AGT}| \ge 2$): pick $j \in \{0, 1\} \setminus \{i\}$ (possible since $0 \neq 1$). Define $h' \in H$ by $h'(j) := 1 - h(j)$ and $h'(r) := h(r)$ for all $r \neq j$. Then $h'(i) = h(i)$, so $\hat{h}' \in \mathit{Choice}_i^{w_0}(\hat{h})$. Yet exactly one of $h(0), h(1)$ flipped, so $\hat{h}$ and $\hat{h}'$ belong to opposite sets among $E_0, E_1$. Hence at least one of $\hat{h}, \hat{h}'$ lies outside $S$, proving $\mathit{Choice}_i^{w_0}(\hat{h}) \not\subseteq S$.
    - In Case 2 ($|\mathsf{AGT}| = 1$): $\mathit{Choice}_0^{w_0}(\hat{h}) = \mathit{Hist} = \{\hat{0}, \hat{1}\}$, which meets both $E_0$ and $E_1$, so $\mathit{Choice}_0^{w_0}(\hat{h}) \not\subseteq S$.

  Thus $\hat{h} \notin \llbracket [i\text{ dstit}]\varphi \rrbracket_1$ for every $\hat{h} \in \mathit{Hist}$, i.e., $\llbracket [i\text{ dstit}]\varphi \rrbracket_1 = \emptyset$. $\square$

**Theorem 1.** *Let $\mathsf{AGT}$ be any nonempty set of agents, and fix any $h_0 \in H$ with $\hat{h}_0 \in E_1$ (e.g., $h_0(i) = 0$ for all $i \in \mathsf{AGT}$ in Case 1, and $h_0 = 0$ in Case 2). Then:*
1. *For every $\varphi \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$,*
   $$\mathcal{M}_1, w_0/\hat{h}_0 \models \varphi \iff \operatorname{val}(\varphi) = 1 \iff \mathcal{M}_2, w_0/\hat{h}_0 \models \varphi.$$
2. *$\mathcal{M}_1, w_0/\hat{h}_0 \not\models \Box p$, whereas $\mathcal{M}_2, w_0/\hat{h}_0 \models \Box p$.*
3. *For every $i \in \mathsf{AGT}$, $\mathcal{M}_1, w_0/\hat{h}_0 \not\models [i\text{ cstit}]p$, whereas $\mathcal{M}_2, w_0/\hat{h}_0 \models [i\text{ cstit}]p$.*

*Consequently, neither $\Box$ nor $[i\text{ cstit}]$ is explicitly definable in $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ over $\text{BT}+\text{AC}$ models (even with arbitrary extra propositional parameters $q_1, \ldots, q_m$), and no defining schema $\Box \varphi \leftrightarrow \delta(\varphi)$ with $\delta(\varphi) \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ is valid in $\text{BT}+\text{AC}$.*

*Proof.*
1. Immediate from Lemma 1, since $\hat{h}_0 \in E_1 \subseteq \mathit{Hist}$ and $\hat{h}_0 \notin E_0 \cup \emptyset$.
2. In $\mathcal{M}_1$, define $h_1 \in H$ by $h_1(0) = 1$ and $h_1(r) = 0$ for all $r \neq 0$ (in Case 2, $h_1 = 1$). Then $\hat{h}_1 \in E_0 \subseteq H_{w_0}$, so $\mathcal{M}_1, w_0/\hat{h}_1 \not\models p$, and hence $\mathcal{M}_1, w_0/\hat{h}_0 \not\models \Box p$. In $\mathcal{M}_2$, $V_2(p)$ contains $(w_0, \hat{h})$ for all $\hat{h} \in H_{w_0}$, so $\mathcal{M}_2, w_0/\hat{h}_0 \models \Box p$.
3. By the same flip argument in Lemma 1 applied to $S = E_1 = \llbracket p \rrbracket_1$, for every $i \in \mathsf{AGT}$ there exists $\hat{h}' \in \mathit{Choice}_i^{w_0}(\hat{h}_0) \cap E_0$, so $\mathcal{M}_1, w_0/\hat{h}_0 \not\models [i\text{ cstit}]p$. In $\mathcal{M}_2$, $\mathit{Choice}_i^{w_0}(\hat{h}_0) \subseteq H_{w_0} = \llbracket p \rrbracket_2$, so $\mathcal{M}_2, w_0/\hat{h}_0 \models [i\text{ cstit}]p$.

If any formula $\delta \in \mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ satisfied $\models_{\text{BT}+\text{AC}} \Box p \leftrightarrow \delta$, evaluating at $\mathcal{M}_1, w_0/\hat{h}_0$ and $\mathcal{M}_2, w_0/\hat{h}_0$ would contradict (1) and (2); similarly for $[i\text{ cstit}]p$ using (1) and (3). $\square$

*(Remark on alternative weak-S5 reading: even if one keeps $\Box$ as a primitive symbol and asks whether $\mathcal{M}_1$'s truth values of all $[i\text{ dstit}]$-operators determine $\Box$ uniquely among S5 modalities, replacing $\Box$ by the S5 modality $\Box'$ induced by the partition $\{E_1, E_0\}$ leaves $[i\text{ dstit}]'(S) = [i\text{ cstit}](S) \cap (\mathit{Hist} \setminus \Box' S) = \emptyset = [i\text{ dstit}](S)$ on every $S \in \{\emptyset, E_0, E_1, \mathit{Hist}\}$, while flipping $\Box p$ at $w_0/\hat{h}_0$ from false to true.)*

---

## Independent Verification

[verify.py](verify.py) (pure Python stdlib `ast, sys`, zero floats, zero division/modulo/exponentiation/shift/bitwise operators, AST-self-audited, run under `.venv/bin/python -B -W error -u`) verifies:
1. Full $\text{BT}+\text{AC}$ frame axioms for $n = 2, 3, 4$ agents on $H = \{0, 1\}^n$ (partition, nonemptiness, $|\mathit{Choice}_i^{w_0}| = 2$, and exhaustive superadditivity across all $2^n$ strategy profiles) plus $n = 1$.
2. Exact satisfaction of the `arXiv:0704.3238v1` reference axioms on $\mathcal{F}_2$ across all $16$ subsets of $H_2$: $\text{S5}(\Box)$, $\text{S5}([i\text{ cstit}])$, `Def(□)` ($\Box \varphi \leftrightarrow [1][0]\varphi$), $[i\text{ dstit}]\varphi \leftrightarrow [i\text{ cstit}]\varphi \land \neg\Box\varphi$, $[i\text{ dstit}][j\text{ dstit}]\varphi \leftrightarrow \bot$ ($i \neq j$), `(AIA_1)`, `(AAIA_1)`, and `(GPerm_1)`.
3. Lemma 1 closure of $\{\emptyset, E_0, E_1, H\}$ under $\neg, \land, [i\text{ dstit}]$ and $[i\text{ dstit}](S) = \emptyset$ for all $S \in \{\emptyset, E_0, E_1, H\}$ and all $i$, for $n = 1, 2, 3, 4$ (plus sanity check that $[i\text{ dstit}]$ is NOT identically empty on all $16$ subsets of $H_2$).
4. Exhaustive syntactic evaluation of all $\Box$-free $\mathcal{L}_{\mathsf{DSTIT}}^{-\Box}$ formulas over $\{p, q\}$ up to depth $2$ (with $n = 2$ and $n = 3$) and over $\{p\}$ up to depth $3$ (with $n = 2$), confirming $\mathcal{M}_1, w_0/\hat{h}_0 \models \varphi \iff \operatorname{val}(\varphi) = 1 \iff \mathcal{M}_2, w_0/\hat{h}_0 \models \varphi$ while $\Box p$ and $[i\text{ cstit}]p$ separate $\mathcal{M}_1$ and $\mathcal{M}_2$ at $w_0/\hat{h}_0$.
5. Verification of the S5-modality remark ($\Box'$ with partition $\{E_1, E_0\}$ preserves $[i\text{ dstit}]$ on $\{\emptyset, E_0, E_1, H\}$ while changing $\Box p$ at $w_0/\hat{h}_0$).
