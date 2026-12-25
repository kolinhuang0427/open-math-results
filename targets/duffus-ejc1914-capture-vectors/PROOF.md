# Complete Settlement of Problems 3 and 4 on Grid Capture Vectors

## Theorem 1

For every integer $k \ge 1$ and every orientation $o = (o_1, \dots, o_k) \in \{\uparrow, \downarrow\}^k$, there exists an explicit vector $\overline{n} = (n_1, \dots, n_{k+1}) \in \mathbb{Z}_{>0}^{k+1}$ of strictly positive integers such that
$$\overline{v}_o \cdot \overline{n} > \overline{v}_w \cdot \overline{n} \qquad \text{for every } w \in \{\uparrow, \downarrow\}^k \setminus \{o\}.$$
Consequently, for all $k \ge 1$:
1. **Problem 3 (Duffus–Sands 2005, p. 30) is `YES`** (even with strict inequality). Moreover, setting $\overline{n}' = (k + 1)\overline{n}$ and $N' = \sum_{i=1}^{k+1} n'_i$, orientation $o$ captures **strictly more** elements of the grid $\mathbf{k} \times \mathbf{N}'$ (including exceptional elements $r_0$) on the maximal antichain encoded by $\overline{n}'$ than any other orientation $w \neq o$.
2. **Problem 4 (Duffus–Sands 2005, pp. 30–31) is `NO`**: no capture vector $\overline{v} \in V_k$ is ever componentwise dominated by a convex combination $\sum_{l=1}^{2^k - 1} \mu_l \overline{w}_l$ ($\mu_l \ge 0$, $\sum \mu_l = 1$) of the remaining vectors in $V_k$.

---

## Proof

### 1. Capture-Vector Formula and Peak Set

For $k \ge 1$ and $o = (o_1, \dots, o_k) \in \{\uparrow, \downarrow\}^k$, recall from Duffus–Sands (Section 6, p. 30) that $\overline{v}_o = (v_o(1), \dots, v_o(k+1))$ is given by $v_o(i) = a_i^u(o) + a_i^d(o)$, where:
$$a_i^u(o) = \max\bigl(\{0\} \cup \{j \in \{1, \dots, i-1\} : o_j = \uparrow\}\bigr),$$
$$a_i^d(o) = \begin{cases} k + 1 - \min\{j \in \{i, \dots, k\} : o_j = \downarrow\} & \text{if such } j \text{ exists,} \\ 0 & \text{otherwise.} \end{cases}$$

*(Equivalence with the grid interval definition on pp. 4–5: for each $j \in \{1, \dots, k+1\}$ with $n_j \ge 2$ and each $i \in \{1, \dots, k\}$, the interval $N(i, j)$ is completely captured by $o$ — equivalently, for any $n_j \ge 1$, $N(i, j)$ is captured beyond its single greatest element counted in $r_0$, i.e., non-exceptionally captured — iff either some $t < j$ has $o_t = \uparrow$ and $k + 1 - t \le i$, i.e., $k + 1 - i \le a_j^u(o)$ [the top/largest-index $a_j^u(o)$ rows $\{k + 1 - a_j^u(o), \dots, k\}$], or some $t \ge j$ has $o_t = \downarrow$ and $i \le k + 1 - t$, i.e., $i \le a_j^d(o)$ [the bottom/smallest-index $a_j^d(o)$ rows $\{1, \dots, a_j^d(o)\}$]. Notice that $a_j^u(o) \le j - 1$ and $a_j^d(o) \le k + 1 - j$, so $a_j^d(o) + a_j^u(o) \le k$, meaning these bottom $a_j^d(o)$ and top $a_j^u(o)$ sets of rows are disjoint! Hence the exact number of non-exceptionally captured intervals $N(i, j)$ is $a_j^u(o) + a_j^d(o)$.)*

