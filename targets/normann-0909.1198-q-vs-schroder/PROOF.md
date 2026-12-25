# Proof: Strict Separation Between Hausdorff Spaces in Schröder's Category and Normann's $\mathcal{Q}$

We disprove the open question stated in VoR Section 2, Remark 2.3 (p. 6) of Dag Normann, *A rich hierarchy of functionals of finite types*, *Logical Methods in Computer Science* `5(3:11):1–21` (2009), `doi:10.2168/LMCS-5(3:11)2009`:

> **Question.** Does the subcategory of Hausdorff spaces in Schröder's category (sequential $T_0$-spaces, i.e., $qcb$-spaces, possessing a countable pseudobase of functionally closed sets) coincide with $\mathcal{Q}$ (nonempty sequential Hausdorff spaces possessing a countable pseudobase of closed sets)?

**Answer: NO.** Every Hausdorff space in Schröder's category belongs to $\mathcal{Q}$ (and is Urysohn / $T_{2.5}$ and functionally Hausdorff), whereas we construct an explicit space $X \in \mathcal{Q}$ that is **not Urysohn ($T_{2.5}$)** and hence admits **no** pseudobase of functionally closed sets (not even an uncountable one).

---

## 1. Preliminaries & Definitions (Matching VoR §2, pp. 5–7)

All topological spaces are assumed nonempty (VoR §2, p. 5).

- A family $\mathcal{P}$ of nonempty subsets of a topological space $X$ is a **(closed) pseudobase** (VoR Def. 2.1, pp. 5–6) if:
  1. (All elements are closed, for a closed pseudobase.)
  2. $\mathcal{P}$ is closed under finite nonempty intersections (i.e., whenever $p_1, \dots, p_m \in \mathcal{P}$ satisfy $p_1 \cap \dots \cap p_m \neq \emptyset$, we have $p_1 \cap \dots \cap p_m \in \mathcal{P}$ — note this matches VoR §2, p. 7, where empty intersections are excluded).
  3. Whenever $(x_n)_{n \in \mathbb{N}}$ converges to $x$ in $X$ and $O \subseteq X$ is open with $x \in O$, there exists $p \in \mathcal{P}$ such that $x \in p \subseteq O$ and $x_n \in p$ for almost all $n \in \mathbb{N}$ (i.e., $\exists N \in \mathbb{N}, \forall n \ge N, x_n \in p$).
- $X$ is **sequential** if a subset $A \subseteq X$ is open iff it is *sequentially open* (whenever $x_n \to x \in A$, we have $x_n \in A$ eventually); equivalently, $C \subseteq X$ is closed iff it is sequentially closed.
- $\mathcal{Q}$ is the class of nonempty sequential Hausdorff spaces admitting a countable closed pseudobase (VoR Def. 2.2, p. 6).
- $A \subseteq X$ is **functionally closed** (VoR Def. 2.9, p. 7) if there exists a continuous function $f : X \to [0, 1]$ with $A = f^{-1}(\{0\})$.
- $X$ is **functionally Hausdorff** if for every pair of distinct points $a \neq b \in X$, there exists a continuous $f : X \to [0, 1]$ with $f(a) = 0$ and $f(b) = 1$ (equivalently $f(a) = 0$ and $f(b) > 0$, by rescaling $t \mapsto \min(1, t / f(b))$).
- $X$ is **Urysohn ($T_{2.5}$)** if for every pair of distinct points $a \neq b \in X$, there exist open sets $W_1, W_2 \subseteq X$ with $a \in W_1$, $b \in W_2$, and $\overline{W_1} \cap \overline{W_2} = \emptyset$.

---

## 2. Necessary Condition for Hausdorff Spaces in Schröder's Category

**Lemma 1.** *Let $X$ be a Hausdorff topological space that admits a pseudobase $\mathcal{P}$ consisting of functionally closed sets (without even assuming $\mathcal{P}$ is countable). Then $X$ is functionally Hausdorff, hence Urysohn ($T_{2.5}$). Moreover, if $X$ is sequential and $\mathcal{P}$ is countable, then $X \in \mathcal{Q}$.*

*Proof.* For the last sentence: every functionally closed set $f^{-1}(\{0\})$ is closed (since $\{0\}$ is closed in $[0, 1]$ and $f$ is continuous), so $\mathcal{P}$ is already a countable closed pseudobase, placing $X \in \mathcal{Q}$.

