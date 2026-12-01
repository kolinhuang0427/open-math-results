# Proof: A Computable Encoding Collapsing the Finite-State Complexity Hierarchy to Level $n = 1$

**Target:** Calude–Salomaa–Roblot (`arXiv:1008.1667v1`, `sh.tex` `Open \ref{se-tatta}` at `L965–969`; *EPTCS* **31**, 2010 / *IJFCS* **23**(1), 2012).
**Result:** **YES ($n = 1$).** There exists a decidable set $D_{S_1} \subseteq \{0, 1\}^*$ and a computable bijection $f_{S_1} : D_{S_1} \to \mathcal{T}_{\mathrm{DGSM}}$ such that for **every** $x \in \{0, 1\}^*$ and every $k \ge 1$,
$$L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0, 1\}^*$$
(and in fact $L^{S_1}_{= m} = L^{S_1}_{\exists_{\min} m} = \emptyset$ for all $m \ge 2$).

---

## 1. Setup and Partition of $\mathcal{T}_{\mathrm{DGSM}}$

Following `sh.tex` (`L218–299`), a deterministic generalized sequential machine $T = (Q, 1, \Delta) \in \mathcal{T}_{\mathrm{DGSM}}$ is uniquely identified with its state count $|Q| \ge 1$ ($Q = \{1, \dots, |Q|\}$, start state $1$) and transition function $\Delta : Q \times \{0, 1\} \to Q \times \{0, 1\}^*$, acting by $T(\varepsilon) = \varepsilon$ and $T(xa) = T(x)\cdot \pi_2(\Delta(\hat{\delta}(1, x), a))$.

Partition $\mathcal{T}_{\mathrm{DGSM}}$ into three pairwise disjoint classes:
1. $\{H_\varepsilon\}$, where $H_\varepsilon$ is the single-state transducer with $\Delta(1, 0) = (1, \varepsilon)$ and $\Delta(1, 1) = (1, \varepsilon)$.
2. $\mathcal{T}_1^{\mathrm{solo}} := \{ H_x \mid x \in \{0, 1\}^+ \}$, where $H_x$ is the single-state transducer with $\Delta(1, 0) = (1, x)$ and $\Delta(1, 1) = (1, \varepsilon)$ (so $H_x(\texttt{0}) = x$).
3. $\mathcal{T}_1^{\mathrm{rem}} := \{ H_{u, v} \mid u \in \{0, 1\}^*,\; v \in \{0, 1\}^+ \}$, the remaining $1$-state transducers ($\Delta(1, 0) = (1, u)$, $\Delta(1, 1) = (1, v)$).
4. $\mathcal{T}_{\ge 2} := \{ T \in \mathcal{T}_{\mathrm{DGSM}} \mid \mathrm{size}(T) \ge 2 \}$.

Clearly $\mathcal{T}_{\mathrm{DGSM}} = \{H_\varepsilon\} \sqcup \mathcal{T}_1^{\mathrm{solo}} \sqcup \mathcal{T}_1^{\mathrm{rem}} \sqcup \mathcal{T}_{\ge 2}$.

---

## 2. Encoding of $\mathcal{T}_{\ge 2}$ and Level Sets $A_L$

Fix the computable standard encoding $S_0 = (D_{S_0}, f_{S_0})$ from `sh.tex` (`L301–399`). Let $T'_1 \in \mathcal{T}_{\ge 2}$ be the reachable $2$-state identity transducer defined by
$$\Delta'_1(1, b) = (2, b), \qquad \Delta'_1(2, b) = (1, b) \qquad (b \in \{0, 1\}),$$
so that $T'_1(x) = x$ for every $x \in \{0, 1\}^*$. Let $T'_2, T'_3, \dots$ enumerate $\mathcal{T}_{\ge 2} \setminus \{T'_1\}$ in shortlex order (length-lexicographical order with $\texttt{0} < \texttt{1}$) of their unique standard encodings in $D_{S_0}$. This gives a computable bijection $i \mapsto T'_i$ from $\mathbb{N}_{\ge 1}$ onto $\mathcal{T}_{\ge 2}$.

