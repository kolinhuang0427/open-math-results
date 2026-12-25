# Counterexample: Bojańczyk (2009) Candidate Identity $v(h+h) + vh = vh + vh$ for $\mathrm{FO}^2(<)$ on Unordered Trees

**Source:** Mikołaj Bojańczyk, *Two-Way Unary Temporal Logic over Trees*, *Logical Methods in Computer Science* **5**(3:5):1–29, 2009 (`arXiv:0904.4119`, `doi:10.2168/lmcs-5(3:5)2009`), Section 11, Closing remarks (p. 28 in the VoR PDF), bullet 1:

> "What are the identities for two-variable first-order logic with the descendant relation? The question boils down to: what identity should replace idempotency $h+h=h$? Here is one candidate: $v(h+h) + vh = vh + vh$."

In **Theorem 6.2** (pp. 11–12), Bojańczyk characterizes $\mathsf{EF} + \mathsf{F}^{-1}$ (bisimulation-invariant $\mathrm{FO}^2(<)$) on finite unranked unordered forests and trees by:
- **(6.1):** $h + h = h$ and $g + h = h + g$,
- **(6.2):** $(vw)^\omega = (vw)^\omega w (vw)^\omega$,
- **(6.3):** $(u_1 w_1)^\omega (u_2 w_2)^\omega = (u_1 w_1)^\omega u_1 w_2 (u_2 w_2)^\omega$ whenever $u_1 \dashv u_2$ and $w_1 \dashv w_2$,

where $\dashv$ (Section 6, Lemma 6.1, p. 11) holds iff $u = v_0 v_1 \cdots v_n$ and $w = v_0(h_1 + v_1)\cdots(h_n + v_n)$ for some $v_0, \ldots, v_n \in V$ and $h_1, \ldots, h_n \in H$ (allowing any $h_i$ to be omitted, i.e., a factor $(v_i, v_i)$), and $\omega$ means "for all sufficiently large $n$". Forest algebras are defined in Section 4 (pp. 6–9), two-sorted alphabets $(A, B)$ in Section 3.1 (p. 4), and empty forests in Section 9 (pp. 26–27).

## Statement Refuted

Replacing idempotency $h + h = h$ by the candidate identity
$$v(h + h) + vh = vh + vh \qquad (\forall v \in V,\; \forall h \in H)$$
yields the candidate system $\mathcal{C}$ consisting of:
1. $g + h = h + g$,
2. $v(h + h) + vh = vh + vh$,
3. $(vw)^\omega = (vw)^\omega w (vw)^\omega$,
4. $(u_1 w_1)^\omega (u_2 w_2)^\omega = (u_1 w_1)^\omega u_1 w_2 (u_2 w_2)^\omega$ for $u_1 \dashv u_2$, $w_1 \dashv w_2$.

**Theorem (Refutation).** The system $\mathcal{C}$ does **not** characterize $\mathrm{FO}^2(<)$ on finite unranked unordered forests or trees: there exists a regular forest language $L$ over $\Sigma = \{a, b, c\}$ (equivalently over the strictly two-sorted alphabet $(A, B) = (\{a, c\}, \{b\})$) and a regular tree language $L_{\mathrm{tree}} = \{ r(F) : F \in L \}$ over $\Sigma_{\mathrm{tree}} = \{a, b, c, r\}$ (equivalently $(A, B) = (\{a, c\}, \{b, r\})$) whose syntactic forest algebra satisfies all four identities in $\mathcal{C}$ (under the one-sorted nonempty-forest, one-sorted empty-forest, and two-sorted nonempty-forest definitions of forest algebra, and in fact satisfies (6.3) unconditionally for all $u_1, u_2, w_1, w_2 \in V$, hence also over $\mathrm{tc}(\dashv)$), yet neither $L$ nor $L_{\mathrm{tree}}$ is definable in $\mathrm{FO}^2(<)$ (indeed, not even in $\mathrm{FO}^2(<, \mathrm{child})$).

## Explicit Language and Witness Pair

