# Proof: Exact $\mathsf{\Pi_2^p}$-Completeness of `GCWA` and `CCWA` Formula Inference (`phcom [O6]`)

## 1. Definitions

Let $V$ be a finite set of propositional variables ($n := |V|$). We identify a truth assignment (interpretation) with the subset $M \subseteq V$ of variables assigned $\mathrm{true}$, and write $M \models \alpha$ for standard propositional satisfaction. A **positive disjunctive database** is a finite conjunction of rules $a_1 \lor \dots \lor a_p \leftarrow b_1 \land \dots \land b_k$ ($p \ge 1, k \ge 0$, $a_i, b_j \in V$). All membership results below hold for **arbitrary** finite propositional formulas $D$ and $\phi$ (over standard connectives $\{\land, \lor, \neg, \to, \leftrightarrow\}$ and constants $\{\top, \bot\}$), with $V := \mathrm{Var}(D) \cup \mathrm{Var}(\phi)$ (allowing $V = \emptyset$).

Let $(P, Q, Z)$ be any partition of $V$ into *minimized* ($P$), *fixed* ($Q$), and *varying* ($Z$) variables. (By standard convention, any variable in $\mathrm{Var}(\phi) \setminus \mathrm{Var}(D)$ is placed in $P$.) Define the strict circumscription preorder $<_{P, Z}$ on $2^V$ by:
$$N <_{P, Z} M \;\iff\; (N \cap Q = M \cap Q) \;\land\; (N \cap P \subsetneq M \cap P).$$
Let $\mathrm{MM}_{P, Z}(D) := \{M \subseteq V : M \models D \text{ and no } N \subseteq V \text{ satisfies } N \models D \land N <_{P, Z} M\}$ be the set of $<_{P, Z}$-minimal models of $D$.

Recall the standard syntactic definitions (Minker 1982; Yahya–Henschen 1985; Gelfond–Przymusinska 1986; Gelfond–Przymusinska–Przymusinski 1989; Eiter–Gottlob 1993):
- Let $\mathcal{C}(P^+ \cup Q^\pm)$ be the set of all finite disjunctions of positive literals from $P$ and (positive or negative) literals from $Q$ (including the empty clause $\bot$).
- An atom $a \in P$ is **$\mathrm{CCWA}$-free for negation** with respect to $(D; P, Q, Z)$ if for every clause $\gamma \in \mathcal{C}(P^+ \cup Q^\pm)$,
  $$D \models a \lor \gamma \;\implies\; D \models \gamma.$$
  Write $F_{\mathrm{CCWA}}(D; P, Q, Z) \subseteq P$ for the set of all such atoms, and define the closure
  $$\mathrm{CCWA}(D; P, Q, Z) \;:=\; D \cup \{\neg a : a \in F_{\mathrm{CCWA}}(D; P, Q, Z)\}.$$
- **Special case $\mathrm{GCWA}$:** Setting $P = V$, $Q = Z = \emptyset$ yields $F_{\mathrm{GCWA}}(D) := F_{\mathrm{CCWA}}(D; V, \emptyset, \emptyset)$ (clauses $\gamma$ range over all positive clauses over $V$) and $\mathrm{GCWA}(D) := D \cup \{\neg a : a \in F_{\mathrm{GCWA}}(D)\}$.
- **Remark on fixed literals in $\mathrm{CCWA}$:** If a literal $\ell$ over $Q$ satisfied $(D \models \ell \lor \gamma \implies D \models \gamma)$ for all $\gamma \in \mathcal{C}(P^+ \cup Q^\pm)$, then taking $\gamma := \overline{\ell} \in \mathcal{C}(P^+ \cup Q^\pm)$ gives $D \models \ell \lor \overline{\ell}$, hence $D \models \overline{\ell}$ already; thus closing literals of $Q$ adds no new consequences. Similarly, negative literals $\neg p$ ($p \in P$) are excluded from negation-freeness in `CCWA` since $P$ is minimized (preferred false).
- **Extended variants:** $\mathrm{EGCWA}(D)$ (resp. $\mathrm{ECWA}(D; P, Q, Z)$) adds $\neg \alpha$ for every positive conjunction $\alpha$ over $V$ (resp. every formula $\alpha$ with $\mathrm{Var}(\alpha) \cap Z = \emptyset$) satisfying $(D \models \alpha \lor \gamma \implies D \models \gamma)$ for all $\gamma \in \mathcal{C}(V^+)$ (resp. $\mathcal{C}(P^+ \cup Q^\pm)$). Equivalently, its models are precisely $\mathrm{MM}_{V, \emptyset}(D)$ (resp. $\mathrm{MM}_{P, Z}(D)$).