From the bounds $0 \le a_i^u(o) \le i - 1$ and $0 \le a_i^d(o) \le k + 1 - i$, we obtain $0 \le v_w(i) \le k$ for every $w \in \{\uparrow, \downarrow\}^k$ and every $i \in \{1, \dots, k+1\}$, with equality $v_w(i) = k$ if and only if
$$\bigl(i = 1 \text{ or } w_{i-1} = \uparrow\bigr) \quad \text{and} \quad \bigl(i = k + 1 \text{ or } w_i = \downarrow\bigr). \tag{1}$$

Define the **peak set** of $o$ by
$$F := \{i \in \{1, \dots, k+1\} : v_o(i) = k\}.$$

**Claim 1.** $F$ is nonempty.

*Proof.* If $o_1 = \downarrow$, then $1 \in F$. If $o_k = \uparrow$, then $k + 1 \in F$. Otherwise $o_1 = \uparrow$ and $o_k = \downarrow$, so there exists some index $j \in \{1, \dots, k - 1\}$ with $o_j = \uparrow$ and $o_{j+1} = \downarrow$, giving $j + 1 \in F$ by (1). $\square$

---

### 2. Explicit Construction of $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$

Write the elements of $F$ in strictly increasing order as $f_1 < f_2 < \dots < f_s$ ($s \ge 1$). Set $M := 2k + 2$. The complement $\{1, \dots, k+1\} \setminus F$ partitions into disjoint (possibly empty) open integer intervals:
- the left prefix $I_0 = \{1, \dots, f_1 - 1\}$,
- the middle blocks $I_r = \{f_r + 1, \dots, f_{r+1} - 1\}$ for $1 \le r \le s - 1$,
- the right suffix $I_s = \{f_s + 1, \dots, k + 1\}$.

Assign positive integer weights $n_i$ to every non-peak coordinate $i \notin F$ as follows:

1. **Left prefix $I_0$ (if nonempty, so $f_1 \ge 2$):** Set $n_i := M^{i - 1}$ for each $i \in \{1, \dots, f_1 - 1\}$.
2. **Right suffix $I_s$ (if nonempty, so $f_s \le k$):** Set $n_i := M^{k + 1 - i}$ for each $i \in \{f_s + 1, \dots, k + 1\}$.
3. **Middle block $I_r$ ($1 \le r \le s - 1$, if nonempty):** Since $f_r \in F$ and $f_{r+1} \in F$, we have $o_{f_r} = \downarrow$ and $o_{f_{r+1} - 1} = \uparrow$. Since no index $i \in I_r$ belongs to $F$, by (1) there is no pair $(o_{i-1}, o_i) = (\uparrow, \downarrow)$ with $i \in I_r$. Therefore, there is a **unique** index $d_r \in I_r$ such that $o_{d_r - 1} = \downarrow$ and $o_{d_r} = \uparrow$, and consequently:
   - $o_j = \downarrow$ for all $j \in \{f_r, \dots, d_r - 1\}$, and
   - $o_j = \uparrow$ for all $j \in \{d_r, \dots, f_{r+1} - 1\}$.

   Set $n_i := M^{|i - d_r|}$ for each $i \in I_r$.

Finally, define
$$B := k \sum_{i \notin F} n_i + 1,$$
and set $n_i := B$ for every $i \in F$. Clearly $n_i \in \mathbb{Z}_{>0}$ for all $i \in \{1, \dots, k+1\}$.

*(Check on $k = 1$: if $o = (\uparrow)$, then $F = \{2\}$, $I_0 = \{1\}$ with $n_1 = M^0 = 1$, $I_1 = \emptyset$, and $n_2 = B = 1 \cdot 1 + 1 = 2$, so $\overline{n} = (1, 2)$. By symmetry, for $o = (\downarrow)$, $\overline{n} = (2, 1)$.)*

---

### 3. Proof of Strict Optimality $(\overline{v}_o - \overline{v}_w) \cdot \overline{n} > 0$

Fix any orientation $w \in \{\uparrow, \downarrow\}^k$ with $w \neq o$.