Define the regular forest language over $\Sigma = \{a, b, c\}$:
$$L \;=\; \bigl\{\, b(a^i + c^j) + b(a^k + c^\ell) \;:\; i = 1,\; j \ge 2,\; k \ge 2,\; \ell = 1 \,\bigr\},$$
where $a, c$ are leaves and $+$ is unordered (commutative) forest concatenation. Thus a forest $F \in L$ consists of exactly two trees rooted at $b$: one whose children are exactly one $a$-leaf and at least two $c$-leaves, and one whose children are at least two $a$-leaves and exactly one $c$-leaf. For trees, set $L_{\mathrm{tree}} = \{ r(F) : F \in L \}$ over $\{a, b, c, r\}$.

Consider the two forests (and their $r$-rooted tree versions):
$$F_1 \;=\; b(a + c + c) + b(a + a + c) \;\in\; L, \qquad F_2 \;=\; b(a + c) + b(a + c) \;\notin\; L.$$

## Proof Part 1: $F_1 \equiv_{\mathrm{FO}^2(<)} F_2$ (and $r(F_1) \equiv_{\mathrm{FO}^2(<)} r(F_2)$)

Define the relation $R$ on pairs of pebbles $((x_1, y_1), (x_2, y_2)) \in V(F_1)^2 \times V(F_2)^2$ by requiring exact match of the atomic type:
$$\operatorname{label}(x_1) = \operatorname{label}(x_2), \qquad \operatorname{label}(y_1) = \operatorname{label}(y_2), \qquad \operatorname{rel}_{F_1}(x_1, y_1) = \operatorname{rel}_{F_2}(x_2, y_2),$$
where $\operatorname{rel}(u, v) \in \{=, \mathrm{child}, \mathrm{proper\text{-}desc}, \mathrm{parent}, \mathrm{proper\text{-}anc}, \bot\}$ (strictly finer than the $\mathrm{FO}^2(<)$ atomic type $\{=, <, >, \bot\}$).

Every label $x \in \{a, b, c\}$ occurs in both $F_1$ and $F_2$, so every singleton $(x_1, x_1)$ matches some $(x_2, x_2)$ and vice versa. Moreover, $R$ satisfies the full back-and-forth closure for two-pebble moves (for fixed $y_1, y_2$ of matching label, the set of pairs $(\operatorname{label}(nx), \operatorname{rel}(nx, y))$ achievable in $F_1$ equals the set achievable in $F_2$):
- If $y$ has label $b$: the achievable pairs are $(b, =)$, $(b, \bot)$, $(a, \mathrm{child})$, $(a, \bot)$, $(c, \mathrm{child})$, $(c, \bot)$ in **both** $F_1$ and $F_2$.
- If $y$ has label $a$: the achievable pairs are $(a, =)$, $(a, \bot)$, $(b, \mathrm{parent})$, $(b, \bot)$, $(c, \bot)$ in **both** $F_1$ and $F_2$ (every $a$-node in $F_1$ has at least two other $a$-nodes incomparable with it, one $b$-parent, one incomparable $b$, and at least three incomparable $c$-nodes; in $F_2$ it has one incomparable $a$, one $b$-parent, one incomparable $b$, and two incomparable $c$-nodes).
- If $y$ has label $c$: symmetric to $a$.
- With root $r$ added ($r(F_1)$ vs $r(F_2)$): $r$ is the unique root with pairs $(r, =), (b, \mathrm{child}), (a, \mathrm{proper\text{-}desc}), (c, \mathrm{proper\text{-}desc})$, and every $a, b, c$ node additionally sees $(r, \mathrm{parent})$ or $(r, \mathrm{proper\text{-}anc})$ in **both** trees.

By induction on quantifier depth $k \ge 0$, Duplicator wins the $k$-round 2-variable Ehrenfeucht–Fraïssé game on $(F_1, F_2)$ (and on $(r(F_1), r(F_2))$), so $F_1$ and $F_2$ satisfy the exact same $\mathrm{FO}^2(<)$ (and even $\mathrm{FO}^2(<, \mathrm{child})$) sentences. Since $F_1 \in L$ and $F_2 \notin L$ (and $r(F_1) \in L_{\mathrm{tree}}$, $r(F_2) \notin L_{\mathrm{tree}}$), neither language is definable in $\mathrm{FO}^2(<)$.

