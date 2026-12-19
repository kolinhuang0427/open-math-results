# Proof: Double-Exponential Lower Bound for Deterministic 2-Limited Automata to DPDAs (Without Right Endmarker)

**Resolves:** Giovanni Pighizzini and Alberto Pisoni, *"Limited Automata and Context-Free Languages"* (*Fund. Inform.* **136**(1–2):157–176, 2015, `doi:10.3233/fi-2015-1148`) and Giovanni Pighizzini, *"One-Tape Turing Machine Variants and Language Recognition"* (`arXiv:1507.08582v1` / *SIGACT News* **46**(3):43–59, 2015, Section *Descriptional power*, lines 882–897): **confirms the conjectured double-exponential lower bound** matching Theorem `th:costspda`(ii), unconditionally, over the **binary input alphabet** $\Sigma = \{0, 1\}$, and with a **linear** $O(n)$-state deterministic 2-limited automaton (giving $2^{2^{\Omega(N)}}$ in the state count $N$ itself, and a constant tape alphabet of size `8`).

---

## 1. The Witness Language Family $L_n$

Let $n \ge 1$ be an integer. Define the injective 2-bit encoding $\mathrm{enc} : \{0, 1, \#, @\}^* \to \{0, 1\}^*$ as the homomorphism
$$\mathrm{enc}(0) = 00, \qquad \mathrm{enc}(1) = 01, \qquad \mathrm{enc}(\#) = 10, \qquad \mathrm{enc}(@) = 11.$$
Define the unencoded language over $\{0, 1, \#, @\}$:
$$J_n := \big\{\, x_1 \# x_2 \# \cdots \# x_k \, @ \, y_1 \# y_2 \# \cdots \# y_t \;:\; k, t \ge 1,\; x_i, y_j \in \{0, 1\}^n,\; \exists\, i \in \{1, \dots, k\}\; (x_i = y_t) \,\big\},$$
and define the binary witness language
$$L_n := \mathrm{enc}(J_n) \subseteq \{0, 1\}^*.$$

**Theorem 1.** *For every integer $n \ge 1$:*
1. *(Deterministic 2-limited upper bound)* $L_n$ *is accepted by a deterministic 2-limited automaton $M_n$ over $\Sigma = \{0, 1\}$ with $N = 15n + 21 = O(n)$ states (rejecting transitions left undefined; or $15n + 22$ with an explicit sink state $q_{\mathrm{rej}}$) and a constant tape alphabet of size $13$ under the strict disjoint-level partition $\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ of `arxivLimited.tex` L469–499 (size $8$ in the informal non-disjoint convention $\{0, 1, \#, @, \_, X, \triangleright, \triangleleft\}$ of footnote L597–602).*
2. *(DPDA without right endmarker lower bound)* *Every deterministic pushdown automaton $D = (Q, \{0, 1\}, \Gamma, \delta, q_0, Z_0, F)$ accepting $L_n$ without a right endmarker satisfies*
   $$(2n + 2) \cdot |Q| \cdot (|\Gamma| + 1) \ge 2^{2^n} - 1,$$
   *and hence its description size satisfies $|Q| + |\Gamma| + 1 \ge 2\sqrt{(2^{2^n} - 1)/(2n + 2)} = 2^{2^{\Omega(n)}} = 2^{2^{\Omega(N)}}$.*
3. *(DPDA with right endmarker upper bound)* $L_n$ *is accepted by a deterministic pushdown automaton with a right endmarker $\$$ having $O(n \cdot 2^n)$ states and a stack alphabet of size $4$ (total size $O(n \cdot 2^n)$).*

*(Note: For the unencoded 4-symbol language $J_n$, the exact same construction gives a deterministic 2-limited automaton with $O(n)$ states and tape alphabet size $7$, a DPDA with right endmarker of size $O(n \cdot 2^n)$, and $(n + 1) |Q| (|\Gamma| + 1) \ge 2^{2^n} - 1$ for every DPDA without right endmarker.)*

---

## 2. Proof of (1): Linear-State Deterministic 2-Limited Automaton $M_n$

Recall that a **deterministic 2-limited automaton** (`2-LA`, Hibbard 1967; Pighizzini–Pisoni 2015) is a deterministic one-tape Turing machine whose input $w \in \{0, 1\}^L$ is written on cells $1, \dots, L$ flanked by fixed endmarkers $\triangleright$ (cell $0$) and $\triangleleft$ (cell $L + 1$), with the restriction that **each tape cell $j \in \{1, \dots, L\}$ may be rewritten only during the first $2$ visits of the head to cell $j$** (from the 3rd visit onward, the cell is read-only; endmarkers $\triangleright, \triangleleft$ are never rewritten).

We define $M_n$ with tape alphabet $\Gamma_M = \{0, 1, \#, @, \_, X, \triangleright, \triangleleft\}$ (size $8$), starting at cell $1$ in state $\mathrm{p1\_even}(0, 0)$ (if $L = 0$, the head starts on $\triangleleft$ and immediately rejects).

### Phase 1: Left-to-right decoding and format check (visit `1` to every cell)
States:
- $\mathrm{p1\_even}(s, p)$ for $s \in \{0, 1\}$, $p \in \{0, \dots, n\}$ ($2n + 2$ states);
- $\mathrm{p1\_odd}(b_1, s, p)$ for $b_1 \in \{0, 1\}$, $s \in \{0, 1\}$, $p \in \{0, \dots, n\}$ ($4n + 4$ states).

Here $s$ records whether $@$ has been seen yet, and $p$ records how many bits of the current $n$-bit block have been decoded.
- In $\mathrm{p1\_even}(s, p)$:
  - on $b_1 \in \{0, 1\}$: write $\_$, move RIGHT, go to $\mathrm{p1\_odd}(b_1, s, p)$;
  - on $\triangleleft$: if $s = 1$ and $p = n$, leave $\triangleleft$, move LEFT, go to $\mathrm{p2\_skip}(n)$; otherwise move to $q_{\mathrm{rej}}$.
- In $\mathrm{p1\_odd}(b_1, s, p)$:
  - on $\triangleleft$: move to $q_{\mathrm{rej}}$ (odd input length);
  - on $b_2 \in \{0, 1\}$: let $\sigma = \mathrm{enc}^{-1}(b_1 b_2) \in \{0, 1, \#, @\}$.
    - If $\sigma \in \{0, 1\}$: if $p = n$, go to $q_{\mathrm{rej}}$; else write $\sigma$, move RIGHT, go to $\mathrm{p1\_even}(s, p + 1)$.
    - If $\sigma = \#$: if $p \neq n$, go to $q_{\mathrm{rej}}$; else write $\#$, move RIGHT, go to $\mathrm{p1\_even}(s, 0)$.
    - If $\sigma = @$: if $s = 1$ or $p \neq n$, go to $q_{\mathrm{rej}}$; else write $@$, move RIGHT, go to $\mathrm{p1\_even}(1, 0)$.

**Invariant after Phase 1:** $M_n$ enters $\mathrm{p2\_skip}(n)$ iff $w = \mathrm{enc}(x_1 \# \cdots \# x_k @ y_1 \# \cdots \# y_t)$ with $k, t \ge 1$ and all $x_i, y_j \in \{0, 1\}^n$. Writing the decoded sequence as $u_1 u_2 \cdots u_m \in \{0, 1, \#, @\}^m$ (so $L = 2m$), the tape is now
$$\triangleright \; \_ \; u_1 \; \_ \; u_2 \; \_ \; \cdots \; \_ \; u_m \; \triangleleft,$$
every cell $1, \dots, 2m$ has been visited **exactly $1$ time**, and the head steps left from $\triangleleft$ onto cell $2m$ (holding $u_m$, the last bit of $y_t$, on its **2nd** visit). No cell is ever left and re-entered during Phase 1.

### Phase 2: Preserve $y_t$ and erase $y_1 \# \cdots \# y_{t-1} \# @$ (visit `2`, right-to-left)
States: $\mathrm{p2\_skip}(r)$ for $r \in \{0, \dots, n\}$, plus $\mathrm{p2\_erase}$ ($n + 2$ states).
- In $\mathrm{p2\_skip}(r)$ with $r \ge 1$:
  - on $\_$: leave $\_$, move LEFT, stay in $\mathrm{p2\_skip}(r)$;
  - on $b \in \{0, 1\}$: leave $b$ (unchanged!), move LEFT, go to $\mathrm{p2\_skip}(r - 1)$.
- In $\mathrm{p2\_skip}(0)$ (entered on the $\_$ immediately to the left of $y_t[1]$):
  - on $\_$: write $X$, move LEFT, stay in $\mathrm{p2\_skip}(0)$;
  - on $\sigma \in \{0, 1, \#\}$: write $X$, move LEFT, go to $\mathrm{p2\_erase}$;
  - on $@$: write $X$, move LEFT, go to $\mathrm{p3\_read}(1)$.
- In $\mathrm{p2\_erase}$:
  - on $\sigma \in \{0, 1, \#, \_\}$: write $X$, move LEFT, stay in $\mathrm{p2\_erase}$;
  - on $@$: write $X$, move LEFT, go to $\mathrm{p3\_read}(1)$.

**Invariant after Phase 2:** Let $2i_0$ be the cell of the last bit $x_k[n]$ of $x_k$, and let $2j_0$ be the cell of the first bit $y_t[1]$ of $y_t$. Then:
- cells $1, \dots, 2i_0 + 1$ are completely unchanged (each visited exactly $1$ time; note cell $2i_0 + 2$ holds $@$, and both `p2_skip(0)` when $t = 1$ and `p2_erase` when $t \ge 2$ immediately switch to `p3_read(1)` upon rewriting $@$ at cell $2i_0 + 2$ and step left onto cell $2i_0 + 1$ holding $\_$ for its 2nd visit);
- cells $2i_0 + 2, \dots, 2j_0 - 1$ all contain $X$ (each rewritten on visit $2$, never rewritten again);
- cells $2j_0, \dots, 2m$ contain $y_t[1] \, \_ \, y_t[2] \, \_ \, \cdots \, \_ \, y_t[n]$ (visited $2$ times total, never rewritten again — read-only from now on!).

### Phase 3: Compare each $x_i$ ($i = k, k-1, \dots, 1$) against $y_t$ using stride $n + 1$
States:
- $\mathrm{p3\_read}(\mu)$ for $\mu \in \{0, 1\}$ ($2$ states);
- $\mathrm{p3\_seek}(a, c, \pi, \mu)$ for $a \in \{0, 1\}$, $c \in \{0, \dots, n\}$, $\pi \in \{0, 1\}$, $\mu \in \{0, 1\}$ ($8n + 8$ states);
- $\mathrm{p3\_back\_yt}(\mu)$ for $\mu \in \{0, 1\}$ ($2$ states);
- $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ ($2$ states).

Here $\mu \in \{0, 1\}$ tracks whether the suffix of the current block $x_i$ inspected so far matches the corresponding suffix of $y_t$.
- In $\mathrm{p3\_read}(\mu)$:
  - on $\_$ or $X$: leave unchanged, move LEFT, stay in $\mathrm{p3\_read}(\mu)$;
  - on $a \in \{0, 1\}$: **write $X$** (visit `2`!), move RIGHT, go to $\mathrm{p3\_seek}(a, 0, 1, \mu)$;
  - on $\#$: if $\mu = 1$, go to $q_{\mathrm{acc}}$; else **write $X$** (visit `2`!), move LEFT, go to $\mathrm{p3\_read}(1)$;
  - on $\triangleright$: if $\mu = 1$, go to $q_{\mathrm{acc}}$; else go to $q_{\mathrm{rej}}$.
- In $\mathrm{p3\_seek}(a, c, \pi, \mu)$:
  - If $\pi = 1$ (currently at an odd cell $2q - 1$): leave the tape symbol unchanged, move RIGHT, go to $\mathrm{p3\_seek}(a, (c + 1) \bmod (n + 1), 0, \mu)$.
  - If $\pi = 0$ (currently at an even cell $2q$):
    - if $c = 0$ and the symbol is $b \in \{0, 1\}$: let $\mu' := \mu$ if $b = a$ else $0$; leave $b$ unchanged, move LEFT, go to $\mathrm{p3\_back\_yt}(\mu')$;
    - otherwise: leave the tape symbol unchanged, move RIGHT, go to $\mathrm{p3\_seek}(a, c, 1, \mu)$.
- In $\mathrm{p3\_back\_yt}(\mu)$:
  - on $\_, 0, 1$: leave unchanged, move LEFT, stay in $\mathrm{p3\_back\_yt}(\mu)$;
  - on $X$: leave unchanged, move LEFT, go to $\mathrm{p3\_read}(\mu)$.

**Check correctness of Phase 3!**
1. **Stride alignment:** Suppose `p3_read` reads bit $x_i[r]$ ($1 \le r \le n$) at even cell $2p$. In the decoded string $u_1 \cdots u_m$, each block $x_j$ followed by its separator ($\#$ or $@$) has length $n + 1$, and each block $y_\ell$ followed by its separator ($\#$ for $\ell < t$) has length $n + 1$. Thus the decoded index of $y_t[r]$ minus the decoded index of $x_i[r]$ equals
   $$(k - i + t)(n + 1) > 0.$$
   So in the tape, the even cells strictly between $x_i[r]$ and $y_t[r]$ (inclusive of $y_t[r]$) are $2(p + 1), 2(p + 2), \dots, 2(p + (k - i + t)(n + 1))$.
   - All even cells strictly to the left of $y_t[1]$ (and to the right of $x_i[r]$) have been overwritten with $X$.
   - All even cells inside $y_t$ strictly to the left of $y_t[r]$ have decoded index difference in
     $$\big((k - i + t)(n + 1) - r,\; (k - i + t)(n + 1)\big)$$
     and since $1 \le r \le n < n + 1$, **none** of these differences is divisible by $n + 1$!
   - The cell of $y_t[r]$ has difference $(k - i + t)(n + 1) \equiv 0 \pmod{n + 1}$ and holds $y_t[r] \in \{0, 1\}$.
   - Thus `p3_seek` stops at **exactly** the cell of $y_t[r]$, compares $y_t[r]$ with $a = x_i[r]$, and updates $\mu$ to $\mu \wedge [x_i[r] = y_t[r]]$.
2. **Exact return:** Moving left from $y_t[r]$ in `p3_back_yt`, every cell strictly between cell $2j_0 - 1$ (holding $X$, written in Phase 2 when erasing the $\_$ immediately before $y_t[1]$!) and $y_t[r]$ holds a symbol in $\{0, 1, \_\}$. Thus `p3_back_yt` hits $X$ for the first time at cell $2j_0 - 1$, switches to `p3_read(μ')`, and skips left over all $X$'s and $\_$'s. Since every even cell strictly between $x_i[r]$ and $y_t[1]$ holds $X$ (including $x_i[r]$ itself, just overwritten with $X$!), the first non-$X$, non-$\_$ cell encountered moving left is **exactly** cell $2(p - 1)$:
   - $x_i[r - 1]$ if $r \ge 2$,
   - the separator $\#$ before $x_i$ if $r = 1$ and $i \ge 2$,
   - the left endmarker $\triangleright$ if $r = 1$ and $i = 1$.
3. **Accept/reject decision:** By downward induction on $i = k, k-1, \dots, 1$, when `p3_read` hits the separator before $x_i$, we have $\mu = 1$ iff $x_i = y_t$. Hence $M_n$ accepts iff $\exists\, i \in \{1, \dots, k\}$ with $x_i = y_t$, i.e., iff $w \in L_n$!
4. **2-limited invariant:** Every cell of $y_t$ is written only on visit `1` (Phase 1) and frozen on visit `2` (Phase 2), never rewritten afterward. Cells $2i_0 + 2, \dots, 2j_0 - 1$ are written on visit `1` (Phase 1), rewritten to $X$ on visit `2` (Phase 2), and never rewritten afterward. Cells $1, \dots, 2i_0 + 1$ are written on visit `1` (Phase 1), visited for the 2nd time in Phase 3 by `p3_read` (which rewrites even cells to $X$ and promotes odd cells $\_1 \mapsto \_2$), and never rewritten on visits $\ge 3$ (which only read $X$ and $\_2$).
5. **No stationary moves & strict `arxivLimited.tex` L465–499 compliance:** Under the formal disjoint-level alphabet $\Gamma_M = \Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ of `arxivLimited.tex` L469–499 (with $\Gamma_0 = \Sigma = \{0, 1\}$, $\Gamma_1 := \{0_1, 1_1, \#_1, @_1, \_1\}$, $\Gamma_2 := \{0_2, 1_2, \_2, X, \triangleright, \triangleleft\}$, constant total size **`13`**), the exact $d = 2$ transition rules require every move $(q, \sigma) \mapsto (q', \gamma, m)$ with $\sigma \in \Gamma_k$, $\gamma \in \Gamma_h$, and $m \in \{-1, +1\}$ to satisfy: $(k=0, m=+1) \implies h=1$; $(k=0, m=-1) \implies h=2$; $(k=1, m=\pm 1) \implies h=2$; and $k=2 \implies (h=2 \text{ and } \gamma = \sigma)$, with $\triangleright$ never violated and $\triangleleft$ violated only to accept. $M_n$ satisfies these rules verbatim:
   - Leave all rejecting transitions **undefined** (removing $q_{\mathrm{rej}}$; zero stationary moves, never violating $\triangleright$, and never moving left on $\Gamma_0$).
   - Phase 1 maps $\Gamma_0 \to \Gamma_1$ moving right ($k=0, m=+1 \implies h=1$); on $\triangleleft$ with $(s, p) = (1, n)$, leave $\triangleleft$ and move left into `p2_skip(n)`.
   - Phase 2: `p2_skip(r)` ($r \ge 1$) maps $0_1, 1_1, \_1 \mapsto 0_2, 1_2, \_2$ moving left ($k=1, m=-1 \implies h=2$); `p2_skip(0)` and `p2_erase` map all $\Gamma_1$ symbols to $X \in \Gamma_2$ moving left.
   - Phase 3: `p3_read(μ)` promotes $\_1 \mapsto \_2$ moving left (and leaves $\_2, X \in \Gamma_2$ unchanged moving left), maps $0_1, 1_1 \mapsto X$ moving right, maps $\#_1 \mapsto X$ moving left (when $\mu = 0$) or **right** into $q_{\mathrm{acc}}$ (when $\mu = 1$), and on $\triangleright$ leaves $\triangleright$ unchanged moving **right** into $q_{\mathrm{acc}}$ (when $\mu = 1$). At the moment `p3_read(1)` enters $q_{\mathrm{acc}}$ (from either $\#_1$ or $\triangleright$), every cell strictly to the right of the head already lies in $\Gamma_2$, so $q_{\mathrm{acc}}$ simply sweeps right leaving every $\Gamma_2$ symbol unchanged and steps right off $\triangleleft$ to accept!
   - *(In `verify.py`, we verify this exact `13`-symbol, `(15n + 21)`-state strict machine directly alongside the informal `8`-symbol version.)*
6. **Total state count:**
   $$(2n + 2) + (4n + 4) + (n + 2) + 2 + (8n + 8) + 2 + 1 = 15n + 21 = O(n)$$
   (without $q_{\mathrm{rej}}$; $15n + 22$ if an unreachable sink state $q_{\mathrm{rej}}$ is included).

---

## 3. Proof of (2): Double-Exponential Lower Bound for DPDAs Without Right Endmarker

Let $D = (Q, \{0, 1\}, \Gamma, \delta, q_0, Z_0, F)$ be **any** deterministic pushdown automaton (without a right endmarker, accepting by final state) such that $L(D) = L_n$. Here $|Q| \ge 1$ and $\delta$ is deterministic: for every $(q, \gamma) \in Q \times \Gamma$, if $\delta(q, \varepsilon, \gamma)$ is defined then $\delta(q, b, \gamma)$ is undefined for all $b \in \{0, 1\}$, and each defined transition maps to a single pair $(q', \alpha) \in Q \times \Gamma^*$ (arbitrary push length $|\alpha|$ is allowed!).

For each **nonempty** subset $S \subseteq \{0, 1\}^n$ (there are $2^{2^n} - 1$ such subsets), list its elements in lexicographic order as $x_1 < x_2 < \dots < x_{|S|}$, and define the canonical prefix
$$u_S := \mathrm{enc}(x_1 \, \# \, x_2 \, \# \cdots \# \, x_{|S|} \, @) \in \{0, 1\}^*.$$

Define the set $\mathcal{W}_n \subseteq \{0, 1\}^*$ to be the set of **all prefixes** of strings in
$$\mathcal{Q}_n := \big\{\, \mathrm{enc}(y_1 \, \# \, y_2 \, \# \cdots \# \, y_t) : t \ge 1,\; y_1, \dots, y_t \in \{0, 1\}^n \,\big\} = \big(\{00, 01\}^n \{10\}\big)^* \{00, 01\}^n.$$
Note that for every $w \in \mathcal{Q}_n$ and every nonempty $S \subseteq \{0, 1\}^n$, letting $y_{\mathrm{last}}(w)$ denote the final block of $w$:
$$u_S w \in L_n \iff y_{\mathrm{last}}(w) \in S.$$

### Minimum-stack-height fingerprint
For each nonempty $S \subseteq \{0, 1\}^n$, let $\mathcal{R}_S \subseteq Q \times \Gamma^*$ denote the set of **all** configurations $(q, \sigma)$ reachable by $D$ from its initial configuration $(q_0, Z_0)$ upon consuming $u_S w$ for some $w \in \mathcal{W}_n$ (including all intermediate and trailing $\varepsilon$-transitions).

- Note that $\mathcal{R}_S \neq \emptyset$: since $S \neq \emptyset$, picking any $x \in S$ gives $u_S \, \mathrm{enc}(x) \in L_n$, so $D$ must consume all of $u_S$ (and reach at least one configuration in $\mathcal{R}_S$, with $\varepsilon \in \mathcal{W}_n$). Even if $D$ rejects some string $u_S w$ ($w \in \mathcal{W}_n$) by halting early or entering an $\varepsilon$-loop before consuming all of $w$, we include in $\mathcal{R}_S$ every configuration visited after consuming all of $u_S$ along the prefix of $w$ actually read (and any subsequent $\varepsilon$-transitions), recording $w_S \in \mathcal{W}_n$ as the exact prefix of $w$ consumed upon reaching $(q_S, \sigma_S)$. (Indeed, for the two colliding subsets $S_1 \neq S_2$ and $y \in S_1 \setminus S_2$ below, $u_{S_1} w_{S_1} c(\ell^*) \mathrm{enc}(y) \in L_n$, so $D$ cannot halt early from $(q^*, \gamma^*)$ on $c(\ell^*) \mathrm{enc}(y)$!)

Since $\{|\sigma| : (q, \sigma) \in \mathcal{R}_S\}$ is a nonempty subset of $\mathbb{N} = \{0, 1, 2, \dots\}$, it has a minimum element
$$h_S := \min\{|\sigma| : (q, \sigma) \in \mathcal{R}_S\} \in \mathbb{N}.$$
Fix a witness string $w_S \in \mathcal{W}_n$ and a configuration $(q_S, \sigma_S) \in \mathcal{R}_S$ reached by $D$ after consuming exactly $u_S w_S$ (plus possibly some number of trailing $\varepsilon$-transitions) such that $|\sigma_S| = h_S$.

Define the **fingerprint** $\Phi(S) := (q_S, \gamma_S, \ell_S) \in Q \times (\Gamma \cup \{\bot\}) \times \{0, 1, \dots, 2n + 1\}$ as follows:
- $\gamma_S := \bot$ if $h_S = 0$, and otherwise $\gamma_S \in \Gamma$ is the **top symbol** of $\sigma_S$ (so $\sigma_S = \beta_S \gamma_S$ with $|\beta_S| = h_S - 1$);
- $\ell_S \in \{0, 1, \dots, 2n + 1\}$ is the unique residue class determining how to complete $w_S$ to a full block followed by $\mathrm{enc}(\#) = 10$: write $w_S = p \, r$ where $p \in (\{00, 01\}^n \{10\})^*$ is maximal and $r$ is a proper prefix of $\{00, 01\}^n \{10\}$:
  - if $|r| \in \{0, 1, \dots, 2n\}$: set $\ell_S := |r|$;
  - if $|r| = 2n + 1$ (so $r \in \{00, 01\}^n \{1\}$): set $\ell_S := 2n + 1$.

For each $\ell \in \{0, 1, \dots, 2n + 1\}$, define the fixed completion string $c(\ell) \in \{0, 1\}^+$:
- if $\ell \in \{0, \dots, 2n\}$ and $\ell$ is even: $c(\ell) := (00)^{(2n - \ell)/2} \, 10$;
- if $\ell \in \{0, \dots, 2n\}$ and $\ell$ is odd: $c(\ell) := 0 \, (00)^{(2n - \ell - 1)/2} \, 10$ (note that the last bit of $r$ is the first bit of an element of $\{00, 01\}$, hence `0`, so appending `0` completes the pair `00 = enc(0)`!);
- if $\ell = 2n + 1$: $c(\ell) := 0$ (completes the trailing `1` to `10 = enc(#)`!).

Verify: for every $w_S \in \mathcal{W}_n$ with completion type $\ell_S$ and every $y \in \{0, 1\}^n$:
1. $w_S \, c(\ell_S) \, \mathrm{enc}(y) \in \mathcal{Q}_n$, with final block $y_{\mathrm{last}}(w_S \, c(\ell_S) \, \mathrm{enc}(y)) = y$;
2. every prefix of $w_S \, c(\ell_S) \, \mathrm{enc}(y)$ belongs to $\mathcal{W}_n$.

### Key Non-Interference Property
Let $y \in \{0, 1\}^n$ be arbitrary, and set $v := c(\ell_S) \, \mathrm{enc}(y)$ (note $|v| \ge 2n + 1 \ge 3$). Consider the unique deterministic computation of $D$ on $u_S w_S v$. Because $D$ is deterministic, this computation passes through $(q_S, \sigma_S)$ right after consuming $u_S w_S$ (and the same trailing $\varepsilon$-transitions used to reach $(q_S, \sigma_S)$), and then continues from $(q_S, \sigma_S)$ reading $v$.

Every configuration $(q', \sigma')$ visited during this continuation (including all $\varepsilon$-transitions before, during, and after consuming $v$) belongs to $\mathcal{R}_S$, so $|\sigma'| \ge h_S$.
- If $h_S = 0$ ($\gamma_S = \bot$), then $D$ has no top stack symbol at $(q_S, \varepsilon)$ and cannot perform any further transition, so the continuation is completely determined by $(q_S, \bot, v)$ (namely, it halts without consuming $v$ and rejects!).
- If $h_S \ge 1$, write $\sigma_S = \beta_S \gamma_S$ with $|\beta_S| = h_S - 1$. By induction on the step number $t \ge 0$ of the continuation from $(q_S, \sigma_S)$ on $v$, the configuration at step $t$ has the exact form $(q_t, \beta_S \tau_t)$ with $|\tau_t| \ge 1$, where the pair $(q_t, \tau_t)$ and the remaining unread suffix of $v$ depend **only** on $(q_S, \gamma_S)$ and $v$ — never on $\beta_S$!
  - *Base ($t = 0$):* $(q_0, \tau_0) = (q_S, \gamma_S)$, $|\tau_0| = 1$.
  - *Step ($t \to t + 1$):* Since $|\tau_t| \ge 1$, the top symbol of $\beta_S \tau_t$ is the top symbol $Z$ of $\tau_t$. Thus any applicable transition $\delta(q_t, a, Z) = (q', \alpha)$ ($a \in \{0, 1, \varepsilon\}$) depends only on $(q_t, Z)$ and the next unread symbol of $v$, producing $\beta_S \tau_{t+1}$ where $\tau_{t+1}$ is obtained from $\tau_t$ by replacing its top symbol $Z$ with $\alpha$. Since the resulting configuration lies in $\mathcal{R}_S$, we have $|\beta_S| + |\tau_{t+1}| \ge h_S = |\beta_S| + 1$, so $|\tau_{t+1}| \ge 1$! (In particular, $\alpha$ cannot be empty when $|\tau_t| = 1$.)

Consequently, whether $D$ accepts $u_S w_S c(\ell_S) \mathrm{enc}(y)$ (i.e., consumes all of $v$ and visits a state in $F$ after consuming the last bit of $v$) is **uniquely determined** by the tuple $\big(q_S, \gamma_S, \ell_S, y\big)$!

### Pigeonhole Bound
Suppose for contradiction that $(2n + 2) \cdot |Q| \cdot (|\Gamma| + 1) < 2^{2^n} - 1$. Since there are $2^{2^n} - 1$ nonempty subsets $S \subseteq \{0, 1\}^n$ and only $(2n + 2) \cdot |Q| \cdot (|\Gamma| + 1)$ possible fingerprints in $Q \times (\Gamma \cup \{\bot\}) \times \{0, 1, \dots, 2n + 1\}$, by the pigeonhole principle there exist two **distinct** nonempty subsets $S_1 \neq S_2$ of $\{0, 1\}^n$ with $\Phi(S_1) = \Phi(S_2) = (q^*, \gamma^*, \ell^*)$.

Pick any $y \in S_1 \triangle S_2$ (without loss of generality, $y \in S_1 \setminus S_2$). Then:
- $u_{S_1} w_{S_1} c(\ell^*) \mathrm{enc}(y) \in L_n$, so $D$ accepts it;
- $u_{S_2} w_{S_2} c(\ell^*) \mathrm{enc}(y) \notin L_n$, so $D$ rejects it.

Yet both inputs induce the exact same tuple $(q^*, \gamma^*, \ell^*, y)$ at the continuation start, so by the non-interference property $D$ accepts the first iff it accepts the second — a contradiction!

Therefore
$$(2n + 2) \cdot |Q| \cdot (|\Gamma| + 1) \ge 2^{2^n} - 1.$$
By AM–GM, $(|Q| + |\Gamma| + 1)^2 \ge 4 |Q| (|\Gamma| + 1) \ge \frac{4(2^{2^n} - 1)}{2n + 2}$, so
$$|Q| + |\Gamma| + 1 \ge 2 \sqrt{\frac{2^{2^n} - 1}{2n + 2}} = 2^{\,2^{n-1} - \frac{1}{2}\log_2(2n+2) + 1 - o(1)} = 2^{2^{\Omega(n)}}.$$
Since $M_n$ has $N = 15n + 21$ states (so $n = \Omega(N)$) and constant tape alphabet of size $13$ (strict disjoint-level model), converting an $N$-state deterministic 2-limited automaton over $\{0, 1\}$ to an equivalent DPDA without right endmarker requires size $\ge |Q| + |\Gamma| = 2^{2^{\Omega(N)}}$, matching Theorem `th:costspda`(ii) and proving Pighizzini–Pisoni's conjecture! $\square$

---

## 4. Proof of (3): Single-Exponential DPDA With Right Endmarker $\$$

Given input $w \$$ over $\{0, 1\} \cup \{\$\}$, a DPDA $D_n^{\$}$ with stack alphabet $\{Z_0, 0, 1, \#\}$ (size $4$) operates as follows:
1. **Before $@$:** Run the exact Phase 1 format checker of $M_n$ on decoded 2-bit pairs ($O(n)$ states), pushing each decoded symbol $\sigma \in \{0, 1, \#\}$ onto the stack. Upon decoding $@$ (with $s = 0, p = n$), do not push $@$ and switch to the "after $@$" phase with empty buffer `buf = ε`.
2. **After $@$:** Continue checking the format `({0,1}^n #)* {0,1}^n` while maintaining the current decoded block `buf ∈ {0, 1}^{\le n}` and the 2-bit pair-decoding state (even vs. pending first bit $b_1 \in \{0, 1\}$) in the finite control (appending decoded bits, resetting `buf = ε` on `#`). This requires $3 \sum_{r=0}^n 2^r = 3(2^{n+1} - 1) = O(2^n)$ states.
3. **On reading $\$$:** Verify even length and `|buf| = n` (so `buf = y_t ∈ {0, 1}^n`). Then enter an $\varepsilon$-pop loop storing `(y_t, r ∈ {-1, 0, ..., n-1}, μ ∈ {0, 1})` (initialized to `(y_t, n-1, 1)`, using $O(n \cdot 2^n)$ states): pop each symbol off the stack; on a bit in $\{0, 1\}$ (where $r \in \{0, \dots, n-1\}$), compare it against `y_t[r + 1]`, update $\mu$ accordingly, and decrement $r$ (reaching $r = -1$ right after popping $x_i[1]$); on `#` (where $r = -1$), if $\mu = 1$ accept, else reset `r := n - 1, μ := 1`; on $Z_0$ (where $r = -1$), accept iff $\mu = 1$.

Total states: $O(n \cdot 2^n)$; stack alphabet size: $4$; total transitions: $O(n \cdot 2^n)$ (single-exponential!). $\square$

---

## 5. Scope Notes
- **Resolves:** The exact double-exponential lower-bound conjecture of Pighizzini–Pisoni (`Fund. Inform.` 136:157–176, 2015) / Pighizzini (`arXiv:1507.08582v1` / *SIGACT News* 2015, lines 896–897; reiterated in *DCFS 2019*) for simulating deterministic 2-limited automata by deterministic pushdown automata without right endmarker — in fact over the binary input alphabet $\{0, 1\}$, with constant tape alphabet size `8`, and with linear state count $N = O(n)$ giving a $2^{2^{\Omega(N)}}$ lower bound on $|Q| + |\Gamma|$ (hence on DPDA description size).
- **Tightness remark:** For any fixed $n$, storing $S \subseteq \{0, 1\}^n$ in a single stack symbol while buffering the current $n$-bit block (plus 2-bit pair decoding) gives a DPDA without right endmarker with $|Q| = O(2^n)$ and $|\Gamma| = 2^{2^n}$. Storing $S$ in the finite control ($|\Gamma| = 1$) while buffering the current block gives $|Q| = O(2^n \cdot 2^{2^n}) = 2^{2^n + O(n)}$ (matching the Myhill–Nerode lower bound $\Omega(2^n \cdot 2^{2^n})$ for DFAs), and splitting $S = A \sqcup B$ across $\Gamma$ and $Q$ with $|A| = 2^{n-1} + \lfloor n/2 \rfloor$, $|B| = 2^{n-1} - \lfloor n/2 \rfloor$ gives $|Q| + |\Gamma| = O(2^{n/2} \cdot 2^{2^{n-1}}) = 2^{2^{n-1} + O(n)}$, matching the $\sqrt{2^{2^n}} = 2^{2^{n-1}}$ double-exponential scale up to a single-exponential $2^{O(n)}$ factor.
- **Does NOT claim:** Any lower bound for deterministic 2-limited automata to DPDAs *with* right endmarker beyond the already-known single-exponential $2^{\Omega(n)}$ bound from `PP15`.
