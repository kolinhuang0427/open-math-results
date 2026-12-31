# Proof: $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$ is Undecidable

**Target:** Darondeau, Demri, Meyer, and Morvan, *Petri Net Reachability Graphs: Decidability Status of First Order Properties*, *Logical Methods in Computer Science* **8**(4:9):1–28, 2012 (`arXiv:1210.2972`, `doi:10.2168/lmcs-8(4:9)2012`), **Open problem 4** (`finalFull.tex:2898–2900`):

> **Open problem 4.** Decidability status of $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$.

## Theorem

The model-checking problem $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$ is **undecidable**. More strongly, there is a single **fixed** equality-free $\mathrm{FO}(\to^*)$ sentence $\varphi$ (using only the single binary relation symbol $\to^*$; no $=$, no $\mathrm{init}$, no $\to$, no $\to^+$) such that deciding whether $\mathrm{UG}(\mathcal{N}) \models \varphi$ for a given Petri net $\mathcal{N}$ is undecidable—even when restricted to Petri nets with at most $21$ places.

*(Notation follows `finalFull.tex:272–292, 351–354`: a Petri net is $\mathcal{N} = (P, T, F, M_0)$ with finite disjoint $P, T$, arc-weight function $F : (P \times T) \cup (T \times P) \to \mathbb{N}$, and initial marking $M_0 \in \mathbb{N}^P$; its unlabelled transition graph is $\mathrm{UG}(\mathcal{N}) = \langle \mathbb{N}^P, \mathrm{init}, \to, \to^*, \to^+, = \rangle$, where $M \to M'$ iff $M[t\rangle M'$ for some $t \in T$, and $\to^*$ is the reflexive-transitive closure of $\to$. The fragment $\mathrm{FO}(\to^*)$ restricts atomic formulae exclusively to $x \to^* y$.)*

---

## 1. Reduction Construction

We reduce from the reachability-set equality problem for Petri nets (Baker 1973 / Hack 1976, Theorem `theo-hack` in `finalFull.tex:310–316`): given two Petri nets $\mathcal{N}_1 = (P, T_1, F_1, M_1)$ and $\mathcal{N}_2 = (P, T_2, F_2, M_2)$ over a common finite place set $P$ with $k = |P|$ (padding with unused places if their place sets differ; or taking $k = 5$ via Jančar 1995, `finalFull.tex:320–323`), decide whether $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$.

*(For readability we write a transition $t$ with pre-bag $u$ and post-bag $v$ as $u \to v$, meaning $F(p, t) = u(p)$ and $F(t, p) = v(p)$ for all $p \in P'$; here $u + v$ denotes pointwise addition on $\mathbb{N}^{P'}$, and $e_r$ denotes the unit vector with $1$ at place $r$ and $0$ elsewhere.)*

### Places