**Case 1: $v_w(i) < k$ for some $i \in F$.**
Since $v_o(i) = k$ and $v_w(i) \le k - 1$ at that index, and $v_o(i') = k \ge v_w(i')$ for **all** $i' \in F$, while for all $j \notin F$ we have $v_o(j) - v_w(j) \ge -k$, we obtain:
$$(\overline{v}_o - \overline{v}_w) \cdot \overline{n} \ge B - k \sum_{j \notin F} n_j = 1 > 0.$$

**Case 2: $v_w(i) = k$ for every $i \in F$.**
By (1), $w$ agrees with $o$ on all **forced** arrow positions:
- $w_1 = o_1 = \downarrow$ if $1 \in F$;
- $w_k = o_k = \uparrow$ if $k + 1 \in F$;
- $w_{f - 1} = o_{f - 1} = \uparrow$ and $w_f = o_f = \downarrow$ for every $f \in F \cap \{2, \dots, k\}$.

In particular, every $i \in F$ contributes $(v_o(i) - v_w(i)) n_i = 0$. Furthermore, for every block $I_r$ ($0 \le r \le s$), the values $v_o(i)$ and $v_w(i)$ for $i \in I_r$ depend only on the arrows in $I_r$'s unforced interior, because the forced boundary arrows block any influence from outside $I_r$:
- For $I_0$: $w_{f_1 - 1} = o_{f_1 - 1} = \uparrow$ (and $w_{f_1} = o_{f_1} = \downarrow$ if $f_1 \le k$), so the unforced positions are $J_0 := \{1, \dots, f_1 - 2\}$, where $o_j = \uparrow$ for all $j \in J_0$.
- For $I_s$: $w_{f_s} = o_{f_s} = \downarrow$ (and $w_{f_s - 1} = o_{f_s - 1} = \uparrow$ if $f_s \ge 2$), so the unforced positions are $J_s := \{f_s + 1, \dots, k\}$, where $o_j = \downarrow$ for all $j \in J_s$.
- For a middle block $I_r$ ($1 \le r \le s - 1$): $w_{f_r} = o_{f_r} = \downarrow$ (with $w_{f_r - 1} = o_{f_r - 1} = \uparrow$ if $f_r \ge 2$) and $w_{f_{r+1} - 1} = o_{f_{r+1} - 1} = \uparrow$ (with $w_{f_{r+1}} = o_{f_{r+1}} = \downarrow$ if $f_{r+1} \le k$). The unforced positions split into $J_r^- := \{f_r + 1, \dots, d_r - 1\}$ (where $o_j = \downarrow$) and $J_r^+ := \{d_r, \dots, f_{r+1} - 2\}$ (where $o_j = \uparrow$), with $J_r := J_r^- \cup J_r^+$.

Notice that the forced positions together with $J_0, J_1, \dots, J_s$ partition $\{1, \dots, k\}$. For each block $I_r$, denote its contribution by
$$\Delta_r := \sum_{i \in I_r} \bigl(v_o(i) - v_w(i)\bigr) n_i.$$
We show that for every $r \in \{0, \dots, s\}$: if $w_j = o_j$ for all $j \in J_r$, then $\Delta_r = 0$; otherwise $\Delta_r \ge 1$.

If $w_j = o_j$ for all $j \in J_r$, then since $w$ and $o$ also agree on the forced boundary arrows enclosing $I_r$, we have $a_i^u(w) = a_i^u(o)$ and $a_i^d(w) = a_i^d(o)$ for every $i \in I_r$, hence $\Delta_r = 0$.

Now suppose $w_j \neq o_j$ for some $j \in J_r$.