## Proof Part 2: The Syntactic Forest Algebra Satisfies All Four Identities of $\mathcal{C}$

Let $H_0$ track each forest as one of:
- `('L', i, j)` with $i, j \in \{0, 1, 2\}$: pure $\{a, c\}$-leaf forest with counts capped at $2$ (omitting `(0, 0)` for the nonempty-forest algebra);
- `('B', i, j)` with $i, j \in \{0, 1, 2\}$: single tree $b(a^i + c^j)$ with counts capped at $2$;
- `'WIN'`: a forest in $L$ (sum of one `('B', 1, 2)` and one `('B', 2, 1)`);
- `'TWIN'` (tree version only): $r(F)$ with $F \in L$;
- `'BOT'`: absorbing garbage (all other forests).

The exact Myhill–Nerode syntactic forest algebra $(H, V)$ of $L$ (resp. $L_{\mathrm{tree}}$) is obtained by quotienting $H_0$ by context equivalence $\forall v \in V_0.\; (v(h_1) \in L \iff v(h_2) \in L)$ and taking the induced faithful action monoid $V \subseteq H^H$ (satisfying the forest-algebra axioms of Section 4, pp. 6–9, and Section 9, pp. 26–27 when the empty forest $0$ is included).

We prove directly that $(H, V)$ satisfies all forest-algebra axioms and all four identities of $\mathcal{C}$ across every setting (one-sorted or two-sorted $(A, B) = (\{a, c\}, \{b\})$ / $(\{a, c\}, \{b, r\})$, with or without empty forest $0$, forest $L$ or tree $L_{\mathrm{tree}}$). Write $0 := (\text{'L'}, 0, 0)$ when $0$ is included, write $\mathrm{cap}_2(n) := \min(2, n)$, and denote the accepting element by $\mathrm{acc} := \text{'WIN'}$ (for $L$) or $\mathrm{acc} := \text{'TWIN'}$ (for $L_{\mathrm{tree}}$). For uniformity in the proof, write $h \in \mathcal{L}$ for pure leaf-forest elements $(\text{'L'}, i, j)$ and $h \in \mathcal{B}$ for $b$-trees $(\text{'B'}, i, j)$.

1. **Exact syntactic quotient $H$ (and sizes $|H| \in \{11, 12, 13\}$).**
   Let $G := \{\text{'BOT'}, (\text{'L'}, 2, 2)\} \cup \{(\text{'B'}, i, j) : (i, j) \notin \{(1, 2), (2, 1)\}\}$. Then $G$ contains neither `'WIN'` nor `'TWIN'`, and is closed under all generators of $V_0$: adding any $y \in H_0$ to $x \in G$ stays in $G$ (if $y = 0$, $x + 0 = x$; if $y \neq 0$, then `'BOT' + y = 'BOT'`, $(\text{'L'}, 2, 2) + (\text{'L'}, i, j) = (\text{'L'}, 2, 2)$, and all other sums yield `'BOT'`); wrapping $x \in G$ in $a$ or $c$ yields `'BOT'` (since $x \neq 0$), in $b$ yields $(\text{'B'}, 2, 2) \in G$ (if $x = (\text{'L'}, 2, 2)$) or `'BOT'`, and in $r$ yields `'BOT'` (since $x \neq \text{'WIN'}$). Thus all elements of $G$ collapse to a single absorbing garbage class $\bot \in H$ fixed by every generator and every non-empty addition.

   The remaining elements of $H_0 \setminus G$ are the 7 leaf classes $(\text{'L'}, i, j)$ with $i, j \in \{0, 1, 2\}$, $(i, j) \notin \{(0, 0), (2, 2)\}$ (plus $0 = (\text{'L'}, 0, 0)$ when $0$ is included), the 2 $b$-trees $(\text{'B'}, 1, 2)$ and $(\text{'B'}, 2, 1)$, `'WIN'`, and (for $L_{\mathrm{tree}}$) `'TWIN'`. They are pairwise separated by contexts in $V_0$ (wrapped in $r(\cdot)$ for $L_{\mathrm{tree}}$):
   - Any two distinct leaf classes $(\text{'L'}, i, j) \neq (\text{'L'}, i', j')$ in $H_0 \setminus G$ differ in some coordinate; if $i < i'$ (so $i \le 1$), set $d_a := 1 - i$ and $d_c := 2 - j$, and take $v(x) := b(a^{d_a} c^{d_c} + x) + b(a^2 + c)$ (omitting $a^{d_a} c^{d_c}$ if $d_a = d_c = 0$), which maps $(\text{'L'}, i, j)$ to $b(a + c^2) + b(a^2 + c) = \text{'WIN'}$ and $(\text{'L'}, i', j')$ to `'BOT'` since $\mathrm{cap}_2(i' + 1 - i) = 2 \neq 1$. The case $j < j'$ is symmetric with target $b(a^2 + c) + b(a + c^2)$.
   - $(\text{'B'}, 1, 2)$ is accepted by $\Box + b(a^2 + c)$ (which rejects $(\text{'B'}, 2, 1)$, all leaf classes, and `'WIN'`), $(\text{'B'}, 2, 1)$ symmetrically by $\Box + b(a + c^2)$, `'WIN'` by $\Box$ (which rejects all leaf and $b$-tree classes), and `'TWIN'` (for $L_{\mathrm{tree}}$) by $\Box$ (while `'WIN'` is accepted by $r(\Box)$, which rejects all leaf, $b$-tree, and `'TWIN'` classes; and the leaf separator above rejects all non-leaf classes since $b$ maps them to `'BOT'`).

   Hence $|H| = 11$ (forest, nonempty), $12$ (forest with $0$, or tree nonempty), or $13$ (tree with $0$). In the two-sorted nonempty case $(A, B) = (\{a, c\}, \{b\})$ (or $(\{a, c\}, \{b, r\})$), omitting $b$ as a leaf only omits $(\text{'B'}, 0, 0) \in G$, leaving the exact quotient $(H, V)$ unchanged.

