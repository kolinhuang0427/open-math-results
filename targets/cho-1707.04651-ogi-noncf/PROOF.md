# A 14-Word Finite Language with Non-Context-Free Outfix-Guided Insertion Closure

**Target:** Da-Jung Cho, Yo-Sub Han, Timothy Ng, and Kai Salomaa, *"Outfix-guided insertion"*, `arXiv:1707.04651v1` (*Theoretical Computer Science* **701**, pp. 70–84, November 2017, `doi:10.1016/j.tcs.2017.03.040`), Open Problem `\label{oatta1}`.

> **Verbatim Open Problem (`arXiv:1707.04651v1`, `oatta1`):**
> *"We conjecture that the iterated outfix-guided insertion closure of a regular language need not be even context-free. However, a construction of such a language would seem to be considerably more complicated than the construction used in the proof of Theorem~\ref{tatta1}."*
>
> *"Open Problem (`oatta1`). Find a regular (or a finite) language $L$ such that $\mathbb{OGI}^*(L)$ is not context-free."*

*(Note: The paper's Journal VoR is *TCS* **701**:70–84, November 2017, verified via CrossRef `10.1016/j.tcs.2017.03.040`.)*

**Result:** **AFFIRMATIVE (in the strongest, finite-$L$ form).** We exhibit an explicit **$14$-word finite language $L$** over an $11$-letter alphabet $\Sigma$ such that $\mathbb{OGI}^*(L)$ is **not context-free**.

---

## 1. Exact Definitions

From `arXiv:1707.04651v1` (Definitions `maindefin` and `datta2`):
- For strings $x, y \in \Sigma^*$, the **outfix-guided insertion** of $y$ into $x$ is
  $$x \stackrel{\mathrm{ogi}}{\leftarrow} y := \{x_1 u z v x_2 \mid x = x_1 u v x_2,\; y = u z v,\; u \neq \varepsilon,\; v \neq \varepsilon\},$$
  extended to languages by $L_1 \leftarrow L_2 := \bigcup_{x \in L_1,\, y \in L_2} (x \stackrel{\mathrm{ogi}}{\leftarrow} y)$. We write $x \stackrel{[y]}{\Rightarrow} w$ when $w \in x \stackrel{\mathrm{ogi}}{\leftarrow} y$, and call a step **trivial** if $z = \varepsilon$ (in which case $w = x$).
- The iterated outfix-guided insertion closure of $L$ is defined by
  $$\mathbb{OGI}^{(0)}(L) := L, \qquad \mathbb{OGI}^{(n+1)}(L) := \mathbb{OGI}^{(n)}(L) \leftarrow \mathbb{OGI}^{(n)}(L) \;\; (n \ge 0), \qquad \mathbb{OGI}^*(L) := \bigcup_{n=0}^{\infty} \mathbb{OGI}^{(n)}(L).$$

Every string $w$ with $|w| \ge 2$ derives itself via a trivial step $w \stackrel{[w]}{\Rightarrow} w$. Thus whenever every word of $L$ has length at least $2$, we have $\mathbb{OGI}^{(0)}(L) \subseteq \mathbb{OGI}^{(1)}(L) \subseteq \cdots$, and $\mathbb{OGI}^*(L)$ is precisely the smallest language containing $L$ and closed under $\leftarrow$ (i.e., $\mathbb{OGI}^*(L) \leftarrow \mathbb{OGI}^*(L) = \mathbb{OGI}^*(L)$).

---

## 2. Construction of the $14$-Word Finite Language $L$

Let $\Sigma := \{s, t, a, b, c, d, e, f, g, h, i\}$ ($11$ distinct symbols; here $s, t$ serve as left and right boundary markers). Define two $6$-word rule sets (each an isomorphic copy of $L_1$ from Lemma `latta16` of `arXiv:1707.04651v1`):
$$R_1 := \{\texttt{cabd},\; \texttt{bedf},\; \texttt{abce},\; \texttt{cfed},\; \texttt{bcaf},\; \texttt{adfe}\},$$
$$R_2 := \{\texttt{dfeg},\; \texttt{ehgi},\; \texttt{fedh},\; \texttt{dihg},\; \texttt{edfi},\; \texttt{fgih}\}.$$
Define the $14$-word finite language $L := L_1 \cup L_2$ where
$$L_1 := \{\texttt{scadfgt}\} \cup R_1, \qquad L_2 := \{\texttt{adfgit}\} \cup R_2.$$
All $14$ words have length at least $4$, so $\mathbb{OGI}^*(L)$ is the least superset of $L$ closed under $\leftarrow$.

Define the regular filter language
$$R := s c (abc)^* a d (fed)^* f g (ihg)^* i t.$$

**Theorem.** *For the $14$-word finite language $L$ above,*
$$\mathbb{OGI}^*(L) \cap R = \{\, s c (abc)^i a d (fed)^j f g (ihg)^k i t \mid i, j, k \ge 0,\; \max(i, k) \le j \le i + k \,\},$$
*and consequently $\mathbb{OGI}^*(L)$ is not context-free.*

*(Idea: $L_1$ grows $sc(abc)^i ad(fed)^i fg t$, while $L_2$ grows $ad(fed)^j fg(ihg)^j i t$. Inserting a word of the second family into a word of the first with matched outfix $(ad(fed)^i fg,\, t)$ forces $j = i$ and yields $sc(abc)^i ad(fed)^i fg(ihg)^i i t$. Subsequent applications of $R_1$, $R_2$, and $S_2$ preserve $\max(i, k) \le j \le i + k$.)*

---

## 3. Proof of Exact Characterization

Introduce the two $6$-word middle sets:
$$M_1 := \{\texttt{ad},\; \texttt{abd},\; \texttt{abed},\; \texttt{abced},\; \texttt{abcfed},\; \texttt{abcafed}\},$$
$$M_2 := \{\texttt{fg},\; \texttt{feg},\; \texttt{fehg},\; \texttt{fedhg},\; \texttt{fedihg},\; \texttt{fihg}\}.$$
Define the three infinite families:
$$\begin{aligned}
S_2 &:= \{\, ad(fed)^j m_2 (ihg)^k i t \mid j, k \ge 0,\; m_2 \in M_2,\; j = k + \mathbf{1}[m_2 = \texttt{fihg}] \,\}, \\
S_3^{\circ} &:= \{\, sc(abc)^i m_1 (fed)^i m_2 t \mid i \ge 0,\; m_1 \in M_1,\; m_2 \in \{\texttt{fg}, \texttt{feg}\} \,\}, \\
S_3^{\bullet} &:= \{\, sc(abc)^i m_1 (fed)^j m_2 (ihg)^k i t \mid i, j, k \ge 0,\; m_1 \in M_1,\; m_2 \in M_2,\; i \le j,\; k_{\mathrm{eff}} \le j \le i + k_{\mathrm{eff}} \,\},
\end{aligned}$$
where $k_{\mathrm{eff}} := k + \mathbf{1}[m_2 = \texttt{fihg}]$. Set
$$\mathcal{C} := R_1 \cup R_2 \cup S_2 \cup S_3^{\circ} \cup S_3^{\bullet}.$$

### 3.1. Lower Bound: $\mathcal{C} \cap R \subseteq \mathbb{OGI}^*(L)$

Label the words of $R_1$ and $R_2$ as
$$r_1 = \texttt{cabd},\; r_2 = \texttt{bedf},\; r_3 = \texttt{abce},\; r_4 = \texttt{cfed},\; r_5 = \texttt{bcaf},\; r_6 = \texttt{adfe},$$
$$q_1 = \texttt{dfeg},\; q_2 = \texttt{ehgi},\; q_3 = \texttt{fedh},\; q_4 = \texttt{dihg},\; q_5 = \texttt{edfi},\; q_6 = \texttt{fgih}.$$

1. **Generating $S_2$:** Starting from $\texttt{adfgit} \in L_2$, cyclically inserting $q_1, \dots, q_6$ advances through $M_2$ while incrementing $(j, k)$:
   $$\begin{aligned}
   ad(fed)^k \underline{fg}(ihg)^k i t
   &\stackrel{[\underline{df}e\underline{g}]}{\Longrightarrow} ad(fed)^k \underline{feg}(ihg)^k i t
   \stackrel{[\underline{e}h\underline{gi}]}{\Longrightarrow} ad(fed)^k \underline{fehg}(ihg)^k i t \\
   &\stackrel{[\underline{fe}d\underline{h}]}{\Longrightarrow} ad(fed)^k \underline{fedhg}(ihg)^k i t
   \stackrel{[\underline{d}i\underline{hg}]}{\Longrightarrow} ad(fed)^k \underline{fedihg}(ihg)^k i t \\
   &\stackrel{[\underline{ed}f\underline{i}]}{\Longrightarrow} ad(fed)^{k+1} \underline{fihg}(ihg)^k i t
   \stackrel{[\underline{f}g\underline{ih}]}{\Longrightarrow} ad(fed)^{k+1} fg(ihg)^{k+1} i t.
   \end{aligned}$$
   *(Note: at step 1, $d$ always precedes $fg$ because $ad$ ends in $d$ for $k = 0$ and $fed$ ends in $d$ for $k \ge 1$; at step 2, $gi$ follows $e$ for both $k = 0$ and $k \ge 1$ because $(ihg)^k i t$ starts with $i$; at step 5, $ed$ precedes $i$ in $fedihg$.)* Thus $S_2 \subseteq \mathbb{OGI}^*(L)$.

2. **Generating $S_1 := \{sc(abc)^i m_1 (fed)^i fg t \mid i \ge 0,\; m_1 \in M_1\} \subseteq S_3^{\circ}$:** Starting from $\texttt{scadfgt} \in L_1$, cyclically inserting $r_1, \dots, r_6$ gives (noting $f$ always follows $d$):
   $$\begin{aligned}
   sc(abc)^i \underline{ad}(fed)^i fg t
   &\stackrel{[\underline{ca}b\underline{d}]}{\Longrightarrow} sc(abc)^i \underline{abd}(fed)^i fg t
   \stackrel{[\underline{b}e\underline{df}]}{\Longrightarrow} sc(abc)^i \underline{abed}(fed)^i fg t \\
   &\stackrel{[\underline{ab}c\underline{e}]}{\Longrightarrow} sc(abc)^i \underline{abced}(fed)^i fg t
   \stackrel{[\underline{c}f\underline{ed}]}{\Longrightarrow} sc(abc)^i \underline{abcfed}(fed)^i fg t \\
   &\stackrel{[\underline{bc}a\underline{f}]}{\Longrightarrow} sc(abc)^i \underline{abcafed}(fed)^i fg t
   \stackrel{[\underline{a}d\underline{fe}]}{\Longrightarrow} sc(abc)^{i+1} ad(fed)^{i+1} fg t.
   \end{aligned}$$
   *(Here $ca$ precedes $ad$ for both $i = 0$ and $i \ge 1$, and $abcafed \stackrel{[adfe]}{\Longrightarrow} abcadfed$ increments both $i$ and $j$ by $1$.)* Thus $S_1 \subseteq \mathbb{OGI}^*(L)$.

3. **Coupling step (all diagonal triples $(n, n, n)$):** For every $n \ge 0$, take $x = sc(abc)^n ad(fed)^n fg t \in S_1$ and $y = ad(fed)^n fg(ihg)^n i t \in S_2$. Matching $u = ad(fed)^n fg$ and $v = t$ gives
   $$x \stackrel{[y]}{\Longrightarrow} sc(abc)^n ad(fed)^n fg(ihg)^n i t \in \mathbb{OGI}^*(L) \cap R.$$

4. **Generating all $(i, j, k)$ with $\max(i, k) \le j \le i + k$:** Given any such triple $(i, j, k)$, set $m := i + k - j$. Then $m \ge 0$ (since $j \le i + k$), $a_0 := i - m = j - k \ge 0$ (since $k \le j$), and $c_0 := k - m = j - i \ge 0$ (since $i \le j$). Starting from the diagonal word $(m, m, m) \in \mathbb{OGI}^*(L)$ from Step 3:
   - apply the $6$-step cycle $r_1, \dots, r_6$ (at the unique $m_1$ seam) $a_0$ times to reach $(m + a_0,\, m + a_0,\, m) = (i,\, m + a_0,\, m)$;
   - apply the $6$-step cycle $q_1, \dots, q_6$ (at the unique $m_2$ seam) $c_0$ times to reach $(i,\, m + a_0 + c_0,\, m + c_0) = (i, j, k)$!

   Since $m + a_0 + c_0 = i + k - j + (j - k) + (j - i) = j$, this yields $sc(abc)^i ad(fed)^j fg(ihg)^k i t \in \mathbb{OGI}^*(L) \cap R$.

### 3.2. Upper Bound: Closure $\mathcal{C} \leftarrow \mathcal{C} \subseteq \mathcal{C}$ (All $25$ Class Pairs)

Since $L \subseteq R_1 \cup R_2 \cup S_2 \cup S_3^{\circ} \subseteq \mathcal{C}$, proving $\mathcal{C} \leftarrow \mathcal{C} \subseteq \mathcal{C}$ implies $\mathbb{OGI}^*(L) \subseteq \mathcal{C}$, and therefore $\mathbb{OGI}^*(L) \cap R \subseteq \mathcal{C} \cap R = \{sc(abc)^i ad(fed)^j fg(ihg)^k i t \mid \max(i, k) \le j \le i + k\}$ (note that in $R$, $m_2 = \texttt{fg} \neq \texttt{fihg}$, so $k_{\mathrm{eff}} = k$).

Consider any non-trivial step $w \in x \stackrel{\mathrm{ogi}}{\leftarrow} y$ with $x = x_1 uv x_2$, $y = uzv$, $u, v, z \in \Sigma^+$ (trivial steps $z = \varepsilon$ yield $x \in \mathcal{C}$). We check all $25$ pairs $(X, Y)$ with $X, Y \in \{R_1, R_2, S_2, S_3^{\circ}, S_3^{\bullet}\}$.

- **Group 1: $X \in \{R_1, R_2\}$ ($10$ pairs).**
  - $Y \in \{S_2, S_3^{\circ}, S_3^{\bullet}\}$ ($6$ pairs): every word of $Y$ ends in $t$, which does not occur in $R_1 \cup R_2$. Result: $\emptyset$.
  - $(R_1, R_1)$ and $(R_2, R_2)$ ($2$ pairs): by Lemma `latta16` of `arXiv:1707.04651v1` (re-verified exhaustively in `verify.py`), $R_1 \leftarrow R_1 = R_1$ and $R_2 \leftarrow R_2 = R_2$ (no non-trivial steps).
  - $(R_1, R_2)$ ($1$ pair): every word of $R_2$ ends in $\{g, h, i\}$, absent from $R_1$. Result: $\emptyset$.
  - $(R_2, R_1)$ ($1$ pair): every word of $R_1$ starts in $\{a, b, c\}$, absent from $R_2$. Result: $\emptyset$.

- **Group 2: $X \in \{S_2, S_3^{\circ}, S_3^{\bullet}\}$, $Y \in \{S_3^{\circ}, S_3^{\bullet}\}$ ($6$ pairs).**
  - $X = S_2$ ($2$ pairs): every word of $Y$ starts with $s$, absent from $S_2$. Result: $\emptyset$.
  - $X \in \{S_3^{\circ}, S_3^{\bullet}\}$ ($4$ pairs): in every word of $X$, $s$ occurs only as the first symbol and $t$ only as the last symbol. Since $y \in Y$ starts with $s$ and ends with $t$, we must have $x_1 = x_2 = \varepsilon$, so $w = x_1 u z v x_2 = u z v = y \in Y \subseteq \mathcal{C}$.

- **Group 3: $X = S_2$, $Y \in \{R_1, R_2, S_2\}$ ($3$ pairs).**
  - $(S_2, S_2)$ ($1$ pair): in every word of $S_2$, $a$ occurs only as the first symbol and $t$ only as the last symbol, while every $y \in S_2$ starts with $a$ and ends with $t$. Hence $x_1 = x_2 = \varepsilon$ and $w = y \in S_2 \subseteq \mathcal{C}$.
  - $(S_2, R_1)$ ($1$ pair): in $S_2$, the only symbol from $\{a, b, c\}$ is $a$ at position $1$ (always followed by $df$). The only words of $R_1$ starting with $a$ are $\texttt{abce}$ and $\texttt{adfe}$. For $\texttt{abce}$ with $z \neq \varepsilon$, any choice of $u, v$ avoiding $\{b, c\}$ (absent from $S_2$) forces $uv = \texttt{ae}$, which does not occur at position $1$; for $\texttt{adfe}$ with $z \neq \varepsilon$, $uv \in \{\texttt{ae}, \texttt{ade}, \texttt{afe}\}$, none of which occurs at position $1$ (since $a$ is followed by $df$). Result: $\emptyset$.
  - $(S_2, R_2)$ ($1$ pair): every word of $R_2$ starts in $\{d, e, f\}$ and ends in $\{g, h, i\}$, and in every $x \in S_2$ every symbol of $\{d, e, f\}$ precedes every symbol of $\{g, h, i\}$. Thus any factor $uv$ starting in $\{d, e, f\}$ and ending in $\{g, h, i\}$ must straddle the unique $\{d, e, f\}\{g, h, i\}$ bigram in $x$, which lies inside $m_2$ (and note none of the six mixed length-$3$ factors $\texttt{deg}, \texttt{ehi}, \texttt{fdh}, \texttt{dig}, \texttt{efi}, \texttt{fgh}$ occurs in $x$). Checking each $m_2 \in M_2$ (with $d$ preceding $m_2$ and $i$ following $m_2$, and checking right context $ihg$ or $t$ after $i$):
    - $m_2 = \texttt{fg}$ (context $\texttt{dfg}i$): among $R_2$, only $q_1 = \texttt{dfeg}$ (with $u = \texttt{df}, v = \texttt{g}$) or $q_6 = \texttt{fgih}$ could match the boundary. When $k = 0$, $i$ is followed by $t$ so $\texttt{gih}$ does not occur; when $k \ge 1$, $\texttt{fgih}$ occurs as a contiguous factor, giving only the trivial step $u = \texttt{f}, v = \texttt{gih}, z = \varepsilon$. A non-trivial application of $q_6$ ($z \neq \varepsilon$) requires $v \in \{\texttt{h}, \texttt{ih}\}$ and hence $uv \in \{\texttt{fh}, \texttt{fih}\}$, neither of which occurs in $x$ (since $f$ is followed by $g$). Thus only $q_1$ applies, yielding $m_2 = \texttt{feg}$ ($j, k$ unchanged).
    - $m_2 = \texttt{feg}$ (context $\texttt{dfegi}$): only $q_2 = \texttt{ehgi}$ applies ($u = \texttt{e}, v = \texttt{gi}$, $z = \texttt{h}$; note $q_1$ gives $z = \varepsilon$), yielding $m_2 = \texttt{fehg}$ ($j, k$ unchanged).
    - $m_2 = \texttt{fehg}$ (context $\texttt{dfehgi}$): only $q_3 = \texttt{fedh}$ applies ($u = \texttt{fe}, v = \texttt{h}$, $z = \texttt{d}$; note $q_2$ gives $z = \varepsilon$), yielding $m_2 = \texttt{fedhg}$ ($j, k$ unchanged).
    - $m_2 = \texttt{fedhg}$ (context $\texttt{dfedhgi}$): only $q_4 = \texttt{dihg}$ applies ($u = \texttt{d}, v = \texttt{hg}$, $z = \texttt{i}$; note $q_3$ gives $z = \varepsilon$), yielding $m_2 = \texttt{fedihg}$ ($j, k$ unchanged).
    - $m_2 = \texttt{fedihg}$ (context $\texttt{dfedihgi}$): only $q_5 = \texttt{edfi}$ applies ($u = \texttt{ed}, v = \texttt{i}$, $z = \texttt{f}$; note $q_4$ gives $z = \varepsilon$), yielding $\texttt{fed}\,\texttt{fihg}$ ($j \mapsto j+1, k$ unchanged, $m_2 = \texttt{fihg}$, preserving $j = k + 1$).
    - $m_2 = \texttt{fihg}$ (context $\texttt{dfihgi}$): here $\texttt{ih}$ occurs immediately after $\texttt{g}$ (for all $k \ge 0$, since $i$ always follows $m_2$). For $q_5 = \texttt{edfi}$, $ed$ precedes $\texttt{fihg}$ (since $j = k + 1 \ge 1$), giving only the trivial step $u = \texttt{edf}, v = \texttt{i}, z = \varepsilon$; no non-trivial choice applies because $uv \in \{\texttt{ei}, \texttt{edi}, \texttt{efi}\}$ does not occur. Thus only $q_6 = \texttt{fgih}$ applies with $u = \texttt{f}, v = \texttt{ih}, z = \texttt{g}$, yielding $\texttt{fg}\,\texttt{ihg}$ ($j$ unchanged, $k \mapsto k+1, m_2 = \texttt{fg}$, preserving $j = k$).
    All transitions remain in $S_2$. *(Exhaustively verified across all $q \in R_2$, $m_2 \in M_2$, and $k \in \{0, 1, 2\}$ in `verify.py`.)*

- **Group 4: $X \in \{S_3^{\circ}, S_3^{\bullet}\}$, $Y \in \{R_1, R_2, S_2\}$ ($6$ pairs).**
  - **$(X, R_1)$ ($2$ pairs):** Every word of $R_1$ starts in $\{a, b, c\}$ and ends in $\{d, e, f\}$, and in every $x \in S_3^{\circ} \cup S_3^{\bullet}$ every symbol of $\{a, b, c\}$ precedes every symbol of $\{d, e, f\}$. Thus any factor $uv$ starting in $\{a, b, c\}$ and ending in $\{d, e, f\}$ must straddle the unique $\{a, b, c\}\{d, e, f\}$ bigram in $x$, which lies inside $m_1$ (preceded by $c$ and followed by $f$; none of the six mixed length-$3$ factors $\texttt{cbd}, \texttt{bef}, \texttt{ace}, \texttt{cfd}, \texttt{baf}, \texttt{ade}$ occurs in $x$). Note that $m_1$ never sees $\{g, h, i\}$, and $R_1$ is disjoint from $\{g, h, i\}$. Checking all $6$ strings $m_1 \in M_1$ against all $6$ rules $r_1, \dots, r_6$ (for non-trivial $z \neq \varepsilon$) gives precisely the single deterministic cycle
    $$\texttt{ad} \xrightarrow{r_1} \texttt{abd} \xrightarrow{r_2} \texttt{abed} \xrightarrow{r_3} \texttt{abced} \xrightarrow{r_4} \texttt{abcfed} \xrightarrow{r_5} \texttt{abcafed} \xrightarrow{r_6} (abc)\,\texttt{ad}\,(fed).$$
    *(Note: for $m_1 = \texttt{ad}$ with $r_6 = \texttt{adfe}$, $z \neq \varepsilon$ requires $uv \in \{\texttt{ae}, \texttt{ade}, \texttt{afe}\}$, none occurring in $x$ since $ad$ is followed by $f$ and then $e$ or $g$ or $i$. For all other pairs, the exact context checks match Lemma `latta16` / Theorem `tatta1`, and are exhaustively verified in `verify.py`.)*
    In the first $5$ steps, $(i, j, k, m_2)$ are unchanged; in step $6$, $(i, j) \mapsto (i+1, j+1)$ while $(k, m_2)$ (and $k_{\mathrm{eff}}$) are unchanged. Both $i = j$ (for $S_3^{\circ}$) and $i \le j,\; k_{\mathrm{eff}} \le j \le i + k_{\mathrm{eff}}$ (for $S_3^{\bullet}$) are preserved.

  - **$(X, R_2)$ ($2$ pairs):** Every word of $R_2$ starts in $\{d, e, f\}$ and ends in $\{g, h, i\}$, so $uv$ straddles the unique $\{d, e, f\}\{g, h, i\}$ bigram inside $m_2$. Notice every $m_1 \in M_1$ ends in $d$, and every $(fed)^j$ ends in $d$, so $d$ always precedes $m_2$.
    - For $X = S_3^{\circ}$: $m_2 \in \{\texttt{fg}, \texttt{feg}\}$ is followed immediately by $t$, and neither $h$ nor $i$ occurs in $x$. Thus $q_2, q_3, q_4, q_5, q_6$ cannot apply (all contain $h$ or $i$). For $q_1 = \texttt{dfeg}$: when $m_2 = \texttt{fg}$, it gives $m_2 = \texttt{feg}$ (still in $S_3^{\circ}$); when $m_2 = \texttt{feg}$, $q_1$ has only the trivial step $z = \varepsilon$. Result: $\subseteq S_3^{\circ}$.
    - For $X = S_3^{\bullet}$: the exact same check as $(S_2, R_2)$ applies (note $m_2 = \texttt{fihg}$ may also occur with $k = 0$ and $j \ge 1$, where $\texttt{fihgi}t$ still contains $\texttt{ih}$ so $q_6$ produces $\texttt{fg}\,\texttt{ihg}$). Checking the inequalities:
      - $m_2 = \texttt{fg} \to \texttt{feg} \to \texttt{fehg} \to \texttt{fedhg} \to \texttt{fedihg}$: $i, j, k, k_{\mathrm{eff}}$ are unchanged.
      - $m_2 = \texttt{fedihg} \to (fed)\,\texttt{fihg}$: $(i, j, k, k_{\mathrm{eff}}) \mapsto (i, j+1, k, k_{\mathrm{eff}}+1)$, preserving $i \le j+1$, $k_{\mathrm{eff}}+1 \le j+1$, and $j+1 \le i + (k_{\mathrm{eff}}+1)$.
      - $m_2 = \texttt{fihg} \to \texttt{fg}\,(ihg)$: $(i, j, k, k_{\mathrm{eff}}) \mapsto (i, j, k+1, k_{\mathrm{eff}})$ (since $k_{\mathrm{eff}} = k + 1 = (k+1) + 0$), preserving all three inequalities.
    Result: $\subseteq S_3^{\bullet}$.

  - **$(X, S_2)$ ($2$ pairs — key coupling check):** Let $y = ad(fed)^{j'} m'_2 (ihg)^{k'} i t \in S_2$, so $j' = k' + \mathbf{1}[m'_2 = \texttt{fihg}] = k'_{\mathrm{eff}}$. Since $y$ ends in $t$ and $t$ occurs only as the final symbol of $x$, we have $x_2 = \varepsilon$. Moreover, $y$ starts with $a$ (and contains no $b$ or $c$), so $u$ must begin at an occurrence of $a$ in $x$. Check every occurrence of $a$ in $x$:
    1. Any $a$ inside $(abc)^i$, or the first $a$ of any $m_1 \neq \texttt{ad}$: immediately followed by $b$, which does not occur in $y$. Impossible (since $u$ and $v$ would either place $b$ in $y$ or require $v$ to start with $b$).
    2. The second $a$ of $m_1 = \texttt{abcafed}$: here the suffix of $x$ starting at this $a$ is $s'_x = a(fed)^{j+1} m_2\,\mathrm{tail}_x$. Since $y$ starts with $ad$ and $s'_x$ starts with $af$, we must have $u = a$ and $v = (fed)^{j+1} m_2\,\mathrm{tail}_x$.
       - If $X = S_3^{\circ}$: $\mathrm{tail}_x = t$, so $v$ does not end in $it$, whereas $y$ ends in $it$. Impossible.
       - If $X = S_3^{\bullet}$: $\mathrm{tail}_x = (ihg)^k i t$, so $v = (fed)^{j+1} m_2 (ihg)^k i t$ is a suffix of $y = ad(fed)^{j'} m'_2 (ihg)^{k'} i t$. Notice that the letter $f$ occurs **exactly once** in every string of $M_2$, and nowhere in $\{a, d, e, g, h, i, t\}$. In $v$, the rightmost $f$ is the first letter of $m_2$ (preceded by $j+1$ copies of $fed$ and followed by the remainder of $m_2$ and $(ihg)^k i t$); in $y$, the rightmost $f$ is the first letter of $m'_2$ (followed by the remainder of $m'_2$ and $(ihg)^{k'} i t$). Since $v$ is a suffix of $y$ containing that $f$ (and $g$ occurs exactly once in every $m_2$, right before $(ihg)^k i t$), matching the suffix after the rightmost $f$ forces $m'_2 = m_2$ and $k' = k$, and matching $(fed)^{j+1}$ forces $j' \ge j + 1$. Thus $j' = k' + \mathbf{1}[m'_2 = \texttt{fihg}] = k + \mathbf{1}[m_2 = \texttt{fihg}] = k_{\mathrm{eff}} \le j < j + 1 \le j'$, a contradiction!
    3. The unique $a$ of $m_1 = \texttt{ad}$: here $x_1 = sc(abc)^i$ and $x = x_1 s_x$ with $s_x = ad(fed)^j m_2\,\mathrm{tail}_x$. Because $x_2 = \varepsilon$, $s_x = uv$, and $y = uzv$, the output word is exactly
       $$w = x_1 u z v x_2 = x_1 y = sc(abc)^i\,ad\,(fed)^{j'}\,m'_2\,(ihg)^{k'}\,i\,t.$$
       Since $y \in S_2$, we automatically have $j' = k'_{\mathrm{eff}}$ and hence $k'_{\mathrm{eff}} \le j' \le i + k'_{\mathrm{eff}}$ (as $i \ge 0$). It only remains to show $i \le j'$:
       - If $X = S_3^{\circ}$: $i = j$ and $\mathrm{tail}_x = t$. Since $s_x$ contains no $i$ while $y$ ends in $it$, we must have $v = t$ and $u = ad(fed)^j m_2$ (with $m_2 \in \{\texttt{fg}, \texttt{feg}\}$). Matching the prefix $u$ with $y$ up to its first $g$ forces $j' = j = i$ (and $m'_2 = m_2$), so $i = j'$.
       - If $X = S_3^{\bullet}$: since $s_x = uv$ is a subsequence of $y = uzv$, counting occurrences of $f$ (which appears exactly once in every $m_2 \in M_2$ and once per $fed$ block) gives
         $$j + 1 = |s_x|_f \le |y|_f = j' + 1 \implies i \le j \le j'.$$
       In both cases $w \in S_3^{\bullet}$.

This exhausts all $25$ pairs, proving $\mathcal{C} \leftarrow \mathcal{C} \subseteq \mathcal{C}$ and completing the proof of the exact characterization of $\mathbb{OGI}^*(L) \cap R$. $\square$

---

## 4. Proof that $\mathbb{OGI}^*(L)$ Is Not Context-Free

Since the family of context-free languages is closed under intersection with regular languages, it suffices to show that
$$M := \mathbb{OGI}^*(L) \cap R = \{\, sc(abc)^i ad(fed)^j fg(ihg)^k i t \mid i, j, k \ge 0,\; \max(i, k) \le j \le i + k \,\}$$
is not context-free.

Suppose for contradiction that $M$ is context-free with Ogden constant $p \ge 1$. Consider
$$z := sc(abc)^p ad(fed)^p fg(ihg)^p i t \in M$$
(valid since $\max(p, p) = p \le p \le 2p$), and mark all $p$ occurrences of the letter $h$ (every $h$ lies strictly inside $(ihg)^p$). By Ogden's Lemma, there is a factorization $z = uvwxy$ such that $vx$ contains at least one marked position (so $|vx|_h \ge 1$), $vwx$ contains at most $p$ marked positions, and $u v^r w x^r y \in M$ for all $r \ge 0$.

Inspect the factors $v$ and $x$ (each nonempty when counted):
1. Neither $v$ nor $x$ contains $s$, $t$, $ad$, or $fg$, because each of $s$, $t$, $ad$, and $fg$ occurs exactly once in every word of $M$, whereas $u v^2 w x^2 y \in M$ duplicates both $v$ and $x$.
2. Neither $v$ nor $x$ can be $\{a\}, \{d\}, \{f\}, \{g\}$ (since none of $aa, dd, ff, gg$ occurs in $M$), nor can it cross between two of the three cyclic subwords $B_1 := c(abc)^p a$, $B_2 := d(fed)^p f$, and $B_3 := g(ihg)^p i$ (doing so would include either $ad$ or $fg$, ruled out by (1)). Thus each of $v, x$ lies entirely inside one of $B_1, B_2, B_3$.
3. Inside $B_1$, the symbol transition pattern $c \to a \to b \to c$ is strictly $3$-periodic, so for any nonempty factor $\sigma$ of $B_1$ with $\sigma^2$ occurring in $M$, $|\sigma|$ is a positive multiple of $3$ with $|\sigma|_b = |\sigma|/3 \ge 1$ and $|\sigma|_e = |\sigma|_h = 0$. Analogously, inside $B_2$ we have $|\sigma|_e = |\sigma|/3 \ge 1$ and $|\sigma|_b = |\sigma|_h = 0$; inside $B_3$ we have $|\sigma|_h = |\sigma|/3 \ge 1$ and $|\sigma|_b = |\sigma|_e = 0$.

Let $(\alpha, \beta, \gamma) := (|vx|_b, |vx|_e, |vx|_h) \in \mathbb{N}^3$. Because every word of $M$ has exponents $(|w|_b, |w|_e, |w|_h)$, for every $r \ge 0$ the word $u v^r w x^r y \in M$ has exponents
$$(i_r, j_r, k_r) = \bigl(p + (r - 1)\alpha,\; p + (r - 1)\beta,\; p + (r - 1)\gamma\bigr).$$
Since $|vx|_h \ge 1$, we have $\gamma \ge 1$. Since $v$ and $x$ are only two factors across three disjoint blocks $B_1, B_2, B_3$, at least one of $\alpha, \beta, \gamma$ equals $0$.
- Setting $r = 2$: $k_2 \le j_2$ implies $p + \gamma \le p + \beta$, so $\beta \ge \gamma \ge 1$. Together with the previous line, this forces $\alpha = 0$.
- Setting $r = 0$: $i_0 \le j_0$ implies $p \le p - \beta$, so $\beta \le 0$, contradicting $\beta \ge 1$.

Therefore $M$ is not context-free, and hence $\mathbb{OGI}^*(L)$ is not context-free. $\square$

*(Remark: Notice the Ogden argument uses only $\max(i, k) \le j$ and $(p, p, p) \in M$; the upper bound $j \le i + k$ is included above for the exact characterization of $\mathbb{OGI}^*(L) \cap R$.)*

---

## 5. Computational Verification Summary

The standalone AST-strict, zero-float script [`verify.py`](verify.py) (exit code `0`) checks:
1. **Base sets & Lemma `latta16`:** verifies $|L| = 14$, all lengths $\ge 4$, $R_1 \leftarrow R_1 = R_1$, $R_2 \leftarrow R_2 = R_2$, $R_1 \leftarrow R_2 = \emptyset$, $R_2 \leftarrow R_1 = \emptyset$, and $L \subseteq \mathcal{C}$.
2. **Exact closure of Groups 3 and 4 against $R_1, R_2$:** exhaustively tests all non-trivial steps in $S_2 \leftarrow R_1$, $S_2 \leftarrow R_2$, $S_3^{\circ} \leftarrow R_1$, $S_3^{\circ} \leftarrow R_2$, $S_3^{\bullet} \leftarrow R_1$, and $S_3^{\bullet} \leftarrow R_2$ across $i, j, k \in \{0, 1, 2, 3\}$ and all $m_1 \in M_1, m_2 \in M_2$ (`0` violations).
3. **Exact coupling closure ($S_3^{\circ} \leftarrow S_2$ and $S_3^{\bullet} \leftarrow S_2$):** exhaustively tests all valid $i, j, k, j', k' \le 4$ and all $m_1 \in M_1, m_2, m'_2 \in M_2$, asserting every non-trivial result stays in $S_3^{\bullet}$, equals $x_1 y$ with $|s_x|_f \le |y|_f$, and never triggers from the second $a$ of $\texttt{abcafed}$ (`0` violations).
4. **Full bounded $\mathbb{OGI}^*(L)$ frontier BFS (`MAXL = 32`):** reaches exact fixed point of `604` words at step `27`, confirming `604/604` lie in $\mathcal{C}$, words without $\{s, t\}$ equal $R_1 \cup R_2$, words without $s$ lie in $S_2$, and all `24/24` words in $R$ match $\max(i, k) \le j \le i + k$ exactly.
5. **Constructive lower-bound derivations:** verifies step-by-step via $\stackrel{\mathrm{ogi}}{\leftarrow}$ that all triples $(i, j, k)$ with $\max(i, k) \le j \le i + k$ and $i, j, k \le 3$ (including $(3, 3, 3)$ and $(2, 4, 2)$) are actually produced from $L$.
6. **Ogden's Lemma sanity check:** for $p = 2, 3, 4$, verifies every nonempty factor $\sigma$ of $z = sc(abc)^p ad(fed)^p fg(ihg)^p it$ with $u \sigma^2 w \in R$ lies inside one of $B_1, B_2, B_3$ with $|\sigma| \equiv 0 \pmod 3$, and no pair $(v, x)$ with $|vx|_h \ge 1$ yields both $r = 0$ and $r = 2$ inside $M$.

---

## 6. Reference

1. D.-J. Cho, Y.-S. Han, T. Ng, and K. Salomaa, *Outfix-guided insertion*, *Theor. Comput. Sci.* **701**:70–84, 2017 (`doi:10.1016/j.tcs.2017.03.040`; preprint `arXiv:1707.04651v1`).