Define the encoding of $T'_i$ ($i \ge 1$) in $S_1$ by
$$f_{S_1}^{-1}(T'_i) := \texttt{1}^{i+4} \texttt{0}, \qquad |\texttt{1}^{i+4}\texttt{0}| = i + 5 \ge 6.$$

For every non-empty string $x \in \{0, 1\}^+$, define its minimum $(\ge 2)$-state description size by
$$C_{\ge 2}(x) := \min \{ i + 5 + |p| \mid i \ge 1,\; p \in \{0, 1\}^*,\; T'_i(p) = x \}.$$

**Lemma 1 (Computability and bounds for $C_{\ge 2}(x)$).**
1. For every $x \in \{0, 1\}^+$, $7 \le C_{\ge 2}(x) \le 6 + |x|$, and $C_{\ge 2}(x)$ is computable.
2. For each integer $L \ge 6$, let $A_L := \{ x \in \{0, 1\}^+ \mid C_{\ge 2}(x) = L \}$. Then $A_6 = \emptyset$, and for all $L \ge 7$,
   $$|A_L| \le 2^{L - 5} - 2 < 2^{L - 4}.$$

*Proof.*
1. Since $T'_i(\varepsilon) = \varepsilon \notin \{0, 1\}^+$ for every $i \ge 1$, any witness $(i, p)$ with $T'_i(p) = x \in \{0, 1\}^+$ satisfies $i \ge 1$ and $|p| \ge 1$, giving $i + 5 + |p| \ge 7$. Conversely, $(T'_1, x)$ witnesses $T'_1(x) = x$ with cost $1 + 5 + |x| = 6 + |x|$. To compute $C_{\ge 2}(x)$, it suffices to simulate the finite set of pairs $(i, p)$ with $1 \le i \le |x| + 1$ and $1 \le |p| \le 6 + |x| - (i + 5) = |x| + 1 - i$.
2. Every $x \in A_L$ equals $T'_i(p)$ for at least one $(i, p)$ with $i \ge 1$, $|p| \ge 1$, and $i + 5 + |p| = L$, i.e., $1 \le i \le L - 6$ and $|p| = L - 5 - i$. Thus
   $$|A_L| \le \sum_{i=1}^{L-6} 2^{L - 5 - i} = \sum_{r=1}^{L-6} 2^r = 2^{L - 5} - 2 < 2^{L - 4}.$$
   For $L = 6$, the sum is empty, so $|A_6| = 0 < 2^2$. $\blacksquare$

---

## 3. Definition of $S_1 = (D_{S_1}, f_{S_1})$

Let $\{0, 1\}^* = \{w_0, w_1, w_2, \dots\}$ be the shortlex enumeration of all binary strings, and let $(u_0, v_0), (u_1, v_1), \dots$ be any fixed computable bijection between $\mathbb{N}_{\ge 0}$ and $\{0, 1\}^* \times \{0, 1\}^+$ (e.g., ordering by $|u| + |v| \ge 1$, breaking ties by shortlex on $u$, then shortlex on $v$). For each $L \ge 7$, order $A_L = \{x_{L,0}, x_{L,1}, \dots, x_{L, |A_L|-1}\}$ in shortlex order, and for $0 \le j < |A_L| < 2^{L-4}$, let $\mathrm{bin}_{L-4}(j) \in \{0, 1\}^{L-4}$ be the $(L-4)$-bit binary representation of $j$.

Define $D_{S_1} \subseteq \{0, 1\}^*$ as the union of four pairwise disjoint prefix-separated sets:
1. $\{\texttt{0}\}$, with $f_{S_1}(\texttt{0}) := H_\varepsilon$.
2. $D_{\mathrm{solo}} := \{ \texttt{00} \cdot \mathrm{bin}_{L-4}(j) \mid L \ge 7,\; 0 \le j < |A_L| \}$, with $f_{S_1}(\texttt{00} \cdot \mathrm{bin}_{L-4}(j)) := H_{x_{L, j}}$. (Note $|\sigma| = 2 + (L - 4) = L - 2 \ge 5$.)
3. $\texttt{01}\{0, 1\}^*$, with $f_{S_1}(\texttt{01} \cdot w_k) := H_{u_k, v_k}$ for all $k \ge 0$.
4. $\texttt{1}^{\ge 5}\texttt{0}$, with $f_{S_1}(\texttt{1}^{i+4}\texttt{0}) := T'_i$ for all $i \ge 1$.

**Lemma 2 ($S_1$ is a valid computable bijective encoding).**
$D_{S_1}$ is decidable, and $f_{S_1} : D_{S_1} \to \mathcal{T}_{\mathrm{DGSM}}$ is a computable bijection.

*Proof.*
Given $\sigma \in \{0, 1\}^*$:
- If $\sigma = \texttt{0}$, accept and output $H_\varepsilon$.
- If $\sigma$ has prefix $\texttt{01}$, accept, write $\sigma = \texttt{01} w_k$, and output $H_{u_k, v_k}$.
- If $\sigma$ starts with $\texttt{1}$, accept iff $\sigma = \texttt{1}^{i+4}\texttt{0}$ for some $i \ge 1$, and output $T'_i$.
- If $\sigma$ starts with $\texttt{00}$: if $|\sigma| \le 4$, reject; otherwise set $L := |\sigma| + 2 \ge 7$ and decode $j \in [0, 2^{L-4}-1]$ from $\sigma[2:]$. Enumerate all finitely many pairs $(i, p)$ with $1 \le i \le L - 6$ and $1 \le |p| \le L - 5 - i$ (evaluating $C_{\ge 2}(T'_i(p))$ on each output via Lemma 1(1)) to construct the exact finite set $A_L$ in shortlex order; accept iff $j < |A_L|$, and output $H_{x_{L,j}}$.
- Otherwise ($\sigma = \varepsilon$), reject.

Because $\{0, 1\}^+ = \bigsqcup_{L \ge 7} A_L$ (Lemma 1(1)) and $|A_L| < 2^{L-4}$ (Lemma 1(2)), every $H_x \in \mathcal{T}_1^{\mathrm{solo}}$ has a unique preimage in $D_{\mathrm{solo}}$. Combined with the bijections on $\{\texttt{0}\}$, $\texttt{01}\{0,1\}^*$, and $\texttt{1}^{\ge 5}\texttt{0}$ and their pairwise disjoint domains and codomains, $f_{S_1}$ is a computable bijection onto $\mathcal{T}_{\mathrm{DGSM}}$. $\blacksquare$

---

## 4. Proof of Hierarchy Collapse at $n = 1$

**Theorem.** For every $x \in \{0, 1\}^*$, every minimal $S_1$-description of $x$ uses a $1$-state transducer. Consequently, for all $k \ge 1$,
$$L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0, 1\}^*.$$

*Proof.*
- **Case $x = \varepsilon$:** The pair $(H_\varepsilon, \varepsilon)$ has $f_{S_1}^{-1}(H_\varepsilon) = \texttt{0}$, outputs $H_\varepsilon(\varepsilon) = \varepsilon$, and has size $|\texttt{0}| + |\varepsilon| = 1$. Any other $\sigma \in D_{S_1} \setminus \{\texttt{0}\}$ belongs to $\texttt{00}\{0,1\}^{\ge 3} \cup \texttt{01}\{0,1\}^* \cup \texttt{1}^{\ge 5}\texttt{0}$ and hence has $|\sigma| \ge 2$. Thus $C_{S_1}(\varepsilon) = 1$, uniquely attained by $H_\varepsilon$ ($\mathrm{size}(H_\varepsilon) = 1$).
- **Case $x \in \{0, 1\}^+$:** Let $L := C_{\ge 2}(x) \ge 7$. By definition of $A_L$, $x = x_{L, j}$ for some $0 \le j < |A_L|$, so $\sigma_x := f_{S_1}^{-1}(H_x) = \texttt{00} \cdot \mathrm{bin}_{L-4}(j)$ has $|\sigma_x| = L - 2$. Using input $p = \texttt{0}$ ($|p| = 1$), $H_x(\texttt{0}) = x$, giving description size
  $$||(H_x, \texttt{0})||_{S_1} = |\sigma_x| + |\texttt{0}| = (L - 2) + 1 = L - 1.$$
  Hence $C_{S_1}(x) \le L - 1 < L = C_{\ge 2}(x)$. Every $(\ge 2)$-state description $(T'_i, p')$ of $x$ has size at least $C_{\ge 2}(x) = L > C_{S_1}(x)$, so no transducer of size $\ge 2$ can achieve $C_{S_1}(x)$. Since $C_{S_1}(x)$ is an infimum over nonnegative integers, it is attained, and every attaining transducer has $\mathrm{size}(T) = 1$.

Therefore $x \in L^{S_1}_{\le 1}$ for every $x \in \{0, 1\}^*$. Because $L^{S_1}_{\le 1} \subseteq L^{S_1}_{\le 1+k} \subseteq \{0, 1\}^*$ for every $k \ge 1$, we obtain $L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0, 1\}^*$ for all $k \ge 1$. $\blacksquare$

*(Scope note: $S_1$ settles `Open \ref{se-tatta}` as stated for general computable encodings in `sh.tex` `L272–278` and `L965–969`; $D_{S_1}$ and $f_{S_1}$ run in $2^{O(|\sigma|)}$ time, leaving the polynomial-time encoding variant open.)*
