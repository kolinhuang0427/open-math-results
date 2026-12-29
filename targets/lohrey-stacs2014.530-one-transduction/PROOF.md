# Proof: One Rational Transduction Suffices in Lohrey & Zetzsche (STACS 2014), Theorem 9

**Source.** Markus Lohrey and Georg Zetzsche, *On Boolean closed full trios and rational Kripke frames*, *STACS 2014*, LIPIcs **25**, article 46, pp. 530–541 (`doi:10.4230/LIPIcs.STACS.2014.530`, **CC-BY 3.0**).

**Open Problem (§5, p. 540).**
> Another open question is whether the number of rational transductions in Theorem 9 can be reduced to 1 or 2.

**Answer.** **YES — it can be reduced to `1` rational transduction** (which is optimal, because with `0` transductions the Boolean operations applied to $L$ generate at most the four languages $\{\emptyset, L, \overline{L}, \alpha(L)^*\}$). Consequently, Theorem 14 also strengthens to a fixed **unimodal** rational Kripke frame $\mathcal{F} = (X^*, E)$.

---

## 1. Preliminaries and Conventions

Let $X = \{0, 1\}$, with empty word $\lambda$. Following VoR p. 532:
- For any language $M \subseteq X^*$, $\alpha(M) \subseteq X$ is the smallest alphabet with $M \subseteq \alpha(M)^*$, and $\overline{M} := \alpha(M)^* \setminus M$.
  Note that whenever $M$ contains at least one occurrence of `0` and at least one occurrence of `1`, we have $\alpha(M) = X$ and hence $\overline{M} = X^* \setminus M$.
- A *rational transduction* over $X^*$ is a rational subset of the monoid $X^* \times X^*$ (equivalently, recognized by a finite automaton over $X^* \times X^*$). For $R \subseteq X^* \times X^*$ and $M \subseteq X^*$,
  $$RM := \{x \in X^* \mid \exists y \in M : (x, y) \in R\}.$$
  *(Orientation check: in $(x, y) \in R$, $y$ is the input word and $x$ is the output word.)*
- Note that if $R \subseteq X^* \times X^*$ is rational and $A, B \subseteq X^*$ are regular, then $A \times B$ is rational, and both $R \cap (X^* \times B)$ (input restriction) and $R \cap (A \times X^*)$ (output restriction) are rational (by standard product automaton construction with a DFA for $B$ or $A$). Also, finite unions of rational subsets and images under monoid morphisms $X^* \times X^* \to X^* \times X^*$ are rational.

Let $g : X^* \to \{00, 01\}^*$ be the injective monoid morphism defined by $g(0) = 00$ and $g(1) = 01$. Note that $g(\lambda) = \lambda$, and for any $w \in X^*$, $g(w) \in \{00, 01\}^*$.

---

## 2. General Single-Transduction Simulation Lemma

**Lemma.** Let $X = \{0, 1\}$, and let $F = \{U_0, \dots, U_{k-1}\}$ ($k \ge 1$) be any finite set of rational transductions over $X^*$. There exists a single rational transduction $\mathcal{T} \subseteq X^* \times X^*$ such that for every non-empty language $L \subseteq X^*$ and every language $K \subseteq X^*$ obtainable from $L' := L \setminus \{110\}$ by applying transductions from $F$ and Boolean operations ($\cup, \cap$, and $X^* \setminus (\cdot)$), the language $K$ can be obtained from $L$ using only $\mathcal{T}$ and Boolean operations ($\cup, \cap, \overline{\phantom{x}}$).

*(Remark: $\mathcal{T}$ depends only on $F$, not on $L$ or $K$.)*

### 2.1 Pairwise-disjoint regular slots

Define the fixed sentinel word $s_0 := 110$, and the regular languages
$$P_{\mathrm{enc}} := 10\,\{00, 01\}^*, \qquad H_j := 1^{j+3}0\,\{00, 01\}^* \quad (0 \le j \le k + 4).$$
Also set
$$B_{\mathrm{res}} := P_{\mathrm{enc}} \cup H_{k+2} \cup H_{k+3}.$$

**Observation 1 (Disjointness and full alphabet).** Every word in $\{s_0\} \cup P_{\mathrm{enc}} \cup \bigcup_{j=0}^{k+4} H_j$ begins with $1^r 0$ for a unique integer $r \ge 1$:
- $r = 1$ for $P_{\mathrm{enc}}$;
- $r = 2$ for $\{s_0\}$;
- $r = j + 3 \in \{3, 4, \dots, k + 7\}$ for $H_j$.

