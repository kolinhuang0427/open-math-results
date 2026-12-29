# Proof: Encapsulation Cannot Be Omitted from $\mathrm{ACP}^*_{0,1}$ (Settling the Conclusion Conjecture of Baeten–Luttik–Muller–van Tilburg 2010)

**Target:** `arXiv:1011.6429v1` (*Expressiveness of Process Algebras*, EXPRESS'10, EPTCS 41, pp. 1–17, `doi:10.4204/EPTCS.41.1`; journal version *MSCS* 26(6):933–968, 2016, `doi:10.1017/S0960129514000309`), Section `sec:conclusion` (`express_final.tex`, lines 1540–1547):
> *"An interesting question that remains is whether it is possible to omit constructions from $\mathrm{ACP}^*_{0,1}$ without losing expressiveness. We conjecture that $\partial_H(\_)$ cannot be omitted without losing expressiveness: encapsulating $c$ in the $\mathrm{ACP}^*_{0,1}$ expression $1 \cdot (a \cdot b)^* \cdot b \parallel c$, which is used in Section `sec:pa-acp` to show that $\mathrm{PA}^*_{0,1}$ is less expressive than $\mathrm{ACP}^*_{0,1}$, yields a transition system that we think cannot be expressed in $\mathrm{ACP}^*_{0,1}$ without encapsulation."*

**Main Theorem (Affirmative for the conjecture as literally written; negative for the cross-referenced $d$-expression).**
Let $\mathrm{ACP}^-$ denote $\mathrm{ACP}^*_{0,1}$ without encapsulation $\partial_H(\_)$, using the exact grammar and Plotkin SOS rules of Table `tab:ACPszoSOS` of `arXiv:1011.6429v1`:
$$p ::= 0 \mid 1 \mid a \mid p \cdot p \mid p + p \mid p^* \mid p \parallel p$$
(with left merge and communication merge omitted as in Section `sec:prelim`). Consider the setting of Section `sec:pa-acp`, where $a, b, c, d, e$ are distinct actions and $\gamma(b,c) = \gamma(c,b) = e$ is the sole defined pair of the communication function $\gamma$.

1. **(Conjecture proved as literally written.)** Let $w_b = \partial_{\{c\}}(1 \cdot (a \cdot b)^* \cdot b \parallel c)$. Then $w_b$ is **not** expressible modulo strong bisimilarity in $\mathrm{ACP}^-(\mathrm{Act}', \gamma')$ for **any** non-empty action set $\mathrm{Act}'$ containing $\{a, b, e\}$ and **any** associative, commutative partial communication function $\gamma' : \mathrm{Act}' \times \mathrm{Act}' \rightharpoonup \mathrm{Act}'$. Consequently,
   $$\mathrm{ACP}^-(\mathrm{Act}, \gamma) \prec \mathrm{ACP}^*_{0,1}(\mathrm{Act}, \gamma) \quad\text{and}\quad \bigcup_{\gamma'} \mathrm{ACP}^-(\mathrm{Act}', \gamma') \prec \bigcup_{\gamma'} \mathrm{ACP}^*_{0,1}(\mathrm{Act}', \gamma').$$
2. **(Disambiguation of the `sec:pa-acp` cross-reference.)** Section `sec:pa-acp` actually defines $p_0 = 1 \cdot (a \cdot b)^* \cdot d \parallel c$ (with $d$ rather than $b$ at the end). In contrast to $w_b$, encapsulating $c$ in $p_0$ yields a transition system that **is** strongly bisimilar to the plain $\mathrm{BPA}^*_{0,1}$ expression (using neither $\parallel$ nor $\partial_H$)
   $$E_d = (d \cdot 0 + a) \cdot (b \cdot (d \cdot 0 + a))^* \cdot e \cdot (a \cdot b)^* \cdot d.$$

Both parenthesizations $(1 \cdot (a \cdot b)^*) \cdot x$ and $1 \cdot ((a \cdot b)^* \cdot x)$ ($x \in \{b, d\}$) produce strongly bisimilar transition systems (and $E_d$ is independent of the association of sequential composition up to strong bisimilarity).

---

## 1. Exact Operational Semantics

We recall the SOS rules from Table `tab:ACPszoSOS` of `arXiv:1011.6429v1` (writing $0$ for deadlock, $1$ for successful termination, $p \cdot q$ for sequential composition, $p + q$ for alternative composition, $p^*$ for binary/unary Kleene star, $p \parallel q$ for parallel composition, and $\partial_H(p)$ for encapsulation):

- Termination $\downarrow$:
  - $1 \downarrow$ and $p^* \downarrow$ always;
  - $p + q \downarrow$ iff $p \downarrow$ or $q \downarrow$;
  - $p \cdot q \downarrow$ iff $p \downarrow$ and $q \downarrow$;
  - $p \parallel q \downarrow$ iff $p \downarrow$ and $q \downarrow$;
  - $\partial_H(p) \downarrow$ iff $p \downarrow$;
  - $0 \not\downarrow$ and $a \not\downarrow$.
- Transitions $\xrightarrow{z}$ ($z \in \mathrm{Act}$):
  - $a \xrightarrow{a} 1$;
  - `altcstepl`/`altcstepr`: $p \xrightarrow{z} p' \implies p+q \xrightarrow{z} p'$, and $q \xrightarrow{z} q' \implies p+q \xrightarrow{z} q'$;
  - `seqcstepl`: $p \xrightarrow{z} p' \implies p \cdot q \xrightarrow{z} p' \cdot q$;
  - `seqcstepr`: $p \downarrow \land q \xrightarrow{z} q' \implies p \cdot q \xrightarrow{z} q'$;
  - `starstep`: $p \xrightarrow{z} p' \implies p^* \xrightarrow{z} p' \cdot p^*$;
  - `merge1`: $p \xrightarrow{z} p' \implies p \parallel q \xrightarrow{z} p' \parallel q$;
  - `merge2`: $q \xrightarrow{z} q' \implies p \parallel q \xrightarrow{z} p \parallel q'$;
  - `comm`: $p \xrightarrow{z_1} p' \land q \xrightarrow{z_2} q' \land \gamma(z_1, z_2)\text{ defined} \implies p \parallel q \xrightarrow{\gamma(z_1, z_2)} p' \parallel q'$;
  - `encap`: $p \xrightarrow{z} p' \land z \notin H \implies \partial_H(p) \xrightarrow{z} \partial_H(p')$.