---

## 2. Characterization Lemma (All Propositional Theories $D$)

**Lemma 1.** *For every finite propositional formula $D$, every partition $V = P \sqcup Q \sqcup Z$, and every atom $a \in P$:*
$$a \in F_{\mathrm{CCWA}}(D; P, Q, Z) \;\iff\; \forall\, M \in \mathrm{MM}_{P, Z}(D),\; a \notin M.$$

*Proof.*
- **($\Leftarrow$):** Suppose $a \notin M$ for every $M \in \mathrm{MM}_{P, Z}(D)$, and let $\gamma \in \mathcal{C}(P^+ \cup Q^\pm)$ satisfy $D \models a \lor \gamma$. Consider any model $M \models D$. Because $V$ is finite, there exists a $<_{P, Z}$-minimal model $M_0 \in \mathrm{MM}_{P, Z}(D)$ with $M_0 \cap Q = M \cap Q$ and $M_0 \cap P \subseteq M \cap P$. Since $M_0 \models D$ and $a \notin M_0$, from $D \models a \lor \gamma$ we get $M_0 \models \gamma$. Every literal of $\gamma$ is either a positive atom in $P$ (which remains true in $M$ since $M_0 \cap P \subseteq M \cap P$) or a literal over $Q$ (which has the same truth value in $M$ since $M_0 \cap Q = M \cap Q$). Therefore $M \models \gamma$. As $M \models D$ was arbitrary, $D \models \gamma$. Hence $a \in F_{\mathrm{CCWA}}(D; P, Q, Z)$.
- **($\Rightarrow$):** We prove the contrapositive. Suppose there exists $M_0 \in \mathrm{MM}_{P, Z}(D)$ with $a \in M_0$. Define the clause
  $$\gamma_0 \;:=\; \bigvee_{p \in P \setminus M_0} p \;\lor\; \bigvee_{q \in Q \cap M_0} \neg q \;\lor\; \bigvee_{q \in Q \setminus M_0} q \;\in\; \mathcal{C}(P^+ \cup Q^\pm).$$
  (If $P \setminus M_0 = \emptyset$ and $Q = \emptyset$, $\gamma_0$ is the empty clause $\bot$.) Clearly $M_0 \not\models \gamma_0$, so $D \not\models \gamma_0$. On the other hand, let $N \models D$ be any model with $N \not\models \gamma_0$. Then $N \cap Q = M_0 \cap Q$ and $N \cap P \subseteq M_0 \cap P$. If $a \notin N$, then (since $a \in M_0 \cap P$) we would have $N \cap P \subsetneq M_0 \cap P$, i.e. $N <_{P, Z} M_0$, contradicting $M_0 \in \mathrm{MM}_{P, Z}(D)$. Therefore $a \in N$, so $N \models a \lor \gamma_0$. Thus $D \models a \lor \gamma_0$ while $D \not\models \gamma_0$, so $a \notin F_{\mathrm{CCWA}}(D; P, Q, Z)$. $\square$

*(Notice that Lemma 1 holds even if $D$ is unsatisfiable: then $\mathrm{MM}_{P, Z}(D) = \emptyset$, the right-hand side holds vacuously, and indeed $D \models \gamma$ for every $\gamma$, so $F_{\mathrm{CCWA}} = P$. It also holds automatically for any variable $a \in (\mathrm{Var}(\phi) \setminus \mathrm{Var}(D)) \subseteq P$: removing $a$ from any model of $D$ preserves satisfaction of $D$, so no minimal model contains $a$.)*

