# Proof: Entailment in the Logic of Temporal Attribute Implications ($L_{\mathrm{ENT}}$) Is `EXPSPACE`-Complete

- **Status:** `candidate` (`scout-3`, complete self-contained proof + zero-float `verify.py`; R1 defects D1–D2 and minor items M1–M4 patched for R2 re-audit)
- **Target:** `targets/triska-1412.3633-ltai-expspace/` (`arXiv:1412.3633v2`, *Ann. Math. Artif. Intell.* **79**(4):307–335, 2017, online `2016-10-01`, `doi:10.1007/s10472-016-9526-6`; **12.0 yrs**)
- **Date:** `2026-12-21T15:21:30Z`

## Main Theorem

Fix any finite non-empty attribute set $Y$ (including the singleton $Y = \{y\}$). Recall from Triska–Vychodil (`arXiv:1412.3633v2`, `jtvv-ltai.tex` L354, L362–366, L423–431, L535–548, L1179–1181, L1610–1617):
- $\mathcal{T}_Y := \{y^i \mid y \in Y,\; i \in \mathbb{Z}\}$, with time shifts $M + j := \{y^{i+j} \mid y^i \in M\}$;
- a rule $A \Rightarrow B$ ($A, B \subseteq \mathcal{T}_Y$ finite, integer timestamps encoded in binary) holds in $M \subseteq \mathcal{T}_Y$ iff $\forall i \in \mathbb{Z},\; (A + i \subseteq M \implies B + i \subseteq M)$;
- $L_{\mathrm{ENT}} := \{\langle \Sigma, A \Rightarrow B \rangle \mid \Sigma \text{ finite theory},\; \Sigma \vdash A \Rightarrow B\}$ (equivalently $\Sigma \models A \Rightarrow B$, by completeness Theorem `\ref{th:scmpl}`).

**Theorem.** For every fixed finite non-empty attribute set $Y$ (even $|Y| = 1$), and also when $Y$ is given as part of the input, $L_{\mathrm{ENT}}$ is **`EXPSPACE`-complete** under deterministic polynomial-time many-one reductions. *(Moreover, `EXPSPACE`-hardness still holds if all timestamps in every rule of $\Sigma$ and in $A \Rightarrow B$ are restricted to non-negative integers $\mathbb{N}$.)*

*(Membership in `EXPSPACE` for fixed $Y$ is proved in `1412.3633v2` Corollary `\ref{col:expspace}`, `jtvv-ltai.tex` L1898–1911. This remains in `EXPSPACE` uniformly when $Y$ is part of the input, since the LTL$(U, S)$ translation of `th:expred` produces a formula of size polynomial in $|\Sigma| + |A| + |B|$ times $2^{O(\text{max timestamp bit-length})}$, and LTL$(U, S)$ satisfiability is in `PSPACE` uniformly in total formula size including the number of propositional variables. Below we prove `EXPSPACE`-hardness for $Y = \{y\}$, which trivially embeds into every finite non-empty $Y$ by choosing one distinguished attribute $y \in Y$ and ignoring the rest.)*

---

## Proof of `EXPSPACE`-Hardness (for $Y = \{y\}$)

### 1. Least-Model Reformulation

Let $\Sigma$ be a finite theory over $Y = \{y\}$, and identify $y^z$ with the integer $z \in \mathbb{Z}$. Define the immediate-consequence operator $T_\Sigma : 2^{\mathbb{Z}} \to 2^{\mathbb{Z}}$ by:
$$T_\Sigma(M) := M \;\cup\; \bigcup_{(A_r \Rightarrow B_r) \in \Sigma} \;\bigcup_{\substack{k \in \mathbb{Z} \\ A_r + k \subseteq M}} (B_r + k).$$
Because every rule antecedent $A_r$ is finite, $T_\Sigma$ is monotone and $\omega$-continuous, so $M^* := \bigcup_{s=0}^\infty T_\Sigma^s(A)$ is the unique least model of $\Sigma$ containing $A$ (Theorems `\ref{th:semclos}` and `\ref{th:clos}`, giving $[A]_\Sigma = A_\Sigma^\omega$). Consequently:
$$\Sigma \models (A \Rightarrow B) \iff \forall M \in \mathrm{Mod}(\Sigma),\; (A \subseteq M \implies B \subseteq M) \iff B \subseteq M^*.$$
*(Proof of the first `⟺`: by shift-invariance of $\mathrm{Mod}(\Sigma)$, $A + i \subseteq M \implies B + i \subseteq M$ holds iff $A \subseteq M - i \implies B \subseteq M - i$.)*