We write $\mathrm{ini}(p) = \{z \in \mathrm{Act} \mid \exists p',\, p \xrightarrow{z} p'\}$, $p \to^+ p'$ for non-empty transition sequences, $p \to^* p'$ for possibly empty transition sequences, $p \not\to$ when $\mathrm{ini}(p) = \emptyset$, and $\sim$ for strong bisimilarity. Note that if $q \downarrow$ and $q \not\to$, then:
- $u \cdot q \sim u$ for all $u$ (witnessed by $\{(u \cdot q, u) \mid u\} \cup \mathrm{id}$: `seqcstepr` cannot fire since $q \not\to$, `seqcstepl` matches $u$'s transitions, and $u \cdot q \downarrow \iff u \downarrow$ since $q \downarrow$);
- $u \parallel q \sim u$ and $q \parallel u \sim u$ for all $u$ (witnessed by $\{(u \parallel q, u) \mid u\} \cup \mathrm{id}$ and symmetrically: neither `merge2` nor `comm` can fire since $q \not\to$, `merge1` matches $u$'s transitions, and $u \parallel q \downarrow \iff u \downarrow$ since $q \downarrow$).
Conversely, if $r \sim 1$, then $r \downarrow$ and $r \not\to$; if $r \sim 0$, then $r \not\downarrow$ and $r \not\to$.

---

## 2. Structural Lemmas for $\mathrm{ACP}^-$ (Self-Contained)

Fix any non-empty action set $\mathrm{Act}'$ and any associative, commutative partial function $\gamma' : \mathrm{Act}' \times \mathrm{Act}' \rightharpoonup \mathrm{Act}'$. All terms below belong to $\mathrm{ACP}^-(\mathrm{Act}', \gamma')$.

**Lemma 1 (Regularity).** For every $p \in \mathrm{ACP}^-$, the set $\mathrm{Reach}(p) = \{p' \mid p \to^* p'\}$ is finite. Hence every strongly connected component (SCC) of $\mathrm{ACP}^-$ is finite.

*Proof.* By structural induction on $p$ using the SOS rules:
- $\mathrm{Reach}(0) = \{0\}$, $\mathrm{Reach}(1) = \{1\}$, $\mathrm{Reach}(a) = \{a, 1\}$.
- $\mathrm{Reach}(p_1 + p_2) \subseteq \{p_1 + p_2\} \cup \mathrm{Reach}(p_1) \cup \mathrm{Reach}(p_2)$.
- $\mathrm{Reach}(p_1 \cdot p_2) \subseteq \{p_1' \cdot p_2 \mid p_1' \in \mathrm{Reach}(p_1)\} \cup \mathrm{Reach}(p_2)$.
- $\mathrm{Reach}(p_1^*) \subseteq \{p_1^*\} \cup \{p_1' \cdot p_1^* \mid p_1' \in \mathrm{Reach}(p_1)\}$.
- $\mathrm{Reach}(p_1 \parallel p_2) \subseteq \{p_1' \parallel p_2' \mid p_1' \in \mathrm{Reach}(p_1),\, p_2' \in \mathrm{Reach}(p_2)\}$ (by Lemma 2 below, whose proof is independent of Lemma 1).
Each right-hand side is finite by the induction hypothesis. Any SCC $C$ satisfies $C \subseteq \mathrm{Reach}(p)$ for any $p \in C$, so $C$ is finite. $\square$

**Lemma 2 (Parallel steps).** If $p \parallel q \to^* r$, then there exist $p', q' \in \mathrm{ACP}^-$ such that $r = p' \parallel q'$, $p \to^* p'$, and $q \to^* q'$. Moreover, if $p \parallel q \to^+ r$, then at least one of $p \to^+ p'$ or $q \to^+ q'$ holds.

*Proof.* Immediate by induction on the length $k \ge 0$ of the transition sequence. For $k = 0$, $p' = p, q' = q$. For a single step from $p_1 \parallel q_1$, only `merge1`, `merge2`, and `comm` apply; each preserves the top-level $\parallel$ and advances at least one component by a single step (and the other by $0$ or $1$ steps). $\square$

**Definition (Operation counter, extending `def:counter-PA`).** Define $\#(p) \in \mathbb{N}$ recursively on $\mathrm{ACP}^-$:
- $\#(0) = \#(1) = 0$, $\#(a) = 1$;
- $\#(p \cdot q) = 0$ if $q$ is a star expression ($q = w^*$), and $\#(p \cdot q) = \#(q) + 1$ otherwise;
- $\#(p + q) = \max\{\#(p), \#(q)\} + 1$;
- $\#(p^*) = 1$;
- $\#(p \parallel q) = 0$.

**Lemma 3 (Monotonicity of $\#$, extending `lem:OC-monotonic-PA`).** If $p \to^+ p'$, then $\#(p) \ge \#(p')$. Moreover, if $\#(p) = \#(p')$, then either
1. $p = p_1 \cdot q$ and $p' = p_1' \cdot q$ for some $p_1, p_1', q$, or
2. $p = p_1 \parallel p_2$ and $p' = p_1' \parallel p_2'$ for some $p_1, p_2, p_1', p_2'$.

*Proof.* First consider a single step $p \xrightarrow{z} p'$, by induction on its derivation:
- $a \xrightarrow{a} 1$: $\#(a) = 1 > 0 = \#(1)$.
- $p_1 + p_2 \xrightarrow{z} p'$ from $p_i \xrightarrow{z} p'$: $\#(p_1 + p_2) = \max\{\#(p_1), \#(p_2)\} + 1 > \#(p_i) \ge \#(p')$ by IH.
- $p_1 \cdot q \xrightarrow{z} p_1' \cdot q$ (`seqcstepl`): $\#(p_1 \cdot q) = \#(p_1' \cdot q)$ (since the right factor $q$ is unchanged), giving form (1).
- $p_1 \cdot q \xrightarrow{z} q'$ (`seqcstepr`, from $p_1 \downarrow$ and $q \xrightarrow{z} q'$):
  - If $q$ is not a star expression, $\#(p_1 \cdot q) = \#(q) + 1 > \#(q) \ge \#(q')$ by IH.
  - If $q = w^*$ is a star expression, then the only rule deriving $w^* \xrightarrow{z} q'$ is `starstep`, so $q' = w' \cdot w^*$, and $\#(p_1 \cdot w^*) = 0 = \#(w' \cdot w^*)$, giving form (1) with right factor $q = w^*$.
