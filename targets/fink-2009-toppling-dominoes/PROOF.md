# PSPACE-Completeness of Disjunctive Sums of Toppling Dominoes Rows

**Target:** `targets/fink-2009-toppling-dominoes/` (16.7 years open: Albert–Nowakowski–Wolfe 2007 / Burke 2010 / Fink–Nowakowski–Siegel–Wolfe *Games of No Chance 4*, 2015 / restated open by Kyle Burke, March 18, 2025).

## Main Theorem

**Theorem (Main Result).** *Given a finite list of `LR-Toppling Dominoes` rows $R_1, \dots, R_m \in \{B, R\}^*$ played in disjunctive sum under normal play (last move wins), computing the outcome class $o(R_1 + \dots + R_m) \in \{\mathcal{L}, \mathcal{R}, \mathcal{N}, \mathcal{P}\}$ is $\mathsf{PSPACE}$-complete. More specifically, each of the following decision problems on disjunctive sums of $\{B, R\}^*$ rows (and hence also on $\{B, R, G\}^*$ rows) is $\mathsf{PSPACE}$-complete:*
1. *Does Left win moving first? ($o(G) \in \{\mathcal{L}, \mathcal{N}\}$)*
2. *Does Right win moving first? ($o(G) \in \{\mathcal{R}, \mathcal{N}\}$)*
3. *Does Left win moving second? ($o(G) \in \{\mathcal{L}, \mathcal{P}\}$)*
4. *Does Right win moving second? ($o(G) \in \{\mathcal{R}, \mathcal{P}\}$)*
5. *Is $o(G) = \mathcal{L}$? Is $o(G) = \mathcal{R}$? Is $o(G) = \mathcal{N}$?*

**Scope note.** Our hardness reductions produce sums whose outcome class lies in $\{\mathcal{N}, \mathcal{R}\}$ (for $S(\Phi)$) or $\{\mathcal{L}, \mathcal{N}\}$ (for $U(\Phi)$), settling every single-player win problem, the exact outcome-class determination problem, and recognition of $\mathcal{L}$, $\mathcal{R}$, and $\mathcal{N}$. We do not construct a separate Karp reduction isolating $o(G) = \mathcal{P}$ vs. $o(G) \ne \mathcal{P}$. As self-contained lemmas along the way, we also establish the existence halves of **Conjecture 37** ($\mathbf{a} B R \mathbf{b} = \{a \mid b\}$ for all dyadics $a \ge b$) and **Conjecture 38** ($\mathbf{a} B R \mathbf{c} R B \mathbf{b} = \{a \;\|\; b \mid c\}$ for all dyadics $a > b \ge c$) of Fink–Nowakowski–Siegel–Wolfe (*Games of No Chance 4*, MSRI Vol. 63, 2015, p. 76).

---

## 1. Rules, Notation, and $\mathsf{PSPACE}$ Membership

A `Toppling Dominoes` row is a finite string $w \in \{B, R, G\}^*$; an `LR-Toppling Dominoes` row is a string $w \in \{B, R\}^*$ (where $B$ denotes a bLue domino for Left and $R$ denotes a Red domino for Right). From a single row $w = u X v$ with $X \in \{B, G\}$ (resp. $X \in \{R, G\}$), Left (resp. Right) may topple $X$ **east** (leaving the prefix $u$) or **west** (leaving the suffix $v$). In a disjunctive sum $R_1 + \dots + R_m$, the player to move chooses one non-empty row $R_i$ and makes a legal toppling move in $R_i$. Under normal play, the first player with no legal move loses.

We use standard Conway combinatorial game notation:
- $G = \{G^L \mid G^R\}$, with $A \;\|\; B \mid C := \{A \mid \{B \mid C\}\}$ and $A \mid B \;\|\; C := \{\{A \mid B\} \mid C\}$.
- For any string $w \in \{B, R\}^*$, let $\overline{w}$ be its color complement (swapping $B \leftrightarrow R$) and $w^{\mathrm{rev}}$ its reversal. Clearly $\overline{w} = -w$ and $w^{\mathrm{rev}} = w$.
- The four outcome classes are $\mathcal{L}$ ($G > 0$, Left wins first or second), $\mathcal{R}$ ($G < 0$, Right wins first or second), $\mathcal{N}$ ($G \parallel 0$, first player wins), and $\mathcal{P}$ ($G = 0$, second player wins).
- Dyadic rationals are denoted $\mathbb{D} = \{a / 2^d : a \in \mathbb{Z}, d \in \mathbb{Z}_{\ge 0}\}$, with canonical forms $0 = \{\mid\}$, $n = \{n-1 \mid\}$ ($n \in \mathbb{Z}_{>0}$), $-n = \{\mid -(n-1)\}$, and $\frac{2p+1}{2^d} = \{\frac{p}{2^{d-1}} \mid \frac{p+1}{2^{d-1}}\}$ ($d \ge 1$). We also use $* := \{0 \mid 0\}$, $\uparrow := \{0 \mid *\}$, and $\Uparrow := \uparrow + \uparrow$.

**Proposition 1 ($\mathsf{PSPACE}$ Membership).** *Computing the outcome class of a disjunctive sum $R_1 + \dots + R_m$ of rows in $\{B, R, G\}^*$ is in $\mathsf{PSPACE}$.*

*Proof.* Let $L = \sum_{i=1}^m |R_i|$ be the total input length. Every legal move strictly removes at least one domino from some row, so every play terminates in at most $L$ plies. At every reachable state, each remaining row $R_i'$ is a contiguous substring $R_i[a_i : b_i]$ of $R_i$, specified by $2m$ indices taking $O(m \log(L+2))$ bits, and there are at most $2L$ legal moves per state. Standard depth-first minimax recursion (depth $\le L$, storing only the move index $O(\log(L+2))$ per stack frame) decides whether Left wins first and whether Right wins first in $O(L \log(L+2))$ space, which determines $o(R_1 + \dots + R_m) \in \{\mathcal{L}, \mathcal{R}, \mathcal{N}, \mathcal{P}\}$. $\square$

---

## 2. Exact Algebra of `LR-Toppling Dominoes` Numbers and Depth-2 Switches

To keep the proof completely self-contained, we derive every needed Toppling Dominoes identity from first principles.

### 2.1. Basic Lemmas and Canonical Dyadic Strings

**Lemma 2.1 (Endpoint Outcome & Prepend Monotonicity).** *For every string $x \in \{B, R\}^*$:*
1. $\emptyset = 0$; $B > 0$ and $BxB > 0$; $R < 0$ and $RxR < 0$; $BxR \parallel 0$ and $RxB \parallel 0$.
2. $Bx > x$ and $Rx < x$ (and by reversal, $xB > x$ and $xR < x$).

*Proof.* (1) From $BxB$, Left moving first topples the leftmost $B$ east, leaving $\emptyset = 0$ (Right has no move and loses); Right moving first topples an interior $R$, leaving at least one $B$-endpoint, from which Left topples that $B$ to $0$ and wins. Symmetrically $RxR < 0$. From $BxR$, both players have a move to $0$.
(2) We prove $Bx - x > 0$ by induction on $|x|$. Left moving first topples the leading $B$ west, leaving $x - x = 0$ (Left wins). If Right moves first in $Bx - x$: either Right topples some $R$ in $Bx$ west leaving $y - x$ (Left topples the corresponding $B$ in $\overline{x} = -x$ west, leaving $y - y = 0$), or Right topples some $R$ in $Bx$ east leaving $By - x$ (Left topples the corresponding $B$ in $-x$ east, leaving $By - y > 0$ by induction), or Right topples some $R$ in $-x$ leaving $Bx - y$ (Left mirrors the corresponding $B$-topple in $x$ inside $Bx$, leaving $y - y = 0$ if west or $By - y > 0$ if east). Thus $Bx - x > 0$. Negating gives $Rx < x$. $\square$

**Definition 2.2 (Morphism $f$).** Define $f : \{B, R\}^* \to \{B, R\}^*$ by prepending $B$ and replacing every $R$ by $RB$:
$$f(\emptyset) = B, \qquad f(wB) = f(w)B, \qquad f(wR) = f(w)RB.$$
Equivalently, $f(w)$ inserts one extra $B$ into every maximal (possibly empty) run of $B$'s in $w$. Note that $f(w)$ always begins and ends in $B$, contains no substring $RR$, and if $\#_B(w), \#_R(w)$ count $B$'s and $R$'s in $w$, then
$$\#_B(f(w)) = \#_B(w) + \#_R(w) + 1, \qquad \#_R(f(w)) = \#_R(w).$$

**Lemma 2.3 (Ordinal Sum Theorem; cf. Fink–Nowakowski–Siegel–Wolfe Thm. 10).** *For every $G \in \{B, R\}^*$, $f(G) = 1 : G = \{0, 1 : G^L \mid 1 : G^R\}$.*

*Proof.* By induction on $|G|$. Set $H := \{0, f(G^L) \mid f(G^R)\}$; we show $f(G) = H$.
- Every $R$ in $f(G)$ corresponds uniquely to an $R$ in $G$: if $G = uRv$, then $f(G) = f(u) R f(v)$, so the Right options of $f(G)$ are precisely $\{f(G^R)\}$.
- Every $B$ in $G$ gives $G = uBv \implies f(G) = f(u) f(v)$ where $f(u)$ ends in $B$ and $f(v)$ begins in $B$. Toppling the last $B$ of $f(u)$ west leaves $f(v)$, and toppling the first $B$ of $f(v)$ east leaves $f(u)$. Toppling the leftmost $B$ of $f(G)$ east leaves $\emptyset = 0$. Thus every option of $H$ is an option of $f(G)$.
- Every remaining Left option $T$ of $f(G)$ is obtained by toppling a $B$ adjacent to an $R$ away from that $R$, exposing an $R$ at an endpoint of $T$. Since $f(G) > 0$ (it begins and ends in $B$), Right can respond to $T$ by toppling that exposed $R$ to $0 < f(G)$, so $T$ reverses through $0$. Replacing $T$ by the Left options of $0$ (empty) removes $T$. Hence $f(G) = H = 1 : G$. $\square$

**Lemma 2.4 (Canonical Dyadic Encoding).** *For every dyadic rational $x \in \mathbb{D}$, define $\mathbf{x} \in \{B, R\}^*$ recursively by:*
- $\mathbf{0} := \emptyset$; $\mathbf{-x} := \overline{\mathbf{x}}$ for $x > 0$;
- *for $x \ge 1$: $\mathbf{x} := f(\mathbf{x - 1})$;*
- *for $0 < x < 1$: letting $m \ge 1$ be the unique integer with $2^{-m} \le x < 2^{-(m-1)}$ and $y := 2^m x - (m + 1) \in [-m, -(m-1))$, set $\mathbf{x} := f(\mathbf{y})$.*

*Then $\mathbf{x} = x$ as a combinatorial game. Moreover, for $x > 0$, $\mathbf{x}$ starts and ends in $B$ and contains no $RR$; for $x < 0$, $\mathbf{x}$ starts and ends in $R$ and contains no $BB$.*