Hence the $k + 7$ sets $\{s_0\}, P_{\mathrm{enc}}, H_0, H_1, \dots, H_{k+4}$ are **pairwise disjoint**. Moreover, every set among them is non-empty and every word in it contains both `0` and `1`, so every non-empty subset $A$ of any of these sets (and any superset of such an $A$) satisfies $\alpha(A) = X$ and thus $\overline{A} = X^* \setminus A$.

### 2.2 Definition of the single rational transduction $\mathcal{T}$

Define $\mathcal{T} \subseteq X^* \times X^*$ as the union of the following finitely many relations:

1. **(Seed)** $R_{\mathrm{seed}} := P_{\mathrm{enc}} \times \{s_0\}$.
2. **(Encode)** $R_{\mathrm{enc}} := \{(10\, g(y),\, y) \mid y \in X^* \setminus (\{s_0\} \cup H_{k+2})\}$.
3. **(Ingest)** $R_{\mathrm{in}} := \{(1^3 0\, z,\, 10\, z) \mid z \in \{00, 01\}^*\}$.
4. **(Shift chain)** For each $0 \le j \le k + 1$:
   $$R_{\mathrm{sh}, j} := \{(1^{j+4} 0\, z,\, 1^{j+3} 0\, z) \mid z \in \{00, 01\}^*\}.$$
5. **(Bypass shift)** $R_{\mathrm{sh}, k+2} := \{(1^{k+7} 0\, z,\, 1^{k+5} 0\, z) \mid z \in \{00, 01\}^*\}$ (maps $H_{k+2} \to H_{k+4}$, skipping $H_{k+3}$).
6. **(Reverse shift)** $R_{\mathrm{sh\_back}} := \{(1^{k+5} 0\, z,\, 1^{k+6} 0\, z) \mid z \in \{00, 01\}^*\}$ (maps $H_{k+3} \to H_{k+2}$).
7. **(Simulated operations)** For each $0 \le i \le k - 1$:
   $$R_{\mathrm{op}, i} := \{(1^3 0\, g(u),\, 1^{i+4} 0\, g(v)) \mid (u, v) \in U_i\}.$$
8. **(Decode outside $B_{\mathrm{res}}$)** $R_{\mathrm{dec}, a} := \{(x,\, 1^{k+4} 0\, g(x)) \mid x \in X^* \setminus (\{s_0\} \cup B_{\mathrm{res}})\}$.
9. **(Decode inside $B_{\mathrm{res}}$)** $R_{\mathrm{dec}, b} := \{(x,\, 1^{k+5} 0\, g(x)) \mid x \in B_{\mathrm{res}}\}$.
10. **(Re-encode $H_{k+2}$)** $R_{\mathrm{fix}} := \{(1^3 0\, g(1^{k+5} 0\, z),\, 1^{k+7} 0\, z) \mid z \in \{00, 01\}^*\}$.

**Summary table of input domains and output ranges:**

| Rule | Input $y$ lies in | Output $x$ lies in |
|---|---|---|
| $R_{\mathrm{seed}}$ | $\{s_0\}$ | $P_{\mathrm{enc}}$ |
| $R_{\mathrm{enc}}$ | $X^* \setminus (\{s_0\} \cup H_{k+2})$ | $P_{\mathrm{enc}}$ |
| $R_{\mathrm{in}}$ | $P_{\mathrm{enc}}$ | $H_0$ |
| $R_{\mathrm{sh}, j}$ ($0 \le j \le k+1$) | $H_j$ | $H_{j+1}$ |
| $R_{\mathrm{sh}, k+2}$ | $H_{k+2}$ | $H_{k+4}$ |
| $R_{\mathrm{sh\_back}}$ | $H_{k+3}$ | $H_{k+2}$ |
| $R_{\mathrm{op}, i}$ ($0 \le i \le k-1$) | $H_{i+1}$ | $H_0$ |
| $R_{\mathrm{dec}, a}$ | $H_{k+1}$ | $X^* \setminus (\{s_0\} \cup B_{\mathrm{res}})$ |
| $R_{\mathrm{dec}, b}$ | $H_{k+2}$ | $B_{\mathrm{res}}$ |
| $R_{\mathrm{fix}}$ | $H_{k+4}$ | $H_0$ |

*(Note: $R_{\mathrm{dec}, a}$ covers $H_{k+4}$ since $H_{k+4} \cap (\{s_0\} \cup B_{\mathrm{res}}) = \emptyset$; and $R_{\mathrm{fix}}$ outputs into $H_0$ since $g(1^{k+5}0\,z) \in \{00,01\}^*$.)*