- $w^* \xrightarrow{z} w' \cdot w^*$ (`starstep`): $\#(w^*) = 1 > 0 = \#(w' \cdot w^*)$.
- $p_1 \parallel p_2 \xrightarrow{z} p_1' \parallel p_2'$ (`merge1`, `merge2`, `comm`): $\# = 0 = 0$, giving form (2).

For a sequence $p = r_0 \to r_1 \to \dots \to r_k = p'$ ($k \ge 1$), the single-step case yields $\#(r_0) \ge \#(r_1) \ge \dots \ge \#(r_k)$. If $\#(p) = \#(p')$, equality holds at every step $r_{i-1} \to r_i$. By induction on $i$, all $r_i$ share the same form (1) with the *same* right factor $q$, or all $r_i$ have form (2). $\square$

**Lemma 4 (Syntactic structure of non-trivial SCCs in $\mathrm{ACP}^-$).** Let $C$ be a non-trivial SCC in $\mathrm{ACP}^-$ (i.e., either $|C| \ge 2$ or $C = \{p\}$ with $p \to^+ p$). Then one of the following holds:
1. $C = C' \cdot q$ for some set $C'$ and expression $q$ such that $C$ contains a terminating expression ($u \cdot q \downarrow$ for some $u \in C'$);
2. $C = C' \cdot q$ for some non-trivial SCC $C'$ in $\mathrm{ACP}^-$ and some expression $q \in \mathrm{ACP}^-$;
3. $C = C_1 \parallel C_2$ for some SCCs $C_1, C_2$ in $\mathrm{ACP}^-$, at least one of which is non-trivial.

*Proof.* Pick any $s \in C$. Since $C$ is non-trivial, $s \to^+ s$, so by Lemma 3 either $s = p_1 \cdot q$ or $s = p_1 \parallel p_2$.
- **If $s = p_1 \cdot q$:** For every $t \in C$, $s \to^* t \to^* s$ (and we may assume non-empty paths using $s \to^+ s$), so $\#(s) \ge \#(t) \ge \#(s)$, hence $\#(t) = \#(s)$. By Lemma 3, $t = p_t \cdot q$ for the same $q$. Setting $C' = \{p_t \mid p_t \cdot q \in C\}$ gives $C = C' \cdot q$.
  - If for all $p, p' \in C'$ we have $p \to^+ p'$, then $C'$ is contained in a unique non-trivial SCC $C''$ of $\mathrm{ACP}^-$. For every $p'' \in C''$ and any fixed $p \in C'$, $p \to^* p'' \to^* p$, so by repeated `seqcstepl`, $p \cdot q \to^* p'' \cdot q \to^* p \cdot q$; by maximality of $C$, $p'' \cdot q \in C$ and hence $p'' \in C'$. Thus $C' = C''$ is a non-trivial SCC, giving (2).
  - Otherwise, there exist $p, p' \in C'$ such that $p \not\to^+ p'$. Since $p \cdot q, p' \cdot q \in C$ and $C$ is non-trivial, there is a transition sequence $r_0 = p \cdot q \to r_1 \to \dots \to r_k = p' \cdot q$ with $k \ge 1$. Not every step can be derived by `seqcstepl` (otherwise $p \to^+ p'$). Let $j \in \{1, \dots, k\}$ be the first index such that $r_{j-1} \to r_j$ is derived by `seqcstepr`. Then $r_{j-1} = u \cdot q$ for some $u \in C'$ with $u \downarrow$, and $q \to r_j \to^* p' \cdot q$, so $q \to^+ p' \cdot q$. By Lemma 3, $\#(q) \ge \#(p' \cdot q)$. If $q$ were not a star expression, $\#(p' \cdot q) = \#(q) + 1 > \#(q)$, contradiction. Thus $q$ is a star expression, so $q \downarrow$, and by $u \downarrow$ we get $u \cdot q \downarrow$. Since $p \cdot q \to^* u \cdot q \to^* p' \cdot q$ and $p \cdot q, p' \cdot q \in C$, maximality of $C$ gives $u \cdot q \in C$, establishing (1).
