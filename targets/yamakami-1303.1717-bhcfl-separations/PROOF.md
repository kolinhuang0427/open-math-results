# Proof: Strict Separations for $\mathrm{BH}(\mathrm{CFL})$ (`arXiv:1303.1717`, Open Problem 5, Second Sentence)

**Target:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, Section 7 Open Problem 5 `L1967–1968`; extended abstract in *Proc. SOFSEM 2014*, LNCS vol. 8327, pp. 514–525, `doi:10.1007/978-3-319-04298-5_45`).

---

## Scope & Main Result

Open Problem 5 (`L1967–1968`) poses two sentences:
1. *(Left open / out of scope)* Whether $\Sigma^{\mathrm{CFL}}_{k,e} = \Sigma^{\mathrm{CFL}}_{k,e+1}$ implies $\Sigma^{\mathrm{CFL}}_{k+1} = \Sigma^{\mathrm{CFL}}_{k+2}$ for $k \ge 2$. (By `Theorem \ref{Sigmap-k-Boolean-eq}` `L1779` and Kadin 1988, $\Sigma^{\mathrm{CFL}}_{r+1,e} = \Sigma^{\mathrm{CFL}}_{r+1,e+1}$ implies $\Sigma^{\mathrm{P}}_{r,e} = \Sigma^{\mathrm{P}}_{r,e+1}$ and hence $\mathrm{PH} = \Sigma^{\mathrm{P}}_{r+2} \cap \Pi^{\mathrm{P}}_{r+2}$, which stops one level short of $\Sigma^{\mathrm{P}}_{r+1} = \Sigma^{\mathrm{P}}_{r+2}$.)
2. *(Settled here unconditionally)* Whether $\mathrm{BH}(\mathrm{CFL}) \neq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$, $\mathrm{CFL}(\omega) \neq \mathrm{BH}(\mathrm{CFL})$, and $\mathrm{BH}(\mathrm{CFL}) \neq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$.

**Theorem 1 (Affirmative Settlement of All Three $\mathrm{BH}(\mathrm{CFL})$ Separations).**
$$\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}} \qquad \text{and} \qquad \mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})} (= \mathrm{CFL}_{btt}^{\mathrm{CFL}}).$$
Specifically:
1. Let $Sq := \{0^n 1^{n^2} \mid n \ge 1\} \subseteq \{0, 1\}^*$. Then $Sq \in (\Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}) \setminus \mathrm{BH}(\mathrm{CFL})$, separating $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ and $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$.
2. Let $Comp := \{0^n \mid n \ge 4 \text{ is composite}\} \subseteq \{0\}^*$. Then $Comp \in \mathrm{CFL}_m^{\mathrm{CFL}} \setminus \mathrm{BH}(\mathrm{CFL})$ (a unary separation of $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$).
3. $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ holds as already proved by Wotschke (`[Wot78]`, cited at `L1362`), and is cleanly witnessed by $Dup_2 := \{xx \mid x \in \{0,1\}^*\} \in \mathrm{coCFL} \subseteq \mathrm{BH}(\mathrm{CFL})$ via $Dup_2 \notin \mathrm{CFL}(\omega)$.

---

## 1. Semilinear & Unary Obstructions Against $\mathrm{BH}(\mathrm{CFL})$

Recall `L515` (Boolean operations $\CC_1 \wedge \CC_2$, $\CC_1 \vee \CC_2$, complement require the same alphabet $\Sigma$) and `Claim \ref{CFL-decomposition}` (`L1334`): every language $L \subseteq \Sigma^*$ in $\mathrm{BH}(\mathrm{CFL})$ lies in $\mathrm{CFL}_{2m} = \bigvee_{s=1}^m (\mathrm{CFL} \wedge \mathrm{coCFL})$ for some $m \ge 1$, i.e.,
$$L = \bigcup_{s=1}^m \bigl(C_s \cap (\Sigma^* \setminus D_s)\bigr)$$
for finitely many context-free languages $C_s, D_s \subseteq \Sigma^*$.