---

## 3. Membership in $\mathsf{\Pi_2^p}$ (Collapsing $\mathsf{P}^{\Pi_2^p}[O(\log n)]$)

**Theorem 1 (Membership).** *For arbitrary finite propositional formulas $D$ and $\phi$ and any partition $V = P \sqcup Q \sqcup Z$ of $V := \mathrm{Var}(D) \cup \mathrm{Var}(\phi)$, the problem of deciding $\mathrm{CCWA}(D; P, Q, Z) \models \phi$ belongs to $\mathsf{\Pi_2^p}$. Consequently, $\mathrm{GCWA}(D) \models \phi$ belongs to $\mathsf{\Pi_2^p}$ (setting $P = V, Q = Z = \emptyset$).*

*Proof.* We show that the complementary problem $\mathrm{CCWA}(D; P, Q, Z) \not\models \phi$ belongs to $\mathsf{\Sigma_2^p}$.

By definition of the closure $\mathrm{CCWA}(D; P, Q, Z) = D \cup \{\neg a : a \in F_{\mathrm{CCWA}}(D; P, Q, Z)\}$ and Lemma 1,
$$\begin{aligned}
\mathrm{CCWA}(D; P, Q, Z) \not\models \phi
&\iff \exists\, M \subseteq V:\;\; M \models D \;\land\; M \not\models \phi \;\land\; \bigl(\forall\, a \in M \cap P,\; a \notin F_{\mathrm{CCWA}}(D; P, Q, Z)\bigr) \\
&\iff \exists\, M \subseteq V:\;\; M \models D \;\land\; M \not\models \phi \;\land\; \bigl(\forall\, a \in M \cap P,\; \exists\, M_a \in \mathrm{MM}_{P, Z}(D),\; a \in M_a\bigr).
\end{aligned}$$
By Skolemizing the inner existential quantifier over the finite index set $P$ (note $|P| \le n$), and pulling the bounded conjunction over $a \in P$ inside the deterministic predicate, this is equivalent to the single $\exists\forall$ statement:
$$\exists\, M \subseteq V,\; \exists\, (M_a)_{a \in P} \in (2^V)^P:\;\; \forall\, N \subseteq V:\;\; \Theta\bigl(M, (M_a)_{a \in P}, N\bigr),$$
where $\Theta\bigl(M, (M_a)_{a \in P}, N\bigr)$ is the formula
$$\bigl(M \models D \;\land\; M \not\models \phi\bigr) \;\land\; \bigwedge_{a \in P} \Bigl(a \in M \;\implies\; \bigl(M_a \models D \;\land\; a \in M_a \;\land\; \neg(N \models D \;\land\; N <_{P, Z} M_a)\bigr)\Bigr).$$

Because $2^V$ is nonempty even when $V = \emptyset$ ($\emptyset \in 2^\emptyset$), the universal quantifier $\forall N \subseteq V$ is never vacuous, and the equivalence holds unconditionally for **every** instance (including $P = \emptyset$, $V = \emptyset$, $M \cap P = \emptyset$, and unsatisfiable $D$):
- If $P = \emptyset$, the empty conjunction is $\top$, reducing to $\exists M \subseteq V : M \models D \land M \not\models \phi$.
- If $V = \emptyset$, $M = N = \emptyset$ and the formula evaluates directly to $(\emptyset \models D \land \emptyset \not\models \phi)$.
- If $M \cap P = \emptyset$ with $P \ne \emptyset$, every conjunct is vacuously $\top$ regardless of the guessed sets $M_a$.
- If $D$ is unsatisfiable, $M \models D$ fails for every $M \subseteq V$, matching $\mathrm{CCWA}(D; P, Q, Z) \models \phi$ vacuously.

