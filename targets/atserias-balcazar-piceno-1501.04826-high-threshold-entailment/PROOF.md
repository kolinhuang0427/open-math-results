# Polynomial-Time Decision of High-Threshold Relative Entailment and Refutation of Properness from (a)–(c)

**Target:** `targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment`
**Source:** Albert Atserias, José L. Balcázar, and Marie Ely Piceno, *"Relative Entailment Among Probabilistic Implications"*, *Logical Methods in Computer Science* **15**(1:10), 2019 (`doi:10.23638/LMCS-15(1:10)2019`, `lmcs:3791`, `arXiv:1501.04826v5`, `journal_revision_with_bib.tex` L3060–3105; precursor *LICS 2015*, pp. 621–632, `doi:10.1109/LICS.2015.63`).

---

## Summary of Results

We completely settle both open questions posed in §Closing remarks (`L3067–3104`) of Atserias–Balcázar–Piceno (2019) for the high-threshold regime $\gamma \in (0, 1)$, $\gamma \ge (k - 1)/k$ (with $k \ge 1$; note $\gamma = 0$ is trivially always true and $\gamma = 1$ is classical Horn entailment):

1. **Question 1 (`L3067–3094`, *P vs. NP-hard*): SOLVED — in $\mathsf{P}$.**
   There is a deterministic strongly polynomial-time algorithm running in $O(k^2 s)$ time (where $s$ is the input size, independent of the bit-length of $\gamma$) that decides whether
   $$\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0.$$
   Moreover, whenever $Y_0 \not\subseteq \overline{X_0}$ and the answer is `YES`, the algorithm outputs the **unique inclusion-maximum** non-empty witness set $S^* \subseteq [k]$ satisfying Theorem `th:mainHGnew`(3)(a)–(c).
2. **Question 2 (`L3096–3104`, *do (a)–(c) alone guarantee proper entailment?*): SOLVED — NO** (confirming the authors' suspicion).
   We exhibit explicit counterexamples with $\mathcal{B} = \emptyset$, $Y_0 \not\subseteq \overline{X_0}$, and distinct rules with pairwise disjoint non-empty antecedents and consequents: both a minimal $k = 2$, $\gamma = 1/2$ witness and a $k = 3$, $\gamma = 2/3$ witness in which no singleton entails the conclusion.
3. **Corollary (Proper entailment is also in $\mathsf{P}$).**
   Despite Question 2 having a negative answer, checking whether $\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0$ holds *properly* (for any $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$) is also in $\mathsf{P}$, in $O(k^3 s)$ time, via $k + 1$ calls to Algorithm 1.

**Non-claims / Scope.** We do not address the intervening threshold regime $0 < \gamma < (k - 1)/k$ (for $k \ge 3$), nor the complexity of computing the critical threshold $\gamma_c$ for arbitrary instances. Note that Theorem 1 uses Theorem `th:mainHGnew` (`(1) ⇔ (3)`) from Atserias–Balcázar–Piceno (2019); we also include a self-contained verification of the `(3) ⇒ (1)` dual-LP direction (in Remark 1) and verify our proof relies on no unproved assertions beyond Theorem `th:mainHGnew`.

---

## Definitions and Known Characterization

Let $U = [n]$ be a finite set of $n$ attributes, $\mathcal{B}$ a finite set of classical implications $A \Rightarrow B$ ($A, B \subseteq U$), and $X_0 \to Y_0, X_1 \to Y_1, \ldots, X_k \to Y_k$ ($k \ge 1$) partial implications ($X_i, Y_i \subseteq U$). We write $XY$ for $X \cup Y$.

- For any set of classical implications $\mathcal{H}$ over $U$ and any seed $S \subseteq U$, let $\mathrm{cl}_{\mathcal{H}}(S)$ denote the least superset of $S$ closed under all implications in $\mathcal{H}$ (i.e., $A \subseteq \mathrm{cl}_{\mathcal{H}}(S) \implies B \subseteq \mathrm{cl}_{\mathcal{H}}(S)$ for every $(A \Rightarrow B) \in \mathcal{H}$). We abbreviate $\overline{S} := \mathrm{cl}_{\mathcal{B}}(S)$.
- Note that $\mathrm{cl}_{\mathcal{H}}(\cdot)$ is extensive ($S \subseteq \mathrm{cl}_{\mathcal{H}}(S)$), monotone ($S \subseteq T \implies \mathrm{cl}_{\mathcal{H}}(S) \subseteq \mathrm{cl}_{\mathcal{H}}(T)$ and $\mathcal{H} \subseteq \mathcal{H}' \implies \mathrm{cl}_{\mathcal{H}}(S) \subseteq \mathrm{cl}_{\mathcal{H}'}(S)$), and idempotent ($\mathrm{cl}_{\mathcal{H}}(\mathrm{cl}_{\mathcal{H}}(S)) = \mathrm{cl}_{\mathcal{H}}(S)$).
- For any index set $L \subseteq [k]$, write $\mathcal{H}(L) := \mathcal{B} \cup \{X_i \Rightarrow Y_i : i \in L\}$ and $U_L := \bigcup_{i \in L} (X_i \cup Y_i)$.
- A set $\{X_i \to Y_i : i \in L\}$ **enforces homogeneity for $\mathcal{B}$** if for every $\mathcal{B}$-closed set $Z = \overline{Z} \subseteq U$:
  $$\bigl(\forall i \in L,\; X_i \not\subseteq Z \text{ or } X_i Y_i \subseteq Z\bigr) \implies \bigl(\forall i \in L,\; X_i \not\subseteq Z\bigr) \text{ or } \bigl(\forall i \in L,\; X_i Y_i \subseteq Z\bigr).$$