- **Subcase 2a ($r = 0$, left prefix $I_0$):** Let $j^* = \max\{j \in J_0 : w_j = \downarrow\}$, and set $t := j^* \ge 1$ and $i^* := j^* + 1 \in \{2, \dots, f_1 - 1\} \subseteq I_0$ (so $n_{i^*} = M^t$).
  - At $i^*$: $o_{j^*} = \uparrow$ gives $a_{i^*}^u(o) = j^*$, while $w_{j^*} = \downarrow$ gives $a_{i^*}^u(w) \le j^* - 1$. By maximality of $j^*$, $w_j = o_j = \uparrow$ for all $j \in \{j^* + 1, \dots, f_1 - 1\}$ (and if $f_1 \le k$, $w_{f_1} = o_{f_1} = \downarrow$), so $a_{i^*}^d(w) = a_{i^*}^d(o)$. Hence $v_o(i^*) - v_w(i^*) \ge 1$.
  - For every $i \in I_0$ with $i > i^*$: $i - 1 \ge j^* + 1$, so $w_{i-1} = o_{i-1} = \uparrow$ (giving $a_i^u(w) = a_i^u(o) = i - 1$), and $w_j = o_j = \uparrow$ for all $j \in \{i, \dots, f_1 - 1\}$ (with $w_{f_1} = o_{f_1} = \downarrow$ if $f_1 \le k$), giving $a_i^d(w) = a_i^d(o)$. Thus $v_o(i) - v_w(i) = 0$.
  - For every $i \in I_0$ with $i < i^*$ (i.e., $1 \le i \le t$): $v_o(i) - v_w(i) \ge -k$, and
    $$\sum_{i=1}^{t} n_i = \sum_{u=0}^{t-1} M^u = \frac{M^t - 1}{M - 1}.$$
  Since $M - 1 = 2k + 1 > k$, we obtain
  $$\Delta_0 \ge M^t - k \frac{M^t - 1}{M - 1} = \frac{(M - 1 - k) M^t + k}{M - 1} = \frac{(k + 1) M^t + k}{2k + 1} > 0,$$
  and since $\Delta_0 \in \mathbb{Z}$, $\Delta_0 \ge 1$.

- **Subcase 2b ($r = s$, right suffix $I_s$):** By exact mirror symmetry (reversing the sequence and swapping $\uparrow \leftrightarrow \downarrow$), let $j^* = \min\{j \in J_s : w_j = \uparrow\}$, set $t := k + 1 - j^* \ge 1$ and $i^* := j^* \in \{f_s + 1, \dots, k\} \subseteq I_s$ (so $n_{i^*} = M^t$). Then $a_{i^*}^d(o) = k + 1 - j^* > k - j^* \ge a_{i^*}^d(w)$ while $a_{i^*}^u(w) = a_{i^*}^u(o)$ (since $w_j = o_j = \downarrow$ for all $j \in \{f_s, \dots, j^* - 1\}$, and $w_{f_s - 1} = o_{f_s - 1} = \uparrow$ if $f_s \ge 2$), so $v_o(i^*) - v_w(i^*) \ge 1$; for all $i \in I_s$ with $i < i^*$, $v_o(i) - v_w(i) = 0$; and for all $i \in I_s$ with $i > i^*$, the weights are $M^0, \dots, M^{t-1}$. Exactly as in Subcase 2a, $\Delta_s \ge 1$.