**Complexity check:**
- The existential witness $\bigl(M, (M_a)_{a \in P}\bigr)$ has total bit-length $n + |P|\cdot n \le n(n + 1) = O(n^2)$ (polynomial in the input size).
- The universal quantifier $N \subseteq V$ is encoded as an $n$-bit vector (bit-length $n$, valid for all $n \ge 0$).
- Evaluating $\Theta\bigl(M, (M_a)_{a \in P}, N\bigr)$ requires evaluating $D$ at $M, N$ and each $M_a$ ($a \in M \cap P$), evaluating $\phi$ at $M$, and performing subset/equality checks on $V$ — deterministic time $O\bigl((|P| + 1)(|D| + n) + |\phi|\bigr)$, polynomial in the input size.

Therefore $\mathrm{CCWA}(D; P, Q, Z) \not\models \phi$ belongs to $\mathsf{\Sigma_2^p}$, so $\mathrm{CCWA}(D; P, Q, Z) \models \phi$ belongs to $\mathsf{\Pi_2^p}$. $\square$

*(Extended variants: For `EGCWA` and `ECWA`, since the models of $\mathrm{ECWA}(D; P, Q, Z)$ are precisely $\mathrm{MM}_{P, Z}(D)$, we have $\mathrm{ECWA}(D; P, Q, Z) \not\models \phi \iff \exists M \subseteq V\; \forall N \subseteq V : M \models D \land M \not\models \phi \land \neg(N \models D \land N <_{P, Z} M)$, which is directly in $\mathsf{\Sigma_2^p}$; hence both lie in $\mathsf{\Pi_2^p}$ as well.)*

---

## 4. Self-Contained $\mathsf{\Pi_2^p}$-Hardness (Positive Disjunctive Databases, Single Literal $\phi$)

**Theorem 2 (Hardness, matching Eiter–Gottlob 1993).** *Deciding $\mathrm{GCWA}(D) \models \phi$ is $\mathsf{\Pi_2^p}$-hard even when $D$ is a negation-free, integrity-clause-free positive disjunctive database ($n \ge 1, k = m$) and $\phi$ is a single negative literal $\neg w$. The same holds for $\mathrm{CCWA}(D; V, \emptyset, \emptyset)$, $\mathrm{EGCWA}(D)$, and $\mathrm{ECWA}(D; V, \emptyset, \emptyset)$.*

*Proof.* Reduce from `∀∃-3-SAT` (`phcom [L1]`): given a 3-CNF $\psi(x, y) = \bigwedge_{\ell=1}^r C_\ell$ over disjoint variable sets $x = (x_1, \dots, x_m)$ and $y = (y_1, \dots, y_n)$: if $r = 0$, emit the explicit positive disjunctive database `YES` instance $D = \{w \leftarrow u\}$ over $V = \{u, w\}$ with $\phi = \neg w$ (whose unique minimal model is $\emptyset$, so $w \in F_{\mathrm{GCWA}}(D)$ and $\mathrm{GCWA}(D) \models \neg w$). Otherwise ($r \ge 1$), let
$$V \;:=\; \{x_i, \bar{x}_i : i \in [m]\} \cup \{y_j, \bar{y}_j : j \in [n]\} \cup \{w\},$$
and define the positive disjunctive database $D$ with the following rules:
1. $x_i \lor \bar{x}_i$ for each $i \in [m]$, and $y_j \lor \bar{y}_j$ for each $j \in [n]$;
2. for each clause $C_\ell = (\lambda_{\ell, 1} \lor \lambda_{\ell, 2} \lor \lambda_{\ell, 3})$, let $\overline{\lambda}_{\ell, s} \in V$ be the positive atom representing the negation of literal $\lambda_{\ell, s}$ (mapping $x_i \mapsto \bar{x}_i$, $\neg x_i \mapsto x_i$, $y_j \mapsto \bar{y}_j$, $\neg y_j \mapsto y_j$), and add the positive rule $w \leftarrow \overline{\lambda}_{\ell, 1} \land \overline{\lambda}_{\ell, 2} \land \overline{\lambda}_{\ell, 3}$;
3. $y_j \leftarrow w$ and $\bar{y}_j \leftarrow w$ for each $j \in [n]$.