2. **Forest-algebra axioms and commutativity (6.1).**
   Commutativity $g + h = h + g$ is immediate from the symmetry of `+`. For associativity $(x + y) + z = x + (y + z)$, if any factor is $0$ both sides reduce to the sum of the other two; if all three are in $\mathcal{L} \setminus \{0\}$, coordinatewise $\mathrm{cap}_2$-addition is associative; otherwise at least one factor is non-$\mathcal{L}$ and all three are nonzero, and since no sum of two nonzero elements yields a $b$-tree and adding any nonzero element to `'WIN'`, `'TWIN'`, or $\bot$ yields $\bot$, both parenthesizations equal $\bot$. Since $(H, +)$ is a quotient congruence and $V$ is the induced faithful action monoid generated by $\{g + \Box, \Box + g : g \in H\}$ and the single-letter wrappers, $(H, V)$ is a finite commutative forest algebra (with neutral element $0$ when included). Note that $h + h = h$ fails because $a + a = (\text{'L'}, 2, 0) \neq (\text{'L'}, 1, 0) = a$.

3. **Candidate identity: $v(h + h) + vh = vh + vh$ for all $v \in V$, $h \in H$.**
   First observe that $h + h + h = h + h$ for every $h \in H$: on $\mathcal{L}$, $\mathrm{cap}_2(3k) = \mathrm{cap}_2(2k)$ for all $k \in \{0, 1, 2\}$; on $H \setminus \mathcal{L}$ (whose elements are $(\text{'B'}, 1, 2), (\text{'B'}, 2, 1), \text{'WIN'}, \text{'TWIN'}, \bot$), we have $h + h = \bot$, so $h + h + h = \bot + h = \bot = h + h$.

   If $h = 0$ (empty-forest setting), then $h + h = 0 = h$, so both sides coincide trivially. Assume henceforth $h \neq 0$ (so also $h + h \neq 0$). Note that no generator of $V_0$ ever maps a nonzero element to $0$. Represent $v \in V$ by a word of generators (dropping any $0 + \Box$ factors):
   - **No wrapper ($v = \mathrm{id}_V$):** $v(h + h) + vh = h + h + h = h + h = vh + vh$.
   - **Purely horizontal ($v = g + \Box$, $g \in H$):** by commutativity, associativity, and $h + h + h = h + h$,
     $$(g + h + h) + (g + h) = (g + g) + (h + h + h) = (g + g) + (h + h) = (g + h) + (g + h).$$
   - **At least one wrapper:** factor $v = w \circ \mathrm{wrap}(\mathrm{ch}, u(\Box))$ around the **innermost** wrapper $\mathrm{ch}$, so $u$ is purely horizontal ($u = \mathrm{id}_V$ or $u = g + \Box$ with $g \neq 0$; write $g = 0$ when $u = \mathrm{id}_V$):
     - *If $\mathrm{ch} \in \{a, c\}$:* since $h, h + h \neq 0$, both $u(h)$ and $u(h + h)$ are nonzero, so $\mathrm{wrap}(\mathrm{ch}, \cdot)$ maps both to $\bot$, and both sides equal $\bot$.
     - *If $\mathrm{ch} = r$:* $\mathrm{wrap}(r, x) \in \{\text{'TWIN'}, \bot\}$ for all $x \in H$, and every further generator maps $\{\text{'TWIN'}, \bot\}$ into itself. Thus $v(h + h), vh \in \{\text{'TWIN'}, \bot\}$, and since the sum of any two elements in $\{\text{'TWIN'}, \bot\}$ is $\bot$, both sides equal $\bot$.
     - *If $\mathrm{ch} = b$ and $w = \mathrm{id}_V$:* if $g \notin \mathcal{L}$ (with $g \neq 0$) or $h \notin \mathcal{L}$, both $u(h)$ and $u(h + h)$ lie outside $\mathcal{L}$, so $v(h + h) = vh = \bot$ and both sides equal $\bot$. Otherwise $g = (\text{'L'}, g_a, g_c)$ and $h = (\text{'L'}, h_a, h_c)$, giving $v(h + h) = (\text{'B'}, \mathrm{cap}_2(g_a + 2h_a), \mathrm{cap}_2(g_c + 2h_c))$ and $vh = (\text{'B'}, \mathrm{cap}_2(g_a + h_a), \mathrm{cap}_2(g_c + h_c))$ (each collapsed to $\bot$ if not in $\{(\text{'B'}, 1, 2), (\text{'B'}, 2, 1)\}$). Because $\mathrm{cap}_2$ is monotone and $2h_a \ge h_a$, $2h_c \ge h_c$, the count vector of $v(h + h)$ is coordinatewise $\ge$ that of $vh$, so the pair $\{v(h + h), vh\}$ can never equal $\{(\text{'B'}, 1, 2), (\text{'B'}, 2, 1)\}$. Hence $v(h + h) + vh = \bot = vh + vh$.
     - *If $\mathrm{ch} = b$ and $w \neq \mathrm{id}_V$:* for every $x \in H$, $b(u(x)) \in \mathcal{B} \cup \{\bot\}$. The first remaining step of $w$ (either a nonempty addition or a wrapper) maps $\mathcal{B} \cup \{\bot\}$ into $\{\text{'WIN'}, \bot\}$, and every subsequent generator maps $\{\text{'WIN'}, \text{'TWIN'}, \bot\}$ into itself. Thus $v(h + h), vh \in \{\text{'WIN'}, \text{'TWIN'}, \bot\}$, and the sum of any two such elements is $\bot$, so both sides equal $\bot$.