- **If $s = p_1 \parallel p_2$:** Let $C_1$ and $C_2$ be the SCCs of $p_1$ and $p_2$, respectively. For every $t \in C$, $s \to^* t \to^* s$; by Lemma 2, $t = p_t \parallel q_t$ with $p_1 \to^* p_t \to^* p_1$ and $p_2 \to^* q_t \to^* p_2$, so $p_t \in C_1$ and $q_t \in C_2$, giving $C \subseteq C_1 \parallel C_2$. Conversely, for any $p' \in C_1$ and $q' \in C_2$, we have $p_1 \to^* p' \to^* p_1$ and $p_2 \to^* q' \to^* p_2$; interleaving solo transitions via `merge1` and `merge2` yields $p_1 \parallel p_2 \to^* p' \parallel q' \to^* p_1 \parallel p_2$, so $p' \parallel q' \in C$ by maximality of $C$. Hence $C = C_1 \parallel C_2$. Finally, since $p_1 \parallel p_2 \to^+ p_1 \parallel p_2$, Lemma 2 gives $p_1 \to^* p_1$ and $p_2 \to^* p_2$ with at least one non-empty sequence, so at least one of $C_1, C_2$ is non-trivial, establishing (3). $\square$

---

## 3. Proof of Part 1: $w_b$ Is Not Expressible in $\mathrm{ACP}^-$

Consider $w_b = \partial_{\{c\}}(p_{0,b} \parallel c)$ where $p_{0,b} = (1 \cdot (a \cdot b)^*) \cdot b$ and $\gamma(b,c) = \gamma(c,b) = e$ is the sole defined pair of $\gamma$, with $a, b, c, e$ distinct. Direct evaluation of the SOS rules yields the exact $6$-state deterministic transition system $\mathcal{A}$:

