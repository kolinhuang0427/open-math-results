# Proof: `#EXPSPACE`-Completeness of Binary-Bound LTL $k$-Tree-Model Counting

**Target:** `arXiv:1408.5752v2` (*FSTTCS 2014*; *Acta Informatica* **55**(3):191–212, 2018, `doi:10.1007/s00236-016-0284-z`), Theorem `\ref{binaryHardnessTree}` (`arxiv.tex:L431–434`) and Section 5 (`arxiv.tex:L519–521`).

**Theorem.** *Given an LTL formula $\varphi$ over $\AP = I \cup O$ and a bound $k \in \nats$ encoded in binary, the problem of computing the number of $k$-tree-models of $\varphi$ (up to isomorphism) is in $\sharpexpspaceprime$ (i.e., `#EXPSPACE`), and hence (by Theorem `\ref{binaryHardnessTree}`) $\sharpexpspaceprime$-complete.*

The proof works identically whether "height $k$" denotes **exact** height $k$ or height **at most** $k$, and whether $\AP = I \cup O$ is fixed or given as part of the input. (We treat the exact-height-$k$ convention as primary; omitting the single 1-bit flag `hit_k` yields height $\le k$.)

---

## 1. Rigidity and Canonical Encoding of $k$-Tree-Models

Let $\mathcal{S} = (S, s_0, \tau, o)$ be a $k$-tree-model of $\varphi$ over $\AP = I \cup O$ (`arxiv.tex:L109–114, L140–142`). By definition, $\mathcal{S}$ consists of:
- a finite rooted tree $T$ with root $s_0$ and height $k$ (every leaf has depth $d \in \{0, \dots, k\}$, and at least one leaf has depth $k$), where each internal node $u$ has exactly one outgoing tree-edge labeled by each direction $e \in 2^I$ to a distinct child $c_e(u)$;
- a node labeling $o : S \to 2^O$;
- for each leaf $\ell$ and each direction $e \in 2^I$, a back-edge $\tau(\ell, e) = a$ to some node $a$ on the unique root-to-$\ell$ tree-branch (including possibly $a = \ell$ itself, a self-loop, or $a = s_0$).

**Lemma 1 (Rigidity).** *Every $k$-tree-model $\mathcal{S}$ has a unique canonical description by a DFS preorder stream of choices `(o(u), is_leaf(u))` for internal nodes and `(o(ℓ), is_leaf(ℓ)=1, (depth(τ(ℓ, e)))_{e ∈ 2^I})` for leaves, ordering $2^I$ lexicographically. Two $k$-tree-models are isomorphic (as pointed $2^O$-labeled $2^I$-transition systems) if and only if they have the same canonical description.*

*Proof.* The tree-edges are deterministic and uniquely labeled by $2^I$, and all back-edges go strictly from leaves to ancestors (so they never decrease depth without being distinguishable from tree-edges: every tree-edge increases depth from $d$ to $d+1$, while every back-edge goes from depth $d$ to depth $\le d$). By induction on depth $d$, any isomorphism $\pi : \mathcal{S}_1 \to \mathcal{S}_2$ fixes the root ($\pi(s_0^{(1)}) = s_0^{(2)}$) and preserves outgoing $e$-edges, hence maps the unique node reached by tree-path $w \in (2^I)^d$ in $\mathcal{S}_1$ to the unique node reached by $w$ in $\mathcal{S}_2$, preserving leaf status, node label $o(u)$, and back-edge target depth $\mathrm{depth}(\tau(\ell, e))$. Conversely, identical canonical descriptions define identical labeled transition systems up to renaming states by their tree-path words. $\square$

*(Remark: Even if internal nodes were allowed to replace individual child edges by back-edges to ancestors, guessing a `child-or-back(e)` choice per `(u, e)` preserves rigidity and the exact same `#EXPSPACE` bound.)*

---

## 2. Self-Contained Vardi–Wolper NBA $\mathcal{A}_{\neg\varphi}$

Let $\psi = \neg\varphi$, and let $\mathrm{sub}(\psi)$ be the set of all subformulas of $\psi$, with $s = |\mathrm{sub}(\psi)| \le |\varphi| + 1$. We support all operators $\top, \bot, p \in \AP, \neg, \land, \lor, \to, \leftrightarrow, \next, \until, \mathcal{V}, \Diamond, \Box$ directly in $\mathrm{sub}(\psi)$ (where $\alpha \mathcal{V} \beta \equiv \neg((\neg\alpha) \until (\neg\beta))$, $\Diamond\alpha \equiv \top \until \alpha$, $\Box\alpha \equiv \bot \mathcal{V} \alpha$).