### Lemma 2 (Parikh Obstructions for $\mathrm{BH}(\mathrm{CFL})$)
1. *(Unary regularity)* Every unary language $L \subseteq \{0\}^*$ in $\mathrm{BH}(\mathrm{CFL})$ is regular. In particular, $Comp = \{0^n \mid n \ge 4 \text{ composite}\} \notin \mathrm{BH}(\mathrm{CFL})$.
2. *(Semilinearity on $0^* 1^*$)* For every $L \subseteq \{0, 1\}^*$ in $\mathrm{BH}(\mathrm{CFL})$, the exponent set $E(L) := \{(a, b) \in \mathbb{N}^2 \mid 0^a 1^b \in L\}$ is a semilinear subset of $\mathbb{N}^2$. In particular, $Sq = \{0^n 1^{n^2} \mid n \ge 1\} \notin \mathrm{BH}(\mathrm{CFL})$.

*Proof.*
1. For $\Sigma = \{0\}$, each $C_s, D_s \subseteq \{0\}^*$ in $L = \bigcup_{s=1}^m (C_s \cap (\{0\}^* \setminus D_s))$ is a unary context-free language, hence regular by Parikh's theorem. Since $\mathrm{REG}$ is closed under Boolean operations, $L \in \mathrm{REG}$. If $Comp$ were regular, its complement $\{0\}^* \setminus Comp = \{\lambda, 0\} \cup \{0^p \mid p \text{ prime}\}$ would be regular with some pumping length $P \ge 2$; choosing any prime $q > P$ and decomposing $0^q = u v w$ with $1 \le |v| \le P$ yields $u v^{q+1} w = 0^{q(1 + |v|)} \in Comp$ (`1 + |v| >= 2`), contradicting pumping. Hence $Comp \notin \mathrm{BH}(\mathrm{CFL})$.
2. For $L \subseteq \{0,1\}^*$ in $\mathrm{BH}(\mathrm{CFL})$, intersect each $C_s, D_s$ with the regular language $0^* 1^*$: $C'_s := C_s \cap 0^* 1^*$ and $D'_s := D_s \cap 0^* 1^*$ are context-free, and $L \cap 0^* 1^* = \bigcup_{s=1}^m (C'_s \cap (0^* 1^* \setminus D'_s))$. Because the Parikh map $\Psi : 0^* 1^* \to \mathbb{N}^2$ sending $0^a 1^b \mapsto (a, b)$ is a **bijection**, we have
   $$E(L) = \Psi(L \cap 0^* 1^*) = \bigcup_{s=1}^m \bigl(\Psi(C'_s) \cap (\mathbb{N}^2 \setminus \Psi(D'_s))\bigr).$$
   By Parikh's Theorem, $\Psi(C'_s)$ and $\Psi(D'_s)$ are semilinear subsets of $\mathbb{N}^2$; by the Ginsburg–Spanier theorem, semilinear subsets of $\mathbb{N}^2$ are closed under Boolean operations (they coincide with Presburger-definable sets). Thus $E(L)$ is semilinear. If $E(L) = \{(n, n^2) \mid n \ge 1\} = \bigcup_{r=1}^R L_r$ were a finite union of linear sets $L_r = \{v_r + \sum_{j=1}^{d_r} t_j p_{r,j} \mid t_j \in \mathbb{N}\}$, some $L_r$ would be infinite, hence possess a nonzero period $p = (a, b) \neq (0, 0)$ and base point $(x_0, x_0^2) \in L_r$ such that $(x_0 + t a, x_0^2 + t b) \in E(L)$ for all $t \ge 0$. Then $(x_0 + t a)^2 = x_0^2 + t b$ for all $t \ge 0$, forcing $a^2 = 0$ and $2 x_0 a = b$, so $a = b = 0$, contradiction. Hence $Sq \notin \mathrm{BH}(\mathrm{CFL})$. $\square$

---

## 2. Explicit Witnesses in $\Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ and $\mathrm{CFL}_m^{\mathrm{CFL}}$

### Lemma 3 ($Sq \in \Sigma_2^{\mathrm{CFL}}$ and $Comp \in \mathrm{CFL}_m^{\mathrm{CFL}}$)
1. $Sq = \{0^n 1^{n^2} \mid n \ge 1\} \in \mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \Sigma_2^{\mathrm{CFL}}$.
2. $Comp = \{0^n \mid n \ge 4 \text{ composite}\} \in \mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$.

*Proof.* (Both facts are outlined in `Example ex:CFL(k)` at `L631–634`; we record parity-clean explicit constructions eliminating any ambiguity about stack access or empty accepting sets.)
1. **For $Sq$:** Work over query alphabet $\Theta := \{0, 1, \#, @, \text{E}, \text{O}, \text{Y}, \text{N}\}$. Take $A_{\mathrm{sq}} := \{\text{Y}\} \cup L_{\mathrm{even}} \cup L_{\mathrm{odd}} \in \mathrm{CFL}$ where:
   - $L_{\mathrm{even}}$ accepts strings $\text{E} 0^i \# 1^{j_1} \# \cdots \# 1^{j_{2t}}$ ($t \ge 1, i \ge 2, j_s \ge 1$) such that $j_{2s-1} = j_{2s}$ for all $s \in [t]$ and $2t = i$: the NPDA pushes $0^i$, pops two $0$s before $1^{j_1}$, pushes $1^{j_1}$ on top of remaining $0$s and pops $1^{j_2}$ back to $0$s, pops two $0$s before each subsequent $1^{j_{2s+1}}$ ($s \ge 1$), and accepts after $1^{j_{2t}}$ iff the stack top is $Z_0$.
   - $L_{\mathrm{odd}}$ accepts strings $\text{O} 0^i \# 1^{j_1} \# \cdots \# 1^{j_{2t}} @ 1^{j_{2t+1}}$ ($t \ge 1, i \ge 3, j_s \ge 1$) such that $j_{2s-1} = j_{2s}$ for all $s \in [t]$ and $2t + 1 = i$: the NPDA pushes $0^i$, pops **three** $0$s before $1^{j_1}$, pairs $(j_{2s-1}, j_{2s})$ while popping two $0$s before each $j_{2s+1}$ ($s \ge 1$), requires stack top $Z_0$ upon reaching $@$ (`3 + 2(t-1) = 2t + 1 = i`), and checks $1^{j_{2t+1}} \in 1^+$.
   An $m$-reduction NPDA $N_{\mathrm{sq}}$ has a dummy accepting branch outputting $\text{N} \notin A_{\mathrm{sq}}$ (ensuring $ACC \neq \emptyset$ in linear time); on $x = 01$ it outputs $\text{Y} \in A_{\mathrm{sq}}$; on $x = 0^i 1^j$ ($i \ge 2$) it guesses either $\text{E}$ (for even $i$) or $\mathrm{O}$ (for odd $i$) and a partition $1^j = 1^{j_1} \cdots 1^{j_k}$ ($k \ge 2, j_s \ge 1$), verifies $j_1 = i$ and $j_{2s} = j_{2s+1}$ on its stack, and outputs the tagged query word. Then $f(x) \cap A_{\mathrm{sq}} \neq \emptyset \iff x \in Sq$.
2. **For $Comp$:** Use $A_{\mathrm{comp}} := \{ 1^{j_1} \# \cdots \# 1^{j_k} \mid k \ge 2,\; j_r \ge 1,\; j_{2s-1} = j_{2s}\; \forall 1 \le s \le \lfloor k/2 \rfloor \} \in \mathrm{CFL}$. On $0^n$, $N_{\mathrm{comp}}$ always has a dummy accepting branch outputting $\text{N} \notin A_{\mathrm{comp}}$; on $n \ge 4$ it nondeterministically partitions $0^n$ into $k \ge 2$ blocks of sizes $j_1, \dots, j_k \ge 2$ with $j_{2s} = j_{2s+1}$ checked on its stack, outputting $1^{j_1} \# \cdots \# 1^{j_k}$. Together $N_{\mathrm{comp}}$ and $A_{\mathrm{comp}}$ force $j_1 = \dots = j_k \ge 2$ and $k \ge 2$, accepting iff $n$ is composite. $\square$

---

### Lemma 4 ($\overline{Sq} \in \mathrm{CFL}_m^{\mathrm{CFL}_2} = \Sigma_2^{\mathrm{CFL}}$, hence $Sq \in \Pi_2^{\mathrm{CFL}}$)
The complement $\overline{Sq} = \{0,1\}^* \setminus \{0^n 1^{n^2} \mid n \ge 1\}$ belongs to $\mathrm{CFL}_m^{\mathrm{CFL}_2} = \Sigma_2^{\mathrm{CFL}}$. Consequently, $Sq \in \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$.

*Proof.* By `Proposition \ref{first-level-equal}` (`L920`), $\Sigma_2^{\mathrm{CFL}} = \mathrm{CFL}_m^{\mathrm{CFL}_2}$, where $\mathrm{CFL}_2 = \mathrm{CFL} \wedge \mathrm{coCFL}$. Over query alphabet $\Theta := \{0, 1, \#, @, \mathrm{L}, \mathrm{G}, \mathrm{E}, \mathrm{O}, \mathrm{Y}, \mathrm{N}\}$, define the oracle $A = B_1 \cap \overline{B_2} \in \mathrm{CFL}_2$ via two context-free languages $B_1, B_2 \in \mathrm{CFL}$ as follows. Every structured query word has the form
$$w = F \, 0^i \# \mathrm{mid} @ 1^r$$
with two-letter tag $F \in \{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$, $i \ge 1$, $r \ge 0$, and $\mathrm{mid} = 1^{j_1} \# \cdots \# 1^{j_k}$ ($j_s \ge 1$, or $\mathrm{mid} = \lambda$ for $F = \mathrm{L1}$). Set:
- **$B_1 \in \mathrm{CFL}$** accepts $\mathrm{Y}$ (never $\mathrm{N}$) and all properly formatted words $F 0^i \# \mathrm{mid} @ 1^r$ satisfying:
  - for $F = \mathrm{L1}$: $\mathrm{mid} = \lambda$ and **$i \ge 2$**;
  - for $F = \mathrm{LE}$: $k = 2t \ge 2$ even, $j_{2s-1} = j_{2s}$ ($\forall s \in [t]$), and **$k \le i - 1$** (push $0^i$, pop two $0$s before $j_1$ and before each $j_{2s+1}$, pair $j_{2s-1} = j_{2s}$, and require stack top `'0'` $\neq Z_0$ at `@`);
  - for $F = \mathrm{LO}$: $k = 2t + 1 \ge 1$ odd, $j_{2s-1} = j_{2s}$ ($\forall s \in [t]$), and **$k \le i - 1$** (push $0^i$, pop **two** $0$s before $j_1$—one for $j_1$ and one reserve—and two $0$s before each $j_{2s+1}$, total $2 + 2t = k + 1 \le i$);
  - for $F = \mathrm{GE}$: $k = 2t \ge 2$ even, $j_{2s-1} = j_{2s}$ ($\forall s \in [t]$), **$k = i$** (stack top $= Z_0$ at `@`), and $r \ge 1$;
  - for $F = \mathrm{GO}$: $k = 2t \ge 2$ even, $j_{2s-1} = j_{2s}$ ($\forall s \in [t]$), **$k = i - 1$** (pop **three** $0$s before $j_1$ and two $0$s before each $j_{2s+1}$, requiring stack top $= Z_0$ at `@`), and $r \ge 1$.
- **$B_2 \in \mathrm{CFL}$** accepts $\mathrm{N}$ and, on words of the form $F 0^i \# \mathrm{mid} @ 1^r$ ($i \ge 1, r \ge 0$):
  - for $F \in \{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}\}$: accepts iff **$r \ge i$** (push $0^i$, skip to `@`, pop $0^i$ against $1^r$, accept if $Z_0$ reached);
  - for $F = \mathrm{GE}$: rejects every word (so $\mathrm{GE}$-words satisfy $\overline{B_2}$);
  - for $F = \mathrm{GO}$: accepts iff **$r \le i$** (push $0^i$, skip to `@`, pop $0^i$ against $1^r$, accept if at least $0$ `0`s remain or $Z_0$ reached simultaneously with the end of $1^r$).
  Thus $\overline{B_2}$ enforces $r < i$ for $F \in \{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}\}$, is vacuous for $\mathrm{GE}$, and enforces $r > i$ for $\mathrm{GO}$.

Now construct an $m$-reduction NPDA $N$ over $\{0, 1\}$ (all branches well-behaved at $\cent, \dollar$, linear time $\le 2|x| + 4$):
- **Dummy branch:** On every $x \in \{0, 1\}^*$, $N$ has an accepting path outputting $\mathrm{N} \notin A$, ensuring $ACC_N(x) \neq \emptyset$.
- **Direct finite/stack cases:**
  - If $x \notin 0^+ 1^+$, $N$ outputs $\mathrm{Y} \in A$ in finite control.
  - If $x = 0 1^j$ with $j \ge 2$ (`i = 1, j > 1^2`), $N$ outputs $\mathrm{Y} \in A$ in finite control.
  - If $x = 0^i 1^j$ with $1 \le j < i$ (`j < i^2`), $N$ pushes $0^i$, pops $1^j$, checks stack top `'0'` $\neq Z_0$ at $\dollar$, and outputs $\mathrm{Y} \in A$.
- **Partition branch on $x = 0^i 1^j$:** $N$ nondeterministically chooses a tag $F \in \{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$:
  - For $F = \mathrm{L1}$: checks $j_1 = i$ on stack (`j >= i`), outputs $\mathrm{L1} 0^i \# @ 1^{j-i}$.
  - For $F \in \{\mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$: splits $1^j$ into $1^{j_1} \cdots 1^{j_k} 1^r$ ($k \ge 1, j_s \ge 1, r \ge 0$), verifies $j_1 = i$ and $j_{2s} = j_{2s+1}$ ($\forall 1 \le s \le \lfloor (k-1)/2 \rfloor$) on its stack, and writes $F 0^i \# 1^{j_1} \# \cdots \# 1^{j_k} @ 1^r$.

We verify $f_N(x) \cap A \neq \emptyset \iff x \notin Sq$:
- If $x \in Sq$, then $x = 0^i 1^{i^2}$ ($i \ge 1$): the direct checks fail; at $i = 1, j = 1$, $\mathrm{L1}$ requires $i \ge 2$ in $B_1$, $\mathrm{LO}$ requires $1 \le k \le i - 1 = 0$ (impossible), and every $F \in \{\mathrm{LE}, \mathrm{GE}, \mathrm{GO}\}$ requires $k = 2t \ge 2$ (with $k \le i - 1 = 0$, $k = i = 1$, or $k = i - 1 = 0$, all impossible). For $i \ge 2$, any accepting path in $A$ forces $j_1 = j_2 = \dots = j_k = i$ and $j = k i + r$: for $F \in \{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}\}$, $1 \le k \le i - 1$ and $0 \le r < i$ give $k i + r \le i^2 - 1 < i^2$; for $F = \mathrm{GE}$, $k = i$ and $r \ge 1$ give $k i + r > i^2$; for $F = \mathrm{GO}$, $k = i - 1$ and $r > i$ give $k i + r > (i-1)i + i = i^2$. Thus $f_N(0^i 1^{i^2}) \cap A = \emptyset$.
- Conversely, if $x \notin Sq$: if $x \notin 0^+ 1^+$, or $i=1, j \ge 2$, or $1 \le j < i$, then $\mathrm{Y} \in f_N(x) \cap A$. If $i \ge 2$ and $i \le j < i^2$, Euclidean division gives $j = k i + r$ with $1 \le k \le i - 1$ and $0 \le r < i$, hit by $\mathrm{L1}$ ($k=1$), $\mathrm{LE}$ (even $k \ge 2$), or $\mathrm{LO}$ (odd $k \ge 3$). If $i \ge 2$ and $j > i^2$, then $j = i^2 + r'$ ($r' \ge 1$) is hit by $\mathrm{GE}$ when $i$ is even, and $j = (i-1)i + (i + r')$ is hit by $\mathrm{GO}$ when $i \ge 3$ is odd. Hence $\overline{Sq} \in \mathrm{CFL}_m^{\mathrm{CFL}_2} = \Sigma_2^{\mathrm{CFL}}$, so $Sq \in \Pi_2^{\mathrm{CFL}}$. $\square$

---

## 3. Completing Theorem 1 ($\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$)

By `Proposition \ref{CFL(omega)-in-Pi2}` (`L1365`), $\mathrm{CFL}(\omega) \subseteq \mathrm{BH}(\mathrm{CFL})$. As already noted at `L1362`, Wotschke (`[Wot78]`) proved $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ (for instance, $Dup_2 = \{xx \mid x \in \{0,1\}^*\}$ has $\overline{Dup_2} \in \mathrm{CFL}$—an NPDA checks odd length or mismatched characters at corresponding positions $i$ and $m+i$ (recognized by a 1-way NPDA via the re-association $w = u a u' v' b z$ with $|u| = |u'|$, $|v'| = |z|$, $a \neq b$, matching `verify.py` L832–850)—so $Dup_2 \in \mathrm{coCFL} \subseteq \mathrm{CFL}_2 \subseteq \mathrm{BH}(\mathrm{CFL})$, while any $k$-intersection $\bigcap_{r=1}^k C_r$ of CFLs fails on $w = \bigl(\prod_{s=1}^{2k+1} 0^{n_s} 1^{n_s}\bigr)^2$ by the crossing-pair Bar-Hillel / Liu–Weiner argument, cf. `[LW73]`). Combining this with Lemmas 2, 3, and 4 establishes all three strict separations in Theorem 1. $\blacksquare$