Set $\phi := \neg w$. Note $D$ is constructed in linear time and is satisfiable (e.g., $V \models D$).

**Claim.** *$\mathrm{MM}_{V, \emptyset}(D)$ contains a model containing $w$ if and only if $\exists x \in \{0, 1\}^m\; \forall y \in \{0, 1\}^n,\; \psi(x, y) = 0$.*

*Proof of Claim.* Observe first that for any truth assignment $\alpha \in \{0, 1\}^m$ to $x$, writing $S_\alpha := \{x_i : \alpha_i = 1\} \cup \{\bar{x}_i : \alpha_i = 0\}$:
- Every model $M \models D$ contains $S_\alpha$ for at least one $\alpha \in \{0, 1\}^m$ (by rules (1)).
- If there exists $\beta \in \{0, 1\}^n$ with $\psi(\alpha, \beta) = 1$, then $M_{\alpha, \beta} := S_\alpha \cup \{y_j : \beta_j = 1\} \cup \{\bar{y}_j : \beta_j = 0\}$ satisfies rules (1)–(3) (no rule (2) fires since every clause has a true literal, and rules (3) hold vacuously since $w \notin M_{\alpha, \beta}$), and $w \notin M_{\alpha, \beta}$. Moreover, no model $M \supseteq S_\alpha$ with $w \in M$ can be minimal, because rules (3) force $\{y_j, \bar{y}_j : j \in [n]\} \cup \{w\} \subseteq M$, giving $M_{\alpha, \beta} \subsetneq M$ (strict even when $n = 0$, since $w \in M \setminus M_{\alpha, \beta}$).
- If $\psi(\alpha, \beta) = 0$ for every $\beta \in \{0, 1\}^n$, set $M_\alpha := S_\alpha \cup \{y_j, \bar{y}_j : j \in [n]\} \cup \{w\}$. Clearly $M_\alpha \models D$ and $w \in M_\alpha$. We verify $M_\alpha \in \mathrm{MM}_{V, \emptyset}(D)$: let $N \subsetneq M_\alpha$ be any proper subset. If $N$ omits any element of $S_\alpha$, then $N$ violates rule (1) (since $S_\alpha$ contains only one of $\{x_i, \bar{x}_i\}$). Otherwise $S_\alpha \subseteq N$. If $w \in N$, then rules (3) force all $y_j, \bar{y}_j \in N$, so $N = M_\alpha$, contradiction. If $w \notin N$, then by rules (1) there exists $\beta \in \{0, 1\}^n$ such that $T_\beta := \{y_j : \beta_j = 1\} \cup \{\bar{y}_j : \beta_j = 0\} \subseteq N$; since $\psi(\alpha, \beta) = 0$, some clause $C_\ell$ is falsified by $(\alpha, \beta)$, so $\{\overline{\lambda}_{\ell, 1}, \overline{\lambda}_{\ell, 2}, \overline{\lambda}_{\ell, 3}\} \subseteq S_\alpha \cup T_\beta \subseteq N$, violating rule (2) because $w \notin N$. Thus $M_\alpha \in \mathrm{MM}_{V, \emptyset}(D)$.

Hence there exists $M \in \mathrm{MM}_{V, \emptyset}(D)$ with $w \in M$ iff $\exists \alpha \in \{0, 1\}^m\; \forall \beta \in \{0, 1\}^n,\; \psi(\alpha, \beta) = 0$. $\square$

Finally, check $\mathrm{GCWA}(D) \models \neg w \iff w \in F_{\mathrm{GCWA}}(D)$:
- If $w \in F_{\mathrm{GCWA}}(D)$, then $\neg w \in \mathrm{GCWA}(D)$, so $\mathrm{GCWA}(D) \models \neg w$.
- If $w \notin F_{\mathrm{GCWA}}(D)$, then by Lemma 1 there exists $M_0 \in \mathrm{MM}_{V, \emptyset}(D)$ with $w \in M_0$. Every $a \in M_0$ satisfies $a \notin F_{\mathrm{GCWA}}(D)$ (witnessed by $M_0$ itself!), so $M_0 \cap F_{\mathrm{GCWA}}(D) = \emptyset$. Thus $M_0 \models \mathrm{GCWA}(D)$ while $M_0 \not\models \neg w$, so $\mathrm{GCWA}(D) \not\models \neg w$.

