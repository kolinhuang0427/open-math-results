# Resolution of Problem 8.5 (Parts 1 and 3) of Krajíček and Scanlon (2000): $\mathbf{AC}^0$-Definable Embeddings Between $B(1)$, $A$, and $B(k)$

## 1. Statement of Results & Exact Scope

Let $n \ge 1$ and write $[n] := \{1, \dots, n\}$. Recall the model-theoretic definition of $\mathbf{AC}^0$ definability from Jan Krajíček and Thomas Scanlon, *"Combinatorics with Definable Sets: Euler Characteristics and Grothendieck Rings"*, *Bulletin of Symbolic Logic* **6**(3):311–330 (2000), §8, pp. 15–16 (`greu12jun00.pdf`):

> A sequence $\{X_n\}_{n < \omega}$ of sets of relations on $[n]$ is **$\mathbf{AC}^0$ definable** if and only if there exist a finite first-order language $L$ disjoint from the relation symbol(s) $R$ encoding elements of $X_n$, a sequence of $L$-structures $\mathcal{A}_n$ with universe $[n]$, and a single $L \cup \{R\}$-sentence $\Phi$ such that for every $n \ge 1$ and every interpretation $Y$ of $R$ on $[n]$, $Y \in X_n \iff (\mathcal{A}_n, Y) \models \Phi$ (equivalently, membership in $X_n$ is decided by non-uniform polynomial-size constant-depth Boolean circuits).