4. **Aperiodicity, exact 4 idempotents, and identities (6.2) and (6.3).**
   Let $e_{\bot} := \mathrm{const}_{\bot} = \bot + \Box \in V$; since $\bot$ is fixed by every generator, $e_{\bot}$ is a two-sided zero of $V$. Define the two commutative horizontal submonoids
   $$M_a := \{\mathrm{id}_V,\; a + \Box,\; a^2 + \Box\}, \qquad M_c := \{\mathrm{id}_V,\; c + \Box,\; c^2 + \Box\},$$
   and set $e_a := a^2 + \Box$ and $e_c := c^2 + \Box$ (which are idempotent since $\mathrm{cap}_2(4) = 2$, with $e_a u = u e_a = e_a$ for all $u \in M_a$ and symmetrically for $e_c, M_c$).

   For any $u \in V$:
   - If $u$ has a representation containing at least one wrapper, write $u = w \circ \mathrm{wrap}(\mathrm{ch}, s(\Box))$ around its innermost wrapper $\mathrm{ch}$ (with $s$ purely horizontal). Then **$u^2 = e_{\bot}$**:
     - If $\mathrm{ch} \in \{a, c\}$: for every $x \in H$, $u(x)$ is either $\bot$ or $w(\mathrm{ch}(0))$, and both are nonzero (no generator sends a nonzero element to $0$), so $s(u(x)) \neq 0$, whence $\mathrm{ch}(s(u(x))) = \bot$ and $u^2(x) = \bot$.
     - If $\mathrm{ch} = b$: $\mathrm{ch}(s(x)) \in \mathcal{B} \cup \{\bot\} \subseteq H \setminus \mathcal{L}$, and no generator maps $H \setminus \mathcal{L}$ into $\mathcal{L}$, so $u(x) \notin \mathcal{L}$ and hence $s(u(x)) \notin \mathcal{L}$, giving $u^2(x) = w(\bot) = \bot$.
     - If $\mathrm{ch} = r$: $\mathrm{ch}(s(x)) \in \{\text{'TWIN'}, \bot\}$, and no generator maps $\{\text{'TWIN'}, \bot\}$ to `'WIN'`, so $u(x) \neq \text{'WIN'}$ and hence $s(u(x)) \neq \text{'WIN'}$ (as $s$ is horizontal, adding anything to $u(x) \in \{\text{'TWIN'}, \bot\}$ stays in $\{\text{'TWIN'}, \bot\}$), giving $u^2(x) = w(\bot) = \bot$.
   - Otherwise $u = g + \Box$ is purely horizontal: if $g = 0$ (or $u = \mathrm{id}_V$), $u^2 = \mathrm{id}_V$; if $g \in \mathcal{L}$ has only $a$-leaves ($g = a, a^2$), then $u \in M_a$ and $u^2 = e_a$; if $g \in \mathcal{L}$ has only $c$-leaves ($g = c, c^2$), then $u \in M_c$ and $u^2 = e_c$; otherwise $g \notin \mathcal{L}$ or $g = (\text{'L'}, i, j)$ with $i, j \ge 1$, so $g + g = \bot$ and $u^2 = e_{\bot}$.

   Consequently, every $u \in V$ satisfies $u^2 = u^3$ (so $V$ is aperiodic with $u^\omega = u^2$), and the exact set of idempotents of $V$ is $\{\mathrm{id}_V, e_a, e_c, e_{\bot}\}$.

   Moreover, **$uv \in M_a \implies u, v \in M_a$** (and symmetrically for $M_c$): every element of $M_a$ maps $(\text{'L'}, 1, 0)$ to $(\text{'L'}, \mathrm{cap}_2(i+1), 0) \in \mathcal{L} \setminus \{\bot\}$ for some $i \in \{0, 1, 2\}$, whereas any word of generators containing at least one wrapper either maps $(\text{'L'}, 1, 0) \neq 0$ to $\bot$ (if its innermost wrapper is $a$ or $c$) or maps every element into $H \setminus \mathcal{L}$ (if its innermost wrapper is $b$ or $r$). Concatenating generator words for $u$ and $v$, neither word may contain a wrapper, so both $u$ and $v$ are purely horizontal ($g_1 + \Box$ and $g_2 + \Box$, allowing $\mathrm{id}_V$). Evaluating $(uv)((\text{'L'}, 1, 0)) = (\text{'L'}, \mathrm{cap}_2(i+1), 0)$ then precludes any non-$\mathcal{L}$ summand (which yields $\bot$) and any positive $c$-coordinate (which makes the output $c$-coordinate $\ge 1$), forcing $u, v \in M_a$. In particular, $uv = \mathrm{id}_V \in M_a \cap M_c$ forces $u = v = \mathrm{id}_V$.

   Therefore, for **every** pair $u, w \in V$, setting $o := (uw)^\omega = (uw)^2 \in \{\mathrm{id}_V, e_a, e_c, e_{\bot}\}$ gives **$ou = wo = o$**:
   - if $o = e_{\bot}$, $e_{\bot} u = w e_{\bot} = e_{\bot} = o$;
   - if $o = \mathrm{id}_V$, then $(uw)^2 = \mathrm{id}_V$ forces $u = w = \mathrm{id}_V$, so $ou = wo = \mathrm{id}_V = o$;
   - if $o = e_a$, then $(uw)^2 = e_a \in M_a$ forces $u, w \in M_a$, so $e_a u = w e_a = e_a = o$;
   - if $o = e_c$, symmetrically $u, w \in M_c$, so $e_c u = w e_c = e_c = o$.

   Both remaining identities now drop out in one line each:
   - **(6.2):** $(vw)^\omega w (vw)^\omega = (vw)^\omega (vw)^\omega = (vw)^\omega$ for all $v, w \in V$.
   - **(6.3):** $(u_1 w_1)^\omega u_1 w_2 (u_2 w_2)^\omega = \bigl((u_1 w_1)^\omega u_1\bigr)\bigl(w_2 (u_2 w_2)^\omega\bigr) = (u_1 w_1)^\omega (u_2 w_2)^\omega$ **unconditionally** for all $u_1, u_2, w_1, w_2 \in V$ (hence a fortiori for all $u_1 \dashv u_2, w_1 \dashv w_2$, and even over $\mathrm{tc}(\dashv)$).

