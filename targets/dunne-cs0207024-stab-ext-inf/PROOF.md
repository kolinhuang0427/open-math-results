# Proof: `STAB-EXT-INF` Is NP-Complete for $S = \emptyset$

We prove the conjecture of Paul E. Dunne (*On Concise Encodings of Preferred Extensions*, `arXiv:cs/0207024v1`, NMR 2002, `nmr2002_paper.tex`, lines 565–566):

> **Theorem.** The decision problem `STAB-EXT-INF` restricted to instances $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$ (with finite, loopless argument systems $\mathcal{H} = \langle \mathcal{X}, \mathcal{A} \rangle$ per Definition 1, lines 120–162) is **NP-complete** (under polynomial-time many-one reductions).

## 1. Conventions and Edge Notes

1. **Attack direction.** Definition 1 (`nmr2002_paper.tex`, line 127) defines a pair $\langle x, y \rangle \in \mathcal{A}$ as "$x$ is attacked by $y$" or "$y$ attacks $x$." (Lines 135 and 484–494 in Dunne's paper reverse this pair order relative to line 127, as confirmed by lines 506–509.) Throughout this proof we state every edge verbally as "$y$ attacks $x$," and formally set
   $$\mathcal{A} = \{\langle x, y \rangle \in \mathcal{X} \times \mathcal{X} : y \text{ attacks } x\},$$
   strictly matching Definition 1 (line 127). Every attack connects two *distinct* arguments ($x \neq y$), so $\mathcal{H}$ is loopless (line 126).
2. **Notation for extensions.** $\mathcal{P}\mathcal{E}(\mathcal{H})$ is the set of preferred ($\subseteq$-maximal admissible) extensions of $\mathcal{H}$, and $\mathcal{S}\mathcal{E}(\mathcal{H})$ is the set of stable extensions of $\mathcal{H}$. An argument $x \in \mathcal{X}$ is credulously accepted if $x \in P$ for some $P \in \mathcal{P}\mathcal{E}(\mathcal{H})$, and $\alpha_\mathcal{X} : \mathcal{X} \to \{\bot, \top\}$ (equivalently the Boolean $|\mathcal{X}|$-tuple in a fixed ordering of $\mathcal{X}$) sets $\alpha_\mathcal{X}(x) = \top$ iff $x$ is credulously accepted in $\mathcal{H}$.
3. **Meaning of $S = \emptyset$.** For $S = \emptyset$, the question "is $\emptyset \subseteq T$ for some $T \in \mathcal{S}\mathcal{E}(\mathcal{H})$?" is equivalent to "is $\mathcal{S}\mathcal{E}(\mathcal{H}) \neq \emptyset$?"
4. **Promise semantics.** In `STAB-EXT-INF` (lines 197–203), the input is promised to satisfy that $\alpha_\mathcal{X}$ equals the true credulous acceptance tuple of $\mathcal{H}$ under preferred extensions (as also implicit in Dunne's polynomial-time algorithm for `PREF-EXT-INF` at $S = \emptyset$, lines 561–562). Our reduction produces a *valid* instance satisfying this promise identically for every input formula $\Phi$, and the NP decision procedure decides membership on all valid instances.

## 2. Membership in NP

Given an instance $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$ with $\mathcal{H} = \langle \mathcal{X}, \mathcal{A} \rangle$, a nondeterministic polynomial-time machine guesses a subset $T \subseteq \mathcal{X}$ (using $|\mathcal{X}|$ nondeterministic bits) and checks in $O(|\mathcal{X}|^2)$ time:

1. **Conflict-freeness:** for all $y, z \in T$, $\langle z, y \rangle \notin \mathcal{A}$ (no argument in $T$ attacks any argument in $T$);
2. **Stability (range coverage):** for every $x \in \mathcal{X} \setminus T$, there exists $y \in T$ such that $\langle x, y \rangle \in \mathcal{A}$ ($y$ attacks $x$).

The verifier accepts iff both conditions hold. Thus $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$ is a yes-instance (i.e., $\mathcal{S}\mathcal{E}(\mathcal{H}) \neq \emptyset$) iff there exists an accepting computation. Hence `STAB-EXT-INF` with $S = \emptyset$ is in **NP**.

## 3. Reduction from 3-SAT

We give a polynomial-time many-one reduction from `3-SAT` (given a CNF formula $\Phi(x_1, \dots, x_n) = \bigwedge_{j=1}^m C_j$, where each clause $C_j$ is a disjunction of $3$ literals over $\{x_1, \dots, x_n\}$, decide whether $\Phi$ is satisfiable).

### Trivial boundary cases

- If $m = 0$ (no clauses, trivially satisfiable), output the fixed valid yes-instance obtained by applying the construction below to the 1-variable formula $\Phi_{\mathrm{yes}} = (x_1 \lor x_1 \lor x_1)$.
- If some clause is empty (trivially unsatisfiable; note standard 3-SAT has no empty clauses, included for full CNF generality), output the fixed valid no-instance obtained by applying the construction below to $\Phi_{\mathrm{no}} = (x_1 \lor x_1 \lor x_1) \land (\neg x_1 \lor \neg x_1 \lor \neg x_1)$.

### Main construction ($n \ge 1$, $m \ge 1$, every clause non-empty)

Given $\Phi(x_1, \dots, x_n) = \bigwedge_{j=1}^m C_j$ with $n \ge 1$, $m \ge 1$, and each $C_j$ containing at least one literal over $\{x_1, \dots, x_n\}$, define $\mathcal{H}_\Phi = \langle \mathcal{X}, \mathcal{A} \rangle$ as follows.

**Arguments $\mathcal{X}$** ($2n + m + 10$ pairwise distinct symbols):
$$\mathcal{X} = \{x_i, \bar{x}_i : 1 \le i \le n\} \cup \{u, \bar{u}, \Psi, \chi\} \cup \{C_j : 1 \le j \le m\} \cup A \cup D,$$
where $A = \{a_1, a_2, a_3\}$ and $D = \{d_1, d_2, d_3\}$. (For a literal $\ell$ over $\{x_1, \dots, x_n\}$, write $\mathrm{arg}(\ell) = x_i$ if $\ell$ is the positive literal $x_i$, and $\mathrm{arg}(\ell) = \bar{x}_i$ if $\ell$ is the negative literal $\neg x_i$.)

**Attacks** (forming $\mathcal{A} = \{\langle z, y \rangle : y \text{ attacks } z\}$):
1. For each $1 \le i \le n$: $x_i$ attacks $\bar{x}_i$, and $\bar{x}_i$ attacks $x_i$.
2. $u$ attacks $\bar{u}$, and $\bar{u}$ attacks $u$.
3. For each $1 \le i \le n$: $\chi$ attacks $x_i$, and $\chi$ attacks $\bar{x}_i$.
4. $\Psi$ attacks $\chi$.
5. For each $1 \le j \le m$:
   - $\bar{u}$ attacks $C_j$,
   - for each literal $\ell$ occurring in $C_j$, $\mathrm{arg}(\ell)$ attacks $C_j$,
   - $C_j$ attacks $\Psi$.
6. For each $r \in \{1, 2, 3\}$: $u$ attacks $a_r$, and $\Psi$ attacks $d_r$.
7. $a_1$ attacks $a_2$, $a_2$ attacks $a_3$, $a_3$ attacks $a_1$; and $d_1$ attacks $d_2$, $d_2$ attacks $d_3$, $d_3$ attacks $d_1$.

(If a clause contains duplicate occurrences of a literal, the set $\mathcal{A}$ naturally deduplicates the pair $\langle C_j, \mathrm{arg}(\ell) \rangle$.)

**Information tuple $\alpha_\mathcal{X}$:** Set $\alpha_\mathcal{X}(z) = \top$ for all $z \in \mathcal{X} \setminus (A \cup D)$, and $\alpha_\mathcal{X}(z) = \bot$ for all $z \in A \cup D$. (Explicitly, in the fixed ordering of $\mathcal{X}$, the last $6$ bits corresponding to $a_1, a_2, a_3, d_1, d_2, d_3$ are $\bot$, and all remaining $2n + m + 4$ bits are $\top$.)

**Output instance:** $\langle \mathcal{H}_\Phi, \emptyset, \alpha_\mathcal{X} \rangle$.

### Structural checks and polynomial time

- **Looplessness:** In (1) $x_i \neq \bar{x}_i$; in (2) $u \neq \bar{u}$; in (3) $\chi \notin \{x_i, \bar{x}_i\}$; in (4) $\Psi \neq \chi$; in (5) $\bar{u}$, $\mathrm{arg}(\ell)$, $C_j$, and $\Psi$ lie in pairwise disjoint sets; in (6) $u \notin A$ and $\Psi \notin D$; in (7) $a_1, a_2, a_3$ are distinct and $d_1, d_2, d_3$ are distinct. Thus every pair in $\mathcal{A}$ consists of distinct arguments.
- **Size and runtime:** $|\mathcal{X}| = 2n + m + 10$ and $|\mathcal{A}| \le 4n + 5m + 15$ (for 3-SAT, each clause contributes at most $3$ literal attacks, plus $\bar{u} \to C_j$ and $C_j \to \Psi$). Thus $\mathcal{H}_\Phi$ and $\alpha_\mathcal{X}$ are constructed in polynomial time in the size of $\Phi$.

## 4. Correctness Proofs

### Lemma 1 (Credulous acceptance via admissibility)
*In any finite argument system $\mathcal{H} = \langle \mathcal{X}, \mathcal{A} \rangle$, an argument $z \in \mathcal{X}$ is credulously accepted if and only if there exists an admissible set $S \subseteq \mathcal{X}$ with $z \in S$.*

**Proof.** ($\Rightarrow$) By Definition 1(e), every preferred extension is admissible. ($\Leftarrow$) Suppose $S$ is admissible and $z \in S$. Because $\mathcal{X}$ is finite, the nonempty family $\mathcal{F} = \{S' \subseteq \mathcal{X} : S \subseteq S' \text{ and } S' \text{ is admissible}\}$ contains a $\subseteq$-maximal element $P$. If $P' \subseteq \mathcal{X}$ is any admissible set with $P \subseteq P'$, then $S \subseteq P'$, so $P' \in \mathcal{F}$ and maximality in $\mathcal{F}$ gives $P' = P$. Hence $P \in \mathcal{P}\mathcal{E}(\mathcal{H})$ and $z \in P$. $\square$

### Lemma 2 (Exclusion of the two 3-cycles)
*For every admissible set $S \subseteq \mathcal{X}$ of $\mathcal{H}_\Phi$, we have $S \cap (A \cup D) = \emptyset$.*

**Proof.** Index $A$ cyclically modulo $3$ (so for $r \in \{1, 2, 3\}$, the predecessor $r - 1$ and successor $r + 1$ lie in $\{1, 2, 3\}$ and $a_{r-1}$ is attacked by $a_{r+1}$). Suppose for contradiction that $a_r \in S$ for some admissible set $S$. By (7), $a_{r-1}$ attacks $a_r$. Acceptability of $a_r$ with respect to $S$ requires some $w \in S$ that attacks $a_{r-1}$. By (1)–(7), the only attackers of $a_{r-1}$ are $a_{r+1}$ and $u$.
- If $w = a_{r+1} \in S$, then $a_r \in S$ attacks $a_{r+1} \in S$ by (7), contradicting conflict-freeness of $S$.
- If $w = u \in S$, then $u \in S$ attacks $a_r \in S$ by (6), contradicting conflict-freeness of $S$.

Thus $S \cap A = \emptyset$. Replacing $(A, u)$ by $(D, \Psi)$ verbatim shows $S \cap D = \emptyset$. $\square$

### Lemma 3 (Validity of $\alpha_\mathcal{X}$)
*For every $n \ge 1$, $m \ge 1$, and every CNF formula $\Phi(x_1, \dots, x_n) = \bigwedge_{j=1}^m C_j$ with every clause non-empty, an argument $z \in \mathcal{X}$ is credulously accepted in $\mathcal{H}_\Phi$ if and only if $z \in \mathcal{X} \setminus (A \cup D)$. Consequently, the tuple $\alpha_\mathcal{X}$ output by the reduction equals the true credulous acceptance tuple of $\mathcal{H}_\Phi$.*

**Proof.** By Lemmas 1 and 2, no argument in $A \cup D$ is credulously accepted. For the converse, by Lemma 1 it suffices to exhibit admissible sets whose union is $\mathcal{X} \setminus (A \cup D)$. We verify three families of subsets directly from (1)–(7):

1. **$S_1 = \{\Psi, \bar{u}, x_1, \dots, x_n\}$.**
   - *Conflict-freeness:* The targets of outgoing attacks from $\Psi$ are $\{\chi\} \cup D$; from $\bar{u}$ are $\{u\} \cup \{C_1, \dots, C_m\}$; from $x_i$ are $\{\bar{x}_i\} \cup \{C_j : x_i \text{ occurs in } C_j\}$. None of these sets intersect $S_1$.
   - *Acceptability:*
     - Attackers of $\Psi$: $\{C_1, \dots, C_m\}$. Each $C_j$ is attacked by $\bar{u} \in S_1$ by (5).
     - Attackers of $\bar{u}$: $\{u\}$. Attacked by $\bar{u} \in S_1$ by (2).
     - Attackers of $x_i$ ($1 \le i \le n$): $\{\bar{x}_i, \chi\}$. Here $\bar{x}_i$ is attacked by $x_i \in S_1$ by (1), and $\chi$ is attacked by $\Psi \in S_1$ by (4).
   - Hence $S_1$ is admissible.

2. **$S_2^{(i)} = \{\Psi, \bar{u}, \bar{x}_i\}$ for each $1 \le i \le n$.**
   - *Conflict-freeness:* Outgoing targets from $\Psi$ are $\{\chi\} \cup D$; from $\bar{u}$ are $\{u\} \cup \{C_1, \dots, C_m\}$; from $\bar{x}_i$ are $\{x_i\} \cup \{C_j : \neg x_i \text{ occurs in } C_j\}$. None intersect $S_2^{(i)}$.
   - *Acceptability:*
     - Attackers of $\Psi$: $\{C_1, \dots, C_m\}$, each attacked by $\bar{u} \in S_2^{(i)}$ by (5).
     - Attackers of $\bar{u}$: $\{u\}$, attacked by $\bar{u} \in S_2^{(i)}$ by (2).
     - Attackers of $\bar{x}_i$: $\{x_i, \chi\}$, where $x_i$ is attacked by $\bar{x}_i \in S_2^{(i)}$ by (1) and $\chi$ is attacked by $\Psi \in S_2^{(i)}$ by (4).
   - Hence $S_2^{(i)}$ is admissible.

3. **$S_3 = \{u, \chi, C_1, \dots, C_m\}$.**
   - *Conflict-freeness:* Outgoing targets from $u$ are $\{\bar{u}\} \cup A$; from $\chi$ are $\{x_i, \bar{x}_i : 1 \le i \le n\}$; from each $C_j$ is $\{\Psi\}$. None intersect $S_3$.
   - *Acceptability:*
     - Attackers of $u$: $\{\bar{u}\}$, attacked by $u \in S_3$ by (2).
     - Attackers of $\chi$: $\{\Psi\}$. Since $m \ge 1$, $C_1 \in S_3$ attacks $\Psi$ by (5).
     - Attackers of $C_j$ ($1 \le j \le m$): $\{\bar{u}\} \cup \{\mathrm{arg}(\ell) : \ell \text{ occurs in } C_j\}$. Here $\bar{u}$ is attacked by $u \in S_3$ by (2), and each $\mathrm{arg}(\ell)$ belongs to $\{x_i, \bar{x}_i : 1 \le i \le n\}$ and is therefore attacked by $\chi \in S_3$ by (3).
   - Hence $S_3$ is admissible.

Since
$$S_1 \cup \bigcup_{i=1}^{n} S_2^{(i)} \cup S_3 = \mathcal{X} \setminus (A \cup D),$$
every $z \in \mathcal{X} \setminus (A \cup D)$ belongs to an admissible set, and hence to a preferred extension by Lemma 1. $\square$

### Lemma 4 (Equivalence of stable extension existence and satisfiability)
*For every $n \ge 1$, $m \ge 1$, and every CNF formula $\Phi(x_1, \dots, x_n) = \bigwedge_{j=1}^m C_j$ with every clause non-empty, $\mathcal{S}\mathcal{E}(\mathcal{H}_\Phi) \neq \emptyset$ if and only if $\Phi$ is satisfiable.*

**Proof.**
($\Leftarrow$) Suppose $\tau : \{x_1, \dots, x_n\} \to \{\bot, \top\}$ satisfies $\Phi$. Define
$$T_\tau = \{u, \Psi\} \cup \{x_i : \tau(x_i) = \top\} \cup \{\bar{x}_i : \tau(x_i) = \bot\}.$$
- *Conflict-freeness:* For each $i$, $T_\tau$ contains exactly one of $x_i, \bar{x}_i$. Outgoing targets from $u$ lie in $\{\bar{u}\} \cup A$; from $\Psi$ lie in $\{\chi\} \cup D$; from $x_i \in T_\tau$ lie in $\{\bar{x}_i\} \cup \{C_1, \dots, C_m\}$; from $\bar{x}_i \in T_\tau$ lie in $\{x_i\} \cup \{C_1, \dots, C_m\}$. None of these targets lie in $T_\tau$.
- *Attack coverage of $\mathcal{X} \setminus T_\tau$:*
  - $\bar{u}$ is attacked by $u \in T_\tau$ by (2).
  - $\chi$ is attacked by $\Psi \in T_\tau$ by (4).
  - For each $1 \le i \le n$, if $\tau(x_i) = \top$ then $\bar{x}_i \notin T_\tau$ is attacked by $x_i \in T_\tau$ by (1); if $\tau(x_i) = \bot$ then $x_i \notin T_\tau$ is attacked by $\bar{x}_i \in T_\tau$ by (1).
  - For each $1 \le j \le m$, because $\tau$ satisfies $C_j$, some literal $\ell_j$ occurring in $C_j$ evaluates to $\top$ under $\tau$. By definition of $T_\tau$, $\mathrm{arg}(\ell_j) \in T_\tau$, and $\mathrm{arg}(\ell_j)$ attacks $C_j$ by (5).
  - Each $a_r \in A$ is attacked by $u \in T_\tau$, and each $d_r \in D$ is attacked by $\Psi \in T_\tau$, by (6).

Hence $T_\tau \in \mathcal{S}\mathcal{E}(\mathcal{H}_\Phi)$, so $\mathcal{S}\mathcal{E}(\mathcal{H}_\Phi) \neq \emptyset$.

($\Rightarrow$) Conversely, suppose $T \in \mathcal{S}\mathcal{E}(\mathcal{H}_\Phi)$. First observe that $T$ is admissible: it is conflict-free, and for any $x \in T$ and any attacker $y$ of $x$, conflict-freeness implies $y \notin T$, so stability provides some $z \in T$ attacking $y$. By Lemma 2, $T \cap (A \cup D) = \emptyset$.

- Since $a_1 \in A$, we have $a_1 \notin T$. Stability requires some $z \in T$ attacking $a_1$. By (1)–(7), the only attackers of $a_1$ are $a_3$ and $u$. Since $a_3 \in A$ is not in $T$, we must have $u \in T$.
- Since $d_1 \in D$, we have $d_1 \notin T$. The only attackers of $d_1$ are $d_3$ and $\Psi$. Since $d_3 \in D$ is not in $T$, we must have $\Psi \in T$.
- By conflict-freeness of $T$: since $u$ attacks $\bar{u}$ by (2), $\bar{u} \notin T$; since every $C_j$ attacks $\Psi$ by (5), $C_j \notin T$ for all $1 \le j \le m$.
- For each $1 \le j \le m$, since $C_j \notin T$, stability requires some $z \in T$ attacking $C_j$. By (1)–(7), the attackers of $C_j$ are $\{\bar{u}\} \cup \{\mathrm{arg}(\ell) : \ell \text{ occurs in } C_j\}$. Since $\bar{u} \notin T$, there exists a literal $\ell_j$ occurring in $C_j$ such that $\mathrm{arg}(\ell_j) \in T$.

Define $\tau : \{x_1, \dots, x_n\} \to \{\bot, \top\}$ by setting $\tau(x_i) = \top$ if $x_i \in T$, and $\tau(x_i) = \bot$ otherwise. Fix any $j \in \{1, \dots, m\}$:
- If $\ell_j$ is a positive literal $x_i$, then $x_i = \mathrm{arg}(\ell_j) \in T$, so $\tau(x_i) = \top$ and $\tau$ satisfies $\ell_j$.
- If $\ell_j$ is a negative literal $\neg x_i$, then $\bar{x}_i = \mathrm{arg}(\ell_j) \in T$. Because $x_i$ attacks $\bar{x}_i$ by (1) and $T$ is conflict-free, $x_i \notin T$, so $\tau(x_i) = \bot$ and $\tau$ satisfies $\ell_j$.

Thus $\tau$ satisfies every clause $C_j$ ($1 \le j \le m$), so $\Phi$ is satisfiable. $\square$

### Remark on the fixed boundary instances
- $\Phi_{\mathrm{yes}} = (x_1 \lor x_1 \lor x_1)$ has $n = 1, m = 1$ and is satisfiable ($\tau(x_1) = \top$), so by Lemmas 3–4, $\langle \mathcal{H}_{\Phi_{\mathrm{yes}}}, \emptyset, \alpha_\mathcal{X} \rangle$ is a valid yes-instance.
- $\Phi_{\mathrm{no}} = (x_1 \lor x_1 \lor x_1) \land (\neg x_1 \lor \neg x_1 \lor \neg x_1)$ has $n = 1, m = 2$ and is unsatisfiable, so by Lemmas 3–4, $\langle \mathcal{H}_{\Phi_{\mathrm{no}}}, \emptyset, \alpha_\mathcal{X} \rangle$ is a valid no-instance.

## 5. Conclusion

Combining Section 2 (NP membership) with Lemmas 3 and 4 (polynomial-time many-one reduction from `3-SAT` producing valid instances satisfying the exact credulous-acceptance promise and preserving satisfiability), `STAB-EXT-INF` restricted to instances $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$ is **NP-complete**. This proves Paul E. Dunne's conjecture (`arXiv:cs/0207024v1`, lines 565–566). $\blacksquare$