- **Theorem (`th:mainHGnew`, Atserias–Balcázar–Piceno 2019, `L2141–2164`).** For any $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$ ($k \ge 1$), $\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0$ holds if and only if either $Y_0 \subseteq \overline{X_0}$, or there exists a non-empty $L \subseteq [k]$ such that:
  - **(a)** $\{X_i \to Y_i : i \in L\}$ enforces homogeneity for $\mathcal{B}$;
  - **(b)** $\bigcup_{i \in L} X_i \subseteq \overline{X_0} \subseteq \overline{U_L}$;
  - **(c)** $Y_0 \subseteq \bigcap_{i \in L} \overline{X_0 Y_i}$.

  *(Note: For any subset $L \subseteq [k]$ and $\gamma \in (0, 1)$, if $\mathcal{B}, \{X_i \to Y_i : i \in L\} \models_\gamma X_0 \to Y_0$ holds and no proper subset $L' \subsetneq L$ satisfies the same entailment, the entailment is said to hold **properly**.)*

---

## Lemma 1 (Linear-Time Horn Closure)

Let $s_{\mathcal{H}} := n + \sum_{(A \Rightarrow B) \in \mathcal{H}} (|A| + |B|)$. Given $\mathcal{H}$ and $S \subseteq U$, $\mathrm{cl}_{\mathcal{H}}(S)$ can be computed deterministically in $O(s_{\mathcal{H}})$ time.

**Proof.** Deduplicate each rule's antecedent $A_h$ and consequent $B_h$ (and $S$) in $O(s_{\mathcal{H}})$ time using a Boolean marker array indexed by $[n]$ (resetting only touched entries). Maintain a Boolean array $\mathrm{in}[a]$ (initially `false`), a FIFO queue $Q$ (initially empty), for each $a \in [n]$ the incidence list $\mathrm{occ}[a] = \{h \in \mathcal{H} : a \in A_h\}$, and for each $h \in \mathcal{H}$ an integer counter $\mathrm{rem}[h] = |A_h|$.

Define `enqueue(a)`: if `not in[a]`, set `in[a] := true` and push $a$ onto $Q$. First call `enqueue(a)` for every $a \in S$, and for every $h \in \mathcal{H}$ with $\mathrm{rem}[h] = 0$, call `enqueue(b)` for every $b \in B_h$. While $Q$ is non-empty, pop $a$ from $Q$; for each $h \in \mathrm{occ}[a]$, decrement $\mathrm{rem}[h]$ by $1$, and if $\mathrm{rem}[h] = 0$, call `enqueue(b)` for every $b \in B_h$. Return $C := \{a \in [n] : \mathrm{in}[a] = \mathrm{true}\}$.

- *Correctness:* Let $P$ be the set of attributes popped from $Q$; at termination $P = C$. For every $h \in \mathcal{H}$, $\mathrm{rem}[h] = |A_h \setminus P|$ is an invariant (since each $a \in A_h$ is pushed and popped at most once and $A_h$ is duplicate-free). At termination, if $A_h \subseteq C = P$, then $\mathrm{rem}[h] = 0$, so every $b \in B_h$ was enqueued and lies in $C$. Also $S \subseteq C$, so $C$ is $\mathcal{H}$-closed and contains $S$, hence $\mathrm{cl}_{\mathcal{H}}(S) \subseteq C$. Conversely, by induction on the order in which elements are enqueued, every element enqueued from $S$ lies in $\mathrm{cl}_{\mathcal{H}}(S)$, and whenever $\mathrm{rem}[h]$ reaches $0$, every element of $A_h$ has already been popped (hence lies in $\mathrm{cl}_{\mathcal{H}}(S)$ by IH), so every $b \in B_h$ lies in $\mathrm{cl}_{\mathcal{H}}(S)$. Thus $C = \mathrm{cl}_{\mathcal{H}}(S)$.
- *Runtime:* Each element of $[n]$ is pushed and popped at most once, so each incidence entry $(a, h)$ with $a \in A_h$ is processed at most once, and each rule $h$ has $\mathrm{rem}[h]$ hit $0$ at most once (so $B_h$ is scanned at most once). Total time is $O(n + \sum_{h \in \mathcal{H}} (|A_h| + |B_h|)) = O(s_{\mathcal{H}})$. $\square$

---

## Theorem 1 (Resolution of Question 1: Strongly Polynomial-Time Algorithm)

Let $s := n + |X_0| + |Y_0| + \sum_{(A \Rightarrow B) \in \mathcal{B}} (|A| + |B|) + \sum_{i=1}^k (|X_i| + |Y_i|)$ be the input size. Consider **Algorithm 1** on input $(\mathcal{B}, X_0 \to Y_0, \{X_i \to Y_i : i \in [k]\})$:

1. Compute $C_0 := \overline{X_0}$. If $Y_0 \subseteq C_0$, return **`YES`** (with witness $L = \emptyset$).
2. Set
   $$S_0 := \bigl\{i \in [k] : X_i \subseteq C_0 \text{ and } Y_0 \subseteq \overline{X_0 \cup Y_i}\bigr\}.$$
3. For $r = 0, 1, 2, \ldots$, set
   $$S_{r+1} := \bigl\{j \in S_r : X_0 \subseteq \mathrm{cl}_{\mathcal{H}(S_r)}(X_j)\bigr\}.$$
   Stop at the first $r$ with $S_{r+1} = S_r$, and define $S^* := S_r$.
4. If $S^* \neq \emptyset$ and $X_0 \subseteq \overline{U_{S^*}}$, return **`YES`** (with witness $L = S^*$); otherwise return **`NO`**.

**Claims:**
1. *(Correctness)* Algorithm 1 returns `YES` if and only if condition (3) of Theorem `th:mainHGnew` holds; hence, for every $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$ ($k \ge 1$), it decides $\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0$.
2. *(Maximum witness)* When $Y_0 \not\subseteq \overline{X_0}$, every non-empty $L \subseteq [k]$ satisfying conditions (a)–(c) obeys $L \subseteq S^*$; and if Algorithm 1 returns `YES`, then $S^*$ itself satisfies conditions (a)–(c).
3. *(Runtime)* Algorithm 1 terminates in $O(k^2 s)$ time (independent of $\gamma$).

**Proof.**

If $Y_0 \subseteq \overline{X_0}$, Step 1 returns `YES` immediately, matching Theorem `th:mainHGnew`(3). Assume from now on that $Y_0 \not\subseteq \overline{X_0}$.

**Proof of Claim 2 (and Claim 1).**

*($\Leftarrow$: Completeness.)* Suppose $L \subseteq [k]$ is any non-empty set satisfying (a), (b), and (c).
- From (b), $X_i \subseteq \bigcup_{m \in L} X_m \subseteq \overline{X_0} = C_0$ for every $i \in L$. From (c), $Y_0 \subseteq \bigcap_{m \in L} \overline{X_0 Y_m} \subseteq \overline{X_0 Y_i}$ for every $i \in L$. Hence $L \subseteq S_0$.
- We show $L \subseteq S_r$ for all $r \ge 0$ by induction on $r$. The base case $r = 0$ is proved above. Assume $L \subseteq S_r$, and let $j \in L$.
  Let $Z := \mathrm{cl}_{\mathcal{H}(L)}(X_j)$. Since $\mathcal{B} \subseteq \mathcal{H}(L)$, $Z$ is $\mathcal{B}$-closed ($Z = \overline{Z}$). Since $Z$ is closed under $X_i \Rightarrow Y_i$ for every $i \in L$, every $i \in L$ satisfies either $X_i \not\subseteq Z$ or $X_i Y_i \subseteq Z$. Moreover $X_j \subseteq Z$, so it is false that $X_i \not\subseteq Z$ for all $i \in L$. By condition (a) (enforcing homogeneity for $\mathcal{B}$), it follows that $X_i Y_i \subseteq Z$ for all $i \in L$, i.e., $U_L \subseteq Z$.
  Because $Z = \overline{Z}$, monotonicity of $\overline{\,\cdot\,}$ and condition (b) yield
  $$X_0 \subseteq \overline{X_0} \subseteq \overline{U_L} \subseteq \overline{Z} = Z = \mathrm{cl}_{\mathcal{H}(L)}(X_j).$$
  Since $L \subseteq S_r$, we have $\mathcal{H}(L) \subseteq \mathcal{H}(S_r)$, so monotonicity gives $X_0 \subseteq \mathrm{cl}_{\mathcal{H}(S_r)}(X_j)$. Therefore $j \in S_{r+1}$. As $j \in L$ was arbitrary, $L \subseteq S_{r+1}$.
- By induction, $L \subseteq S^*$. Since $L \neq \emptyset$, we have $S^* \neq \emptyset$. Since $U_L \subseteq U_{S^*}$, monotonicity and (b) give $X_0 \subseteq \overline{X_0} \subseteq \overline{U_L} \subseteq \overline{U_{S^*}}$. Thus Step 4 returns `YES`.

*($\Rightarrow$: Soundness.)* Suppose Step 4 returns `YES`, so $S^* \neq \emptyset$ and $X_0 \subseteq \overline{U_{S^*}}$. We verify conditions (a)–(c) for $L := S^*$:
- **(b):** Since $S^* \subseteq S_0$, every $i \in S^*$ satisfies $X_i \subseteq C_0 = \overline{X_0}$, so $\bigcup_{i \in S^*} X_i \subseteq \overline{X_0}$. And from $X_0 \subseteq \overline{U_{S^*}}$, monotonicity and idempotency of $\overline{\,\cdot\,}$ give $\overline{X_0} \subseteq \overline{\overline{U_{S^*}}} = \overline{U_{S^*}}$.
- **(c):** Since $S^* \subseteq S_0$, every $i \in S^*$ satisfies $Y_0 \subseteq \overline{X_0 Y_i}$, hence $Y_0 \subseteq \bigcap_{i \in S^*} \overline{X_0 Y_i}$.
- **(a):** Let $Z = \overline{Z} \subseteq U$ be any $\mathcal{B}$-closed set such that for all $i \in S^*$, either $X_i \not\subseteq Z$ or $X_i Y_i \subseteq Z$ (i.e., $Z$ is $\mathcal{H}(S^*)$-closed). If $X_i \not\subseteq Z$ for all $i \in S^*$, homogeneity holds. Otherwise, pick some $j \in S^*$ with $X_j \subseteq Z$. Since $Z$ is $\mathcal{H}(S^*)$-closed, $\mathrm{cl}_{\mathcal{H}(S^*)}(X_j) \subseteq Z$. Because $S^*$ is a fixed point of Step 3 ($S_{r+1} = S_r = S^*$), we have $X_0 \subseteq \mathrm{cl}_{\mathcal{H}(S^*)}(X_j) \subseteq Z$. Since $Z = \overline{Z}$, it follows that $C_0 = \overline{X_0} \subseteq Z$. Since $S^* \subseteq S_0$, every $i \in S^*$ satisfies $X_i \subseteq C_0 \subseteq Z$. Because $Z$ is closed under $X_i \Rightarrow Y_i$ for every $i \in S^*$, this forces $X_i Y_i \subseteq Z$ for all $i \in S^*$. Hence $S^*$ enforces homogeneity for $\mathcal{B}$.

This proves Claims 1 and 2 (via Theorem `th:mainHGnew`).

*(Remark on edge cases.)* If $X_0 \subseteq \overline{\emptyset}$ and $Y_0 \not\subseteq \overline{\emptyset}$, then $S_0 = \{i \in [k] : X_i \subseteq \overline{\emptyset},\; Y_0 \subseteq \overline{X_0 Y_i}\}$, every $j \in S_0$ trivially satisfies $X_0 \subseteq \overline{\emptyset} \subseteq \mathrm{cl}_{\mathcal{H}(S_0)}(X_j)$ so $S^* = S_0$, and $X_0 \subseteq \overline{\emptyset} \subseteq \overline{U_{S^*}}$ holds whenever $S^* \neq \emptyset$ — matching Proposition `prop:emptyantec` of Atserias–Balcázar–Piceno (2019). If $k = 0$, the premise set is empty and entailment reduces to $Y_0 \subseteq \overline{X_0}$ in $O(s)$ time. If $\gamma = 1$, entailment reduces to $Y_0 \subseteq \mathrm{cl}_{\mathcal{H}([k])}(X_0)$ in $O(s)$ time.

**Proof of Claim 3 (Runtime).**
- Step 1 runs one call to Lemma 1 on $\mathcal{B}$: $O(s)$ time.
- Step 2 tests $X_i \subseteq C_0$ for all $i \in [k]$ in $O(s)$ total time (using a Boolean marker array for $C_0$), and computes $\overline{X_0 \cup Y_i}$ for each $i \in [k]$ via $k$ calls to Lemma 1: $O(k s)$ time.
- Step 3 satisfies $S_0 \supseteq S_1 \supseteq \cdots$, and strictly shrinks $|S_r|$ at every iteration before stopping. Since $|S_0| \le k$, Step 3 executes at most $k + 1$ iterations. Each iteration makes $|S_r| \le k$ calls to Lemma 1 on $\mathcal{H}(S_r)$ (whose size is at most $s$), plus $O(s)$ subset checks. Hence Step 3 takes $O(k^2 s)$ time.
- Step 4 computes $\overline{U_{S^*}}$ via one call to Lemma 1: $O(s)$ time.

Total time is $O(k^2 s)$. $\square$

---

## Remark 1 (Self-Contained Check of Theorem `th:mainHGnew`, `(3) ⇒ (1)`)

To confirm that Algorithm 1's `YES` witnesses directly satisfy the dual-LP system of Theorem `th:mainLP` (and hence semantic entailment for all datasets), let $L = S^* \neq \emptyset$ with $\ell = |L| \le k$, and set $\lambda_i = 1/\ell$ for $i \in L$ (and $\lambda_i = 0$ for $i \notin L$). For any $\mathcal{B}$-closed $Z = \overline{Z} \subseteq U$ and any $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k \ge (\ell - 1)/\ell$, recall $w_Z(X \to Y)$ equals $1 - \gamma$ if $XY \subseteq Z$, $-\gamma$ if $X \subseteq Z$ and $Y \not\subseteq Z$, and $0$ if $X \not\subseteq Z$. Let $U_Z = \{i \in L : X_i \subseteq Z\}$, $W_Z = \{i \in L : X_i Y_i \subseteq Z\}$, and $V_Z = U_Z \setminus W_Z$:
- If $V_Z = \emptyset$ and $W_Z = \emptyset$: $\sum \lambda_i w_Z(X_i \to Y_i) = 0$. If $X_0 \subseteq Z$, then $X_i \subseteq \overline{X_0} \subseteq Z$ for all $i \in L$, contradicting $U_Z = \emptyset$. Hence $X_0 \not\subseteq Z$ and $w_Z(X_0 \to Y_0) = 0$.
- If $V_Z = \emptyset$ and $W_Z \neq \emptyset$: by homogeneity (a), $W_Z = L$, so $U_L \subseteq Z$. By (b), $\overline{X_0} \subseteq \overline{U_L} \subseteq Z$; picking any $i \in L$, (c) gives $Y_0 \subseteq \overline{X_0 Y_i} \subseteq Z$. Hence $w_Z(X_0 \to Y_0) = 1 - \gamma = \sum \lambda_i w_Z(X_i \to Y_i)$.
- If $V_Z \neq \emptyset$: write $u = |U_Z| \in \{1, \ldots, \ell\}$. At least one $j \in U_Z$ has $w_Z = -\gamma$ and the remaining $u - 1$ elements of $U_Z$ have $w_Z \le 1 - \gamma$, so
  $$\sum_{i \in L} \lambda_i w_Z(X_i \to Y_i) \le \frac{(u - 1)(1 - \gamma) - \gamma}{\ell} = \frac{u(1 - \gamma) - 1}{\ell} \le \frac{\ell(1 - \gamma) - 1}{\ell} = \frac{\ell - 1}{\ell} - \gamma \le 0.$$
  - If $W_Z \neq \emptyset$, pick $i \in W_Z$; then $Y_i \subseteq Z$, so either $X_0 \not\subseteq Z$ ($w_Z(X_0 \to Y_0) = 0$) or $X_0 \subseteq Z$ (hence $X_0 Y_i \subseteq Z$, and by (c), $Y_0 \subseteq \overline{X_0 Y_i} \subseteq Z$, giving $w_Z(X_0 \to Y_0) = 1 - \gamma > 0$). In both cases the RHS is $\ge 0 \ge$ LHS.
  - If $W_Z = \emptyset$, then $\sum_{i \in L} \lambda_i w_Z(X_i \to Y_i) = -\frac{u}{\ell}\gamma$. If $X_0 \subseteq Z$, then (b) gives $X_i \subseteq \overline{X_0} \subseteq Z$ for all $i \in L$, so $u = \ell$ and LHS $= -\gamma = w_Z(X_0 \to Y_0)$. If $X_0 \not\subseteq Z$, then $w_Z(X_0 \to Y_0) = 0 > -\frac{u}{\ell}\gamma =$ LHS.

Hence $\sum_{i \in L} \lambda_i w_Z(X_i \to Y_i) \le w_Z(X_0 \to Y_0)$ holds for **every** $Z = \overline{Z}$. $\square$

---

## Theorem 2 (Resolution of Question 2: Conditions (a)–(c) Do Not Guarantee Proper Entailment)

Conditions (a), (b), and (c) of Theorem `th:mainHGnew`(3), even together with $\mathcal{B} = \emptyset$, $Y_0 \not\subseteq \overline{X_0}$, and distinct rules having pairwise disjoint non-empty antecedents and consequents, do **not** imply that $\mathcal{B}, \{X_i \to Y_i : i \in L\} \models_\gamma X_0 \to Y_0$ holds properly (at $\gamma = (|L| - 1)/|L|$ or any $\gamma \in (0, 1)$).

**Proof (Primary counterexample, $k = 3$, $\gamma = 2/3$, no singleton entails the conclusion).**
Let $U = \{A, B, C, D, E\}$, $\mathcal{B} = \emptyset$ (so $\overline{Z} = Z$ for all $Z \subseteq U$), $L = \{1, 2, 3\}$, and define:
$$r_1 : A \to BC, \qquad r_2 : A \to BD, \qquad r_3 : A \to BE, \qquad X_0 \to Y_0 : ACD \to B.$$
Clearly $Y_0 = \{B\} \not\subseteq \{A, C, D\} = X_0$, all four rules are distinct, and each has disjoint non-empty antecedent and consequent.

1. **Conditions (a)–(c) hold for $L = \{1, 2, 3\}$:**
   - **(a):** All three premises share the antecedent $A$. For any $Z \subseteq U$ such that for each $i \in L$ either $A \notin Z$ or $X_i Y_i \subseteq Z$, either $A \notin Z$ (none of $r_1, r_2, r_3$ is covered) or $A \in Z$ (then $X_i Y_i \subseteq Z$ for all $i \in L$).
   - **(b):** $\bigcup_{i=1}^3 X_i = \{A\} \subseteq \{A, C, D\} = X_0 \subseteq \{A, B, C, D, E\} = \bigcup_{i=1}^3 X_i Y_i$.
   - **(c):** $\bigcap_{i=1}^3 (X_0 \cup Y_i) = \{A, B, C, D\} \cap \{A, B, C, D\} \cap \{A, B, C, D, E\} = \{A, B, C, D\} \supseteq \{B\} = Y_0$.

2. **Entailment is NOT proper for $L = \{1, 2, 3\}$ at any $\gamma \in [1/2, 1)$ (in particular at $\gamma = 2/3$):**
   We show directly that $\{r_1, r_2\} \models_\gamma ACD \to B$ for every $\gamma \in [1/2, 1)$. Take any dataset $\mathcal{D}$ with $\mathcal{D} \models_\gamma A \to BC$ and $\mathcal{D} \models_\gamma A \to BD$. Write $S = s_{\mathcal{D}}(A)$ and partition the transactions containing $A$ using the disjoint counts
   $$a = s_{\mathcal{D}}(ABCD), \quad b = s_{\mathcal{D}}(ABC \setminus D), \quad c = s_{\mathcal{D}}(ABD \setminus C), \quad d = s_{\mathcal{D}}(ACD \setminus B).$$
   Then $a + b + c + d \le S$, $a + b = s_{\mathcal{D}}(ABC) \ge \gamma S$, and $a + c = s_{\mathcal{D}}(ABD) \ge \gamma S$. Adding the latter two inequalities and subtracting $a + b + c + d \le S$ yields $a - d \ge (2\gamma - 1)S$. Also $a + c + d \le S$ and $a + c \ge \gamma S$ yield $d \le (1 - \gamma)S$. Since $\gamma \ge 1/2$, we have $2\gamma - 1 \ge 0$, so
   $$s_{\mathcal{D}}(ABCD) - \gamma s_{\mathcal{D}}(ACD) = (1 - \gamma)a - \gamma d = (1 - \gamma)(a - d) - (2\gamma - 1)d \ge (2\gamma - 1)\bigl((1 - \gamma)S - d\bigr) \ge 0.$$
   Hence $\mathcal{D} \models_\gamma ACD \to B$, so $\{r_1, r_2, r_3\} \models_\gamma ACD \to B$ is **improper**.

3. **Non-triviality (no singleton suffices at $\gamma = 2/3$, or any $\gamma \in (0, 1)$):**
   For each $i \in \{1, 2, 3\}$, let $\mathcal{D}_i$ consist of $2$ transactions equal to $X_i Y_i$ and $1$ transaction equal to $\{A, C, D\}$. Then $s_{\mathcal{D}_i}(A) = 3$, $s_{\mathcal{D}_i}(X_i Y_i) = 2$ (so confidence is $2/3 \ge 2/3$), while $s_{\mathcal{D}_i}(ACD) = 1$ and $s_{\mathcal{D}_i}(ABCD) = 0$ (so confidence is $0 < 2/3$). Thus $\{r_1, r_2\}$ properly entails $ACD \to B$ at $\gamma = 2/3$, while $\{r_1, r_2, r_3\}$ does not.

*(Minimal-size counterexample, $k = 2$, $\gamma = 1/2$.)* On $U = \{A, B, C, D\}$ with $\mathcal{B} = \emptyset$, $r_1 : A \to BC$, $r_2 : A \to BD$, and $X_0 \to Y_0 : AC \to B$: conditions (a)–(c) hold for $L = \{1, 2\}$ ($A \subseteq AC \subseteq ABCD$ and $B \subseteq ABC \cap ABCD$), yet $\{r_1\} \models_\gamma AC \to B$ already holds for every $\gamma \in (0, 1)$ because $s_{\mathcal{D}}(ACB) = s_{\mathcal{D}}(ABC) \ge \gamma s_{\mathcal{D}}(A) \ge \gamma s_{\mathcal{D}}(AC)$. $\square$

---

## Corollary 1 (Polynomial-Time Decision of Proper Entailment)

For any $k \ge 1$ and $\gamma \in (0, 1)$ with $\gamma \ge (k - 1)/k$, the entailment $\mathcal{B}, X_1 \to Y_1, \ldots, X_k \to Y_k \models_\gamma X_0 \to Y_0$ holds **properly** if and only if:
1. Algorithm 1 returns `YES` on $(\mathcal{B}, X_0 \to Y_0, \{X_i \to Y_i : i \in [k]\})$, and
2. for every $m \in [k]$, Algorithm 1 returns `NO` on $(\mathcal{B}, X_0 \to Y_0, \{X_i \to Y_i : i \in [k] \setminus \{m\}\})$ (where for $k = 1$, the empty premise set returns `YES` iff $Y_0 \subseteq \overline{X_0}$).

This runs in $O(k^3 s)$ time.

**Proof.** By monotonicity of $\models_\gamma$ in the premise set, some proper subset $L' \subsetneq [k]$ entails $X_0 \to Y_0$ at threshold $\gamma$ iff $[k] \setminus \{m\}$ entails $X_0 \to Y_0$ at threshold $\gamma$ for some $m \in [k]$ (pick any $m \in [k] \setminus L'$). For $k \ge 2$, every set $[k] \setminus \{m\}$ has size $k - 1 \ge 1$, and
$$\gamma \ge \frac{k - 1}{k} > \frac{k - 2}{k - 1} = \frac{(k - 1) - 1}{k - 1},$$
so Theorem `th:mainHGnew` and Theorem 1 apply to every $[k] \setminus \{m\}$ as well as to $[k]$. For $k = 1$, the sole proper subset is $\emptyset$, which entails $X_0 \to Y_0$ iff $Y_0 \subseteq \overline{X_0}$. Running Algorithm 1 $k + 1$ times takes $O(k^3 s)$ time. $\square$