As an independent computational sanity check, `verify.py` builds $(H_0, V_0)$ and $(H, V)$ from scratch and checks every forest-algebra axiom, aperiodicity, all four identities (including over $\mathrm{tc}(\dashv)$ and the key identity $(uw)^\omega u = w (uw)^\omega = (uw)^\omega$ over all $V^2$), and exact witness separation across all six settings:

| Setting | $\|H\|$ | $\|V\|$ | $\|\dashv\|$ | $\|\mathrm{tc}(\dashv)\|$ | $\varphi(F_1)$ | $\varphi(F_2)$ | $\mathcal{C}$ |
|---|---:|---:|---:|---:|---:|---:|---|
| Forest $L$, one-sorted nonempty $H$ | 11 | 29 | 141 | 141 | 10 (acc) | 0 | PASS |
| Forest $L$, one-sorted with empty forest $0$ | 12 | 41 | 201 | 313 | 11 (acc) | 0 | PASS |
| Forest $L$, two-sorted $(\{a,c\},\{b\})$, nonempty $H$ | 11 | 29 | 141 | 141 | 10 (acc) | 0 | PASS |
| Tree $L_{\mathrm{tree}}$, one-sorted nonempty $H$ | 12 | 42 | 195 | 579 | 11 (acc) | 0 | PASS |
| Tree $L_{\mathrm{tree}}$, one-sorted with empty forest $0$ | 13 | 57 | 276 | 1123 | 12 (acc) | 0 | PASS |
| Tree $L_{\mathrm{tree}}$, two-sorted $(\{a,c\},\{b,r\})$, nonempty $H$ | 12 | 42 | 195 | 579 | 11 (acc) | 0 | PASS |

