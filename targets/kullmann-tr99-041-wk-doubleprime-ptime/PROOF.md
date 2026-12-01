# Proof that $W_k''$ ($F \vdash^k \bot$) is Decidable in Polynomial Time for Every Fixed $k \ge 0$

We settle the open problem from Oliver Kullmann (`ECCC TR99-041`, §8.1 `Definition 8.2`, pp. 62–63) and Olaf Beyersdorff & Oliver Kullmann (*SAT 2014*, `LNCS 8561:170–187`, §3.2 p. 7; `arXiv:1310.7627v2` §5.1, `L2518`):

> **Theorem 1.** *For every fixed integer $k \ge 0$, there is a deterministic polynomial-time algorithm `DecideKRes(F, k)` that decides, on any input clause-set $F \in \mathcal{CLS}$, whether $F \vdash^k \bot$ (equivalently $F \in W_k''$). For $k = 0$ the runtime is $O(|F|)$, and for every fixed $k \ge 1$ the runtime is $O\bigl(n^{3k} + n^{2k}\ell(F)\bigr)$, where $n = |\mathrm{var}(F)|$ and $\ell(F) = \sum_{C \in F} |C|$.*

---

## 1. Preliminaries & Exact Notation

Following `TR99-041` and `SAT 2014` (`LNCS 8561` §2 & §3.2):
- A **clause** $C \subset \mathcal{LIT}$ is a finite set of literals with $C \cap \overline{C} = \emptyset$, where $\overline{L} := \{\bar{x} : x \in L\}$. The empty clause is $\bot := \emptyset$; a clause-set is a finite set $F \subset \mathcal{CL}$, with $\top := \emptyset \in \mathcal{CLS}$.
- Two clauses $C, D$ are **resolvable** iff $|C \cap \overline{D}| = 1$; if $C \cap \overline{D} = \{x\}$, their **resolvent** is $C \diamond D := (C \cup D) \setminus \{x, \bar{x}\}$.
- A **resolution tree** $T : F \vdash C$ is a rooted binary tree whose leaves are labeled by clauses in $F$, whose root is labeled by $C$, and where every internal node's label is the resolvent of its two children's labels.
- For $k \in \mathbb{N}_0$, a resolution tree $T$ is a **$k$-resolution tree** (written $T : F \vdash^k C$, or $\mathrm{awid}(T) \le k$) iff at **every** internal node with children labeled $C_1, C_2$, we have $\min(|C_1|, |C_2|) \le k$. We write $F \vdash^k C$ iff there exists $C' \subseteq C$ and a $k$-resolution tree $T : F \vdash^k C'$. In particular,
  $$F \in W_k'' \iff F \vdash^k \bot \iff \exists\, T : F \vdash^k \bot.$$
- For a clause $C$ and clause-set $G$, the restriction $\varphi_C * G$ (setting every literal of $C$ to $0$, hence every literal of $\overline{C}$ to $1$) is
  $$\varphi_C * G := \{E \setminus C : E \in G,\; E \cap \overline{C} = \emptyset\}.$$
- **Unit-clause propagation** $r_1(G)$ repeatedly checks for $\bot \in G$ (returning $\{\bot\}$) or chooses a unit clause $\{u\} \in G$, deletes every clause containing $u$, and removes $\bar{u}$ from every remaining clause until no unit clause remains (or $\bot$ is produced). Notice $r_1(G)$ runs in time $O(\ell(G))$ and is confluent: if $r_1(G) \neq \{\bot\}$, the set $\Sigma_1(G) \subseteq \mathcal{LIT}$ of propagated unit literals (satisfying $\Sigma_1(G) \cap \overline{\Sigma_1(G)} = \emptyset$) is uniquely determined by $G$ (it is the set of literals derivable from $G$ by unit resolution).

---

## 2. The Algorithm `DecideKRes(F, k)`