Let $d$ be a fresh dummy place and define the control/gadget place set $K = K_0 \sqcup \{\mathrm{trap}_0\}$ where
$$K_0 = Q \sqcup C \sqcup B, \qquad
Q = \{q_0, q_{1s}, q_{2s}, q_1, q_2, q_{\mathrm{out}}\}, \quad
C = \{c_1, c_2, c_3, c_4\}, \quad
B = \{b_1, b_2, b_3, b_4\}.$$
Thus $|K_0| = 14$, $|K| = 15$, and the place set of $\mathcal{N}$ is
$$P' = P \sqcup \{d\} \sqcup K \qquad (|P'| = k + 16).$$
For a marking $w \in \mathbb{N}^{P'}$, we write $w = (M, m_d, \kappa)$ with $M \in \mathbb{N}^P$, $m_d = w(d) \in \mathbb{N}$, and $\kappa \in \mathbb{N}^K$, and set $|w|_{K_0} = \sum_{s \in K_0} w(s)$. We fix the initial marking of $\mathcal{N}$ to $x_0 = (0, 0, e_{q_0})$ (which is ignored by $\mathrm{UG}(\mathcal{N})$).

### Transitions ($T'$)

Define $T'$ as the disjoint union of six groups:

1. **Global trap $\mathrm{trap}_0$** ($2k + 32$ transitions):
   - $\mathrm{trap}_0 \to 2\,\mathrm{trap}_0$ and $2\,\mathrm{trap}_0 \to \mathrm{trap}_0$;
   - for every $r \in P \cup \{d\} \cup K_0$: $\mathrm{trap}_0 \to \mathrm{trap}_0 + r$ and $\mathrm{trap}_0 + r \to \mathrm{trap}_0$.

2. **Pairwise collapse of $K_0$** ($\binom{14}{2} + 14 = 105$ transitions):
   - for every unordered pair $\{s_1, s_2\}$ of places in $K_0$ (including $s_1 = s_2$): $s_1 + s_2 \to \mathrm{trap}_0$.

3. **Empty-data guard on $q_0$** ($k + 1$ transitions):
   - for every $r \in P \cup \{d\}$: $q_0 + r \to \mathrm{trap}_0$.

4. **Long sink chain $B$ into $\mathrm{trap}_0$** ($8k + 12$ transitions):
   - for each $j \in \{1, 2, 3, 4\}$: $b_j \to b_{j+1}$ (with the convention $b_5 := \mathrm{trap}_0$);
   - for each $j \in \{1, 2, 3, 4\}$ and every $r \in P \cup \{d\}$: $b_j \to b_j + r$ and $b_j + r \to b_j$.

5. **Short sink chain $C$** ($8k + 11$ transitions):
   - for each $j \in \{2, 3, 4\}$: $c_j \to c_{j-1}$;
   - for each $j \in \{1, 2, 3, 4\}$ and every $r \in P \cup \{d\}$: $c_j \to c_j + r$ and $c_j + r \to c_j$.

6. **Control skeleton and embedded $\mathcal{N}_1, \mathcal{N}_2$** ($|T_1| + |T_2| + 13$ transitions):
   - $q_0 \to c_4$, $\; q_0 \to q_{1s} + M_1$, $\; q_0 \to q_{2s} + M_2$;
   - $q_{1s} \to c_3$, $\; q_{1s} \to q_1$;
   - $q_{2s} \to c_2$, $\; q_{2s} \to q_2$;
   - for each $t \in T_1$ (with pre-bag $t^- \in \mathbb{N}^P$ and post-bag $t^+ \in \mathbb{N}^P$): $q_1 + t^- \to q_1 + t^+$;
   - for each $t \in T_2$: $q_2 + t^- \to q_2 + t^+$;
   - $q_1 \to c_1$, $\; q_1 \to q_{\mathrm{out}}$, $\; q_1 \to q_{\mathrm{out}} + d$;
   - $q_2 \to c_1$, $\; q_2 \to q_{\mathrm{out}}$, $\; q_2 \to q_{\mathrm{out}} + d$.

In total $|P'| = k + 16$ and $|T'| = |T_1| + |T_2| + 19k + 174$. Clearly $\mathcal{N} = (P', T', F', x_0)$ is computable in polynomial (in fact linear in encoding size) time from $(\mathcal{N}_1, \mathcal{N}_2)$. Note that all arc weights lie in $\mathbb{N}$ (even if $M_i = 0$, the transition $q_0 \to q_{is} + M_i$ simply has $F'(q_0, t) = 1$, $F'(t, q_{is}) = 1$, and $0$ elsewhere; if $t \in T_i$ is a self-loop $t^- = t^+$, the embedded transition leaves markings unchanged and has no effect on $\to^*$).

---

## 2. Structural Partition of $\mathrm{UG}(\mathcal{N})$

Define the potential $\Phi(w) = 2\,w(\mathrm{trap}_0) + |w|_{K_0} \in \mathbb{N}$.

**Lemma 1 (State-space invariants).** Consider the partition of $\mathbb{N}^{P'}$ into four pairwise disjoint sets:
- $T_0 = \{w \in \mathbb{N}^{P'} : w(\mathrm{trap}_0) \ge 1\}$,
- $H = \{w \in \mathbb{N}^{P'} : w(\mathrm{trap}_0) = 0 \text{ and } |w|_{K_0} \ge 2\}$,
- $Z = \{w \in \mathbb{N}^{P'} : w(\mathrm{trap}_0) = 0 \text{ and } |w|_{K_0} = 0\}$,
- $G = \{w \in \mathbb{N}^{P'} : w(\mathrm{trap}_0) = 0 \text{ and } |w|_{K_0} = 1\} = \bigsqcup_{s \in K_0} G_s$, where $G_s = \{(M, m_d, e_s) : M \in \mathbb{N}^P,\; m_d \in \mathbb{N}\}$.

Then in $\mathrm{UG}(\mathcal{N})$:
1. $T_0$ is a single forward-closed strongly connected component (SCC).
2. $H$ only transitions into $H \cup T_0$, and every $w \in H$ has a strict transition to a marking in $T_0$.
3. Every $w \in Z$ is an isolated singleton SCC (no incoming or outgoing transitions).
4. $G$ only transitions into $G \cup T_0$. Moreover, among transitions enabled in $G$:
   - Every $w \in G_{q_0} \setminus \{x_0\}$ has a transition to $T_0$ (via group 3), while $x_0 = (0, 0, e_{q_0})$ has no transition to $T_0$ and transitions only to $(0, 0, e_{c_4})$, $(M_1, 0, e_{q_{1s}})$, and $(M_2, 0, e_{q_{2s}})$.
   - For each $j \in \{1, 2, 3, 4\}$, $G_{b_j}$ is a single SCC whose outgoing transitions stay in $G_{b_j} \cup G_{b_{j+1}}$ (writing $G_{b_5} := T_0$). In particular $G_{b_1} <_s G_{b_2} <_s G_{b_3} <_s G_{b_4} <_s T_0$ (where $A <_s B$ means every $a \in A$ reaches every $b \in B$ and no $b \in B$ reaches any $a \in A$).
   - Let $G_C = \bigsqcup_{j=1}^4 G_{c_j}$. For each $j \in \{1, 2, 3, 4\}$, $G_{c_j}$ is a single SCC; $G_{c_1}$ is forward-closed, and for $j \ge 2$ the outgoing transitions of $G_{c_j}$ stay in $G_{c_j} \cup G_{c_{j-1}}$. Thus $G_C$ is forward-closed, disjoint from $T_0$, and totally preordered as $G_{c_4} <_s G_{c_3} <_s G_{c_2} <_s G_{c_1}$.
   - Every $w \in G_{q_{\mathrm{out}}}$ has no outgoing transitions (singleton bottom SCC).
   - No transition from $G \setminus G_{q_0}$ reaches $T_0$. More precisely, the transitions out of $G_{q_{1s}}, G_{q_{2s}}, G_{q_1}, G_{q_2}$ are:
     - from $(M, m_d, e_{q_{is}})$ ($i \in \{1,2\}$): to $(M, m_d, e_{c_{4-i}})$ and $(M, m_d, e_{q_i})$;
     - from $(M, m_d, e_{q_i})$ ($i \in \{1,2\}$): to $(M', m_d, e_{q_i})$ for each $M[t\rangle M'$ in $\mathcal{N}_i$, to $(M, m_d, e_{c_1})$, to $(M, m_d, e_{q_{\mathrm{out}}})$, and to $(M, m_d + 1, e_{q_{\mathrm{out}}})$.

*Proof.*
(1) Every transition in group 1 leaves $w(\mathrm{trap}_0) \ge 1$ intact (for $2\,\mathrm{trap}_0 \to \mathrm{trap}_0$, enabling requires $w(\mathrm{trap}_0) \ge 2$, leaving $w(\mathrm{trap}_0) - 1 \ge 1$), and every transition in groups 2–6 has $\Delta w(\mathrm{trap}_0) \ge 0$. Thus $T_0$ is forward-closed. Any $w \in T_0$ reaches $(0, 0, e_{\mathrm{trap}_0})$ by removing each $r \in P \cup \{d\} \cup K_0$ using $\mathrm{trap}_0 + r \to \mathrm{trap}_0$ and then removing excess $\mathrm{trap}_0$ tokens using $2\,\mathrm{trap}_0 \to \mathrm{trap}_0$; conversely $(0, 0, e_{\mathrm{trap}_0})$ reaches any $w \in T_0$ by generating $w(\mathrm{trap}_0) - 1$ extra $\mathrm{trap}_0$ tokens via $\mathrm{trap}_0 \to 2\,\mathrm{trap}_0$ and then adding each $r \in P \cup \{d\} \cup K_0$ via $\mathrm{trap}_0 \to \mathrm{trap}_0 + r$. Hence $T_0$ is a single SCC.

(2)–(4) Direct inspection shows that every transition in groups 2–6 satisfies $\Delta \Phi \ge 0$: group 2 has $\Delta \Phi = 2(1) + (-2) = 0$; group 3 has $\Delta \Phi = 2(1) + (-1) = 1$; $b_4 \to \mathrm{trap}_0$ has $\Delta \Phi = 2(1) + (-1) = 1$; all other transitions in groups 4–6 have $\Delta w(\mathrm{trap}_0) = \Delta |w|_{K_0} = 0$. Hence:
- If $w \in H$, then $\Phi(w) \ge 2$, so every successor $w'$ has $\Phi(w') \ge 2$, meaning $w' \in H \cup T_0$. Moreover, $|w|_{K_0} \ge 2$ enables some group-2 transition $s_1 + s_2 \to \mathrm{trap}_0$, yielding a successor in $T_0$ (which cannot reach back to $H$ since $T_0$ is forward-closed).
- If $w \in Z$, then every transition in $T'$ consumes at least one token from $K$, so no transition is enabled at $w$; and $\Phi(w') = 0$ forces any predecessor $w$ of $w'$ to have $\Phi(w) = 0$, so $w' \in Z$ cannot have a predecessor either.
- If $w \in G$, then $\Phi(w) = 1$, so every successor $w'$ has $\Phi(w') \ge 1$, meaning $w' \in G \cup T_0$. Groups 1 and 2 are disabled at $w$ because $w(\mathrm{trap}_0) = 0$ and $|w|_{K_0} = 1$. For any $s \in K_0$, only transitions consuming $s$ are enabled at $w \in G_s$.
  - On $G_{q_0}$: group 3 is enabled iff $w(r) \ge 1$ for some $r \in P \cup \{d\}$, i.e., iff $w \ne x_0$, and sends $w$ to $T_0$. The only other transitions consuming $q_0$ are the three group-6 transitions from $q_0$.
  - On $G_{b_j}$: the group-4 transitions $b_j \leftrightarrow b_j + r$ connect every $(M, m_d, e_{b_j})$ to $(0, 0, e_{b_j})$ and back, making $G_{b_j}$ a single SCC, and $b_j \to b_{j+1}$ connects $G_{b_j}$ to $G_{b_{j+1}}$ (or $T_0$ for $j = 4$). Since $b_j$ is never produced by any transition from $G_{b_m}$ ($m > j$) or $T_0$, the order $G_{b_1} <_s G_{b_2} <_s G_{b_3} <_s G_{b_4} <_s T_0$ is strict.
  - On $G_{c_j}$: identically, each $G_{c_j}$ is a single SCC, $G_{c_j}$ only moves to $G_{c_j} \cup G_{c_{j-1}}$ ($j \ge 2$) and $G_{c_1}$ only moves within $G_{c_1}$. Since no transition in groups 1–5 consumes $c_j$ to produce $\mathrm{trap}_0$ when $|w|_{K_0} = 1$, $G_C$ is forward-closed and disjoint from $T_0$, with $G_{c_4} <_s G_{c_3} <_s G_{c_2} <_s G_{c_1}$.
  - On $G_{q_{\mathrm{out}}}$: no transition in groups 3–6 consumes $q_{\mathrm{out}}$, so every marking is a deadlock.
  - On $G_{q_{1s}}, G_{q_{2s}}, G_{q_1}, G_{q_2}$: the stated transitions are precisely the transitions in groups 3–6 consuming those places, and none produces $\mathrm{trap}_0$. $\square$

---

## 3. Fixed Equality-Free $\mathrm{FO}(\to^*)$ Sentence $\varphi$

Define the strict preorder abbreviation $x <_s y \;\equiv\; (x \to^* y) \wedge \neg(y \to^* x)$ and the following $\mathrm{FO}(\to^*)$ formulae (every atomic formula has the form $u \to^* v$):

1. $\mathrm{dead}(w) \;\equiv\; \forall v\;(w \to^* v \Rightarrow v \to^* w)$.
2. $\mathrm{is\_chain}(w) \;\equiv\; \forall u\,\forall v\;\big((w \to^* u \wedge w \to^* v) \Rightarrow (u \to^* v \vee v \to^* u)\big)$.
3. $\mathrm{in\_T0}(w) \;\equiv\; \mathrm{dead}(w) \wedge \exists u_1\,\exists u_2\,\exists u_3\,\exists u_4\;\big(\mathrm{is\_chain}(u_1) \wedge u_1 <_s u_2 \wedge u_2 <_s u_3 \wedge u_3 <_s u_4 \wedge u_4 <_s w\big)$.
4. $\mathrm{good}(w) \;\equiv\; \neg\,\mathrm{is\_chain}(w) \wedge \neg\exists t\;\big(\mathrm{in\_T0}(t) \wedge w \to^* t\big)$.
5. For each $m \in \{2, 3, 4\}$:
   $$\mathrm{chain\_ge}_m(c) \;\equiv\; \mathrm{is\_chain}(c) \wedge \neg\exists t\;\big(\mathrm{in\_T0}(t) \wedge c \to^* t\big) \wedge \exists v_2\cdots\exists v_m\;(c <_s v_2 \wedge \cdots \wedge v_{m-1} <_s v_m).$$
6. $\mathrm{is\_x0}(w) \;\equiv\; \mathrm{good}(w) \wedge \exists c\;\big(w \to^* c \wedge \mathrm{chain\_ge}_4(c)\big)$.
7. $\mathrm{is\_q1s}(w) \;\equiv\; \mathrm{good}(w) \wedge \exists c\;\big(w \to^* c \wedge \mathrm{chain\_ge}_3(c)\big) \wedge \neg\exists c\;\big(w \to^* c \wedge \mathrm{chain\_ge}_4(c)\big)$.
8. $\mathrm{is\_q2s}(w) \;\equiv\; \mathrm{good}(w) \wedge \exists c\;\big(w \to^* c \wedge \mathrm{chain\_ge}_2(c)\big) \wedge \neg\exists c\;\big(w \to^* c \wedge \mathrm{chain\_ge}_3(c)\big)$.
9. $\mathrm{is\_out}(x_0, w) \;\equiv\; \mathrm{dead}(w) \wedge \neg\,\mathrm{in\_T0}(w) \wedge (x_0 \to^* w) \wedge \neg\exists c\;\big(\mathrm{chain\_ge}_2(c) \wedge c \to^* w\big)$.

Finally, set:
$$\varphi \;\equiv\; \exists x_0\,\exists y_1\,\exists y_2\;\Big(\mathrm{is\_x0}(x_0) \wedge (x_0 \to^* y_1) \wedge \mathrm{is\_q1s}(y_1) \wedge (x_0 \to^* y_2) \wedge \mathrm{is\_q2s}(y_2) \wedge \forall w\;\big(\mathrm{is\_out}(x_0, w) \Rightarrow (y_1 \to^* w \Leftrightarrow y_2 \to^* w)\big)\Big).$$

Clearly $\varphi$ is a fixed sentence of $\mathrm{FO}(\to^*)$ independent of $\mathcal{N}_1, \mathcal{N}_2$ and $|P|$.

**Lemma 2 (Exact denotations in $\mathrm{UG}(\mathcal{N})$).** Let $G_B = \bigsqcup_{j=1}^4 G_{b_j}$. In $\mathrm{UG}(\mathcal{N})$:
1. $\mathrm{dead}^{\mathrm{UG}(\mathcal{N})} = T_0 \cup Z \cup G_{c_1} \cup G_{q_{\mathrm{out}}}$.
2. $\mathrm{is\_chain}^{\mathrm{UG}(\mathcal{N})} \supseteq T_0 \cup Z \cup G_{q_{\mathrm{out}}} \cup G_C \cup G_B$, and $\mathrm{is\_chain}^{\mathrm{UG}(\mathcal{N})} \cap (G_{q_0} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}) = \emptyset$.
3. $\mathrm{in\_T0}^{\mathrm{UG}(\mathcal{N})} = T_0$.
4. $\mathrm{good}^{\mathrm{UG}(\mathcal{N})} = \{x_0\} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$.
5. For $m \in \{2, 3, 4\}$, $\mathrm{chain\_ge}_m^{\mathrm{UG}(\mathcal{N})} = \bigsqcup_{j=m}^4 G_{c_j}$.
6. $\mathrm{is\_x0}^{\mathrm{UG}(\mathcal{N})} = \{x_0\}$, $\;\mathrm{is\_q1s}^{\mathrm{UG}(\mathcal{N})} = G_{q_{1s}}$, and $\;\mathrm{is\_q2s}^{\mathrm{UG}(\mathcal{N})} = G_{q_{2s}}$.
7. For $x_0 = (0, 0, e_{q_0})$, $\;\mathrm{is\_out}(x_0, \cdot)^{\mathrm{UG}(\mathcal{N})} = \{(M, m_d, e_{q_{\mathrm{out}}}) : M \in \mathrm{Reach}(\mathcal{N}_1) \cup \mathrm{Reach}(\mathcal{N}_2),\; m_d \in \{0, 1\}\}$.

*Proof.*
(1) By Lemma 1, every marking in $T_0, G_{c_1}$ lies in a forward-closed SCC and every marking in $Z, G_{q_{\mathrm{out}}}$ has no outgoing transitions, so all satisfy $\mathrm{dead}$. Conversely, every marking in $H, G_B, G_{q_0} \setminus \{x_0\}$ strictly reaches $T_0$, every marking in $G_{c_2} \cup G_{c_3} \cup G_{c_4}$ strictly reaches $G_{c_1}$, and every marking in $\{x_0\} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$ strictly reaches $G_C$ (which cannot reach back). None satisfies $\mathrm{dead}$.

(2) The reachable set of any marking in $T_0, Z, G_{q_{\mathrm{out}}}$ is a single SCC, and the reachable sets from $G_C$ and $G_B$ are totally preordered chains $G_{c_j} <_s \cdots <_s G_{c_1}$ and $G_{b_j} <_s \cdots <_s G_{b_4} <_s T_0$, so $\mathrm{is\_chain}$ holds on $T_0 \cup Z \cup G_{q_{\mathrm{out}}} \cup G_C \cup G_B$. On the other hand, any $w = (M, m_d, e_{q_i}) \in G_{q_i}$ ($i \in \{1, 2\}$) reaches both $v_0 = (M, m_d, e_{q_{\mathrm{out}}})$ and $v_1 = (M, m_d + 1, e_{q_{\mathrm{out}}})$, which are distinct markings in $G_{q_{\mathrm{out}}}$ with no outgoing transitions, hence incomparable under $\to^*$. Every marking in $G_{q_{is}}$ reaches some marking in $G_{q_i}$ (via $q_{is} \to q_i$), and every marking $(M, m_d, e_{q_0}) \in G_{q_0}$ reaches $(M + M_1, m_d, e_{q_{1s}}) \in G_{q_{1s}}$ (via $q_0 \to q_{1s} + M_1$), so all of them reach two incomparable markings and fail $\mathrm{is\_chain}$.

(3) If $w \in T_0$, set $u_j = (0, 0, e_{b_j})$ for $j = 1, 2, 3, 4$; by (1), (2), and Lemma 1(4), $\mathrm{dead}(w)$, $\mathrm{is\_chain}(u_1)$, and $u_1 <_s u_2 <_s u_3 <_s u_4 <_s w$ hold, so $\mathrm{in\_T0}(w)$ holds. Conversely, suppose $\mathrm{in\_T0}(w)$ holds with witnesses $u_1 <_s u_2 <_s u_3 <_s u_4 <_s w$ and $\mathrm{is\_chain}(u_1)$.
- If $u_1 \in T_0$, then $w \in T_0$ since $T_0$ is forward-closed.
- If $u_1 \in H$, then $w \in H \cup T_0$ by Lemma 1(2); since $\mathrm{dead}(w)$ excludes $H$ by (1), we have $w \in T_0$.
- If $u_1 \in G_B$, then $u_1 \to^* w$ forces $w \in G_B \cup T_0$; since $\mathrm{dead}(w)$ excludes $G_B$ by (1), we have $w \in T_0$.
- By (2), $u_1 \notin G_{q_0} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$.
- The only remaining case is $u_1 \in Z \cup G_{q_{\mathrm{out}}} \cup G_C$, which is forward-closed and partitioned into SCCs on which every strict $<_s$-chain has at most $1$ element (on $Z \cup G_{q_{\mathrm{out}}}$) or at most $4$ elements (on $G_C$, which has only the $4$ SCCs $G_{c_4} <_s G_{c_3} <_s G_{c_2} <_s G_{c_1}$). Hence a $5$-element strict chain $u_1 <_s u_2 <_s u_3 <_s u_4 <_s w$ is impossible.
Thus $w \in T_0$.

(4) By (3) and Lemma 1, the markings that reach $T_0$ are precisely $T_0 \cup H \cup G_B \cup (G_{q_0} \setminus \{x_0\})$. Removing these from $\mathbb{N}^{P'}$ leaves $Z \cup G_{q_{\mathrm{out}}} \cup G_C \cup \{x_0\} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$. Intersecting with $\neg\,\mathrm{is\_chain}$ via (2) gives exactly $\{x_0\} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$.

(5) By (2), (3), and Lemma 1, the markings satisfying $\mathrm{is\_chain}(c) \wedge \neg\exists t\,(\mathrm{in\_T0}(t) \wedge c \to^* t)$ are precisely $Z \cup G_{q_{\mathrm{out}}} \cup G_C$. On $Z \cup G_{q_{\mathrm{out}}} \cup G_{c_1}$, no strict step $c <_s v_2$ exists; on $G_{c_j}$ ($j \in \{2, 3, 4\}$), the reachable SCCs form the exact $j$-element chain $G_{c_j} <_s G_{c_{j-1}} <_s \cdots <_s G_{c_1}$, so a $m$-element strict chain starting at $c$ exists iff $m \le j$.

(6) By Lemma 1(4), the reachable subsets of $G_C$ from each part of $\mathrm{good}^{\mathrm{UG}(\mathcal{N})}$ are:
- from $x_0$: $G_C$ (contains $G_{c_4}$),
- from $G_{q_{1s}}$: $G_{c_3} \cup G_{c_2} \cup G_{c_1}$ (contains $G_{c_3}$, misses $G_{c_4}$),
- from $G_{q_{2s}}$: $G_{c_2} \cup G_{c_1}$ (contains $G_{c_2}$, misses $G_{c_3}, G_{c_4}$),
- from $G_{q_1} \cup G_{q_2}$: $G_{c_1}$ (misses $G_{c_2}, G_{c_3}, G_{c_4}$).
Combining with (4) and (5) yields (6) immediately.

(7) By Lemma 1(4), starting from $x_0 = (0, 0, e_{q_0})$, the reachable markings in $\mathrm{dead} \setminus T_0 = Z \cup G_{c_1} \cup G_{q_{\mathrm{out}}}$ are precisely
$$G_{c_1} \;\cup\; \{(M, m_d, e_{q_{\mathrm{out}}}) : M \in \mathrm{Reach}(\mathcal{N}_1) \cup \mathrm{Reach}(\mathcal{N}_2),\; m_d \in \{0, 1\}\},$$
since $q_{is} \to q_i$ does not modify $M$ or $m_d$, embedded $\mathcal{N}_i$-transitions modify only $M$ (staying within $\mathrm{Reach}(\mathcal{N}_i)$), and exiting via $q_i \to q_{\mathrm{out}}$ or $q_i \to q_{\mathrm{out}} + d$ happens once and sets $m_d \in \{0, 1\}$. Every $w \in G_{c_1}$ is reached from $(0, 0, e_{c_2}) \in \mathrm{chain\_ge}_2^{\mathrm{UG}(\mathcal{N})}$, whereas no marking in $G_{q_{\mathrm{out}}}$ is reachable from $G_{c_2} \cup G_{c_3} \cup G_{c_4}$ (since $G_C$ is forward-closed and disjoint from $G_{q_{\mathrm{out}}}$). Hence $\mathrm{is\_out}(x_0, \cdot)$ selects exactly the stated set. $\square$

---

## 4. Correctness of the Reduction

**Claim.** $\mathrm{UG}(\mathcal{N}) \models \varphi \iff \mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$.

*Proof.* By Lemma 2(6), any valuation witnessing $\mathrm{is\_x0}(x_0)$ must assign $x_0 = (0, 0, e_{q_0})$. By Lemma 1(4), no transition outside $G_{q_0}$ produces $q_{is}$, and the unique transition from $x_0$ into $G_{q_{is}}$ produces $(M_i, 0, e_{q_{is}})$. Hence, for $i \in \{1, 2\}$,
$$\{y_i : \mathrm{UG}(\mathcal{N}) \models (x_0 \to^* y_i) \wedge \mathrm{is\_q}i\mathrm{s}(y_i)\} = \{(M_i, 0, e_{q_{is}})\}.$$
Thus $\mathrm{UG}(\mathcal{N}) \models \varphi$ holds iff for every $w \in \mathrm{is\_out}(x_0, \cdot)^{\mathrm{UG}(\mathcal{N})}$, we have $y_1 \to^* w \iff y_2 \to^* w$, where $y_i = (M_i, 0, e_{q_{is}})$.

For each $i \in \{1, 2\}$, the only way for $y_i = (M_i, 0, e_{q_{is}})$ to reach a marking $(M, m_d, e_{q_{\mathrm{out}}}) \in G_{q_{\mathrm{out}}}$ is to fire $q_{is} \to q_i$, execute a firing sequence of $\mathcal{N}_i$ from $M_i$ to $M$, and fire either $q_i \to q_{\mathrm{out}}$ (giving $m_d = 0$) or $q_i \to q_{\mathrm{out}} + d$ (giving $m_d = 1$). (The alternative transition $q_{is} \to c_{4-i}$ enters the forward-closed set $G_C$, which cannot reach $G_{q_{\mathrm{out}}}$.) Therefore, for every $M \in \mathbb{N}^P$ and $m_d \in \{0, 1\}$,
$$y_i \to^* (M, m_d, e_{q_{\mathrm{out}}}) \iff M \in \mathrm{Reach}(\mathcal{N}_i).$$
Combining this with Lemma 2(7):
- If $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$, then for every $w = (M, m_d, e_{q_{\mathrm{out}}}) \in \mathrm{is\_out}(x_0, \cdot)^{\mathrm{UG}(\mathcal{N})}$ we have $y_1 \to^* w \iff M \in \mathrm{Reach}(\mathcal{N}_1) \iff M \in \mathrm{Reach}(\mathcal{N}_2) \iff y_2 \to^* w$, so $\mathrm{UG}(\mathcal{N}) \models \varphi$.
- Conversely, if $\mathrm{UG}(\mathcal{N}) \models \varphi$ and $M \in \mathrm{Reach}(\mathcal{N}_1)$, then $w = (M, 0, e_{q_{\mathrm{out}}}) \in \mathrm{is\_out}(x_0, \cdot)^{\mathrm{UG}(\mathcal{N})}$ satisfies $y_1 \to^* w$, hence $y_2 \to^* w$, so $M \in \mathrm{Reach}(\mathcal{N}_2)$. Symmetrically $\mathrm{Reach}(\mathcal{N}_2) \subseteq \mathrm{Reach}(\mathcal{N}_1)$.

By Theorem `theo-hack` (Baker 1973 / Hack 1976), $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$ is undecidable (and already undecidable for $|P| = 5$ by Jančar 1995, giving $|P'| = 21$). Therefore $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$ is undecidable. $\square$

---

## 5. Non-Claims & Remarks

- **Weighted vs. ordinary nets:** Our net uses arc weight $2$ on $\mathrm{trap}_0 \to 2\,\mathrm{trap}_0$, $2\,\mathrm{trap}_0 \to \mathrm{trap}_0$, and $s + s \to \mathrm{trap}_0$ ($s \in K_0$), plus weights $M_i(p)$ on $q_0 \to q_{is} + M_i$, matching the paper's definition $F : (P \times T) \cup (T \times P) \to \mathbb{N}$ (`finalFull.tex:275–277`). We make no claim here about ordinary nets ($F \in \{0, 1\}$), though `darondeau12` Open problem 4 is stated for general Petri nets.
- **Other open problems in `darondeau12`:** Open problems 1 ($\mathrm{MC}(\mathrm{FO}_P(\to^*), \mathrm{URG})$), 2 ($\mathrm{MC}(\mathrm{FO}_F(\to^*), \mathrm{URG})$), and 3 ($\mathrm{MC}(\exists\mathrm{FO}(\to^*), \mathrm{URG})$ / $\mathrm{MC}(\exists\mathrm{FO}(\to^*, \to), \mathrm{URG})$) are not addressed here; Open problem 5 is already treated in `targets/darondeau-1210.2972-semilinear-fo-reach/`.
- **Verification script:** [verify.py](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-ug-fo-reach/verify.py) constructs the exact literal Petri net $(P', T', F', x_0)$ and checks:
  1. exact counts $|P'| = k + 16$ and $|T'| = |T_1| + |T_2| + 19k + 174$, non-negative integer arc weights, and $\Delta \Phi \ge 0$ for every $t \in T'$;
  2. completeness of pairwise collapse ($105$ pairs in $K_0$), $q_0$ empty-data guard, $T_0$/$B$/$C$ transition structure, and absence of transitions consuming $q_{\mathrm{out}}$ or returning from $G \setminus G_{q_0}$ to $G_{q_0}$ or $G_{q_{is}}$;
  3. direct evaluation of the exact equality-free $\mathrm{FO}(\to^*)$ AST of $\varphi$ (and point-by-point verification of all subformulae in Lemma 2) on exact reachability-quotient models of $\mathrm{UG}(\mathcal{N})$ for $8$ test pairs $(\mathcal{N}_1, \mathcal{N}_2)$ ($4$ with equal reachability sets, $4$ unequal), covering empty $T_i$, $M_i = 0$, self-loops, cycles, different initial markings with equal reachability sets, strict inclusions, and incomparable sets;
  4. direct BFS verification of the literal net firing relation on a bounded concrete state slice (no quotienting) for a representative equal and unequal pair.