**Conceptual intuition for why $v(h+h) + vh = vh + vh$ fails.** Any instance of $v(h+h) + vh$ vs $vh + vh$ with $v = b(w + \Box)$ produces two $b$-subtrees whose $(a, c)$-count vectors are $(w_a + 2h_a, w_c + 2h_c)$ and $(w_a + h_a, w_c + h_c)$, which are always coordinatewise comparable; it never merges two incomparable vectors like $(1, 2)$ and $(2, 1)$ against $(1, 1)$ and $(1, 1)$ inside $L = \{ b(a + c^{\ge 2}) + b(a^{\ge 2} + c) \}$.

*(Note on scope: we do not claim that $\mathcal{C}$ is necessary for $\mathrm{FO}^2(<)$ or settle the full characterization of $\mathrm{FO}^2(<)$ on unordered trees; our counterexample strictly proves that replacing $h+h=h$ with $v(h+h)+vh = vh+vh$ in Theorem 6.2 is **insufficient**.)*

## Verification

Run from the repository root:
```bash
python3 -W error targets/bojanczyk-0904.4119-fo2-descendant-identity/verify.py
```
`verify.py` is pure integer/tuple/string/set arithmetic (self-AST-audited: zero floats, zero complex numbers, zero `ast.Div`, Python 3.9 compatible) and exits with `0` (`ALL CHECKS PASSED`).