- **Case $k = 0$:** Return **YES** iff $\bot \in F$ (time $O(|F|)$).
- **Case $k \ge 1$:** Let $V := \mathrm{var}(F)$ ($n := |V|$). Partition $F$ into $F_{\le k} := \{E \in F : |E| \le k\}$ and $F_{>k} := \{D \in F : |D| > k\}$. Let
  $$\mathcal{C}_{\le k}(F) := \{C \in \mathcal{CL} : \mathrm{var}(C) \subseteq V,\; |C| \le k\}.$$
  Note $|\mathcal{C}_{\le k}(F)| = \sum_{j=0}^{k} \binom{n}{j} 2^j \le (2n+1)^k$.

```
DecideKRes(F, k):
  1. F' := F_{<= k}.  If bot in F', return YES.
  2. repeat:
       changed := False
       for each C in C_{<= k}(F) \ F':
         if any E in F' satisfies E subseteq C: skip C   // optional subsumption shortcut
         G := phi_C * F'
         run unit propagation r_1(G):
           if r_1(G) == {bot}:
             add C to F'; changed := True
           else:
             let Sigma_1 := unit literals propagated by r_1(G)
             if exists D in F_{> k} with D cap overline(C) = empty and (D \ C) subseteq overline(Sigma_1):
               add C to F'; changed := True
         if bot in F': return YES
     until not changed
  3. return NO
```

---

## 3. Proof of Correctness

### Lemma 1 (Tree Weakening / Pruning under Subclause Replacement)
*Let $T : F' \vdash^k R$ be a $k$-resolution tree with leaves in $F'$, and suppose every clause $E \in F'$ occurring at a leaf of $T$ admits a $k$-resolution tree $T_E : F \vdash^k E'$ with $E' \subseteq E$. Then there exists a $k$-resolution tree $T^* : F \vdash^k R^*$ with $R^* \subseteq R$.*

**Proof.** By structural induction on $T$:
- **Leaf $E \in F'$:** Return $T_E$, whose root is $E' \subseteq E$.
- **Internal node $R = R_1 \diamond R_2$ with pivot $x \in R_1, \bar{x} \in R_2$ and $\min(|R_1|, |R_2|) \le k$:** By the induction hypothesis on the two child subtrees, we have $k$-resolution trees $T_1^* : F \vdash^k R_1^*$ ($R_1^* \subseteq R_1$) and $T_2^* : F \vdash^k R_2^*$ ($R_2^* \subseteq R_2$).
  - If $x \notin R_1^*$, then $R_1^* \subseteq R_1 \setminus \{x\} \subseteq R$; return $T_1^*$.
  - Else if $\bar{x} \notin R_2^*$, then $R_2^* \subseteq R_2 \setminus \{\bar{x}\} \subseteq R$; return $T_2^*$.
  - Otherwise $x \in R_1^*$ and $\bar{x} \in R_2^*$. Since $R_1^* \subseteq R_1$, $R_2^* \subseteq R_2$, and $R_1 \cap \overline{R_2} = \{x\}$, we have $R_1^* \cap \overline{R_2^*} = \{x\}$, $\min(|R_1^*|, |R_2^*|) \le \min(|R_1|, |R_2|) \le k$, and $R_1^* \diamond R_2^* \subseteq R_1 \diamond R_2 = R$. Combining $T_1^*$ and $T_2^*$ at a new root $R_1^* \diamond R_2^*$ yields a valid $k$-resolution tree. $\square$

---

### Lemma 2 (Backwards Unit-Propagation Lifting)
*Let $F' \subseteq \mathcal{CLS}_{\le k}$ (every clause in $F'$ has length $\le k$), $C \in \mathcal{CL}$, and $G := \varphi_C * F'$.*
1. *If $r_1(G) = \{\bot\}$, then there is a $k$-resolution tree $T : F' \vdash^k C'$ for some $C' \subseteq C$.*
2. *If $r_1(G) \neq \{\bot\}$ with propagated unit literals $\Sigma_1$, and $D \in F$ satisfies $D \cap \overline{C} = \emptyset$ and $D \setminus C \subseteq \overline{\Sigma_1}$, then there is a $k$-resolution tree $T : F' \cup \{D\} \vdash^k C'$ for some $C' \subseteq C$.*