Now let $a, b \in X$ be distinct. Since $X$ is Hausdorff, there exists an open neighborhood $O \subseteq X$ of $a$ with $b \notin O$. Applying the pseudobase property (3) to the constant sequence $x_n \triangleq a$ (which converges to $a$ in every topological space) and the open set $O$, we obtain $p \in \mathcal{P}$ with $a \in p \subseteq O$. Since $p$ is functionally closed, there exists a continuous function $f : X \to [0, 1]$ with $p = f^{-1}(\{0\})$. Then $f(a) = 0$ (since $a \in p$) and $c \triangleq f(b) > 0$ (since $b \notin O \supseteq p$). Rescaling by $g(x) \triangleq \min(1, f(x)/c)$ shows $X$ is functionally Hausdorff.

Furthermore, setting
$$W_1 \triangleq f^{-1}\!\left(\left[0, \tfrac{c}{3}\right)\right), \qquad W_2 \triangleq f^{-1}\!\left(\left(\tfrac{2c}{3}, 1\right]\right),$$
both $W_1$ and $W_2$ are open in $X$ with $a \in W_1$ and $b \in W_2$. By continuity of $f$, $f^{-1}([0, c/3])$ and $f^{-1}([2c/3, 1])$ are closed sets containing $W_1$ and $W_2$ respectively, so
$$\overline{W_1} \cap \overline{W_2} \;\subseteq\; f^{-1}\!\left(\left[0, \tfrac{c}{3}\right]\right) \cap f^{-1}\!\left(\left[\tfrac{2c}{3}, 1\right]\right) \;=\; \emptyset.$$
Hence $X$ is Urysohn ($T_{2.5}$). $\square$

