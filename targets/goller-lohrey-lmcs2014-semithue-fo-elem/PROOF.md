# Proof: Elementarity of the First-Order Theory of One-Step Semi-Thue Rewrite Graphs

**Answer: YES.** The uniform first-order theory of one-step semi-Thue rewrite graphs $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$ is **elementary**. More strongly, for the rule-labelled one-step rewrite graph $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) = (\Sigma^*, \mathcal{R}, \{\xrightarrow{r} \mid r \in \mathcal{R}\})$ (allowing erasing rules $\ell \to \varepsilon$, inserting rules $\varepsilon \to r$, and identity rules $\ell \to \ell$), the uniform decision problem $(\mathcal{R}, \varphi) \mapsto [\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) \models \varphi]$ belongs to

$$\mathrm{ATIME}\!\left(2^{2^{2^{O(n)}}},\, O(n)\right) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME},$$

where $n = |\mathcal{R}| + |\varphi|$ (and hence also for every fixed finite semi-Thue system $\mathcal{R}$ as a function of $|\varphi|$). Since $u \to_{\mathcal{R}} v \iff \bigvee_{r \in \mathcal{R}} u \xrightarrow{r} v$ is quantifier-free, the unlabelled one-step rewrite graph $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$ satisfies the same elementary upper bound.

This resolves the complexity gap stated in Stefan Göller and Markus Lohrey, *The Complexity of the First-Order Theory of Ground Tree Rewrite Graphs*, *Logical Methods in Computer Science* **10**(1:7), 2014, pp. 1–33 (`doi:10.2168/LMCS-10(1:7)2014`, `arXiv:1107.0919v4`), §7, p. 31:

> "A complexity gap in this context exists for the first-order theory of the one-step rewrite graph of a semi-Thue system (word rewrite system): It is known to be 2EXPSPACE-hard and decidable but it is not known to be elementary [26]. One may try to tackle this problem using techniques similar to those used in this paper."

(Here `[26]` is D. Kuske and M. Lohrey, *Decidable first-order theories of one-step rewriting in trace monoids*, *Theory Comput. Syst.* **38**(1):39–81, 2005.)

---

## 1. Definitions and Degenerate Cases