**Proof.** Record the unit-propagation trace of $r_1(G)$ as a sequence of distinct-variable unit literals $u_1, u_2, \dots, u_t$ ($t \ge 0$), where at step $r \in \{1, \dots, t\}$ some clause $H_r \in F'$ with $H_r \cap \overline{C} = \emptyset$ satisfies $u_r \in H_r$ and $H_r \setminus (C \cup \{u_r\}) \subseteq \{\bar{u}_1, \dots, \bar{u}_{r-1}\}$ (because $u_r$ becomes a unit clause in $\varphi_C * F'$ after setting $u_1 = \dots = u_{r-1} = 1$, and $u_s \notin H_r$ for $s < r$ since $H_r$ was not yet satisfied). Note that the variables $\mathrm{var}(u_1), \dots, \mathrm{var}(u_t)$ are pairwise distinct and disjoint from $\mathrm{var}(C)$ (since $\mathrm{var}(u_r) \in \mathrm{var}(G) \subseteq \mathcal{VA} \setminus \mathrm{var}(C)$).

In case (1), $r_1(G) = \{\bot\}$ gives an additional clause $H_{t+1} \in F'$ with $H_{t+1} \cap \overline{C} = \emptyset$ and $H_{t+1} \setminus C \subseteq \{\bar{u}_1, \dots, \bar{u}_t\}$. Put $S_0 := H_{t+1}$ in case (1), and $S_0 := D$ in case (2). In both cases, $S_0 \cap \overline{C} = \emptyset$ and $S_0 \setminus C \subseteq \{\bar{u}_1, \dots, \bar{u}_t\}$.

While $S \setminus C \neq \emptyset$, let $r := \max\{s : \bar{u}_s \in S \setminus C\}$ and resolve $S$ with $H_r \in F'$:
- Since $S \cap \overline{C} = \emptyset$ and $H_r \cap \overline{C} = \emptyset$, $S$ and $H_r$ agree in polarity on all variables of $C$ (every literal over $\mathrm{var}(C)$ in either clause lies in $C$).
- Every literal of $S \setminus C$ lies in $\{\bar{u}_1, \dots, \bar{u}_r\}$, and every literal of $H_r \setminus (C \cup \{u_r\})$ lies in $\{\bar{u}_1, \dots, \bar{u}_{r-1}\}$; thus they have identical polarity on all variables $\mathrm{var}(u_1), \dots, \mathrm{var}(u_{r-1})$.
- Hence $S \cap \overline{H_r} = \{\bar{u}_r\}$ (size $1$), so $S' := S \diamond H_r$ is a valid resolvent satisfying $S' \cap \overline{C} = \emptyset$ and $S' \setminus C \subseteq \{\bar{u}_1, \dots, \bar{u}_{r-1}\}$.
- Moreover, $H_r \in F'$ has $|H_r| \le k$, so every step satisfies the $k$-resolution parent-size condition!

Because $r$ strictly decreases at every step, this chain terminates in at most $t$ steps at a clause $C'$ with $C' \cap \overline{C} = \emptyset$ and $C' \setminus C = \emptyset$, i.e., $C' \subseteq C$. $\square$

---

### Proposition 3 (Soundness)
*If `DecideKRes(F, k)` returns **YES**, then $F \vdash^k \bot$.*