*(Sharp counterpart to Question 2: For $Y_0 \not\subseteq \overline{X_0}$ and $\gamma \in (0, 1)$ with $\gamma \ge (|L| - 1)/|L|$, a non-empty set $L$ gives a proper entailment iff $L$ satisfies (a)–(c) **and** is inclusion-minimal among non-empty subsets satisfying (a)–(c).)*

---

## Independent Verification

Run `.venv/bin/python -B -W error -u targets/atserias-balcazar-piceno-1501.04826-high-threshold-entailment/verify.py`. It performs an exact pure-integer AST self-audit (only `ast` and `sys` imported; only `Add`, `Sub`, `Mult` binary ops; zero floats, division, modulo, exponentiation, shifts, or bitwise ops) and checks:
1. Exact agreement between Algorithm 1 (`O(k^2 s)` shrinking algorithm) and exhaustive $2^k$-subset enumeration of Theorem `th:mainHGnew`(3)(a)–(c) across $400$ deterministic LCG instances plus boundary cases ($k = 0$, empty $X_0$, empty $Y_0$, $X_0 \subseteq \overline{\emptyset}$, duplicate rules, `B -> ACE, C -> AD, D -> AB`, and `S^*` strict superset cases);
2. Exact cleared-denominator verification of the dual-LP inequality $\sum_{i \in S^*} w_Z(X_i \to Y_i) \le |S^*| w_Z(X_0 \to Y_0)$ (scaled by $k$) for every $\mathcal{B}$-closed $Z \subseteq [n]$ on every `YES` instance above (verifying Remark 1 directly);
3. Exact agreement between Corollary 1's $O(k^3 s)$ proper-entailment algorithm and exhaustive enumeration of all $2^k - 1$ proper subsets across the same instances;
4. Exact verification of both Question 2 counterexamples (`k = 3, gamma = 2/3` with explicit singleton-refuting datasets $\mathcal{D}_1, \mathcal{D}_2, \mathcal{D}_3$ and cleared-denominator verification of $\{r_1, r_2\} \models_{2/3} ACD \to B$ and the dual-LP weights for all $2^5 = 32$ subsets $Z$; plus `k = 2, gamma = 1/2` with $\{r_1, r_2\}, AC \to B$);
5. Exact verification of the Dowling–Gallier counter-queue Horn closure against brute-force fixed-point closure across all test instances.