*Proof.* First verify the ordinal-sum identities on dyadic numbers:
1. For any dyadic $y \ge 0$, $1 : y = 1 + y$. (Proof by simplicity induction: $1 : 0 = \{0 \mid\} = 1$; for $y = \{y^L \mid y^R\} > 0$ with $y^L \ge 0$, $1 : y = \{0, 1+y^L \mid 1+y^R\} = \{1+y^L \mid 1+y^R\} = 1 + y$ since $0 < 1 + y^L$ is dominated)
2. For any integer $m \ge 1$ and dyadic $t \in [0, 1)$, $1 : (-m + t) = 2^{-m}(1 + t)$. (Proof by induction on $m$ and the simplicity of $t$: for $t = 0$, $1 : (-1) = \{0 \mid 1 : 0\} = \{0 \mid 1\} = \frac{1}{2}$, and $1 : (-m) = \{0 \mid 1 : (-(m-1))\} = \{0 \mid 2^{-(m-1)}\} = 2^{-m}$. For $0 < t < 1$ with simplest form $t = \{t^L \mid t^R\}$, $0 \le t^L < t < t^R \le 1$, shifting by $-m$ preserves simplest form, so $1 : (-m + t) = \{0, 2^{-m}(1+t^L) \mid 2^{-m}(1+t^R)\} = \{2^{-m}(1+t^L) \mid 2^{-m}(1+t^R)\} = 2^{-m}(1+t)$, since $0 < 2^{-m}(1+t^L)$ is dominated and $2^{-m}(1+t)$ is the simplest dyadic strictly between $2^{-m}(1+t^L)$ and $2^{-m}(1+t^R)$)

Now for $0 < x < 1$ with $2^{-m} \le x < 2^{-(m-1)}$, set $t := 2^m x - 1 \in [0, 1)$, which has strictly smaller denominator than $x$ (as $m \ge 1$), so $y = -m + t$ is simpler than $x$ and $1 : y = 2^{-m}(1 + t) = x$. By Lemma 2.3 and induction, $\mathbf{x} = x$. The endpoint and no-$RR$/no-$BB$ properties follow immediately from Definition 2.2. $\square$

**Lemma 2.5 (Multi-Step Monotonicity of Dyadic Rows; cf. Fink et al. Lemma 19).** *Let $x \in \mathbb{D}$ and let $w \in \{B, R\}^*$ be any position reachable from $\mathbf{x}$ by one or more Left moves (denoted $w = \mathbf{x}^{L^+}$). Then $w < x$. Symmetrically, any $w = \mathbf{x}^{R^+}$ reachable by one or more Right moves satisfies $w > x$.*

*Proof.* We prove both assertions simultaneously by induction on $|\mathbf{x}| + |w|$. Note that any $w = \mathbf{x}^{L^+}$ is a proper contiguous substring $\mathbf{x} = \alpha w \beta$ where $\alpha \beta \ne \emptyset$, $\alpha$ is empty or ends in $B$, and $\beta$ is empty or begins in $B$ (and symmetrically with $R$ for $\mathbf{x}^{R^+}$).

*Case 1: $x > 0$ and $w = \mathbf{x}^{L^+}$.*
- If $w = \emptyset$, then $w = 0 < x$.
- If $w$ begins or ends in $R$, then $-w$ begins or ends in $B$. In $\mathbf{x} - w$: Left moving first topples the $B$-end of $-w$ to $0$, leaving $\mathbf{x} > 0$, so Left wins. Right moving first either moves in $\mathbf{x}$ to $\mathbf{x}^R$ (which starts and ends in $B$ since $\mathbf{x}$ has no $RR$, so $\mathbf{x}^R > 0$; Left then topples $-w$ to $0$ and wins), or moves in $-w$ to $(-w)^R = -(w^L)$ (where $w^L = \mathbf{x}^{L^+}$ has $|w^L| < |w|$, so $\mathbf{x} - w^L > 0$ by induction, and Left wins). Hence $\mathbf{x} - w > 0$.
- If $w \ne \emptyset$ begins and ends in $B$, then $w$ has no $RR$ (as a substring of $\mathbf{x}$), so $\mathbf{x} = f(\mathbf{y})$ and $w = f(w')$ for unique strings $\mathbf{y}, w'$. Write $\mathbf{x} = \alpha w \beta$ as above. If $\alpha \ne \emptyset$, then $\alpha$ ends in $B$ and $w$ begins in $B$: letting $B^p$ ($p \ge 1$) be the trailing $B$-run of $\alpha$ and $B^q$ ($q \ge 1$) the leading $B$-run of $w$, removing one $B$ from every maximal $B$-run of $\mathbf{x}$ turns this combined run $B^{p+q}$ into $B^{p+q-1}$, while $w'$ has leading run $B^{q-1}$; hence the prefix $\alpha'$ removed from $\mathbf{y}$ has trailing $B$-run of length $(p+q-1) - (q-1) = p \ge 1$, so $\alpha'$ still ends in $B$. Symmetrically, if $\beta \ne \emptyset$, the suffix $\beta'$ removed from $\mathbf{y}$ still begins in $B$, and $\alpha' \beta' \ne \emptyset$. Thus $w' = \mathbf{y}^{L^+}$. By induction, $w' < y$, i.e., $\mathbf{y} - w' > 0$. Since $1 : H > 1 : K \iff H > K$ (in $1 : H - 1 : K$, any move on the base $1$ taking a component to $0$ leaves the other positive component intact and loses; thus play reduces to $H - K$ until the last two moves), we obtain $w = f(w') = 1 : w' < 1 : y = x$.

*Case 2: $x > 0$ and $w = \mathbf{x}^{R^+}$.* Write $\mathbf{x} = f(\mathbf{y}) = \alpha w \beta$ where $\alpha \beta \ne \emptyset$, $\alpha$ is empty or ends in $R$, and $\beta$ is empty or begins in $R$. Since $\mathbf{x} = f(\mathbf{y})$ starts and ends in $B$ and has no $RR$, $w$ is non-empty, starts and ends in $B$, and has no $RR$, so $w = f(w')$. Deleting $\alpha$ (ending in $R$) and/or $\beta$ (beginning in $R$) from $f(\mathbf{y})$ removes the corresponding $R$-delimited prefix/suffix from $\mathbf{y}$, so $w' = \mathbf{y}^{R^+}$. By induction $w' > y$, hence $w = 1 : w' > 1 : y = x$.

*Case 3: $x < 0$.* Negating ($\mathbf{x} = \overline{\mathbf{-x}}$) swaps Left and Right moves and reduces directly to Cases 1 and 2. $\square$

---

### 2.2. Proof of Conjectures 37 & 38 (Exact Dyadic Switch and Depth-2 Switch Constructors)

We write $u = \mathbf{a}^{L^*}$ to mean either $u = \mathbf{a}$ or $u = \mathbf{a}^{L^+}$ (zero or more Left moves from $\mathbf{a}$). Note that by Lemma 2.5, $u = \mathbf{a}^{L^*} \implies u \le a$, and $u = \mathbf{a}^{L^+} \implies u < a$.

**Lemma 2.6 (Master Inequality for Single Switches).** *Let $a \ge b$ be dyadic rationals, let $u = \mathbf{a}^{L^+}$, and let $v = \mathbf{b}^{L^*}$. Then $u B R v < a$.*

*Proof.* We show Right wins $u B R v - a$ moving first AND moving second, by induction on $|u| + |v|$.
- **Right moves first:** Right topples the middle $R$ west, leaving the suffix $v - a \le b - a \le 0$ (Lemma 2.5), where Left is to move and loses.
- **Left moves first:**
  - If Left moves in $-a$ to $-a^R$ (a Right option $a^R > a$ of the number $a$), Right topples the middle $R$ west to $v - a^R \le b - a^R < 0$ and wins.
  - If Left topples in $u$ east $\to u^L - a < 0$ (Lemma 2.5).
  - If Left topples in $u$ west $\to u^L B R v - a < 0$ (induction, since $u^L = \mathbf{a}^{L^+}$).
  - If Left topples the middle $B$ east $\to u - a < 0$ (Lemma 2.5).
  - If Left topples the middle $B$ west $\to R v - a < v - a \le b - a \le 0$ (Lemma 2.1(2) and Lemma 2.5).
  - If Left topples in $v$ east $\to u B R v^L - a < 0$ (induction, since $v^L = \mathbf{b}^{L^*}$).
  - If Left topples in $v$ west $\to v^L - a < b - a \le 0$ (Lemma 2.5).

Every opening move for Left loses and Right wins moving first, so $u B R v - a < 0$. $\square$

**Theorem 2.7 (Conjecture 37 of Fink et al. — Exact Dyadic Switch Constructor).** *For all dyadic rationals $a \ge b$,*
$$\mathbf{a} B R \mathbf{b} \;=\; \{a \mid b\}.$$

*Proof.* We show $D := \mathbf{a} B R \mathbf{b} + \{-b \mid -a\} = 0$. Since reversing and color-complementing $\mathbf{a} B R \mathbf{b}$ gives $\overline{\mathbf{b}} B R \overline{\mathbf{a}} = \mathbf{(-b)} B R \mathbf{(-a)}$ with $-b \ge -a$, it suffices by symmetry to show Right has a winning response to every opening move by Left in $D$:
1. Left moves $\{-b \mid -a\} \to -b$: Right topples the middle $R$ west, leaving the suffix $\mathbf{b} - b = 0$.
2. Left topples the middle $B$ east $\to \mathbf{a} + \{-b \mid -a\}$: Right replies to $-a$, leaving $\mathbf{a} - a = 0$.
3. Left topples the middle $B$ west $\to R\mathbf{b} + \{-b \mid -a\}$: Right replies to $-a$, leaving $R\mathbf{b} - a < b - a \le 0$ (Lemma 2.1(2)).
4. Left topples in $\mathbf{a}$ east $\to \mathbf{a}^L + \{-b \mid -a\}$: Right replies to $-a$, leaving $\mathbf{a}^L - a < 0$ (Lemma 2.5).
5. Left topples in $\mathbf{a}$ west $\to \mathbf{a}^L B R \mathbf{b} + \{-b \mid -a\}$: Right replies to $-a$, leaving $\mathbf{a}^L B R \mathbf{b} - a < 0$ (Lemma 2.6).
6. Left topples in $\mathbf{b}$ west $\to \mathbf{b}^L + \{-b \mid -a\}$: Right replies to $-a$, leaving $\mathbf{b}^L - a < b - a \le 0$ (Lemma 2.5).
7. Left topples in $\mathbf{b}$ east $\to \mathbf{a} B R \mathbf{b}^L + \{-b \mid -a\}$: Right topples the middle $R$ west, leaving $\mathbf{b}^L + \{-b \mid -a\}$. From here, Left to $-b$ leaves $\mathbf{b}^L - b < 0$ (Lemma 2.5), while Left in $\mathbf{b}^L$ leaves $\mathbf{b}^{LL} + \{-b \mid -a\}$, to which Right replies $-a$, leaving $\mathbf{b}^{LL} - a < b - a \le 0$ (Lemma 2.5).

Thus $D = 0$, proving $\mathbf{a} B R \mathbf{b} = \{a \mid b\}$. $\square$

**Lemma 2.8 (Helper Inequalities for Depth-2 Switches).** *Let $a > b \ge c$ be dyadic rationals.*
1. *For any $w = \mathbf{b}^{L^*}$ and $v = \mathbf{c}^{L^*}$, $w B R v < a$.*
2. *For any $u = \mathbf{a}^{L^+}$, $v = \mathbf{c}^{L^*}$, and $w = \mathbf{b}^{L^*}$, $u B R v R B w < a$.*

*Proof.*
(1) If $w = \mathbf{b}^{L^+}$, then $w B R v < b < a$ by Lemma 2.6. For $w = \mathbf{b}$, we induct on $|v|$ to show Right wins $\mathbf{b} B R v - a$ moving first and second. Moving first, Right topples the middle $R$ west to $v - a \le c - a < 0$. Moving second: if Left moves in $-a$ to $-a^R$, Right topples middle $R$ west to $v - a^R < 0$; Left in $\mathbf{b}$ east $\to \mathbf{b}^L - a < 0$; Left in $\mathbf{b}$ west $\to \mathbf{b}^L B R v - a < b - a < 0$ (Lemma 2.6); Left topples middle $B$ east $\to \mathbf{b} - a = b - a < 0$ (using strict $a > b$); Left topples middle $B$ west $\to Rv - a < c - a < 0$; Left in $v$ east $\to \mathbf{b} B R v^L - a < 0$ (induction); Left in $v$ west $\to v^L - a < c - a < 0$.

(2) Induct on $|u| + |v| + |w|$ to show Right wins $u B R v R B w - a$ moving first and second.
- **Right moves first:** Right topples the first $R$ west, leaving the suffix $v R B w - a = (w B R v) - a < 0$ by part (1).
- **Left moves first:**
  - Left in $-a \to -a^R$: Right topples first $R$ west $\to (w B R v) - a^R < a - a^R < 0$.
  - Left in $u$ east $\to u^L - a < 0$ (Lemma 2.5); Left in $u$ west $\to u^L B R v R B w - a < 0$ (induction).
  - Left topples first $B$ east $\to u - a < 0$ (Lemma 2.5); west $\to R v R B w - a < v R B w - a < 0$ (Lemma 2.1(2) and part (1)).
  - Left in $v$ east $\to u B R v^L - a < 0$ (Lemma 2.6, since $a > c$); west $\to v^L R B w - a < 0$ (part (1)).
  - Left topples second $B$ east $\to u B R v R - a$: Right topples first $R$ west, leaving $v R - a < v - a \le c - a < 0$ (Lemma 2.1(2)).
  - Left topples second $B$ west $\to w - a \le b - a < 0$.
  - Left in $w$ east $\to u B R v R B w^L - a < 0$ (induction); west $\to w^L - a < b - a < 0$. $\square$

**Theorem 2.9 (Conjecture 38 of Fink et al. for $a > b \ge c$ — Exact Depth-2 Switch Constructor).** *For all dyadic rationals $a > b \ge c$,*
$$\mathbf{a} B R \mathbf{c} R B \mathbf{b} \;=\; \{a \;\|\; b \mid c\}.$$

*Proof.* We show $E := \mathbf{a} B R \mathbf{c} R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\} = 0$. Note that by Theorem 2.7 and reversal, $\mathbf{c} R B \mathbf{b} = \mathbf{b} B R \mathbf{c} = \{b \mid c\}$. Also observe a reusable sub-claim: for any $x \ge a$, Left wins $x + \{\{-c \mid -b\} \mid -a\}$ going second — Right to $-a$ leaves $x - a \ge 0$, while Right in $x$ to $x^R > x \ge a$ is met by Left moving to $\{-c \mid -b\}$, from which Right to $-b$ leaves $x^R - b > 0$ and Right in $x^R$ leaves $x^{RR}$ met by Left moving to $-c$ ($x^{RR} - c > 0$). Similarly, for any $y$ with $y > b$ (such as $\mathbf{a}B$, $B\mathbf{b}$, $\mathbf{a}^R$, or $\mathbf{b}^R$), Left wins $y + \{-c \mid -b\}$ going second, because Right to $-b$ leaves $y - b > 0$, while any Right move $y^R$ satisfies $y^R > b \ge c$ (by Lemmas 2.1(2) and 2.5), met by Left moving to $-c$.