*(Remark: The same holds a fortiori for Schröder's quasi-normal category $\mathbf{QN}$, whose objects embed into $\mathbb{R}^{(\mathbb{R}^X)}$ and are therefore functionally Hausdorff.)*

---

## 3. General Doubling Construction Producing a Non-Urysohn Space in $\mathcal{Q}$

**Theorem 2.** *Suppose $Z \in \mathcal{Q}$ is not regular: there exist a point $x \in Z$ and a closed set $F \subseteq Z$ with $x \notin F$ such that for all open sets $U, V \subseteq Z$ with $x \in U$ and $F \subseteq V$, we have $U \cap V \neq \emptyset$. Define an equivalence relation $\sim$ on $Z \times \{1, 2\}$ (where $\{1, 2\}$ carries the discrete topology) by*
$$(z, i) \sim (z', j) \;\Longleftrightarrow\; (z = z') \;\wedge\; (i = j \;\vee\; z \in F).$$
*Let $X \triangleq (Z \times \{1, 2\}) / {\sim}$ carry the quotient topology, let $q : Z \times \{1, 2\} \to X$ be the quotient map, and let $q_i : Z \to X$ be $q_i(z) \triangleq q(z, i)$ for $i \in \{1, 2\}$. Then:*
1. *$X \in \mathcal{Q}$ (nonempty, sequential, Hausdorff, and admitting a countable closed pseudobase);*
2. *$X$ is not Urysohn ($T_{2.5}$), and hence admits no pseudobase of functionally closed sets.*

*(Note: When $F = \emptyset$, the hypothesis fails because $U = Z$ and $V = \emptyset$ are disjoint; thus automatically $F \neq \emptyset$ and $Z \neq \emptyset$.)*

*Proof.* First observe that $\sim$ is indeed an equivalence relation: reflexivity and symmetry are immediate, and if $(z, i) \sim (z', j) \sim (z'', k)$, then $z = z' = z''$, and either $i = j = k$ or $z \in F$, so $(z, i) \sim (z'', k)$. Also $X$ is nonempty since $x \in Z \implies q_1(x) \in X$.

### Step 1: Each $q_i : Z \to X$ is a closed topological embedding.
Fix $i \in \{1, 2\}$ and write $\bar{i} \triangleq 3 - i$.
- **Continuous:** $q_i$ is the composition of the continuous inclusion $z \mapsto (z, i)$ with the quotient map $q$.
- **Injective:** $q_i(z) = q_i(z') \implies (z, i) \sim (z', i) \implies z = z'$.
- **Closed:** For any subset $A \subseteq Z$, compute the saturation of $q_i(A)$:
  $$q^{-1}(q_i(A)) \;=\; \{(z', j) : \exists z \in A,\; (z', j) \sim (z, i)\} \;=\; (A \times \{i\}) \cup ((A \cap F) \times \{\bar{i}\}).$$
  If $A \subseteq Z$ is closed, then since $F$ is closed in $Z$, $A \cap F$ is closed in $Z$, so $(A \times \{i\}) \cup ((A \cap F) \times \{\bar{i}\})$ is closed in $Z \times \{1, 2\}$ (as $\{1, 2\}$ is discrete). By definition of the quotient topology, $q_i(A)$ is closed in $X$.

In particular, **$q_i$ reflects sequential convergence:** if $q_i(z_k) \to q_i(z)$ in $X$, then $z_k \to z$ in $Z$. Indeed, for any open neighborhood $U \subseteq Z$ of $z$, the set $C \triangleq Z \setminus U$ is closed and $z \notin C$; by injectivity and closedness of $q_i$, $X \setminus q_i(C)$ is an open neighborhood of $q_i(z)$, so $q_i(z_k) \in X \setminus q_i(C)$ eventually, giving $z_k \notin C$, i.e., $z_k \in U$ eventually.

### Step 2: $X$ is sequential.
First, $Z \times \{1, 2\}$ is sequential: if $B \subseteq Z \times \{1, 2\}$ is sequentially open, then for each $i \in \{1, 2\}$ the slice $B_i = \{z \in Z : (z, i) \in B\}$ is sequentially open in $Z$ (if $z_n \to z \in B_i$, then $(z_n, i) \to (z, i) \in B$, so $(z_n, i) \in B$ eventually), hence open in $Z$ because $Z$ is sequential; thus $B = (B_1 \times \{1\}) \cup (B_2 \times \{2\})$ is open in $Z \times \{1, 2\}$.

Second, every quotient of a sequential space is sequential: let $A \subseteq X$ be sequentially open, and let $(z_n, i_n) \to (z, i) \in q^{-1}(A)$ in $Z \times \{1, 2\}$. By continuity of $q$, $q(z_n, i_n) \to q(z, i) \in A$ in $X$; since $A$ is sequentially open, $q(z_n, i_n) \in A$ eventually, i.e., $(z_n, i_n) \in q^{-1}(A)$ eventually. Thus $q^{-1}(A)$ is sequentially open, hence open in $Z \times \{1, 2\}$, so $A$ is open in $X$.

### Step 3: $X$ is Hausdorff.
For any $U \subseteq Z$, note that $q^{-1}(q(U \times \{1, 2\})) = U \times \{1, 2\}$ (because $(z, 1) \sim (z, 2)$ preserves the first coordinate); hence if $U$ is open in $Z$, then $q(U \times \{1, 2\})$ is open in $X$. Likewise, if $U' \subseteq Z \setminus F$ is open in $Z$, then $q^{-1}(q_i(U')) = U' \times \{i\}$ (since $U' \cap F = \emptyset$), so $q_i(U')$ is open in $X$.

Let $w, w' \in X$ be distinct. There are four exhaustive cases:
1. $w = q_1(y) = q_2(y)$ and $w' = q_1(y') = q_2(y')$ with $y, y' \in F$, $y \neq y'$. Since $Z$ is Hausdorff, pick disjoint open sets $U \ni y$ and $V \ni y'$ in $Z$. Then $q(U \times \{1, 2\})$ and $q(V \times \{1, 2\})$ are open neighborhoods of $w, w'$, and their preimages $(U \times \{1, 2\}) \cap (V \times \{1, 2\}) = (U \cap V) \times \{1, 2\} = \emptyset$, so they are disjoint.
2. One point lies in $q(F \times \{1\})$, say $w = q_1(y)$ with $y \in F$, and the other does not, say $w' = q_i(z)$ with $z \in Z \setminus F$. Then $y \neq z$, so pick disjoint open sets $U \ni y$ and $V \ni z$ in $Z$. Set $V' \triangleq V \setminus F$ (open since $F$ is closed, still containing $z$). Then $q(U \times \{1, 2\})$ and $q_i(V')$ are open neighborhoods of $w, w'$, with preimage intersection $(U \cap V') \times \{i\} = \emptyset$.
3. $w = q_i(z)$ and $w' = q_i(z')$ with $z, z' \in Z \setminus F$, $z \neq z'$, same $i \in \{1, 2\}$. Pick disjoint open $U \ni z, V \ni z'$ in $Z$ and set $U' \triangleq U \setminus F, V' \triangleq V \setminus F$. Then $q_i(U')$ and $q_i(V')$ are open neighborhoods of $w, w'$, with preimage intersection $(U' \cap V') \times \{i\} = \emptyset$.
4. $w = q_1(z)$ and $w' = q_2(z')$ with $z, z' \in Z \setminus F$. Then $q_1(Z \setminus F)$ and $q_2(Z \setminus F)$ are open neighborhoods of $w, w'$ (since $Z \setminus F$ is open in $Z$), with preimage intersection $((Z \setminus F) \times \{1\}) \cap ((Z \setminus F) \times \{2\}) = \emptyset$.

Hence $X$ is Hausdorff.

### Step 4: $X$ has a countable closed pseudobase.
Let $\mathcal{P}_Z$ be a countable closed pseudobase for $Z$. Define:
- $\mathcal{G} \triangleq \{q_1(p) : p \in \mathcal{P}_Z\} \cup \{q_2(p) : p \in \mathcal{P}_Z\}$;
- $\mathcal{U}$ to be the set of all finite nonempty unions of elements of $\mathcal{G}$;
- $\mathcal{P}_X$ to be the set of all **nonempty** finite nonempty intersections of elements of $\mathcal{U}$.

Then:
- **Countable & nonempty:** $\mathcal{P}_Z$ countable $\implies \mathcal{G}$ countable $\implies \mathcal{U}$ countable $\implies \mathcal{P}_X$ countable, and every $P \in \mathcal{P}_X$ is nonempty by definition.
- **Closed sets:** By Step 1, every element of $\mathcal{G}$ is closed in $X$; finite unions and finite intersections of closed sets are closed.
- **Closed under nonempty finite intersections:** A nonempty finite intersection of elements of $\mathcal{P}_X$ is a nonempty finite intersection of elements of $\mathcal{U}$, hence belongs to $\mathcal{P}_X$.
- **Sequential covering property:** Let $(w_n)_{n \in \mathbb{N}}$ converge to $w$ in $X$, and let $O \subseteq X$ be open with $w \in O$.
  - *Case A:* $w \in q_i(Z) \setminus q_{\bar{i}}(Z)$ for some $i \in \{1, 2\}$. Write $w = q_i(z)$ with $z \in Z \setminus F$. By Step 1, $q_{\bar{i}}(Z)$ is closed in $X$, so $O \setminus q_{\bar{i}}(Z)$ is an open neighborhood of $w$. Hence there exists $N_0 \in \mathbb{N}$ such that $w_n \in q_i(Z)$ for all $n \ge N_0$. Writing $w_n = q_i(z_n)$ for $n \ge N_0$ (uniquely by injectivity of $q_i$), Step 1 gives $z_n \to z$ in $Z$. Since $q_i^{-1}(O)$ is open in $Z$ and contains $z$, there exists $p \in \mathcal{P}_Z$ with $z \in p \subseteq q_i^{-1}(O)$ and $z_n \in p$ for all $n \ge N_1$ (for some $N_1 \ge N_0$). Then $P \triangleq q_i(p) \in \mathcal{G} \subseteq \mathcal{U} \subseteq \mathcal{P}_X$ satisfies $w \in P \subseteq O$ and $w_n \in P$ for all $n \ge N_1$.
  - *Case B:* $w \in q_1(Z) \cap q_2(Z)$. Then $w = q_1(y) = q_2(y)$ for a unique $y \in F$. For each $i \in \{1, 2\}$, let $O_i \triangleq q_i^{-1}(O)$ (open in $Z$, containing $y$) and let $I_i \triangleq \{n \in \mathbb{N} : w_n \in q_i(Z)\}$. Note $I_1 \cup I_2 = \mathbb{N}$.
    - If $I_i$ is infinite, enumerate $I_i = \{n_{i, 0} < n_{i, 1} < \dots\}$ and write $w_{n_{i, k}} = q_i(z_{i, k})$. Since $q_i(z_{i, k}) \to w = q_i(y)$ in $X$, Step 1 gives $z_{i, k} \to y$ in $Z$. By the pseudobase property of $\mathcal{P}_Z$, choose $p_i \in \mathcal{P}_Z$ with $y \in p_i \subseteq O_i$ and $K_i \in \mathbb{N}$ such that $z_{i, k} \in p_i$ for all $k \ge K_i$. Put $N_i \triangleq n_{i, K_i}$.
    - If $I_i$ is finite, apply the pseudobase property of $\mathcal{P}_Z$ to the constant sequence $y \to y$ and $O_i$ to choose $p_i \in \mathcal{P}_Z$ with $y \in p_i \subseteq O_i$. Put $N_i \triangleq 1 + \max(\{-1\} \cup I_i)$.
    Set $P \triangleq q_1(p_1) \cup q_2(p_2) \in \mathcal{U} \subseteq \mathcal{P}_X$. Then $w = q_1(y) \in P$ (so $P \neq \emptyset$), $P \subseteq q_1(O_1) \cup q_2(O_2) \subseteq O$, and for every $n \ge \max(N_1, N_2)$: choose $i \in \{1, 2\}$ with $n \in I_i$; since $n \ge N_i$, $I_i$ cannot be finite, so $n = n_{i, k}$ with $k \ge K_i$, whence $z_{i, k} \in p_i$ and $w_n = q_i(z_{i, k}) \in q_i(p_i) \subseteq P$.

Combining Steps 1–4 establishes **$X \in \mathcal{Q}$**.

### Step 5: $X$ is not Urysohn ($T_{2.5}$).
Consider $a \triangleq q_1(x)$ and $b \triangleq q_2(x)$. Since $x \notin F$, we have $(x, 1) \not\sim (x, 2)$, so $a \neq b$.

Suppose for contradiction that there exist open sets $W_1, W_2 \subseteq X$ with $a \in W_1$, $b \in W_2$, and $\overline{W_1} \cap \overline{W_2} = \emptyset$. Define
$$U \;\triangleq\; q_1^{-1}(W_1) \cap q_2^{-1}(W_2), \qquad V \;\triangleq\; q_1^{-1}(X \setminus \overline{W_1}) \cup q_2^{-1}(X \setminus \overline{W_2}).$$
- Both $U$ and $V$ are open in $Z$ (since $q_1, q_2$ are continuous, $W_i$ and $X \setminus \overline{W_i}$ are open in $X$).
- $x \in U$, since $q_1(x) = a \in W_1$ and $q_2(x) = b \in W_2$.
- $F \subseteq V$: for any $y \in F$, let $w \triangleq q_1(y) = q_2(y) \in X$. Because $\overline{W_1} \cap \overline{W_2} = \emptyset$, either $w \notin \overline{W_1}$ (giving $y \in q_1^{-1}(X \setminus \overline{W_1}) \subseteq V$) or $w \notin \overline{W_2}$ (giving $y \in q_2^{-1}(X \setminus \overline{W_2}) \subseteq V$).
- $U \cap V = \emptyset$: if $z \in U \cap q_i^{-1}(X \setminus \overline{W_i})$ for some $i \in \{1, 2\}$, then $q_i(z) \in W_i \subseteq \overline{W_i}$ and $q_i(z) \in X \setminus \overline{W_i}$, contradiction.

This contradicts the non-regularity assumption on $(Z, x, F)$. Thus $X$ is not Urysohn ($T_{2.5}$), and by Lemma 1, $X$ admits no pseudobase of functionally closed sets. $\square$

*(Remark: The converse of Step 5 also holds — if disjoint open $U \ni x, V \supseteq F$ exist in $Z$, then $W_1 = q_1(U \setminus F)$ and $W_2 = q_2(U \setminus F)$ are open neighborhoods of $a, b$ with $\overline{W_i} \subseteq q_i(Z \setminus V)$, disjoint since $(Z \setminus V) \cap F = \emptyset$. Thus $a, b$ are Urysohn-separated in $X$ iff $x, F$ are regularly separated in $Z$.)*

---

## 4. Instantiation: $Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}} \in \mathcal{Q}$ is Not Regular

Let $\mathbb{N}$ carry the discrete topology and let $\mathbb{N}^{\mathbb{N}}$ be Baire space with its standard product/metric topology (basic clopen sets $N_s \triangleq \{\alpha \in \mathbb{N}^{\mathbb{N}} : s \prec \alpha\}$ for $s \in \mathbb{N}^{<\omega}$). Let $Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ be the set of all continuous functions $\Phi : \mathbb{N}^{\mathbb{N}} \to \mathbb{N}$, equipped with the sequential topology induced by continuous convergence:
$$\Phi_n \to \Phi \;\Longleftrightarrow\; \forall (\alpha_n \to \alpha \text{ in } \mathbb{N}^{\mathbb{N}}),\; \exists N \in \mathbb{N},\; \forall n \ge N,\; \Phi_n(\alpha_n) = \Phi(\alpha).$$

*(Topological convergence in the induced sequential topology coincides exactly with continuous convergence $\to_c$. Clearly $\Phi_n \to_c \Phi$ implies $\Phi_n \to_{\mathrm{top}} \Phi$ by definition of sequentially open sets. Conversely, suppose $(\Phi_n)$ fails to converge continuously to $\Phi$: there exist $\alpha_n \to \alpha$ in $\mathbb{N}^{\mathbb{N}}$ and an infinite subsequence $n_0 < n_1 < \dots$ with $\Phi_{n_k}(\alpha_{n_k}) \neq \Phi(\alpha)$ for all $k$. By continuity of $\Phi$ at $\alpha$, choose $m_0$ with $\Phi[N_{\alpha \upharpoonright m_0}] \subseteq \{\Phi(\alpha)\}$, and choose $k_0$ so that $\alpha_{n_k} \in N_{\alpha \upharpoonright m_0}$ for all $k \ge k_0$. Let $K' := \{\alpha\} \cup \{\alpha_{n_k} : k \ge k_0\}$ (sequentially compact in $\mathbb{N}^{\mathbb{N}}$: any sequence in $K'$ either repeats a point infinitely often or has a subsequence of $(\alpha_{n_k})$ converging to $\alpha \in K'$) and set $W := \{\Psi \in Z : \Psi[K'] \subseteq \{\Phi(\alpha)\}\}$. Then $\Phi \in W$, $\Phi_{n_k} \notin W$ for all $k \ge k_0$, and $W$ is sequentially open: if $\Psi_m \to_c \Psi \in W$ had $\Psi_{m_j} \notin W$ for infinitely many $j$, picking $\beta_j \in K'$ with $\Psi_{m_j}(\beta_j) \neq \Phi(\alpha)$ and passing to a convergent subsequence $\beta_{j_r} \to \beta \in K'$ yields $\Psi_{m_{j_r}}(\beta_{j_r}) = \Psi(\beta) = \Phi(\alpha)$ eventually, contradiction. Thus $W$ is open in the induced sequential topology, so $\Phi_n \not\to_{\mathrm{top}} \Phi$.)*