**Claim 1 ($\mathcal{T}$ is rational).** Each component is a rational subset of $X^* \times X^*$:
- $R_{\mathrm{seed}} = P_{\mathrm{enc}} \times \{s_0\}$ is a Cartesian product of regular languages.
- $R_{\mathrm{enc}} = \bigl(\{(10, \lambda)\} \cdot \{(00, 0), (01, 1)\}^*\bigr) \cap \bigl(X^* \times (X^* \setminus (\{s_0\} \cup H_{k+2}))\bigr)$.
- $R_{\mathrm{in}} = \{(1^3 0, 10)\} \cdot \{(00, 00), (01, 01)\}^*$.
- $R_{\mathrm{sh}, j} = \{(1^{j+4} 0, 1^{j+3} 0)\} \cdot \{(00, 00), (01, 01)\}^*$ ($0 \le j \le k+1$).
- $R_{\mathrm{sh}, k+2} = \{(1^{k+7} 0, 1^{k+5} 0)\} \cdot \{(00, 00), (01, 01)\}^*$.
- $R_{\mathrm{sh\_back}} = \{(1^{k+5} 0, 1^{k+6} 0)\} \cdot \{(00, 00), (01, 01)\}^*$.
- $R_{\mathrm{op}, i} = \{(1^3 0, 1^{i+4} 0)\} \cdot (g \times g)(U_i)$, where $g \times g : X^* \times X^* \to X^* \times X^*$ is the monoid morphism $(u, v) \mapsto (g(u), g(v))$, preserving rationality of $U_i$.
- $R_{\mathrm{dec}, a} = \bigl(\{(\lambda, 1^{k+4} 0)\} \cdot \{(0, 00), (1, 01)\}^*\bigr) \cap \bigl((X^* \setminus (\{s_0\} \cup B_{\mathrm{res}})) \times X^*\bigr)$.
- $R_{\mathrm{dec}, b} = \bigl(\{(\lambda, 1^{k+5} 0)\} \cdot \{(0, 00), (1, 01)\}^*\bigr) \cap (B_{\mathrm{res}} \times X^*)$.
- $R_{\mathrm{fix}} = \{(1^3 0\, g(1^{k+5} 0),\, 1^{k+7} 0)\} \cdot \{(0000, 00), (0001, 01)\}^*$, because $g(00) = 0000$ and $g(01) = 0001$.

Since $\mathcal{T}$ is a finite union of these $2k + 10$ rational subsets, $\mathcal{T}$ is rational. $\square$

### 2.3 Step 1: Bootstrapping $X^*, \emptyset, \{s_0\}, P_{\mathrm{enc}}, H_0, \dots, H_{k+4}, B_{\mathrm{res}}$

Let $\mathcal{C}$ denote the smallest class of subsets of $X^*$ containing $L$ and closed under $\mathcal{T}$, $\cup$, $\cap$, and $\overline{(\cdot)}$. Recall $L \neq \emptyset$.

1. **$X^*, \emptyset \in \mathcal{C}$:** Pick any $y \in L$.
   - If $y = s_0$, then $10 \in P_{\mathrm{enc}} = R_{\mathrm{seed}}\{y\} \subseteq \mathcal{T}L$.
   - If $y = 1^{k+5} 0\, z \in H_{k+2}$, then $1^{k+7} 0\, z \in R_{\mathrm{sh}, k+2}\{y\} \subseteq \mathcal{T}L$.
   - Otherwise $y \in X^* \setminus (\{s_0\} \cup H_{k+2})$, so $10\, g(y) \in R_{\mathrm{enc}}\{y\} \subseteq \mathcal{T}L$.
   In all cases, $\mathcal{T}L$ contains a word with both `0` and `1`, so $\alpha(\mathcal{T}L) = X$ and $\overline{\mathcal{T}L} = X^* \setminus \mathcal{T}L$. Hence $X^* = \mathcal{T}L \cup \overline{\mathcal{T}L} \in \mathcal{C}$ and $\emptyset = \mathcal{T}L \cap \overline{\mathcal{T}L} \in \mathcal{C}$.

   *(Notation: for any $A, B \in \mathcal{C}$ with $\alpha(B) = X$, write $A \setminus B := A \cap \overline{B} \in \mathcal{C}$.)*