*Direction 1: Right moves first in $E$.*
1. Right moves $\{\{-c \mid -b\} \mid -a\} \to -a$: Left topples first $B$ east $\to \mathbf{a} - a = 0$.
2. Right topples first $R$ west $\to \mathbf{c} R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Left moves to $\{-c \mid -b\}$, leaving $\{b \mid c\} + \{-c \mid -b\} = 0$.
3. Right topples first $R$ east $\to \mathbf{a} B + \{\{-c \mid -b\} \mid -a\}$: Left moves to $\{-c \mid -b\}$, winning going second since $\mathbf{a} B > a > b$.
4. Right topples second $R$ west $\to B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Left moves to $\{-c \mid -b\}$, winning going second since $B \mathbf{b} > b$.
5. Right topples second $R$ east $\to \mathbf{a} B R \mathbf{c} + \{\{-c \mid -b\} \mid -a\}$: Left topples first $B$ east $\to \mathbf{a} + \{\{-c \mid -b\} \mid -a\} \ge 0$ (sub-claim).
6. Right topples in $\mathbf{a}$ east $\to \mathbf{a}^R + \{\{-c \mid -b\} \mid -a\}$: Left moves to $\{-c \mid -b\}$, winning going second since $\mathbf{a}^R > a > b$.
7. Right topples in $\mathbf{a}$ west $\to \mathbf{a}^R B R \mathbf{c} R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Left topples first $B$ east $\to \mathbf{a}^R + \{\{-c \mid -b\} \mid -a\}$, winning going second (sub-claim).
8. Right topples in $\mathbf{b}$ west $\to \mathbf{b}^R + \{\{-c \mid -b\} \mid -a\}$: Left moves to $\{-c \mid -b\}$, winning going second since $\mathbf{b}^R > b$.
9. Right topples in $\mathbf{b}$ east $\to \mathbf{a} B R \mathbf{c} R B \mathbf{b}^R + \{\{-c \mid -b\} \mid -a\}$: Left topples first $B$ east $\to \mathbf{a} + \{\{-c \mid -b\} \mid -a\} \ge 0$ (sub-claim).
10. Right topples in $\mathbf{c}$ east $\to \mathbf{a} B R \mathbf{c}^R + \{\{-c \mid -b\} \mid -a\}$: Left topples first $B$ east $\to \mathbf{a} + \{\{-c \mid -b\} \mid -a\} \ge 0$ (sub-claim).
11. Right topples in $\mathbf{c}$ west $\to \mathbf{c}^R R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Left moves to $\{-c \mid -b\}$, leaving $X + \{-c \mid -b\}$ where $X = \mathbf{c}^R R B \mathbf{b}$. We verify Left wins $X + \{-c \mid -b\}$ going second: if Right moves $\{-c \mid -b\} \to -b$, Left topples the $B$ before $\mathbf{b}$ west to $\mathbf{b} - b = 0$. If Right moves in $X$ to $X^R$, Left replies $\{-c \mid -b\} \to -c$, leaving $X^R - c$. Every Right move $X^R$ of $\mathbf{c}^R R B \mathbf{b}$ is one of: $B\mathbf{b}$ ($> b \ge c$), $\mathbf{c}^R$ ($> c$), $\mathbf{c}^{RR}$ ($> c$), $\mathbf{b}^R$ ($> b \ge c$), $\mathbf{c}^{RR} R B \mathbf{b}$, or $\mathbf{c}^R R B \mathbf{b}^R$. For the last two, color-complementing and reversing gives $\overline{\mathbf{c}^{RR}} B R \overline{\mathbf{b}} = (\overline{\mathbf{c}})^{LL} B R \overline{\mathbf{b}} < -c$ and $(\overline{\mathbf{c}})^L B R (\overline{\mathbf{b}})^L < -c$ by Lemma 2.6 (with $-c \ge -b$), so both are strictly $> c$. Thus $X^R - c > 0$ in all cases.

*Direction 2: Left moves first in $E$.*
1. Left moves $\{\{-c \mid -b\} \mid -a\} \to \{-c \mid -b\}$: Right topples first $R$ west, leaving $\mathbf{c} R B \mathbf{b} + \{-c \mid -b\} = 0$.
2. Left topples first $B$ east $\to \mathbf{a} + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $\mathbf{a} - a = 0$.
3. Left topples first $B$ west $\to R \mathbf{c} R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $R\mathbf{c} R B \mathbf{b} - a < \mathbf{c} R B \mathbf{b} - a = \{b \mid c\} - a < 0$ (by Lemma 2.1(2) and strict $a > b$: in $\{b \mid c\} - a$, Left to $b - a < 0$ loses, and Right moving first to $c - a < 0$ wins).
4. Left topples second $B$ west $\to \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $b - a < 0$.
5. Left topples second $B$ east $\to \mathbf{a} B R \mathbf{c} R + \{\{-c \mid -b\} \mid -a\}$: Right topples first $R$ west, leaving $\mathbf{c} R + \{\{-c \mid -b\} \mid -a\}$. From here, Left to $\{-c \mid -b\}$ is met by Right moving to $-b$ ($\mathbf{c} R - b < c - b \le 0$), while any Left move $(\mathbf{c} R)^L < c < a$ is met by Right moving to $-a$.
6. Left topples in $\mathbf{b}$ west $\to \mathbf{b}^L + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $\mathbf{b}^L - a < b - a < 0$.
7. Left topples in $\mathbf{b}$ east $\to \mathbf{a} B R \mathbf{c} R B \mathbf{b}^L + \{\{-c \mid -b\} \mid -a\}$: Right topples first $R$ west, leaving $Y + \{\{-c \mid -b\} \mid -a\}$ where $Y = \mathbf{c} R B \mathbf{b}^L = \mathbf{b}^L B R \mathbf{c} < b$ (Lemma 2.6). If Left moves to $\{-c \mid -b\}$, Right replies to $-b$ leaving $Y - b < 0$. If Left moves in $Y$ to $Y^L$, Right replies to $-a$: every Left move $Y^L$ of $\mathbf{b}^L B R \mathbf{c}$ is one of $\mathbf{b}^{LL}$, $\mathbf{b}^{LL} B R \mathbf{c}$, $\mathbf{b}^L$, $R\mathbf{c}$, $\mathbf{b}^L B R \mathbf{c}^L$, $\mathbf{c}^L$, all strictly $< b < a$ by Lemmas 2.1(2), 2.5, and 2.6.
8. Left topples in $\mathbf{c}$ west $\to \mathbf{c}^L R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $\mathbf{b} B R \mathbf{c}^L - a < 0$ (Lemma 2.8(1)).
9. Left topples in $\mathbf{c}$ east $\to \mathbf{a} B R \mathbf{c}^L + \{\{-c \mid -b\} \mid -a\}$: Right topples first $R$ west, leaving $\mathbf{c}^L + \{\{-c \mid -b\} \mid -a\}$. Left to $\{-c \mid -b\}$ is met by $-b$ ($\mathbf{c}^L - b < 0$), and Left to $\mathbf{c}^{LL}$ is met by $-a$ ($\mathbf{c}^{LL} - a < 0$).
10. Left topples in $\mathbf{a}$ east $\to \mathbf{a}^L + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $\mathbf{a}^L - a < 0$.
11. Left topples in $\mathbf{a}$ west $\to \mathbf{a}^L B R \mathbf{c} R B \mathbf{b} + \{\{-c \mid -b\} \mid -a\}$: Right replies to $-a$, leaving $\mathbf{a}^L B R \mathbf{c} R B \mathbf{b} - a < 0$ (Lemma 2.8(2)).

Hence $E = 0$. $\square$

**Corollary 2.10 (Special Instances).**
1. *For every dyadic $a > 0$: $\mathbf{a} B R R B = \{a \;\|\; 0 \mid 0\} = \{a \;\|\; *\}$ (Theorem 2.9 with $b = c = 0$, $\mathbf{0} = \emptyset$).*
2. *$B R R B = \{0 \mid *\} = \uparrow$.* *(Direct 2-line check: Left options of $BRRB$ are $\emptyset = 0$ and $BRR = RRB = \{0 \mid -1\} = -\frac{1}{2}$ [dominated by $0$]; Right options are $B = 1$ and $BR = RB = *$ [dominated by $*$])*

---

### 2.3. Exact Polynomial Length Bound for Sparse Dyadic Strings

Arbitrary dense $D$-bit dyadics require exponential length $\Theta(\varphi^D)$ in Toppling Dominoes, so we prove an exact polynomial length bound in terms of the binary transition potential $\Phi(u)$.

