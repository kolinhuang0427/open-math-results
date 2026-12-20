# Proof: Binary Tightness for Concatenation of Prefix-Closed NFA Languages

**Target:** Čevorová, Jirásková, Mlynárčik, Palmovský, and Šebej, *"Operations on Automata with All States Final"*, `arXiv:1405.5603v1` (*EPTCS* **151**, AFL 2014, pp. 201–215, `doi:10.4204/EPTCS.151.14`), §5 (lines 860–874) & §7 (lines 1339–1341, Table 2 line 1390): whether $\nsc(KL) \le m + n$ for prefix-closed languages is tight over a binary alphabet ($|\Sigma| = 2$).

**Answer:** **YES**, for every $m, n \ge 2$ (in particular all $m, n \ge 3$) and every alphabet $\Sigma$ with $|\Sigma| \ge 2$.

*(Remark: When $m = 1$ or $n = 1$, a 1-state prefix-closed language is either $\{\varepsilon\}$ or $\Gamma^*$ for some $\Gamma \subseteq \Sigma$; if $K = \{\varepsilon\}$ then $\nsc(KL) = n < 1 + n$.)*

---

## Theorem

Let $m, n \ge 2$ and let $\Sigma$ be an alphabet with $|\Sigma| \ge 2$, containing distinct letters $a, b \in \Sigma$. There exist prefix-closed regular languages $K, L \subseteq \Sigma^*$ with $\nsc(K) = m$, $\nsc(L) = n$, and $\nsc(KL) = m + n$.

---

## Construction

For any integer $k \ge 2$, define the incomplete deterministic automaton $D_k = (\{0, 1, \dots, k-1\}, \Sigma, \delta_k, 0, Q_k)$ with all states final ($Q_k = \{0, \dots, k-1\}$) and transitions:
$$\delta_k(i, a) = i + 1 \quad (0 \le i \le k - 2), \qquad \delta_k(k - 1, b) = 0,$$
with all other transitions (including all transitions on $\Sigma \setminus \{a, b\}$) undefined.

