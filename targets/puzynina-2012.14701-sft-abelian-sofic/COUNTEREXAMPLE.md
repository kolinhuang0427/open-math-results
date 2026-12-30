# Counterexample: A 4-Letter, Order-3 SFT Whose Abelian Closure Is Not Sofic

## Answer to `problem:SFT_sofic` (`arXiv:2012.14701v1`, `AbClosNonBinary.tex:1586-1588`)

**NO** (under the paper's working language-based definition $\mathcal{A}_{\mathrm{lang}}(X)$, `AbClosNonBinary.tex:254-267` and §6 Example 4 `L1519-1556`). There exists a subshift of finite type $X$ over the $4$-letter alphabet $\Sigma = \{a, b, c, d\}$ of order $3$ (window size $3$) whose abelian closure $\mathcal{A}_{\mathrm{lang}}(X)$ is **not sofic**. The same counterexample works under **both** the one-sided ($\Sigma^\mathbb{N}$) and two-sided ($\Sigma^\mathbb{Z}$) definitions of subshift (`AbClosNonBinary.tex:254-267, 1463`).

> **Note on conflicting definitions in `arXiv:2012.14701v1`.** `AbClosNonBinary.tex` states two non-equivalent definitions of $\mathcal{A}(X)$ for a subshift $X$:
> - **Working definition ($\mathcal{A}_{\mathrm{lang}}(X)$, §1 `L254-267`):** all infinite words $\mathbf{y}$ whose every finite factor is abelian equivalent to some finite factor of a word in $X$ (i.e., $\forall u \in \mathcal{L}(\mathbf{y}),\, \exists v \in \mathcal{L}(X),\, u \sim_{\mathrm{ab}} v$).
> - **Literal §6 formal definition ($\mathcal{A}_{\mathrm{union}}(X)$, `L1458-1461`):** $\bigcup_{\mathbf{x} \in X} \mathcal{A}(\mathbf{x})$.
>
> The formal definition at `L1458-1461` is an internal inconsistency/typo in `2012.14701v1`: §6 Example 4 (`L1519-1556`) explicitly proves ${}^\omega c w d^\omega \in \mathcal{A}(X)$ (for $|w|_a = |w|_b$) by matching factors against three distinct words of $X$ (`L1542-1547`), and fails under literal $\mathcal{A}_{\mathrm{union}}(X)$ at $w = aabb$ (any $\mathbf{x} \in X$ containing a factor abelian equivalent to $caabbd$ must be a shift of ${}^\omega c(ab)^2 d^\omega$, which lacks any factor abelian equivalent to $caa$); moreover, $\mathcal{A}_{\mathrm{union}}(X)$ need not be closed for general sets of words (e.g., $\{0^n 1^\omega : n \ge 1\}$), contradicting `L267`. Below, we prove $\mathcal{A}_{\mathrm{lang}}(X)$ is not sofic. Under literal $\mathcal{A}_{\mathrm{union}}(X)$, Step 1 fails for every $n \ge 2$ (any $\mathbf{x} \in X$ with a factor abelian equivalent to $c a^n b^n d$ must be a shift of ${}^\omega c(ab)^n d^\omega$ or $c^k(ab)^n d^\omega$, which lacks any factor abelian equivalent to $ca^2$), giving $\mathcal{L}(\mathcal{A}_{\mathrm{union}}(X)) \cap c a^+ b^+ d = \{cabd\}$. Checking how `L1458-1461` appears in the *Discrete Mathematics* 347(9) (2024) Version of Record (`doi:10.1016/j.disc.2024.114069`) remains a residual.

---

## Construction

Let $\Sigma = \{a, b, c, d\}$. Define the set of $14$ allowed length-$3$ words
$$W_3 = \{ccc, cca, caa, cab, aaa, aba, abd, baa, bab, bbb, bba, bbd, bdd, ddd\},$$
and set $\mathcal{F} = \Sigma^3 \setminus W_3$ ($|\mathcal{F}| = 64 - 14 = 50$). Let $X = X_{\mathcal{F}}$ be the corresponding order-$3$ subshift of finite type:
- in the two-sided setting, $X = \{x \in \Sigma^\mathbb{Z} : x_{[i,i+2]} \in W_3 \text{ for all } i \in \mathbb{Z}\}$;
- in the one-sided setting, $X^+ = \{x \in \Sigma^\mathbb{N} : x_{[i,i+2]} \in W_3 \text{ for all } i \in \mathbb{N}\}$.

Equivalently, $X$ is the set of bi-infinite walks on the order-$3$ de Bruijn (Rauzy) graph $G_3 = (V_3, E_3)$ with $8$ vertices
$$V_3 = \{cc, ca, aa, ab, ba, bb, bd, dd\}$$
and $14$ directed edges (one per word $xyz \in W_3$, from $xy$ to $yz$):
- $cc \to cc$ ($ccc$), $cc \to ca$ ($cca$),
- $ca \to aa$ ($caa$), $ca \to ab$ ($cab$),
- $aa \to aa$ ($aaa$),
- $ab \to ba$ ($aba$), $ab \to bd$ ($abd$),
- $ba \to aa$ ($baa$), $ba \to ab$ ($bab$),
- $bb \to bb$ ($bbb$), $bb \to ba$ ($bba$), $bb \to bd$ ($bbd$),
- $bd \to dd$ ($bdd$),
- $dd \to dd$ ($ddd$).

Every vertex of $G_3$ has in-degree $\ge 1$ and out-degree $\ge 1$ ($G_3$ is essential):
- `cc`: in `{cc}`, out `{cc, ca}`;
- `ca`: in `{cc}`, out `{aa, ab}`;
- `aa`: in `{ca, ba, aa}`, out `{aa}`;
- `ab`: in `{ca, ba}`, out `{ba, bd}`;
- `ba`: in `{ab, bb}`, out `{aa, ab}`;
- `bb`: in `{bb}`, out `{bb, ba, bd}`;
- `bd`: in `{ab, bb}`, out `{dd}`;
- `dd`: in `{bd, dd}`, out `{dd}`.

Consequently, **every** finite word of length $\ge 3$ avoiding $\mathcal{F}$ (i.e., every finite walk on $G_3$ of length $\ge 1$), plus every factor of length $\le 2$ occurring in $W_3$, extends infinitely to both the left and the right in $G_3$, and therefore lies in $\mathcal{L}(X)$ (and in $\mathcal{L}(X^+)$).

*(In particular, $X$ is nonempty and contains the explicit infinite families ${}^\omega c (ab)^n d^\omega$ for $n \ge 1$, ${}^\omega c (ab)^s a^\omega$, ${}^\omega b (ab)^r d^\omega$, ${}^\omega b a^\omega$, ${}^\omega c a^\omega$, ${}^\omega b d^\omega$, ${}^\omega c^\omega$, ${}^\omega d^\omega$, ${}^\omega a^\omega$, ${}^\omega b^\omega$.)*

---

## Proof that $\mathcal{A}_{\mathrm{lang}}(X)$ Is Not Sofic

We write $\Psi(w) = (|w|_a, |w|_b, |w|_c, |w|_d)$ for the Parikh vector of a finite word $w \in \Sigma^*$, and $u \sim_{\mathrm{ab}} v$ if $\Psi(u) = \Psi(v)$. Recall that a subshift $Y$ is sofic if and only if its factor language $\mathcal{L}(Y)$ is regular. (Indeed, if $Y$ is presented by a finite edge-labeled directed graph $\mathcal{G}$, passing to the essential subgraph yields a finite automaton in which all states are initial and accepting that recognizes $\mathcal{L}(Y)$.)

We prove that for **both** $Y = \mathcal{A}_{\mathrm{lang}}(X)$ and $Y = \mathcal{A}_{\mathrm{lang}}(X^+)$,
$$\mathcal{L}(Y) \cap c a^+ b^+ d = \{c a^n b^n d : n \ge 1\}.$$

### Step 1: $c a^n b^n d \in \mathcal{L}(Y)$ for every integer $n \ge 1$

Fix any $n \ge 1$ and consider the infinite word
$$\tilde{y}_n = {}^\omega c \, a^n b^n \, d^\omega \in \Sigma^\mathbb{Z}$$
(and, for the one-sided case, its suffix $y_n = c \, a^n b^n \, d^\omega \in \Sigma^\mathbb{N}$). We show that every finite factor $f$ of $\tilde{y}_n$ is abelian equivalent to a word $g \in \mathcal{L}(X)$ (which also lies in $\mathcal{L}(X^+)$ since $G_3$ is essential). Write $f = c^k a^r b^s d^l$ with $k, l \ge 0$ and $0 \le r, s \le n$:

1. **$r = 0$ and $s = 0$:** Since $f$ is a factor of ${}^\omega c a^n b^n d^\omega$ with $n \ge 1$, we cannot have both $k \ge 1$ and $l \ge 1$. Thus $f = c^k$ or $f = d^l$, which is a factor of ${}^\omega c^\omega \in X$ or ${}^\omega d^\omega \in X$.
2. **$k \ge 1$ and $l \ge 1$:** Since $f$ contains both $c$ and $d$, it must contain the entire middle block $a^n b^n$, so $r = s = n$. Take $g = c^k (ab)^n d^l$. Every length-$3$ factor of $g$ lies in $\{ccc, cca, cab, aba, bab, abd, bdd, ddd\} \subseteq W_3$, so $g \in \mathcal{L}(X)$ and $f \sim_{\mathrm{ab}} g$. (Check $n = 1$: $g = c^k a b d^l$ uses `ccc, cca, cab, abd, bdd, ddd` $\subseteq W_3$.)
3. **$k \ge 1$ and $l = 0$:**
   - If $s = 0$: take $g = c^k a^r$, whose length-$3$ factors lie in $\{ccc, cca, caa, aaa\} \subseteq W_3$, so $g \in \mathcal{L}(X)$ and $f \sim_{\mathrm{ab}} g$.
   - If $s \ge 1$: because $f$ contains $c$ and at least one $b$, it must contain all $n$ occurrences of $a$, so $r = n \ge s \ge 1$. Take $g = c^k (ab)^s a^{n-s}$. Every length-$3$ factor of $g$ lies in $\{ccc, cca, cab, aba, bab, baa, aaa\} \subseteq W_3$, so $g \in \mathcal{L}(X)$ and $f \sim_{\mathrm{ab}} g$. (Check edge cases: $s = n = 1$ gives $c^k ab$, using `ccc, cca, cab`; $s = 1, n = 2$ gives $c^k aba$, using `ccc, cca, cab, aba`; $s = 1, n \ge 3$ adds `baa, aaa`; $s \ge 2$ adds `bab`.)
4. **$k = 0$ and $l \ge 1$:**
   - If $r = 0$: take $g = b^s d^l$, whose length-$3$ factors lie in $\{bbb, bbd, bdd, ddd\} \subseteq W_3$, so $g \in \mathcal{L}(X)$ and $f \sim_{\mathrm{ab}} g$.
   - If $r \ge 1$: because $f$ contains at least one $a$ and $d$, it must contain all $n$ occurrences of $b$, so $s = n \ge r \ge 1$. Take $g = b^{n-r} (ab)^r d^l$. Every length-$3$ factor of $g$ lies in $\{bbb, bba, bab, aba, abd, bdd, ddd\} \subseteq W_3$, so $g \in \mathcal{L}(X)$ and $f \sim_{\mathrm{ab}} g$. (Check edge cases: $r = n = 1$ gives $ab d^l$, using `abd, bdd, ddd`; $r = n \ge 2$ uses `aba, bab, abd, bdd, ddd`; $r = 1, n = 2$ gives $bab d^l$, using `bab, abd, bdd, ddd`; $r = 1, n \ge 3$ adds `bba, bbb`.)
5. **$k = 0$ and $l = 0$:** Here $f = a^r b^s$ ($0 \le r, s \le n$). Take $g = b^s a^r$. Every length-$3$ factor of $g$ lies in $\{bbb, bba, baa, aaa\} \subseteq W_3$, so $g \in \mathcal{L}(X)$ and $f \sim_{\mathrm{ab}} g$.

(When $|g| \le 2$, $g$ is directly a factor of a word in $W_3$ — specifically, $g \in \{a, b, c, d, aa, ab, ba, bb, ca, bd, cc, dd\}$, all of which appear as factors of $W_3$, hence in $\mathcal{L}(X)$.)

Therefore $\tilde{y}_n \in \mathcal{A}_{\mathrm{lang}}(X)$ (and $y_n \in \mathcal{A}_{\mathrm{lang}}(X^+)$), so $c a^n b^n d \in \mathcal{L}(Y)$ for all $n \ge 1$.

### Step 2: $c a^n b^m d \notin \mathcal{L}(Y)$ whenever $n \neq m$ ($n, m \ge 1$)

Suppose for a contradiction that $c a^n b^m d \in \mathcal{L}(Y)$ for some $n, m \ge 1$. Then there exists a finite word $u \in \mathcal{L}(X)$ with $\Psi(u) = (n, m, 1, 1)$, i.e., $|u|_c = 1$, $|u|_d = 1$, $|u|_a = n$, and $|u|_b = m$.

Inspecting all $14$ words in $W_3$:
1. The only words in $W_3$ containing $c$ are $\{ccc, cca, caa, cab\}$. In none of these does $c$ appear after $a, b,$ or $d$. Hence no letter in $\{a, b, d\}$ can precede $c$ in $u$; since $|u|_c = 1$, $u$ must begin with $c$.
2. The only words in $W_3$ containing $d$ are $\{abd, bbd, bdd, ddd\}$. In none of these does $d$ appear before $a, b,$ or $c$. Hence no letter in $\{a, b, c\}$ can follow $d$ in $u$; since $|u|_d = 1$, $u$ must end with $d$.

Thus $u = c v d$ for some $v \in \{a, b\}^*$ with $|v|_a = n \ge 1$ and $|v|_b = m \ge 1$. Because $u \in \mathcal{L}(X)$ and $|u| = n + m + 2 \ge 4$, every length-$3$ factor of $u$ belongs to $W_3$. The prefix of length $3$ of $u$ begins with $c$ and contains only letters from $\{a, b\}$ in positions $2, 3$, so it must be either $caa$ or $cab$.
- If $u$ began with $caa$, then since the only word in $W_3$ starting with $aa$ is $aaa$, by induction every letter after $c$ in $u$ would be $a$, contradicting that $u$ ends with $d$.
- Hence $u$ begins with $cab$. Now track the trailing length-$2$ factor (a vertex of $G_3$) as we read $u$ from index $3$ to index $|u|$:
  - Immediately after reading `cab`, the state is `ab` and the consumed word is $c (ab)^1$ (balance $|w|_a - |w|_b = 0$).
  - From state `ab`, the only outgoing edges in $G_3$ are `aba` (moving to state `ba`) and `abd` (emitting $d$, which terminates $u$ with consumed word $c(ab)^r d$).
  - From state `ba`, the only outgoing edges in $G_3$ are `baa` (moving to state `aa`, from which the only outgoing edge is `aaa`, making it impossible to ever emit $d$) and `bab` (moving back to state `ab`, completing another `ab` block).

By induction, $u$ must equal $c (ab)^r d$ for some integer $r \ge 1$. Therefore $n = |u|_a = r = |u|_b = m$. Contradiction!

### Step 3: Non-soficity

By Steps 1 and 2, $\mathcal{L}(Y) \cap c a^+ b^+ d = \{c a^n b^n d : n \ge 1\}$. Since $c a^+ b^+ d$ is a regular language and regular languages are closed under intersection, if $\mathcal{L}(Y)$ were regular then $L := \{c a^n b^n d : n \ge 1\}$ would be regular. However, for any distinct $i, j \ge 1$, the suffix $b^i d$ distinguishes $c a^i$ from $c a^j$ ($c a^i b^i d \in L$ while $c a^j b^i d \notin L$), so $L$ has infinitely many Myhill–Nerode equivalence classes and is not regular. Hence $\mathcal{L}(Y)$ is not regular, and $\mathcal{A}_{\mathrm{lang}}(X)$ (and $\mathcal{A}_{\mathrm{lang}}(X^+)$) is **not sofic**. $\square$

---

## Remark

Notice that §6 Definition (`AbClosNonBinary.tex:1448-1452`) defines SFTs without requiring irreducibility, and §6 contains four examples: Examples 1 (`L1466-1471`, golden mean SFT, $\mathcal{F} = \{11\}$) and 2 (`L1478-1504`, $3$-letter SFT, $\mathcal{F} = \{aa, ac, ba, bb, cb\}$, strongly connected graph $a \to b \to c \to a$ plus $c \to c$) are irreducible (and mixing), whereas Examples 3 (`L1508-1516`, binary order-$6$ SFT) and 4 (`L1519-1556`, $4$-letter sofic shift) are reducible. Our counterexample $X$ is reducible (leaving the irreducible/transitive SFT variant — cf. the authors' commented note at `L1617`, `"with strongly connected Rauzy graph"` — open as a separate refinement). Also note that $X$ is a $4$-letter order-$3$ SFT; we did not check whether a smaller alphabet (e.g., binary, cf. `L1618`) suffices.