**Lemma 2.11 (Exact Transition-Potential Length Bound).** *For any dyadic rational $u = (0.b_1 b_2 \dots b_D)_2 \in (0, 1)$ ($D \ge 1$, $b_D = 1$, $b_0 := 0$), define its transition potential*
$$\Phi(u) \;:=\; \big|\{0 \le i < D : b_i \ne b_{i+1}\}\big| + \mathbf{1}[b_{D-1} = 1].$$
*Then:*
1. *In Lemma 2.4's step $u \mapsto y = 2^m u - (m + 1)$ (where $m \ge 1$ is the least index with $b_m = 1$), if $m < D$ and we write $-y = (m - 1) + u'$ with $u' \in (0, 1)$, then **$\Phi(u') = \Phi(u) - 1$** identically.*
2. *For every integer $k \ge 0$ and dyadic $u \in (0, 1)$ of denominator $2^D$,*
   $$|\mathbf{k + u}| \;<\; (k + 1) \cdot (2D + 2)^{\Phi(u)}.$$
3. *For every dyadic $u = (2^a \pm X) / 2^\beta \in (0, 1)$ where $X \in \{0, 2^b, 2^b + 2^c\}$ with $a - b \ge 3$ and $b - c \ge 2$, we have $\Phi(u) \le 5$, hence $|\mathbf{k + u}| < (k + 1)(2\beta + 2)^5$.*