2. **$\{s_0\} \in \mathcal{C}$:** We claim $\mathcal{T}X^* = X^* \setminus \{s_0\}$.
   - *Inclusion $\subseteq$:* $R_{\mathrm{dec}, a}$ excludes $s_0$; $R_{\mathrm{dec}, b}$ outputs into $B_{\mathrm{res}} \not\ni s_0$; all other rules output into $P_{\mathrm{enc}} \cup \bigcup_{j=0}^{k+4} H_j$, which does not contain $s_0$ by Observation 1.
   - *Inclusion $\supseteq$:* Let $x \in X^* \setminus \{s_0\}$. If $x \in B_{\mathrm{res}}$, then $(x, 1^{k+5} 0\, g(x)) \in R_{\mathrm{dec}, b} \subseteq \mathcal{T}$; if $x \notin B_{\mathrm{res}}$, then $(x, 1^{k+4} 0\, g(x)) \in R_{\mathrm{dec}, a} \subseteq \mathcal{T}$. In either case $x \in \mathcal{T}X^*$.
   Since $0, 1 \in X^* \setminus \{s_0\} = \mathcal{T}X^*$, we have $\alpha(\mathcal{T}X^*) = X$, so $\{s_0\} = \overline{\mathcal{T}X^*} \in \mathcal{C}$.

3. **$P_{\mathrm{enc}} \in \mathcal{C}$:** By the table, the only rule whose input domain contains $s_0$ is $R_{\mathrm{seed}}$ ($R_{\mathrm{enc}}$ excludes $s_0$, and all other input domains lie in $P_{\mathrm{enc}} \cup \bigcup_{j=0}^{k+4} H_j$, disjoint from $\{s_0\}$). Thus
   $$P_{\mathrm{enc}} = \mathcal{T}\{s_0\} \in \mathcal{C}.$$

4. **$H_0 \in \mathcal{C}$:** The only rules whose input domains meet $P_{\mathrm{enc}}$ are $R_{\mathrm{in}}$ (mapping $P_{\mathrm{enc}}$ onto $H_0$) and $R_{\mathrm{enc}}$ (mapping into $P_{\mathrm{enc}}$). Since $H_0 \cap P_{\mathrm{enc}} = \emptyset$ and $\alpha(P_{\mathrm{enc}}) = X$,
   $$H_0 = \mathcal{T}P_{\mathrm{enc}} \setminus P_{\mathrm{enc}} \in \mathcal{C}.$$

5. **$H_1 \in \mathcal{C}$:** The only rules whose input domains meet $H_0$ are $R_{\mathrm{sh}, 0}$ (mapping $H_0$ onto $H_1$) and $R_{\mathrm{enc}}$ (mapping into $P_{\mathrm{enc}}$). Since $H_1 \cap P_{\mathrm{enc}} = \emptyset$,
   $$H_1 = \mathcal{T}H_0 \setminus P_{\mathrm{enc}} \in \mathcal{C}.$$

6. **$H_2, \dots, H_{k+1} \in \mathcal{C}$:** Inductively for $j = 1, \dots, k$, the only rules whose input domains meet $H_j$ are $R_{\mathrm{sh}, j}$ (mapping $H_j$ onto $H_{j+1}$), $R_{\mathrm{op}, j-1}$ (mapping into $H_0$), and $R_{\mathrm{enc}}$ (mapping into $P_{\mathrm{enc}}$). Since $H_{j+1} \cap (P_{\mathrm{enc}} \cup H_0) = \emptyset$ and $\alpha(P_{\mathrm{enc}} \cup H_0) = X$,
   $$H_{j+1} = \mathcal{T}H_j \setminus (P_{\mathrm{enc}} \cup H_0) \in \mathcal{C}.$$

7. **$H_{k+3} \in \mathcal{C}$:** The only rules whose input domains meet $H_{k+1}$ are $R_{\mathrm{sh}, k+1}$ (mapping $H_{k+1}$ onto $H_{k+2}$), $R_{\mathrm{dec}, a}$ (mapping $H_{k+1}$ onto $X^* \setminus (\{s_0\} \cup P_{\mathrm{enc}} \cup H_{k+2} \cup H_{k+3})$), and $R_{\mathrm{enc}}$ (mapping into $P_{\mathrm{enc}}$). Therefore
   $$\mathcal{T}H_{k+1} \cup \{s_0\} \cup P_{\mathrm{enc}} = X^* \setminus H_{k+3}.$$
   Since $0, 1 \in X^* \setminus H_{k+3}$, its alphabet is $X$, so
   $$H_{k+3} = \overline{\mathcal{T}H_{k+1} \cup \{s_0\} \cup P_{\mathrm{enc}}} \in \mathcal{C}.$$