- **Subcase 2c ($1 \le r \le s - 1$, middle block $I_r$):** Define the maximum disagreement distance in $I_r$ by
  $$t := \max\bigl(\{d_r - j : j \in J_r^-,\; w_j = \uparrow\} \cup \{j + 1 - d_r : j \in J_r^+,\; w_j = \downarrow\}\bigr) \ge 1.$$
  We examine the coordinates $i \in I_r$ grouped by their distance $|i - d_r|$:
  1. **Outer coordinates ($|i - d_r| > t$):**
     - If $i > d_r + t$, then $i - 1 \ge d_r + t$, so for every $j \in \{i - 1, \dots, f_{r+1} - 2\} \subseteq J_r^+$ we have $j + 1 - d_r > t$, hence $w_j = o_j = \uparrow$ by maximality of $t$. Also $w_{f_{r+1} - 1} = o_{f_{r+1} - 1} = \uparrow$ (and $w_{f_{r+1}} = o_{f_{r+1}} = \downarrow$ if $f_{r+1} \le k$). Thus $a_i^u(w) = i - 1 = a_i^u(o)$ and $a_i^d(w) = a_i^d(o)$, so $v_o(i) - v_w(i) = 0$.
     - If $i < d_r - t$, then for every $j \in \{f_r + 1, \dots, i\} \subseteq J_r^-$ we have $d_r - j > t$, hence $w_j = o_j = \downarrow$ by maximality of $t$. Also $w_{f_r} = o_{f_r} = \downarrow$ (and $w_{f_r - 1} = o_{f_r - 1} = \uparrow$ if $f_r \ge 2$). Thus $a_i^d(w) = k + 1 - i = a_i^d(o)$ and $a_i^u(w) = a_i^u(o)$, so $v_o(i) - v_w(i) = 0$.
  2. **Boundary coordinates ($|i - d_r| = t$, each of weight $n_i = M^t$):** There are at most two such indices in $I_r$: $i_- = d_r - t$ and $i_+ = d_r + t$, and by definition of $t$ at least one of them is a disagreement index.
     - For $i_+ = d_r + t$ (if $i_+ \in I_r$), let $j_+ = i_+ - 1 \in J_r^+$. For every $j \in \{j_+ + 1, \dots, f_{r+1} - 2\} \subseteq J_r^+$, $j + 1 - d_r > t$, so $w_j = o_j = \uparrow$ (and $w_{f_{r+1} - 1} = o_{f_{r+1} - 1} = \uparrow$, and $w_{f_{r+1}} = o_{f_{r+1}} = \downarrow$ if $f_{r+1} \le k$). Thus $a_{i_+}^d(w) = a_{i_+}^d(o)$. Meanwhile $a_{i_+}^u(o) = j_+$ (since $o_{j_+} = \uparrow$). If $w_{j_+} = \uparrow$, then $a_{i_+}^u(w) = j_+$ and $v_o(i_+) - v_w(i_+) = 0$; if $w_{j_+} = \downarrow$, then $a_{i_+}^u(w) \le j_+ - 1$ and $v_o(i_+) - v_w(i_+) \ge 1$.
     - For $i_- = d_r - t$ (if $i_- \in I_r$), we have $i_- \in J_r^-$. For every $j \in \{f_r + 1, \dots, i_- - 1\} \subseteq J_r^-$, $d_r - j > t$, so $w_j = o_j = \downarrow$ (and $w_{f_r} = o_{f_r} = \downarrow$, and $w_{f_r - 1} = o_{f_r - 1} = \uparrow$ if $f_r \ge 2$). Thus $a_{i_-}^u(w) = a_{i_-}^u(o)$. Meanwhile $a_{i_-}^d(o) = k + 1 - i_-$ (since $o_{i_-} = \downarrow$). If $w_{i_-} = \downarrow$, then $a_{i_-}^d(w) = k + 1 - i_-$ and $v_o(i_-) - v_w(i_-) = 0$; if $w_{i_-} = \uparrow$, then $a_{i_-}^d(w) \le k - i_-$ and $v_o(i_-) - v_w(i_-) \ge 1$.

     Since at least one of these two disagreements occurs, the combined contribution of $\{i \in I_r : |i - d_r| = t\}$ is at least $M^t$.
  3. **Inner coordinates ($|i - d_r| \le t - 1$):** Every coordinate satisfies $v_o(i) - v_w(i) \ge -k$, and the sum of weights over $\{i \in I_r : |i - d_r| \le t - 1\}$ is at most
     $$1 + 2 \sum_{u=1}^{t-1} M^u = 1 + \frac{2(M^t - M)}{M - 1} = \frac{2M^t - M - 1}{M - 1} < \frac{2M^t}{M - 1}$$
     (valid for $t = 1$ as well, where the empty sum is $0$ and the expression evaluates to $1 = \frac{M - 1}{M - 1} < \frac{2M}{M - 1}$).

  Combining (1)–(3) and recalling $M - 1 = 2k + 1$:
  $$\Delta_r \ge M^t - k \cdot \frac{2M^t}{M - 1} = \frac{(M - 1 - 2k) M^t}{M - 1} = \frac{M^t}{2k + 1} > 0.$$
  Since $\Delta_r \in \mathbb{Z}$, $\Delta_r \ge 1$.