**Proof.** By induction on the sequence of clauses added to $F'$ (together with Lemma 1 and Lemma 2), every clause $C \in F'$ satisfies $F \vdash^k C$ (i.e. admits a $k$-resolution tree $T_C : F \vdash^k C'$ with $C' \subseteq C$). Indeed, initially $F_{\le k} \subseteq F$; at each insertion of $C$ (and note the subsumption shortcut is never entered when $C$ is added, though even if a subsumed $C$ were skipped, its subsumer $E \in F'$ already satisfies $F \vdash^k E' \subseteq E \subseteq C$), Lemma 2 gives a $k$-resolution tree over $F'$ (plus at most one leaf $D \in F_{>k} \subseteq F$) deriving $C' \subseteq C$, and Lemma 1 replaces every $F'$-leaf to yield a $k$-resolution tree $F \vdash^k C''$ with $C'' \subseteq C' \subseteq C$. When $\bot \in F'$ triggers **YES**, we obtain $F \vdash^k C''$ for $C'' \subseteq \bot$, i.e. $C'' = \bot$, so $F \vdash^k \bot$. $\square$

---

### Proposition 4 (Completeness)
*If $F \vdash^k \bot$, then `DecideKRes(F, k)` returns **YES**.*

**Proof.** Suppose for contradiction that $F \vdash^k \bot$ while `DecideKRes(F, k)` terminates at Step 3 with final clause-set $F'_{\mathrm{end}}$ and $\bot \notin F'_{\mathrm{end}}$. Then the set of $k$-resolution trees $T : F \vdash^k C^*$ whose root $C^*$ satisfies $|C^*| \le k$ and $\forall E \in F'_{\mathrm{end}},\; E \not\subseteq C^*$ is non-empty (it contains a tree witnessing $F \vdash^k \bot$, since $\bot \notin F'_{\mathrm{end}}$). Choose such a $k$-resolution tree $T$ minimizing the number of nodes $|nds(T)|$, and let $C := C^*$ be its root label. Note $\mathrm{var}(C) \subseteq \mathrm{var}(F)$, so $C \in \mathcal{C}_{\le k}(F) \setminus F'_{\mathrm{end}}$.