On vertex set $[n]$ without loops:
- **$A_n$** is the set of directed graphs on $[n]$ that are vertex-disjoint unions of directed cycles.
  - Under the **canonical length-$\ge 3$ convention** (matching undirected simple cycles and Problem 8.5(2)'s identity $|B(2)_n| = |A_n|$), every directed cycle has length $\ge 3$; we denote this set $A(\ge 3)_n$.
  - Under the **length-$\ge 2$ convention** (allowing directed $2$-cycles, i.e., all derangements), we denote the set $A(\ge 2)_n \supseteq A(\ge 3)_n$.
  - Under the **non-spanning convention** (allowing isolated vertices, i.e., vertices not covered by any cycle), we denote the corresponding sets $A(\ge 3)_n^{\mathrm{ns}} \subseteq A(\ge 2)_n^{\mathrm{ns}}$ and $B(k)_n^{\mathrm{ns}}$.
- **$B(k)_n$** ($k \ge 1$ fixed) is the set of undirected simple graphs on $[n]$ that are vertex-disjoint unions of cycles (hence all of length $\ge 3$), each cycle assigned one of $k$ colors $\{0, 1, \dots, k-1\}$. Formally, an element $K \in B(k)_n$ is encoded by an irreflexive symmetric binary edge relation $E_K \subseteq [n]^2$ together with $k$ disjoint unary color predicates $C_0, \dots, C_{k-1} \subseteq [n]$ partitioning the cycle vertices and constant along every edge ($E_K(u, v) \to (C_c(u) \leftrightarrow C_c(v))$); equivalently, $k$ disjoint symmetric edge relations $E_0, \dots, E_{k-1}$ (which are quantifier-free interdefinable with $(E_K, C_0, \dots, C_{k-1})$). In $B(1)_n$ all cycles share the same color, so elements are encoded by $E_G \subseteq [n]^2$ alone.

Krajíček and Scanlon (2000, §8, Problem 8.5, p. 16) asked three questions and wrote *"We would expect the answer in the negative for all three questions"*:
1. *Is there an embedding of $B(1)$ into $A$ with $\mathbf{AC}^0$ definable graph?*
2. *Is there a bijection between $B(2)$ and $A$ with $\mathbf{AC}^0$ definable graph?*
3. *Is there an embedding of $A$ into $B(k)$, any $k > 2$, with $\mathbf{AC}^0$ definable graph?*

We resolve **Parts (1) and (3) unconditionally in the affirmative (`YES`)**, disproving Krajíček and Scanlon's expectation for both questions, across all spanning/non-spanning and 2-cycle conventions:

- **Theorem 1 (Answer to Problem 8.5(1) is `YES`).**
  There exist a finite first-order language $L_1$, $L_1$-structures $\mathcal{A}_n^{(1)}$ on $[n]$, and an $L_1 \cup \{E_G, E_{H'}\}$-sentence $\Phi_1$ defining, for every $n \ge 1$, the graph of an injection
  $$f_1 : B(1)_n \hookrightarrow A(\ge 3)_n \subseteq A(\ge 2)_n$$
  (whose inverse $f_1^{-1} : \operatorname{Im}(f_1) \to B(1)_n$ is moreover $\mathbf{FO}(L_1)$-computable). The same holds under the non-spanning convention: there is an $\mathbf{AC}^0$-definable injection $B(1)_n^{\mathrm{ns}} \hookrightarrow A(\ge 3)_n^{\mathrm{ns}} \subseteq A(\ge 2)_n^{\mathrm{ns}}$ for every $n \ge 1$.

- **Theorem 2 (Answer to Problem 8.5(3) is `YES` for every $k \ge 3$).**
  For every integer $k \ge 3$, there exist a finite first-order language $L_3$, $L_3$-structures $\mathcal{A}_n^{(3)}$ on $[n]$, and an $L_3 \cup \{E_G, E_K, C_0, \dots, C_{k-1}\}$-sentence $\Phi_3$ defining, for every $n \ge 1$, the graph of an injection
  $$f_3 : A(\ge 3)_n \hookrightarrow B(3)_n \subseteq B(k)_n$$
  which is in fact **$\mathbf{FO}(L_3)$-computable** (each edge bit and color bit of $f_3(G)$ is given by a fixed first-order formula in $(E_G, \mathcal{A}_n^{(3)})$). The same construction yields an $\mathbf{FO}(L_3)$-computable injection $A(\ge 3)_n^{\mathrm{ns}} \hookrightarrow B(3)_n^{\mathrm{ns}} \subseteq B(k)_n^{\mathrm{ns}}$ for every $n \ge 1$, and—since the asymptotic map embeds all of $S_n$ into spanning $B(3)_n$—also yields an $\mathbf{AC}^0$-definable injection $A(\ge 2)_n \hookrightarrow B(k)_n$ for every $n$ with $|A(\ge 2)_n| \le |B(k)_n|$ (specifically all $n \ge 6$ spanning and $n \ge 7$ non-spanning when $k = 3$).

- **Proposition 3 (Structural Remark on Problem 8.5(2)).**
  There is an $\mathbf{FO}(<)$-definable subset $\mathcal{W}_n \subseteq S_n$ and explicit $\mathbf{FO}(<)$-computable bijections $\mathrm{Foata}_2^{-1} : \mathcal{W}_n \xrightarrow{\sim} B(2)_n$ and $\mathrm{Foata}^{-1} : \mathcal{W}_n \xrightarrow{\sim} A(\ge 3)_n$ (hence $B(2)_n$ and $A(\ge 3)_n$ are connected by a 2-step $\mathbf{AC}^0$ span of bijections, giving an $\mathbf{NP}/\mathrm{poly}$ witness graph for the canonical bijection and $[B(2)] = [\mathcal{W}] = [A(\ge 3)]$ in any ring identifying $\mathbf{AC}^0$-bijective sets). **What is not established:** Problem 8.5(2) itself—whether there exists a *direct* 1-step $\mathbf{AC}^0$-definable bijection between $B(2)_n$ and $A(\ge 3)_n$—remains **open** (our two-stage random-translate method requires superconstant cardinality slack $|Y_n|/|X_n| \to \infty$, which holds for Parts 1 and 3 as $\Theta(\sqrt{n})$ and fails for Part 2 where $|B(2)_n| = |A(\ge 3)_n|$).

---

## 2. Preliminaries: Foata-Style Bijections with $\mathbf{FO}(<)$-Computable Inverses

Identify each permutation $H \in S_n$ with its functional graph $E_H(i, j) \iff H(i) = j$ (a binary relation on $[n]$) and its one-line word $(H(1), H(2), \dots, H(n))$.

- In the **spanning** setting, $A(\ge 3)_n \subseteq S_n$ is the set of permutations $H \in S_n$ with no $1$-cycles and no $2$-cycles:
  $$H \in A(\ge 3)_n \iff \bigl(\forall i:\; H(i) \neq i\bigr) \;\land\; \bigl(\forall i, j:\; H(i) = j \to H(j) \neq i\bigr).$$
- In the **non-spanning** setting, any directed graph $G \in A(\ge 3)_n^{\mathrm{ns}}$ (every vertex has in-degree = out-degree $\in \{0, 1\}$, no loops, no $2$-cycles) corresponds via a quantifier-free $\mathbf{FO}$-bijection to a permutation $\widehat{G} \in S_n$ with no $2$-cycles, by setting $\widehat{G}(i) = i$ whenever $i$ is isolated in $G$ and $\widehat{G}(i) = j$ whenever $(i, j) \in E_G$. Similarly $A(\ge 2)_n^{\mathrm{ns}}$ corresponds bijectively in $\mathbf{FO}$ to all of $S_n$.

For any $H \in S_n$, an index $j \in [n]$ is a **left-to-right maximum (LRM)** of $H$ if
$$\mathrm{LRM}_H(j) \;:\Longleftrightarrow\; \forall\, i \in [n]:\; \bigl(i < j \to H(i) < H(j)\bigr).$$
Note $\mathrm{LRM}_H(1)$ always holds. The LRMs $1 = j_1 < j_2 < \dots < j_r \le n$ partition $[n]$ into maximal **LRM-blocks** $[j_t, e_t]$, where $e_t := j_{t+1} - 1$ for $t < r$ and $e_r := n$. The relation "$[j, e]$ is an LRM-block of $H$" is $\mathbf{FO}(<)$-definable:
$$\mathrm{Block}_H(j, e) \;:\Longleftrightarrow\; j \le e \;\land\; \mathrm{LRM}_H(j) \;\land\; \bigl(\forall k:\; j < k \le e \to \neg\mathrm{LRM}_H(k)\bigr) \;\land\; \bigl(e = n \lor \mathrm{LRM}_H(e + 1)\bigr).$$
Notice that in every LRM-block $[j, e]$, $H(j) = \max_{j \le t \le e} H(t)$, and across consecutive blocks the block maxima satisfy $H(j_1) < H(j_2) < \dots < H(j_r) = n$.

Define the following $\mathbf{FO}(<)$-definable subsets of $S_n$:
1. $\mathcal{W}_n := \{ H \in S_n : \forall j, e,\; \mathrm{Block}_H(j, e) \to e - j + 1 \ge 3 \}$ (all LRM-blocks have length $\ge 3$).
2. $\mathcal{W}_n^{(1)} := \{ H \in \mathcal{W}_n : \forall j, e,\; \mathrm{Block}_H(j, e) \to H(j + 1) < H(e) \}$ (canonical orientation at every block).
3. $\mathcal{W}_n^{(1,\mathrm{ns})} := \{ H \in S_n : \forall j, e,\; \mathrm{Block}_H(j, e) \to (e = j) \lor (e - j + 1 \ge 3 \land H(j + 1) < H(e)) \}$.

For any $H \in \mathcal{W}_n$, define the set of **positively oriented LRMs**:
$$\mathrm{LRM}^+(H) \;:=\; \bigl\{\, j \in [n] \;:\; \exists\, e \in [n],\; \mathrm{Block}_H(j, e) \land H(j + 1) < H(e) \,\bigr\}.$$
Define $\mathcal{W}_n^{(3)} := \{ (H, b) : H \in \mathcal{W}_n,\; b : \mathrm{LRM}^+(H) \to \{0, 1\} \}$.

### Lemma 1 (Foata Bijections and $\mathbf{FO}(<)$-Computable Inverses)
For every $n \ge 1$:
1. **($A(\ge 3)_n$)** The map $\mathrm{Foata}^{-1} : \mathcal{W}_n \to A(\ge 3)_n$ mapping each $H \in \mathcal{W}_n$ to the directed cycle cover whose cycles are $(H(j) \to H(j+1) \to \dots \to H(e) \to H(j))$ over all LRM-blocks $[j, e]$ of $H$ is a bijection, and its edge relation $E_{\mathrm{Foata}^{-1}(H)}(u, v)$ is $\mathbf{FO}(<)$-definable from $E_H$.
2. **($B(1)_n$ and $B(1)_n^{\mathrm{ns}}$)** The map $\mathrm{Foata}_1^{-1} : \mathcal{W}_n^{(1)} \to B(1)_n$ sending $H$ to the undirected cycle cover with cycles $\{H(j), H(j+1), \dots, H(e)\}$ is a bijection whose edge relation is $\mathbf{FO}(<)$-definable from $E_H$. Likewise, $\mathrm{Foata}_1^{\mathrm{ns},-1} : \mathcal{W}_n^{(1,\mathrm{ns})} \to B(1)_n^{\mathrm{ns}}$ (turning length-$1$ blocks into isolated vertices and length-$\ge 3$ blocks into undirected cycles) is a bijection with $\mathbf{FO}(<)$-definable edge relation.
3. **($B(2)_n$)** The map $\mathrm{Foata}_2^{-1} : \mathcal{W}_n \to B(2)_n$ assigning each LRM-block $[j, e]$ its undirected cycle and coloring all vertices $H(t)$ ($j \le t \le e$) with color $0$ if $H(j+1) < H(e)$ and color $1$ if $H(j+1) > H(e)$ is a bijection whose edge and color relations are $\mathbf{FO}(<)$-definable from $E_H$.
4. **($B(3)_n$)** The map $\mathrm{Foata}_3^{-1} : \mathcal{W}_n^{(3)} \to B(3)_n$ sending $(H, b)$ to the undirected cycle cover of the LRM-blocks of $H$, coloring all vertices in block $[j, e]$ by
   $$c(j, e) \;:=\; \begin{cases} 1 & \text{if } H(j+1) > H(e), \\ 0 & \text{if } H(j+1) < H(e) \text{ and } b(j) = 0, \\ 2 & \text{if } H(j+1) < H(e) \text{ and } b(j) = 1, \end{cases}$$
   is a bijection. Moreover, if $b$ is the restriction to $\mathrm{LRM}^+(H)$ of a unary predicate $\gamma : [n] \to \{0, 1\}$, then the edge and color relations of $\mathrm{Foata}_3^{-1}(H, \gamma|_{\mathrm{LRM}^+(H)})$ are $\mathbf{FO}(<)$-definable from $(E_H, \gamma)$.

*Proof.* Standard Foata canonical cycle representation:
- Given $G \in A(\ge 3)_n$, write each directed cycle starting with its maximum vertex $M(C) = \max(C)$, order the cycles by increasing $M(C_1) < \dots < M(C_r)$, and concatenate them to obtain $H \in \mathcal{W}_n$. Since every element in $C_t$ other than $M(C_t)$ is $< M(C_t)$, the LRMs of $H$ are precisely the starting positions of $C_1, \dots, C_r$, each block has length $|C_t| \ge 3$, and $\mathrm{Foata}^{-1}(H) = G$. Conversely, applying this canonical factorization to $\mathrm{Foata}^{-1}(H)$ for any $H \in \mathcal{W}_n$ recovers the exact LRM-blocks in increasing order of their maxima, hence recovers $H$. Thus $\mathrm{Foata}^{-1}$ is a bijection.
- For $B(1)_n$, every undirected cycle $C$ of length $\ge 3$ has a unique maximum $M(C)$ with two distinct neighbors $u_1 < u_2$ in $C$, hence a unique orientation $M(C) \to u_1 \to \dots \to u_2 \to M(C)$ satisfying $H(j+1) < H(e)$; sorting by $M(C)$ yields a unique $H \in \mathcal{W}_n^{(1)}$ inverting $\mathrm{Foata}_1^{-1}$. The non-spanning case adds isolated vertices as length-$1$ cycles $(v)$ with $M(\{v\}) = v$.
- For $B(2)_n$, each cycle $C$ of length $\ge 3$ has $2$ orientations ($H(j+1) < H(e)$ vs. $H(j+1) > H(e)$), placed in exact correspondence with colors $\{0, 1\}$.
- For $B(3)_n$, each undirected cycle $C$ of length $\ge 3$ receives color $1$ from its unique orientation with $H(j+1) > H(e)$ (1 way), and colors $0, 2$ from its unique orientation with $H(j+1) < H(e)$ paired with $b(j) \in \{0, 1\}$ (2 ways), yielding an exact bijection between $\mathcal{W}_n^{(3)}$ and $B(3)_n$.
- Finally, for $\mathbf{FO}(<)$-computability of every inverse: given $u, v \in [n]$,
  $$E_{\mathrm{Foata}^{-1}(H)}(u, v) \iff \exists j, e, t:\; \mathrm{Block}_H(j, e) \land j \le t \le e \land H(t) = u \land \bigl((t < e \land H(t+1) = v) \lor (t = e \land H(j) = v)\bigr),$$
  and the undirected edge relation is $E_{\mathrm{Foata}^{-1}(H)}(u, v) \lor E_{\mathrm{Foata}^{-1}(H)}(v, u)$ (restricted to blocks with $e - j + 1 \ge 3$ in the non-spanning case). For colors in $\mathrm{Foata}_2^{-1}$ and $\mathrm{Foata}_3^{-1}$, each vertex $u \in [n]$ belongs to a unique block $[j, e]$ (via $\exists i: H(i) = u \land j \le i \le e \land \mathrm{Block}_H(j, e)$), so comparing $H(j+1)$ with $H(e)$ and reading $\gamma(j)$ determines $C_c(u)$ in $\mathbf{FO}(<)$. $\square$

*(Remark: Parts 1 and 3 of Lemma 1 immediately prove Proposition 3.)*

---

## 3. Elementary Non-Asymptotic Cardinality and Collision Bounds

For Question 3, define for every $n \ge 1$ the rational quantity
$$\mu_n \;:=\; \frac{1}{n!} \sum_{H \in \mathcal{W}_n} 2^{-|\mathrm{LRM}^+(H)|}.$$

### Lemma 2 (Elementary Non-Asymptotic Bounds)
1. **($A(\ge 3)_n$ lower bound)** For every $n \ge 6$,
   $$\frac{|A(\ge 3)_n|}{n!} \;=\; \frac{|\mathcal{W}_n|}{n!} \;\ge\; \frac{1}{5}.$$
2. **($B(1)_n$ upper bound)** For every $n \ge 1$,
   $$\frac{|B(1)_n|}{n!} \;=\; \frac{|\mathcal{W}_n^{(1)}|}{n!} \;<\; \frac{1}{\sqrt{2n + 1}}.$$
3. **($\mu_n$ upper bound)** For every $n \ge 1$,
   $$\mu_n \;\le\; (n + 1)^{-1/4}.$$
4. **(Non-spanning bounds)** For every $n \ge 1$, $\frac{|A(\ge 3)_n^{\mathrm{ns}}|}{n!} \ge \frac{1}{2}$; and for every $n \ge 8$, $\frac{|B(1)_n^{\mathrm{ns}}|}{n!} \le \frac{3}{\sqrt{n + 1}}$.
5. **(Finite cardinality ordering)** For every $n \ge 1$ and every $k \ge 3$, $|B(1)_n| \le |A(\ge 3)_n| \le |B(k)_n|$ and $|B(1)_n^{\mathrm{ns}}| \le |A(\ge 3)_n^{\mathrm{ns}}| \le |B(k)_n^{\mathrm{ns}}|$.

*Proof.* Every bound follows directly from the exponential formula for cycle decompositions:
1. Each directed cycle of length $m \ge 3$ has $(m-1)!$ orientations, so the exponential generating function (EGF) of $A(\ge 3)_n$ is
   $$\sum_{n=0}^{\infty} \frac{|A(\ge 3)_n|}{n!} x^n \;=\; \exp\!\left(\sum_{m=3}^{\infty} \frac{x^m}{m}\right) \;=\; \frac{e^{-x - x^2/2}}{1 - x}.$$
   Writing $e^{-x - x^2/2} = \sum_{k=0}^\infty c_k x^k$, we have $\frac{|A(\ge 3)_n|}{n!} = \sum_{k=0}^n c_k = e^{-3/2} - \sum_{k=n+1}^\infty c_k$. Since $|c_k| = \bigl|\sum_{a+2b=k} \frac{(-1)^{a+b}}{a!\,b!\,2^b}\bigr| \le [x^k] e^{x + x^2/2}$, evaluating at $x = 2$ gives
   $$\sum_{k=n+1}^\infty |c_k| \;\le\; 2^{-(n+1)} \sum_{k=n+1}^\infty |c_k|\, 2^k \;\le\; \frac{e^{2 + 2}}{2^{n+1}} \;=\; \frac{e^4}{2^{n+1}}.$$
   Using the Taylor series $e = \sum_{k=0}^\infty \frac{1}{k!} < \frac{163}{60} + \frac{1}{720}\cdot\frac{6}{5} = \frac{1631}{600} < \frac{68}{25}$, we have $e^4 < \left(\frac{68}{25}\right)^4 = \frac{21381376}{390625} < 55$ and $e^3 < \left(\frac{68}{25}\right)^3 = \frac{314432}{15625} < \frac{2500}{121} = \left(\frac{50}{11}\right)^2$, whence $e^{-3/2} > \frac{11}{50}$. Therefore for every $n \ge 11$,
   $$\sum_{k=n+1}^\infty |c_k| \;\le\; \frac{e^4}{2^{n+1}} \;<\; \frac{55}{4096} \;<\; \frac{1}{50},$$
   giving $\frac{|A(\ge 3)_n|}{n!} > \frac{11}{50} - \frac{1}{50} = \frac{1}{5}$. For $n \in \{6, 7, 8, 9, 10\}$, exact values give $|A(\ge 3)_n|/n! = \frac{2}{9},\; \frac{19}{84},\; \frac{107}{480},\; \frac{2527}{11340},\; \frac{4218}{18900} = \frac{703}{3150}$, all strictly exceeding $\frac{1}{5}$.
2. Each undirected cycle of length $m \ge 3$ has $\frac{(m-1)!}{2}$ labelings, so adding non-negative terms $\frac{x}{2} + \frac{x^2}{4}$ inside the exponential can only increase every coefficient:
   $$\frac{|B(1)_n|}{n!} \;=\; [x^n] \exp\!\left(\frac{1}{2}\sum_{m=3}^\infty \frac{x^m}{m}\right) \;\le\; [x^n] \exp\!\left(\frac{1}{2}\sum_{m=1}^\infty \frac{x^m}{m}\right) \;=\; [x^n](1 - x)^{-1/2} \;=\; \prod_{j=1}^n \frac{2j - 1}{2j}.$$
   Because $(2j-1)(2j+1) = 4j^2 - 1 < (2j)^2$, we have $\frac{2j-1}{2j} < \frac{2j}{2j+1}$ for every $j \ge 1$, whence
   $$\left(\prod_{j=1}^n \frac{2j - 1}{2j}\right)^2 \;<\; \prod_{j=1}^n \left(\frac{2j - 1}{2j} \cdot \frac{2j}{2j + 1}\right) \;=\; \frac{1}{2n + 1},$$
   giving $\frac{|B(1)_n|}{n!} < (2n + 1)^{-1/2}$.
3. Under $\mathrm{Foata}^{-1} : \mathcal{W}_n \xrightarrow{\sim} A(\ge 3)_n$, a directed cycle of length $m \ge 3$ contributes weight $\frac{1}{2}$ to $2^{-|\mathrm{LRM}^+(H)|}$ if it is oriented with $H(j+1) < H(e)$ (which occurs for $\frac{(m-1)!}{2}$ orientations) and weight $1$ if $H(j+1) > H(e)$ (the other $\frac{(m-1)!}{2}$ orientations). Thus each length-$m$ cycle ($m \ge 3$) has total weight $\frac{(m-1)!}{2}\cdot\frac{1}{2} + \frac{(m-1)!}{2}\cdot 1 = \frac{3}{4}(m-1)!$. By the exponential formula,
   $$\mu_n \;=\; [x^n] \exp\!\left(\frac{3}{4}\sum_{m=3}^\infty \frac{x^m}{m}\right) \;\le\; [x^n] \exp\!\left(\frac{3}{4}\sum_{m=1}^\infty \frac{x^m}{m}\right) \;=\; [x^n](1 - x)^{-3/4} \;=\; \prod_{j=1}^n \left(1 - \frac{1}{4j}\right).$$
   Using $1 - u \le e^{-u}$ and $\sum_{j=1}^n \frac{1}{j} \ge \int_1^{n+1} \frac{dx}{x} = \ln(n + 1)$,
   $$\mu_n \;\le\; \exp\!\left(-\frac{1}{4}\sum_{j=1}^n \frac{1}{j}\right) \;\le\; \exp\!\left(-\frac{1}{4}\ln(n + 1)\right) \;=\; (n + 1)^{-1/4}.$$
4. For $A(\ge 3)_n^{\mathrm{ns}}$, the EGF is $\exp\bigl(x + \sum_{m=3}^\infty \frac{x^m}{m}\bigr) = \frac{e^{-x^2/2}}{1 - x}$, so $\frac{|A(\ge 3)_n^{\mathrm{ns}}|}{n!} = \sum_{b=0}^{\lfloor n/2 \rfloor} \frac{(-1)^b}{b!\,2^b}$. Because the terms alternate in sign with strictly decreasing magnitudes ($1 > \frac{1}{2} > \frac{1}{8} > \dots$), every partial sum is at least $1 - \frac{1}{2} = \frac{1}{2}$ for all $n \ge 1$.
   For $B(1)_n^{\mathrm{ns}}$, adding the non-negative term $\frac{x^2}{4}$ inside the second factor yields the coefficient-wise majorant
   $$\exp\!\left(x + \frac{1}{2}\sum_{m=3}^\infty \frac{x^m}{m}\right) \;=\; e^{x/2} \exp\!\left(\frac{x}{2} + \frac{1}{2}\sum_{m=3}^\infty \frac{x^m}{m}\right) \;\le_{\text{coeff}}\; e^{x/2} (1 - x)^{-1/2}.$$
   Hence, writing $b_m := [x^m](1-x)^{-1/2} \le (2m+1)^{-1/2}$ (with $b_0 = 1$), for $n \ge 8$:
   $$\frac{|B(1)_n^{\mathrm{ns}}|}{n!} \;\le\; \sum_{k=0}^{\lfloor n/2 \rfloor} \frac{b_{n-k}}{2^k k!} + \sum_{k=\lfloor n/2 \rfloor + 1}^n \frac{b_{n-k}}{2^k k!} \;\le\; \frac{e^{1/2}}{\sqrt{n+1}} + \sum_{k > n/2} 2^{-k} \;<\; \frac{2}{\sqrt{n+1}} + \frac{2}{2^{n/2}} \;\le\; \frac{3}{\sqrt{n+1}}$$
   (since $2^{n/2} \ge 2\sqrt{n+1}$ for all $n \ge 8$, as $2^n \ge 4(n+1)$ holds at $n = 8$: $256 \ge 36$, and doubles vs. $+4$).
5. Partitioning $A(\ge 3)_n$ and $B(k)_n$ by the underlying uncolored graph $U \in B(1)_n$ (having $c(U) \ge 0$ cycles of length $\ge 3$) gives $|B(1)_n| = \sum_U 1 \le \sum_U 2^{c(U)} = |A(\ge 3)_n| \le \sum_U k^{c(U)} = |B(k)_n|$, and identically in the non-spanning setting. $\square$

---

## 4. Proof of Theorem 1: $\mathbf{AC}^0$-Definable Embedding $B(1) \hookrightarrow A$

We present the spanning proof for $B(1)_n \hookrightarrow A(\ge 3)_n \subseteq A(\ge 2)_n$ in full detail, then note the identical parameter adjustment for the non-spanning case.

### 4.1. Two-Stage Disjoint-Translate Construction ($n \ge n_1 := 2^{40}$)

Fix $n \ge n_1 := 2^{40}$, and set
$$T_1 \;:=\; \left\lfloor \frac{\sqrt{2n + 1}}{10} \right\rfloor \;\le\; n, \qquad T_2 \;:=\; n^2.$$
We seek fixed permutations $\pi_{1, 1}, \dots, \pi_{1, T_1} \in S_n$ (Stage 1) and $\pi_{2, 1}, \dots, \pi_{2, T_2} \in S_n$ (Stage 2) defining an injection $g_1 : \mathcal{W}_n^{(1)} \hookrightarrow A(\ge 3)_n$ as follows:

- **Stage 1 predicate:** For $H \in \mathcal{W}_n^{(1)}$ and $t \in [T_1]$, define
  $$\mathrm{GOOD}_1(H, t) \;:\Longleftrightarrow\; \pi_{1, t} \circ H \in A(\ge 3)_n \;\;\land\;\; \forall\, s \in \{1, \dots, t - 1\}:\; \pi_{1, s}^{-1}(\pi_{1, t} \circ H) \notin \mathcal{W}_n^{(1)}.$$
  Let $U_1 := \{ H \in \mathcal{W}_n^{(1)} : \forall t \in [T_1],\; \neg\mathrm{GOOD}_1(H, t) \}$ be the set of Stage-1 unmatched elements.
- **Stage 2 predicate:** For $H \in U_1$ and $t \in [T_2]$, define
  $$\mathrm{GOOD}_2(H, t) \;:\Longleftrightarrow\; \pi_{2, t} \circ H \in A(\ge 3)_n \;\;\land\;\; \bigl(\forall r \in [T_1]:\; \pi_{1, r}^{-1}(\pi_{2, t} \circ H) \notin \mathcal{W}_n^{(1)}\bigr) \;\;\land\;\; \bigl(\forall s < t:\; \pi_{2, s}^{-1}(\pi_{2, t} \circ H) \notin U_1\bigr).$$
- **The map $g_1 : \mathcal{W}_n^{(1)} \to A(\ge 3)_n$:** Assuming every $H \in U_1$ satisfies $\mathrm{GOOD}_2(H, t)$ for some $t \in [T_2]$, set
  $$g_1(H) \;:=\; \begin{cases} \pi_{1, t_1^*(H)} \circ H & \text{if } H \notin U_1,\; t_1^*(H) := \min\{ t \in [T_1] : \mathrm{GOOD}_1(H, t) \}, \\ \pi_{2, t_2^*(H)} \circ H & \text{if } H \in U_1,\; t_2^*(H) := \min\{ t \in [T_2] : \mathrm{GOOD}_2(H, t) \}. \end{cases}$$

### Lemma 3 (Unconditional Injectivity of $g_1$)
For *any* fixed $\pi_{1, 1}, \dots, \pi_{1, T_1}, \pi_{2, 1}, \dots, \pi_{2, T_2} \in S_n$ such that every $H \in U_1$ has some $t \in [T_2]$ with $\mathrm{GOOD}_2(H, t)$, the map $g_1 : \mathcal{W}_n^{(1)} \to A(\ge 3)_n$ is injective.

*Proof.* Suppose $g_1(H_1) = g_1(H_2) = H'$.
- If both $H_1, H_2 \notin U_1$ with $t_1 = t_1^*(H_1)$ and $t_2 = t_1^*(H_2)$: if $t_1 = t_2$, then $\pi_{1, t_1} \circ H_1 = \pi_{1, t_1} \circ H_2 \implies H_1 = H_2$. If $t_1 < t_2$, then $\mathrm{GOOD}_1(H_2, t_2)$ requires $\pi_{1, t_1}^{-1}(H') \notin \mathcal{W}_n^{(1)}$, contradicting $\pi_{1, t_1}^{-1}(H') = H_1 \in \mathcal{W}_n^{(1)}$; $t_2 < t_1$ is symmetric.
- If $H_1 \notin U_1$ (at $r = t_1^*(H_1) \in [T_1]$) and $H_2 \in U_1$ (at $t = t_2^*(H_2) \in [T_2]$): $\mathrm{GOOD}_2(H_2, t)$ requires $\pi_{1, r}^{-1}(H') \notin \mathcal{W}_n^{(1)}$, contradicting $\pi_{1, r}^{-1}(H') = H_1 \in \mathcal{W}_n^{(1)}$.
- If both $H_1, H_2 \in U_1$ with $t_1 = t_2^*(H_1)$ and $t_2 = t_2^*(H_2)$: if $t_1 = t_2$, then $H_1 = H_2$; if $t_1 < t_2$, then $\mathrm{GOOD}_2(H_2, t_2)$ requires $\pi_{2, t_1}^{-1}(H') \notin U_1$, contradicting $\pi_{2, t_1}^{-1}(H') = H_1 \in U_1$. $\square$

### Lemma 4 (Existence of Complete Stage-1 and Stage-2 Permutations for $n \ge 2^{40}$)
For every $n \ge n_1 := 2^{40}$, there exist $\pi_{1, 1}, \dots, \pi_{1, T_1} \in S_n$ and $\pi_{2, 1}, \dots, \pi_{2, T_2} \in S_n$ such that every $H \in U_1$ satisfies $\mathrm{GOOD}_2(H, t)$ for at least one $t \in [T_2]$.

*Proof.*
1. **Stage 1:** Choose $\pi_{1, 1}, \dots, \pi_{1, T_1}$ independently and uniformly from $S_n$. Fix any $H \in \mathcal{W}_n^{(1)}$ and any $t \in [T_1]$, and condition on any realization of $\pi_{1, 1}, \dots, \pi_{1, t-1}$. Let $F_{t-1} := \bigcup_{s=1}^{t-1} \pi_{1, s}(\mathcal{W}_n^{(1)})$. Deterministically, by Lemma 2(2),
   $$\frac{|F_{t-1}|}{n!} \;\le\; (t - 1)\frac{|\mathcal{W}_n^{(1)}|}{n!} \;<\; \frac{T_1}{\sqrt{2n + 1}} \;\le\; \frac{1}{10}.$$
   Because $\pi_{1, t}$ is uniform on $S_n$ and independent of $(\pi_{1, 1}, \dots, \pi_{1, t-1})$, the product $\pi_{1, t} \circ H$ is uniform on $S_n$ conditionally on $(\pi_{1, 1}, \dots, \pi_{1, t-1})$. By Lemma 2(1),
   $$\Pr\bigl[\mathrm{GOOD}_1(H, t) \mid \pi_{1, 1}, \dots, \pi_{1, t-1}\bigr] \;=\; \frac{|A(\ge 3)_n \setminus F_{t-1}|}{n!} \;\ge\; \frac{1}{5} - \frac{1}{10} \;=\; \frac{1}{10}.$$
   Since the event $E_t := \neg\mathrm{GOOD}_1(H, t)$ depends only on $(\pi_{1, 1}, \dots, \pi_{1, t})$, the chain rule yields
   $$\Pr[H \in U_1] \;=\; \prod_{t=1}^{T_1} \Pr[E_t \mid E_1 \land \dots \land E_{t-1}] \;\le\; \left(\frac{9}{10}\right)^{T_1}.$$
   By linearity of expectation, $\mathbb{E}[|U_1|] \le |\mathcal{W}_n^{(1)}| (9/10)^{T_1} \le n! \cdot (9/10)^{T_1}$. Fix a deterministic tuple $(\pi_{1, 1}, \dots, \pi_{1, T_1})$ achieving $|U_1| \le n! \cdot (9/10)^{T_1}$.

2. **Stage 2:** With Stage 1 fixed, set $F^{(1)} := \bigcup_{r=1}^{T_1} \pi_{1, r}(\mathcal{W}_n^{(1)})$, so $|F^{(1)}|/n! < \frac{1}{10}$. For $n \ge 2^{40}$, note $n^{1/4} \ge 2^{10} = 1024$ and $\ln n = 4\ln(n^{1/4}) \le 4(n^{1/4} - 1) < 4 n^{1/4}$, so
   $$200\ln n + 310 \;<\; 800 n^{1/4} + 310 \;<\; 1024 n^{1/4} \;\le\; n^{1/2} \;<\; \sqrt{2n + 1},$$
   whence $T_1 > \frac{\sqrt{2n+1}}{10} - 1 \ge 20\ln n + 30$. Since $\frac{9}{10} < e^{-1/10}$ and $e > \frac{163}{60}$ gives $e^3 > \frac{4330747}{216000} > 20$, we obtain
   $$T_2 \cdot \frac{|U_1|}{n!} \;\le\; n^2 \left(\frac{9}{10}\right)^{T_1} \;<\; n^2 e^{-2\ln n - 3} \;=\; e^{-3} \;<\; \frac{1}{20}.$$
   Now draw $\pi_{2, 1}, \dots, \pi_{2, T_2}$ independently and uniformly from $S_n$. For any $H \in U_1$ and $t \in [T_2]$, conditional on any realization of $\pi_{2, 1}, \dots, \pi_{2, t-1}$, let $F_{t-1}^{(2)} := F^{(1)} \cup \bigcup_{s=1}^{t-1} \pi_{2, s}(U_1)$. Deterministically,
   $$\frac{|F_{t-1}^{(2)}|}{n!} \;\le\; \frac{|F^{(1)}|}{n!} + T_2 \frac{|U_1|}{n!} \;<\; \frac{1}{10} + \frac{1}{20} \;=\; \frac{3}{20},$$
   so $\Pr[\mathrm{GOOD}_2(H, t) \mid \pi_{2, 1}, \dots, \pi_{2, t-1}] \ge \frac{1}{5} - \frac{3}{20} = \frac{1}{20}$. By the chain rule and union bound over all $|U_1| \le n!$ elements of $U_1$,
   $$\Pr\bigl[\exists H \in U_1:\; \forall t \in [T_2],\; \neg\mathrm{GOOD}_2(H, t)\bigr] \;\le\; n! \left(\frac{19}{20}\right)^{n^2} \;<\; n^n e^{-n^2 / 20} \;=\; \exp\!\bigl(n(\ln n - n/20)\bigr) \;<\; 1,$$
   using $\ln n < 4 n^{1/4} < n/20$ (as $n^{3/4} \ge 2^{30} > 80$). Hence a valid Stage-2 tuple exists. $\square$

### 4.2. First-Order $\mathbf{AC}^0$ Definability of the Graph of $f_1 := g_1 \circ \mathrm{Foata}_1$

For $n \ge n_1 = 2^{40}$, define $f_1 : B(1)_n \hookrightarrow A(\ge 3)_n$ by $f_1(G) := g_1(\mathrm{Foata}_1(G))$. For each $1 \le n < n_1$, since $|B(1)_n| \le |A(\ge 3)_n|$ by Lemma 2(5), fix an arbitrary injection $f_1^{(n)} : B(1)_n \hookrightarrow A(\ge 3)_n$.

Define the finite first-order language $L_1 := \{ <,\; \mathrm{Large},\; D_1,\; \Pi_1,\; \Pi_2 \}$ with arities $(2, 1, 1, 3, 4)$, and for each $n \ge 1$ equip $[n]$ with the $L_1$-structure $\mathcal{A}_n^{(1)}$ where:
- $<$ is the standard linear order on $[n]$;
- $\mathrm{Large}(x)$ holds for all $x \in [n]$ iff $n \ge n_1$;
- for $n \ge n_1$: $D_1 = \{1, \dots, T_1\}$, $\Pi_1(t, i, j) \iff t \in D_1 \land \pi_{1, t}(i) = j$, and $\Pi_2(t_1, t_2, i, j) \iff \pi_{2, \mathrm{idx}(t_1, t_2)}(i) = j$ (where $\mathrm{idx} : [n]^2 \xrightarrow{\sim} [n^2]$ orders pairs lexicographically: $(s_1, s_2) <_{\mathrm{lex}} (t_1, t_2) \iff s_1 < t_1 \lor (s_1 = t_1 \land s_2 < t_2)$).

Now observe the key compositional property: for arbitrary binary relations $E_G, E_{H'} \subseteq [n]^2$ (with $n \ge n_1$), $(E_G, E_{H'})$ lies in the graph of $f_1$ if and only if $E_G$ defines a graph $G \in B(1)_n$ (irreflexive, symmetric, every vertex of degree $2$), $E_{H'}$ defines a permutation $H' \in A(\ge 3)_n$ ($\forall i\,\exists! j\,E_{H'}(i,j) \land \forall j\,\exists! i\,E_{H'}(i,j) \land \forall i\,\neg E_{H'}(i,i) \land \forall i,j\,(E_{H'}(i,j) \to \neg E_{H'}(j,i))$), **and**
$$H' = f_1(G) \iff \begin{cases}
\bigl(\exists t \in D_1:\; H := \pi_{1, t}^{-1} \circ H' \text{ satisfies } H \in \mathcal{W}_n^{(1)} \land \mathrm{Foata}_1^{-1}(H) = G \;\land\; \mathrm{GOOD}_1(H, t) \;\land\; \forall r < t,\, \neg\mathrm{GOOD}_1(H, r)\bigr) \\
\lor\;\bigl(\exists \bar{t} \in [n]^2:\; H := \pi_{2, \bar{t}}^{-1} \circ H' \text{ satisfies } H \in \mathcal{W}_n^{(1)} \land \mathrm{Foata}_1^{-1}(H) = G \;\land\; H \in U_1 \;\land\; \mathrm{GOOD}_2(H, \bar{t}) \;\land\; \forall \bar{r} <_{\mathrm{lex}} \bar{t},\, \neg\mathrm{GOOD}_2(H, \bar{r})\bigr).
\end{cases}$$
Every permutation appearing inside this formula—namely $H'$, $\pi_{1, t}^{-1} \circ H'$, $\pi_{2, \bar{t}}^{-1} \circ H'$, $\pi_{1, s}^{-1} \circ H'$, $\pi_{1, r} \circ H$, $\pi_{1, s}^{-1} \circ \pi_{1, r} \circ H$, $\pi_{2, \bar{r}} \circ H$, $\pi_{1, r'}^{-1} \circ \pi_{2, \bar{r}} \circ H$, $\pi_{2, \bar{s}}^{-1} \circ \pi_{2, \bar{r}} \circ H$, and $\pi_{1, s'}^{-1} \circ \pi_{1, r'} \circ \pi_{2, \bar{s}}^{-1} \circ \pi_{2, \bar{r}} \circ H$—is a composition of **at most $6$ permutations** from $\{E_{H'}, \Pi_1, \Pi_1^{-1}, \Pi_2, \Pi_2^{-1}\}$ parameterized by a bounded tuple of first-order variables from $[n]$. For any fixed composition $P(i) = y$ of length $\le 6$, the relation $P(i) = y$ is expressed using at most $5$ existential quantifiers over $[n]$. Substituting these fixed $\mathbf{FO}(L_1 \cup \{E_{H'}\})$-macros into the $\mathbf{FO}(<)$ predicates $P \in A(\ge 3)_n$, $P \in \mathcal{W}_n^{(1)}$, and $\mathrm{Foata}_1^{-1}(H) = G$ (Lemma 1(2)) yields a **single fixed first-order sentence** $\Phi_{1, \mathrm{asymp}}(E_G, E_{H'})$ independent of $n$ (and note that the winning $H$ and hence $G = \mathrm{Foata}_1^{-1}(H)$ are $\mathbf{FO}(L_1 \cup \{E_{H'}\})$-computable from $H'$ alone!).

Finally, since $n_1 = 2^{40}$ is a fixed constant independent of $n$, for each $1 \le m < n_1$ let $\mathrm{ExactSize}_m$ be the $\mathbf{FO}(<)$-sentence asserting $|V| = m$, and let $\Phi_{1, m}(E_G, E_{H'})$ be the finite disjunction over all pairs $(G, f_1^{(m)}(G))$ ($G \in B(1)_m$) of their complete quantifier-free edge diagrams on $\{1, \dots, m\}$ (identified via $<$; for $m \in \{1, 2\}$ in the spanning setting, $B(1)_m = A(\ge 3)_m = \emptyset$ and $\Phi_{1, m} \equiv \bot$). Then the single finite $L_1 \cup \{E_G, E_{H'}\}$-sentence
$$\Phi_1 \;:=\; \bigl((\forall x\,\mathrm{Large}(x)) \land \Phi_{1,\mathrm{asymp}}\bigr) \;\lor\; \bigvee_{m=1}^{n_1 - 1} \bigl(\mathrm{ExactSize}_m \land \Phi_{1, m}\bigr)$$
defines the graph of $f_1 : B(1)_n \hookrightarrow A(\ge 3)_n$ for every $n \ge 1$. (In circuit terms, translating quantifiers to fan-in-$n$ $\bigvee/\bigwedge$ gates yields a constant-depth, $\mathrm{poly}(n)$-size circuit family.)

**Non-spanning case ($B(1)_n^{\mathrm{ns}} \hookrightarrow A(\ge 3)_n^{\mathrm{ns}}$):** Replace $\mathcal{W}_n^{(1)}$ by $\mathcal{W}_n^{(1,\mathrm{ns})}$, $A(\ge 3)_n$ by $A(\ge 3)_n^{\mathrm{ns}}$, and $T_1$ by $\lfloor \frac{1}{12}\sqrt{n+1} \rfloor$ for $n \ge n_1^{\mathrm{ns}} := 2^{44}$. By Lemma 2(4), $|A(\ge 3)_n^{\mathrm{ns}}|/n! \ge \frac{1}{2}$ and $|F_{t-1}|/n! \le T_1 \cdot \frac{3}{\sqrt{n+1}} \le \frac{1}{4}$, giving Stage-1 conditional success probability $\ge \frac{1}{4} > \frac{1}{10}$. For $n \ge 2^{44}$, $n^{1/4} \ge 2048$ and $240\ln n + 372 < 960 n^{1/4} + 372 < 2048 n^{1/4} \le \sqrt{n+1}$, so $T_1 \ge 20\ln n + 30$, giving $n^2(9/10)^{T_1} < \frac{1}{20}$ and Stage-2 success probability $\ge \frac{1}{2} - \frac{1}{4} - \frac{1}{20} = \frac{1}{5} > \frac{1}{20}$. The rest of the proof is verbatim identical. This proves Theorem 1. $\square$

---

## 5. Proof of Theorem 2: $\mathbf{AC}^0$-Computable Embedding $A \hookrightarrow B(k)$ ($k \ge 3$)

Since $B(3)_n \subseteq B(k)_n$ for every $k \ge 3$ (simply never using colors $\{3, \dots, k-1\}$), it suffices to construct an $\mathbf{FO}(L_3)$-computable injection $f_3 : S_n \hookrightarrow B(3)_n$ for all $n \ge n_3 := 2^{88}$ (and handle $1 \le n < n_3$ via a finite fixed sentence as in §4.2). Because $A(\ge 3)_n \subseteq A(\ge 2)_n \subseteq S_n$ and $A(\ge 3)_n^{\mathrm{ns}} \subseteq A(\ge 2)_n^{\mathrm{ns}} \cong S_n$ while $B(3)_n \subseteq B(k)_n \subseteq B(k)_n^{\mathrm{ns}}$, restricting $f_3$ simultaneously settles all four conventions!

### 5.1. Two-Stage Random-Translate + Color-Bit Construction ($n \ge n_3 := 2^{88}$)

Fix $n \ge n_3 := 2^{88}$, and set
$$T_1 \;:=\; \left\lfloor \frac{(n + 1)^{1/4}}{10} \right\rfloor \;\le\; n, \qquad T_2 \;:=\; n^2.$$
We choose fixed pairs $(\pi_{1, t}, \gamma_{1, t}) \in S_n \times \{0, 1\}^n$ ($t \in [T_1]$) and $(\pi_{2, t}, \gamma_{2, t}) \in S_n \times \{0, 1\}^n$ ($t \in [T_2]$):

- **Stage 1 predicate:** For $G \in S_n$ and $t \in [T_1]$, writing $H := \pi_{1, t} \circ G$, define
  $$\mathrm{GOOD}_1(G, t) \;:\Longleftrightarrow\; H \in \mathcal{W}_n \;\;\land\;\; \forall\, s \in \{1, \dots, t - 1\}:\; \exists\, j \in \mathrm{LRM}^+(H),\; \gamma_{1, t}(j) \neq \gamma_{1, s}(j).$$
  Let $U_1 := \{ G \in S_n : \forall t \in [T_1],\; \neg\mathrm{GOOD}_1(G, t) \}$.
- **Stage 2 predicate:** For $G \in U_1$ and $t \in [T_2]$, writing $H := \pi_{2, t} \circ G$, define
  $$\mathrm{GOOD}_2(G, t) \;:\Longleftrightarrow\; H \in \mathcal{W}_n \;\;\land\;\; \Bigl(\forall r \in [T_1]:\; \exists j \in \mathrm{LRM}^+(H),\; \gamma_{2, t}(j) \neq \gamma_{1, r}(j)\Bigr) \;\;\land\;\; \Bigl(\forall s < t:\; \pi_{2, s}^{-1}(H) \notin U_1\Bigr).$$
  *(Remark: For small concrete $n$, replacing the forbidden-collision clauses on a domain $D \subseteq S_n$ by the exact collision checks $\neg(\pi_{1, s}^{-1}(H) \in D \land \gamma_{1, t}|_{\mathrm{LRM}^+(H)} = \gamma_{1, s}|_{\mathrm{LRM}^+(H)})$ and $\neg(\pi_{2, s}^{-1}(H) \in U_1 \land \gamma_{2, t}|_{\mathrm{LRM}^+(H)} = \gamma_{2, s}|_{\mathrm{LRM}^+(H)})$ only weakens the exclusions—preserving Lemma 5's injectivity and Lemma 6's upper bounds $\mu_n$ and $|U_1|/n!$ identically—and already succeeds at $n = 5$, as verified in `verify.py` Suite 5.)*
- **The map $f_3 : S_n \to B(3)_n$:** Assuming every $G \in U_1$ satisfies $\mathrm{GOOD}_2(G, t)$ for some $t \in [T_2]$, define
  $$f_3(G) \;:=\; \begin{cases}
  \mathrm{Foata}_3^{-1}\!\bigl(\pi_{1, t_1^*(G)} \circ G,\;\; \gamma_{1, t_1^*(G)}|_{\mathrm{LRM}^+(\pi_{1, t_1^*(G)} \circ G)}\bigr) & \text{if } G \notin U_1,\; t_1^*(G) := \min\{t \in [T_1] : \mathrm{GOOD}_1(G, t)\}, \\
  \mathrm{Foata}_3^{-1}\!\bigl(\pi_{2, t_2^*(G)} \circ G,\;\; \gamma_{2, t_2^*(G)}|_{\mathrm{LRM}^+(\pi_{2, t_2^*(G)} \circ G)}\bigr) & \text{if } G \in U_1,\; t_2^*(G) := \min\{t \in [T_2] : \mathrm{GOOD}_2(G, t)\}.
  \end{cases}$$

### Lemma 5 (Unconditional Injectivity of $f_3$)
For *any* fixed Stage-1 and Stage-2 tuples such that every $G \in U_1$ has some $t \in [T_2]$ with $\mathrm{GOOD}_2(G, t)$, the map $f_3 : S_n \to B(3)_n$ is injective.

*Proof.* Suppose $f_3(G_1) = f_3(G_2) = K \in B(3)_n$. Because $\mathrm{Foata}_3^{-1} : \mathcal{W}_n^{(3)} \to B(3)_n$ is a bijection (Lemma 1(4)), both inputs must produce the **exact same** pair $(H, b) \in \mathcal{W}_n^{(3)}$ (same permutation $H \in \mathcal{W}_n$ and identical color-bit function $b$ on $\mathrm{LRM}^+(H)$).
- **Both Stage 1 ($t_1 = t_1^*(G_1)$, $t_2 = t_1^*(G_2)$):** If $t_1 = t_2$, then $\pi_{1, t_1} \circ G_1 = H = \pi_{1, t_1} \circ G_2 \implies G_1 = G_2$. If $t_1 < t_2$, then $\mathrm{GOOD}_1(G_2, t_2)$ guarantees some $j \in \mathrm{LRM}^+(H)$ with $\gamma_{1, t_2}(j) \neq \gamma_{1, t_1}(j)$, contradicting $b(j) = \gamma_{1, t_1}(j) = \gamma_{1, t_2}(j)$; $t_2 < t_1$ is symmetric.
- **Stage 1 ($r = t_1^*(G_1)$) vs. Stage 2 ($t = t_2^*(G_2)$):** $\mathrm{GOOD}_2(G_2, t)$ guarantees some $j \in \mathrm{LRM}^+(H)$ with $\gamma_{2, t}(j) \neq \gamma_{1, r}(j)$, contradicting $b(j) = \gamma_{1, r}(j) = \gamma_{2, t}(j)$.
- **Both Stage 2 ($t_1 = t_2^*(G_1)$, $t_2 = t_2^*(G_2)$):** If $t_1 = t_2$, then $\pi_{2, t_1} \circ G_1 = H = \pi_{2, t_1} \circ G_2 \implies G_1 = G_2$. If $t_1 < t_2$, then $\mathrm{GOOD}_2(G_2, t_2)$ requires $\pi_{2, t_1}^{-1}(H) \notin U_1$, contradicting $\pi_{2, t_1}^{-1}(H) = G_1 \in U_1$. $\square$

### Lemma 6 (Existence of Complete Stage-1 and Stage-2 Tuples for $n \ge 2^{88}$)
For every $n \ge n_3 := 2^{88}$, there exist Stage-1 and Stage-2 tuples $((\pi_{1, t}, \gamma_{1, t}))_{t \in [T_1]}$ and $((\pi_{2, t}, \gamma_{2, t}))_{t \in [T_2]}$ such that every $G \in U_1$ satisfies $\mathrm{GOOD}_2(G, t)$ for at least one $t \in [T_2]$.

*Proof.*
1. **Stage 1:** Choose $(\pi_{1, 1}, \gamma_{1, 1}), \dots, (\pi_{1, T_1}, \gamma_{1, T_1})$ independently and uniformly in $S_n \times \{0, 1\}^n$. Fix any $G \in S_n$ and $t \in [T_1]$, and condition on any realization of rounds $1, \dots, t - 1$. Then $H := \pi_{1, t} \circ G$ is uniform on $S_n$ and $\gamma := \gamma_{1, t}$ is uniform on $\{0, 1\}^n$, independently of each other and of rounds $1, \dots, t - 1$. For each fixed $s < t$,
   $$\Pr_{H, \gamma}\bigl[H \in \mathcal{W}_n \land \forall j \in \mathrm{LRM}^+(H): \gamma(j) = \gamma_{1, s}(j)\bigr] \;=\; \frac{1}{n!} \sum_{H \in \mathcal{W}_n} 2^{-|\mathrm{LRM}^+(H)|} \;=\; \mu_n \;\le\; (n + 1)^{-1/4}$$
   by Lemma 2(3) (note this upper bound holds identically regardless of $\gamma_{1, s}$, including when $\mathrm{LRM}^+(H) = \emptyset$, where $2^0 = 1$!). By Lemma 2(1) and the union bound over $s = 1, \dots, t - 1$,
   $$\Pr\bigl[\mathrm{GOOD}_1(G, t) \mid \text{rounds } 1..t-1\bigr] \;\ge\; \frac{|\mathcal{W}_n|}{n!} - (t - 1)\mu_n \;\ge\; \frac{1}{5} - \frac{T_1}{(n+1)^{1/4}} \;\ge\; \frac{1}{10}.$$
   By the chain rule, $\Pr[G \in U_1] \le (9/10)^{T_1}$, so $\mathbb{E}[|U_1|] \le n! \cdot (9/10)^{T_1}$. Fix a deterministic Stage-1 tuple with $|U_1| \le n! \cdot (9/10)^{T_1}$.

2. **Stage 2:** For $n \ge 2^{88}$, we have $n^{1/8} \ge 2^{11} = 2048$ and $\ln n = 8\ln(n^{1/8}) \le 8(n^{1/8} - 1) < 8 n^{1/8}$, so
   $$200\ln n + 310 \;<\; 1600 n^{1/8} + 310 \;<\; 2048 n^{1/8} \;\le\; n^{1/4} \;<\; (n + 1)^{1/4},$$
   hence $T_1 > \frac{(n+1)^{1/4}}{10} - 1 \ge 20\ln n + 30$. As in Lemma 4, this yields $T_2 \cdot \frac{|U_1|}{n!} \le n^2 (9/10)^{T_1} < e^{-3} < \frac{1}{20}$.

   Now draw $(\pi_{2, 1}, \gamma_{2, 1}), \dots, (\pi_{2, T_2}, \gamma_{2, T_2})$ independently and uniformly in $S_n \times \{0, 1\}^n$. Fix any $G \in U_1$ and $t \in [T_2]$, and condition on any realization of Stage-2 rounds $1, \dots, t - 1$. Setting $H := \pi_{2, t} \circ G$ and $\gamma := \gamma_{2, t}$:
   - $\Pr[H \in \mathcal{W}_n] \ge \frac{1}{5}$ (Lemma 2(1));
   - the probability of colliding with any fixed Stage-1 coloring $\gamma_{1, r}$ ($r \in [T_1]$) on $\mathrm{LRM}^+(H)$ is $\mu_n \le (n+1)^{-1/4}$, summing over $r \in [T_1]$ to at most $T_1 \mu_n \le \frac{1}{10}$;
   - for each fixed $s < t$, $\Pr[\pi_{2, s}^{-1}(H) \in U_1] = \frac{|U_1|}{n!}$, summing over $s < t \le T_2$ to at most $T_2 \frac{|U_1|}{n!} < \frac{1}{20}$.
   Hence $\Pr[\mathrm{GOOD}_2(G, t) \mid \text{Stage-2 rounds } 1..t-1] \ge \frac{1}{5} - \frac{1}{10} - \frac{1}{20} = \frac{1}{20}$. By the chain rule and union bound over all $|U_1| \le n!$ elements of $U_1$,
   $$\Pr\bigl[\exists G \in U_1:\; \forall t \in [T_2],\; \neg\mathrm{GOOD}_2(G, t)\bigr] \;\le\; n! \left(\frac{19}{20}\right)^{n^2} \;<\; \exp\!\bigl(n(\ln n - n/20)\bigr) \;<\; 1,$$
   so a valid Stage-2 tuple exists. $\square$

### 5.2. First-Order $\mathbf{AC}^0$ Computability of $f_3 : A \hookrightarrow B(k)$ ($k \ge 3$)

Define $L_3 := \{ <,\; \mathrm{Large},\; D_1,\; \Pi_1,\; \Pi_2,\; \Gamma_1,\; \Gamma_2 \}$ with arities $(2, 1, 1, 3, 4, 2, 3)$, where $\mathcal{A}_n^{(3)}$ encodes the Stage-1 and Stage-2 tuples for $n \ge n_3 = 2^{88}$ ($\Gamma_1(t, j) \iff \gamma_{1, t}(j) = 1$, $\Gamma_2(t_1, t_2, j) \iff \gamma_{2, \mathrm{idx}(t_1, t_2)}(j) = 1$). Given $G \in S_n$ (encoded directly by $E_G$, with isolated vertices identified with fixed points in the non-spanning case):
- Every permutation evaluated in $\mathrm{GOOD}_1(G, t)$, $G \in U_1$, and $\mathrm{GOOD}_2(G, \bar{t})$ is a composition of **at most $4$ permutations** from $\{E_G, \Pi_1, \Pi_2, \Pi_2^{-1}\}$ (at worst $\pi_{1, r'} \circ \pi_{2, \bar{s}}^{-1} \circ \pi_{2, \bar{r}} \circ G$).
- Thus for $n \ge n_3$, the unique winning index $t_1^*(G) \in D_1$ (if $G \notin U_1$) or $\bar{t}_2^*(G) \in [n]^2$ (if $G \in U_1$) is **$\mathbf{FO}(L_3 \cup \{E_G\})$-definable**, and by Lemma 1(4), every edge bit $E_K(u, v)$ and every color bit $C_c(u)$ ($0 \le c < k$, with $C_c(u) \equiv \bot$ for $c \ge 3$) of $K = f_3(G)$ is **$\mathbf{FO}(L_3 \cup \{E_G\})$-computable**!
- Consequently, conjoining the standard $\mathbf{FO}$ domain/codomain well-formedness checks ($E_G$ defines a graph in $A(\ge 3)_n$, or $A(\ge 2)_n$, or $A(\ge 3)_n^{\mathrm{ns}}$; and $(E_K, C_0, \dots, C_{k-1})$ defines a valid $k$-colored cycle cover in $B(k)_n$), the graph relation $K = f_3(G)$ is defined by a single fixed $L_3 \cup \{E_G, E_K, C_0, \dots, C_{k-1}\}$-sentence $\Phi_{3, \mathrm{asymp}}$ for all $n \ge n_3$.
- For $1 \le n < n_3$, under $A(\ge 3)_n$ (spanning or non-spanning), $|A(\ge 3)_n| \le |B(k)_n|$ holds for every $n \ge 1$ by Lemma 2(5), so hardcoding a finite injection $f_3^{(m)}$ for each $1 \le m < n_3$ (with $\Phi_{3, m} \equiv \bot$ for $m \in \{1, 2\}$ spanning) into the single finite sentence $\Phi_3 := \bigl((\forall x\,\mathrm{Large}(x)) \land \Phi_{3, \mathrm{asymp}}\bigr) \lor \bigvee_{m=1}^{n_3 - 1} (\mathrm{ExactSize}_m \land \Phi_{3, m})$ defines an $\mathbf{AC}^0$ embedding $A(\ge 3)_n \hookrightarrow B(k)_n$ for every $n \ge 1$ and every $k \ge 3$. Under $A(\ge 2)_n$, the exact same construction embeds $A(\ge 2)_n \hookrightarrow B(k)_n$ for every $n$ with $|A(\ge 2)_n| \le |B(k)_n|$ (all $n \ge 6$ spanning, $n \ge 7$ non-spanning when $k = 3$; note at $n = 2$, $|A(\ge 2)_2| = 1 > 0 = |B(k)_2|$). This proves Theorem 2. $\square$

---

## 6. Verification Summary

The standalone zero-float verification script [`verify.py`](verify.py) (using strictly `int` and `fractions.Fraction`, zero floats, zero true-division) independently checks:
1. All exact EGF counts and all five elementary bounds in Lemma 2 for $n = 1, \dots, 25$, plus exact rational/integer verification of the tail bound $e^4 / 2^{12} < e^{-3/2} - 1/5$, $e > 163/60 \implies e^3 > 20$, and the $n_1 = 2^{40}$, $n_1^{\mathrm{ns}} = 2^{44}$, $n_3 = 2^{88}$ threshold inequalities.
2. Exhaustive verification over all $n!$ permutations for $n = 3, 4, 5, 6$ of every bijection in Lemma 1 ($\mathrm{Foata}^{-1}$, $\mathrm{Foata}_1^{-1}$, $\mathrm{Foata}_1^{\mathrm{ns},-1}$, $\mathrm{Foata}_2^{-1}$, $\mathrm{Foata}_3^{-1}$) and the exact combinatorial identity $\mu_n = \frac{1}{n!} \sum_{H \in \mathcal{W}_n} 2^{-|\mathrm{LRM}^+(H)|}$.
3. Literal evaluation of the exact $\mathbf{FO}$ graph sentences $\Phi_1(G, H')$ and $\Phi_3(G, K)$ on concrete deterministic Stage-1/Stage-2 structures $\mathcal{A}_n$ across **all** pairs $(G, H')$:
   - Spanning Q1 at $n = 6$: all $70 \times 160 = 11{,}200$ pairs in $B(1)_6 \times A(\ge 3)_6$ (every $G$ matches a unique $H'$, every $H'$ matches $\le 1$ $G$).
   - Non-spanning Q1 at $n = 5$: all $38 \times 75 = 2{,}850$ pairs in $B(1)_5^{\mathrm{ns}} \times A(\ge 3)_5^{\mathrm{ns}}$.
   - Spanning Q3 at $n = 5$: all $24 \times 36 = 864$ pairs in $A(\ge 3)_5 \times B(3)_5$ (confirming both $\mathbf{FO}$-computability of $f_3(G)$ and bijective agreement with $\Phi_3(G, K)$).