| State | Term | $\downarrow$? | Outgoing transitions |
| :--- | :--- | :---: | :--- |
| $s_0$ | $\partial_{\{c\}}((1 \cdot (a \cdot b)^*) \cdot b \parallel c)$ | no | $a \to s_1,\; b \to s_2,\; e \to s_3$ |
| $s_1$ | $\partial_{\{c\}}(((1 \cdot b) \cdot (a \cdot b)^*) \cdot b \parallel c)$ | no | $b \to s_0,\; e \to s_4$ |
| $s_2$ | $\partial_{\{c\}}(1 \parallel c)$ | no | (none) |
| $s_3$ | $\partial_{\{c\}}(1 \parallel 1)$ | **yes** | (none) |
| $s_4$ | $\partial_{\{c\}}((1 \cdot (a \cdot b)^*) \cdot b \parallel 1)$ | no | $a \to s_5,\; b \to s_3$ |
| $s_5$ | $\partial_{\{c\}}(((1 \cdot b) \cdot (a \cdot b)^*) \cdot b \parallel 1)$ | no | $b \to s_4$ |

(Verify: $1 \cdot (a \cdot b)^*$ terminates, so $p_{0,b}$ steps $b \to 1$ and $a \to ((1 \cdot b) \cdot (a \cdot b)^*) \cdot b$; the latter steps uniquely $b \to p_{0,b}$; in parallel with $c$, `comm` produces $e$ via $\gamma(b, c) = e$, while `encap` drops $c$-steps. Under the right-associated parsing $1 \cdot ((a \cdot b)^* \cdot b)$, the first $b$-return yields $(1 \cdot (a \cdot b)^*) \cdot b$, which is strongly bisimilar to $1 \cdot ((a \cdot b)^* \cdot b)$ and yields the exact same quotient $\mathcal{A}$.)

Notice the following elementary properties of $\mathcal{A}$:
- $s_0 \not\sim s_1$ (since $a \in \mathrm{ini}(s_0) \setminus \mathrm{ini}(s_1)$);
- $s_2 \sim 0$ and $s_3 \sim 1$;
- $s_0$ and $s_1$ both reach $s_3$ (terminating);
- None of $s_2, s_3, s_4, s_5$ can reach $s_0$ or $s_1$, and none is bisimilar to $s_0$ or $s_1$ (since $s_3 \downarrow$, $\mathrm{ini}(s_2) = \emptyset$, $\mathrm{ini}(s_4) = \{a, b\}$, $\mathrm{ini}(s_5) = \{b\}$, whereas $s_0, s_1 \not\downarrow$ with $\mathrm{ini}(s_0) = \{a, b, e\}$ and $\mathrm{ini}(s_1) = \{b, e\}$).

Now fix any action set $\mathrm{Act}' \supseteq \{a, b, e\}$ and any associative, commutative partial communication function $\gamma'$ on $\mathrm{Act}'$. Call an SCC $C$ of $\mathrm{ACP}^-(\mathrm{Act}', \gamma')$ an *$\mathcal{A}$-SCC* if $C$ is non-trivial, every $p \in C$ satisfies $p \sim s_0$ or $p \sim s_1$, and $C$ contains both at least one $p_0 \sim s_0$ and at least one $p_1 \sim s_1$. Write $C_0 = \{p \in C \mid p \sim s_0\}$ and $C_1 = \{p \in C \mid p \sim s_1\}$ (so $C = C_0 \cup C_1$, both non-empty).

**Lemma 5 (Extraction of an $\mathcal{A}$-SCC).** If there exists $p \in \mathrm{ACP}^-(\mathrm{Act}', \gamma')$ with $p \sim s_0$, then $\mathrm{ACP}^-(\mathrm{Act}', \gamma')$ contains an $\mathcal{A}$-SCC.

*Proof.* Let $R = \{t \in \mathrm{Reach}(p) \mid t \sim s_0 \text{ or } t \sim s_1\}$. Since $p \in R$ and $\mathrm{Reach}(p)$ is finite (Lemma 1), the set of SCCs intersecting $R$ is finite and non-empty. Choose an SCC $C$ intersecting $R$ that is maximal with respect to the reachability partial order on SCCs ($C_a \preceq C_b$ iff some $x \in C_a$ reaches some $y \in C_b$; antisymmetry follows from maximality of SCCs). Pick $t \in C \cap R$.
- If $t \sim s_0$: since $s_0 \xrightarrow{a} s_1 \xrightarrow{b} s_0$, bisimilarity yields $t \xrightarrow{a} t_1 \xrightarrow{b} t_2$ with $t_1 \sim s_1$ and $t_2 \sim s_0$. Thus $t_2 \in R$ and $C \preceq \mathrm{scc}(t_2)$, so by maximality $t_2 \in C$, and hence $t_1 \in C$ (since $t \to t_1 \to t_2$).
- If $t \sim s_1$: symmetrically $s_1 \xrightarrow{b} s_0 \xrightarrow{a} s_1$ yields $t_1, t_2 \in C$ with $t_1 \sim s_0$ and $t_2 \sim s_1$.

