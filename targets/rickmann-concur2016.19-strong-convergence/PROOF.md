# Proof of Strong Convergence for Rickmann et al. (CONCUR 2016)

**Target:** *Topological Self-Stabilization with Name-Passing Process Calculi*, Christina Rickmann, Christoph Wagner, Uwe Nestmann, and Stefan Schmid, *CONCUR 2016*, *LIPIcs* **59**:19:1–19:15 (`doi:10.4230/LIPIcs.CONCUR.2016.19`, companion thesis `arXiv:1604.04197v1`).

## Theorem

Let $(P, \le)$ be a non-empty finite totally ordered set of process identifiers with $|P| = n \ge 1$ and order-preserving bijection $i : P \to \{1, \dots, n\}$ (Definition 3). For convenience, identify each $p \in P$ with its rank $i(p) \in \{1, \dots, n\}$, so $\mathrm{dist}(p, q) = |p - q|$.

Let $A_0 \equiv \mathrm{Alg}_{\mathrm{all}}(P_0, P_0', \mathrm{init}, \mathrm{Msgs}_0, \mathrm{add}_0)$ be any loop-free initial configuration (meaning $p \notin \mathrm{init}(p)$ for all $p \in P$, $(p, p) \notin \mathrm{Msgs}_0$, and $\mathrm{add}_0(p) \neq p$ whenever defined; cf. Definition 10 and companion thesis `arXiv:1604.04197v1`, PDF p. 66) such that the undirected topology graph with messages $U_M(A_0)$ is connected.

Let $A_0 \to A_1 \to A_2 \to \cdots$ be any maximal execution obeying the operational semantics of Corollary 14 (with arbitrary per-step nondeterministic choice $\mathrm{select}(S) \in S$ whenever $S \neq \emptyset$, and $\mathrm{select}(\emptyset) = \bot$), together with:
- **No Message Loss** (p. 19:6): every message instance placed in or initially present in $\mathrm{Msgs}$ is received after finitely many steps;
- **Fairness** (p. 19:6): every continuously enabled subprocess ($\mathrm{Alg}_{\mathrm{match}}(p)$ or $\mathrm{Alg}_{\mathrm{add}}(p, q)$) executes a step after finitely many steps.

Then:
1. Only finitely many linearization steps occur in the execution.
2. There exists a finite index $T \ge 0$ such that $A_T$ is a correct configuration ($T(A_T) = T_M(A_T) = G_{\mathrm{LIN}}$, Definition 18), and hence safe (Theorem 26).

*(Remark on maximality: in every configuration $A$, $\mathrm{Alg}_{\mathrm{match}}(p)$ is enabled for every $p \in P$ by Corollary 14, so every maximal execution is infinite. Also note the loop-free assumption is necessary: if $(1,1) \in \mathrm{Msgs}_0$ is permitted with $n = 2$, no transition removes $1$ from $\mathrm{nb}(1)$, so $T(A)$ cannot become the loop-free graph $G_{\mathrm{LIN}}$; however, part (1) holds even without loop-freeness.)*

---

## Transition Summary (Corollary 14)

At step $t$, write $A_t \equiv \mathrm{Alg}_{\mathrm{all}}(P_t, P_t', \mathrm{nb}_t, \mathrm{Msgs}_t, \mathrm{add}_t)$, where $\mathrm{Msgs}_t : P \times P \to \mathbb{N}$ is a finite multiset written with pairs $(\text{receiver}, \text{payload})$, and $\mathrm{add}_t : P \rightharpoonup P$ has domain $P_t'$ with $P_t \sqcup P_t' = P$. Recall
$$E_{T}(A_t) = \{(p, q) : q \in \mathrm{nb}_t(p)\}, \qquad E_{T_M}(A_t) = \{(p, q) : q \in \mathrm{nb}_t(p) \lor \mathrm{Msgs}_t(p, q) > 0 \lor \mathrm{add}_t(p) = q\}.$$
Note $\mathrm{findLin}(p, y) = \{(j, k) : j, k \in y,\; j < k,\; (k < p \lor p < j)\}$ (cf. p. 19:7; the paper's prose confirms both elements lie on the same side of $p$).

The six transition types of Corollary 14 are:
- **(S1 — Keep-alive at $p$):** when $\mathrm{findLin}(p, \mathrm{nb}_t(p)) = \emptyset$, add $(j, p)$ to $\mathrm{Msgs}$ for each $j \in \mathrm{nb}_t(p)$.
- **(S2 — Left linearization at $p$ on $(j, k)$):** when $j, k \in \mathrm{nb}_t(p)$ and $j < k < p$, replace $\mathrm{nb}(p)$ by $\mathrm{nb}_t(p) \setminus \{j\}$ and add one copy of $(j, k)$ to $\mathrm{Msgs}$.
- **(S3 — Right linearization at $p$ on $(j, k)$):** when $j, k \in \mathrm{nb}_t(p)$ and $p < j < k$, replace $\mathrm{nb}(p)$ by $\mathrm{nb}_t(p) \setminus \{k\}$ and add one copy of $(k, j)$ to $\mathrm{Msgs}$.
- **(S4 — Unreachable else branch):** $A_{t+1} = A_t$. (By the definition of $\mathrm{findLin}$, every $(j, k) \in \mathrm{findLin}(p, y)$ satisfies either $j < k < p$ or $p < j < k$, so (S4) never fires.)
- **(S5 — Receive $(p, q)$):** when $p \in P_t$ and $\mathrm{Msgs}_t(p, q) > 0$, move $p$ to $P'$, decrement $\mathrm{Msgs}(p, q)$ by $1$, and set $\mathrm{add}(p) = q$.
- **(S6 — Add $(p, q)$):** when $p \in P_t'$ and $\mathrm{add}_t(p) = q$, move $p$ to $P$, clear $\mathrm{add}(p)$, and replace $\mathrm{nb}(p)$ by $\mathrm{nb}_t(p) \cup \{q\}$.

Notice that for every $p \in P$, the subprocess $\mathrm{Alg}_{\mathrm{match}}(p)$ is enabled in every configuration $A_t$ (since both $\mathrm{Alg}(p, \cdot)$ and $\mathrm{Alg}'(p, \cdot, \cdot)$ contain $\mathrm{nb}_p(\cdot)$ and $\mathrm{Alg}_{\mathrm{match}}(p)$ concurrently; cf. companion thesis Lemma 3, PDF p. 46), and once $p \in P_t'$ with $\mathrm{add}_t(p) = q$, the subprocess $\mathrm{Alg}_{\mathrm{add}}(p, q)$ stays enabled until it executes (S6) (since no other step modifies $P_t'$ or $\mathrm{add}_t(p)$). Thus:

**Fact 0 (Delivery to neighborhood).** If at step $t$ we have $(p, q) \in E_{T_M}(A_t)$, then there exists a finite step $t' \ge t$ such that $q \in \mathrm{nb}_{t'}(p)$.

*Proof.* If $q \in \mathrm{nb}_t(p)$, take $t' = t$. If $\mathrm{add}_t(p) = q$ (so $p \in P_t'$), $\mathrm{Alg}_{\mathrm{add}}(p, q)$ stays continuously enabled until it fires (S6) at some finite step $t_1 \ge t$ (by Fairness), yielding $q \in \mathrm{nb}_{t_1+1}(p)$. If $\mathrm{Msgs}_t(p, q) > 0$, by No Message Loss this message instance is received via (S5) at some finite step $t_0 \ge t$, yielding $p \in P'_{t_0+1}$ and $\mathrm{add}_{t_0+1}(p) = q$, and the previous case then yields $q \in \mathrm{nb}_{t'}(p)$ for some finite $t' \ge t_0 + 1$. $\square$

**Fact 1 (Loop-freeness invariant).** For every $t \ge 0$ and $p \in P$, $(p, p) \notin E_{T_M}(A_t)$.

*Proof.* Holds at $t = 0$ by hypothesis. By induction on $t$: (S1) emits $(j, p)$ with $j \in \mathrm{nb}_t(p)$, so $j \neq p$; (S2) emits $(j, k)$ with $j < k$, so $j \neq k$; (S3) emits $(k, j)$ with $j < k$, so $k \neq j$; (S4) leaves $A_t$ unchanged; (S5) and (S6) preserve $E_{T_M}(A_t)$. $\square$

*(Remark: in Corollary 14, every transition also preserves connectivity of $U_M(A_t)$ by Lemma 17 of the paper.)*

---

## Step 1: Monotonicity and Stabilization of Nearest Neighbors

For every $t \ge 0$ and $p \in \{1, \dots, n\}$, define
$$\ell_t(p) := \max\bigl(\{q \in \{1, \dots, n\} : q < p \land (p, q) \in E_{T_M}(A_t)\} \cup \{0\}\bigr),$$
$$r_t(p) := \min\bigl(\{q \in \{1, \dots, n\} : q > p \land (p, q) \in E_{T_M}(A_t)\} \cup \{n+1\}\bigr).$$

**Lemma 1 (Monotonicity).** For every $t \ge 0$ and every $p \in \{1, \dots, n\}$,
$$\ell_t(p) \le \ell_{t+1}(p) \qquad \text{and} \qquad r_t(p) \ge r_{t+1}(p).$$

*Proof.* Check all six transition types for $A_t \to A_{t+1}$:
- **(S1):** $E_{T_M}(A_t) \subseteq E_{T_M}(A_{t+1})$, so the maximum can only increase and the minimum can only decrease.
- **(S2 at $x$ on $(j, k)$ with $j < k < x$):** The only pair that may leave $E_{T_M}$ is $(x, j)$, and $(j, k)$ is added to $E_{T_M}$.
  - For $p = x$: since $k \in \mathrm{nb}_t(x)$, we also have $k \in \mathrm{nb}_{t+1}(x)$ and hence $(x, k) \in E_{T_M}(A_{t+1})$. Since $j < k < x$, we have $\ell_{t+1}(x) \ge k > j$. Any $q < x$ in $E_{T_M}(A_t)$ with $q \neq j$ remains in $E_{T_M}(A_{t+1})$, so $\ell_{t+1}(x) \ge \max(\ell_t(x), k) \ge \ell_t(x)$. Meanwhile $\{q > x : (x, q) \in E_{T_M}\}$ is unchanged, so $r_{t+1}(x) = r_t(x)$.
  - For $p = j$: adding $(j, k)$ with $k > j$ cannot increase $r(j)$ and leaves $\ell(j)$ unchanged. (Notice $x \neq j$ since $j < x$.)
  - For all other $p$: both sets are unchanged.
- **(S3 at $x$ on $(j, k)$ with $x < j < k$):** Symmetric to (S2). The only pair that may leave $E_{T_M}$ is $(x, k)$, and $(k, j)$ is added to $E_{T_M}$.
  - For $p = x$: $j \in \mathrm{nb}_{t+1}(x)$ with $x < j < k$, so $r_{t+1}(x) \le j < k$; all other $q > x$ remain, so $r_{t+1}(x) \le r_t(x)$, while $\ell_{t+1}(x) = \ell_t(x)$.
  - For $p = k$: adding $(k, j)$ with $j < k$ cannot decrease $\ell(k)$ and leaves $r(k)$ unchanged.
  - For all other $p$: both sets are unchanged.
- **(S4), (S5), (S6):** $E_{T_M}(A_{t+1}) = E_{T_M}(A_t)$, so $\ell$ and $r$ are unchanged. $\square$

Since $\ell_t(p) \in \{0, \dots, p-1\}$ and $r_t(p) \in \{p+1, \dots, n+1\}$ take finitely many values and $P$ is finite, there exists a finite step $T_0 \ge 0$ and constants $\ell^*(p) \in \{0, \dots, p-1\}$, $r^*(p) \in \{p+1, \dots, n+1\}$ such that
$$\ell_t(p) = \ell^*(p) \quad \text{and} \quad r_t(p) = r^*(p) \qquad \text{for all } p \in P \text{ and all } t \ge T_0.$$

**Lemma 2 (Permanence of nearest neighbors).** For every $p \in P$:
1. If $\ell^*(p) \ge 1$, there exists $t_p^L \ge T_0$ such that $\ell^*(p) \in \mathrm{nb}_t(p)$ for all $t \ge t_p^L$.
2. If $r^*(p) \le n$, there exists $t_p^R \ge T_0$ such that $r^*(p) \in \mathrm{nb}_t(p)$ for all $t \ge t_p^R$.

*Proof.* We prove (2); (1) is symmetric. Since $r_{T_0}(p) = r^*(p) \le n$, we have $(p, r^*(p)) \in E_{T_M}(A_{T_0})$. By Fact 0, there exists $t_p^R \ge T_0$ with $r^*(p) \in \mathrm{nb}_{t_p^R}(p)$. Suppose for contradiction that $r^*(p)$ is removed from $\mathrm{nb}(p)$ at some earliest step $t \ge t_p^R$. The only transition removing an element $k > p$ from $\mathrm{nb}(p)$ is (S3) at $p$ on some $(j, k)$ with $p < j < k = r^*(p)$ and $j \in \mathrm{nb}_t(p)$. Then $(p, j) \in E_{T_M}(A_t)$ with $p < j < r^*(p)$, implying $r_t(p) \le j < r^*(p)$, contradicting $t \ge T_0$. $\square$

---

## Step 2: Only Finitely Many Linearization Steps Occur

**Proposition 1.** In the execution $A_0 \to A_1 \to A_2 \to \cdots$, only finitely many steps are of type (S2) or (S3).

*Proof.* Suppose for contradiction that infinitely many steps of type (S2) or (S3) occur. Since $P \times P$ is finite, the set of ordered pairs $(u, v) \in P \times P$ such that $u$ executes infinitely many linearization steps removing $v$ from $\mathrm{nb}(u)$ is non-empty. Choose such a pair $(u, v)$ maximizing $|u - v|$.

**Case 1: $v < u$.** Then $u$ executes (S2) removing $v$ infinitely often. Pick any such step $t_1 \ge T_0$, with pair $(v, k)$ where $v < k < u$. After this step, $(v, k) \in \mathrm{Msgs}_{t_1+1} \subseteq E_{T_M}(A_{t_1+1})$ with $v < k < u$, so
$$r^*(v) = r_{t_1+1}(v) \le k < u.$$
In particular, $r^*(v) \le n$. By Lemma 2(2), there exists $t_2 \ge T_0$ such that $r^*(v) \in \mathrm{nb}_t(v)$ for all $t \ge t_2$.

We claim that for all $t \ge t_2$, no transition (S1) at $v$ ever adds $(u, v)$ to $\mathrm{Msgs}$. Indeed, (S1) at $v$ adds $(u, v)$ only when $u \in \mathrm{nb}_t(v)$ and $\mathrm{findLin}(v, \mathrm{nb}_t(v)) = \emptyset$. However, if $u \in \mathrm{nb}_t(v)$ for $t \ge t_2$, then both $r^*(v)$ and $u$ belong to $\mathrm{nb}_t(v)$ with $v < r^*(v) < u$, so $(r^*(v), u) \in \mathrm{findLin}(v, \mathrm{nb}_t(v)) \neq \emptyset$, a contradiction.

Now define, for $t \ge t_2$, the non-negative integer count
$$\Phi(t) := \mathrm{Msgs}_t(u, v) + \mathbf{1}[\mathrm{add}_t(u) = v] + \mathbf{1}[v \in \mathrm{nb}_t(u)].$$
Inspect $\Delta\Phi(t) = \Phi(t+1) - \Phi(t)$ across all transitions $A_t \to A_{t+1}$ for $t \ge t_2$:
- Any step that does not add $(u, v)$ to $\mathrm{Msgs}$ has $\Delta\Phi(t) \le 0$: (S5) on $(u, v)$ moves $1$ from $\mathrm{Msgs}(u, v)$ to $\mathbf{1}[\mathrm{add}(u)=v]$ ($\Delta\Phi = 0$); (S6) adding $v$ to $\mathrm{nb}(u)$ decrements $\mathbf{1}[\mathrm{add}(u)=v]$ by $1$ and increments $\mathbf{1}[v \in \mathrm{nb}(u)]$ by $0$ or $1$ ($\Delta\Phi \in \{-1, 0\}$); (S2) at $u$ removing $v$ decrements $\mathbf{1}[v \in \mathrm{nb}(u)]$ by $1$ and emits $(v, k)$ with $v < k$, which differs from $(u, v)$ since $u > v$ ($\Delta\Phi = -1$); all other steps leave $\Phi$ unchanged (or decrement $\mathbf{1}[v \in \mathrm{nb}(u)]$ if $v$ is removed without adding $(u, v)$).
- Moreover, $\Phi(t_2)$ is finite and $\Phi(t) \ge 0$ for all $t \ge t_2$.
- Since $\Delta\Phi(t) = -1$ occurs infinitely often (at every (S2) step of $u$ removing $v$ with $t \ge t_2$), transitions adding $(u, v)$ to $\mathrm{Msgs}$ must occur infinitely often at steps $t \ge t_2$.

Which transitions in Corollary 14 add $(u, v)$ to $\mathrm{Msgs}$ at $t \ge t_2$?
- (S1): can add $(u, v)$ only via keep-alive at $v$, which we proved impossible for $t \ge t_2$.
- (S2 at $z$ on $(j, k)$ with $j < k < z$): adds $(j, k)$ with $j < k$, impossible since $u > v$.
- (S3 at $z$ on $(j, k)$ with $z < j < k$): adds $(k, j)$ and removes $k$ from $\mathrm{nb}(z)$. Matching $(k, j) = (u, v)$ forces $k = u$, $j = v$, $z < v < u$, and $z$ executes (S3) removing $u$ from $\mathrm{nb}(z)$.
- (S4), (S5), (S6): add no messages to $\mathrm{Msgs}$.

Since $P$ is finite, by the pigeonhole principle there exists $z \in P$ with $z < v < u$ that executes (S3) removing $u$ from $\mathrm{nb}(z)$ infinitely often. But $|z - u| = u - z > u - v = |u - v|$, contradicting the maximality of $|u - v|$.

**Case 2: $u < v$.** Completely symmetric. Then $u$ executes (S3) removing $v$ infinitely often. At some such step $t_1 \ge T_0$ with pair $(j, v)$ ($u < j < v$), $u$ adds $(v, j)$ to $\mathrm{Msgs}$, giving $\ell^*(v) = \ell_{t_1+1}(v) \ge j > u$ (so $\ell^*(v) \ge 1$). By Lemma 2(1), there exists $t_2 \ge T_0$ such that $\ell^*(v) \in \mathrm{nb}_t(v)$ for all $t \ge t_2$. For $t \ge t_2$, $v$ can never emit $(u, v)$ via (S1) (if $u \in \mathrm{nb}_t(v)$, then $(u, \ell^*(v)) \in \mathrm{findLin}(v, \mathrm{nb}_t(v)) \neq \emptyset$). By the exact same $\Phi(t)$ argument (note (S3) at $u$ emits $(v, j) \neq (u, v)$ since $u < v$), transitions adding $(u, v)$ to $\mathrm{Msgs}$ must occur infinitely often at $t \ge t_2$. The only such transition is (S2) at some $z$ on $(u, v)$ with $u < v < z$, which removes $u$ from $\mathrm{nb}(z)$. By pigeonhole, some $z > v$ removes $u$ from $\mathrm{nb}(z)$ infinitely often, giving $|z - u| = z - u > v - u = |u - v|$, contradicting maximality. $\square$

---

## Step 3: Stabilization to $G_{\mathrm{LIN}}$

By Proposition 1, there exists a finite step $T_{\mathrm{fin}} \ge 0$ such that NO step $t \ge T_{\mathrm{fin}}$ is of type (S2) or (S3) (and (S4) never fires).

1. **Stabilization of neighborhoods.** For all $t \ge T_{\mathrm{fin}}$ and all $p \in P$, no element is ever removed from $\mathrm{nb}(p)$, so $\mathrm{nb}_t(p) \subseteq \mathrm{nb}_{t+1}(p) \subseteq P$. Since $P$ is finite, there exists $T \ge T_{\mathrm{fin}}$ and fixed sets $\mathrm{nb}^*(p) \subseteq P$ such that
   $$\mathrm{nb}_t(p) = \mathrm{nb}^*(p) \qquad \text{for all } p \in P \text{ and all } t \ge T.$$

2. **Equality of $T(A_T)$ and $T_M(A_T)$.** Clearly $E_T(A_T) \subseteq E_{T_M}(A_T)$. Conversely, for any $(p, q) \in E_{T_M}(A_T)$, Fact 0 yields $t' \ge T$ with $q \in \mathrm{nb}_{t'}(p) = \mathrm{nb}^*(p)$, so $(p, q) \in E_T(A_T)$. Hence $T(A_T) = T_M(A_T)$, and consequently $U(A_T) = U_M(A_T)$, which is **connected** by Lemma 17 (since $U_M(A_0)$ is connected).

3. **No enabled linearization steps and symmetry.** Fix any $p \in P$. Since $\mathrm{Alg}_{\mathrm{match}}(p)$ is enabled in every configuration $A_t$ ($t \ge T$), by Fairness it executes at some finite step $t_p \ge T$. Since $t_p \ge T_{\mathrm{fin}}$, this step must be (S1), so:
   - $\mathrm{findLin}(p, \mathrm{nb}^*(p)) = \emptyset$, which means
     $$|\{q \in \mathrm{nb}^*(p) : q < p\}| \le 1 \qquad \text{and} \qquad |\{q \in \mathrm{nb}^*(p) : q > p\}| \le 1;$$
   - for every $q \in \mathrm{nb}^*(p)$, the message $(q, p)$ is added to $\mathrm{Msgs}_{t_p+1} \subseteq E_{T_M}(A_{t_p+1})$, so by Fact 0 there exists $t' \ge t_p + 1 > T$ with $p \in \mathrm{nb}_{t'}(q) = \mathrm{nb}^*(q)$.

   Thus $\mathrm{nb}^*$ is symmetric: $q \in \mathrm{nb}^*(p) \iff p \in \mathrm{nb}^*(q)$.

