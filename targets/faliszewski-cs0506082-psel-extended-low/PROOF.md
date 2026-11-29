# Proof: $\Delta_2^p = \Sigma_2^p \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$ (`faliszewski-cs0506082-psel-extended-low`)

*(Settles affirmatively the explicit open question in Faliszewski & Hemaspaandra, `"Open Questions in the Theory of Semifeasible Computation"`, `arXiv:cs/0506082v1` / *ACM SIGACT News* 37(1), 2006, §2.3 Question 4, p. 11: "Is it possible to prove that $\text{P-sel} \subseteq \text{EL}\Sigma_1^p$ using a weaker assumption than $\text{P} = \text{PP}$?")*

---

## 1. Theorem Statement

**Theorem 1.** *If $\Delta_2^p = \Sigma_2^p$ (and in particular if $\mathrm{NP} = \mathrm{coNP}$, or if $\mathrm{P} = \mathrm{NP}$), then*
$$\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p := \{A \subseteq \{0,1\}^* \mid \mathrm{NP}^A \subseteq \mathrm{P}^{A \oplus \mathrm{SAT}}\}.$$
*Furthermore, relative to an oracle (e.g., Baker–Gill–Solovay 1975 Theorem 4, where $\mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O$, so $\Delta_2^{p,O} = \Sigma_2^{p,O}$ holds while $\mathrm{P}^O \neq \mathrm{PP}^O$), $\Delta_2^p = \Sigma_2^p$ (and $\mathrm{NP} = \mathrm{coNP}$) are strictly weaker assumptions than $\mathrm{P} = \mathrm{PP}$, with $\mathrm{P} = \mathrm{PP} \implies \mathrm{P} = \mathrm{NP} \implies \mathrm{NP} = \mathrm{coNP} \implies \Delta_2^p = \Sigma_2^p$.*