In either case, $C$ contains both some $t_0 \sim s_0$ and some $t_1 \sim s_1$; since $t_0 \not\sim t_1$, $|C| \ge 2$, so $C$ is non-trivial. Finally, for any $w \in C$, we have $t_0 \to^* w \to^* t_0$. By bisimilarity, there exist states $s, s' \in \mathcal{A}$ with $s_0 \to^* s \to^* s'$, $w \sim s$, and $s' \sim t_0 \sim s_0$. Since $s_0$ is the only state of $\mathcal{A}$ bisimilar to $s_0$, $s' = s_0$. Since none of $s_2, s_3, s_4, s_5$ can reach $s_0$, we must have $s \in \{s_0, s_1\}$, so $w \sim s_0$ or $w \sim s_1$. Hence $C$ is an $\mathcal{A}$-SCC. $\square$

**Lemma 6 (Non-existence of $\mathcal{A}$-SCCs).** $\mathrm{ACP}^-(\mathrm{Act}', \gamma')$ contains no $\mathcal{A}$-SCC.

*Proof.* Define the syntactic size $|p| \ge 1$ by $|0| = |1| = |a| = 1$, $|p^*| = 1 + |p|$, and $|p \circ q| = 1 + |p| + |q|$ for $\circ \in \{\cdot, +, \parallel\}$. For any finite non-empty set $C$, let $M(C) = \max\{|p| \mid p \in C\}$ (well-defined by Lemma 1). Suppose for contradiction that an $\mathcal{A}$-SCC exists, and choose one $C = C_0 \cup C_1$ minimizing $M(C)$. Apply Lemma 4 to $C$:

- **Case (1):** $C$ contains a terminating expression. This is impossible because every element of $C$ is bisimilar to $s_0$ or $s_1$, and $s_0 \not\downarrow, s_1 \not\downarrow$.