Let $\Sigma$ be a finite alphabet of size $\sigma = |\Sigma|$ and let $\mathcal{R} \subseteq \Sigma^* \times \Sigma^*$ be a finite set of rewrite rules. For each $r = (\ell, r') \in \mathcal{R}$ and $u, v \in \Sigma^*$, write $u \xrightarrow{r} v$ iff there exist $x, y \in \Sigma^*$ such that $u = x \ell y$ and $v = x r' y$. Write $u \to_{\mathcal{R}} v$ iff $u \xrightarrow{r} v$ for some $r \in \mathcal{R}$. Define the undirected rewrite relation $u \mathrel{-_{\mathcal{R}}} v$ iff $u \to_{\mathcal{R}} v$ or $v \to_{\mathcal{R}} u$, and let $d(u, v) \in \mathbb{N} \cup \{\infty\}$ be the shortest-path distance in $(\Sigma^*, -_{\mathcal{R}})$. For $R \in \mathbb{N}$ and $x \in \Sigma^*$, let $B_R(x) = \{u \in \Sigma^* \mid d(x, u) \le R\}$.

We work over the relational signature $\{\xrightarrow{r} \mid r \in \mathcal{R}\} \cup \{=\}$ (and, inside Lemma 4, also with bounded-distance predicates $d_{\le s}(u, v)$ meaning $d(u, v) \le s$ for $0 \le s \le 2R$). Let $M = \max_{(\ell, r') \in \mathcal{R}} \max(|\ell|, |r'|)$ when $\mathcal{R} \neq \emptyset$.

**Remark 1 (Degenerate cases).**
- If $\Sigma = \emptyset$, then $\Sigma^* = \{\varepsilon\}$ has size $1$; model-checking $\varphi$ takes time $O(|\varphi|)$.
- If $\mathcal{R} = \emptyset$, then all $\xrightarrow{r}$ are empty and $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \emptyset)$ is a pure equality structure of size $1$ (if $\sigma = 0$) or $\aleph_0$ (if $\sigma \ge 1$); every formula of quantifier rank $k$ reduces to bounding each quantifier to $k$ elements, decidable in $\mathrm{PSPACE}$.
- If $\mathcal{R} \neq \emptyset$ and $M = 0$, then $\mathcal{R} = \{(\varepsilon, \varepsilon)\}$, so $\xrightarrow{r} = \Sigma^* \times \Sigma^*$ is the total relation on an infinite set (if $\sigma \ge 1$); again decidable in $\mathrm{PSPACE}$.
- If a sentence has quantifier rank $k = 0$, it is a variable-free Boolean formula decidable in $O(|\varphi|)$.

Assume henceforth that $\sigma \ge 1$, $\mathcal{R} \neq \emptyset$, $M \ge 1$, and $k \ge 1$. For a finite word $w \in A^*$ over any alphabet $A$, write $w[a..b)$ for the factor from index $a$ (inclusive) to $b$ (exclusive), with $0 \le a \le b \le |w|$.

**Remark 2 (Why naive $O(RM)$-gram compression fails).** One might hope to compress any word $x$ by deleting repeated $O(RM)$-grams while keeping multiplicities up to $2^{O(k)}$, avoiding explicit treatment of long periodic runs. That fails for two distinct reasons:
1. Over $\Sigma = \{\mathdollar, 0, c, d, e\}$ with $\mathcal{R} = \{0 \to \varepsilon,\, 0 \to c,\, 0 \to d,\, 0 \to e\}$ (plus a rule detecting $\mathdollar e$ adjacency), on $x = \mathdollar 0^N$ the $3$-ball $B_3(x)$ defines the full strict linear order $(\{0, \dots, N-1\}, <)$ with $O(1)$ quantifiers: deleting any $0$ left of $c$ in $p_c(k) = \mathdollar 0^k c 0^{N-1-k}$ yields the single word $L_c(k) = \mathdollar 0^{k-1} c 0^{N-1-k}$ and deleting any $0$ right of $c$ yields $R_c(k) = \mathdollar 0^k c 0^{N-2-k}$; anchoring $e$ at position $1$ distinguishes $L_c(k)$ from $R_c(k)$ for every $k \ge 2$ via $p_{e,c}(1, k)$, and then (for all $2 \le k_1, k_2 \le N - 2$ with $|k_1 - k_2| \ge 2$) $k_1 < k_2$ holds iff $p_{c,d}(k_1, k_2)$ has a deletion matching $(R_c(k_1), L_d(k_2))$. Thus gap lengths in $0^N$ can be compared up to $\approx 2^q$ in $q$ rounds, requiring periodic-run thresholds exponential in $q$ (still elementary!).
2. Over $\Sigma = \{a, b, c, d, A, B, 0, e, f, \#\}$ with $\mathcal{R} = \{0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB,\, e0 \to e,\, 0f \to f\}$, consider $x_{\mathrm{yes}} = a 0^L b \# a 0^L c \# d 0^L b$ and $x_{\mathrm{no}} = a 0^L c \# d 0^L b$ (with $L \ge 3$; repeating $a 0^L c$ and $d 0^L b$ $T_0$ times gives the same separation). In $B_2(x_{\mathrm{yes}})$, marking position $0$ of the first run with $e$ (detectable via $ae \to Ae$) yields $p_e$ whose unique neighbor shorter by $1$ is $R_e = a e 0^{L-2} b \# a 0^L c \# d 0^L b$ (via $e0 \to e$), and marking position $L-1$ with $f$ (detectable via $fb \to fB$) yields $p_f$ whose unique neighbor shorter by $1$ is $L_f = a 0^{L-2} f b \# a 0^L c \# d 0^L b$ (via $0f \to f$); the word $z = a e 0^{L-3} f b \# a 0^L c \# d 0^L b$ (of length $|x_{\mathrm{yes}}| - 1$ containing both $e$ and $f$) is simultaneously an out-neighbor of $R_e$ (via $0 \to f$) and of $L_f$ (via $0 \to e$). In $B_2(x_{\mathrm{no}})$, any such $p_e$ places $e$ in $a 0^L c$ and any such $p_f$ places $f$ in $d 0^L b$, so $R_e$ deletes a $0$ in the first block while $L_f$ deletes a $0$ in the second block, and no word of length $|x_{\mathrm{no}}| - 1$ containing both $e$ and $f$ is a common out-neighbor of $R_e$ and $L_f$ (for large $L$, naive $W$-gram deletion with $W < L$ destroys $a 0^L b$ while keeping $a 0^W$ and $0^W b$!). Contracting each long maximal periodic run into a single *macro-symbol* before cycle deletion prevents splitting $(a, 0^L, b)$.

Both obstructions are cleanly resolved by the two-stage compression below.

---

## 2. Local Patch Decomposition and Periodicity Lemma

Let $\mathcal{R}^{\pm 1} = \mathcal{R} \cup \{(r', \ell) \mid (\ell, r') \in \mathcal{R}\}$. A *patch decomposition* of $u \in \Sigma^*$ relative to $x \in \Sigma^*$ is a finite sequence $\mathcal{P} = ((I_1, \beta_1), \dots, (I_s, \beta_s))$ where $I_j = [a_j, b_j)$ are intervals with $0 \le a_1 \le b_1 < a_2 \le b_2 < \dots < a_s \le b_s \le |x|$ (allowing empty intervals $a_j = b_j$) and $\beta_j \in \Sigma^*$, such that

$$u = x[0..a_1)\,\beta_1\,x[b_1..a_2)\,\beta_2 \cdots \beta_s\,x[b_s..|x|).$$

Note that the strict inequality $b_j < a_{j+1}$ ensures that consecutive dirty intervals are separated by at least one untouched character of $x$.

**Lemma 1 (Local Patch Decomposition).**
*If $u \in B_R(x)$ (with $R \ge 1$), then $u$ admits a patch decomposition $\mathcal{P} = ((I_1, \beta_1), \dots, (I_s, \beta_s))$ relative to $x$ satisfying:*
1. $s \le R$,
2. $\sum_{j=1}^s |I_j| \le R M$,
3. $\sum_{j=1}^s |\beta_j| \le R M$.

*In particular, $\big|\,|u| - |x|\,\big| \le R M$, and every step of a witnessing walk $x = w_0 \mathrel{-_{\mathcal{R}}} w_1 \mathrel{-_{\mathcal{R}}} \cdots \mathrel{-_{\mathcal{R}}} w_t = u$ ($t \le R$) operates entirely within the dirty intervals (never modifying any untouched character outside $\bigcup_{j=1}^s I_j$).*

*Proof.* By induction on $t \in \{0, \dots, R\}$ along a walk $x = w_0 \mathrel{-_{\mathcal{R}}} \cdots \mathrel{-_{\mathcal{R}}} w_t = u$. For $t = 0$, take $s = 0$ (all three bounds equal $0$).

For $t \to t + 1$, suppose $w_t$ has a patch decomposition $((I_1, \beta_1), \dots, (I_s, \beta_s))$ satisfying $s \le t$, $\sum |I_j| \le t M$, and $\sum |\beta_j| \le t M$, and step $t+1$ applies $(\ell, r') \in \mathcal{R}^{\pm 1}$ at a factor $F$ of $w_t$ with $|\ell|, |r'| \le M$, replacing $F$ by $r'$.
- *Case 1:* $F$ lies entirely inside some untouched segment $x[b_j..a_{j+1})$ (with $b_0 = 0, a_{s+1} = |x|$), corresponding to an original interval $I_{\mathrm{new}} = [c, d) \subseteq [b_j, a_{j+1})$ of length $|\ell| \le M$. Insert $(I_{\mathrm{new}}, r')$ (merging with $(I_j, \beta_j)$ if $c = b_j$, and/or with $(I_{j+1}, \beta_{j+1})$ if $d = a_{j+1}$). The count $s$ increases by at most $1$, $\sum |I|$ increases by $|\ell| \le M$, and $\sum |\beta|$ increases by $|r'| \le M$.
- *Case 2:* $F$ overlaps or straddles at least one dirty interval $I_j$ (including the case $\beta_j = \varepsilon$, where $F$ crosses the boundary between $x[b_{j-1}..a_j)$ and $x[b_j..a_{j+1})$). Because $F$ is a contiguous factor of $w_t$, it overlaps or straddles a contiguous block $(I_{j_1}, \beta_{j_1}), \dots, (I_{j_2}, \beta_{j_2})$ ($j_1 \le j_2$), consuming $p_1$ suffix chars of $\beta_{j_1}$, $p_2$ prefix chars of $\beta_{j_2}$ (or a single interior factor of length $p$ of $\beta_{j_1}$ when $j_1 = j_2$), all intermediate $\beta_j$ ($j_1 < j < j_2$), and all intermediate untouched segments $x[b_j..a_{j+1})$ ($j_1 \le j < j_2$), plus possibly $q_L \ge 0$ chars immediately left of $\beta_{j_1}$ (inside $x[b_{j_1-1}..a_{j_1})$) and $q_R \ge 0$ chars immediately right of $\beta_{j_2}$ (inside $x[b_{j_2}..a_{j_2+1})$). Let $K = q_L + q_R + \sum_{j=j_1}^{j_2-1} (a_{j+1} - b_j)$ be the total number of newly absorbed original chars; since all of them lie in $F$, we have $K \le |\ell| \le M$. Replace the block $(I_{j_1}, \beta_{j_1}), \dots, (I_{j_2}, \beta_{j_2})$ by the single interval $I' = [a_{j_1} - q_L, b_{j_2} + q_R)$ and string $\beta' = \beta_{j_1}^{\mathrm{rem}}\, r'\, \beta_{j_2}^{\mathrm{rem}}$ (merging with $I_{j_1-1}$ if $a_{j_1} - q_L = b_{j_1-1}$, and/or with $I_{j_2+1}$ if $b_{j_2} + q_R = a_{j_2+1}$). Then:
  - $s' \le s \le t < t + 1$;
  - $\sum |I'| = \sum |I| + K \le t M + M = (t + 1) M$;
  - $\sum |\beta'| \le \sum |\beta| + |r'| \le t M + M = (t + 1) M$.

All strict inequalities $b_j < a_{j+1}$ are preserved by the boundary merges. The length bound $|\,|u| - |x|\,| \le \max(\sum |I_j|, \sum |\beta_j|) \le R M$ follows immediately. $\square$

*(Remark: Even for an empty insertion $\ell = \varepsilon$ falling exactly between untouched letters $p-1$ and $p$ with $0 < p < |x|$, $I_{\mathrm{new}} = [p, p)$ sits strictly between $b_j < p$ and $a_{j+1} > p$; if $p = b_j$ or $p = a_{j+1}$, it merges with the adjacent dirty interval as above. Similarly, if $\ell = \varepsilon$ falls at $p = 0$ or $p = |x|$, $I_{\mathrm{new}} = [0, 0)$ or $[|x|, |x|)$ merges with $I_1$ if $a_1 = 0$, or with $I_s$ if $b_s = |x|$.)*

Recall that a word $w \in \Sigma^*$ has *period* $p \ge 1$ if $w[i] = w[i + p]$ for all $0 \le i < |w| - p$. The *minimal period* of $w$ is the least such $p$. By the **Fine–Wilf Theorem**, if $w$ has periods $p$ and $q$ and $|w| \ge p + q - \gcd(p, q)$ (in particular, if $|w| \ge p + q$), then $w$ has period $\gcd(p, q)$.

**Lemma 2 (Shift-Induced Periodicity).**
*Suppose $h = x[a..b)$ occurs as an untouched segment in two words $u, v \in \Sigma^*$ at starting positions $i_1 \neq i_2$ respectively, and $u = v$. Set $d = |i_1 - i_2|$. If $0 < d \le P$, then $h$ has period $d$ (and hence minimal period $\le P$).*

*Proof.* Without loss of generality assume $i_2 = i_1 + d$. For every $0 \le t < |h| - d$, comparing position $i_2 + t = i_1 + (t + d)$ of $u$ and $v$ gives

$$h[t] = v[i_2 + t] = u[i_1 + t + d] = h[t + d].$$

Hence $h$ has period $d$. $\square$

In particular, if $u, v \in B_R(x)$ agree ($u = v$), then at any untouched segment $h = x[a..b)$ common to patch decompositions of $u$ and $v$, the cumulative length shift $d = |i_1 - i_2|$ satisfies $d \le \big|\sum_{I_j < a}(|\beta_j| - |I_j|)\big| + \big|\sum_{I'_j < a}(|\beta'_j| - |I'_j|)\big| \le 2 R M$ (by Lemma 1). Therefore, if $h$ does *not* have any period in $\{1, \dots, 2 R M\}$, then $i_1 = i_2$ is forced. Similarly, for a rule step $u \xrightarrow{r} v$ with $|r'| - |\ell| \in [-M, M]$, the relative shift across any untouched segment $h$ not overlapping the rule application is at most $2 R M + M$; and for a shortest walk of length $\le 2R$ between $u, v \in B_R(x)$, the relative shift across any untouched segment is at most $4 R M$ (bounded by $P_{\max} = 4 R M + 2 M$).

---

## 3. Two-Stage Compression and Pumping

Fix $\sigma = |\Sigma| \ge 1$, $M \ge 1$, radius $R \ge 1$, and remaining EF rounds $q \ge 0$. Define the following exact integer parameters:

- $Q := q R$ (maximum total number of dirty intervals across $q$ moves in $B_R(x)$),
- $P_{\max} := 4 R M + 2 M$,
- $V_Q := 20 R^2 M + 20 R M + 20 M$, and $V_{t-1} := 4 V_t$ for $t = Q, Q-1, \dots, 1$, so $V_0 = 4^Q V_Q$,
- $W_Q := 10 R V_0$, and $W_{t-1} := 8 W_t$ for $t = Q, Q-1, \dots, 1$, so $W_0 = 8^Q W_Q = 10 R \cdot 32^Q V_Q$,
- $T_0 := (Q + 2)(2 W_0 + 1) + 1$.

Note that $W_0 > V_0 + 4 P_{\max}$ (since $V_0 \ge V_Q \ge 20 M > 4 P_{\max}$).

Call a factor $y = x[a..b)$ of $x \in \Sigma^*$ a **long $P_{\max}$-periodic run** if $|y| \ge V_0 + 4 P_{\max}$, $y$ has minimal period $p \in \{1, \dots, P_{\max}\}$, and $y$ is inclusion-maximal with period $p$.

**Claim 3.1 (Disjointness of trimmed interiors).**
*For any two distinct long $P_{\max}$-periodic runs $y_1 = x[a_1..b_1)$ and $y_2 = x[a_2..b_2)$ of $x$ with $a_1 \le a_2$, their trimmed interiors $[a_1 + 2 P_{\max}, b_1 - 2 P_{\max})$ and $[a_2 + 2 P_{\max}, b_2 - 2 P_{\max})$ are strictly disjoint (in fact separated by $> 2 P_{\max}$ characters).*

*Proof.* Let $p_1, p_2 \in \{1, \dots, P_{\max}\}$ be the minimal periods of $y_1, y_2$. Suppose for contradiction that the overlap $w = x[a_2..b_1)$ has length $\ge p_1 + p_2$ (in particular, if $b_1 - a_2 \ge 2 P_{\max}$). By the Fine–Wilf Theorem, $w$ has period $g = \gcd(p_1, p_2)$. For any index $j \in [a_1, b_1 - g)$, since $|w| \ge p_1 + p_2 > p_1 + g - 1$, there exists $j' \in [a_2, b_1 - g)$ with $j' \equiv j \pmod{p_1}$; because $y_1$ has period $p_1$ and $w$ has period $g$, we get $x[j] = x[j'] = x[j' + g] = x[j + g]$. Thus $y_1$ has period $g$, so $g = p_1$ by minimality of $p_1$. Symmetrically $g = p_2$, so $p_1 = p_2$, and since $w$ has length $\ge p_1$, the union $x[a_1..\max(b_1, b_2))$ has period $p_1$, contradicting maximality of $y_1$ and $y_2$. Hence $b_1 - a_2 < 2 P_{\max}$, so $(a_2 + 2 P_{\max}) - (b_1 - 2 P_{\max}) = 4 P_{\max} - (b_1 - a_2) > 2 P_{\max}$. $\square$

### Macro-Alphabet $\widehat{\Sigma}$

Define the finite *macro-alphabet*

$$\widehat{\Sigma} := \Sigma \;\sqcup\; \big\{\,\langle u, r_{\mathrm{mod}} \rangle \;\big|\; 1 \le p \le P_{\max},\; u \in \Sigma^p \text{ primitive with minimal period } p,\; 0 \le r_{\mathrm{mod}} < p\,\big\}.$$

(Here $u$ is *primitive* if $u$ is not a proper power $v^d$ with $d \ge 2$.) Its cardinality satisfies

$$\hat{\sigma} := |\widehat{\Sigma}| \le \sigma + \sum_{p=1}^{P_{\max}} p \sigma^p \le (P_{\max} + 1)(\sigma + 1)^{P_{\max}}.$$

Given a word $x \in \Sigma^*$, define its **macro-encoding** $\widehat{x} \in \widehat{\Sigma}^*$ (Step 1) as follows: find all long $P_{\max}$-periodic runs $y_1 = x[a_1..b_1), \dots, y_m = x[a_m..b_m)$ of $x$ (ordered $a_1 < \dots < a_m$, with minimal periods $p_j \le P_{\max}$). By Claim 3.1, their trimmed interiors $J_j = [a_j + 2 P_{\max}, b_j - 2 P_{\max})$ are pairwise disjoint and each has length $L_j = |J_j| \ge V_0$. Replace each $x[J_j]$ by the single macro-symbol $\mu_j = \langle u_j, r_j \rangle$, where $u_j = x[a_j + 2 P_{\max} .. a_j + 2 P_{\max} + p_j)$ (which has minimal period $p_j$) and $r_j = L_j \bmod p_j$. Leave all characters outside $\bigcup_j J_j$ as literal symbols from $\Sigma$.

Conversely, define the **canonical expansion** $\mathrm{exp}(\widehat{w}) \in \Sigma^*$ of any macro-word $\widehat{w} \in \widehat{\Sigma}^*$ by replacing each literal $\sigma \in \Sigma$ with itself and each macro-symbol $\langle u, r_{\mathrm{mod}} \rangle$ ($|u| = p$) with the unique prefix of $u^\infty$ of length $L \in [V_0, V_0 + p)$ satisfying $L \equiv r_{\mathrm{mod}} \pmod p$. (More generally, an *admissible expansion* replaces each $\langle u, r_{\mathrm{mod}} \rangle$ with any prefix of $u^\infty$ of length $L \ge V_0$ satisfying $L \equiv r_{\mathrm{mod}} \pmod p$.) Notice $x$ itself is an admissible expansion of $\widehat{x}$.

**Check of non-merging under expansion:** In $x_1 = \mathrm{exp}(\widehat{x})$, each macro-symbol $\mu_j$ expands to a $p_j$-periodic run of length $L'_j \ge V_0 > 2 P_{\max}$, flanked on both sides by the untouched $2 P_{\max}$ boundary characters of $y_j$ (so the expanded run $y'_j$ has length $L'_j + 4 P_{\max} \ge V_0 + 4 P_{\max}$, minimal period $p_j$, exact same $2 P_{\max}$-prefix and $2 P_{\max}$-suffix as $y_j$, and $|y'_j| \equiv |y_j| \pmod{p_j}$). Any $p$-periodic factor ($p \le P_{\max}$) overlapping the expanded interior by $\ge 2 P_{\max}$ has $p = p_j$ by Fine–Wilf, and hence cannot extend past the left or right boundary of $y'_j$ (since $y_j$ was maximal in $x$). Thus the long $P_{\max}$-periodic runs of any admissible expansion of $\widehat{x}$ correspond bijectively to the macro-symbols of $\widehat{x}$, and every literal factor of $\widehat{x}$ contains no $P_{\max}$-periodic run of length $\ge V_0 + 4 P_{\max}$.

### Step 2: Marked $W_0$-Gram Cycle Deletion

For a macro-word $\widehat{w} \in \widehat{\Sigma}^*$ and a pattern $\gamma \in \widehat{\Sigma}^W$ ($1 \le W \le W_0$), let $\mathrm{occ}(\gamma, \widehat{w}) = |\{j \in [0, |\widehat{w}| - W] \mid \widehat{w}[j..j+W) = \gamma\}|$.

Given $\widehat{x} \in \widehat{\Sigma}^*$, construct a subset of *marked positions* $\mathcal{M} \subseteq [0, |\widehat{x}|)$ as follows:
1. Mark the first $\min(W_0 + 1, |\widehat{x}|)$ positions and the last $\min(W_0, |\widehat{x}|)$ positions of $\widehat{x}$.
2. For each $\gamma \in \widehat{\Sigma}^{W_0}$: if $\mathrm{occ}(\gamma, \widehat{x}) < T_0$, mark **all** starting positions $j$ of $\gamma$ in $\widehat{x}$; if $\mathrm{occ}(\gamma, \widehat{x}) \ge T_0$, pick **any** $T_0$ distinct starting positions of $\gamma$ in $\widehat{x}$ and mark them.

Define the *protected set* $P = \bigcup_{m \in \mathcal{M}} [m, \min(m + W_0, |\widehat{x}|))$. While there exists a maximal contiguous unmarked gap $G = [g_L, g_R) \subseteq [0, |\widehat{x}|) \setminus P$ of length $g_R - g_L > \hat{\sigma}^{W_0} + W_0$, the Pigeonhole Principle yields two positions $j_1 < j_2$ with $g_L \le j_1 < j_2 \le g_R - W_0$ (choosing $j_2 - j_1$ minimal, so $1 \le j_2 - j_1 \le \hat{\sigma}^{W_0}$) such that $s := \widehat{x}[j_1..j_1 + W_0) = \widehat{x}[j_2..j_2 + W_0)$. Delete the cycle $C := \widehat{x}[j_1..j_2)$ (updating $\mathcal{M}$ and $P$ by shifting indices $\ge j_2$ left by $j_2 - j_1$), and repeat until every maximal unmarked gap has length $\le \hat{\sigma}^{W_0} + W_0$. Call the resulting macro-word $\widehat{x}'$, and set $x' := \mathrm{exp}(\widehat{x}')$.

**Lemma 3 (Compression and Pumping Lemma).**
*Define*

$$B(\sigma, M, R, q) := (V_0 + P_{\max})\cdot\big(\hat{\sigma}^{W_0} T_0 + 2 W_0 + 2\big)\cdot\big(\hat{\sigma}^{W_0} + 2 W_0\big).$$

*Then for every $x \in \Sigma^*$:*
1. *(Exact $W$-gram preservation.) For every $W \in \{1, \dots, W_0\}$ and every $\gamma \in \widehat{\Sigma}^W$, either $\mathrm{occ}(\gamma, \widehat{x}') = \mathrm{occ}(\gamma, \widehat{x})$, or both $\mathrm{occ}(\gamma, \widehat{x}) \ge T_0$ and $\mathrm{occ}(\gamma, \widehat{x}') \ge T_0$.*
2. *(Exact boundary preservation.) $\widehat{x}$ and $\widehat{x}'$ share the same prefix of length $\min(W_0, |\widehat{x}|)$ and the same suffix of length $\min(W_0, |\widehat{x}|)$.*
3. *(Size bound.) $|x'| \le B(\sigma, M, R, q)$.*
4. *(Pumping.) If $|x| > B(\sigma, M, R, q)$, then for every integer $L \ge |x'|$ there exists a macro-word $\widehat{y} \in \widehat{\Sigma}^*$ and an admissible expansion $y$ of $\widehat{y}$ such that: (i) $\widehat{y}$ and $\widehat{x}$ satisfy properties (1)–(2) (and have the same macro-symbol validity property, i.e., every literal segment contains no $P_{\max}$-periodic run of length $\ge V_0 + 4 P_{\max}$), and (ii) $L \le |y| \le L + B(\sigma, M, R, q)$.*

*Proof.*
For (2), all positions in $[0, \min(W_0, |\widehat{x}|))$ and $[\max(0, |\widehat{x}| - W_0), |\widehat{x}|)$ are marked and hence lie in $P$, so no deletion touches them.

For (1), first consider a single deletion of $[j_1, j_2)$ inside a maximal unmarked gap, with $s = \widehat{w}[j_1..j_1 + W_0) = \widehat{w}[j_2..j_2 + W_0)$, producing $\widehat{w}_{\mathrm{new}} = \widehat{w}[0..j_1)\,\widehat{w}[j_2..|\widehat{w}|)$. Every position $a$ in $\widehat{w}_{\mathrm{new}}$ with $a + W_0 \le |\widehat{w}_{\mathrm{new}}|$ has $\widehat{w}_{\mathrm{new}}[a..a+W_0)$ equal to:
- $\widehat{w}[a..a+W_0)$ if $a + W_0 \le j_1$;
- $\widehat{w}[a..j_1)\,\widehat{w}[j_2..j_2 + (a + W_0 - j_1)) = \widehat{w}[a..j_1)\,\widehat{w}[j_1..a + W_0) = \widehat{w}[a..a+W_0)$ if $a < j_1 < a + W_0$ (since $a + W_0 - j_1 < W_0$ and $s$ starts at both $j_1$ and $j_2$);
- $\widehat{w}[a + (j_2 - j_1)..a + (j_2 - j_1) + W_0)$ if $a \ge j_1$.

Thus the map sending $a \mapsto a$ (for $a < j_1$) and $a \mapsto a + (j_2 - j_1)$ (for $a \ge j_1$) is an injection from the $W_0$-gram occurrences in $\widehat{w}_{\mathrm{new}}$ into those in $\widehat{w}$ whose image contains every marked occurrence (since every marked $m \in \mathcal{M}$ has $[m, m + W_0) \subseteq P$, disjoint from $[j_1, j_2)$). Inductively across all deletions, for every $\Gamma \in \widehat{\Sigma}^{W_0}$: if $\mathrm{occ}(\Gamma, \widehat{x}) < T_0$ then all occurrences were marked so $\mathrm{occ}(\Gamma, \widehat{x}') = \mathrm{occ}(\Gamma, \widehat{x})$; if $\mathrm{occ}(\Gamma, \widehat{x}) \ge T_0$ then at least $T_0$ occurrences were marked so $\mathrm{occ}(\Gamma, \widehat{x}') \ge T_0$.

Now let $1 \le W < W_0$ and $\gamma \in \widehat{\Sigma}^W$. Partition the occurrences of $\gamma$ in $\widehat{x}$ (resp. $\widehat{x}'$) into those starting at positions $a$ with $a + W_0 > |\widehat{x}|$ (which lie wholly inside the marked suffix of length $\min(W_0, |\widehat{x}|)$, hence have the exact same count $c_{\mathrm{suff}}(\gamma)$ in $\widehat{x}$ and $\widehat{x}'$ by (2)) and those with $a + W_0 \le |\widehat{x}|$ (each extending to a unique $W_0$-gram with prefix $\gamma$):

$$\mathrm{occ}(\gamma, \widehat{x}) = c_{\mathrm{suff}}(\gamma) + \sum_{\Gamma \in \gamma \widehat{\Sigma}^{W_0 - W}} \mathrm{occ}(\Gamma, \widehat{x}), \qquad \mathrm{occ}(\gamma, \widehat{x}') = c_{\mathrm{suff}}(\gamma) + \sum_{\Gamma \in \gamma \widehat{\Sigma}^{W_0 - W}} \mathrm{occ}(\Gamma, \widehat{x}').$$

If every term in the sum is identical in $\widehat{x}$ and $\widehat{x}'$, then $\mathrm{occ}(\gamma, \widehat{x}') = \mathrm{occ}(\gamma, \widehat{x})$; otherwise some term satisfies both $\mathrm{occ}(\Gamma, \widehat{x}) \ge T_0$ and $\mathrm{occ}(\Gamma, \widehat{x}') \ge T_0$, so both sums are $\ge T_0$. This proves (1).

For (3), $|\mathcal{M}| \le 2 W_0 + 1 + \hat{\sigma}^{W_0} T_0$, so $P$ covers at most $|\mathcal{M}| W_0$ positions and creates at most $|\mathcal{M}| + 1$ maximal unmarked gaps, each of length $\le \hat{\sigma}^{W_0} + W_0$ at termination. Hence

$$|\widehat{x}'| \le |\mathcal{M}| W_0 + (|\mathcal{M}| + 1)(\hat{\sigma}^{W_0} + W_0) \le (\hat{\sigma}^{W_0} T_0 + 2 W_0 + 2)(\hat{\sigma}^{W_0} + 2 W_0).$$

Each symbol in $\widehat{x}'$ expands to length $< V_0 + P_{\max}$, so $|x'| \le B(\sigma, M, R, q)$.

For (4), suppose $|x| > B(\sigma, M, R, q)$ and $L \ge |x'|$.
- *Case A (Step 1 produced at least one macro-symbol $\mu = \langle u, r_{\mathrm{mod}} \rangle$ in $\widehat{x}$):* If $\mu$ survives in $\widehat{x}'$, set $\widehat{y} = \widehat{x}'$ and expand that single occurrence of $\mu$ by $m p$ extra characters (where $p = |u| \le P_{\max}$ and $m = \lceil (L - |x'|) / p \rceil \ge 0$), obtaining $y$ with $L \le |y| < L + p \le L + B(\sigma, M, R, q)$. If no macro-symbol survived in $\widehat{x}'$, then Step 2 deleted at least one cycle (since $|\widehat{x}'| < |\widehat{x}|$), so Case B applies.
- *Case B (Step 2 deleted at least one cycle $C = \widehat{w}[j_1..j_2)$ with $1 \le |C| \le \hat{\sigma}^{W_0}$ and $s = \widehat{w}[j_1..j_1+W_0) = \widehat{w}[j_2..j_2+W_0)$):* Note that $s$ started at $j_1$ inside an unmarked gap of $\widehat{w}$, so $\mathrm{occ}(s, \widehat{x}) \ge T_0$ (otherwise every occurrence of $s$ in $\widehat{x}$ would have been marked and protected), and hence by (1) $\mathrm{occ}(s, \widehat{x}') \ge T_0 \ge 1$. Pick any occurrence of $s$ in $\widehat{x}'$, write $\widehat{x}' = U\, s\, V$, and for $m \ge 1$ define $\widehat{y} = U\, C^m\, s\, V$. Notice that $\widehat{w}[j_1 + t] = \widehat{w}[j_2 + t]$ for all $0 \le t < W_0$ implies $\widehat{w}[j_1..j_2 + W_0) = C s$ has period $|C|$, so $s$ is the length-$W_0$ prefix of $C^\infty$, and therefore $C^m s$ both starts with $s$ and ends with $s$ for every $m \ge 1$.
  - Every $W_0$-gram of $U C^m s V$ crossing into $C^m s$ matches $U s$ (since $C^m s$ starts with $s$), and every $W_0$-gram crossing out of $C^m s$ matches $s V$ (since $C^m s$ ends with $s$).
  - Every $W_0$-gram strictly inside $C^m s$ is a $W_0$-gram of $C s$ (if $|C| \ge W_0$, its start falls in $C$ and it ends in $C$ or in the prefix $s$ of $C$, which equals the prefix $s$ of $C s$; if $|C| < W_0$, $C^m s$ is a prefix of $C^\infty$, whose length-$W_0$ factors all appear in the length-$(|C| + W_0)$ prefix $C s$!). Every $W_0$-gram of $C s$ started inside the unmarked interval $[j_1, j_2)$ of $\widehat{w}$, hence occurred in $\widehat{x}$ with count $\ge T_0$, and therefore already has count $\ge T_0$ in $\widehat{x}'$!
  - Consequently, adding $C^m$ increases $\mathrm{occ}(\Gamma, \cdot)$ only for $W_0$-grams $\Gamma$ already having count $\ge T_0$ in both $\widehat{x}$ and $\widehat{x}'$, leaving all counts $< T_0$ unchanged! Thus properties (1) and (2) hold between $\widehat{y}$ and $\widehat{x}$ (and no literal $P_{\max}$-periodic run of length $\ge V_0 + 4 P_{\max}$ is created: any such run inside $C^m s$ lies in a factor of $C s$ since $V_0 + 4 P_{\max} < W_0$, contradicting Step 1 on $\widehat{x}$; and any such run crossing into or out of $C^m s$ would either stop inside $s$ — already present in $U s V$ — or traverse all of $s$, forcing $s$ to be $P_{\max}$-periodic of length $W_0 > V_0 + 4 P_{\max}$, again contradicting Step 1).
  - Finally, expanding every macro-symbol in $\widehat{y}$ canonically gives $|y| = |x'| + m \cdot |\mathrm{exp}(C)|$, where $1 \le |\mathrm{exp}(C)| \le (V_0 + P_{\max})\hat{\sigma}^{W_0} \le B(\sigma, M, R, q)$. Choosing $m = \lceil (L - |x'|) / |\mathrm{exp}(C)| \rceil$ yields $L \le |y| < L + |\mathrm{exp}(C)| \le L + B(\sigma, M, R, q)$. $\square$

*(Subtlety verified in Case B: when $|C| \ge W_0$, every length-$W_0$ factor starting at index $t$ inside the first $m-1$ copies of $C$ wraps from the suffix of $C$ into the prefix of the next $C$, which equals $s$ — identical to wrapping into $s$ in $C s$! And in the last copy of $C$, it wraps directly into $s$. Also, if $\mathrm{occ}(s, \widehat{x}) < T_0$ had held, then every occurrence of $s$ in $\widehat{x}$ would be marked; since Step 2 maintains the marked positions by shifting indices across deletions, the occurrence of $s$ at $j_1$ in $\widehat{w}$ would have been marked and thus inside $P$, contradicting that $[j_1, j_2)$ lies in an unmarked gap!)*

---

## 4. Pointed-Ball Ehrenfeucht–Fraïssé Equivalence

For $x \in \Sigma^*$ and $R \ge 1$, let $\mathcal{B}_R(x)$ denote the structure with domain $B_R(x)$, distinguished element $x$, binary rule-labelled relations $\xrightarrow{r}$ ($r \in \mathcal{R}$), and bounded-distance relations $d_{\le s}$ ($0 \le s \le 2R$).

**Lemma 4 (Ball Equivalence).**
*Let $x, y \in \Sigma^*$ be admissible expansions of macro-words $\widehat{x}, \widehat{y} \in \widehat{\Sigma}^*$ satisfying properties (1)–(2) of Lemma 3 (with parameters $\sigma, M, R, q$, where $R \ge 1$, $q \ge 0$), and assume every literal segment of $\widehat{x}$ and $\widehat{y}$ contains no $P_{\max}$-periodic run of length $\ge V_0 + 4 P_{\max}$. Then Duplicator wins the $q$-round Ehrenfeucht–Fraïssé game between $\mathcal{B}_R(x)$ and $\mathcal{B}_R(y)$ (starting with $(x, y)$ already matched).*

*Proof.* We maintain a two-level matching invariant across sub-steps $t \in \{0, \dots, Q\}$ (where $Q = q R$).

**Level 1 (Macro-position matching game).** Maintain a list of matched macro-positions $(e_1, e'_1), \dots, (e_m, e'_m)$ with $e_j \in [0, |\widehat{x}|]$, $e'_j \in [0, |\widehat{y}|]$, including the two virtual sentinels $(e_0, e'_0) = (0, 0)$ and $(e_{\mathrm{end}}, e'_{\mathrm{end}}) = (|\widehat{x}|, |\widehat{y}|)$, with $m \le t + 2$, such that:
- **(M1) Halo equality:** For every $j$, the clamped macro-intervals $[\max(0, e_j - W_t), \min(|\widehat{x}|, e_j + W_t))$ in $\widehat{x}$ and $[\max(0, e'_j - W_t), \min(|\widehat{y}|, e'_j + W_t))$ in $\widehat{y}$ are equal strings, with $e_j$ and $e'_j$ at the same offset from their respective left endpoints (in particular, $e_j$ and $e'_j$ hold identical symbols, whether literal or macro-symbols!).
- **(M2) Component consistency:** Let $H_t = \bigcup_j [e_j - W_t, e_j + W_t]$ (clamped to $[0, |\widehat{x}|]$) and $H'_t = \bigcup_j [e'_j - W_t, e'_j + W_t]$ (clamped to $[0, |\widehat{y}|]$). Partition the matched indices into the connected components of the graph $j_1 \sim j_2 \iff |e_{j_1} - e_{j_2}| \le 2 W_t$. Then the exact same partition arises from $|e'_{j_1} - e'_{j_2}| \le 2 W_t$; within each component, $e_{j_1} - e_{j_2} = e'_{j_1} - e'_{j_2}$ identically (so corresponding connected components of $H_t$ and $H'_t$ are identical macro-strings); and between distinct components, both $|e_{j_1} - e_{j_2}| > 2 W_t$ and $|e'_{j_1} - e'_{j_2}| > 2 W_t$ (so distinct components of $H_t$, resp. $H'_t$, are strictly disjoint).

At $t = 0$, only the sentinels $(0, 0)$ and $(|\widehat{x}|, |\widehat{y}|)$ are present. By Lemma 3(2), the first and last $\min(W_0, |\widehat{x}|)$ symbols match identically. Moreover, if $|\widehat{x}| \le 2 W_0$, then every position of $\widehat{x}$ lies in the marked prefix or suffix of Step 2, so Step 2 deletes nothing and $\widehat{y} = \widehat{x}$ (with $|\widehat{y}| = |\widehat{x}| \le 2 W_0$). Conversely, if $|\widehat{x}| > 2 W_0$, then by Lemma 3(1)–(2) (summing $\mathrm{occ}(a, \cdot)$ over all $a \in \widehat{\Sigma}$, since $2 W_0 < T_0$), we cannot have $|\widehat{y}| \le 2 W_0$ (otherwise $|\widehat{y}| = \sum_a \mathrm{occ}(a, \widehat{y}) = \sum_a \mathrm{occ}(a, \widehat{x}) = |\widehat{x}| > 2 W_0$, a contradiction; also marking the first $\min(W_0 + 1, |\widehat{x}|)$ positions directly guarantees $|\widehat{y}| \ge 2 W_0 + 1$). Thus $|\widehat{x}| \le 2 W_0 \iff |\widehat{y}| \le 2 W_0$, and when both hold we have $\widehat{x} = \widehat{y}$, establishing (M1) and (M2) at $t = 0$.

*Single sub-step $t \to t + 1$:* Suppose Spoiler selects a position $p \in [0, |\widehat{x}|]$ (the case $p' \in [0, |\widehat{y}|]$ is completely symmetric). Since $W_t = 8 W_{t+1}$, we distinguish two cases for the interval $J = [p - W_{t+1}, p + W_{t+1}]$ (clamped to $[0, |\widehat{x}|]$):
- *Case 1 ($J \subseteq H_t$):* Because the connected components of the half-open union $H_t = \bigcup_j [\max(0, e_j - W_t), \min(|\widehat{x}|, e_j + W_t))$ are pairwise disjoint and $J$ is contiguous, $J$ lies in a single component $K$ of $H_t$. Pick any $j \in K$ and set $p' := e'_j + (p - e_j)$ (well-defined, independent of $j \in K$ by (M2)). Then $[p' - W_{t+1}, p' + W_{t+1}]$ equals $J$ as a macro-string (M1), $p' - e'_k = p - e_k$ for all $k \in K$, and for every $k \notin K$, since $[e_k - W_t, e_k + W_t)$ is disjoint from $K \supseteq J$, we have either $e_k + W_t \le p - W_{t+1}$ or $p + W_{t+1} \le e_k - W_t$, yielding $|p - e_k| \ge W_t + W_{t+1} > 2 W_{t+1}$ and similarly $|p' - e'_k| \ge W_t + W_{t+1} > 2 W_{t+1}$ (M2).
- *Case 2 ($J \not\subseteq H_t$):* Then in particular $p > W_t - W_{t+1} = 7 W_{t+1} > W_{t+1}$ and $|\widehat{x}| - p > W_t - W_{t+1} > W_{t+1}$, so $J = [p - W_{t+1}, p + W_{t+1}]$ is unclamped of length $W := 2 W_{t+1} + 1 \le W_0 / 4 + 1 < W_0$ (since $t + 1 \ge 1$ gives $W_{t+1} \le W_1 = W_0 / 8$). Let $\gamma = \widehat{x}[p - W_{t+1}..p + W_{t+1} + 1) \in \widehat{\Sigma}^W$. Let $c_{\mathrm{in}}$ be the number of occurrences of $\gamma$ wholly contained inside $H_t$; by (M2), the exact same number $c_{\mathrm{in}}$ are wholly contained inside $H'_t$. Because $J \not\subseteq H_t$, we have $\mathrm{occ}(\gamma, \widehat{x}) \ge c_{\mathrm{in}} + 1$. Also $c_{\mathrm{in}} \le |H_t| \le (t + 2)(2 W_0 + 1) \le (Q + 2)(2 W_0 + 1) < T_0$. By Lemma 3(1), either $\mathrm{occ}(\gamma, \widehat{y}) = \mathrm{occ}(\gamma, \widehat{x}) \ge c_{\mathrm{in}} + 1$ or $\mathrm{occ}(\gamma, \widehat{y}) \ge T_0 \ge c_{\mathrm{in}} + 1$. Hence there exists an occurrence $p'$ of $\gamma$ in $\widehat{y}$ whose interval $J' = [p' - W_{t+1}, p' + W_{t+1}]$ is **not** wholly contained in $H'_t$. Then (M1) holds immediately by equality of $\gamma$, and for every existing index $k$, $J \not\subseteq [e_k - W_t, e_k + W_t)$ gives either $p - W_{t+1} < e_k - W_t$ or $p + W_{t+1} \ge e_k + W_t$, hence $|p - e_k| \ge W_t - W_{t+1} = 7 W_{t+1} > 2 W_{t+1}$, and identically $|p' - e'_k| \ge 7 W_{t+1} > 2 W_{t+1}$, establishing (M2) (note $p, p'$ form a singleton component at $t+1$, and all previously disjoint components stay disjoint since $W_{t+1} < W_t$).

*(Minor check on Case 2 boundary of half-open $H_t = \bigcup_j [\max(0, e_j - W_t), \min(|\widehat{x}|, e_j + W_t))$: if $J \not\subseteq [e_k - W_t, e_k + W_t)$, then either $e_k - p > W_t - W_{t+1}$ or $p - e_k \ge W_t - W_{t+1}$, matching (M1) exactly (including when $p + W_{t+1} = e_k + W_t < |\widehat{x}|$). Also, when checking existing pairs $(e_a, e_b)$ in the same component with $|e_a - e_b| \le 2 W_t$ but $> 2 W_{t+1}$, they split into separate components at $t+1$ while preserving $e_a - e_b = e'_a - e'_b > 2 W_{t+1}$. Exact!)*

**Level 2 (1D periodic-gap matching game inside each matched macro-symbol).** Whenever a macro-symbol $\mu = \langle u, r_{\mathrm{mod}} \rangle$ (with minimal period $p = |u| \le P_{\max}$) is matched to $\mu' = \langle u, r_{\mathrm{mod}} \rangle$ in Level 1, its concrete expansions in $x$ and $y$ are $u$-periodic factors $g, g'$ with lengths $|g|, |g'| \ge V_0$ and $|g| \equiv |g'| \pmod p$. Maintain a sorted list of matched concrete offsets $0 = d_0 < d_1 < \dots < d_s < d_{s+1} = |g|$ and $0 = d'_0 < d'_1 < \dots < d'_s < d'_{s+1} = |g'|$ ($s \le t_g$, where $t_g \le Q$ counts the defect-insertion sub-steps spent in $\mu$) such that for every consecutive gap $h_j = d_{j+1} - d_j$ and $h'_j = d'_{j+1} - d'_j$:

$$\text{(P1)}\quad h_j = h'_j, \qquad\text{or}\qquad \min(h_j, h'_j) \ge V_{t_g} \;\text{ and }\; h_j \equiv h'_j \pmod p.$$

At $t_g = 0$, $s = 0$, $h_0 = |g| \ge V_0$, $h'_0 = |g'| \ge V_0$, and $|g| \equiv |g'| \pmod p$, so (P1) holds.

*Adding one offset $d \in (0, |g|)$ at sub-step $t_g \to t_g + 1$:* Find the unique gap $[d_j, d_{j+1})$ containing $d$.
- If $h_j = h'_j$, set $d' := d'_j + (d - d_j)$ (both new sub-gaps match exactly).
- If $h_j \neq h'_j$, then $\min(h_j, h'_j) \ge V_{t_g} = 4 V_{t_g + 1}$ and $h_j \equiv h'_j \pmod p$. Write $a = d - d_j$ and $b = d_{j+1} - d$ (so $a + b = h_j$).
  - If $a < V_{t_g + 1}$: set $d' := d'_j + a$. Then $d' - d'_j = a$ (exact), and $d'_{j+1} - d' = h'_j - a \ge 3 V_{t_g + 1} \ge V_{t_g + 1}$ with $h'_j - a \equiv h_j - a = b \pmod p$.
  - Else if $b < V_{t_g + 1}$: set $d' := d'_{j+1} - b$ (symmetric).
  - Else ($a, b \ge V_{t_g + 1}$): pick the unique $a' \in [V_{t_g + 1}, V_{t_g + 1} + p)$ with $a' \equiv a \pmod p$, and set $d' := d'_j + a'$. Then $a' \ge V_{t_g + 1}$, $a' \equiv a \pmod p$, and $b' := h'_j - a' \ge 4 V_{t_g + 1} - (V_{t_g + 1} + P_{\max}) = 3 V_{t_g + 1} - P_{\max} \ge V_{t_g + 1}$ (since $V_{t_g + 1} \ge V_Q > P_{\max}$), with $b' \equiv h_j - a = b \pmod p$.

All other gaps are unchanged and satisfy $V_{t_g} > V_{t_g + 1}$. Thus (P1) holds at $t_g + 1$.

*(Inserting a dirty interval in one sub-step.)* When inserting a dirty interval $I = [d, d + \Delta)$ of length $\Delta \le R M$ strictly inside a long gap $[d_j, d_{j+1})$ of $\mu$ (with $h_j \neq h'_j$, so $\min(h_j, h'_j) \ge V_{t_g} = 4 V_{t_g + 1}$ and $h_j \equiv h'_j \pmod p$), let $a = d - d_j$ and $b = d_{j+1} - (d + \Delta)$ (so $a + \Delta + b = h_j$). We place $I' = [d', d' + \Delta)$ in one sub-step ($t_g \to t_g + 1$) as follows: if $a < V_{t_g + 1}$, set $a' = a$ (so $b' = h'_j - a - \Delta \ge 3 V_{t_g + 1} - R M > V_{t_g + 1}$); else if $b < V_{t_g + 1}$, set $b' = b$ (so $a' = h'_j - b - \Delta \ge 3 V_{t_g + 1} - R M > V_{t_g + 1}$); else choose the unique $a' \in [V_{t_g + 1}, V_{t_g + 1} + p)$ with $a' \equiv a \pmod p$ (so $b' = h'_j - a' - \Delta \ge 3 V_{t_g + 1} - P_{\max} - R M > V_{t_g + 1}$). In all three cases, $I'$ matches $I$ identically with matching phase $\bmod p$, the remaining sub-gaps satisfy (P1) at $t_g + 1$, and only $1$ Level-2 sub-step is consumed, ensuring $t_g \le Q$ across all $q$ rounds.

**Duplicator's strategy in the $q$-round EF game on $\mathcal{B}_R(x)$ vs $\mathcal{B}_R(y)$.**
We maintain the invariant that after $i \in \{0, \dots, q\}$ rounds with played pairs $(u_1, v_1), \dots, (u_i, v_i)$:
1. At most $i R \le Q$ macro-positions (beyond sentinels) have been added in Level 1, and at most $i R \le Q$ defect offsets have been added in total across all Level-2 macro-symbols.
2. Each $u_a \in B_R(x)$ (resp. $v_a \in B_R(y)$) is obtained from $x$ (resp. $y$) by:
   - identical concrete patches $(I, \beta)$ inside the matched local clusters of $x$ and $y$ (obtained by merging all concrete defect regions — both those in literal macro-positions and those pinned inside Level-2 macro-symbols — that are separated by $< V_Q$ untouched characters; by (M1), (M2), and (P1), every concrete cluster $K_\ell$ of $x$ equals the corresponding concrete cluster $K'_\ell$ of $y$ identically, and every gap $g_\ell$ between consecutive clusters is either **exact** ($g_\ell = g'_\ell$), **long non-periodic** (containing $\ge W_Q$ macro-symbols, with matching $W_Q$-prefix and $W_Q$-suffix, and not $P_{\max}$-periodic), or **long periodic** (a $u_\ell$-periodic factor with minimal period $p_\ell \le P_{\max}$, $|g_\ell|, |g'_\ell| \ge V_Q$, and $|g_\ell| \equiv |g'_\ell| \pmod{p_\ell}$)), AND
   - identical **pure-shift** length adjustments $\delta_{a, \ell} \in [-R M, R M]$ (with $p_\ell \mid \delta_{a, \ell}$) on the long periodic gaps $g_\ell$ (with $\delta_{a, \ell} = 0$ on exact and long non-periodic gaps).

*(Round $i \to i + 1$):* Suppose Spoiler plays $u_{i+1} \in B_R(x)$ (the case $v_{i+1} \in B_R(y)$ is symmetric). By Lemma 1, fix a patch decomposition $\mathcal{P} = ((I_1, \beta_1), \dots, (I_s, \beta_s))$ of $u_{i+1}$ relative to $x$ with $s \le R$, $\sum |I_j| \le R M$, $\sum |\beta_j| \le R M$. Process each dirty interval $(I_j, \beta_j)$ in turn:
- If $I_j$ intersects a literal region of $\widehat{x}$ (or the $2 P_{\max}$-char flanking border of a macro-symbol), pick any macro-position $p$ of $\widehat{x}$ touched by $I_j$ and run one Level-1 sub-step to obtain the matched macro-position $p'$ of $\widehat{y}$. Since $|I_j| \le R M \ll W_{t+1}$, the entire interval $I_j$ lies inside the matched $W_{t+1}$-halo of $p$ (and if $I_j$ overlaps an adjacent macro-symbol $\mu$, that exact same macro-symbol $\mu$ sits at the matching position in $\widehat{y}$ and expands to a $u_\mu$-periodic run of length $\ge V_0 \gg R M$, so $I_j$ maps identically to an interval $I'_j$ in $y$ with $x[I_j] = y[I'_j]$!).
- If $I_j$ lies strictly inside the expanded interior of a macro-symbol $\mu = \langle u, r_{\mathrm{mod}} \rangle$ (not touching its $2 P_{\max}$-char borders):
  - First, if $\mu$ is not yet matched in Level 1, run one Level-1 sub-step at $\mu$'s macro-position to match $\mu$ with $\mu'$ in $\widehat{y}$. (Even if all $s = R$ dirty intervals lie in $R$ distinct previously unmatched macro-symbols, this uses at most $R$ Level-1 sub-steps and at most $R$ Level-2 sub-steps in round $i+1$, keeping both totals $\le q R = Q$ across all $q$ rounds.)
  - If replacing $x[I_j]$ by $\beta_j$ is *period-preserving* inside the current Level-2 gap $g_\ell$ containing $I_j$ (meaning $p_\mu \mid (|\beta_j| - |I_j|)$ and the resulting gap remains purely $u$-periodic of length $|g_\ell| + |\beta_j| - |I_j|$), simply record the pure shift $\delta := |\beta_j| - |I_j|$ on that Level-2 gap $g_\ell$ (note that if $g_\ell$ is an exact gap of length $< V_Q$, instead pin $I_j$ inside $g_\ell$ as an exact concrete patch — exact match since $g_\ell = g'_\ell$!).
  - Otherwise, run one Level-2 sub-step inside $\mu$ to place $I_j$ at the matching interval $I'_j$ inside $\mu'$ (consuming $1$ Level-2 sub-step and keeping exact substring equality $x[I_j] = y[I'_j]$ and exact boundary matching mod $p_\mu$!).

Define $v_{i+1}$ by applying the matching patches $(I'_j, \beta_j)$ and pure shifts $\delta$ to $y$. Check that $v_{i+1} \in B_R(y)$: every step of the witnessing walk $x = w_0 \mathrel{-_{\mathcal{R}}} \cdots \mathrel{-_{\mathcal{R}}} w_r = u_{i+1}$ ($r \le R$) operates purely inside the dirty intervals (Lemma 1), and each dirty interval $(I_j, \beta_j)$ either has an identical concrete copy in $y$ (with identical adjacent context of width $\ge 2 M$!) or is a pure shift inside a matched $u$-periodic gap of length $\ge V_Q \gg 4 R M$. In particular, for a period-preserving dirty interval $(I_j, \beta_j)$ inside a long $u$-periodic gap $g'_\ell$ of length $\ge V_Q$, the witnessing sub-walk acts strictly inside a factor of length $\le R M$ of $u^\infty$ (with $M$ untouched boundary chars on each side), which embeds identically into the interior of $g'_\ell$ (at matching phase mod $p_\mu$). Thus $d(y, v_{i+1}) \le r \le R$, so $v_{i+1} \in B_R(y)$!

**Boundary clustering at the end of round $q$.**
At round $q$, any two distinct Level-1 components satisfy $|e_{j_1} - e_{j_2}| > 2 W_Q$ and $|e'_{j_1} - e'_{j_2}| > 2 W_Q$. Hence every **long non-periodic gap** $g_\ell$ between distinct Level-1 components contains disjoint matched $W_Q$-macro-symbol prefix $P_L$ and suffix $P_R$ (and thus concrete length $\ge 2 W_Q - 2 R M > W_Q$, also holding for outer gaps $g_0, g_m$ bounded by the sentinels $0$ and $|\widehat{x}|$ whenever they exceed $2 W_Q$ macro-symbols; shorter outer gaps are merged into $K_1, K_m$). Moreover, $g_\ell$ is not $P_{\max}$-periodic and neither is $g'_\ell$: if either were contained in a single $P_{\max}$-periodic run of length $\ge W_Q > V_0 + 4 P_{\max}$, Step 1 would have contracted it into a single macro-symbol rather than a subword of $\ge W_Q$ macro-symbols.

And inside each Level-2 macro-symbol $\mu$, all gaps satisfy (P1): either exact ($h_j = h'_j$) or long $u_\mu$-periodic ($h_j, h'_j \ge V_Q$ and $h_j \equiv h'_j \pmod{p_\mu}$). Merging consecutive exact gaps and concrete patches yields the alternating decomposition

$$x = g_0\, K_1\, g_1\, K_2 \cdots K_m\, g_m, \qquad y = g'_0\, K_1\, g'_1\, K_2 \cdots K_m\, g'_m,$$

where:
- every concrete cluster $K_j$ is identical in $x$ and $y$, and all $u_a$ (resp. $v_a$) agree identically on $K_j$ (replacing $K_j$ by $\alpha_{a, j}$);
- every gap $g_\ell$ is either **long non-periodic** (neither $g_\ell$ nor $g'_\ell$ has any period in $\{1, \dots, P_{\max}\}$, with length $\ge W_Q$ and identical $W_Q$-prefix and $W_Q$-suffix, and zero shift $\delta_{a, \ell} = 0$), or **long periodic** (both $g_\ell$ and $g'_\ell$ have the same minimal period $p_\ell \le P_{\max}$ and root $u_\ell$, $|g_\ell|, |g'_\ell| \ge V_Q$, $|g_\ell| \equiv |g'_\ell| \pmod{p_\ell}$, and identical pure shift $\delta_{a, \ell} \in [-R M, R M]$ with $p_\ell \mid \delta_{a, \ell}$).

*(Note: $g_0$ and $g_m$ may be empty if included in $K_1, K_m$.)*

**Preservation of atomic relations at $i = q$.** Take any $a, b \in \{1, \dots, q\}$ (or include $u_0 = x, v_0 = y$). We verify:
1. **$u_a = u_b \iff v_a = v_b$:**
   Suppose $u_a = u_b$. By symmetry, it suffices to show $v_a = v_b$. Form the canonical decomposition of $u_a$ and $u_b$ along $K_1, \dots, K_m$ and gaps $g_0, \dots, g_m$. Because $u_a$ and $u_b$ carry identical strings $\alpha_{a, j}, \alpha_{b, j}$ on every cluster $K_j$ in $x$ and $y$, the exact same clusters turn pure $u_\ell$-periodic (merging adjacent long periodic gaps $g_{j-1}$ and $g_j$ into one long $u_\ell$-periodic run) in $v_a$ and $v_b$.
   - At any long non-periodic gap $g_\ell$ (whose untouched middle has length $\ge W_Q - 4 R M > 2 P_{\max}$ and is not $P_{\max}$-periodic), the cumulative length shift $d_\ell = (\text{pos of } g_\ell \text{ in } u_a) - (\text{pos of } g_\ell \text{ in } u_b)$ satisfies $|d_\ell| \le 2 R M < P_{\max}$, so Lemma 2 forces $d_\ell = 0$. Hence $u_a$ and $u_b$ agree separately to the left and right of $g_\ell$ (and identically for $v_a$ and $v_b$).
   - Between two consecutive long non-periodic gaps (or word endpoints), merge any cluster $K_j$ where $\alpha_{a, j}$ smoothly continues the common $u$-period of its adjacent long periodic gaps into one long $u$-periodic run $G_{a, r}$ (of length equal to the sum of constituent $|g_\ell|$ and $|\alpha_{a, j}|$ plus the sum of constituent $\delta_{a, \ell}$), leaving unmerged defect blocks $D_{a, r}$ breaking $P_{\max}$-periodicity while every $G_{a, r}$ has length $\ge V_Q - R M > 4 P_{\max}$ and minimal period $\le P_{\max}$. Equality $u_a = u_b$ forces the exact same sequence of defect blocks $D_{a, r} = D_{b, r}$ and long periodic runs $G_{a, r}$ and $G_{b, r}$ of equal length $|G_{a, r}| = |G_{b, r}|$. Because distinct gaps $g_\ell$ are separated by at least $V_Q - R M > 4 R M$ whereas shifts satisfy $|\delta_{a, \ell}|, |\delta_{b, \ell}| \le R M$, each matched pair $(G_{a, r}, G_{b, r})$ must span the exact same set of constituent gaps $g_\ell$ and clusters $K_j$ (and any relative shift $d \in [-2RM, 2RM]$ between $\alpha_{a, j}$ and $\alpha_{b, j}$ inside the same cluster $K_j$ is identical in $x$ and $y$). Hence the constituent lengths $\sum |g_\ell|$ cancel identically in $|G_{a, r}| = |G_{b, r}|$ and $|G'_{a, r}| = |G'_{b, r}|$, yielding $|G'_{a, r}| = |G'_{b, r}|$ as well.
   - Thus $u_a = u_b \iff v_a = v_b$.

2. **$d(u_a, u_b) \le s \iff d(v_a, v_b) \le s$ for all $s \in \{0, \dots, 2R\}$, AND $u_a \xrightarrow{r} u_b \iff v_a \xrightarrow{r} v_b$ for all $r \in \mathcal{R}$:**
   First check $u_a \xrightarrow{r} u_b$ (with $r = (\ell, r') \in \mathcal{R}$). By symmetry, assume $u_a \xrightarrow{r} u_b$ via applying $(\ell, r')$ at position $p$ in $u_a$.
   - *Subcase (a) (self-loop rule $\ell = r'$, so $u_a = u_b$):* Then $v_a = v_b$ by (1), and it suffices to verify that $\ell$ occurs in $u_a \iff \ell$ occurs in $v_a$. If $\ell = \varepsilon$, it occurs in both. Otherwise $1 \le |\ell| \le M < W_Q$. If $\ell$ occurs inside some $\alpha_{a, j}$ (or within distance $M$ of $\alpha_{a, j}$ inside an adjacent gap's matched $W_Q$-prefix/suffix or inside a long periodic gap of length $\ge V_Q - R M > M$), it occurs identically in $v_a$. Otherwise $\ell$ occurs strictly inside a long periodic gap $g_\ell$ (where $\ell$ is a factor of $u_\ell^\infty$, hence also occurs in $g'_\ell$ of length $\ge V_Q - R M > 2 P_{\max} + M$), or at distance $> M$ from all clusters inside a long non-periodic gap $g_\ell$. In the latter case, consider where $\ell$ sits in the macro-encoding $\widehat{x}$: if it lies inside a macro-symbol $\mu$, then either $\mu$ is untouched in $v_a$ or its remaining long periodic gap has length $\ge V_Q - R M > 2 P_{\max} + M$, so $\ell$ occurs in $v_a$ in either case; if it crosses the cut between a literal $2 P_{\max}$-border and the trimmed interior of a macro-symbol $\mu$ (of minimal period $p_\mu \le P_{\max}$), shifting $\ell$ left by $k p_\mu$ with $k = \lceil (|\ell| - 1)/p_\mu \rceil$ moves it wholly inside the literal $2 P_{\max}$-border (since $2 P_{\max} - (|\ell| - 1) - k p_\mu \ge 2 M$ for all $1 \le p_\mu \le P_{\max}$, $1 \le |\ell| \le M$); and if $\ell$ lies wholly in literal positions of $\widehat{x}$ outside all patch $M$-halos, then since $\ell \in \Sigma^{|\ell|} \subseteq \widehat{\Sigma}^{|\ell|}$ matches only literal positions in $\widehat{x}$ and $\widehat{y}$ (macro-symbols being disjoint from $\Sigma$), letting $c_{\mathrm{patch}} \le |\widehat{H}_Q| \le (Q + 2)(2 W_0 + 1) < T_0$ be the identical count of literal occurrences of $\ell$ intersecting patch $M$-halos in $\widehat{x}$ and $\widehat{y}$, Lemma 3(1) yields $\mathrm{occ}(\ell, \widehat{y}) \ge c_{\mathrm{patch}} + 1$, guaranteeing a literal occurrence of $\ell$ in $v_a$ outside all patch $M$-halos.
   - *Subcase (b) (non-trivial rule $\ell \neq r'$):* Applying $(\ell, r')$ at position $p$ modifies a span of width $\le M$. By (1) and Lemma 2, it either: (i) lies within distance $M$ of an unmerged cluster $K_j$ (replayed identically in $v_a$ since $K_j$ matches identically with margin $\ge W_Q \gg M$ on non-periodic sides and $\ge V_Q - R M \gg M$ on periodic sides), or (ii) falls strictly in the interior of a long periodic gap $G_{a, r}$ (at distance $> M$ from its ends), changing $G_{a, r}$'s length by $|r'| - |\ell|$ (period-preserving, since $\ell \neq r'$ and a non-period-preserving rule would produce a defect block in $u_b$ belonging to case (i)!), which replays identically inside the corresponding long periodic gap $G'_{a, r}$ of $v_a$ (length $\ge V_Q - R M > 2 P_{\max} + M$ and same residue mod $p_\ell$) to give $v_b$. (It cannot fall strictly in the interior of a long non-periodic gap $g_\ell$ with $\ell \neq r'$, since $u_b$ would then differ from $u_a$ inside $g_\ell$, contradicting that $g_\ell$ is unedited in both $u_a$ and $u_b$.) Thus $v_a \xrightarrow{r} v_b$.

   Finally, check $d(u_a, u_b) \le s$ ($0 \le s \le 2 R$). Suppose $u_a = z_0 \mathrel{-_{\mathcal{R}}} z_1 \mathrel{-_{\mathcal{R}}} \cdots \mathrel{-_{\mathcal{R}}} z_s = u_b$ is a shortest walk of length $s \le 2 R$. By Lemma 1 (applied with radius $s \le 2 R$ starting from $u_a$), $z_s = u_b$ admits a patch decomposition relative to $u_a$ with $\le s \le 2 R$ dirty intervals $(I'_1, \beta'_1), \dots, (I'_{s'}, \beta'_{s'})$ satisfying $\sum |I'_j| \le 2 R M$ and $\sum |\beta'_j| \le 2 R M$. Every step of the walk operates purely within these dirty intervals.
   - For each long non-periodic gap $g_\ell$, consider its disjoint matched $W_Q$-macro-symbol prefix $P_L$ and suffix $P_R$ (both matched identically in $g'_\ell$). At most $s' \le 2R$ dirty intervals of the walk intersect $P_L$, touching at most $\sum (|I'_j| + 1) \le 2 R M + 2 R$ macro-symbols; excluding at most $R M$ boundary macro-symbols absorbed by patches of $u_a$ or $u_b$ at the adjacent cluster edge, the remaining untouched macro-symbols of $P_L$ partition into at most $2 R + 1$ contiguous subwords. Because $W_Q = 10 R V_0$ and $4 P_{\max} = 16 R M + 8 M < V_0$ (with $V_0 \ge V_Q = 20 R^2 M + 20 R M + 20 M$), we have
     $$W_Q - 4 R M - 2 R > 9 R V_0 > 6 R V_0 \ge (2 R + 1)(2 V_0) > (2 R + 1)(V_0 + 4 P_{\max}),$$
     so by the Pigeonhole Principle there exists a completely untouched macro-subword $\widehat{h}^*_L$ of $P_L$ of macro-length $\ge V_0 + 4 P_{\max}$ (and symmetrically $\widehat{h}^*_R$ inside $P_R$). Its concrete expansion $h^*_L$ cannot have any period $p \le P_{\max}$: otherwise, since $|h^*_L| \ge |\widehat{h}^*_L| \ge V_0 + 4 P_{\max}$, Step 1's maximality and non-merging property would force $h^*_L$ inside a single long $P_{\max}$-periodic run of $x$, bounding $|\widehat{h}^*_L| \le 4 P_{\max} + 1 < V_0 + 4 P_{\max}$, a contradiction. Now compare the occurrence of $h^*_L$ in $z_s$ (which equals $u_b$ as a string) at position $i_{\mathrm{walk}} = i_a + D$ (with $|D| \le 2 R M$ by Lemma 1 applied to the walk $u_a \to^* z_s$) against the canonical occurrence of $h^*_L$ in $u_b$ at position $i_b$ (with $|i_a - i_b| \le 2 R M$ by Lemma 1 applied to $u_a, u_b \in B_R(x)$, since $g_\ell$ has zero shift $\delta_{a,\ell} = \delta_{b,\ell} = 0$). Setting $\Delta_{\mathrm{pre}} = i_{\mathrm{walk}} - i_b$, we have $|\Delta_{\mathrm{pre}}| \le |i_a - i_b| + |D| \le 4 R M < P_{\max}$, so Lemma 2 applied to $z_s = u_b$ forces $\Delta_{\mathrm{pre}} = 0$ (and symmetrically $\Delta_{\mathrm{suf}} = 0$ at $h^*_R$; for outer gaps $g_0, g_m$ of macro-length $> 2 W_Q$, sentinels $0$ and $|\widehat{x}|$ trivially yield $\Delta_{\mathrm{pre}} = 0$ on $g_0$ and $\Delta_{\mathrm{suf}} = 0$ on $g_m$). Hence $u_a$ and $u_b$ agree verbatim between $h^*_L$ and $h^*_R$, so any step of the walk operating in dirty intervals strictly between $h^*_L$ and $h^*_R$ can be deleted without changing the endpoints (since no step modifies any character of $h^*_L$ or $h^*_R$), contradicting minimality of $s$. Therefore every dirty interval of the walk inside $g_\ell$ lies wholly within $P_L$ (left of $h^*_L$) or wholly within $P_R$ (right of $h^*_R$), and replays identically in $P'_L$ or $P'_R$ of $g'_\ell$.
   - In each long periodic gap $G_{a, r}$ (of minimal period $p \le P_{\max}$ and root $u$, with $|G_{a, r}|, |G'_{a, r}| \ge V_Q - R M$ and $|G_{a, r}| \equiv |G'_{a, r}| \pmod p$), partition the dirty intervals inside $G_{a, r}$ into: those within distance $2 R M$ of the left boundary (replayed identically at the left boundary of $G'_{a, r}$), those within distance $2 R M$ of the right boundary (replayed identically at the right boundary of $G'_{a, r}$), and $c \le 2 R$ *interior* dirty intervals $J_1, \dots, J_c$ (with original lengths summing to $\le 2 R M$). Notice that the untouched sub-gaps separating $J_1, \dots, J_c$ are purely $u$-periodic, so sliding $J_1, \dots, J_c$ strictly into the interior of $G'_{a, r}$ — keeping the exact same phase $\bmod p$ for each $J_t$ and keeping each separating gap of length in $[2 M, 2 M + p)$ (matching the original separating gap mod $p$) — requires total length inside $G'_{a, r}$ at most:

     Accounting for a dirty interval starting at offset $2 R M$ from a boundary and extending up to $4 R M$, the total length required inside $G'_{a, r}$ is at most:

     $$4 R M \;(\text{left}) + 4 R M \;(\text{right}) + 2 R M \;(\textstyle\sum |J_t|) + (2 R + 1)(2 M + P_{\max})$$
     $$\le 10 R M + (2 R + 1)(4 R M + 4 M) = 8 R^2 M + 22 R M + 4 M < 20 R^2 M + 19 R M + 20 M = V_Q - R M \le |G'_{a, r}|,$$

     since $(V_Q - R M) - (8 R^2 M + 22 R M + 4 M) = 12 R^2 M - 3 R M + 16 M \ge 25 M > 0$ for all $R, M \ge 1$.

     Since $|G'_{a, r}| \equiv |G_{a, r}| \pmod p$ and every $J_t$ and separating gap preserves its length $\bmod p$, the remaining final gap before the right boundary also has the exact right phase $\bmod p$ and length $\ge 2 M$ (and the total net length change equals $|G_{b, r}| - |G_{a, r}| = |G'_{b, r}| - |G'_{a, r}|$). Replaying the exact same $s$ steps yields a valid walk of length $s$ from $v_a$ to $v_b$, so $d(v_a, v_b) \le s$.

*(Merged periodic clusters.)* Decomposing along all matched clusters $K_1, \dots, K_m$ of the Level-2 game — including any $K_j$ that $u_a$ replaced by a pure $u$-periodic string $\alpha_{a, j}$ — ensures every individual gap $g_\ell$ satisfies $|g_\ell|, |g'_\ell| \ge V_Q - R M$ and $|g_\ell| \equiv |g'_\ell| \pmod p$. Any step of the walk $u_a \to^* u_b$ creating a defect in $u_b$ lies in $u_b$'s cluster $K_j$ and hence within the $2 R M$ boundary margin of $g_{j-1}$ or $g_j$ (replayed identically in $g'_{j-1}, g'_j$), while any interior dirty interval $J_t$ inside $g_\ell$ is strictly period-preserving and slides into $g'_\ell$ at exact phase $\bmod p$, reproducing $v_b$. Likewise, if both $u_a$ and $u_b$ replace $K_j$ by pure $u$-periodic strings $\alpha_{a, j}, \alpha_{b, j}$ and a pure-gap step shifts a letter across $K_j$ by $d \in [-2RM, 2RM]$, the total shift across $g_{j-1}, K_j, g_j$ matches via the $2 R M$ boundary margins.

Thus Duplicator wins the $q$-round EF game on $\mathcal{B}_R(x)$ vs $\mathcal{B}_R(y)$. $\square$

---

## 5. Elementary Length Bounds and Complexity Theorem

Let $\varphi$ be any first-order sentence over $\{\xrightarrow{r} \mid r \in \mathcal{R}\} \cup \{=\}$ of quantifier rank $k \ge 1$. Convert $\varphi$ in polynomial time into prenex normal form

$$\varphi \equiv Q_1 x_1 \, Q_2 x_2 \cdots Q_k x_k \, \theta(x_1, \dots, x_k),$$

where $Q_i \in \{\exists, \forall\}$ and $\theta$ is quantifier-free (preserving quantifier rank $k$).

Define for $i = 1, \dots, k$:
- $r_i := 5^{k - i}$ (so $r_k = 1$ and $r_{i-1} = 5 r_i$);
- $B_{\mathrm{big}} := B(\sigma, M, r_1, k)$ (from Lemma 3; note $B(\sigma, M, r_i, k - i) \le B_{\mathrm{big}}$ for all $1 \le i \le k$, since $r_i \le r_1$ and $k - i < k$);
- $H_i := B_{\mathrm{big}} + 4 r_i M$ (strictly decreasing: $H_1 > H_2 > \dots > H_k > B_{\mathrm{big}}$);
- $N_0 := H_1$, and $N_i := N_{i-1} + 4 r_1 M + B_{\mathrm{big}} = H_1 + i(4 r_1 M + B_{\mathrm{big}})$ for $i = 1, \dots, k$.

(Notice that $\sum_{j = a+1}^{k} 2 r_j = 2 \cdot \frac{5^{k-a} - 1}{4} = \frac{1}{2}(r_a - 1) < \frac{1}{2} r_a$ for every $1 \le a \le k$.)

**Theorem 1 (Bounded-Length Characterization).**
*For every $i \in \{0, 1, \dots, k\}$ and all $x_1 \in \Sigma^{\le N_1}, \dots, x_i \in \Sigma^{\le N_i}$,*

$$\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) \models Q_{i+1} x_{i+1} \cdots Q_k x_k\,\theta(x_1, \dots, x_k) \iff \mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) \models Q_{i+1} x_{i+1} \in \Sigma^{\le N_{i+1}} \cdots Q_k x_k \in \Sigma^{\le N_k}\,\theta(x_1, \dots, x_k).$$

*In particular ($i = 0$), $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) \models \varphi$ iff $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) \models Q_1 x_1 \in \Sigma^{\le N_1} \cdots Q_k x_k \in \Sigma^{\le N_k}\,\theta(x_1, \dots, x_k)$.*

*Proof.* By downward induction on $i = k, k-1, \dots, 0$. The base case $i = k$ is trivial. For the inductive step from $i$ to $i - 1$ ($1 \le i \le k$), write $\psi(x_1, \dots, x_i) \equiv Q_{i+1} x_{i+1} \cdots Q_k x_k\,\theta(x_1, \dots, x_k)$. By induction hypothesis it suffices to prove that for all $x_1 \in \Sigma^{\le N_1}, \dots, x_{i-1} \in \Sigma^{\le N_{i-1}}$,

$$Q_i x_i \in \Sigma^*\,\psi(x_1, \dots, x_{i-1}, x_i) \iff Q_i y_i \in \Sigma^{\le N_i}\,\psi(x_1, \dots, x_{i-1}, y_i).$$

By passing to $\neg\psi$ when $Q_i = \forall$, it suffices to prove the case $Q_i = \exists$. The direction ($\Leftarrow$) is immediate since $\Sigma^{\le N_i} \subseteq \Sigma^*$.

For ($\Rightarrow$), fix $x_1 \in \Sigma^{\le N_1}, \dots, x_{i-1} \in \Sigma^{\le N_{i-1}}$ and any $x_i \in \Sigma^*$. We construct $y_i \in \Sigma^{\le N_i}$ such that $\psi(x_1, \dots, x_{i-1}, x_i) \iff \psi(x_1, \dots, x_{i-1}, y_i)$:
- **If $|x_i| \le N_i$:** Set $y_i := x_i$ (trivial!).
- **If $|x_i| > N_i$:** Since $N_i = N_{i-1} + 4 r_1 M + B_{\mathrm{big}}$ and every $x_w$ ($w < i$) has $|x_w| \le N_{i-1}$, we have $|x_i| - |x_w| > 4 r_1 M > 2 r_i M$, so $d(x_i, x_w) > 2 r_i$ for all $w < i$. Also $|x_i| > H_1 \ge H_i > B_{\mathrm{big}} \ge B(\sigma, M, r_i, k - i)$. Apply Lemma 3(4) (with parameters $R = r_i$, $q = k - i$, and lower bound $L_i := N_{i-1} + 4 r_1 M$) to obtain $y_i \in \Sigma^*$ satisfying:
  1. $L_i \le |y_i| \le L_i + B(\sigma, M, r_i, k - i) \le L_i + B_{\mathrm{big}} = N_i$ (so $y_i \in \Sigma^{\le N_i}$);
  2. $|y_i| \ge L_i > H_i$ and $|y_i| - |x_w| \ge 4 r_1 M > 2 r_i M$ (so $d(y_i, x_w) > 2 r_i$ for all $w < i$);
  3. By Lemma 4, Duplicator wins the $(k - i)$-round EF game between $\mathcal{B}_{r_i}(x_i)$ and $\mathcal{B}_{r_i}(y_i)$.

*(Note that at $i = k$, we have $q = 0$, $r_k = 1$, and $d(x_k, x_w) > 2$, $d(y_k, x_w) > 2$ for all $w < k$, so $x_k$ and $y_k$ are both distinct from and non-adjacent to every $x_w$ ($w < k$), and self-loops $x_k \xrightarrow{r} x_k \iff y_k \xrightarrow{r} y_k$ hold by the $q = 0$ case of Lemma 4, giving $\theta(x_1, \dots, x_{k-1}, x_k) \iff \theta(x_1, \dots, x_{k-1}, y_k)$ immediately.)*

For $i < k$, we show Duplicator wins the remaining $(k - i)$-round EF game on $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R})$ starting from position $(x_1, \dots, x_{i-1}, x_i)$ vs $(y_1, \dots, y_{i-1}, y_i)$ (where $y_w = x_w$ for all $w < i$). Maintain after round $t \in \{i, \dots, k\}$ a partition of $\{1, \dots, t\}$ into *clusters* $K_1, \dots, K_c$, each with a designated *anchor* $a_\ell = \min K_\ell$, satisfying:
- **(C1) Identical vs. pumped clusters:** Every cluster $K_\ell$ is either:
  - *identical*: $x_v = y_v$ for all $v \in K_\ell$ (this holds for all anchors $a_\ell < i$, and for every anchor $a_\ell \ge i$ with $|x_{a_\ell}| \le H_{a_\ell}$), or
  - *pumped*: $a_\ell \ge i$, both $|x_{a_\ell}| > H_{a_\ell}$ and $|y_{a_\ell}| > H_{a_\ell}$, and the already-played pairs $\{(x_v, y_v) \mid v \in K_\ell\}$ form a valid position after $|K_\ell| - 1$ rounds of Duplicator's winning $(k - a_\ell)$-round EF strategy between $\mathcal{B}_{r_{a_\ell}}(x_{a_\ell})$ and $\mathcal{B}_{r_{a_\ell}}(y_{a_\ell})$.
- **(C2) Cluster radius:** For every $v \in K_\ell$ with $v > a_\ell$, $d(x_v, x_{a_\ell}) \le \sum_{j = a_\ell + 1}^{v} 2 r_j < \frac{1}{2} r_{a_\ell}$ and $d(y_v, y_{a_\ell}) \le \sum_{j = a_\ell + 1}^{v} 2 r_j < \frac{1}{2} r_{a_\ell}$. (For anchors $a_\ell < i$ that existed before round $i$, no radius bound is needed among $\{1, \dots, i-1\}$; instead, only elements $v \ge i$ joined to $K_\ell$ satisfy $d(x_v, x_u) \le 2 r_v$ for some earlier $u \in K_\ell$.)
- **(C3) Inter-cluster separation:** For every $a_\ell \ge i$ and every $w < a_\ell$, $d(x_{a_\ell}, x_w) > 2 r_{a_\ell}$ and $d(y_{a_\ell}, y_w) > 2 r_{a_\ell}$.

**Check base round $t = i$:** Clusters are $\{1\}, \dots, \{i-1\}$ (all identical) and $\{i\}$ (pumped, with $a_i = i$, $|x_i| > H_i$, $|y_i| > H_i$, $d(x_i, x_w) > 2 r_i$ and $d(y_i, y_w) > 2 r_i$ for all $w < i$, and $|K_i| - 1 = 0$ rounds played in $\mathcal{B}_{r_i}(x_i)$ vs $\mathcal{B}_{r_i}(y_i)$). All of (C1)–(C3) hold!

**Check inductive step $t - 1 \to t$ ($i < t \le k$):** First verify a consequence of (C2)–(C3): for any two *distinct* clusters $K_\ell, K_{\ell'}$ with $\max(a_\ell, a_{\ell'}) \ge i$, and any $v \in K_\ell$, $u \in K_{\ell'}$ (both $\le t - 1$), let $a := \max(a_\ell, a_{\ell'}) \ge i$ (w.l.o.g. $a = a_\ell > a_{\ell'}$). Let $w \in K_{\ell'}$ be the earliest ancestor of $u$ (tracing parent links $s \mapsto s'$ where $d(x_s, x_{s'}) \le 2 r_s$) with $w < a$ (such $w$ exists since $a_{\ell'} < a$). Then $d(x_w, x_u) \le \sum_{j = a + 1}^{u} 2 r_j < \frac{1}{2} r_a$ (and identically $d(y_w, y_u) < \frac{1}{2} r_a$), while $d(x_a, x_v) < \frac{1}{2} r_a$ (and $d(y_a, y_v) < \frac{1}{2} r_a$), and $d(x_a, x_w) > 2 r_a$ (and $d(y_a, y_w) > 2 r_a$) by (C3). By the triangle inequality,

$$d(x_v, x_u) > 2 r_a - \tfrac{1}{2} r_a - \tfrac{1}{2} r_a = r_a \ge 5 r_t > 2 r_t, \qquad d(y_v, y_u) > r_a \ge 5 r_t > 2 r_t.$$

Now suppose Spoiler plays $x_t \in \Sigma^*$ (the case Spoiler plays $y_t \in \Sigma^*$ is completely symmetric, because (C1)–(C3) are 100% symmetric in $x$ and $y$!).
- **Case 1 (Near some existing $u \in K_\ell$, i.e., $d(x_t, x_u) \le 2 r_t$):** Add $t$ to $K_\ell$ (with parent $u$).
  - If $K_\ell$ is *identical*, set $y_t := x_t$ (preserves (C1), and $d(y_t, y_u) = d(x_t, x_u) \le 2 r_t$ preserves (C2)).
  - If $K_\ell$ is *pumped* (so $a_\ell \ge i$), then $d(x_t, x_{a_\ell}) \le d(x_t, x_u) + d(x_u, x_{a_\ell}) \le \sum_{j = a_\ell + 1}^{t} 2 r_j < \frac{1}{2} r_{a_\ell} < r_{a_\ell}$, so $x_t \in B_{r_{a_\ell}}(x_{a_\ell})$. Reply with $y_t \in B_{r_{a_\ell}}(y_{a_\ell})$ using Duplicator's winning $(k - a_\ell)$-round EF strategy on $\mathcal{B}_{r_{a_\ell}}(x_{a_\ell})$ vs $\mathcal{B}_{r_{a_\ell}}(y_{a_\ell})$ (note $|K_\ell| \le t - a_\ell \le k - a_\ell$, so a move remains!). Because $d_{\le 2 r_{a_\ell}}$ is preserved and $2 r_t \le 2 r_{a_\ell}$, we get $d(y_t, y_u) = d(x_t, x_u) \le 2 r_t$ (and $d(y_t, y_{a_\ell}) \le \sum_{j = a_\ell + 1}^{t} 2 r_j < \frac{1}{2} r_{a_\ell}$), preserving (C1) and (C2).
  - (C3) is unchanged (no new anchor created).
- **Case 2 (Far from all $u < t$, i.e., $d(x_t, x_u) > 2 r_t$ for all $u < t$):** Create a new singleton cluster $K_{c+1} = \{t\}$ with anchor $a_{c+1} = t$.
  - **Subcase 2a ($|x_t| \le H_t$):** Set $y_t := x_t$ (identical cluster, (C1) holds; (C2) vacuous). Check $d(y_t, y_u) > 2 r_t$ for every $u < t$ (let $u \in K_\ell$):
    - If $K_\ell$ is *identical*, $y_u = x_u$, so $d(y_t, y_u) = d(x_t, x_u) > 2 r_t$.
    - If $K_\ell$ is *pumped*, then $i \le a_\ell < t$, $|y_{a_\ell}| > H_{a_\ell}$, and $d(y_u, y_{a_\ell}) < \frac{1}{2} r_{a_\ell}$ by (C2), so $|y_u| > H_{a_\ell} - \frac{1}{2} r_{a_\ell} M$. Since $a_\ell < t$, we have $r_{a_\ell} \ge 5 r_t$, hence

      $$|y_u| - |y_t| > \Big(H_{a_\ell} - \tfrac{1}{2} r_{a_\ell} M\Big) - H_t = \tfrac{7}{2} r_{a_\ell} M - 4 r_t M \ge \tfrac{35}{2} r_t M - 4 r_t M = \tfrac{27}{2} r_t M > 2 r_t M.$$

      Therefore $d(y_t, y_u) > 2 r_t$! Thus (C3) holds!
  - **Subcase 2b ($|x_t| > H_t$):** Since $H_t > B_{\mathrm{big}} \ge B(\sigma, M, r_t, k - t)$, apply Lemma 3(4) (with parameters $R = r_t$, $q = k - t$, and lower bound $L := \max(H_t, \max_{u < t} |y_u|) + 4 r_t M$) to obtain $y_t \in \Sigma^*$ with $|y_t| \ge L > H_t$, $d(y_t, y_u) > 2 r_t$ for all $u < t$ (since $|y_t| - |y_u| \ge 4 r_t M > 2 r_t M$), and $\mathcal{B}_{r_t}(x_t) \equiv_{k-t} \mathcal{B}_{r_t}(y_t)$ by Lemma 4. This forms a new pumped cluster $\{t\}$ satisfying (C1)–(C3)!

**Check atomic preservation at $t = k$:** Take any $1 \le u < v \le k$.
- If $u, v$ lie in the same *identical* cluster, $(x_u, x_v) = (y_u, y_v)$, so all atomic formulas agree.
- If $u, v$ lie in the same *pumped* cluster $K_\ell$, both lie in $\mathcal{B}_{r_{a_\ell}}(x_{a_\ell})$ (resp. $\mathcal{B}_{r_{a_\ell}}(y_{a_\ell})$) and are matched by Duplicator's winning EF strategy, so $x_u = x_v \iff y_u = y_v$ and $x_u \xrightarrow{r} x_v \iff y_u \xrightarrow{r} y_v$ (and $x_v \xrightarrow{r} x_u \iff y_v \xrightarrow{r} y_u$) for all $r \in \mathcal{R}$. (Likewise, for every singleton pumped cluster — including the boundary case $i = k$, $q = 0$ and Subcase 2b at $t = k$ — self-loops $x_u \xrightarrow{r} x_u \iff y_u \xrightarrow{r} y_u$ hold by the $q = 0$ case of Lemma 4.)
- If $u \in K_\ell$ and $v \in K_{\ell'}$ with $\ell \neq \ell'$:
  - If both $a_\ell < i$ and $a_{\ell'} < i$, both clusters are *identical*, so $(x_u, x_v) = (y_u, y_v)$!
  - If $\max(a_\ell, a_{\ell'}) \ge i$, our separation inequality gives $d(x_u, x_v) > r_{\max(a_\ell, a_{\ell'})} \ge 5 > 2$ and $d(y_u, y_v) > 5 > 2$ (and if $v = k$ was a new anchor in Case 2, $d(x_k, x_u) > 2 r_k = 2$ and $d(y_k, y_u) > 2$!). Hence $x_u \neq x_v$, $y_u \neq y_v$, and no $\xrightarrow{r}$ edge holds in either direction between $x_u, x_v$ or between $y_u, y_v$!

Thus $\theta(x_1, \dots, x_k) \iff \theta(y_1, \dots, y_k)$, completing the proof! $\square$

---

## 6. Complexity Bound

Let $n = |\mathcal{R}| + |\varphi|$ (with standard explicit encoding of rules in $\mathcal{R}$, so $\sigma, M, k \le n$). We bound $N_k$:
- $r_1 = 5^{k - 1}$, $Q = k \cdot 5^{k - 1}$,
- $P_{\max} = 4 r_1 M + 2 M \le 6 M \cdot 5^k$,
- $V_Q = 20 r_1^2 M + 20 r_1 M + 20 M \le 60 M \cdot 25^k$,
- $V_0 = 4^Q V_Q$, $W_Q = 10 R V_0$,
- $W_0 = 8^Q W_Q = 10 R \cdot 32^Q V_Q \le 600 R M \cdot 25^k \cdot 32^{k \cdot 5^k} = 2^{2^{O(k)} + O(\log M)}$,
- $T_0 = (Q + 2)(2 W_0 + 1) + 1 = 2^{2^{O(k)} + O(\log M)}$,
- $\hat{\sigma} \le (P_{\max} + 1)(\sigma + 1)^{P_{\max}} = 2^{O(M \cdot 5^k \log(\sigma + 1))}$,
- $\log_2(\hat{\sigma}^{W_0}) = W_0 \log_2 \hat{\sigma} \le 2^{2^{O(k)} + O(\log M) + O(\log\log(\sigma + 2))} \le 2^{2^{O(n)}}$,
- $B_{\mathrm{big}} = (V_0 + P_{\max})(\hat{\sigma}^{W_0} T_0 + 2 W_0 + 2)(\hat{\sigma}^{W_0} + 2 W_0) \le 2^{2^{2^{O(n)}}}$,
- $N_k = B_{\mathrm{big}} + 4 r_1 M + k(4 r_1 M + B_{\mathrm{big}}) \le 2^{2^{2^{O(n)}}}$.

*(Notice: for a fixed system $\mathcal{R}$ with constants $\sigma, M$, the exact same bound gives $N_k \le 2^{2^{2^{O(|\varphi|)}}}$.)*

**Alternating Turing machine decision procedure:**
1. Convert $\varphi$ to prenex normal form $Q_1 x_1 \cdots Q_k x_k\,\theta(x_1, \dots, x_k)$ in polynomial time (preserving $k \le n$).
2. For $i = 1, \dots, k$: if $Q_i = \exists$ (resp. $\forall$), use existential (resp. universal) branching to write a word $x_i \in \Sigma^{\le N_i}$ onto a work tape, taking time $O(N_i \log(\sigma + 1))$ per quantifier and at most $k = O(n)$ alternations in total.
3. Evaluate the quantifier-free matrix $\theta(x_1, \dots, x_k)$: testing $x_u = x_v$ takes time $O(N_k \log(\sigma + 1))$, and testing $x_u \xrightarrow{r} x_v$ for $r = (\ell, r') \in \mathcal{R}$ scans all positions $j \in [0, |x_u| - |\ell|]$ in time $O(N_k^2 \log(\sigma + 1))$ (or $O(N_k M \log(\sigma + 1))$ by tracking a single mismatch index — both are $2^{2^{2^{O(n)}}}$!).

By Theorem 1, this decides $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) \models \varphi$ (and hence $\mathfrak{G}(\mathcal{R}) \models \varphi$) in

$$\mathrm{ATIME}\!\left(2^{2^{2^{O(n)}}},\, O(n)\right) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME},$$

using Chandra–Kozen–Stockmeyer's inclusion $\mathrm{ATIME}(t(n), t(n)) \subseteq \mathrm{DSPACE}(t(n)) \subseteq \mathrm{DTIME}(2^{O(t(n))})$. $\blacksquare$

---

## 7. Computational Verification

A pure exact-integer Python script (`verify.py`, importing only `ast` and `sys`, zero floats/division/exponentiation/modulo/bitwise/shift ops) checks both the original canonical graph slices and the key lemmas of this proof:
- Lemma 1 (patch decomposition): exhaustive walk checks on $R_3 = \{aa \to b,\, b \to aa\}$ and an erasing/inserting system $R_{\varepsilon} = \{0 \to \varepsilon,\, \varepsilon \to 1,\, 01 \to 10\}$, verifying $s \le R$, $\sum |I_j| \le RM$, $\sum |\beta_j| \le RM$, and exact reconstruction.
- Lemma 2 (shift-induced periodicity): exhaustive verification over binary words of length $8$ that equal outcomes from two disjoint edits with shift $0 < |d| \le 2$ force period $|d|$ on the untouched middle segment.
- Claim 3.1 (Fine–Wilf trimmed-interior disjointness): exhaustive verification across binary words of length $11$ ($P_{\max} = 2$).
- Lemma 3 (Step 2 cycle deletion and Case B pumping): exact verification of $\mathrm{occ}(\gamma)$ preservation ($< T_0$ exact, $\ge T_0$ preserved) for all $W \in \{1, \dots, W_0\}$ (including suffix preservation), boundary preservation (marking $\min(W_0 + 1, |\widehat{x}|)$ on the left and $\min(W_0, |\widehat{x}|)$ on the right), and pumping cycle length bounds.
- Obstruction witnesses of Remark 2: (i) explicit verification on $x = \mathdollar 0^N$ ($N = 6, 7$) with $\{0 \to \varepsilon,\, 0 \to c,\, 0 \to d,\, 0 \to e\}$ that the $O(1)$-quantifier formula in $B_3(x)$ recovers the exact strict linear order $k_1 < k_2$ on all pairs $2 \le k_1, k_2 \le N - 2$ with $|k_1 - k_2| \ge 2$ (`8` pairs total across $N = 6, 7$); (ii) explicit verification that $a 0^L b$ is distinguishable from $\{a 0^L c, d 0^L b\}$ in $B_2(x)$ under $\{0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB,\, e0 \to e,\, 0f \to f\}$.
- Lemma 4 (EF equivalence sanity check): exact verification on $x = \mathdollar 0^8$ vs $y = \mathdollar 0^{10}$ for $R = \{0 \to \varepsilon,\, 0 \to 00,\, 0 \to c\}$ on atomic equality, edge, and bounded-distance $d_{\le 2}$ relations (via exact undirected BFS) under the Level-2 gap mapping.
- Theorem 1 arithmetic margins: exact verification of $5^{k-i}$ cluster growth $\sum_{j=a+1}^k 2 r_j < r_a / 2$, inter-cluster gap $> r_a \ge 5 r_t > 2 r_t$, $H_t$ gap $27 r_s M / 2 > 2 r_s M$, packing margin $8 R^2 M + 22 R M + 4 M < V_Q - R M$, and non-periodic anchor margin $W_Q - 4 R M - 2 R \ge (2 R + 1)(V_0 + 4 P_{\max})$ across $1 \le k \le 5$ and $1 \le R, M \le 5$.

Command:

```bash
.venv/bin/python -B -W error -u targets/goller-lohrey-lmcs2014-semithue-fo-elem/verify.py
```

Verbatim stdout (exit code `0`):

```text
R1_HYPERCUBE_OK lengths=1..4 total_verts=30 total_edges=49
R2_COMM_OK lengths=2..5 components=18 max_diam=6
R3_FIB_LEN_CHANGING_OK weights=1..8 fib_sizes=[1, 2, 3, 5, 8, 13, 21, 34] edges=294
LEMMA1_PATCH_OK states_checked=696
LEMMA2_AND_FW_OK l2_hits=80 max_runs_checked=80
LEMMA3_DEBRUIJN_OK orig=27 comp=17 pump=21 pats=24
REMARK2_OBSTRUCTIONS_OK linear_order_pairs=8 pair_sep=True
THEOREM1_MARGINS_OK configs=125
AST_SELF_AUDIT=PASS nodes=5720
ALL_CHECKS_PASSED
```

---

## Scope and Non-Claims

- **Proved result:** The uniform (and every fixed-$\mathcal{R}$) first-order theory of the one-step rewrite graph $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$ — and even the rule-labelled graph $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R})$ — of any finite semi-Thue system $\mathcal{R} \subseteq \Sigma^* \times \Sigma^*$ is **elementary**, lying in $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n)) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME}$.
- **Not claimed:** This proof does **not** close the gap between the known $\mathbf{2EXPSPACE}$-hardness lower bound and our $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n))$ / $\mathbf{3EXPSPACE}$ upper bound (e.g., whether the exact complexity is $\mathrm{ATIME}(2^{2^{\mathrm{poly}(n)}}, O(n))$ or $\mathbf{2EXPSPACE}$-complete). It does **not** apply to trace monoids (which are already known to have non-elementary one-step FO theories by Kuske–Lohrey 2005), nor to semi-Thue graphs expanded with regular unary predicates or transitive closure $\to_{\mathcal{R}}^*$, nor to the other open problems in §7 p. 31 (bisimilarity of ground tree rewrite graphs).
- **Peer-review / formalization status:** This proof is **not externally peer-reviewed** and is **not formalized in Lean 4**.