1. **Minimality property:** $|nds(T)| > 1$ (since leaves lie in $F$, and a leaf of length $\le k$ lies in $F_{\le k} \subseteq F'_{\mathrm{end}}$). Moreover, for **every** proper node $w$ of $T$ whose label $C(w)$ satisfies $|C(w)| \le k$, the proper subtree $T_w$ has strictly fewer nodes than $T$, so there exists $E_w \in F'_{\mathrm{end}}$ with $E_w \subseteq C(w)$.
2. **Extracting the $>k$-spine:** Start at the root $w_m$ ($S_m := C$) and walk upward while the current node $w$ is not a leaf and at least one parent has length $> k$. Since $T$ is a $k$-resolution tree, at every internal node at least one parent has length $\le k$, so there is at most one parent of length $> k$ (and if both parents have length $\le k$, we stop at $w$ and pick one parent as $S_0$). Because $T$ is finite, this yields a path of clauses in $T$:
   $$S_0 \xrightarrow{P_1} S_1 \xrightarrow{P_2} \cdots \xrightarrow{P_m} S_m = C \qquad (m \ge 1)$$
   where:
   - Each $P_r$ ($1 \le r \le m$) is a proper node of $T$ with $|P_r| \le k$, hence admits $E_r \in F'_{\mathrm{end}}$ with $E_r \subseteq P_r$.
   - Either $S_0 \in F_{>k}$ is a leaf of length $> k$, **or** $|S_0| \le k$ (a leaf in $F_{\le k}$ or one of two $\le k$-parents at $w_1$), in which case $S_0$ is a proper node of $T$ and admits $E_0 \in F'_{\mathrm{end}}$ with $E_0 \subseteq S_0$.
   - For each $r \in \{1, \dots, m\}$, $S_r = S_{r-1} \diamond P_r$ resolves on some literal $x_r \in S_{r-1}$ with $\bar{x}_r \in P_r$, so
     $$S_r = (S_{r-1} \setminus \{x_r\}) \cup (P_r \setminus \{\bar{x}_r\}).$$
3. **Backward unit-propagation induction:** Consider $G := \varphi_C * F'_{\mathrm{end}}$. Because `DecideKRes` did not add $C$ during the final pass (and no $E \in F'_{\mathrm{end}}$ satisfies $E \subseteq C$), we must have $r_1(G) \neq \{\bot\}$. Let $\Sigma_1 := \Sigma_1(G)$ be the unique set of unit-propagated literals of $G$ (so no clause of $G$ is completely falsified by $\Sigma_1$, and no clause of $G$ reduces under $\Sigma_1$ to an unassigned unit literal).

   We prove by backward induction for $r = m, m-1, \dots, 0$ that **$S_r \cap \overline{C} = \emptyset$ and $S_r \setminus C \subseteq \overline{\Sigma_1}$** (i.e., $\Sigma_1$ falsifies every literal of $S_r \setminus C$):
   - **Base ($r = m$):** $S_m = C$, so $C \cap \overline{C} = \emptyset$ and $S_m \setminus C = \emptyset \subseteq \overline{\Sigma_1}$.
   - **Inductive step ($r \to r-1$):** Assume $S_r \cap \overline{C} = \emptyset$ and $S_r \setminus C \subseteq \overline{\Sigma_1}$. Let $E_r \in F'_{\mathrm{end}}$ satisfy $E_r \subseteq P_r$.
     - *Case 1 ($E_r \cap \overline{C} \neq \emptyset$):* Since $P_r \setminus \{\bar{x}_r\} \subseteq S_r$ and $S_r \cap \overline{C} = \emptyset$, we have $(E_r \setminus \{\bar{x}_r\}) \cap \overline{C} = \emptyset$. Thus $\bar{x}_r \in \overline{C}$, so $x_r \in C$ (in particular $x_r \notin \overline{C}$). Because $S_{r-1} \setminus \{x_r\} \subseteq S_r$, it follows immediately that $S_{r-1} \cap \overline{C} = \emptyset$ and $S_{r-1} \setminus C = (S_{r-1} \setminus \{x_r\}) \setminus C \subseteq S_r \setminus C \subseteq \overline{\Sigma_1}$.
     - *Case 2 ($E_r \cap \overline{C} = \emptyset$):* Then $E_r' := E_r \setminus C \in G$. Notice $E_r' \setminus \{\bar{x}_r\} \subseteq (P_r \setminus \{\bar{x}_r\}) \setminus C \subseteq S_r \setminus C \subseteq \overline{\Sigma_1}$, so $\Sigma_1$ falsifies every literal of $E_r' \setminus \{\bar{x}_r\}$.
       - Could $\bar{x}_r \notin E_r'$ (either because $\bar{x}_r \notin E_r$ or because $\bar{x}_r \in C$)? If so, then $\Sigma_1$ falsifies **all** of $E_r' \in G$, contradicting $r_1(G) \neq \{\bot\}$!
       - Therefore $\bar{x}_r \in E_r' \setminus C$ (in particular $\bar{x}_r \notin C$, so $x_r \notin \overline{C}$). Since $E_r' \in G$ has all literals except $\bar{x}_r$ falsified by $\Sigma_1$ and $r_1(G) \neq \{\bot\}$, unit propagation must force $\bar{x}_r \in \Sigma_1$, i.e., $x_r \in \overline{\Sigma_1}$. Since $S_{r-1} \subseteq S_r \cup \{x_r\}$, we obtain $S_{r-1} \cap \overline{C} = \emptyset$ and $S_{r-1} \setminus C \subseteq (S_r \setminus C) \cup \{x_r\} \subseteq \overline{\Sigma_1}$.

4. **Contradiction at $r = 0$:** We have $S_0 \cap \overline{C} = \emptyset$ and $S_0 \setminus C \subseteq \overline{\Sigma_1}$.
   - If $S_0$ was subsumed by $E_0 \in F'_{\mathrm{end}}$, then $E_0 \cap \overline{C} = \emptyset$, so $E_0' := E_0 \setminus C \in G$ satisfies $E_0' \subseteq S_0 \setminus C \subseteq \overline{\Sigma_1}$, contradicting $r_1(G) \neq \{\bot\}$.
   - Otherwise $S_0 = D \in F_{>k}$ satisfies $D \cap \overline{C} = \emptyset$ and $D \setminus C \subseteq \overline{\Sigma_1}$, so Step 2 of `DecideKRes` would have added $C$ to $F'$ during the final pass, contradicting $C \notin F'_{\mathrm{end}}$. $\square$