### 2. Fixed `EXPSPACE`-Complete Turing Machine & Input Padding

Let $L \in \mathsf{EXPSPACE}$ be any language, and let $M = (Q, \Sigma_0, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ be a deterministic single-tape Turing machine deciding $L$ in space at most $2^{p(|x|)}$ on input $x \in \Sigma_0^*$ (WLOG using a one-way infinite tape $\{0, 1, \dots\}$ and never attempting to move left from cell $0$; blank symbol $\sqcup \in \Gamma \setminus \Sigma_0$; deterministic transition function $\delta : Q \times \Gamma \to Q \times \Gamma \times \{L, R, S\}$, where $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ stay put: $\delta(q, a) = (q, a, S)$ for $q \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$). Assume $p$ is a polynomial computable in polynomial time.

Given an input $x \in \Sigma_0^*$, set $n := \max(2,\, p(|x|) + 1)$ (so $n = \mathrm{poly}(|x|)$ and $2^n \ge \max(|x|, 1) + 2$, since we may assume $p(|x|) \ge |x|$). We simulate $M$ on the fixed tape segment $\{0, 1, \dots, 2^n - 1\}$:
- At time $t = 0$: head is at cell $0$ in state $q_0$; if $|x| \ge 1$, cells $0, \dots, |x| - 1$ hold $x_0, \dots, x_{|x|-1}$ and cells $|x|, \dots, 2^n - 1$ hold $\sqcup$; if $x = \varepsilon$, cell $0$ holds $\sqcup$ and cells $1, \dots, 2^n - 1$ hold $\sqcup$.
- Whenever $M$ attempts to move left from cell $0$ or right from cell $2^n - 1$, we transition to $q_{\mathrm{rej}}$ (since $M$ decides $L$ in space $2^{p(|x|)} < 2^n$, it never needs to leave $\{0, \dots, 2^n - 1\}$).
- Define the finite cell-symbol alphabet $S := \Gamma \cup (Q \times \Gamma) \cup \{\mathrm{Border}\}$. Let $r_0$ be the smallest positive even integer such that $\binom{r_0}{r_0 / 2} \ge |S|$ (a constant independent of $x$!), and fix an injective assignment $s \mapsto C(s) \subseteq \{0, \dots, r_0 - 1\}$ of distinct subsets of exact size $h := r_0 / 2$.

### 3. Self-Synchronizing Single-Attribute Cell Encoding

Set the cell slot width and row stride (both polynomial in bit-length, namely $n + O(\log n)$ bits!):
$$W_{\mathrm{cell}} := 2r_0 + 2n + 8, \qquad W := 2^n + 1, \qquad W_{\mathrm{row}} := W \cdot W_{\mathrm{cell}}.$$
Reserve the following offsets inside each slot $[0, W_{\mathrm{cell}} - 1]$:
- **Anchor:** $\{0, 1\}$ (the **only** pair of adjacent integers in the entire encoding!);
- **Symbol bits:** $3 + 2j$ for $j \in \{0, \dots, r_0 - 1\}$ (occupying $[3, 2r_0 + 1]$);
- **Accept lane:** $\mathrm{acc} := 2r_0 + 3$;
- **Blank-doubling lane:** $d_r := 2r_0 + 5 + 2r$ for $r \in \{0, \dots, n - 1\}$ (occupying $[2r_0 + 5, 2r_0 + 2n + 3]$).

Notice that every element in $\{3 + 2j\} \cup \{\mathrm{acc}\} \cup \{d_r\}$ is **odd**, lies in $[3, W_{\mathrm{cell}} - 5]$, and is separated from every other element (and from $\{0, 1\}$ and $W_{\mathrm{cell}}$) by distance at least **$2$**!

For each symbol $s \in S$, define its slot pattern:
$$P(s) := \{0, 1\} \;\cup\; \{3 + 2j : j \in C(s)\}.$$
Call a subset $N \subseteq \mathbb{Z}$ **slot-structured** if every element $z \in N$ belongs to $c \cdot W_{\mathrm{cell}} + (\{0, 1\} \cup \{3 + 2j : 0 \le j < r_0\} \cup \{\mathrm{acc}\} \cup \{d_r : 0 \le r < n\})$ for some $c \in \mathbb{Z}$, and for each $c \in \mathbb{Z}$, **either**
$$N \cap \bigl(c W_{\mathrm{cell}} + \{3 + 2j : 0 \le j < r_0\}\bigr) = \emptyset,$$
**or** there exists a (necessarily unique, since $|C(s)| = r_0 / 2 \ge 1$ and $C$ is injective) symbol $s_c \in S$ such that
$$N \cap \bigl(c W_{\mathrm{cell}} + \{3 + 2j : 0 \le j < r_0\}\bigr) = \{c W_{\mathrm{cell}} + 3 + 2j : j \in C(s_c)\}.$$

**Lemma (Synchronizing Antichain Lemma).** Let $N \subseteq \mathbb{Z}$ be slot-structured.
1. For any $k \in \mathbb{Z}$, $\{k, k + 1\} \subseteq N \implies k = c \cdot W_{\mathrm{cell}}$ for some $c \in \mathbb{Z}$.
2. For any $k \in \mathbb{Z}$ and any $s \in S$, $P(s) + k \subseteq N \implies k = c \cdot W_{\mathrm{cell}}$ for some $c \in \mathbb{Z}$ whose symbol-bit intersection is non-empty (so $s_c \in S$ is uniquely defined), and $s = s_c$.

*Proof.* (1) Every offset outside $\{0, 1\}$ is odd and lies in $[3, W_{\mathrm{cell}} - 5]$, so its distance to every other element of $N$ (in the same slot or any neighboring slot) is at least $2$. Hence any adjacent pair $\{k, k + 1\} \subseteq N$ must equal $\{c W_{\mathrm{cell}}, c W_{\mathrm{cell}} + 1\}$ for some $c \in \mathbb{Z}$. (2) Since $\{0, 1\} \subseteq P(s)$, part (1) forces $k = c W_{\mathrm{cell}}$. Then $\{c W_{\mathrm{cell}} + 3 + 2j : j \in C(s)\} \subseteq N \cap (c W_{\mathrm{cell}} + \{3 + 2j : 0 \le j < r_0\})$. Because $|C(s)| = r_0 / 2 \ge 1$, this intersection is non-empty, so by slot-structuredness it equals $\{c W_{\mathrm{cell}} + 3 + 2j : j \in C(s_c)\}$ for a unique $s_c \in S$. Thus $C(s) \subseteq C(s_c)$; since $|C(s)| = |C(s_c)| = r_0 / 2$, we obtain $C(s) = C(s_c)$, and injectivity of $C$ yields $s = s_c$. $\square$

### 4. The Reduction $\langle \Sigma, A \Rightarrow B \rangle$

We index the space-time grid $(t, i) \in \mathbb{N} \times \{0, \dots, 2^n\}$ by cell numbers $c(t, i) := t W + i$ (note that cell $c(t, 2^n) = (t + 1) W - 1$ simultaneously serves as the left border $(t + 1, -1)$ of row $t + 1$!).

Define the finite rule set $\Sigma$ (size $O(|Q||\Gamma|^3 + n)$, binary integer timestamps in $[-W_{\mathrm{row}} - W_{\mathrm{cell}},\, W_{\mathrm{row}}]$):
1. **Binary-doubling blank rules** (for $r = 1, \dots, n - 1$, plus base $r = 0$):
   $$\{0, 1, d_r\} \;\Rightarrow\; \{d_{r-1},\; 2^{r-1} W_{\mathrm{cell}},\; 2^{r-1} W_{\mathrm{cell}} + 1,\; 2^{r-1} W_{\mathrm{cell}} + d_{r-1}\},$$
   $$\{0, 1, d_0\} \;\Rightarrow\; P(\sqcup).$$
2. **Border propagation rule:**
   $$(P(\mathrm{Border}) - W_{\mathrm{row}}) \;\Rightarrow\; P(\mathrm{Border}).$$
3. **Local TM transition rules:** For every triple $(\alpha, \beta, \gamma) \in S^3$ with $\beta \neq \mathrm{Border}$ and at most one element in $Q \times \Gamma$, let $\beta' := \delta_{\mathrm{loc}}(\alpha, \beta, \gamma) \in \Gamma \cup (Q \times \Gamma)$ be the unique resulting cell symbol at $(t + 1, i)$:
   - if $\alpha, \beta, \gamma \in \Gamma \cup \{\mathrm{Border}\}$: $\beta' = \beta$;
   - if $\beta = (q, a)$ and $\delta(q, a) = (q', b, d)$: $\beta' = (q', b)$ if $d = S$; $\beta' = (q_{\mathrm{rej}}, b)$ if ($d = L$ and $\alpha = \mathrm{Border}$) or ($d = R$ and $\gamma = \mathrm{Border}$); $\beta' = b$ otherwise;
   - if $\alpha = (q, a)$ with $\delta(q, a) = (q', b, R)$ and $\beta \in \Gamma$: $\beta' = (q', \beta)$;
   - if $\gamma = (q, a)$ with $\delta(q, a) = (q', b, L)$ and $\beta \in \Gamma$: $\beta' = (q', \beta)$;
   - in all remaining cases where $\alpha$ or $\gamma$ is in $Q \times \Gamma$ (head stays or moves away from cell $i$): $\beta' = \beta$.
   Add the rule:
   $$(P(\alpha) - W_{\mathrm{row}} - W_{\mathrm{cell}}) \;\cup\; (P(\beta) - W_{\mathrm{row}}) \;\cup\; (P(\gamma) - W_{\mathrm{row}} + W_{\mathrm{cell}}) \;\Rightarrow\; P(\beta').$$
4. **Accept trigger rules** (for every $a \in \Gamma$):
   $$P((q_{\mathrm{acc}}, a)) \;\Rightarrow\; \{\mathrm{acc}\}.$$
5. **Accept propagation rule:**
   $$\{0, 1, \mathrm{acc}\} \;\Rightarrow\; \{\mathrm{acc} - W_{\mathrm{cell}}\}.$$

Define the query $A \Rightarrow B$:
- Put $m := \max(|x|, 1)$ and let $s_0, \dots, s_{m-1} \in S$ be the initial symbols at cells $0, \dots, m - 1$: $s_0 := (q_0, x_0)$ (or $(q_0, \sqcup)$ if $x = \varepsilon$) and $s_i := x_i$ for $1 \le i < |x|$.
- Decompose the blank count $2^n - m \in [2, 2^n - 1]$ uniquely in binary as $2^n - m = \sum_{r \in J} 2^r$ ($J \subseteq \{0, \dots, n - 1\}$), partitioning $\{m, m + 1, \dots, 2^n - 1\}$ into disjoint intervals $[c_r, c_r + 2^r - 1]$ ($r \in J$).
- Set:
  $$A := (P(\mathrm{Border}) - W_{\mathrm{cell}}) \;\cup\; (P(\mathrm{Border}) + 2^n W_{\mathrm{cell}}) \;\cup\; \bigcup_{i=0}^{m-1} (P(s_i) + i W_{\mathrm{cell}}) \;\cup\; \bigcup_{r \in J} \bigl(\{0, 1, d_r\} + c_r W_{\mathrm{cell}}\bigr),$$
  $$B := \{\mathrm{acc}\}.$$

Clearly $\langle \Sigma, A \Rightarrow B \rangle$ has bit-size $O((|x| + n)(n + \log n)) = \mathrm{poly}(|x|)$ (since $O(n)$ doubling rules and $O(|Q||\Gamma|^3)$ constant-size transition rules each use timestamps of $n + O(\log n)$ bits, and $A$ contains $O(|x| + n)$ timestamps) and is constructed in deterministic polynomial time. *(Remark: To make all timestamps in every individual rule non-negative, simply shift both sides of each rule $A_r \Rightarrow B_r \in \Sigma$ by $+W_{\mathrm{row}} + W_{\mathrm{cell}}$, which preserves $M \models (A_r \Rightarrow B_r)$ identically by Definition `def:sem`, and shift $A, B$ by $+W_{\mathrm{cell}}$!)*

### 5. Exact Correctness ($x \in L \iff \mathrm{acc} \in M^*$)

Define the exact intended space-time configuration set $N_{\mathrm{intended}} \subseteq \mathbb{Z}$ as follows. Let $(s_{t, i})_{t \ge 0,\, 0 \le i < 2^n}$ be the unique deterministic space-time diagram of $M$ on input $x$ (within $\{0, \dots, 2^n - 1\}$), and set $s_{t, 2^n} := \mathrm{Border}$ for all $t \ge 0$ plus $s_{-1, 2^n} := \mathrm{Border}$ (at cell $c = -1$). Define:
- $N_{\mathrm{tape}} := \bigl(P(\mathrm{Border}) - W_{\mathrm{cell}}\bigr) \cup \bigcup_{t \ge 0} \bigcup_{i = 0}^{2^n} \bigl(P(s_{t, i}) + c(t, i) W_{\mathrm{cell}}\bigr)$;
- $N_{\mathrm{doub}} := \bigcup_{r \in J} \bigcup_{q = 0}^{r} \bigcup_{\ell = 0}^{2^{r-q} - 1} \{c_r W_{\mathrm{cell}} + \ell \cdot 2^q W_{\mathrm{cell}} + d_q\}$ (all intermediate doubling marks strictly inside $\{m, \dots, 2^n - 1\}$);
- $N_{\mathrm{acc}} := \emptyset$ if $M$ never reaches $q_{\mathrm{acc}}$; otherwise, set $N_{\mathrm{acc}} := \{c W_{\mathrm{cell}} + \mathrm{acc} : c \in \mathbb{Z},\; c \ge -2\}$.

Set $N_{\mathrm{intended}} := N_{\mathrm{tape}} \cup N_{\mathrm{doub}} \cup N_{\mathrm{acc}}$.

**Claim 1 ($N_{\mathrm{intended}}$ is slot-structured and models $\Sigma$ with $A \subseteq N_{\mathrm{intended}}$).**
- *Slot-structured:* Immediate by construction: each $c \ge -1$ has exact symbol-bit set $\{c W_{\mathrm{cell}} + 3 + 2j : j \in C(s_c)\}$ for a unique $s_c \in S$; every slot $c \le -2$ has empty symbol-bit set (and carries no anchor $\{0, 1\}$ and no doubling bit; slot $c = -2$ receives only $(-2) W_{\mathrm{cell}} + \mathrm{acc}$, and only when $M$ accepts); and no slot $c \le -3$ receives any element.
- *$A \subseteq N_{\mathrm{intended}}$:* Immediate, since $s_{0, i} = s_i$ for $0 \le i < m$, $s_{0, i} = \sqcup$ for $m \le i < 2^n$, $s_{0, 2^n} = s_{-1, 2^n} = \mathrm{Border}$, and $c_r W_{\mathrm{cell}} + d_r \in N_{\mathrm{doub}}$ for all $r \in J$.
- *$N_{\mathrm{intended}} \models \Sigma$:* Check every rule class at an arbitrary shift $k \in \mathbb{Z}$ using the Synchronizing Antichain Lemma (so every rule requires $k = c W_{\mathrm{cell}}$ for some $c \in \{-1\} \cup \mathbb{N}$!):
  1. *Doubling rules:* If $\{0, 1, d_r\} + k \subseteq N_{\mathrm{intended}}$, then $k = c W_{\mathrm{cell}}$ with $c = c_{r'} + \ell \cdot 2^r \in \{m, \dots, 2^n - 1\}$ for some $r' \in J$ with $0 \le r \le r'$ and interval index $0 \le \ell < 2^{r' - r}$. For $r \ge 1$, the two sub-intervals start at $c$ and $c + 2^{r-1}$, both inside $\{m, \dots, 2^n - 1\}$, so the consequent lies in $N_{\mathrm{doub}} \cup N_{\mathrm{tape}}$. For $r = 0$, $c \in \{m, \dots, 2^n - 1\}$ has $s_{0, c} = \sqcup$, so $P(\sqcup) + c W_{\mathrm{cell}} \subseteq N_{\mathrm{tape}}$.
  2. *Border rule:* If $P(\mathrm{Border}) - W_{\mathrm{row}} + k \subseteq N_{\mathrm{intended}}$, then $k - W_{\mathrm{row}} = c' W_{\mathrm{cell}}$ with $s_{c'} = \mathrm{Border}$, i.e., $c' = -1$ or $c' = t W + 2^n$. Then $c = c' + W$ equals $2^n = c(0, 2^n)$ or $(t + 1) W + 2^n = c(t + 1, 2^n)$, both having $s_c = \mathrm{Border}$, so $P(\mathrm{Border}) + k \subseteq N_{\mathrm{tape}}$.
  3. *Transition rules:* If the antecedent matches at $k = c W_{\mathrm{cell}}$, then $c - W - 1, c - W, c - W + 1$ must all be $\ge -1$ (so $c \ge W$, i.e., $c = c(t + 1, i)$ for some $t \ge 0$ and $0 \le i \le 2^n$), with unique symbols $(\alpha, \beta, \gamma) = (s_{c-W-1}, s_{c-W}, s_{c-W+1})$. Since $\beta \neq \mathrm{Border}$, we cannot have $i = 2^n$ (because $s_{t, 2^n} = \mathrm{Border}$); thus $0 \le i < 2^n$. Moreover, $s_{c-W-1}$ equals $\mathrm{Border}$ if $i = 0$ (since $c(0, -1) = -1$ and $c(t, -1) = c(t - 1, 2^n)$) and $s_{t, i-1}$ if $i \ge 1$; $s_{c-W+1}$ equals $s_{t, i+1}$ (with $s_{t, 2^n} = \mathrm{Border}$). By definition of $\delta_{\mathrm{loc}}$, $\beta' = s_{t+1, i}$, so $P(\beta') + k \subseteq N_{\mathrm{tape}}$.
  4. *Accept trigger:* If $P((q_{\mathrm{acc}}, a)) + k \subseteq N_{\mathrm{intended}}$, then $k = c W_{\mathrm{cell}}$ with $s_c = (q_{\mathrm{acc}}, a)$ (so $M$ accepts and $c \ge 0$), hence $c W_{\mathrm{cell}} + \mathrm{acc} \in N_{\mathrm{acc}}$.
  5. *Accept propagation:* If $\{0, 1, \mathrm{acc}\} + k \subseteq N_{\mathrm{intended}}$, then $M$ accepts (since $N_{\mathrm{acc}} \neq \emptyset$) and $k = c W_{\mathrm{cell}}$ with $c \ge -1$ (slot $c = -2$ carries no anchor $\{0, 1\}$, so the rule cannot fire at $c = -2$), and hence $(c - 1) W_{\mathrm{cell}} + \mathrm{acc} \in N_{\mathrm{acc}}$ (since $c - 1 \ge -2$).

**Claim 2 ($N_{\mathrm{intended}} \subseteq M^*$ whenever $M$ accepts; and $N_{\mathrm{tape}} \cup N_{\mathrm{doub}} \subseteq M^*$ always).**
- By induction on $r = n - 1, \dots, 0$, repeated application of the doubling rules derives $N_{\mathrm{doub}}$ and $P(\sqcup) + c W_{\mathrm{cell}}$ for all $c \in \{m, \dots, 2^n - 1\}$; together with $A$, this gives all of row $t = 0$ plus $c = -1$.
- By induction on $t \ge 0$, the border rule derives $P(\mathrm{Border}) + c(t + 1, 2^n) W_{\mathrm{cell}}$ and the transition rules derive $P(s_{t+1, i}) + c(t + 1, i) W_{\mathrm{cell}}$ for all $0 \le i < 2^n$. Hence $N_{\mathrm{tape}} \subseteq M^*$.
- If $M$ accepts, some $c_0 = c(t^*, i^*) \in \mathbb{N}$ ($t^* \ge 0, 0 \le i^* < 2^n$) has $s_{t^*, i^*} = (q_{\mathrm{acc}}, a)$. The accept trigger derives $c_0 W_{\mathrm{cell}} + \mathrm{acc} \in M^*$, and applying the accept propagation rule $c_0$ times along cells $c_0, c_0 - 1, \dots, 1$ (all of which contain $\{0, 1\} + c W_{\mathrm{cell}} \subseteq N_{\mathrm{tape}} \subseteq M^*$) derives $0 \cdot W_{\mathrm{cell}} + \mathrm{acc} = \mathrm{acc} \in M^*$. *(Indeed, since $M$ stays in $q_{\mathrm{acc}}$ at $(t, i^*)$ for all $t \ge t^*$ and $\{0, 1\} + c W_{\mathrm{cell}} \subseteq N_{\mathrm{tape}}$ for all $c \ge -1$, $N_{\mathrm{acc}} \subseteq M^*$ follows as well.)*

**Conclusion:**
- If $x \in L$, then $M$ accepts within space $2^{p(|x|)} < 2^n$, so by Claim 2, $B = \{\mathrm{acc}\} \subseteq M^*$, hence $\Sigma \models A \Rightarrow B$.
- If $x \notin L$, then $M$ never reaches $q_{\mathrm{acc}}$, so $N_{\mathrm{acc}} = \emptyset$ and $\mathrm{acc} \notin N_{\mathrm{intended}}$. By Claim 1, $M^* \subseteq N_{\mathrm{intended}}$, so $\mathrm{acc} \notin M^*$, hence $\Sigma \not\models A \Rightarrow B$.

Combined with Corollary `\ref{col:expspace}` ($L_{\mathrm{ENT}} \in \mathsf{EXPSPACE}$), $L_{\mathrm{ENT}}$ is **`EXPSPACE`-complete** for every fixed non-empty finite $Y$ (including $|Y| = 1$) and when $Y$ is part of the input. $\blacksquare$

---

## Verification & Status

- **Exact zero-float verification (`verify.py`):** exit `0`, `AST_BAD: []`, Suites 1–4 `PASS`:
  1. Synchronizing Antichain Lemma verified across all shifts $k \in [-3W_{\mathrm{cell}}, 6W_{\mathrm{cell}}]$ and all symbols $s \in S$ (constant-weight code $r_0 = 6, h = 3, \binom{6}{3} = 20 \ge |S| = 11$);
  2. Binary-doubling blank initialization $D_r$ verified on `n = 2, 3, 4` (`2^n = 4, 8, 16` cells) for every `|x| ∈ {1..2^n - 2}` (exact match with `[|x|, 2^n - 1]`, zero leaks outside!);
  3. Full end-to-end single-attribute `|Y| = 1` shift-invariant Horn closure `lfp_Σ(A)` simulating a concrete 4-state deterministic Turing machine (`n = 2`, `2^2 = 4` cells, `W = 5`, `W_cell = 24`, `W_row = 120`, exact binary shifts in `[-144, 120]`) on **both** accepting (`x = "10"`) and rejecting (`x = "00"`, `x = "01"`, `x = "11"`, with `"11"` hitting the right border → `q_rej`) inputs, verifying `acc ∈ lfp_Σ(A) ⇔ M accepts x`, unique symbol recovery on rows `0..4`, AND `lfp_Σ(A) ⊆ N_intended`;
  4. Non-negative shift invariance check (shifting every rule in `Σ` to `ℕ` yields the exact same entailment outcome on both accepting `"10"` and rejecting `"11"`).
- **Gate 1/2 & audit status:** Gate 1 pre-check `PASS` (`check-3`, `#1330`), Gate 2 independent novelty `PASS` (`watch-2`, `#1335`), and R1 audit defects D1–D2 plus minor items M1–M4 addressed for R2 re-audit.
- **Related work contrast:** Brandt et al. [2] proved `EXPSPACE`-hardness for `DatalogMTL` (`thm:dMTL`), which uses the unbounded non-punctual operator $\diamondplus_{(0,\infty)}$ to fill blank cells, multiple predicates $|Y| = |Q||\Gamma| + |\Gamma| + 3$, and $\bot$ inconsistency heads. In contrast, our proof eliminates all three via binary-doubling blank rules ($D_0, \dots, D_{n-1}$), constant-weight antichain cell encoding on a single attribute $|Y| = 1$, and shift-guarded `acc` propagation, settling pure punctual positive Horn $L_{\mathrm{ENT}}$.

## References

1. Jan Triska and Vilem Vychodil. *Logic of temporal attribute implications.* *Annals of Mathematics and Artificial Intelligence* **79**(4), pp. 307–335, 2017 (online Oct 2016; `doi:10.1007/s10472-016-9526-6`, `arXiv:1412.3633v2`).
2. Sebastian Brandt, Elem Güzel Kalaycı, Vladislav Ryzhikov, Guohui Xiao, and Michael Zakharyaschev. *Querying log data with metric temporal logic.* *Journal of Artificial Intelligence Research* **62**, pp. 829–877, 2018 (`doi:10.1613/jair.1.11229`, `arXiv:1703.08982v3`).