- **Case (2):** $C = C' \cdot q$ for a non-trivial SCC $C'$ and an expression $q$.
  First we show that **no $u \in C'$ terminates**. Suppose for contradiction that some $u \in C'$ satisfies $u \downarrow$. Since $u \cdot q \in C$, $u \cdot q \not\downarrow$, so $q \not\downarrow$. Therefore, **no** expression of the form $w \cdot q$ can terminate (since $w \cdot q \downarrow$ requires $q \downarrow$), and in particular no $w \cdot q$ can be bisimilar to $s_3$ (since $s_3 \downarrow$).
  Pick $u_0 \in C'$ with $u_0 \cdot q \in C_0$ ($u_0 \cdot q \sim s_0$). Since $s_0 \xrightarrow{e} s_3$, there exists $r$ with $u_0 \cdot q \xrightarrow{e} r$ and $r \sim s_3$. This step cannot come from `seqcstepl` (which would give $r = u_3 \cdot q \sim s_3$), so it must come from `seqcstepr`: hence $u_0 \downarrow$ and $q \xrightarrow{e} r$ for this $r \sim s_3$.
  Now pick $u_1 \in C'$ with $u_1 \cdot q \in C_1$ ($u_1 \cdot q \sim s_1$).
  - If $u_1 \downarrow$, then `seqcstepr` with $q \xrightarrow{e} r$ gives $u_1 \cdot q \xrightarrow{e} r \sim s_3$, contradicting $u_1 \cdot q \sim s_1$ (the unique $e$-successor of $s_1$ is $s_4$, and $s_4 \not\sim s_3$ since $s_4 \not\downarrow$).
  - If $u_1 \not\downarrow$, then since $s_1 \xrightarrow{e} s_4$, `seqcstepl` gives $u_1 \xrightarrow{e} u_4$ with $u_4 \cdot q \sim s_4$. If $u_4 \downarrow$, then `seqcstepr` with $q \xrightarrow{e} r$ gives $u_4 \cdot q \xrightarrow{e} r$, contradicting $e \notin \mathrm{ini}(s_4) = \{a, b\}$. If $u_4 \not\downarrow$, then since $s_4 \xrightarrow{b} s_3$, `seqcstepl` gives $u_4 \xrightarrow{b} u_3'$ with $u_3' \cdot q \sim s_3$, again impossible since $q \not\downarrow$.

  Thus no $u \in C'$ terminates. Picking $u_0 \in C'$ with $u_0 \cdot q \sim s_0$, since $u_0 \not\downarrow$, the step $u_0 \cdot q \xrightarrow{e} r \sim s_3$ must arise from `seqcstepl`: $u_0 \xrightarrow{e} u_3$ and $r = u_3 \cdot q \sim s_3$. Since $u_3 \cdot q \downarrow$, we obtain both $u_3 \downarrow$ and $q \downarrow$. Since $u_3 \downarrow$ and $u_3 \cdot q \not\to$ (as $s_3 \not\to$), rule `seqcstepr` implies $q \not\to$. Therefore $q \downarrow$ and $q \not\to$, so $u \cdot q \sim u$ for every $u \in C'$. It follows that $C'$ is an $\mathcal{A}$-SCC with
  $$M(C') = \max_{u \in C'} |u| < \max_{u \in C'} (|u| + |q| + 1) = M(C),$$
  contradicting the minimality of $M(C)$.

- **Case (3):** $C = C_1 \parallel C_2$ for SCCs $C_1, C_2$, at least one non-trivial.
  Pick $u_0 \in C_1$ and $v_0 \in C_2$ with $u_0 \parallel v_0 \in C_0$ ($u_0 \parallel v_0 \sim s_0$). Since $s_0 \xrightarrow{e} s_3 \sim 1$, there exists $r$ with $u_0 \parallel v_0 \xrightarrow{e} r$ and $r \sim 1$ (so $r \downarrow$ and $r \not\to$). Exactly one of `merge1`, `merge2`, `comm` derives this transition:
  - **Subcase `merge1`:** $u_0 \xrightarrow{e} u'$ and $r = u' \parallel v_0 \sim 1$. Since $u' \parallel v_0 \downarrow$, we have $v_0 \downarrow$; since $u' \parallel v_0 \not\to$, rule `merge2` implies $v_0 \not\to$. Because $v_0 \not\to$, its SCC must be the trivial singleton $C_2 = \{v_0\}$. Hence $C_1$ is non-trivial, and $u \parallel v_0 \sim u$ for every $u \in C_1$. Thus $C_1$ is an $\mathcal{A}$-SCC with $M(C_1) < M(C_1) + |v_0| + 1 = M(C)$, contradicting minimality.
  - **Subcase `merge2`:** Symmetric to `merge1`, yielding $C_1 = \{u_0\}$ with $u_0 \downarrow, u_0 \not\to$, so $C_2$ is an $\mathcal{A}$-SCC with $M(C_2) < M(C)$, contradicting minimality.
  - **Subcase `comm`:** $u_0 \xrightarrow{z_1} u'$, $v_0 \xrightarrow{z_2} v'$, $\gamma'(z_1, z_2) = e$, and $r = u' \parallel v' \sim 1$. Since $u' \parallel v' \downarrow$ and $u' \parallel v' \not\to$, rules `merge1` and `merge2` imply $u' \downarrow$, $u' \not\to$ (hence $u' \sim 1$), and $v' \downarrow, v' \not\to$. By `merge1`, $u_0 \parallel v_0 \xrightarrow{z_1} u' \parallel v_0$. Since $u_0 \parallel v_0 \sim s_0$, we must have $z_1 \in \mathrm{ini}(s_0) = \{a, b, e\}$, and $u' \parallel v_0$ must be bisimilar to the unique $z_1$-successor of $s_0$ in $\mathcal{A}$:
    - If $z_1 = e$: $u' \parallel v_0 \sim s_3 \not\to$. Yet $v_0 \xrightarrow{z_2} v'$ gives $u' \parallel v_0 \xrightarrow{z_2} u' \parallel v'$ by `merge2`, contradiction.
    - If $z_1 = b$: $u' \parallel v_0 \sim s_2 \not\to$. Yet $u' \parallel v_0 \xrightarrow{z_2} u' \parallel v'$ by `merge2`, contradiction.
    - If $z_1 = a$: $u' \parallel v_0 \sim s_1$. Since $u' \sim 1$, we have $v_0 \sim u' \parallel v_0 \sim s_1$. Because $s_1 \xrightarrow{e} s_4$, there exists $v''$ with $v_0 \xrightarrow{e} v''$. By `merge2`, $u_0 \parallel v_0 \xrightarrow{e} u_0 \parallel v''$. Since $s_0$'s unique $e$-successor is $s_3 \not\to$, we get $u_0 \parallel v'' \sim s_3 \not\to$. Yet $u_0 \xrightarrow{a} u'$ gives $u_0 \parallel v'' \xrightarrow{a} u' \parallel v''$ by `merge1`, contradiction.

All three cases yield a contradiction. $\square$

Combining Lemmas 5 and 6, no expression in $\mathrm{ACP}^-(\mathrm{Act}', \gamma')$ is strongly bisimilar to $w_b$, while $w_b \in \mathrm{ACP}^*_{0,1}(\{a, b, c, e\}, \gamma)$. Since $\mathrm{ACP}^-(\mathrm{Act}, \gamma) \subseteq \mathrm{ACP}^*_{0,1}(\mathrm{Act}, \gamma)$ trivially, the separation is strict both for fixed $(\{a, b, c, e\}, \gamma)$ and over the union across all $(\mathrm{Act}', \gamma')$. $\blacksquare$