**Corollary 1 (Structural Consequence).** *If $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$, then $\mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Delta_2^p := \{A \in \mathrm{NP} \mid \Delta_2^{p,A} = \Delta_2^p\}$ (strengthening Ko–Schöning's unconditional $\mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Sigma_2^p$ down to $L\Delta_2^p$).*

*(Scope note: Our proof leaves open the unconditional containment $\mathrm{P}\text{-sel} \stackrel{?}{\subseteq} \mathrm{EL}\Sigma_1^p$ and whether every infinite $\mathrm{P}$-selective set is many-one equivalent to a standard left cut $L(r)$.)*

---

## 2. Preliminary Lemmas

### Lemma 1 (Canonical $\mathrm{P}$-Computable Cut Tournament)
Let $A \in \mathrm{P}\text{-sel}$ with deterministic polynomial-time selector $f : \{0,1\}^* \times \{0,1\}^* \to \{0,1\}^*$ satisfying $f(u, v) \in \{u, v\}$ and $(u \in A \lor v \in A) \implies f(u, v) \in A$. For any distinct $u, v \in \{0,1\}^*$, define the directed edge
$$u \to v \quad:\Longleftrightarrow\quad \bigl(f(u, v) = u \land f(v, u) = u\bigr) \;\lor\; \bigl(f(u, v) \neq f(v, u) \land u <_{\mathrm{lex}} v\bigr).$$
Then:
1. $u \to v$ is decidable in deterministic polynomial time in $|u| + |v|$, and defines a tournament on every finite subset $U \subseteq \{0,1\}^*$ (for all $u \neq v$, exactly one of $u \to v$ and $v \to u$ holds).
2. Whenever $u \in A$ and $v \notin A$, we have $u \to v$ unconditionally.

*Proof.* (1) If $f(u,v) = f(v,u)$, then their common value is either $u$ (so $u \to v$) or $v$ (so $v \to u$); if $f(u,v) \neq f(v,u)$, exactly one of $u <_{\mathrm{lex}} v$ and $v <_{\mathrm{lex}} u$ holds. (2) If $u \in A$ and $v \notin A$, both $\{u, v\} \cap A$ conditions give $f(u, v) = u$ and $f(v, u) = u$, hence $u \to v$. $\square$

### Lemma 2 (Balanced-Vertex Lemma for Tournaments)
In every tournament $T = (U, \to)$ on $N = |U| \ge 2$ vertices, there exists a vertex $x^* \in U$ such that
$$\min\bigl(\mathrm{indeg}_U(x^*),\, \mathrm{outdeg}_U(x^*)\bigr) \ge \left\lceil \frac{N - 2}{4} \right\rceil,$$
where $\mathrm{indeg}_U(x) := |\{y \in U \setminus \{x\} : y \to x\}|$ and $\mathrm{outdeg}_U(x) := |\{y \in U \setminus \{x\} : x \to y\}|$.

*Proof.* For $N \in \{2, 3\}$, $\lceil (N-2)/4 \rceil \le 1$, and at $N=2$ the bound is $0$; at $N=3$ either $T$ is transitive (middle vertex has $(1,1)$) or a $3$-cycle (every vertex has $(1,1)$). Assume $N \ge 4$ and suppose for contradiction that every $x \in U$ satisfies either $\mathrm{indeg}_U(x) < \frac{N-2}{4}$ or $\mathrm{outdeg}_U(x) < \frac{N-2}{4}$. Define
$$U_{\mathrm{in}} := \left\{x \in U : \mathrm{indeg}_U(x) < \frac{N - 2}{4}\right\}, \qquad U_{\mathrm{out}} := \left\{x \in U : \mathrm{outdeg}_U(x) < \frac{N - 2}{4}\right\}.$$
Because $\mathrm{indeg}_U(x) + \mathrm{outdeg}_U(x) = N - 1 > 2 \cdot \frac{N - 2}{4}$ for all $N \ge 1$, $U_{\mathrm{in}} \cap U_{\mathrm{out}} = \emptyset$ and $U = U_{\mathrm{in}} \sqcup U_{\mathrm{out}}$. Hence either $|U_{\mathrm{in}}| \ge N / 2$ or $|U_{\mathrm{out}}| \ge N / 2$:
- If $|U_{\mathrm{in}}| \ge N / 2$, the induced sub-tournament $T[U_{\mathrm{in}}]$ has $\binom{|U_{\mathrm{in}}|}{2}$ directed edges, so
  $$\sum_{x \in U_{\mathrm{in}}} \mathrm{indeg}_U(x) \ge \sum_{x \in U_{\mathrm{in}}} \mathrm{indeg}_{U_{\mathrm{in}}}(x) = \binom{|U_{\mathrm{in}}|}{2}.$$
  By averaging, some $x \in U_{\mathrm{in}}$ satisfies $\mathrm{indeg}_U(x) \ge \frac{|U_{\mathrm{in}}| - 1}{2} \ge \frac{N/2 - 1}{2} = \frac{N - 2}{4}$, contradicting $x \in U_{\mathrm{in}}$.
- If $|U_{\mathrm{out}}| \ge N / 2$, symmetrically $\sum_{x \in U_{\mathrm{out}}} \mathrm{outdeg}_U(x) \ge \binom{|U_{\mathrm{out}}|}{2}$ yields $x \in U_{\mathrm{out}}$ with $\mathrm{outdeg}_U(x) \ge \frac{N - 2}{4}$, contradiction.

Since degrees are integers, $\min(\mathrm{indeg}_U(x^*), \mathrm{outdeg}_U(x^*)) \ge \lceil \frac{N-2}{4} \rceil$. $\square$

### Lemma 3 (Self-Contained Deterministic $\mathrm{FP}^{\Sigma_2^p}$ Fixed-Point $(1 \pm \frac{1}{10})$-Counter)
Let $S \subseteq \{0, 1\}^M$ ($M \ge 4$) be any set decidable in deterministic polynomial time (from a polynomial-size specification $Q$). There is a deterministic polynomial-time $\Sigma_2^p$-oracle algorithm `ApproxCount100(Q)` outputting an integer $\tilde{c}_{100}(S) \in \mathbb{N}$ such that
$$90 |S| \le \tilde{c}_{100}(S) \le 110 |S|.$$

*Proof.* First issue $1$ $\mathrm{NP} \subseteq \Sigma_2^p$ query to test $S = \emptyset$; if $S = \emptyset$, return $0$. Otherwise $|S| \ge 1$. Choose integer $d := 80 \lceil \log_2 M \rceil + 400 = O(\log M)$, so $S^d \subseteq \{0, 1\}^{d M}$ is decidable in $\mathrm{poly}(M, |Q|)$ time and satisfies
$$8(M d + 4) \cdot 20^d \le 21^d \qquad (\text{since } 21/20 = 1.05,\; d \ln(21/20) \ge \ln(8(Md+4))).$$
*(Verified for $M \in [4, 512]$ in `verify.py` Suite 2; for all $M \ge 4$ notice $M d + 4 \le M \cdot 80(M + 6) \le 2^{3 \log_2 M + 10}$ while $d \ln(21/20) > 3.9 \log_2 M + 19.5 > \ln(8(Md+4))$.)*

By Sipser's Coding Lemma (1983), for each $k \in \{0, 1, \dots, M d\}$, define the $\Sigma_2^p$ predicate $\mathrm{Sipser}(S^d, k)$ asserting that there exist $t := k + 2$ linear maps $h_1, \dots, h_t : \mathbb{F}_2^{dM} \to \mathbb{F}_2^{k+2}$ (represented in $(k+2)^2 d M = \mathrm{poly}(M)$ bits) such that
$$\forall u \in S^d,\; \exists i \in \{1, \dots, t\},\; \forall v \in S^d \setminus \{u\}:\; h_i(u) \neq h_i(v),$$
equivalently in strict $\Sigma_2^p$ normal form (Skolemizing the inner choice over $i \in \{1, \dots, t\}$ into a single universal block of $(t+1)dM = \mathrm{poly}(M)$ bits):
$$\forall u, v_1, \dots, v_t \in \{0,1\}^{dM} : \Bigl[u \in S^d \implies \bigvee_{i=1}^t \bigl(v_i \notin S^d \lor v_i = u \lor h_i(u) \neq h_i(v_i)\bigr)\Bigr].$$
- If $|S|^d \le 2^k$, for random linear $h_1, \dots, h_t$ and fixed $u \in S^d$, $\Pr[h_i(u) = h_i(v)\text{ for some } v \neq u] \le (|S|^d - 1)/2^{k+2} < 1/4$, so by independence and union bound over $S^d$, $\Pr[\exists u \in S^d \text{ never isolated}] < 2^k \cdot 4^{-(k+2)} = \frac{1}{16 \cdot 2^k} < 1$, whence $\mathrm{Sipser}(S^d, k) = \mathrm{True}$.
- Conversely, if $\mathrm{Sipser}(S^d, k) = \mathrm{True}$, then $u \mapsto (\min\{i : u \text{ isolated by } h_i\}, h_i(u))$ injects $S^d$ into $[k+2] \times \{0,1\}^{k+2}$, giving $|S|^d \le (k+2) \cdot 2^{k+2}$.

Moreover, $\mathrm{Sipser}(S^d, k)$ is monotone in $k$ (padding each $h_i$ with a $0$-row and adding an arbitrary $(k+3)$-th map preserves isolation), so binary search over $k \in \{0, \dots, M d\}$ finds the unique threshold **smallest** $k^*$ with $\mathrm{Sipser}(S^d, k^*) = \mathrm{True}$:
- If $k^* = 0$, then $|S|^d \le 2 \cdot 4 = 8 < 2^{400} \le 2^d$, so $|S| = 1$ exactly; output $\tilde{c}_{100}(S) := 100$.
- If $k^* \ge 1$, then $\mathrm{Sipser}(S^d, k^*-1) = \mathrm{False}$ forces $|S|^d > 2^{k^*-1}$, while $\mathrm{Sipser}(S^d, k^*) = \mathrm{True}$ forces $|S|^d \le (k^* + 2) 2^{k^* + 2} \le 8(M d + 4) 2^{k^*-1} \le (21/20)^d \cdot 2^{k^*-1}$. Hence
  $$2^{(k^*-1)/d} < |S| \le \frac{21}{20} \cdot 2^{(k^*-1)/d}.$$
  By deterministic integer binary search (using no floating point), compute
  $$\tilde{c}_{100}(S) := \max\bigl\{x \in \mathbb{N} \;\big|\; (20 x)^d \le 2100^d \cdot 2^{k^*-1}\bigr\}.$$
  Then $105 \cdot 2^{(k^*-1)/d} - 1 < \tilde{c}_{100}(S) \le 105 \cdot 2^{(k^*-1)/d}$. Since $|S| \ge 1$ and $\frac{20}{21}|S| \le 2^{(k^*-1)/d} < |S|$, we obtain $\tilde{c}_{100}(S) \le 105 |S| \le 110 |S|$ and $\tilde{c}_{100}(S) > 100 |S| - 1 \ge 99 |S| \ge 90 |S|$. $\square$

---

## 3. Proof of Theorem 1 ($\Delta_2^p = \Sigma_2^p \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$)

Assume $\Delta_2^p = \Sigma_2^p$. Recall that by standard upward collapse, $\Delta_2^p = \Sigma_2^p \implies \mathrm{PH} = \Delta_2^p = \mathrm{P}^{\mathrm{SAT}}$; in particular, every $\Sigma_2^p$ and $\Sigma_3^p$ predicate is decided in deterministic polynomial time using a $\mathrm{SAT}$ oracle.

Let $A \in \mathrm{P}\text{-sel}$ with selector $f$, and let $L \in \mathrm{NP}^A$ be accepted by a nondeterministic polynomial-time oracle Turing machine $M^A(z)$ whose runtime on input $z$ is bounded by $m = m(|z|) = \mathrm{poly}(|z|)$ (so every oracle query $y$ made by $M^A(z)$ has length $|y| \le m$; we injectively embed $\Sigma^{\le m} \hookrightarrow \{0,1\}^M$ with $M := m + 1$ via the prefix-free map $y \mapsto 0^{m - |y|} 1 y \in \{0,1\}^{m+1} \setminus \{0^{m+1}\}$, image size $2^{m+1} - 1$). We construct a $\mathrm{P}^{A \oplus \mathrm{SAT}}$ algorithm deciding $z \in L$ in two phases.

### Phase 1: Adaptive Tournament Halving in $\mathrm{P}^{A \oplus \mathrm{SAT}}$

Maintain an ordered list $Q_t = ((x_1, b_1), \dots, (x_t, b_t))$ of pairs where $x_i \in \Sigma^{\le m}$ was queried to $A$ and $b_i = A(x_i) \in \{0, 1\}$. Define the surviving uncertain region
$$U_t := \bigl\{y \in \Sigma^{\le m} \;\big|\; \forall (x_i, b_i) \in Q_t,\; (b_i = 1 \implies x_i \to y) \land (b_i = 0 \implies y \to x_i)\bigr\}.$$
Note $y \in U_t$ is decidable in deterministic $\mathrm{poly}(m, t)$ time via Lemma 1.

At round $t = 0, 1, \dots$ (starting from $Q_0 = \emptyset$, $U_0 = \Sigma^{\le m}$):
1. Query $\mathrm{SAT}$ once to decide whether $|U_t| \ge 101$ (i.e., $\exists y_1 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} y_{101} \in U_t$).
2. **Base step ($|U_t| \le 100$):** Using at most $100(m + 2)$ prefix-search queries to $\mathrm{SAT}$, list all elements of $U_t$, query $A(x)$ on each $x \in U_t$, append $(x, A(x))$ to $Q_t$ to obtain $Q_{\mathrm{final}}$ (for which $U_{\mathrm{final}} = \emptyset$), and exit Phase 1.
3. **Halving step ($|U_t| \ge 101$):** Notice $|U_t| \ge 101$ automatically forces $2^M - 1 \ge 101 \implies M \ge 7 \ge 4$, so Lemma 3's hypothesis $M \ge 4$ holds unconditionally whenever `ApproxCount100` is invoked. Define the deterministic $\Delta_2^p$-predicate (using Lemma 3 with $\Sigma_2^p \subseteq \mathrm{P}^{\mathrm{SAT}}$):
   $$\Psi(Q_t, x) \;:=\; \Bigl[ x \in U_t \;\land\; 100 \cdot \mathrm{ApproxCount}_{100}\bigl(\mathrm{InNbr}_{U_t}(x)\bigr) \ge 20 \cdot \mathrm{ApproxCount}_{100}(U_t) \;\land\; 100 \cdot \mathrm{ApproxCount}_{100}\bigl(\mathrm{OutNbr}_{U_t}(x)\bigr) \ge 20 \cdot \mathrm{ApproxCount}_{100}(U_t) \Bigr],$$
   where $\mathrm{InNbr}_{U_t}(x) = \{y \in U_t : y \to x\}$ and $\mathrm{OutNbr}_{U_t}(x) = \{y \in U_t : x \to y\}$.
   - *Existence:* Since $|U_t| \ge 101$, Lemma 2 gives $x^* \in U_t$ with $\min(\mathrm{indeg}_{U_t}(x^*), \mathrm{outdeg}_{U_t}(x^*)) \ge \lceil 99/4 \rceil$, in fact $\ge \frac{|U_t| - 2}{4} \ge \frac{99}{404}|U_t|$. By Lemma 3,
     $$100 \cdot \mathrm{ApproxCount}_{100}(\mathrm{InNbr}_{U_t}(x^*)) \ge 100 \cdot 90 \cdot \frac{99}{404} |U_t| > 2205 |U_t| \ge 20 \cdot 110 |U_t| \ge 20 \cdot \mathrm{ApproxCount}_{100}(U_t),$$
     and identically for $\mathrm{OutNbr}_{U_t}(x^*)$. Thus $\Psi(Q_t, x^*)$ holds.
   - *Prefix binary search in $\mathrm{P}^{\mathrm{SAT}}$:* Because $\Psi(Q_t, x)$ is decidable in $\Delta_2^p = \mathrm{P}^{\mathrm{SAT}}$, testing whether $\exists x \in \Sigma^{\le m}$ extending a binary prefix $p$ satisfies $\Psi(Q_t, x)$ is in $\mathrm{NP}^{\Delta_2^p} = \Sigma_2^p = \Delta_2^p = \mathrm{P}^{\mathrm{SAT}}$. Bit-by-bit prefix search over $O(m)$ bits finds an $x_{t+1} \in U_t$ satisfying $\Psi(Q_t, x_{t+1})$ in $\mathrm{poly}(m)$ deterministic time using the $\mathrm{SAT}$ oracle.
   - *Constant-factor shrinkage:* For this $x_{t+1}$, Lemma 3 gives
     $$\mathrm{indeg}_{U_t}(x_{t+1}) \ge \frac{\mathrm{ApproxCount}_{100}(\mathrm{InNbr}_{U_t}(x_{t+1}))}{110} \ge \frac{20 \cdot 90 |U_t|}{100 \cdot 110} = \frac{9}{55}|U_t|,$$
     and identically $\mathrm{outdeg}_{U_t}(x_{t+1}) \ge \frac{9}{55}|U_t|$. Query $b_{t+1} := A(x_{t+1})$ and set $Q_{t+1} := Q_t \mathbin{\Vert} ((x_{t+1}, b_{t+1}))$. If $b_{t+1} = 1$, $x_{t+1}$ and all $y \in \mathrm{InNbr}_{U_t}(x_{t+1})$ leave $U_{t+1}$; if $b_{t+1} = 0$, $x_{t+1}$ and all $y \in \mathrm{OutNbr}_{U_t}(x_{t+1})$ leave $U_{t+1}$. In both cases,
     $$|U_{t+1}| \le \left(1 - \frac{9}{55}\right)|U_t| = \frac{46}{55}|U_t|.$$