Define the generalized Büchi automaton (GBA) $\mathcal{G}_\psi = (Q_{\mathcal{G}}, Q_{\mathcal{G},0}, 2^{\AP}, \delta_{\mathcal{G}}, \{F_0, \dots, F_{r-1}\})$:
- $Q_{\mathcal{G}}$ consists of all subsets $C \subseteq \mathrm{sub}(\psi)$ satisfying the **local consistency** rules:
  - $\top \in C$, $\bot \notin C$;
  - $\neg\alpha \in C \iff \alpha \notin C$;
  - $\alpha \land \beta \in C \iff (\alpha \in C \land \beta \in C)$;
  - $\alpha \lor \beta \in C \iff (\alpha \in C \lor \beta \in C)$;
  - $\alpha \to \beta \in C \iff (\alpha \notin C \lor \beta \in C)$;
  - $\alpha \leftrightarrow \beta \in C \iff (\alpha \in C \iff \beta \in C)$.
- $Q_{\mathcal{G},0} = \{C \in Q_{\mathcal{G}} : \psi \in C\}$.
- For $C, C' \in Q_{\mathcal{G}}$ and $\sigma \in 2^{\AP}$, we have $C' \in \delta_{\mathcal{G}}(C, \sigma)$ iff:
  1. for all $p \in \mathrm{sub}(\psi) \cap \AP$: $p \in C \iff p \in \sigma$;
  2. for all $\next\alpha \in \mathrm{sub}(\psi)$: $\next\alpha \in C \iff \alpha \in C'$;
  3. for all $\alpha \until \beta \in \mathrm{sub}(\psi)$: $\alpha \until \beta \in C \iff (\beta \in C \lor (\alpha \in C \land \alpha \until \beta \in C'))$;
  4. for all $\Diamond\alpha \in \mathrm{sub}(\psi)$: $\Diamond\alpha \in C \iff (\alpha \in C \lor \Diamond\alpha \in C')$;
  5. for all $\alpha \mathcal{V} \beta \in \mathrm{sub}(\psi)$: $\alpha \mathcal{V} \beta \in C \iff (\beta \in C \land (\alpha \in C \lor \alpha \mathcal{V} \beta \in C'))$;
  6. for all $\Box\alpha \in \mathrm{sub}(\psi)$: $\Box\alpha \in C \iff (\alpha \in C \land \Box\alpha \in C')$.
- For each temporal eventuality/release subformula in $\mathrm{sub}(\psi)$, include one acceptance set:
  - for $\alpha \until \beta$: $F = \{C \in Q_{\mathcal{G}} : \alpha \until \beta \notin C \lor \beta \in C\}$;
  - for $\Diamond\alpha$: $F = \{C \in Q_{\mathcal{G}} : \Diamond\alpha \notin C \lor \alpha \in C\}$;
  - for $\alpha \mathcal{V} \beta$: $F = \{C \in Q_{\mathcal{G}} : \alpha \mathcal{V} \beta \in C \lor \beta \notin C\}$;
  - for $\Box\alpha$: $F = \{C \in Q_{\mathcal{G}} : \Box\alpha \in C \lor \alpha \notin C\}$.
  Let $r \le s$ be the number of such sets, and set $r' = \max(r, 1)$.

De-generalize $\mathcal{G}_\psi$ to a standard NBA $\mathcal{A}_\psi = (Q, Q_0, 2^{\AP}, \delta, F)$:
- $Q = Q_{\mathcal{G}} \times \{0, \dots, r'-1\}$, so $|Q| \le r' \cdot 2^s \le (|\varphi| + 1) \cdot 2^{|\varphi| + 1}$.
- $Q_0 = Q_{\mathcal{G},0} \times \{0\}$.
- If $r = 0$, set $F = Q$ and $(C', 0) \in \delta((C, 0), \sigma) \iff C' \in \delta_{\mathcal{G}}(C, \sigma)$.
- If $r \ge 1$, set $F = F_0 \times \{0\}$ and $(C', j') \in \delta((C, j), \sigma)$ iff $C' \in \delta_{\mathcal{G}}(C, \sigma)$ and $j' = (j+1) \bmod r$ when $C \in F_j$, else $j' = j$.

**Lemma 2 (Correctness and succinct evaluation of $\mathcal{A}_\psi$).**
1. *For every infinite word $\sigma : \nats \to 2^{\AP}$, $\mathcal{A}_\psi$ accepts $\sigma$ iff $\sigma \models \psi$ (equivalently, $\sigma \not\models \varphi$).*
2. *Representing each state $(C, j) \in Q$ as a bitstring of length $s + \lceil \log_2 r' \rceil = O(|\varphi|)$ bits, membership in $Q, Q_0, F$ and the transition test $(C', j') \in \delta((C, j), \sigma)$ are decidable in deterministic space $O(|\varphi| + |\AP|)$ without materializing $\delta$.*

*Proof.* (1) First, $\mathcal{A}_\psi$ accepts $\sigma$ iff $\mathcal{G}_\psi$ has a run $C_0, C_1, \dots$ on $\sigma$ visiting every $F_j$ infinitely often: for $r = 0$ both hold for every run; for $r \ge 1$, hitting $F_0 \times \{0\}$ infinitely often forces $j$ to cycle through $0 \to 1 \to \dots \to r-1 \to 0$ infinitely often, hitting each $F_j$; conversely, if every $F_j$ is visited infinitely often, the deterministic counter $j$ advances from every value in finitely many steps and hence hits $F_0 \times \{0\}$ infinitely often.

Second, $\mathcal{G}_\psi$ accepts $\sigma$ iff $\sigma \models \psi$:
- ($\Leftarrow$) Given $\sigma \models \psi$, define $C_t = \{\alpha \in \mathrm{sub}(\psi) : \sigma[t..] \models \alpha\}$. Then $C_0 \in Q_{\mathcal{G},0}$, all local and transition rules hold by the LTL semantics, and every $F_j$ is visited infinitely often: if $\alpha \until \beta \in C_t$ then $\beta \in C_{t'}$ for some $t' \ge t$; if $\alpha \mathcal{V} \beta \notin C_t$ then $\sigma[t..] \models (\neg\alpha) \until (\neg\beta)$, so $\beta \notin C_{t'}$ for some $t' \ge t$ (and $\Diamond, \Box$ are special cases).
- ($\Rightarrow$) Given an accepting run $C_0, C_1, \dots$ of $\mathcal{G}_\psi$ on $\sigma$, we prove by structural induction on $\alpha \in \mathrm{sub}(\psi)$ that for all $t \ge 0$, $\alpha \in C_t \iff \sigma[t..] \models \alpha$. Atoms, constants, Boolean connectives, and $\next$ follow immediately from local/transition rules.
  - For $\alpha \until \beta$: if $\alpha \until \beta \in C_t$, then $\beta \in C_{t'}$ for some $t' \ge t$ (otherwise rule 3 forces $\alpha \in C_s$ and $\alpha \until \beta \in C_s$ for all $s \ge t$, contradicting infinitely many visits to $F_{\alpha\until\beta}$); taking the least such $t'$ gives $\alpha \in C_s$ for $t \le s < t'$ and $\beta \in C_{t'}$, so $\sigma[t..] \models \alpha \until \beta$ by IH. Conversely, if $\sigma[t..] \models \alpha \until \beta$, pick $t' \ge t$ with $\sigma[t'..] \models \beta$ and $\sigma[s..] \models \alpha$ for $t \le s < t'$; by IH and backward induction via rule 3, $\alpha \until \beta \in C_t$. ($\Diamond\alpha$ is identical with $\top$.)
  - For $\alpha \mathcal{V} \beta$: if $\alpha \mathcal{V} \beta \in C_t$, rule 5 and induction imply $\beta \in C_s$ for all $s \ge t$ up to and including the first $t' \ge t$ with $\alpha \in C_{t'}$ (or for all $s \ge t$ if no such $t'$ exists), so $\sigma[t..] \models \alpha \mathcal{V} \beta$ by IH. Conversely, if $\alpha \mathcal{V} \beta \notin C_t$, then $\beta \notin C_{t'}$ for some $t' \ge t$ (otherwise rule 5 forces $\beta \in C_s$, $\alpha \notin C_s$, and $\alpha \mathcal{V} \beta \notin C_{s+1}$ for all $s \ge t$, contradicting infinitely many visits to $F_{\alpha\mathcal{V}\beta}$); taking the least such $t'$ gives $\alpha \notin C_s$ for all $t \le s < t'$ (by induction from $t$ using rule 5: $\alpha \mathcal{V} \beta \notin C_s$ and $\beta \in C_s$ imply $\alpha \notin C_s$ and $\alpha \mathcal{V} \beta \notin C_{s+1}$) and $\beta \notin C_{t'}$, so $\sigma[t..] \models (\neg\alpha) \until (\neg\beta)$, i.e., $\sigma[t..] \not\models \alpha \mathcal{V} \beta$ by IH. *(Note: $\alpha \mathcal{V} \beta$ fails as soon as $\beta$ fails at $t'$ while $\alpha$ failed on all $t \le s < t'$, matching the standard weak/strong dual semantics $\neg((\neg\alpha)\until(\neg\beta))$!)* ($\Box\alpha$ is identical with $\bot$.)

(2) Immediate by checking each rule sequentially against the bitstrings of $(C, j), (C', j')$, and $\sigma$ in $O(|\varphi| + |\AP|)$ bits. $\square$

---

## 3. Exact 3-Segment Büchi Floyd–Warshall Closure

Let $H = (Q, E^{(0)}, E^{(1)})$ be a finite directed graph with two edge relations $E^{(0)}, E^{(1)} \subseteq Q \times Q$ (labeled $0$ = no accepting state seen, $1$ = accepting state seen). Define:
- $\mathrm{reach}_0(q, q')$: there exists a walk of length $\ge 0$ in $H$ (using edges from $E^{(0)} \cup E^{(1)}$) from $q$ to $q'$.
- $\mathrm{reach}_1(q, q')$: there exists a walk of length $\ge 1$ in $H$ from $q$ to $q'$ containing at least one edge from $E^{(1)}$.

Order $Q = \{q_1, \dots, q_{|Q|}\}$ and let $V_t = \{q_1, \dots, q_t\}$ ($V_0 = \emptyset$). Initialize:
$$r_0^{(0)}[x, y] := (x = y) \lor (x, y) \in E^{(0)} \cup E^{(1)}, \qquad r_1^{(0)}[x, y] := (x, y) \in E^{(1)}.$$
For $t = 1, \dots, |Q|$, setting $v = q_t$, update (reading from $r_0^{(t-1)}, r_1^{(t-1)}$ into $r_0^{(t)}, r_1^{(t)}$):
$$r_0^{(t)}[x, y] := r_0^{(t-1)}[x, y] \;\lor\; (r_0^{(t-1)}[x, v] \land r_0^{(t-1)}[v, y]),$$
$$r_1^{(t)}[x, y] := r_1^{(t-1)}[x, y] \;\lor\; (r_1^{(t-1)}[x, v] \land r_0^{(t-1)}[v, y]) \;\lor\; (r_0^{(t-1)}[x, v] \land r_1^{(t-1)}[v, y]) \;\lor\; (r_0^{(t-1)}[x, v] \land r_1^{(t-1)}[v, v] \land r_0^{(t-1)}[v, y]).$$

**Lemma 3.** *For every $t \in \{0, \dots, |Q|\}$ and all $x, y \in Q$, $r_0^{(t)}[x, y]$ (resp. $r_1^{(t)}[x, y]$) holds iff there is a walk of length $\ge 0$ (resp. length $\ge 1$ with at least one $E^{(1)}$-edge) from $x$ to $y$ whose strictly internal vertices all lie in $V_t$. In particular, $r_0^{(|Q|)} = \mathrm{reach}_0$ and $r_1^{(|Q|)} = \mathrm{reach}_1$, computed in deterministic space $4|Q|^2 + O(\log |Q|)$ bits.*

*Proof.* Induction on $t$. For $t = 0$, a walk with no internal vertices has length $0$ (only $x = y$, contributing to $r_0^{(0)}$) or length $1$ (an edge in $E^{(0)} \cup E^{(1)}$). For $t \ge 1$ ($v = q_t$), soundness of every disjunct follows by concatenating walks guaranteed by the IH (with internal vertices in $V_{t-1} \cup \{v\} = V_t$; note any disjunct involving $r_1^{(t-1)}$ contributes at least one $E^{(1)}$-edge). Conversely, let $W$ be a walk from $x$ to $y$ with strictly internal vertices in $V_t$. If $v$ is not a strictly internal vertex of $W$, the IH applies directly. Otherwise, split $W = P \cdot M \cdot S$ at the **first** strictly internal occurrence of $v$ and the **last** strictly internal occurrence of $v$. Then $P : x \to v$ and $S : v \to y$ are nonempty walks whose strictly internal vertices lie in $V_{t-1}$, so $r_0^{(t-1)}[x, v]$ and $r_0^{(t-1)}[v, y]$ hold (yielding $r_0^{(t)}[x, y]$). If $W$ contains an $E^{(1)}$-edge:
- if it lies in $P$, then $r_1^{(t-1)}[x, v] \land r_0^{(t-1)}[v, y]$ holds;
- if it lies in $S$, then $r_0^{(t-1)}[x, v] \land r_1^{(t-1)}[v, y]$ holds;
- if it lies in $M$ (so $M$ is a nonempty closed walk from $v$ to $v$), split $M$ into minimal nonempty excursions between consecutive visits to $v$. Each excursion has all strictly internal vertices in $V_{t-1}$, and at least one contains an $E^{(1)}$-edge, so $r_1^{(t-1)}[v, v]$ holds, giving $r_0^{(t-1)}[x, v] \land r_1^{(t-1)}[v, v] \land r_0^{(t-1)}[v, y]$.

Space: storing $r_0^{(t-1)}, r_1^{(t-1)}, r_0^{(t)}, r_1^{(t)}$ takes $4|Q|^2$ bits, plus $O(\log |Q|)$ bits for loop indices. $\square$

---

## 4. Exact Bottom-Up Subtree Summaries

Fix a $k$-tree-model $\mathcal{S} = (S, s_0, \tau, o)$ and the NBA $\mathcal{A}_\psi = (Q, Q_0, 2^{\AP}, \delta, F)$ for $\psi = \neg\varphi$. For a node $u \in S$ at depth $d \in \{0, \dots, k\}$, let $T_u \subseteq S$ be the set of nodes in the subtree rooted at $u$ (including $u$), and let $\mathrm{Anc}(u) = \{a_0, a_1, \dots, a_{d-1}\}$ be the strict ancestors of $u$ indexed by depth $w \in \{0, \dots, d-1\}$ (with $a_0 = s_0$, and let $a_d = u$).

In the product graph $\mathcal{S} \times \mathcal{A}_\psi$, an edge $(s, q) \xrightarrow{e} (s', q')$ exists iff $s' = \tau(s, e)$ and $q' \in \delta(q, o(s) \cup e)$. We label this edge with color $1$ if $q \in F$ and $0$ if $q \notin F$. Thus, a finite nonempty path $\rho = (s_0', q_0'), (s_1', q_1'), \dots, (s_\ell', q_\ell')$ ($\ell \ge 1$) has color $1$ iff $\{q_0', \dots, q_{\ell-1}'\} \cap F \neq \emptyset$ (excluding the final state $q_\ell'$).

For each node $u$ at depth $d$, define the **monotonic true summary** $(R_u^{(0)}, R_u^{(1)}, S_u)$:
- For $w \in \{0, \dots, d-1\}$ and $q, q' \in Q$:
  - $(q, w, q') \in R_u^{(0)}$ iff there exists a nonempty path $\rho = (u, q), (s_1', q_1'), \dots, (s_{\ell-1}', q_{\ell-1}'), (a_w, q')$ in $\mathcal{S} \times \mathcal{A}_\psi$ such that $s_1', \dots, s_{\ell-1}' \in T_u$ (note: $\rho$ may revisit $u$ arbitrarily many times, and its final step is a back-edge from a leaf of $T_u$ to $a_w$), regardless of whether $F$ is visited;
  - $(q, w, q') \in R_u^{(1)}$ iff there exists such a path $\rho$ whose color is $1$ (i.e., $\{q, q_1', \dots, q_{\ell-1}'\} \cap F \neq \emptyset$).
- For $q \in Q$: $q \in S_u$ iff there exists an infinite accepting run of $\mathcal{A}_\psi$ starting at $(u, q)$ whose nodes all lie in $T_u$.

Define the **computed summary** $(\widehat{R}_u^{(0)}, \widehat{R}_u^{(1)}, \widehat{S}_u)$ (represented by bit-arrays $R_0, R_1, S$, with $R_u^{(0)} = R_0 \cup R_1$ and $R_u^{(1)} = R_1$) bottom-up as follows:
1. Initialize bit-arrays $E_0, E_1 \subseteq Q \times \{0, \dots, d\} \times Q$ to $\emptyset$ and `can_acc[q]` to `false` for all $q \in Q$.
2. **If $u$ is a leaf:** for each direction $e \in 2^I$, let $w = \mathrm{depth}(\tau(u, e)) \in \{0, \dots, d\}$; for each $q \in Q$ and $q' \in \delta(q, o(u) \cup e)$, add $(q, w, q')$ to $E_1$ if $q \in F$, else to $E_0$.
3. **If $u$ is an internal node:** for each direction $e \in 2^I$ (sequentially, one child $c_e = \tau(u, e)$ at a time), obtain child bit-arrays $(R_{0,c}, R_{1,c}, S_c)$ (note $\mathrm{Anc}(c_e) = \{a_0, \dots, a_d\}$). For each $q \in Q$ and $q_1 \in \delta(q, o(u) \cup e)$:
   - if $q_1 \in S_c$, set `can_acc[q] := true`;
   - for each $w \in \{0, \dots, d\}$ and $q' \in Q$: if $(q_1, w, q') \in R_{1,c}$, add $(q, w, q')$ to $E_1$; if $(q_1, w, q') \in R_{0,c}$, add $(q, w, q')$ to $E_1$ when $q \in F$ and to $E_0$ otherwise.
4. Form the graph $H_u = (Q, E_u^{(0)}, E_u^{(1)})$ where $E_u^{(c)} = \{(q, q') : (q, d, q') \in E_c\}$, and apply Lemma 3 to compute $\mathrm{reach}_0, \mathrm{reach}_1$.
5. Set:
   - $q \in S \iff \exists q_1 \in Q : \mathrm{reach}_0(q, q_1) \land (\mathrm{reach}_1(q_1, q_1) \lor \mathtt{can\_acc}[q_1])$;
   - for each $w \in \{0, \dots, d-1\}$ and $q, q' \in Q$:
     - $(q, w, q') \in R_0 \iff \exists q_1 \in Q : \mathrm{reach}_0(q, q_1) \land (q_1, w, q') \in E_0$;
     - $(q, w, q') \in R_1 \iff \exists q_1 \in Q : (\mathrm{reach}_1(q, q_1) \land ((q_1, w, q') \in E_0 \cup E_1)) \lor (\mathrm{reach}_0(q, q_1) \land (q_1, w, q') \in E_1)$.

**Lemma 4 (Exactness of bottom-up summaries).**
1. *For every node $u \in S$, $(R_0 \cup R_1, R_1, S) = (R_u^{(0)}, R_u^{(1)}, S_u)$.*
2. *$\mathcal{S}$ satisfies $\varphi$ if and only if $Q_0 \cap S_{s_0} = \emptyset$.*

*Proof.* (1) By structural induction on the subtree rooted at $u$ (bottom-up from leaves to $s_0$). First observe that in **both** the leaf and internal cases, $(E_0 \cup E_1, E_1)$ captures **exact single-excursion reachability**: for $w \in \{0, \dots, d\}$ and $q, q' \in Q$, $(q, w, q') \in E_0 \cup E_1$ (resp. $E_1$) iff there exists a nonempty path $\rho$ from $(u, q)$ to $(a_w, q')$ whose strictly intermediate nodes all lie in $T_u \setminus \{u\}$ (resp. and which visits $F$ before its final vertex $(a_w, q')$).
- For a leaf $u$, $T_u \setminus \{u\} = \emptyset$, so such a path has length $1$: $(u, q) \xrightarrow{e} (\tau(u, e), q')$, visiting $F$ iff $q \in F$. Step 2 adds $(q, w, q')$ to $E_1$ when $q \in F$ and to $E_0$ otherwise, matching exactly.
- For an internal node $u$, any such path begins with a step $(u, q) \xrightarrow{e} (c_e, q_1)$ for a unique $e \in 2^I$ and then takes a nonempty suffix $\rho'$ from $(c_e, q_1)$ to $(a_w, q')$ whose intermediate nodes lie in $T_{c_e}$ (since back-edges from leaves in $T_{c_e}$ only reach ancestors of $c_e$, so $\rho'$ cannot leave $T_{c_e}$ before its final back-edge step to $a_w \in \mathrm{Anc}(c_e)$). By the IH on $c_e$, such a suffix exists iff $(q_1, w, q') \in R_{0,c} \cup R_{1,c}$, and visits $F$ iff $(q_1, w, q') \in R_{1,c}$. Step 3 sets $(q, w, q') \in E_1$ iff $(q_1, w, q') \in R_{1,c}$ or ($q \in F$ and $(q_1, w, q') \in R_{0,c} \cup R_{1,c}$), and sets $(q, w, q') \in E_0 \cup E_1$ iff $(q_1, w, q') \in R_{0,c} \cup R_{1,c}$ — matching exactly.

Similarly, `can_acc[q]` holds iff there exists $e \in 2^I$ and $q_1 \in \delta(q, o(u) \cup e)$ such that an infinite accepting run starts at $(c_e, q_1)$ and stays entirely inside $T_{c_e}$ (for a leaf, `can_acc[q] = false` since $T_u \setminus \{u\} = \emptyset$).

Now verify $(R_0 \cup R_1, R_1) = (R_u^{(0)}, R_u^{(1)})$: any nonempty path $\rho$ from $(u, q)$ to $(a_w, q')$ ($w < d$) with all intermediate vertices in $T_u$ decomposes uniquely at its **last** visit to $u$ as $\rho = \rho_1 \cdot \rho_2$, where $\rho_1$ is a (possibly length-$0$) concatenation of single excursions from $u$ back to $u$ ending at some $(u, q_1)$, and $\rho_2$ is a single excursion from $(u, q_1)$ to $(a_w, q')$ avoiding $u$ at all intermediate nodes. By Lemma 3 and the single-excursion property:
- $\rho_1$ exists iff $\mathrm{reach}_0(q, q_1)$, and $\rho_2$ exists iff $(q_1, w, q') \in E_0 \cup E_1$. By Step 5, $(q, w, q') \in R_0 \cup R_1 \iff \exists q_1 : \mathrm{reach}_0(q, q_1) \land (q_1, w, q') \in E_0 \cup E_1$, matching $R_u^{(0)}$ exactly.
- $\rho$ visits $F$ iff either $\rho_1$ visits $F$ (i.e., $\mathrm{reach}_1(q, q_1) \land (q_1, w, q') \in E_0 \cup E_1$) or $\rho_2$ visits $F$ (i.e., $\mathrm{reach}_0(q, q_1) \land (q_1, w, q') \in E_1$). This matches Step 5's definition of $R_1$ verbatim, so $R_1 = R_u^{(1)}$.

Now verify $\widehat{S}_u = S_u$:
- ($\Rightarrow$) If $q \in \widehat{S}_u$, pick $q_1$ with $\mathrm{reach}_0(q, q_1)$. Then there is a finite path $\rho_0$ from $(u, q)$ to $(u, q_1)$ inside $T_u$. If $\mathrm{reach}_1(q_1, q_1)$, then there is a nonempty closed walk $\rho_c$ from $(u, q_1)$ to $(u, q_1)$ inside $T_u$ visiting $F$; the infinite run $\rho_0 \cdot \rho_c^\omega$ stays in $T_u$ and visits $F$ infinitely often. If `can_acc[q_1]`, then there is a step $(u, q_1) \xrightarrow{e} (c_e, q_2)$ followed by an infinite accepting run $\rho_\infty$ inside $T_{c_e}$ (by IH on $c_e$); $\rho_0 \cdot (u, q_1) \cdot \rho_\infty$ stays in $T_u$ and accepts. Thus $q \in S_u$.
- ($\Leftarrow$) Suppose $\rho = (s_0', q_0'), (s_1', q_1'), \dots$ is an infinite accepting run starting at $(u, q) = (s_0', q_0')$ staying entirely inside $T_u$.
  - **Case A:** $\rho$ visits $u$ infinitely often, say at indices $0 = t_0 < t_1 < t_2 < \dots$. Between each consecutive pair $t_j$ and $t_{j+1}$, $\rho[t_j .. t_{j+1}]$ is a single excursion from $(u, q_{t_j}')$ to $(u, q_{t_{j+1}}')$ with intermediate nodes in $T_u \setminus \{u\}$, giving an edge $(q_{t_j}', q_{t_{j+1}}')$ in $H_u$ (in $E_u^{(1)}$ if $\rho[t_j .. t_{j+1}-1]$ visits $F$). Since $\rho$ visits $F$ infinitely often, infinitely many excursions yield $E_u^{(1)}$-edges. By finiteness of $Q$, some state $q_1 \in Q$ appears infinitely often in $(q_{t_j}')_{j \ge 0}$; pick $j_1 < j_2$ with $q_{t_{j_1}}' = q_{t_{j_2}}' = q_1$ such that some excursion in $[j_1, j_2)$ visits $F$. Then $\mathrm{reach}_0(q, q_1)$ (via $t_0 \to t_{j_1}$) and $\mathrm{reach}_1(q_1, q_1)$ (via $t_{j_1} \to t_{j_2}$), so $q \in \widehat{S}_u$.
  - **Case B:** $\rho$ visits $u$ only finitely often. Let $t^*$ be the **last** index with $s_{t^*}' = u$. Then $\rho[0 .. t^*]$ decomposes into single excursions from $u$ to $u$, so $\mathrm{reach}_0(q, q_{t^*}')$ holds. At step $t^*$, $\rho$ moves to some child $c_e$ of $u$ with state $q_{t^*+1}' \in \delta(q_{t^*}', o(u) \cup e)$. Because no back-edge from $T_{c_e}$ can reach a sibling subtree without passing through $u$ (or an ancestor of $u$, which is forbidden since $\rho$ stays in $T_u$), the entire suffix $\rho[t^*+1 ..]$ remains inside $T_{c_e}$ and visits $F$ infinitely often. By IH on $c_e$, $q_{t^*+1}' \in \widehat{S}_{c_e}$, so `can_acc[q_{t^*}']` is `true`, and therefore $q \in \widehat{S}_u$.

(2) Since $T_{s_0} = S$, $Q_0 \cap \widehat{S}_{s_0} = Q_0 \cap S_{s_0} \neq \emptyset$ iff $\mathcal{S} \times \mathcal{A}_\psi$ has an infinite accepting run starting at $(s_0, q_0)$ for some $q_0 \in Q_0$. By Lemma 2(1), this holds iff there exists an initial path $\pi$ in $\mathcal{S}$ whose induced word $\sigma_\pi$ satisfies $\neg\varphi$, i.e., iff $\mathcal{S} \not\models \varphi$. $\square$

---

## 5. Nondeterministic `EXPSPACE` Algorithm and Complexity Analysis

Define a nondeterministic Turing machine $\mathcal{M}$ on input $(\varphi, k)$ (with $k$ given in binary of bit-length $b = \max(1, \lfloor \log_2 k \rfloor + 1)$, so $k \le 2^b - 1$):

1. Set `hit_k := false` (for exact height $k$; omit for height $\le k$).
2. Invoke a recursive DFS procedure `Visit(d)` (implemented with an explicit stack of depth at most $k + 1$) starting at $d = 0$:
   - Nondeterministically guess node label $o(u_d) \in 2^O$ (all $2^{|O|}$ choices).
   - If $d = k$, set `is_leaf := true` and `hit_k := true`; else nondeterministically guess `is_leaf ∈ {false, true}`.
   - Initialize $E_0, E_1$ (arrays of bits indexed by $w \in \{0, \dots, d\}$ and $q, q' \in Q$) to all `0`, and `can_acc` (array of $|Q|$ bits) to all `0`.
   - If `is_leaf = true`:
     - For each $e \in 2^I$ in lexicographic order, nondeterministically guess back-edge target depth $w \in \{0, \dots, d\}$ (all $d + 1$ choices), and update $E_0, E_1$ as in Step 2 of Section 4 (evaluating $\delta$ on the fly via Lemma 2(2)).
   - Else (`is_leaf = false`):
     - For each $e \in 2^I$ in lexicographic order:
       - Call `Visit(d + 1)`, receiving child summary $(R_0^{(c)}, R_1^{(c)}, S^{(c)})$ in a shared return buffer of size $(2d + 2)|Q|^2 + |Q|$ bits.
       - Merge $(R_0^{(c)}, R_1^{(c)}, S^{(c)})$ into `(E_0, E_1, can_acc)` as in Step 3 of Section 4, then overwrite the return buffer on the next child.
   - Compute `reach0, reach1` via Lemma 3 (using a shared temporary buffer of $4|Q|^2$ bits), then compute $(R_0, R_1, S)$ for $u_d$ as in Step 5 of Section 4 and place it in the return buffer.
3. After `Visit(0)` returns $S_{\mathrm{root}}$, **accept** iff `hit_k = true` and for all $q_0 \in Q_0$, $q_0 \notin S_{\mathrm{root}}$; otherwise **reject**.

**Parsimonious correctness:** Every DFS call strictly terminates: the recursion tree has depth at most $k$, every internal node loops over exactly $2^{|I|}$ children, and every node executes $O(2^{|I|} \cdot |Q|^2 \cdot (k+1) + |Q|^3 \cdot (k+1))$ deterministic bit-operations (evaluating $\delta$ on-the-fly in $O(|\varphi| + |\AP|)$ space). Thus $\mathcal{M}$ terminates on every input and every nondeterministic path (as required in `arxiv.tex:L146`). By Lemma 1, the nondeterministic guesses along a run of $\mathcal{M}$ stand in exact bijection with rooted $2^O$-labeled $2^I$-trees of height $\le k$ with leaf back-edges. By Lemma 4(2) (and the `hit_k` check), a run accepts iff the guessed structure has height exactly $k$ and satisfies $\varphi$. Therefore the number of accepting runs of $\mathcal{M}$ on $(\varphi, k)$ equals the exact number of $k$-tree-models of $\varphi$ up to isomorphism.

**Space bound (`EXPSPACE`):** Let $m = |\varphi| \ge 1$ and $n = m + b + |I| + |O|$ (with $|I|, |O|$ fixed constants in `arxiv.tex:L142`, or part of the input with $|I|, |O| \le n$). We have $|Q| \le (m + 1) \cdot 2^{m + 1}$.
- **Explicit DFS stack:** At depth $d \in \{0, \dots, k\}$, the stack frame stores: depth/counters ($b + |I|$ bits), $o(u_d)$ ($|O|$ bits), `is_leaf` ($1$ bit), `can_acc` ($|Q|$ bits), and $E_0, E_1$ ($2(d+1)|Q|^2$ bits). Summing over $d = 0, \dots, k$ uses:
  $$(k + 1)(b + |O| + 1 + |I| + |Q|) + |Q|^2 \sum_{d=0}^k 2(d + 1) = (k + 1)(b + |O| + 1 + |I| + |Q|) + (k + 1)(k + 2)|Q|^2 \text{ bits.}$$
- **Shared temporary buffers** (reused across all calls, not multiplied by $k$): return buffer $(2k + 2)|Q|^2 + |Q|$ bits, Floyd–Warshall buffers $4|Q|^2$ bits, and `hit_k`, loop indices, and on-the-fly $\delta$ evaluation $O(n)$ bits.

Since $k \le 2^b - 1$ and $|Q| \le (m + 1) 2^{m + 1}$, the total tape space is:
$$O\!\left(k^2 |Q|^2 + k(n + |Q|)\right) = O\!\left(2^{2b} \cdot (m + 1)^2 2^{2m + 2}\right) = 2^{O(n)} \text{ bits},$$
which lies in `EXPSPACE` (in fact `DSPACE(2^{O(n)})` for deterministic work, hence $\mathcal{M}$ is a terminating nondeterministic exponential-space Turing machine).

Hence the binary-bound $k$-tree-model counting problem belongs to $\sharpexpspaceprime$ (`#EXPSPACE`). Combined with the $\sharpexpspaceprime$-hardness established in Theorem `\ref{binaryHardnessTree}` (`arxiv.tex:L431`), it is **$\sharpexpspaceprime$-complete**. $\square$

---

## 6. Verification Summary

`verify.py` (pure stdlib, zero floats, `.venv/bin/python -B -W error -u targets/torfah-1408.5752-ltl-tree-count-expspace/verify.py`) independently verifies every component:
- **Suite 1:** Vardi–Wolper GBA $\to$ NBA construction (Lemma 2) vs direct lasso LTL evaluator on 18 formulas (covering $\top, \bot, p, \neg, \land, \lor, \to, \leftrightarrow, \next, \until, \mathcal{V}, \Diamond, \Box$ and $r = 0, 1, 2$) across all 228 lassos $(u, v)$ of length $|uv| \le 3$.
- **Suite 2:** Bottom-up DFS summary (Lemma 4) vs independent brute-force product-graph Tarjan SCC checker (and direct formula-specific checkers for `G o`, `F o`, `GF o`, `G(i -> X o)`) on ALL 130 trees for $|I|=1, |O|=1, k=1$ (both height $= 1$: 128 trees, and height $\le 1$: 130 trees), exact nondeterministic run counting (`dfs_exact_count`) matching brute force, unary trees ($|I|=0, |O|=1, k=0..3$), pure-input binary trees ($|I|=1, |O|=0, k=2$), and unused propositions ($|I|=2, |O|=2, k=0$).
- **Suite 3:** Targeted subtle cases — nested 3-segment Floyd–Warshall accepting middle cycle (Lemma 3), cross-branch root oscillation (`GF o ∧ GF ¬o`), intermediate-depth revisiting at depths 2 and 3, 100 randomized depth $\le 4$ binary-tree checks, and 45 randomized 4-ary ($|I|=2$) depth $\le 2$ checks.
- **Suite 4:** Exact integer verification of the triangular stack sum $\sum_{d=0}^k 2(d+1) = (k+1)(k+2)$ and total space $\le 2^{4n}$ for $m, b \in \{1, 2, 5, 10, 20\}$.