8. **$H_{k+2}, B_{\mathrm{res}} \in \mathcal{C}$:** The only rules whose input domains meet $H_{k+3}$ are $R_{\mathrm{sh\_back}}$ (mapping $H_{k+3}$ onto $H_{k+2}$) and $R_{\mathrm{enc}}$ (mapping into $P_{\mathrm{enc}}$). Since $H_{k+2} \cap P_{\mathrm{enc}} = \emptyset$,
   $$H_{k+2} = \mathcal{T}H_{k+3} \setminus P_{\mathrm{enc}} \in \mathcal{C}, \qquad B_{\mathrm{res}} = P_{\mathrm{enc}} \cup H_{k+2} \cup H_{k+3} \in \mathcal{C}.$$

9. **$H_{k+4} \in \mathcal{C}$:** The only rules whose input domains meet $H_{k+2}$ are $R_{\mathrm{sh}, k+2}$ (mapping $H_{k+2}$ onto $H_{k+4}$) and $R_{\mathrm{dec}, b}$ (mapping $H_{k+2}$ onto $B_{\mathrm{res}}$; recall $R_{\mathrm{enc}}$ excludes $H_{k+2}$). Since $H_{k+4} \cap B_{\mathrm{res}} = \emptyset$ and $\alpha(B_{\mathrm{res}}) = X$,
   $$H_{k+4} = \mathcal{T}H_{k+2} \setminus B_{\mathrm{res}} \in \mathcal{C}.$$

### 2.4 Step 2: Encoding $L' = L \setminus \{s_0\}$ into $H_0$

For any language $M \subseteq X^*$, define its canonical encoding inside $H_0$ by
$$\widehat{M} := 1^3 0\, g(M) = \{1^3 0\, g(w) \mid w \in M\} \subseteq H_0.$$
(Since $g$ is injective, $M \mapsto \widehat{M}$ is a Boolean-algebra embedding of $\mathcal{P}(X^*)$ into $\mathcal{P}(H_0)$.)

Set $L' := L \setminus \{s_0\} = L \cap \overline{\{s_0\}} \in \mathcal{C}$, and split $L' = L_1 \cup L_2$ where
$$L_1 := L' \setminus H_{k+2} \in \mathcal{C}, \qquad L_2 := L' \cap H_{k+2} \in \mathcal{C}.$$

- **Encoding $L_1$:** Consider $\mathcal{T}L_1 \cap P_{\mathrm{enc}}$. Since $s_0 \notin L_1$ and $L_1 \cap H_{k+2} = \emptyset$, neither $R_{\mathrm{seed}}$ nor $R_{\mathrm{dec}, b}$ fires on $L_1$. Every rule except $R_{\mathrm{enc}}$ and $R_{\mathrm{dec}, a}$ outputs into $\bigcup_{j=0}^{k+4} H_j$ (disjoint from $P_{\mathrm{enc}}$), and $R_{\mathrm{dec}, a}$ outputs into $X^* \setminus (\{s_0\} \cup B_{\mathrm{res}})$ (disjoint from $P_{\mathrm{enc}} \subseteq B_{\mathrm{res}}$). Only $R_{\mathrm{enc}}$ fires on all of $L_1$ and outputs into $P_{\mathrm{enc}}$, giving
  $$A_1 := \mathcal{T}L_1 \cap P_{\mathrm{enc}} = \{10\, g(w) \mid w \in L_1\} \in \mathcal{C}.$$
  Next, the only rules whose input domains meet $P_{\mathrm{enc}}$ are $R_{\mathrm{in}}$ (mapping $A_1$ to $\widehat{L_1} \subseteq H_0$) and $R_{\mathrm{enc}}$ (outputting into $P_{\mathrm{enc}}$, disjoint from $H_0$). Hence
  $$\widehat{L_1} = \mathcal{T}A_1 \cap H_0 \in \mathcal{C}.$$