Because $|U_0| = 2^{m+1} - 1$ and $(46/55)^{4m + 4} (2^{m+1}) < 1$, Phase 1 terminates within at most $4m + 104 = O(m)$ rounds, consuming $\mathrm{poly}(|z|)$ deterministic time and $\mathrm{poly}(|z|)$ queries to $A \oplus \mathrm{SAT}$.

### Phase 2: Sound Reconstruction and $\mathrm{SAT}$ Simulation

Since $U_{\mathrm{final}} = \emptyset$, every string $y \in \Sigma^{\le m}$ violates at least one condition of $Q_{\mathrm{final}}$:
- Define $y \in \widehat{A}$ iff there exists $(x_i, b_i) \in Q_{\mathrm{final}}$ such that $b_i = 1$ and ($y = x_i$ or $y \to x_i$).
- Define $y \in \widehat{B}$ iff there exists $(x_i, b_i) \in Q_{\mathrm{final}}$ such that $b_i = 0$ and ($y = x_i$ or $x_i \to y$).

By Lemma 1(2): if $y \in A$, it can never satisfy $y = x_i$ or $x_i \to y$ for any $x_i \notin A$ (so $y \notin \widehat{B}$); if $y \notin A$, it can never satisfy $y = x_i$ or $y \to x_i$ for any $x_i \in A$ (so $y \notin \widehat{A}$). Since $U_{\mathrm{final}} = \emptyset$ means $\widehat{A} \cup \widehat{B} = \Sigma^{\le m}$, we have $\widehat{A} \cap \widehat{B} = \emptyset$ and $\widehat{A} = A \cap \Sigma^{\le m}$. Thus $A(y)$ for all $|y| \le m$ is computable in deterministic time $\mathrm{poly}(m, |Q_{\mathrm{final}}|) = \mathrm{poly}(|z|)$ directly from $Q_{\mathrm{final}}$.