*Proof.*
(1) Write $u = (0.0^{m-1} 1 b_{m+1} \dots b_{D-1} 1)_2$ with $m < D$. Then $2^m u = 1 + (0.b_{m+1} \dots b_{D-1} 1)_2$, so $-y = (m + 1) - 2^m u = (m - 1) + u'$ where by two's complement
$$u' = 1 - (0.b_{m+1} \dots b_{D-1} 1)_2 = (0.\overline{b_{m+1}} \dots \overline{b_{D-1}} 1)_2$$
has length $D' = D - m \ge 1$ and bits $b'_0 = 0 = \overline{b_m}$, $b'_j = \overline{b_{m+j}}$ ($1 \le j \le D'-1$), $b'_{D'} = 1$. Let $c := |\{m \le i \le D-2 : b_i \ne b_{i+1}\}|$ be the number of transitions inside $b_m \dots b_{D-1}$ (with $c = 0$ if $D' = 1$).
- In $b_0 \dots b_D$: there is $1$ transition in $b_0 \dots b_m$ (at $b_{m-1} = 0 \to b_m = 1$), $c$ transitions in $b_m \dots b_{D-1}$, and $\mathbf{1}[b_{D-1} = 0]$ transitions at $b_{D-1} \to b_D = 1$. Hence
  $$\Phi(u) = 1 + c + \mathbf{1}[b_{D-1} = 0] + \mathbf{1}[b_{D-1} = 1] = c + 2.$$
- In $b'_0 \dots b'_{D'}$: $b'_0 \dots b'_{D'-1}$ is the bitwise complement of $b_m \dots b_{D-1}$, so it has exactly $c$ transitions; the last step $b'_{D'-1} \to b'_{D'} = 1$ has $\mathbf{1}[b'_{D'-1} = 0]$ transitions. Hence
  $$\Phi(u') = c + \mathbf{1}[b'_{D'-1} = 0] + \mathbf{1}[b'_{D'-1} = 1] = c + 1 = \Phi(u) - 1.$$

(2) Define $L(w) := |w| + 1 = \#_B(w) + \#_R(w) + 1$. Clearly $L(\overline{w}) = L(w)$, and since $f^r(w)$ adds $r(\#_R(w) + 1)$ to $|w|$, we have $L(f^r(w)) \le (r + 1) L(w)$ for all $r \ge 0$. We prove $L(\mathbf{u}) \le (2D + 2)^{\Phi(u)}$ by induction on $\Phi(u) \ge 1$.
- Base $\Phi(u) = 1$: since $m < D$ gives $\Phi(u) = c + 2 \ge 2$, we must have $m = D$, so $u = 2^{-D}$, $\mathbf{u} = f(R^D) = B(RB)^D$, and $L(\mathbf{u}) = 2D + 2 = (2D + 2)^1$.
- Step $\Phi(u) \ge 2$: then $m < D$, $\mathbf{u} = f(\overline{\mathbf{(m-1) + u'}})$ with $D' = D - m < D$ and $\Phi(u') = \Phi(u) - 1$. Therefore
  $$L(\mathbf{u}) \le 2 \cdot L(\mathbf{(m-1) + u'}) \le 2m \cdot L(\mathbf{u'}) \le 2D \cdot (2D + 2)^{\Phi(u)-1} < (2D + 2)^{\Phi(u)}.$$
Finally, $|\mathbf{k + u}| < L(f^k(\mathbf{u})) \le (k + 1) L(\mathbf{u}) \le (k + 1)(2D + 2)^{\Phi(u)}$.

(3) Inspect all five binary forms of $u = (2^a \pm X)/2^\beta$ (stripping trailing zeros to get $D \le \beta$):
- $2^a$: one `1` bit $\implies T = 1, b_{D-1} = 0 \implies \Phi = 1$.
- $2^a + 2^b$ ($a - b \ge 3$): `0...0 1 0...0 1` $\implies T = 3, b_{D-1} = 0 \implies \Phi = 3$.
- $2^a + 2^b + 2^c$ ($a - b \ge 3, b - c \ge 2$): `0...0 1 0...0 1 0...0 1` $\implies T = 5, b_{D-1} = 0 \implies \Phi = 5$.
- $2^a - 2^b$ ($a - b \ge 3$): `0...0 1...1` (at least 3 ones) $\implies T = 1, b_{D-1} = 1 \implies \Phi = 2$.
- $2^a - 2^b - 2^c$ ($a - b \ge 3, b - c \ge 2$): `0...0 1...1 0 1...1` (at least 2 ones, a `0`, at least 2 ones) $\implies T = 3, b_{D-1} = 1 \implies \Phi = 4$.
In all cases $\Phi(u) \le 5$. $\square$

---

## 3. Self-Contained Reduction Chain from `3-QBF` to `LR-Toppling Dominoes` Sums

We construct an explicit polynomial-time chain:
$$\text{3-QBF} \;\xrightarrow{\S 3.1}\; \text{Alternating (3, B2)-QBF} \;\xrightarrow{\S 3.2}\; \text{Base-4 Sparse Partition Game } (T = 4^{R+1})$$
$$\xrightarrow{\S 3.3}\; \text{Sparse Fractional Switch Game } (T = 2^{-(K+3)}) \;\xrightarrow{\S 3.4}\; \text{Disjunctive Sum of } \{B, R\}^* \text{ Rows.}$$

### 3.1. `3-QBF` $\le_p$ Alternating `(3, B2)-QBF`

Start with any `3-QBF` instance $\Phi = Q_1 z_1 \cdots Q_p z_p \, \bigwedge_{j=1}^m C_j$ where each $C_j$ is a disjunction of $1$ to $3$ literals over distinct variables (trivially delete duplicate literals and tautological clauses; empty clause $\mapsto$ fixed FALSE formula, no clauses $\mapsto$ fixed TRUE formula).

For every variable $z_i$ occurring $d_i \ge 3$ times across the clauses, replace $z_i$ by $d_i$ fresh variables $c_{i,0}, \dots, c_{i,d_i - 1}$:
- Replace the $t$-th occurrence of $z_i$ (preserving polarity) by $c_{i,t}$ ($0 \le t < d_i$).
- Replace the quantifier $Q_i z_i$ in place by $Q_i c_{i,0} \, \exists c_{i,1} \cdots \exists c_{i,d_i - 1}$.
- Append the $d_i$ implication-cycle clauses $(\bar{c}_{i,0} \lor c_{i,1}) \land (\bar{c}_{i,1} \lor c_{i,2}) \land \dots \land (\bar{c}_{i,d_i - 1} \lor c_{i,0})$.

Finally, insert unused dummy variables so quantifiers strictly alternate $\exists x_1 \forall x_2 \exists x_3 \forall x_4 \cdots \exists x_{2q-1} \forall x_{2q}$ (even count $n' = 2q$).

**Lemma 3.1.** *The resulting formula $\Phi'$ has size $O(p + m)$, is true iff $\Phi$ is true, has strictly alternating quantifiers of even length $n' = 2q$, every clause has $1$ to $3$ literals, and every variable occurs at most $3$ times total (at most $2$ times positively and at most $2$ times negatively).*

*Proof.* Each replacement variable $c_{i,t}$ appears once in the original clauses, once negatively in $(\bar{c}_{i,t} \lor c_{i,t+1})$, and once positively in $(\bar{c}_{i,t-1} \lor c_{i,t})$, giving $\le 2$ positive and $\le 2$ negative occurrences (total $3$); variables with $d_i \le 2$ also have $\le 2$ of each polarity. For logical equivalence: given any choice $v \in \{T, F\}$ for $c_{i,0}$ (whether $Q_i = \exists$ or $Q_i = \forall$), setting $c_{i,1} = \dots = c_{i,d_i - 1} = v$ satisfies all cycle clauses and gives every occurrence of $z_i$ value $v$; conversely, any assignment satisfying the directed implication cycle $c_{i,0} \to c_{i,1} \to \dots \to c_{i,d_i - 1} \to c_{i,0}$ must satisfy $c_{i,0} = c_{i,1} = \dots = c_{i,d_i - 1}$. $\square$

### 3.2. Alternating `(3, B2)-QBF` $\le_p$ Base-4 Sparse Partition Game ($T_{\text{part}} = 4^{R+1}$)

Given $\Phi'$ with $n' = 2q$ alternating variables $x_1, \dots, x_{n'}$ and $m'$ clauses $C_1, \dots, C_{m'}$ having $L' \le 3m'$ literal occurrences total, set $R := L' + m'$ and allocate base-$4$ digits $r = 1, \dots, R$: digits $1, \dots, L'$ correspond to the $L'$ literal occurrences $\ell_{i,j}$, and digits $L' + 1, \dots, L' + m'$ correspond to the $m'$ clauses $C_i$. Write $D(r) := 4^r = 2^{2r}$.

Construct an even-length sequence of $N = 2K$ pairs $(X_1, \overline{X}_1), \dots, (X_N, \overline{X}_N)$ (Left chooses from odd-indexed pairs, Right from even-indexed pairs):
1. **Variable pairs ($n' = 2q$ pairs):** For $k = 1, \dots, n'$,
   $$X_k := \sum_{\ell_{i,j} = \bar{x}_k} D(\ell_{i,j}) \quad (\text{representing } x_k = \text{TRUE}), \qquad \overline{X}_k := \sum_{\ell_{i,j} = x_k} D(\ell_{i,j}) \quad (\text{representing } x_k = \text{FALSE}).$$
   *(Choosing $x_k = \text{TRUE}$ marks all FALSE literal occurrences of $x_k$ with $1$ and leaves TRUE occurrences at $0$)*
2. **Clause pairs ($2 L'$ pairs):** For each literal occurrence $\ell_{i,j}$ of clause $C_i$, append Left's pair $(0, \, D(\ell_{i,j}) + D(C_i))$ followed by Right's dummy pair $(0, 0)$.
3. **Garbage-collection pairs ($2 L'$ pairs):** For each literal occurrence $\ell_{i,j}$, append Left's pair $(0, \, D(\ell_{i,j}))$ followed by Right's dummy pair $(0, 0)$.
4. **Single-bit base-$4$ padding pairs ($R + 1$ pairs, plus one $(0, 0)$ if needed to make $N = 2K$ even):** Append forced pairs $(4, 4)$ and $(2 \cdot 4^r, \, 2 \cdot 4^r)$ for $r = 1, \dots, R$.

Set the target to the **single power of $2$**:
$$T_{\text{part}} \;:=\; 4^{R + 1} \;=\; 2^{2R + 2}.$$

**Lemma 3.2 (Base-4 Exactness & Sparsity).**
1. *Every integer $X_i, \overline{X}_i$ is either $0$, a single power of $2$ (at most $2^{2R+1}$), or a sum $2^{2r_1} + 2^{2r_2}$ of two powers of $2$ with $1 \le r_1 < r_2 \le R$ (hence exponents differ by $\ge 2$). Also $N = 2K = O(n' + m')$.*
2. *Left has a winning strategy to make the chosen sum equal $T_{\text{part}} = 4^{R+1}$ if and only if $\Phi'$ is true.*

*Proof.*
(1) By Lemma 3.1, each literal $x_k$ or $\bar{x}_k$ occurs at most twice, so every variable pair has $\le 2$ base-$4$ digits; every clause pair has $0$ or $2$ base-$4$ digits; every garbage pair has $0$ or $1$; every padding pair is a single power of $2$ ($2^2$ or $2^{2r+1} \le 2^{2R+1}$).

(2) In any play, let $d_r$ ($1 \le r \le R$) be the sum of contributions to digit $r$ from the variable, clause, and garbage pairs. Each literal-occurrence digit receives at most $1$ from its variable pair, $1$ from its clause pair, and $1$ from its garbage pair, so $d_r \in \{0, 1, 2, 3\}$. Each clause digit receives at most $1$ from each of its $\le 3$ clause pairs, so $d_r \in \{0, 1, 2, 3\}$. Including the forced padding pairs, the final sum is
$$S \;=\; 4 + \sum_{r=1}^R (2 + d_r) \cdot 4^r.$$
We claim **$S = 4^{R+1} \iff d_1 = d_2 = \dots = d_R = 1$**:
- If $d_r = 1$ for all $r$, then $S = 4 + 3 \sum_{r=1}^R 4^r = 4 + (4^{R+1} - 4) = 4^{R+1}$.
- Conversely, suppose $S = 4^{R+1}$ and let $r_0 \in \{1, \dots, R\}$ be the smallest index with $d_{r_0} \ne 1$. Then $4 + \sum_{r=1}^{r_0 - 1} (2 + d_r) 4^r = 4^{r_0}$, so
  $$S \;\equiv\; 4^{r_0} + (2 + d_{r_0}) 4^{r_0} \;=\; (3 + d_{r_0}) 4^{r_0} \pmod{4^{r_0 + 1}}.$$
  Since $S = 4^{R+1} \equiv 0 \pmod{4^{r_0 + 1}}$, we need $3 + d_{r_0} \equiv 0 \pmod{4}$. Because $d_{r_0} \in \{0, 1, 2, 3\}$, we have $3 + d_{r_0} \in \{3, 4, 5, 6\}$, forcing $d_{r_0} = 1$, a contradiction.

Finally, for any fixed truth assignment to $x_1, \dots, x_{n'}$:
- If every clause $C_i$ has a true literal $\ell_{i, j^*}$ (which received $0$ in the variable phase), Left selects $D(\ell_{i, j^*}) + D(C_i)$ for one such $\ell_{i, j^*}$ per clause (making every clause digit $d_{C_i} = 1$ and every literal digit $\le 1$) and then uses the garbage pairs to increment every remaining $0$-valued literal digit to $1$, achieving $d_r = 1$ for all $r$.
- Conversely, if Left achieves $d_r = 1$ for all $r$, then for each clause $C_i$, $d_{C_i} = 1$ forces Left to have selected $D(\ell_{i, j^*}) + D(C_i)$ for some literal $\ell_{i, j^*}$ of $C_i$; since $d_{\ell_{i, j^*}} = 1$, that literal must have received $0$ in the variable phase, meaning $\ell_{i, j^*}$ is true.

Hence Left wins the Base-4 Sparse Partition Game iff $\Phi'$ is true. $\square$

### 3.3. Base-4 Sparse Partition Game $\le_p$ Sparse Fractional Switch Game ($T = 2^{-(K+3)}$)

Given $(X_1, \overline{X}_1), \dots, (X_{2K}, \overline{X}_{2K})$ and $T_{\text{part}} = 2^{2R+2}$ from §3.2:
Set $M := 2R + 4$ (so $T_{\text{part}} = 2^{M-2}$ and every $X_i, \overline{X}_i \le 2^{2R+1} = 2^{M-3}$) and $\beta := M + K + 1$. For each $j = 1, \dots, K$, set the ordering power $P_j := 2^{M + K - j}$ (so $P_1 = 2^{M+K-1} > \dots > P_K = 2^M$) and define:
$$y_{2j-1} := \frac{P_j + X_{2j-1}}{2^\beta}, \quad \overline{y}_{2j-1} := \frac{P_j + \overline{X}_{2j-1}}{2^\beta}, \qquad y_{2j} := \frac{P_j - X_{2j}}{2^\beta}, \quad \overline{y}_{2j} := \frac{P_j - \overline{X}_{2j}}{2^\beta},$$
$$T \;:=\; \frac{T_{\text{part}}}{2^\beta} \;=\; 2^{-(K+3)}.$$

**Lemma 3.3 (Cancellation & Strict Ordering).**
1. *For every choice $z_i \in \{y_i, \overline{y}_i\}$ ($i = 1, \dots, 2K$), we have $\frac{1}{2} > z_1 \ge z_2 > z_3 \ge z_4 > \dots > z_{2K-1} \ge z_{2K} > 0$, and the alternating sum equals*
   $$A(z_1, \dots, z_{2K}) \;=\; \sum_{i=1}^{2K} (-1)^{i-1} z_i \;=\; \frac{1}{2^\beta} \sum_{i=1}^{2K} s_i,$$
   *where $s_i \in \{X_i, \overline{X}_i\}$ are the corresponding partition choices. Thus $A(z_1, \dots, z_{2K}) = T \iff \sum_{i=1}^{2K} s_i = T_{\text{part}}$.*
2. *Every $y_i, \overline{y}_i$ satisfies $\Phi(y_i), \Phi(\overline{y}_i) \le 5$, and $T = 2^{-(K+3)}$ satisfies $\Phi(T) = 1$ and $0 < T < \frac{1}{8}$.*

*Proof.* (1) For each $j$, $X_{2j-1}, X_{2j} \in [0, 2^{M-3}]$, while $P_j \ge 2^M$, so $P_j + s_{2j-1} \ge P_j \ge P_j - s_{2j} \ge P_j - \frac{1}{8}P_j = \frac{7}{8}P_j > 0$. For $j < K$, $P_j = 2 P_{j+1}$, so $P_j - s_{2j} \ge \frac{15}{8} P_{j+1} > \frac{9}{8} P_{j+1} \ge P_{j+1} + s_{2j+1}$. Also $z_1 \le \frac{2^{M+K-1} + 2^{M-3}}{2^{M+K+1}} < \frac{1}{2}$. In the alternating sum, $(P_j + s_{2j-1}) - (P_j - s_{2j}) = s_{2j-1} + s_{2j}$, so all $P_j$'s cancel identically.
(2) Immediate from Lemma 2.11(3), since $P_j = 2^a$ has $a \ge M = 2R + 4$ while every bit of $X_i$ has exponent $\le 2R + 1 = a - 3$, and any two bits of $X_i$ have exponents differing by $\ge 2$. $\square$

---

### 3.4. Fixed Game Sum $S(\Phi)$ and Self-Contained Mean-Drop / High-Low Envelope Proof

Fix the constant integer $k := 2$. For $i = 1, \dots, N$ ($N = 2K$ even), define the high-level temperatures (spaced by $4k = 8$):
$$t_i \;:=\; (8N - 8i + 20) k, \qquad t_i^- \;:=\; t_i - 4k \;=\; (8N - 8i + 16) k.$$
Note that $t_N = 20k = 40$ and $t_1 = (8N + 12)k$. Define the canonical game sum
$$S(\Phi) \;:=\; \sum_{i=1}^N \big(G_i + \overline{G}_i\big) \;+\; \sum_{i=1}^{N-1} H_i \;+\; I \;+\; \overline{I} \;+\; \Uparrow,$$
where:
- For **odd $i \in \{1, 3, \dots, N-1\}$**:
  $$G_i := \{t_i \;\|\; -t_i + k + y_i \mid -t_i - k - y_i\}, \quad \overline{G}_i := \{t_i \;\|\; -t_i + k + \overline{y}_i \mid -t_i - k - \overline{y}_i\},$$
  $$H_i := \{0 \;\|\; -2 t_i^- \mid -2 t_i^-\} = \{0 \;\|\; -2 t_i^- + *\}.$$
- For **even $i \in \{2, 4, \dots, N\}$**:
  $$G_i := \{t_i + k + y_i \mid t_i - k - y_i \;\|\; -t_i\}, \quad \overline{G}_i := \{t_i + k + \overline{y}_i \mid t_i - k - \overline{y}_i \;\|\; -t_i\},$$
  and for even $i \le N - 2$ (omitting $H_N$):
  $$H_i := \{2 t_i^- \mid 2 t_i^- \;\|\; 0\} = \{2 t_i^- + * \;\|\; 0\}.$$
- Finale components (note the corrected $(3k, 4k)$ offsets ensuring $\tau(I^L) > k + \frac{1}{2} > \tau(\pm(k + y_1))$):
  $$I \;:=\; \{3k \mid -T \;\|\; -4k\}, \qquad \overline{I} \;:=\; \{T + 4k \;\|\; 0 \mid 0\} = \{T + 4k \;\|\; *\}.$$

Also define the lifted game sum $U(\Phi) := S(\Phi) + H_0$ where $t_0 := t_1 + 4k = (8N + 16)k$ and $H_0 := \{2 t_0 \mid 2 t_0 \;\|\; 0\} = \{2 t_0 + * \;\|\; 0\}$.

#### Explicit Mean-Drop Parameters

Every component $C$ reachable in $S(\Phi)$ or $U(\Phi)$ is assigned an explicit pair $(m(C), \tau(C)) \in \mathbb{Q} \times \mathbb{Q}_{\ge 0}$:

| Component $C$ | Mean $m(C)$ | Temperature $\tau(C)$ | Left option $C^L$ | Right option $C^R$ |
| :--- | :---: | :---: | :---: | :---: |
| Number $x \in \mathbb{D}$ | $x$ | $0$ | $x^L < x$ | $x^R > x$ |
| Infinitesimal $*, \uparrow$ | $0$ | $0$ | $0$ | $0$ or $*$ |
| Switch $\{a \mid b\}$ ($a > b$) | $\frac{a+b}{2}$ | $\frac{a-b}{2}$ | $a$ ($m+\tau, 0$) | $b$ ($m-\tau, 0$) |
| Odd $G_i$ (and $\overline{G}_i$) | $0$ | $t_i$ | $t_i$ ($m+\tau, 0$) | $-t_i \pm (k+y_i)$ ($m-\tau, k+y_i$) |
| Even $G_i$ (and $\overline{G}_i$) | $0$ | $t_i$ | $t_i \pm (k+y_i)$ ($m+\tau, k+y_i$) | $-t_i$ ($m-\tau, 0$) |
| Odd $H_i$ | $-t_i^-$ | $t_i^-$ | $0$ ($m+\tau, 0$) | $-2t_i^- + *$ ($m-\tau, 0$) |
| Even $H_i$ (and $H_0$) | $+t_i^-$ | $t_i^-$ | $2t_i^- + *$ ($m+\tau, 0$) | $0$ ($m-\tau, 0$) |
| $I = \{3k \mid -T \;\|\; -4k\}$ | $-\frac{5k + T}{4}$ | $\frac{11k - T}{4}$ | $\{3k \mid -T\}$ ($m+\tau, \frac{3k+T}{2}$) | $-4k$ ($m-\tau, 0$) |
| $\overline{I} = \{T + 4k \;\|\; *\}$ | $2k + \frac{T}{2}$ | $2k + \frac{T}{2}$ | $T + 4k$ ($m+\tau, 0$) | $*$ ($m-\tau, 0$) |

**Direct Verification of the Mean-Drop Property:** For every hot component ($\tau(C) > 0$) in the table:
$$m(C^L) = m(C) + \tau(C), \qquad m(C^R) = m(C) - \tau(C), \qquad \tau(C^L), \tau(C^R) < \tau(C),$$
and for every cold component ($\tau(C) = 0$), $m(C^L) \le m(C)$ and $m(C^R) \ge m(C)$. (Check $I$: $m(I) + \tau(I) = -\frac{5k+T}{4} + \frac{11k-T}{4} = \frac{3k-T}{2} = m(\{3k \mid -T\})$, $m(I) - \tau(I) = -4k$, and $\tau(I^L) = \frac{3k+T}{2} < \frac{11k-T}{4} = \tau(I)$ since $3T < 5k$.)

For any sum $X = \sum_j C_j$, write $M(X) := \sum_j m(C_j)$ and $T_{\max}(X) := \max_j \tau(C_j)$. A terminal state (when all hot components are gone, $T_{\max}(X) = 0$) consists solely of numbers plus finitely many copies of $*$ and $\uparrow$, so its final numerical score is $M(X)$ (and if $M(X) > 0$, Left wins; if $M(X) < 0$, Right wins).

**Lemma 3.4 (Base Mean-Temperature Bound).** *For any sum $X$ of Mean-Drop components:*
- *(A) Right moving first can guarantee a terminal state with numerical score $\le M(X)$.*
- *(C) Right moving second (Left moves first) can guarantee a terminal state with numerical score $\le M(X) + T_{\max}(X)$.*
*Symmetrically, Left moving first guarantees $\ge M(X)$, and Left moving second guarantees $\ge M(X) - T_{\max}(X)$.*

*Proof.* Combine all dyadic number summands into a single dyadic number $x_{\mathrm{num}}$ (valid since dyadic numbers add in the group of games) and induct on the sum of remaining hot moves plus the birthday (tree depth) of $x_{\mathrm{num}}$ plus the number of infinitesimal moves. Notice that for every move on $x_{\mathrm{num}}$ or an infinitesimal, $m(C^L) \le m(C)$ and $m(C^R) \ge m(C)$, strictly decreasing the induction measure.
- *Base ($T_{\max}(X) = 0$):* Only $x_{\mathrm{num}}$ and finitely many copies of $*$ and $\uparrow$ remain. Note that $*, \uparrow$ are infinitesimal: for every dyadic $x > 0$ and any finite sum $\epsilon$ of $*$ and $\uparrow$, we have $x + \epsilon > 0$ (by induction on the pair $(\operatorname{birthday}(x), \text{number of components/moves in }\epsilon)$: if $\epsilon$ is non-empty, every summand $*$ or $\uparrow$ has a Left move to $0$, so Left moving first leaves $x + \epsilon' > 0$, while if $\epsilon = 0$, $x > 0$ is already won by Left; if Right moves first in $\epsilon$, Right leaves $x + \epsilon' > 0$ with fewer infinitesimal moves, and if Right moves in $x$, Right leaves $x^R + \epsilon > 0$ since $x^R > x > 0$ has strictly smaller birthday). Symmetrically $x_{\mathrm{num}} < 0 \implies x_{\mathrm{num}} + \epsilon < 0$. Thus when $T_{\max}(X) = 0$, the terminal numerical value $M(X) = x_{\mathrm{num}}$ determines the winner whenever $M(X) \ne 0$, and neither player can improve their $M$ via a number move, so both (A) and (C) hold.
- *Step for (C) (Left moves first):* Left plays some component $C_j \to C_j^L$ (hot, infinitesimal, or $x_{\mathrm{num}}$), giving $X'$ with $M(X') \le M(X) + \tau(C_j) \le M(X) + T_{\max}(X)$ and strictly smaller induction measure. By (A) on $X'$, Right moving first in $X'$ guarantees score $\le M(X') \le M(X) + T_{\max}(X)$.
- *Step for (A) (Right moves first, $T_{\max}(X) > 0$):* Right plays a component $C^*$ of maximum temperature $\tau(C^*) = T_{\max}(X)$, giving $X'$ with $M(X') = M(X) - T_{\max}(X)$ and $T_{\max}(X') \le T_{\max}(X)$ (since $\tau((C^*)^R) < \tau(C^*)$). By (C) on $X'$, Right moving second guarantees score $\le M(X') + T_{\max}(X') \le M(X)$.
The Left-side bounds are completely symmetric. $\square$

**Lemma 3.5 (Alternating-Sum Telescoping).** *For any sorted sequence $\tau_1 \ge \tau_2 \ge \dots \ge \tau_h \ge 0$, define $A(\tau_1, \dots, \tau_h) := \sum_{r=1}^h (-1)^{r-1} \tau_r$. For every $j \in \{1, \dots, h\}$, let*
$$\Delta_j \;:=\; A(\tau_1, \dots, \tau_h) - \big(\tau_j - A(\tau_1, \dots, \widehat{\tau_j}, \dots, \tau_h)\big).$$
*Then $\Delta_1 = 0$, and for every $j \ge 2$:*
$$\Delta_j \;=\; 2 \sum_{r=1}^{\lfloor j/2 \rfloor} (\tau_{2r - 1} - \tau_{2r}) \;\ge\; 0.$$
*(In particular, if $\tau_1 > \tau_2$, then $\Delta_j \ge 2(\tau_1 - \tau_2)$ for all $j \ge 2$; if $\tau_1 = \tau_2$ and $\tau_3 > \tau_4$, then $\Delta_j \ge 2(\tau_3 - \tau_4)$ for all $j \ge 4$.)*

*Proof.* For $j = 1$, $\tau_1 - (\tau_2 - \tau_3 + \dots) = A(\tau_1, \dots, \tau_h)$, so $\Delta_1 = 0$. For $j \ge 2$, every term with index $> j$ has the same sign in both $A(\tau_1, \dots, \tau_h)$ and $-\tau_j + A(\tau_1, \dots, \widehat{\tau_j}, \dots, \tau_h)$ (since deleting $\tau_j$ shifts its parity by $1$ and the leading minus sign flips it back), so all indices $> j$ cancel. For indices $\le j$:
- If $j = 2p$ is even: $A_{\le j} = (\tau_1 - \tau_2) + \dots + (\tau_{2p-1} - \tau_{2p})$, while $\tau_{2p} - A(\tau_1, \dots, \tau_{2p-1}) = \tau_{2p} - \tau_1 + \tau_2 - \dots - \tau_{2p-1} = -A_{\le j}$, so $\Delta_{2p} = 2 A_{\le 2p} = 2 \sum_{r=1}^p (\tau_{2r-1} - \tau_{2r})$.
- If $j = 2p + 1$ is odd: $A_{\le j} = A_{\le 2p} + \tau_{2p+1}$, while $\tau_{2p+1} - A(\tau_1, \dots, \tau_{2p}) = \tau_{2p+1} - A_{\le 2p}$, so $\Delta_{2p+1} = 2 A_{\le 2p} = 2 \sum_{r=1}^p (\tau_{2r-1} - \tau_{2r})$. $\square$

**Lemma 3.6 (Exact High-Low Envelope Theorem).** *Set $T_0 := 3k$ and $T_{\mathrm{hi}} := 20k$. Call a component **high** if it is one of $G_i, \overline{G}_i, H_i, H_0$ (temperature $\ge T_{\mathrm{hi}}$; note every follower of a high component has temperature $\le k + \frac{1}{2} < T_0$), and **low** otherwise (every low component has temperature $\le \tau(I) = \frac{11k - T}{4} < T_0$). For any reachable sum $X = \mathcal{H} + \mathcal{L}$ with $h := |\mathcal{H}|$ high components sorted $\tau_1 \ge \dots \ge \tau_h \ge T_{\mathrm{hi}}$:*
- *(A$_h$) Right moving first in $X$ guarantees a terminal score $\le M(X) - A(\mathcal{H}) + \mathbf{1}[h \text{ odd}] \cdot T_0$.*
- *(C$_h$) Left moving first in $X$ can be held by Right to a terminal score $\le M(X) + A(\mathcal{H}) + \mathbf{1}[h \text{ even}] \cdot T_0$.*
*Symmetrically, Left moving first guarantees $\ge M(X) + A(\mathcal{H}) - \mathbf{1}[h \text{ odd}] \cdot T_0$, and Left moving second guarantees $\ge M(X) - A(\mathcal{H}) - \mathbf{1}[h \text{ even}] \cdot T_0$.*

*Proof.* Set $e_A(h) := \mathbf{1}[h \text{ odd}] \cdot T_0$ and $e_C(h) := \mathbf{1}[h \text{ even}] \cdot T_0$, so $e_A(h) = e_C(h-1)$ and $e_C(h) = e_A(h-1)$. We induct on the total remaining moves in $X$ (hot moves plus number birthday plus infinitesimal moves).
- *Base ($h = 0$):* $e_A(0) = 0, e_C(0) = T_0$, and $T_{\max}(\mathcal{L}) < T_0$, so (A$_0$) and (C$_0$) follow directly from Lemma 3.4.
- *Step for (A$_h$) ($h \ge 1$, Right moves first):* Right plays $C_1 \in \mathcal{H}$ ($\tau_1$), leaving $X' = \mathcal{H}' + \mathcal{L}'$ with $h - 1$ high components, $M(X') = M(X) - \tau_1$, $A(\mathcal{H}') = \tau_1 - A(\mathcal{H})$, and every component of $\mathcal{L}'$ still low ($< T_0$). By (C$_{h-1}$) on $X'$, Right guarantees score $\le M(X') + A(\mathcal{H}') + e_C(h-1) = M(X) - A(\mathcal{H}) + e_A(h)$.
- *Step for (C$_h$) ($h \ge 1$, Left moves first):*
  - *Case 1 (Left plays $C_j \in \mathcal{H}$):* Left moves to $X'$ with $h - 1$ high components and $M(X') = M(X) + \tau_j$. By (A$_{h-1}$) and Lemma 3.5, Right guarantees score
    $$\le M(X) + \tau_j - A(\mathcal{H} \setminus \{C_j\}) + e_A(h-1) = M(X) + A(\mathcal{H}) - \Delta_j + e_C(h) \le M(X) + A(\mathcal{H}) + e_C(h).$$
  - *Case 2 (Left plays a low component $C \in \mathcal{L}$):* Left moves to $X_1 = \mathcal{H} + \mathcal{L}_1$ with $M(X_1) \le M(X) + T_0$.
    - If $h$ is **odd** ($e_C(h) = 0$, $e_C(h-1) = T_0$): note $A(\mathcal{H}) = (\tau_1 - \tau_2) + \dots + (\tau_{h-2} - \tau_{h-1}) + \tau_h \ge T_{\mathrm{hi}} = 20k$. Right plays $C_1 \in \mathcal{H}$, leaving $X_2$ with $h - 1$ high components and $M(X_2) \le M(X) + T_0 - \tau_1$. By (C$_{h-1}$), Right guarantees score
      $$\le M(X) + T_0 - \tau_1 + A(\mathcal{H} \setminus \{C_1\}) + T_0 = M(X) + A(\mathcal{H}) + \big(2T_0 - 2A(\mathcal{H})\big) \le M(X) + A(\mathcal{H}) - 34k < M(X) + A(\mathcal{H}).$$
    - If $h$ is **even** ($e_C(h) = T_0$, $e_A(h) = 0$): Right moves first in $X_1$ (strictly fewer moves in $\mathcal{L}$). By (A$_h$) on $X_1$, Right guarantees score
      $$\le M(X_1) - A(\mathcal{H}) + 0 \le M(X) + T_0 - A(\mathcal{H}) \le M(X) + A(\mathcal{H}) + e_C(h).$$
The Left-side bounds are completely symmetric. $\square$

**Lemma 3.7 (Exactness of the Finale $I + \overline{I} + Z + \Uparrow$).** *Let $Z = \sum_{i=1}^{2K} \pm (k + z_i)$ where $\frac{1}{2} > z_1 \ge z_2 > \dots > z_{2K} > 0$, and let $Z_{\mathrm{alt}} := A(z_1, \dots, z_{2K}) = \sum_{i=1}^{2K} (-1)^{i-1} z_i \ge 0$. In the game $F := I + \overline{I} + Z + \Uparrow$ with **Right to move first**, Left wins if and only if $Z_{\mathrm{alt}} = T$.*

*Proof.* First observe that in any sum $x + \sum_{r=1}^m \pm w_r + \epsilon$ ($w_1 \ge \dots \ge w_m > 0$, $\epsilon \in \{0, *, \uparrow, \uparrow+*, \Uparrow, \Uparrow+*\}$), greedy largest-switch play by Left moving first guarantees final numerical score $\ge x + A(w_1, \dots, w_m)$ (by Lemma 3.5 induction: after Left takes $+w_1$ and Right takes $-w_j$, Left gets $w_1 - w_j + A(w_2, \dots, \widehat{w_j}, \dots, w_m) \ge A(w_1, \dots, w_m)$; if Right skips a switch to play in $\epsilon$ or $x$, Left takes $w_2$ and gains strictly more by Lemma 3.4), and symmetrically Right moving first guarantees $\le x - A(w_1, \dots, w_m)$. Notice also that since $2K$ is even, $A(k + z_1, \dots, k + z_{2K}) = Z_{\mathrm{alt}}$ (all $k$'s cancel).

Now analyze all opening moves for **Right** in $F = I + \overline{I} + Z + \Uparrow$:
1. **Right plays $\overline{I} \to *$:** Left plays $I \to I^L = \{3k \mid -T\}$. Now Right is to move in $\{3k \mid -T\} + Z + * + \Uparrow$:
   - If Right plays $I^L \to -T$: Left moves first in $-T + Z + * + \Uparrow$. Optimal greedy play on $Z$ yields final score $(Z_{\mathrm{alt}} - T) + * + \Uparrow$. Since $* + \Uparrow = \uparrow + (\uparrow + *) > 0$, Left wins iff $Z_{\mathrm{alt}} \ge T$.
   - If Right skips $I^L$ (playing in $Z$, $*$, $\Uparrow$, or a number): Left immediately plays $I^L \to +3k$. Note $M$ before Left's move was $\ge m(I^L) - \tau(\pm(k+z_1)) = \frac{3k-T}{2} - (k + z_1)$, so after Left plays $I^L \to +3k$, $M \ge 3k - (k + z_1) = 2k - z_1$, with $T_{\max} \le k + z_1$. By Lemma 3.4 (Left moving second on remaining switches plus infinitesimals), Left guarantees final score $\ge (2k - z_1) - (k + z_1) = k - 2z_1 > 2 - 1 = +1 > 0$ and wins.
2. **Right plays $I \to -4k$:** Left plays $\overline{I} \to T + 4k$. (If instead Left skipped $\overline{I}$, Right would play $\overline{I} \to *$, leaving $M \le -4k + (k + z_1) = -3k + z_1$ and $T_{\max} \le k + z_1$, so by Lemma 3.4 Right holds score $\le -3k + z_1 + (k + z_1) = -2k + 2z_1 < -3 < 0$.) Thus Left must play $\overline{I} \to T + 4k$, leaving Right to move in $T + Z + \Uparrow$. Optimal greedy play on $Z$ yields $(T - Z_{\mathrm{alt}}) + \Uparrow$. Since $\Uparrow > 0$, Left wins iff $Z_{\mathrm{alt}} \le T$.
3. **Right skips both $I$ and $\overline{I}$** (playing in $Z$ to $-(k + z_j)$, or in $\Uparrow$): Left immediately plays $I \to I^L = \{3k \mid -T\}$, leaving $X' = I^L + \overline{I} + Z' + \dots$ with Right to move. Check $M(X')$: before Left's move, $M(F) = \frac{3k + T}{4}$; Right's move dropped $M$ by $\le k + z_1$, and Left's move $I \to I^L$ raised $M$ by $+\tau(I) = \frac{11k - T}{4}$. Thus
   $$M(X') \ge \frac{3k + T}{4} - (k + z_1) + \frac{11k - T}{4} = \frac{10k}{4} - z_1 = \frac{5}{2}k - z_1,$$
   while $T_{\max}(X') = \tau(\overline{I}) = 2k + \frac{T}{2}$. By Lemma 3.4 (Left moving second), Left guarantees final score
   $$\ge M(X') - T_{\max}(X') \ge \left(\frac{5}{2}k - z_1\right) - \left(2k + \frac{T}{2}\right) = \frac{1}{2}k - z_1 - \frac{T}{2} > 1 - \frac{1}{2} - \frac{1}{16} = \frac{7}{16} > 0,$$
   so Left wins unconditionally.

Combining Cases 1–3: Right can win iff $Z_{\mathrm{alt}} < T$ (via Case 1) or $Z_{\mathrm{alt}} > T$ (via Case 2); hence Left wins iff $Z_{\mathrm{alt}} = T$. $\square$

**Theorem 3.8 (Exact Outcome Classes of $S(\Phi)$ and $U(\Phi)$).**
1. *In $S(\Phi)$: Right always wins moving first; Left wins moving first iff $\Phi$ is true. Hence $o(S(\Phi)) = \mathcal{N}$ if $\Phi$ is true, and $o(S(\Phi)) = \mathcal{R}$ if $\Phi$ is false.*
2. *In $U(\Phi) = S(\Phi) + H_0$: Left always wins moving first; Left wins moving second iff $\Phi$ is true. Hence $o(U(\Phi)) = \mathcal{L}$ if $\Phi$ is true, and $o(U(\Phi)) = \mathcal{N}$ if $\Phi$ is false.*

*Proof.* First compute the exact invariant $M(X) \pm A(\mathcal{H})$ at the start of every round $i \in \{1, \dots, N\}$ of the agenda (where rounds $1, \dots, i-1$ have been played normally, leaving $i - 1$ opened switches $\pm(k + z_r)$ of mean $0$ and total numeric shift $0$, plus $I + \overline{I} + \Uparrow$ with $M(\mathcal{L}) = m(I) + m(\overline{I}) = \frac{3k + T}{4} \in (\frac{3}{4}k, \frac{4}{5}k)$):
- At the start of **odd round $i$** (Left's turn): the remaining high components $\mathcal{H}_i$ are $\{G_r, \overline{G}_r\}_{r=i}^N$ and $\{H_r\}_{r=i}^{N-1}$, so $h = 3(N - i) + 2$ is **odd**. Since each pair $G_r, \overline{G}_r$ has equal temperature $t_r$ (canceling in $A(\mathcal{H}_i)$), we have
  $$A(\mathcal{H}_i) = t_i^- - t_{i+1}^- + t_{i+2}^- - \dots + t_{N-1}^- = -\sum_{r=i}^{N-1} m(H_r) = -M(\mathcal{H}_i) \ge t_{N-1}^- = 24k,$$
  so **$M(X_i) + A(\mathcal{H}_i) = M(\mathcal{L}) = \frac{3k + T}{4}$**.
- At the start of **even round $i$** (Right's turn): $h = 3(N - i) + 2$ is **even**. For $i < N$:
  $$A(\mathcal{H}_i) = t_i^- - t_{i+1}^- + \dots - t_{N-1}^- = \sum_{r=i}^{N-1} m(H_r) = +M(\mathcal{H}_i) \ge 8k$$
  (since $t_r^- - t_{r+1}^- = 8k > 0$ for each pair), so **$M(X_i) - A(\mathcal{H}_i) = M(\mathcal{L}) = \frac{3k + T}{4}$**. For $i = N$, $\mathcal{H}_N = \{G_N, \overline{G}_N\}$, $h = 2$, $A(\mathcal{H}_N) = 0$, $M(X_N) = \frac{3k + T}{4}$.

Now prove (1):
- **Right moving first in $S(\Phi) = X_1$ ($h$ odd, $A(\mathcal{H}_1) \ge 24k$):** By Lemma 3.6 (A$_h$), Right guarantees score
  $$\le M(X_1) - A(\mathcal{H}_1) + T_0 = \big(M(X_1) + A(\mathcal{H}_1)\big) - 2 A(\mathcal{H}_1) + T_0 \le k - 48k + 3k = -44k < 0,$$
  so Right always wins moving first.
- **Left moving first in $S(\Phi)$:** We prove by downward induction on $i = N, N-1, \dots, 1$ that from $X_i$ (Left to move if $i$ odd, Right to move if $i$ even), Left has a winning strategy iff Left has a winning strategy from round $i$ of the Sparse Fractional Switch Game (with already-selected switches $z_1, \dots, z_{i-1}$).
  - *Odd round $i$ (Left's turn in $X_i$, $h$ odd, $M + A = \frac{3k+T}{4}$, $e_C(h) = 0$):*
    - If Left plays any high component $C_j$ below $H_i$ ($j \ge 4$): by Lemma 3.5, $\Delta_j \ge 2(t_i^- - t_{i+1}) = 8k$; by Lemma 3.6 (A$_{h-1}$, $h-1$ even so $e_A = 0$), Right holds score $\le \frac{3k+T}{4} - 8k < -7k < 0$ (Right wins).
    - If Left plays any low component $C \in \mathcal{L}$: by Lemma 3.6 Case 2 ($h$ odd, $A \ge 24k$), Right holds score $\le \frac{3k+T}{4} + (2T_0 - 2A) \le k + 6k - 48k = -41k < 0$ (Right wins).
    - If Left plays $H_i \to 0$ before $G_i, \overline{G}_i$: now $h' = h - 1$ is even, Right is to move, and $G_i, \overline{G}_i$ are the top pair (temperature $t_i$). Right chooses whichever of $G_i, \overline{G}_i$ Right prefers (putting that switch into $Z$ and leaving $h'' = h - 2$ odd, Left to move, with unique top temperature $t_i > t_{i+1} = t_i - 8k$). If Left does not play the remaining one of $G_i, \overline{G}_i$ to $+t_i$, Left loses $\ge 2(t_i - t_{i+1}) = 16k$ (high move) or $\ge 2 T_{\mathrm{hi}} - 2 T_0 = 34k$ (low move) and loses immediately; if Left does play it, we arrive at $X_{i+1}$ with Right having chosen $z_i$ instead of Left, which is strictly no better for Left than playing $G_i$ or $\overline{G}_i$ directly.
    - If Left plays $G_i \to +t_i$ (choosing $\overline{y}_i$ for $Z$; symmetrically $\overline{G}_i$ chooses $y_i$): now $h' = h - 1$ is even, Right is to move in $X'$, with $M(X') - A(\mathcal{H}') = \frac{3k+T}{4}$, $A(\mathcal{H}') = t_i - A(\mathcal{H}_i) = (t_i - t_i^-) + (t_{i+1}^- - t_{i+2}^-) + \dots \ge 4k$, and unique top component $\overline{G}_i$ ($\tau_1 = t_i > \tau_2 = t_i^- = t_i - 4k$).
      - If Right skips $\overline{G}_i$ for any lower high component $C_j$ ($j \ge 2$): $\Delta_j \ge 2(t_i - t_i^-) = 8k$; by Left's symmetric Lemma 3.6 (B$_{h'-1}$, $e_B = T_0 = 3k$), Left guarantees score $\ge \frac{3k+T}{4} + 8k - 3k > 5k > 0$ (Left wins).
      - If Right skips $\overline{G}_i$ for any low component $C \in \mathcal{L}$: Right's move drops $M$ by $\le T_0 = 3k$, leaving $h'$ even and Left to move. By Left's symmetric Lemma 3.6 (B$_{h'}$, $h'$ even so $e_B = 0$), Left guarantees score $\ge M(X') - T_0 + A(\mathcal{H}') = (M(X') - A(\mathcal{H}')) + 2 A(\mathcal{H}') - T_0 \ge \frac{3}{4}k + 8k - 3k > 5k > 0$ (Left wins).
      - Thus Right must reply $\overline{G}_i \to -t_i \pm (k + \overline{y}_i)$ (canceling $+t_i - t_i = 0$ and adding $\pm(k + \overline{y}_i)$ to $Z$).
    - Now $h'' = h - 2$ is odd, Left is to move, with unique top component $H_i$ ($\tau_1 = t_i^- > \tau_2 = t_{i+1} = t_i^- - 4k$), $M + A = \frac{3k+T}{4}$, $A \ge 24k$.
      - If Left skips $H_i$ for a lower high component ($\Delta_j \ge 8k$) or low component ($2A - 2T_0 \ge 42k$), Right wins immediately by Lemma 3.6.
      - Thus Left must play $H_i \to 0$, arriving cleanly at $X_{i+1}$ (Right's turn, with $z_i = \overline{y}_i$ added to $Z$).
  - *Even round $i < N$ (Right's turn in $X_i$, $h$ even, $M - A = \frac{3k+T}{4}$, $A \ge 8k$):*
    By the exact mirror image of odd round $i$ (since $2 \cdot 4k = 8k > 3k + \frac{4}{5}k$, and for Right's low deviation when $h$ is even, Left's symmetric (B$_h$) gives $\ge (M - A) + 2A - T_0 \ge \frac{3}{4}k + 16k - 3k > 13k > 0$), Right must play $G_i$ or $\overline{G}_i$ (choosing $z_i \in \{y_i, \overline{y}_i\}$; playing $H_i$ early only hands the choice to Left), Left must reply on the other (any deviation loses by $\ge 8k - 3k - k = 4k > 0$), and Right must play $H_i \to 0$, arriving cleanly at $X_{i+1}$.
  - *Final even round $i = N$ (Right's turn in $X_N = G_N + \overline{G}_N + I + \overline{I} + Z_{<N} + \Uparrow$, $h = 2$, $t_N = 20k$):*
    - If Right plays $G_N \to -t_N$ (or $\overline{G}_N \to -t_N$): Left must reply on the other to $+t_N \pm (k + z_N)$ (skipping leaves $h = 1$, $t_N = 20k$, so Right plays the other too and holds score $\le \frac{3k+T}{4} - 20k + 3k < -16k < 0$), arriving at the Finale $F = I + \overline{I} + Z + \Uparrow$ with Right to move, where Left wins iff $Z_{\mathrm{alt}} = T$ by Lemma 3.7.
    - If Right skips $G_N, \overline{G}_N$ and plays a low move $C \to C^R$ first: Left plays whichever of $G_N, \overline{G}_N$ corresponds to Left's preferred choice (putting that switch into $Z$ and leaving $h = 1$, Right to move, with unique high component of temperature $t_N = 20k$). Right must reply on that remaining component to $-t_N$ (else Left plays it too and wins by $\ge 20k - 3k - k = 16k > 0$), arriving at $F^R$ (Left's turn after Right's opening move $C \to C^R$ in $F$, with Left having picked $z_N$ instead of Right), which is strictly no better for Right than choosing normally at round $N$.

Thus Left wins $S(\Phi)$ moving first iff Left wins the Sparse Fractional Switch Game iff $\Phi$ is true (Lemmas 3.1–3.3).

Now prove (2) for $U(\Phi) = S(\Phi) + H_0$ ($H_0 = \{2 t_0 + * \;\|\; 0\}$, $t_0 = t_1 + 4k$):
- At $U(\Phi)$, $h_U = h_1 + 1 = 3N$ is **even**, $m(H_0) = +t_0$, and $A(\mathcal{H}_U) = t_0 - A(\mathcal{H}_1)$. Notice $M(U) - A(\mathcal{H}_U) = M(S) + A(\mathcal{H}_1) = \frac{3k+T}{4}$. Since $N$ is even, $A(\mathcal{H}_1) = t_1^- - (t_2^- - t_3^-) - \dots - (t_{N-2}^- - t_{N-1}^-) \le t_1^-$, so $t_0 - A(\mathcal{H}_1) \ge t_0 - t_1^- = 8k$.
- **Left moving first in $U(\Phi)$:** Left plays $H_0 \to 2 t_0 + *$ (raising $M$ by $+t_0$), leaving $2 t_0 + * + S(\Phi)$ with Right to move. By Left's symmetric Lemma 3.6 (D$_{h_1}$ on $2 t_0 + * + S(\Phi)$, $h_1$ odd so $e_D = 0$):
  $$\text{score} \ge (M(S) + 2 t_0) - A(\mathcal{H}_1) = 2\big(t_0 - A(\mathcal{H}_1)\big) + \frac{3k+T}{4} \ge 16k > 0,$$
  so Left always wins moving first.
- **Right moving first in $U(\Phi)$:**
  - If Right skips $H_0$ ($\tau_1 = t_0 > \tau_2 = t_1 = t_0 - 4k$): for any lower high move ($\Delta_j \ge 8k$), Left's symmetric Lemma 3.6 (B$_{h_U-1}$, $e_B = 3k$) guarantees score $\ge (M(U) - A(\mathcal{H}_U)) + 8k - 3k > 5k > 0$; for any low move ($A(\mathcal{H}_U) = t_0 - A(\mathcal{H}_1) \ge 8k$), Left's symmetric Lemma 3.6 (B$_{h_U}$, $h_U$ even so $e_B = 0$) guarantees score $\ge (M(U) - A(\mathcal{H}_U)) + 2A(\mathcal{H}_U) - T_0 \ge 16k - 3k = 13k > 0$.
  - Thus Right must play $H_0 \to 0$, leaving $S(\Phi)$ with Left to move, which Left wins iff $\Phi$ is true by (1). $\square$

---

### 3.5. Exact Translation to a Polynomial-Size Sum of $\{B, R\}^*$ Toppling Dominoes Rows

Using integer shifts (which cancel identically against a single compensation row $R^\Sigma$) together with Theorem 2.9 and Corollary 2.10, we realize $S(\Phi)$ as an explicit disjunctive sum $\mathcal{D}(\Phi)$ of **$3N + 4$** rows in $\{B, R\}^*$:

1. For each odd $i \in \{1, 3, \dots, N-1\}$:
   - $G_i + t_i = \{2 t_i \;\|\; k + y_i \mid -(k + y_i)\} = B^{2 t_i + 1} R \, \overline{\mathbf{k + y_i}} \, R B \, \mathbf{k + y_i}$ (since $2 t_i > k + y_i > -(k + y_i)$).
   - $\overline{G}_i + t_i = B^{2 t_i + 1} R \, \overline{\mathbf{k + \overline{y}_i}} \, R B \, \mathbf{k + \overline{y}_i}$.
   - $H_i + 2 t_i^- = \{2 t_i^- \;\|\; 0 \mid 0\} = B^{2 t_i^- + 1} R R B$.
2. For each even $i \in \{2, 4, \dots, N\}$:
   - $G_i - t_i = -\big(B^{2 t_i + 1} R \, \overline{\mathbf{k + y_i}} \, R B \, \mathbf{k + y_i}\big) = R^{2 t_i + 1} B \, \mathbf{k + y_i} \, B R \, \overline{\mathbf{k + y_i}}$.
   - $\overline{G}_i - t_i = R^{2 t_i + 1} B \, \mathbf{k + \overline{y}_i} \, B R \, \overline{\mathbf{k + \overline{y}_i}}$.
   - If $i < N$: $H_i - 2 t_i^- = R^{2 t_i^- + 1} B B R$.
3. Finale rows:
   - $I = -\{4k \;\|\; T \mid -3k\} = \overline{B^{4k+1} R^{3k+2} B \, \mathbf{T}} = R^{4k+1} B^{3k+2} R \, \overline{\mathbf{T}}$ (where $\mathbf{T} = B(RB)^{K+3}$, length $2K + 7$).
   - $\overline{I} = \{T + 4k \;\|\; 0 \mid 0\} = \mathbf{T + 4k} \, B R R B$ (where $\mathbf{T + 4k} = B^{4k+1}(R B^{4k+1})^{K+3}$, length $10K + 39$).
4. Two copies of $BRRB = \uparrow$ (giving $\Uparrow$).
5. Single integer compensation row $R^\Sigma = -\Sigma$, where the net integer shift added in steps 1–2 is
   $$\Sigma \;=\; \sum_{\substack{1 \le i \le N \\ i \text{ odd}}} (2 t_i + 2 t_i^-) \;-\; \sum_{\substack{1 \le i < N \\ i \text{ even}}} (2 t_i + 2 t_i^-) \;-\; 2 t_N \;=\; 16k K + 16k(K-1) + 48k \;=\; 16k(N + 2) \;=\; 32N + 64.$$

To realize $U(\Phi) = S(\Phi) + H_0$ as a sum $\mathcal{D}_U(\Phi)$ of $3N + 6$ rows, simply append the two rows $R^{2 t_0 + 1} B B R$ (value $H_0 - 2 t_0$) and $B^{2 t_0}$ (value $+2 t_0$).

**Proof of Main Theorem.**
- *Correctness:* By Lemma 2.4, Theorem 2.9, Corollary 2.10, and congruence of canonical game equivalence under disjunctive sum, $\mathcal{D}(\Phi) = S(\Phi)$ and $\mathcal{D}_U(\Phi) = U(\Phi)$. By Theorem 3.8, $o(\mathcal{D}(\Phi)) = \mathcal{N}$ iff $\Phi$ is true (else $\mathcal{R}$), and $o(\mathcal{D}_U(\Phi)) = \mathcal{L}$ iff $\Phi$ is true (else $\mathcal{N}$). Color-complementing every row yields $\overline{\mathcal{D}(\Phi)} \in \{\mathcal{N}, \mathcal{L}\}$ and $\overline{\mathcal{D}_U(\Phi)} \in \{\mathcal{R}, \mathcal{N}\}$. Since `3-QBF` is $\mathsf{PSPACE}$-complete (and $\mathsf{co\text{-}PSPACE} = \mathsf{PSPACE}$), all decision problems (1)–(5) and outcome-class computation are $\mathsf{PSPACE}$-hard.
- *Polynomial size and time:* Given $\Phi$ of size $s = p + m$, we have $R, N, \beta = O(s)$ and $t_i, t_0, \Sigma = O(s)$. By Lemma 2.11(3) and Lemma 3.3(2), every dyadic string $\mathbf{k + y_i}, \mathbf{k + \overline{y}_i}$ has length $< 3(2\beta + 2)^5 = O(s^5)$ and is produced in $O(s^5)$ time by applying $f$ and complementation at most $\Phi(y_i) \le 5$ times (each step running in time linear in output length). The entire sum $\mathcal{D}(\Phi)$ (and $\mathcal{D}_U(\Phi)$) has $O(s)$ rows of total length $O(s^6)$, constructible in deterministic polynomial time.
- *$\mathsf{PSPACE}$ membership:* Proposition 1. $\square$