(The exact same equivalence holds for $\mathrm{EGCWA}(D) \models \neg w$, since $\mathrm{Mod}(\mathrm{EGCWA}(D)) = \mathrm{MM}_{V, \emptyset}(D)$.) Combined with Theorem 1, `GCWA`, `CCWA`, `EGCWA`, and `ECWA` formula inference are all **$\mathsf{\Pi_2^p}$-complete**. $\square$

---

## 5. Related Consequences, Scope Note & References

- **Simultaneously closed gaps:** Because $\phi = \neg w$ is a literal, Theorems 1–2 also close the open $\mathsf{P}^{\Pi_2^p}[O(\log n)]$ upper bound for `CCWA` **literal** inference in `phcom [D3]` (pp. 22–23), establishing exact $\mathsf{\Pi_2^p}$-completeness. The same Skolemization observation also collapses the analogous $\mathsf{P}^{\mathrm{NP}}[O(\log n)]$ tractable-KB bounds of Cadoli–Lenzerini (1994) and Coste-Marquis–Marquis (1999, 2001) to $\mathsf{coNP}$-complete.
- **Scope caveat:** In Eiter & Gottlob (*PODS 1993*, `[20]`), `GCWA` and `CCWA` interpret disjunctive database rules $a_1 \lor \dots \lor a_n \leftarrow b_1 \land \dots \land b_k \land \bar{b}_{k+1} \land \dots \land \bar{b}_m$ (including integrity clauses $n = 0$ and classical negated body atoms $\bar{b}_{k+1}$, printed with overbars in `phcom.pdf` p. 29) as classical propositional clauses $a_1 \lor \dots \lor a_n \lor \neg b_1 \lor \dots \lor \neg b_k \lor b_{k+1} \lor \dots \lor b_m$ — all covered in full generality by Theorem 1 — while Theorem 2 already proves $\mathsf{\Pi_2^p}$-hardness in the negation-free, integrity-clause-free fragment ($n \ge 1, k = m$). For *non-monotonic* default negation (`not b_{k+1}`) in rule bodies (stable/answer-set, perfect, and iterated-CWA semantics), $\mathsf{\Pi_2^p}$-completeness was separately established by Eiter–Gottlob (1995, *Ann. Math. Artif. Intell.* 15:289–323).

**References:**
1. T. Eiter and G. Gottlob, *"Complexity aspects of various semantics for disjunctive databases,"* *Proc. 12th ACM PODS*, pp. 158–167, 1993 (`DOI:10.1145/153850.153864`).
2. M. Gelfond and H. Przymusinska, *"Negation as failure: Careful closure procedure,"* *Artificial Intelligence* 30(3):273–287, 1986.
3. M. Gelfond, H. Przymusinska, and T. Przymusinski, *"On the relationship between circumscription and negation as failure,"* *Artificial Intelligence* 38(1):75–94, 1989.
4. J. Minker, *"On indefinite databases and the closed world assumption,"* *CADE-6*, LNCS 138, pp. 292–308, 1982.
5. A. Yahya and L. J. Henschen, *"Deduction in non-Horn databases,"* *J. Automated Reasoning* 1(2):141–160, 1985.
6. S. Coste-Marquis and P. Marquis, *"On the complexity of literal and formula inference under closed-world assumptions,"* *IJCAI 1999* / *J. Logic Comput.* 11(4):579–607, 2001 (`DOI:10.1093/logcom/11.4.579`).
7. M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: Part II,"* *ACM SIGACT News* 33(4):22–36, 2002 (Part I in 33(3):32–49, 2002; updated Oct 5, 2008), Problem `[O6]` (pp. 29–30) and `[D3]` (pp. 22–23).