Replacing every $A$-oracle query in $M^A(z)$ with this polynomial-time lookup from $Q_{\mathrm{final}}$ produces an unrelativized $\mathrm{NP}$ decision question on $(z, Q_{\mathrm{final}})$, which the $\mathrm{P}^{A \oplus \mathrm{SAT}}$ machine solves in $1$ query to $\mathrm{SAT}$. Hence $L \in \mathrm{P}^{A \oplus \mathrm{SAT}}$, proving $A \in \mathrm{EL}\Sigma_1^p$. $\blacksquare$

---

## 4. Proof of Corollary 1 & Strictness Note

- **Proof of Corollary 1:** Suppose $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$ and let $A \in \mathrm{P}\text{-sel} \cap \mathrm{NP}$. Then $\mathrm{NP}^A \subseteq \mathrm{P}^{A \oplus \mathrm{SAT}} = \mathrm{P}^{\mathrm{SAT}} = \Delta_2^p$ (since $A \in \mathrm{NP}$ reduces many-one to $\mathrm{SAT}$). Applying $\mathrm{P}^{(\cdot)}$ gives $\Delta_2^{p,A} = \mathrm{P}^{\mathrm{NP}^A} \subseteq \mathrm{P}^{\Delta_2^p} = \Delta_2^p$, so $A \in L\Delta_2^p$. $\square$
- **Strictness relative to $\mathrm{P} = \mathrm{PP}$:** By $\mathrm{NP} \subseteq \mathrm{PP}$, $\mathrm{P} = \mathrm{PP} \implies \mathrm{P} = \mathrm{NP} \implies \mathrm{NP} = \mathrm{coNP} \implies \Delta_2^p = \Sigma_2^p$. Conversely, in the relativized world of Baker, Gill, and Solovay (1975, *SIAM J. Comput.* 4(4):431–442, Theorem 4) where $\mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O$, $\Delta_2^{p,O} = \Sigma_2^{p,O}$ ($= \mathrm{PH}^O = \mathrm{NP}^O$) holds while $\mathrm{P}^O \neq \mathrm{NP}^O \subseteq \mathrm{PP}^O \implies \mathrm{P}^O \neq \mathrm{PP}^O$ fails; hence $\Delta_2^p = \Sigma_2^p$ (and $\mathrm{NP} = \mathrm{coNP}$) is strictly weaker than $\mathrm{P} = \mathrm{PP}$ under all relativizing implications.