*(Remark: `verify.py` verifies `OC` monotonicity, `parc` steps, and the absence of any bisimilar term to $s_0$ across all $\mathrm{ACP}^-$ expressions of size $\le 5$ over $\{a, b, e\}$ for 6 associative, commutative $\gamma'$ tables including non-handshaking ones.)*

---

## 4. Proof of Part 2: Disproving the $d$-Expression Variant

In Section `sec:pa-acp` (`fig:PAszoprecACPszoexample`), the paper actually uses $p_0 = 1 \cdot (a \cdot b)^* \cdot d \parallel c$ with $\gamma(b,c) = \gamma(c,b) = e$ as its sole defined communication pair. Encapsulating $\{c\}$ deletes the $c$-transitions from $p_0$, giving the $6$-state transition system:
- $p_0$ ($\not\downarrow$): $a \to p_1,\; d \to p_4$;
- $p_1$ ($\not\downarrow$): $b \to p_0,\; e \to p_2$;
- $p_2$ ($\not\downarrow$): $a \to p_3,\; d \to p_5$;
- $p_3$ ($\not\downarrow$): $b \to p_2$;
- $p_4$ ($\not\downarrow$): deadlocked;
- $p_5$ ($\downarrow$): deadlocked.

Consider the $\mathrm{BPA}^*_{0,1}$ expression (no $\parallel$, no $\partial_H$):
$$E_d = ((D \cdot S) \cdot e) \cdot R, \qquad D = d \cdot 0 + a, \qquad S = (b \cdot D)^*, \qquad R = (a \cdot b)^* \cdot d.$$
Evaluating the SOS rules gives the exact $8$ reachable states of $E_d$:
- $q_0 = ((D \cdot S) \cdot e) \cdot R$ ($\not\downarrow$): $d \to q_4$, $a \to q_1$;
- $q_0' = (((1 \cdot D) \cdot S) \cdot e) \cdot R$ ($\not\downarrow$): $d \to q_4$, $a \to q_1$;
- $q_1 = ((1 \cdot S) \cdot e) \cdot R$ ($\not\downarrow$): $b \to q_0'$, $e \to q_2$;
- $q_2 = 1 \cdot R$ ($\not\downarrow$): $a \to q_3$, $d \to q_5$;
- $q_2' = (1 \cdot (a \cdot b)^*) \cdot d$ ($\not\downarrow$): $a \to q_3$, $d \to q_5$;
- $q_3 = ((1 \cdot b) \cdot (a \cdot b)^*) \cdot d$ ($\not\downarrow$): $b \to q_2'$;
- $q_4 = (((1 \cdot 0) \cdot S) \cdot e) \cdot R$ ($\not\downarrow$): no transitions;
- $q_5 = 1$ ($\downarrow$): no transitions.

(Here $1 \cdot R$ unfolds to $a \to ((1 \cdot b) \cdot (a \cdot b)^*) \cdot d$ and $d \to 1$ identically to $q_2'$.) The relation
$$\mathcal{B} = \{(p_0, q_0), (p_0, q_0'), (p_1, q_1), (p_2, q_2), (p_2, q_2'), (p_3, q_3), (p_4, q_4), (p_5, q_5)\}$$
is a strong bisimulation connecting $\partial_{\{c\}}(p_0)$ and $E_d$. (Note: $q_0, q_0'$ have identical transitions and termination, and $q_2, q_2'$ have identical transitions and termination; every edge matches verbatim.) Hence $\partial_{\{c\}}(1 \cdot (a \cdot b)^* \cdot d \parallel c)$ is expressible even in $\mathrm{BPA}^*_{0,1}$, strictly weaker than $\mathrm{ACP}^-$. $\blacksquare$

---

## 5. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/baeten-1011.6429-encap-omission/verify.py
```
This pure-stdlib, zero-float, zero-div/mod/pow/shift/bitop, AST-self-audited script checks:
1. Exact isomorphism of $w_b$ (left-associated) to $\mathcal{A}$, strong bisimilarity of $w_b$ (right-associated) to $\mathcal{A}$, and all reachability/non-bisimilarity invariants of $\mathcal{A}$ used in Section 3.
2. Exact isomorphism of unencapsulated $p_0 = (1 \cdot (a \cdot b)^*) \cdot d \parallel c$ to Figure 2 of `arXiv:1011.6429v1`, membership of $E_d$ in $\mathrm{BPA}^*_{0,1}$, and exact strong bisimilarity $\partial_{\{c\}}(p_0) \sim E_d$ (for both associations of $1 \cdot (a \cdot b)^* \cdot d$).
3. Exhaustive checking of Lemma 2, Lemma 3, and non-bisimilarity to $s_0$ over all small $\mathrm{ACP}^-$ expressions (size $\le 5$, alphabet $\{a, b, e\}$, 6 associative and commutative $\gamma'$ tables including non-handshaking ones), plus unit-law bisimulation checks.