---

## 4. Polynomial Runtime Analysis

For $k = 0$, checking $\bot \in F$ takes $O(|F|)$ time. Fix $k \ge 1$, and let $n = |\mathrm{var}(F)|$ and $\ell(F) = \sum_{C \in F} |C|$ (if $n = 0$, $F \subseteq \{\bot\}$ is decided in $O(1)$ time).
- $|\mathcal{C}_{\le k}(F)| = N_k \le (2n+1)^k$.
- At every iteration of the outer `repeat` loop except the last, at least one new clause from $\mathcal{C}_{\le k}(F)$ is added to $F'$, so there are at most $N_k + 1$ passes.
- Each pass tests at most $N_k$ clauses $C \in \mathcal{C}_{\le k}(F) \setminus F'$.
- For each $C$: since every clause in $F'$ has length $\le k$, we have $|F'| \le N_k$ and $\ell(F') \le k N_k$; thus building $G = \varphi_C * F'$ and running $r_1(G)$ takes $O(k N_k)$ time, and scanning $D \in F_{>k}$ takes $O(\ell(F))$ time.
- Total deterministic time for fixed $k \ge 1$:
  $$O\bigl(N_k^2 \cdot (k N_k + \ell(F))\bigr) = O\bigl(n^{3k} + n^{2k}\ell(F)\bigr),$$
  which is polynomial in the input size $\ell(F) + |F| + n$. (This also preserves $O(N_k + \ell(F)) = O(n^k + \ell(F))$ space.) $\square$

---

## 5. Remark on `arXiv:1310.7627v2` §5.1 (`IRES-TOP`)

In `arXiv:1310.7627v2` §5.1 (`L2518–2567`), Beyersdorff & Kullmann reduced $F \vdash^k \bot$ (Lemma `lem:suffpolytime`, `L2555–2567`) to the problem `IRES-TOP(F, C)` (*does there exist an input resolution refutation $T : F \vdash_1 \bot$ with $C$ as a top clause used nowhere else?*). Two observations explain why that step appeared open:
1. Line `2551` of `arXiv:1310.7627v2` asserts that `IRES-TOP(F, C)` is equivalent to the existence of a **regular** input refutation $T : F \vdash_1 \bot$ with top clause $C$. This equivalence fails when $r_1(F \setminus \{C\}) = \{\bot\}$: for the $6$-clause instance $F = \{\{-4\}, \{3,4,5\}, \{-3\}, \{1,-5,-3\}, \{-1\}, \{3\}\}$ and $C = \{-4\}$, the unrestricted chain
   $$\{-4\} \xrightarrow{\{3,4,5\}} \{3,5\} \xrightarrow{\{-3\}} \{5\} \xrightarrow{\{1,-5,-3\}} \{1,-3\} \xrightarrow{\{-1\}} \{-3\} \xrightarrow{\{3\}} \bot$$
   uses $C = \{-4\}$ only once at the top (resolving variable $3$ twice), whereas no **regular** input refutation with top clause $\{-4\}$ exists (verified exhaustively in `verify.py` Suite 3).
2. However, in Step 4 of Lemma `lem:suffpolytime` (corrected from $F$ to $F'$ as in Lemma `lem:charackres`), Step 2 has **already** verified $r_1(\varphi_C * F') \neq \{\bot\}$, so `IRES-TOP` is only ever needed in the regime $r_1(G) \neq \{\bot\}$, where Lemma 2 and Proposition 4 prove that it collapses completely to checking $D' \subseteq \overline{\Sigma_1(G)}$ in linear time (and in fact **is** regular in that regime, by Lemma 2!).