Finally, because $w \neq o$ and $w$ agrees with $o$ on all forced positions, $w$ must disagree with $o$ on $J_r$ for at least one block $r \in \{0, \dots, s\}$. Hence
$$(\overline{v}_o - \overline{v}_w) \cdot \overline{n} = \sum_{r=0}^s \Delta_r \ge 1 > 0.$$

---

### 4. Proofs of Consequences (1) and (2)

- **Problem 3 (`YES`):** For every $\overline{v} = \overline{v}_o \in V_k$, the vector $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ constructed above satisfies $\overline{v} \cdot \overline{n} > \overline{w} \cdot \overline{n}$ for every $\overline{w} \in V_k \setminus \{\overline{v}\}$ (note also that the strict inequality confirms $\overline{v}_o \neq \overline{v}_w$ whenever $o \neq w$). Moreover, for the scaled positive integer vector $\overline{n}' := (k + 1)\overline{n}$ (so $n'_j \ge k + 1 \ge 2$ for every $j$, and grid size $N' := \sum_{i=1}^{k+1} n'_i > k$), since the exceptional count satisfies $0 \le r_0(w) \le k$ for every orientation $w$ (Duffus–Sands, p. 5), the total number of elements of $\mathbf{k} \times \mathbf{N}'$ captured satisfies
  $$\bigl(\overline{v}_o \cdot \overline{n}' + r_0(o)\bigr) - \bigl(\overline{v}_w \cdot \overline{n}' + r_0(w)\bigr) = (k + 1)(\overline{v}_o - \overline{v}_w) \cdot \overline{n} + r_0(o) - r_0(w) \ge (k + 1) - k = 1 > 0.$$
  Thus $o$ captures strictly more elements of $\mathbf{k} \times \mathbf{N}'$ than every other orientation $w \neq o$ on the maximal antichain encoded by $\overline{n}'$.

- **Problem 4 (`NO`):** Fix any $k \ge 1$ and any $\overline{v} = \overline{v}_o \in V_k$, and suppose for a contradiction that there exist nonnegative real numbers $\mu_1, \dots, \mu_{2^k - 1}$ with $\sum_{l=1}^{2^k - 1} \mu_l = 1$ such that $\overline{v} \le \sum_{l=1}^{2^k - 1} \mu_l \overline{w}_l$ componentwise, where $\{\overline{w}_1, \dots, \overline{w}_{2^k - 1}\} = V_k \setminus \{\overline{v}\}$. Taking the dot product with our strictly positive vector $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ preserves the inequality and yields
  $$\overline{v} \cdot \overline{n} \le \sum_{l=1}^{2^k - 1} \mu_l (\overline{w}_l \cdot \overline{n}) < \sum_{l=1}^{2^k - 1} \mu_l (\overline{v} \cdot \overline{n}) = \overline{v} \cdot \overline{n},$$
  since $\overline{w}_l \cdot \overline{n} < \overline{v} \cdot \overline{n}$ for every $l$ and at least one $\mu_l > 0$. This contradiction shows no such convex combination exists. $\blacksquare$

---

## Scope and Non-Claims

- This proof settles both **Problem 3** (`YES`, even with strict inequality and exceptional elements $r_0$) and **Problem 4** (`NO`) of Duffus and Sands (*E-JC* **12**, 2005, #R17, pp. 30–31), restated in [TARGET.md](TARGET.md), for all integers $k \ge 1$.
- It does **not** address **Problem 5** (p. 31) or earlier open questions in the paper concerning splitting numbers for even $k$.
- This is an internally audited written proof verified by exact pure-integer computation on finite ranges in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