- **Encoding $L_2$:** Since $L_2 \subseteq H_{k+2}$, the only rules that fire on $L_2$ are $R_{\mathrm{sh}, k+2}$ (outputting into $H_{k+4}$) and $R_{\mathrm{dec}, b}$ (outputting into $B_{\mathrm{res}}$, disjoint from $H_{k+4}$). Hence
  $$A_2 := \mathcal{T}L_2 \cap H_{k+4} = \{1^{k+7} 0\, z \mid 1^{k+5} 0\, z \in L_2\} \in \mathcal{C}.$$
  Next, since $A_2 \subseteq H_{k+4}$, the only rules that fire on $A_2$ are $R_{\mathrm{fix}}$ (mapping $1^{k+7} 0\, z \mapsto 1^3 0\, g(1^{k+5} 0\, z) \in H_0$) and $R_{\mathrm{enc}}$ (outputting into $P_{\mathrm{enc}}$, disjoint from $H_0$). Hence
  $$\widehat{L_2} = \mathcal{T}A_2 \cap H_0 = \{1^3 0\, g(w) \mid w \in L_2\} \in \mathcal{C}.$$

Combining yields $\widehat{L'} = \widehat{L_1} \cup \widehat{L_2} \in \mathcal{C}$.

### 2.5 Step 3: Simulating $F$ and Boolean operations inside $H_0$

Suppose $M, M_1, M_2 \subseteq X^*$ satisfy $\widehat{M}, \widehat{M_1}, \widehat{M_2} \in \mathcal{C}$.

- **Shift helper:** For any $M \subseteq X^*$ and any $r \in \{0, 1, \dots, k + 2\}$, define $M^{(0)} := \widehat{M}$ and $M^{(j+1)} := \mathcal{T}M^{(j)} \cap H_{j+1}$ for $0 \le j \le r - 1$. By induction on $j$: for $0 \le j \le k + 1$, the only rule whose input domain meets $H_j$ and whose output range meets $H_{j+1}$ is $R_{\mathrm{sh}, j}$ (the other applicable rules are $R_{\mathrm{enc}}$ into $P_{\mathrm{enc}}$, $R_{\mathrm{op}, j-1}$ into $H_0$ for $1 \le j \le k$, and $R_{\mathrm{dec}, a}$ into $X^* \setminus (\{s_0\} \cup B_{\mathrm{res}})$ for $j = k + 1$, all disjoint from $H_{j+1}$ since $H_{k+2} \subseteq B_{\mathrm{res}}$). Thus
  $$M^{(r)} = \{1^{r+3} 0\, g(w) \mid w \in M\} \in \mathcal{C} \qquad \text{for every } 0 \le r \le k + 2.$$

- **Simulating $U_i$ ($0 \le i \le k - 1$):** Put $r = i + 1 \in \{1, \dots, k\}$. We have $M^{(i+1)} = \{1^{i+4} 0\, g(v) \mid v \in M\} \in \mathcal{C}$. The only rule whose input domain meets $H_{i+1}$ and whose output range meets $H_0$ is $R_{\mathrm{op}, i}$ (the others are $R_{\mathrm{sh}, i+1}$ into $H_{i+2}$ and $R_{\mathrm{enc}}$ into $P_{\mathrm{enc}}$). Because $g$ is injective, $1^{i+4} 0\, g(v)$ matches $1^{i+4} 0\, g(v')$ iff $v = v'$, so
  $$\widehat{U_i M} = \mathcal{T}M^{(i+1)} \cap H_0 \in \mathcal{C}.$$

- **Boolean operations:**
  - $\widehat{M_1 \cup M_2} = \widehat{M_1} \cup \widehat{M_2} \in \mathcal{C}$ and $\widehat{M_1 \cap M_2} = \widehat{M_1} \cap \widehat{M_2} \in \mathcal{C}$.
  - For $X^* \setminus M$: since $s_0 \notin H_0 \supseteq \widehat{M}$ and $\alpha(\{s_0\}) = X$, we have $\alpha(\widehat{M} \cup \{s_0\}) = X$ *even when $M = \emptyset$ or $M \subseteq 0^*$ or $M \subseteq 1^*$*. Hence
    $$\widehat{X^* \setminus M} = H_0 \setminus \widehat{M} = H_0 \cap \overline{\widehat{M} \cup \{s_0\}} \in \mathcal{C}.$$
  *(Moreover, if the four constant transductions $\emptyset^* \times X^*$, $\{0\}^* \times X^*$, $\{1\}^* \times X^*$, $X^* \times X^*$ belong to $F$, then $\widehat{\alpha(M)^*} \in \mathcal{C}$ for every $M \subseteq X^*$, so $\mathcal{C}$ is also closed under the encoded $\alpha$-relative complement $\widehat{\overline{M}} = \widehat{\alpha(M)^*} \cap \widehat{X^* \setminus M}$, as used in Corollary 1 below.)*

### 2.6 Step 4: Decoding $\widehat{K}$ back to $K$

By Steps 2–3 and structural induction, $\widehat{K} \in \mathcal{C}$. Using the shift helper from Step 3, we have
$$K^{(k+1)} = \{1^{k+4} 0\, g(w) \mid w \in K\} \in \mathcal{C}, \qquad K^{(k+2)} = \{1^{k+5} 0\, g(w) \mid w \in K\} \in \mathcal{C}.$$

- **Outside $\{s_0\} \cup B_{\mathrm{res}}$:** On $K^{(k+1)} \subseteq H_{k+1}$, the rules that fire are $R_{\mathrm{dec}, a}$ (outputting $K \setminus (\{s_0\} \cup B_{\mathrm{res}})$), $R_{\mathrm{sh}, k+1}$ (outputting into $H_{k+2} \subseteq B_{\mathrm{res}}$), and $R_{\mathrm{enc}}$ (outputting into $P_{\mathrm{enc}} \subseteq B_{\mathrm{res}}$). Since $\alpha(\{s_0\} \cup B_{\mathrm{res}}) = X$, intersecting with $\overline{\{s_0\} \cup B_{\mathrm{res}}}$ kills both $R_{\mathrm{sh}, k+1}$ and $R_{\mathrm{enc}}$ and leaves exactly
  $$K_a := \mathcal{T}K^{(k+1)} \cap \overline{\{s_0\} \cup B_{\mathrm{res}}} = K \setminus (\{s_0\} \cup B_{\mathrm{res}}) \in \mathcal{C}.$$

- **Inside $B_{\mathrm{res}}$:** On $K^{(k+2)} \subseteq H_{k+2}$, the only rules that fire are $R_{\mathrm{dec}, b}$ (outputting $K \cap B_{\mathrm{res}}$) and $R_{\mathrm{sh}, k+2}$ (outputting into $H_{k+4}$, disjoint from $B_{\mathrm{res}}$; recall $R_{\mathrm{enc}}$ excludes $H_{k+2}$). Hence
  $$K_b := \mathcal{T}K^{(k+2)} \cap B_{\mathrm{res}} = K \cap B_{\mathrm{res}} \in \mathcal{C}.$$

Therefore $K_a \cup K_b = K \setminus \{s_0\} \in \mathcal{C}$. Finally:
- if $s_0 \notin K$, then $K = K_a \cup K_b \in \mathcal{C}$;
- if $s_0 \in K$, then $K = K_a \cup K_b \cup \{s_0\} \in \mathcal{C}$.

In both cases, $K \in \mathcal{C}$. This completes the proof of the Lemma. $\square$

---

## 3. Resolution of §5 Open Problem 2 (Theorems 9 and 14)

### Corollary 1 (Theorem 9 with a single rational transduction)

Let $X = \{0, 1\}$. There exists a **single** rational transduction $\mathcal{T} \subseteq X^* \times X^*$ such that for every non-regular language $L \subseteq X^*$ and every language $K \in \mathrm{AH}(L)$ with $K \subseteq X^*$, $K$ can be obtained from $L$ using only $\mathcal{T}$ and Boolean operations ($\cup, \cap, \overline{\phantom{x}}$).

*Proof.* Let $R, S, T \subseteq X^* \times X^*$ be the three rational transductions provided by Theorem 9 of Lohrey & Zetzsche (`STACS.2014.530`, p. 537). Take $k = 7$ and set
$$F := \bigl\{\, R,\, S,\, T,\; \{\lambda\} \times X^*,\; \{0\}^* \times X^*,\; \{1\}^* \times X^*,\; X^* \times X^* \,\bigr\}.$$
Each element of $F$ is a rational transduction over $X^*$. Let $\mathcal{T} \subseteq X^* \times X^*$ be the single rational transduction constructed from $F$ by the Lemma in Section 2, and let $\mathcal{C}$ be the closure of $\{L\}$ under $\mathcal{T}, \cup, \cap, \overline{(\cdot)}$.

Let $L \subseteq X^*$ be any non-regular language, and set $L' := L \setminus \{110\}$. Since $L$ and $L'$ differ by at most one word:
1. $L'$ is non-regular (and in particular non-empty);
2. $\mathrm{AH}(L') = \mathrm{AH}(L)$ (an oracle for $L$ simulates an oracle for $L'$ by answering "no" on $110$, and an oracle for $L'$ simulates an oracle for $L$ by answering according to the fixed truth value of $110 \in L$).

Let $K \in \mathrm{AH}(L) = \mathrm{AH}(L')$ with $K \subseteq X^*$. By Theorem 9 applied to $L'$, $K$ can be obtained from $L'$ using $R, S, T$ and Boolean operations ($\cup, \cap, \overline{\phantom{x}}$). By Steps 1–3 of Section 2, $\mathcal{C}$ contains $\widehat{L'}$ and is closed under $\widehat{M} \mapsto \widehat{U_i M}$ for all $U_i \in F$, under $\widehat{\cup}$ and $\widehat{\cap}$, and under $\widehat{M} \mapsto \widehat{X^* \setminus M}$. Because $L' \neq \emptyset$, applying the four constant transductions $U_3, U_4, U_5, U_6 \in F$ to $\widehat{L'}$ yields $\widehat{\{\lambda\}}, \widehat{\{0\}^*}, \widehat{\{1\}^*}, \widehat{X^*} \in \mathcal{C}$. Therefore $\mathcal{C}$ is also closed under $\widehat{M} \mapsto \widehat{\overline{M}} = \widehat{\alpha(M)^*} \cap \widehat{X^* \setminus M}$ for every $M \subseteq X^*$.

By structural induction on the derivation of $K$ from $L'$, we obtain $\widehat{K} \in \mathcal{C}$. By Step 4 of Section 2, $K \in \mathcal{C}$. $\square$

*(Optimality: with $0$ transductions, Boolean operations applied to $L$ yield only subsets of $\{\emptyset, L, \overline{L}, \alpha(L)^*\}$, at most $4$ languages, which cannot contain $\mathrm{AH}(L)$. Thus $1$ is the exact minimum number of rational transductions.)*

### Corollary 2 (Theorem 14 for a unimodal rational Kripke frame)

Let $X = \{0, 1\}$. There exists a rational transduction $E \subseteq X^* \times X^*$ such that the **unimodal** rational Kripke frame $\mathcal{F} = (X^*, E)$ has the following property: for every non-regular language $U_p \subseteq X^*$ and every language $K \in \mathrm{AH}(U_p)$ with $K \subseteq X^*$, there exists a unimodal formula $\phi$ (built from $p, \neg, \land, \lor, \Diamond$) such that $K = \llbracket \phi \rrbracket_{\mathcal{K}}$, where $\mathcal{K} = (X^*, E, U_p)$.

*Proof.* Set $E := \mathcal{T}$ from Corollary 1. In the Kripke structure $\mathcal{K} = (X^*, E, U_p)$, we have $\llbracket p \rrbracket_{\mathcal{K}} = U_p$, $\llbracket \Diamond \psi \rrbracket_{\mathcal{K}} = \{v \in X^* \mid \exists u \in X^* : (v, u) \in E \land u \in \llbracket \psi \rrbracket_{\mathcal{K}}\} = \mathcal{T}\llbracket \psi \rrbracket_{\mathcal{K}}$ (matching the exact orientation of VoR p. 539), $\llbracket \psi_1 \lor \psi_2 \rrbracket_{\mathcal{K}} = \llbracket \psi_1 \rrbracket_{\mathcal{K}} \cup \llbracket \psi_2 \rrbracket_{\mathcal{K}}$, $\llbracket \psi_1 \land \psi_2 \rrbracket_{\mathcal{K}} = \llbracket \psi_1 \rrbracket_{\mathcal{K}} \cap \llbracket \psi_2 \rrbracket_{\mathcal{K}}$, and $\llbracket \neg \psi \rrbracket_{\mathcal{K}} = X^* \setminus \llbracket \psi \rrbracket_{\mathcal{K}}$. Since every complement in Section 2 is taken over a set of alphabet $X$ (where $\overline{A} = X^* \setminus A$), replacing $L$ by $p$, $\mathcal{T}$ by $\Diamond$, $\cup$ by $\lor$, $\cap$ by $\land$, and $\overline{(\cdot)}$ by $\neg$ turns the construction of $K$ in Corollary 1 directly into a unimodal formula $\phi$ with $\llbracket \phi \rrbracket_{\mathcal{K}} = K$. $\square$

*(Note: in Corollary 2, the expression for $K$ uses the fixed constant bit "$110 \in K$?" in Step 4 and the fixed subset $\alpha(M) \subseteq X$ at each $\overline{M}$ step; for Theorem 14's exact quantifier order $\forall U_p\, \forall K\, \exists \phi$, the formula $\phi$ is allowed to depend on both $U_p$ and $K$. Indeed, in Corollary 1 as well, the sequence of operations depends on both $L$ and $K$, matching Theorem 9's exact quantifier order $\forall L\, \forall K$.)*