### Self-contained proof that $Z \in \mathcal{Q}$ (matching VoR Lemma 2.7, p. 7):
1. **Nonempty & sequential:** The constant-zero functional lies in $Z$; $Z$ is sequential by definition (its open sets are the sequentially open sets for continuous convergence).
2. **Hausdorff:** If $\Phi \neq \Psi \in Z$, choose $\alpha \in \mathbb{N}^{\mathbb{N}}$ with $k_1 = \Phi(\alpha) \neq \Psi(\alpha) = k_2$. The sets $U_j \triangleq \{H \in Z : H(\alpha) = k_j\}$ ($j = 1, 2$) are disjoint, contain $\Phi$ and $\Psi$ respectively, and are sequentially open (applying continuous convergence to the constant sequence $\alpha_n = \alpha$).
3. **Countable closed pseudobase:** For each $s \in \mathbb{N}^{<\omega}$ and $k \in \mathbb{N}$, define
   $$P_{s, k} \;\triangleq\; \{\Phi \in Z : \Phi[N_s] \subseteq \{k\}\}.$$
   Each $P_{s, k}$ is sequentially closed (hence closed): if $\Phi_n \in P_{s, k}$ and $\Phi_n \to \Phi$, then for any $\alpha \in N_s$, applying continuous convergence to the constant sequence $\alpha_n = \alpha$ gives $\Phi(\alpha) = \lim \Phi_n(\alpha) = k$. Let $\mathcal{P}_Z$ be the countable set of all **nonempty** finite nonempty intersections of sets $P_{s, k}$. It is clearly closed under nonempty finite intersections and consists of nonempty closed sets.

   To verify the pseudobase axiom, let $\Phi_n \to \Phi$ in $Z$ and let $O \subseteq Z$ be open with $\Phi \in O$. Define
   $$\mathcal{S} \;\triangleq\; \{(s, k) \in \mathbb{N}^{<\omega} \times \mathbb{N} : \Phi \in P_{s, k} \;\wedge\; \exists N \in \mathbb{N},\; \forall n \ge N,\; \Phi_n \in P_{s, k}\}.$$
   **Claim:** $\{N_s : (s, k) \in \mathcal{S}\}$ covers $\mathbb{N}^{\mathbb{N}}$.
   *Proof of Claim.* Let $\alpha \in \mathbb{N}^{\mathbb{N}}$ and $k \triangleq \Phi(\alpha)$. By continuity of $\Phi$, pick $m_0$ such that $\Phi[N_{\alpha \upharpoonright m_0}] \subseteq \{k\}$. If no $m \ge m_0$ satisfied $(\alpha \upharpoonright m, k) \in \mathcal{S}$, then for every $m \ge m_0$ there would exist infinitely many $n$ and $\beta_{m, n} \in N_{\alpha \upharpoonright m}$ with $\Phi_n(\beta_{m, n}) \neq k$. Choose strictly increasing indices $n_0 < n_1 < \dots$ with $\beta_j \triangleq \beta_{m_0 + j, n_j} \in N_{\alpha \upharpoonright (m_0 + j)}$ and $\Phi_{n_j}(\beta_j) \neq k$. Define $\alpha_n \triangleq \beta_j$ when $n = n_j$, and $\alpha_n \triangleq \alpha$ otherwise. Then $\alpha_n \to \alpha$ in $\mathbb{N}^{\mathbb{N}}$ (for any $M$, every $n \ge n_M$ either has $\alpha_n = \alpha$ or $\alpha_n = \beta_j \in N_{\alpha \upharpoonright (m_0 + j)} \subseteq N_{\alpha \upharpoonright M}$), yet $\Phi_{n_j}(\alpha_{n_j}) \neq k = \Phi(\alpha)$ for all $j$, contradicting $\Phi_n \to \Phi$. $\square$

   Now enumerate the countable nonempty set $\mathcal{S} = \{(s_0, k_0), (s_1, k_1), \dots\}$ (repeating an element if $\mathcal{S}$ were finite), and set $Q_m \triangleq \bigcap_{j=0}^{m} P_{s_j, k_j} \in \mathcal{P}_Z$. By definition of $\mathcal{S}$, for each $m$ we have $\Phi \in Q_m$ and $\Phi_n \in Q_m$ eventually. If $Q_m \subseteq O$ for some $m$, we are done! Otherwise, for every $m \in \mathbb{N}$ pick $\Psi_m \in Q_m \setminus O$. Then $\Psi_m \to \Phi$ continuously: given any $\alpha_m \to \alpha$ in $\mathbb{N}^{\mathbb{N}}$, the Claim supplies $(s_j, k_j) \in \mathcal{S}$ with $\alpha \in N_{s_j}$ (so $k_j = \Phi(\alpha)$ since $\Phi \in P_{s_j, k_j}$); since $N_{s_j}$ is open, $\alpha_m \in N_{s_j}$ for all $m \ge M_1$, and for all $m \ge \max(j, M_1)$ we have $\Psi_m \in Q_m \subseteq P_{s_j, k_j}$, hence $\Psi_m(\alpha_m) = k_j = \Phi(\alpha)$. Thus $\Psi_m \to \Phi \in O$ with $\Psi_m \notin O$ for all $m$, contradicting that $O$ is sequentially open.

### Non-regularity of $Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$:
By **M. Schröder** (VoR `[15]`, *The sequential topology on $\mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ is not regular*, *Math. Struct. Comp. Sci.* `19(5):943–957`, 2009, `doi:10.1017/S0960129509990065` — explicitly cited by Normann on VoR p. 7), the space $Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ is **not regular**: since $Z$ is Hausdorff (hence $T_1$), there exist $x \in Z$ and a closed set $F \subseteq Z$ with $x \notin F$ such that no disjoint open sets $U, V \subseteq Z$ satisfy $x \in U$ and $F \subseteq V$.

*(Note: The sequential topology on $\mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ is identical across $\mathbf{QCB}$, $\mathbf{Seq}$, and $\mathbf{Lim}$: it is the finest topology making all continuously convergent sequences converge.)*

Applying Theorem 2 to $(Z, x, F)$ yields a space $X \in \mathcal{Q}$ that is not Urysohn ($T_{2.5}$), hence by Lemma 1 does not lie in the subcategory of Hausdorff spaces in Schröder's category. This answers the open question in VoR Section 2, Remark 2.3 (p. 6) in the **negative**. $\blacksquare$