4. **Identification with $G_{\mathrm{LIN}}$.** Consider the graph $G = (\{1, \dots, n\}, E_T(A_T))$. It is loop-free (Fact 1), symmetric (item 3), and connected (item 2), and every vertex $a \in \{1, \dots, n\}$ has at most one neighbor $< a$ and at most one neighbor $> a$ (item 3).
   - If $n = 1$, loop-freeness gives $E_T(A_T) = \emptyset = E(G_{\mathrm{LIN}})$.
   - If $n \ge 2$, construct a strictly increasing sequence $a_1 < a_2 < \cdots < a_m$ in $\{1, \dots, n\}$ by setting $a_1 = 1$, and while $a_k$ has a neighbor $> a_k$ in $G$, letting $a_{k+1}$ be that unique neighbor. Because $a_1 < a_2 < \cdots \le n$, the process terminates at some $m \le n$.
     - Set $S = \{a_1, \dots, a_m\}$.
     - $a_1 = 1$ has no neighbor $< a_1$, and its unique neighbor $> a_1$ (if any) is $a_2 \in S$.
     - For $1 < k < m$: by symmetry, $a_{k-1} < a_k$ is a neighbor of $a_k$, hence the unique neighbor $< a_k$; by construction, $a_{k+1}$ is the unique neighbor $> a_k$. Both lie in $S$.
     - For $k = m$: if $m > 1$, $a_{m-1} \in S$ is the unique neighbor $< a_m$; by termination, $a_m$ has no neighbor $> a_m$.
     - Therefore no edge of $G$ leaves $S$. Since $S \neq \emptyset$ and $G$ is connected, $S = \{1, \dots, n\}$.
     - Since $a_1 < a_2 < \cdots < a_m$ strictly increases over $\{1, \dots, n\}$, we have $m = n$ and $a_k = k$ for every $k \in \{1, \dots, n\}$.
     - Hence the neighborhood of each $k \in \{1, \dots, n\}$ is exactly $\{k - 1, k + 1\} \cap \{1, \dots, n\}$, i.e., $T(A_T) = G_{\mathrm{LIN}}$.

Combining items 2 and 4 gives $T(A_T) = T_M(A_T) = G_{\mathrm{LIN}}$, so $A_T$ is a correct configuration (Definition 18), and by Theorem 26 every configuration reachable from $A_T$ remains correct (so $A_T$ is safe in the sense of Definition 1). This proves strong convergence in full generality. $\square$