Let:
- $K := L(D_m) = \mathrm{pref}\big((a^{m-1} b)^*\big)$, the language of all prefixes of words in $(a^{m-1} b)^*$;
- $L := L(D_n') = \mathrm{pref}\big((b a^{n-1})^*\big)$, where $D_n'$ is identical to $D_n$ except its initial state is $n - 1$ instead of $0$.

*(Explicitly, $D_n' = (\{0, 1, \dots, n-1\}, \Sigma, \delta_n, n-1, Q_n)$.)*

---

## Proof

### 1. Prefix-closedness and upper bound
Every state of $D_m$ and $D_n'$ is final, so $K$ and $L$ are prefix-closed regular languages over $\Sigma$ with $\nsc(K) \le m$ and $\nsc(L) \le n$. The general upper bound $\nsc(KL) \le m + n$ holds by standard NFA concatenation (Theorem in `arXiv:1405.5603v1`, §5, line 872).

### 2. Exact state complexities $\nsc(K) = m$ and $\nsc(L) = n$
- For $K$, consider $\mathcal{G}_K = \{(a^i, a^{m-1-i}) \mid 0 \le i \le m - 1\}$. For each $i$, $a^i a^{m-1-i} = a^{m-1} \in K$. For $0 \le i < i' \le m - 1$, $a^{i'} a^{m-1-i} = a^{m-1+(i'-i)}$ starts with $a^m$; since $\delta_m(m-1, a)$ is undefined, $a^{i'} a^{m-1-i} \notin K$. Thus $\mathcal{G}_K$ is a fooling set of size $m$ for $K$, so $\nsc(K) = m$.
- For $L$, consider $\mathcal{G}_L = \{(b a^j, a^{n-1-j}) \mid 0 \le j \le n - 1\}$. For each $j$, $b a^j a^{n-1-j} = b a^{n-1} \in L$. For $0 \le j < j' \le n - 1$, $b a^{j'} a^{n-1-j} = b a^{n-1+(j'-j)}$ reads $b$ to state $0$ and then $a^{n-1}$ to state $n - 1$, where the next $a$ is undefined, so it is not in $L$. Thus $\mathcal{G}_L$ is a fooling set of size $n$ for $L$, so $\nsc(L) = n$.

### 3. Lower bound $\nsc(KL) \ge m + n$

First note the key structural property of $bb$:
- **Neither $K$ nor $L$ contains any word with the factor $bb$.** Indeed, in $\delta_k$ (for any $k \ge 2$), the only state with a defined $b$-transition is $k - 1$, and $\delta_k(k - 1, b) = 0 \ne k - 1$, where $b$ is undefined. Therefore, if a word $w = uv \in KL$ (with $u \in K, v \in L$) contains the factor $bb$, the cut between $u$ and $v$ must fall *between* the two $b$'s of every occurrence of $bb$ in $w$. In particular:
  1. No word in $KL$ contains two disjoint or overlapping occurrences of $bb$ (i.e., at most one $bb$ factor can appear, and not $bbb$).
  2. For any $x, y \in \Sigma^*$ containing no $bb$, we have $x b b y \in KL$ if and only if $x b \in K$ and $b y \in L$.

Now define the set $\mathcal{F}$ of $m + n$ pairs of strings over $\{a, b\} \subseteq \Sigma$:
$$\mathcal{F} = \{(x_r, y_r) \mid 0 \le r \le m + n - 1\},$$
where
$$(x_i, y_i) := (a^i,\; a^{m-1-i} b b a^{n-1}) \quad (0 \le i \le m - 1),$$
$$(x_{m+j}, y_{m+j}) := (a^{m-1} b b a^j,\; a^{n-1-j}) \quad (0 \le j \le n - 1).$$

We verify that $\mathcal{F}$ is a fooling set for $KL$:

- **(F1)** For every $r \in \{0, \dots, m + n - 1\}$,
  $$x_r y_r = a^{m-1} b b a^{n-1} = (a^{m-1} b)(b a^{n-1}) \in KL,$$
  since $a^{m-1} b \in K$ ($\delta_m(0, a^{m-1} b) = 0$) and $b a^{n-1} \in L$ ($\delta_n(n-1, b a^{n-1}) = n - 1$).

- **(F2)** Let $0 \le r < s \le m + n - 1$. There are three cases:
  1. **$0 \le r < s \le m - 1$:** Write $r = i$, $s = i'$ with $i < i'$. Then
     $$x_r y_s = a^{m-1-(i'-i)} b b a^{n-1}.$$
     By property (2) above, $x_r y_s \in KL$ would imply $a^{m-1-(i'-i)} b \in K$. However, $0 \le m - 1 - (i' - i) \le m - 2$, so reading $a^{m-1-(i'-i)}$ in $D_m$ leaves the automaton in state $m - 1 - (i' - i) \ne m - 1$, where $b$ is undefined. Hence $x_r y_s \notin KL$.
  2. **$m \le r < s \le m + n - 1$:** Write $r = m + j$, $s = m + j'$ with $0 \le j < j' \le n - 1$. Then
     $$x_s y_r = a^{m-1} b b a^{n-1+(j'-j)}.$$
     By property (2), $x_s y_r \in KL$ would imply $b a^{n-1+(j'-j)} \in L$. However, $n - 1 + (j' - j) \ge n$, and reading $b a^{n-1}$ in $D_n'$ reaches state $n - 1$, where the next $a$ is undefined. Hence $x_s y_r \notin KL$.
  3. **$0 \le r \le m - 1$ and $m \le s \le m + n - 1$:** Write $r = i$, $s = m + j$. Then
     $$x_s y_r = a^{m-1} b b a^{j + m - 1 - i} b b a^{n-1},$$
     which contains two distinct occurrences of the factor $bb$. By property (1), $x_s y_r \notin KL$.

Thus $\mathcal{F}$ is a fooling set of size $m + n$ for $KL$. By the fooling-set lemma (Lemma `le:fool` of `arXiv:1405.5603v1`), $\nsc(KL) \ge m + n$, and therefore $\nsc(KL) = m + n$. $\square$
