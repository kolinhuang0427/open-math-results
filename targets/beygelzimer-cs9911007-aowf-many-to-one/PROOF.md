# Tight Ambiguity Bounds for Strong, Total, (Commutative,) Associative One-Way Functions

**Targets resolved:**
- A. Beygelzimer, L. A. Hemaspaandra, C. M. Homan, and J. Rothe, *One-Way Functions in Worst-Case Cryptography: Algebraic and Security Properties*, *SIGACT News* **30**(4):25–40, 1999 (`arXiv:cs/9911007v1`, `doi:10.1145/337885.337891`), §`s:progress-hom` (closing the gap between Homan's $O(n)$-to-one upper bound and $f^{-1}$-to-one lower bound, and resolving the degree of many-to-one-ness for **commutative**, strong, total, associative OWFs).
- C. M. Homan, *Low Ambiguity in Strong, Total, Associative, One-Way Functions*, `arXiv:cs/0010005v1` (2000; journal version *Tight lower bounds on the ambiguity of strong, total, associative, one-way functions*, *JCSS* **68**(3):657–674, 2004, `doi:10.1016/j.jcss.2003.10.004`), §6 Open Problems 1 and 2.

*(Non-peer-reviewed proof, not formalized in Lean 4. All conventions follow `cs/9911007` and `cs/0010005`: $\Sigma = \{0, 1\}$, $\log = \log_2$, total binary $\sigma : \Sigma^* \times \Sigma^* \to \Sigma^*$, $\sigma$ is $h(n)$-to-one if $|\sigma^{-1}(z)| \le h(|z|)$ for every $z \in \mathrm{im}(\sigma)$, and $\sigma$ is honest if $\exists$ polynomial $p$ such that $\forall z \in \mathrm{im}(\sigma)\ \exists (s, t) \in \sigma^{-1}(z)$ with $|s| + |t| \le p(|z|)$.)*

---

## Summary of Results

1. **Theorem 1 (Non-commutative upper bound — Open Problem 1):**
   If $L \notin \mathrm{P}$ is accepted by a polynomial-time NTM $M$ making at most $f(|x|)$ accepting paths on input $x$ (with $f : \mathbb{N} \to \mathbb{N}$ nondecreasing and $f(n) \ge 1$), then for **every fixed integer $m \ge 1$**, there exists a strong, total, associative, honest, polynomial-time one-way function $\sigma_m : \Sigma^* \times \Sigma^* \to \Sigma^*$ that is $O((\log n)^{1/m} \cdot (f(n))^2)$-to-one (with $|\sigma_m(s, t)| < (\max\{2, |s|, |t|\})^{2^m + 4}$ universally for **all** $s, t \in \Sigma^*$, and $< (\max\{2, |s|, |t|\})^{2^m + 3}$ for all sufficiently large $\max\{|s|, |t|\}$).
   - **Corollary 1.1:** If $\mathrm{P} \neq \mathrm{UP}$, then for every fixed integer $m \ge 1$, there exists an **$O((\log n)^{1/m})$-to-one** strong, total, associative, honest, polynomial-time OWF (exponentially improving Homan's $O(n)$-to-one bound).

2. **Theorem 2 (Commutative upper bound — Open Problem 2):**
   Under the same hypothesis on $(L, M, f)$, for **every fixed integer $m \ge 1$**, there exists a strong, total, **commutative**, associative, honest, polynomial-time one-way function $\sigma^{\mathrm{c}}_m : \Sigma^* \times \Sigma^* \to \Sigma^*$ that is $O(2^{(\log n)^{1/m}} \cdot (f(n))^2)$-to-one.
   - **Corollary 2.1:** If $\mathrm{P} \neq \mathrm{UP}$, then for every fixed integer $m \ge 1$, there exists an **$O(2^{(\log n)^{1/m}})$-to-one** (in particular, $n^{o(1)}$-to-one for $m \ge 2$, and $O(n)$-to-one for $m = 1$) strong, total, commutative, associative, honest, polynomial-time OWF (improving Homan's omitted $2^{O(n)}$-to-one construction).
   - **Corollary 2.2:** $\mathrm{P} \neq \mathrm{FewP}$ if and only if there exists an $n^{O(1)}$-to-one strong, total, **commutative**, associative, honest, polynomial-time OWF.

3. **Theorem 3 (Information-theoretic lower bounds for commutative operations — sharp separation):**
   - **(a) Polynomial output length:** Let $\sigma : \Sigma^* \times \Sigma^* \to \Sigma^*$ be any (not necessarily computable) total, commutative, associative function satisfying $|\sigma(s, t)| < (\max\{2, |s|, |t|\})^j$ for some integer $j \ge 2$. Then for every fixed real $c > 0$ and $D \ge 1$, $\sigma$ is **not** $O(2^{c(\log\log n)^D})$-to-one. In particular, $\sigma$ is **not** $(\log n)^{O(1)}$-to-one — sharply separating commutative from non-commutative AOWFs (Corollary 1.1 achieves $O((\log n)^{1/m})$).
   - **(b) Linear output length:** Let $\sigma : \Sigma^* \times \Sigma^* \to \Sigma^*$ be any total, commutative, associative function satisfying $|\sigma(s, t)| \le C(|s| + |t| + 1)$ for some constant $C \ge 1$. Then $\sigma$ is **not** $n^{O(1)}$-to-one — in contrast to non-commutative concatenation / Homan's $O(n)$-to-one AOWF, which satisfies $|\sigma(s, t)| \le |s| + |t| + 3$.

4. **Theorem 4 (Sharpened non-commutative lower bound):**
   For every total, associative function $\sigma : \Sigma^* \times \Sigma^* \to \Sigma^*$ satisfying $|\sigma(s, t)| < (\max\{2, |s|, |t|\})^j$ ($j \ge 2$), $\sigma$ is **not** $o(g_{j+1}(n))$-to-one, where $g_{j+1}(n) := \max\{r \in \mathbb{N}^+ : f_{j+1}(r) \le n\}$ inverts $f_{j+1}(r) := \lceil 2 \log r \rceil^{(j+1)^{\lceil \log r \rceil}}$ ($f_{j+1}(1) := 1$). This sharpens Homan's exponent parameter $l = j^2$ to $l = j + 1$, giving
   $$g_{j+1}(n) = \Omega\!\left(\left(\frac{\log n}{\log\log\log n}\right)^{1/\log(j+1)}\right).$$
   For fixed $m \ge 1$, Theorem 1 achieves universal degree $j = 2^m + 4$ (and asymptotic degree $2^m + 3$ for large inputs) and ambiguity $O((\log n)^{1/m})$, whose exponent $1/m$ matches Theorem 4's lower-bound exponent $1/\log(2^m + 5)$ asymptotically ($m/\log(2^m + 5) \to 1$ as $m \to \infty$).

---

## 1. Common Self-Delimiting Encoding & Witness Framework

Fix an integer $m \ge 1$.

- **Bit-doubling and witness pairing:** Define $\mathrm{dbl} : \Sigma^* \to \Sigma^*$ homomorphically by $\mathrm{dbl}(0) = 00$ and $\mathrm{dbl}(1) = 01$ ($|\mathrm{dbl}(u)| = 2|u|$). Define the injective linear-time witness pairing $\mathrm{pair}(x, w) := \mathrm{dbl}(x)\,10\,w$ ($|\mathrm{pair}(x, w)| = 2|x| + 2 + |w| > |x|$), which is uniquely inverted in linear time by reading $2$-bit blocks until the first $10$. (We reserve $\langle \cdot, \cdot \rangle : \Sigma^* \times \Sigma^* \to \Sigma^*$ exclusively for a standard total bijective polynomial-time pairing function.)
- **List encoding with length padding:** For any finite list $\mathbf{u} = [u_1, \dots, u_k]$ of strings in $\Sigma^*$ with $k \ge 2$, define
  $$\mathrm{code}(\mathbf{u}) := \mathrm{dbl}(u_1)\,10\,\mathrm{dbl}(u_2)\,10\,\cdots\,10\,\mathrm{dbl}(u_k)\,11,$$
  $$S(\mathbf{u}) := \sum_{i=1}^k (|u_i| + 2), \qquad L_m(\mathbf{u}) := 2^{k^m} \cdot S(\mathbf{u}).$$
  Note $|\mathrm{code}(\mathbf{u})| = 2\sum_{i=1}^k (|u_i| + 1) = 2 S(\mathbf{u}) - 2k$. Since $k \ge 2$ and $m \ge 1$, we have $2^{k^m} \ge 4$, so for every $\mathrm{tag} \in \{00, 01, 10, 11\}$,
  $$\mathrm{pad} := L_m(\mathbf{u}) - 2 - |\mathrm{code}(\mathbf{u})| \ge 4 S(\mathbf{u}) - 2 - (2 S(\mathbf{u}) - 2k) = 2 S(\mathbf{u}) + 2k - 2 \ge 10 > 0.$$
  Define
  $$\mathrm{enc}_m(\mathrm{tag}, \mathbf{u}) := \mathrm{tag}\,\mathrm{code}(\mathbf{u})\,0^{\mathrm{pad}},$$
  which has exact length $L_m(\mathbf{u})$.
- **Unique decodability:** Given $w \in \Sigma^*$, $\mathrm{dec}_m(w)$ reads the first $2$ bits as $\mathrm{tag}$, parses $2$-bit blocks ($00 \mapsto 0$, $01 \mapsto 1$, $10 \mapsto$ next item, $11 \mapsto$ end of list), rejects if fewer than $2$ items appear or no $11$ occurs or any bit after $11$ is $1$, short-circuits and rejects whenever $k^m > \lfloor \log_2 |w| \rfloor$ (avoiding constructing $2^{k^m}$ on adversarial high-$k$ inputs), and otherwise accepts returning $(\mathrm{tag}, \mathbf{u})$ if and only if $|w| = L_m(\mathbf{u})$. This runs in $O(|w|)$ deterministic time and uniquely recovers $(\mathrm{tag}, \mathbf{u})$.
- **Length-lexicographic sorting (for Theorem 2):** Write $u \preceq_{\mathrm{ll}} v$ if $|u| < |v|$, or $|u| = |v|$ and $u \le_{\mathrm{lex}} v$. For a nonempty finite multiset $M$, let $\mathrm{sort}(M)$ be its unique nondecreasing list under $\preceq_{\mathrm{ll}}$. Define $\mathrm{dec}_m^{\mathrm{s}}(w)$ identically to $\mathrm{dec}_m(w)$ except it additionally requires the decoded list $\mathbf{u}$ to be sorted under $\preceq_{\mathrm{ll}}$ (so it encodes a unique multiset $M$ with $|M| \ge 2$).
- **Witness map:** Fix $L \notin \mathrm{P}$, a polynomial-time NTM $M$ accepting $L$ with runtime bounded by a nondecreasing polynomial $\rho$ (so every witness $w \in \mathrm{WIT}_M(x)$ has $|w| \le \rho(|x|)$), and a nondecreasing function $f : \mathbb{N} \to \mathbb{N}$ with $f(r) \ge \max(1, |\mathrm{WIT}_M(x)|)$ for all $|x| \le r$.
- **Parser $\varphi$ (resp. $\varphi^{\mathrm{s}}$):** On input $z \in \Sigma^*$, define $\varphi(z) = (\mathrm{hdr}(z), \mathbf{L}(z)) \in \{G, E, W\} \times (\Sigma^*)^+$ by the first matching rule:
  1. If $z = 00\,w$ and $\mathrm{dec}_m(w) = (\mathrm{tag}, \mathbf{u})$ (resp. $\mathrm{dec}_m^{\mathrm{s}}(w) = (\mathrm{tag}, \mathbf{u})$): return $(G, \mathbf{u})$. *(Here $|\mathbf{u}| \ge 2$.)*
  2. If $z = 11$: return $(E, [\varepsilon])$.
  3. If $z = 10\,\mathrm{pair}(x, w)$ with $w \in \mathrm{WIT}_M(x)$: return $(W, [x])$.
  4. If $z = 01\,u$ ($u \in \Sigma^*$): return $(G, [u])$.
  5. Otherwise: return $(G, [z])$.

  The five cases are mutually exclusive and exhaustive (prefixes $00$, exact $11$, $10$, $01$, other), computable in deterministic $\mathrm{poly}(|z|)$ time, and always produce a nonempty list/multiset.

- **Key Preimage Lemma (Lemma 1.1):** For every nonempty list $\mathbf{u}$ (resp. multiset $M$) with every element of length at most $n$:
  - If $|\mathbf{u}| \ge 2$, then $|\{z \in \Sigma^* : \mathbf{L}(z) = \mathbf{u}\}| = 4$.
  - If $|\mathbf{u}| = 1$, say $\mathbf{u} = [u]$ with $|u| \le n$, then $|\{z \in \Sigma^* : \mathbf{L}(z) = [u]\}| \le f(n) + 3$.
  In both cases (since $f(n) \ge 1$), $|\{z \in \Sigma^* : \mathbf{L}(z) = \mathbf{u}\}| \le f(n) + 3$.
  *Proof:* If $|\mathbf{u}| \ge 2$, only Case 1 can yield $\mathbf{u}$, giving exactly one string $00\,\mathrm{enc}_m(\mathrm{tag}, \mathbf{u})$ per $\mathrm{tag} \in \{00, 01, 10, 11\}$. If $\mathbf{u} = [u]$, Case 1 cannot apply; Case 2 yields at most $1$ string ($11$, only if $u = \varepsilon$); Case 3 yields $|\mathrm{WIT}_M(u)| \le f(|u|) \le f(n)$ strings; Case 4 yields $1$ string ($01\,u$); Case 5 yields at most $1$ string ($u$). Total $\le f(n) + 3$. $\square$

- **Polynomial Length Lemma (Lemma 1.2):** For any $s, t \in \Sigma^*$ with $\mathbf{L}(s) = \mathbf{u}_1$ ($k_1 = |\mathbf{u}_1|$) and $\mathbf{L}(t) = \mathbf{u}_2$ ($k_2 = |\mathbf{u}_2|$),
  $$2 + L_m(\mathbf{u}_1 \mathbin{+\mkern-8mu+} \mathbf{u}_2) \le 2 + (2|s| + 4)^{2^{m-1}} (2|t| + 4)^{2^{m-1}} (|s| + |t| + 4).$$
  *Proof:* For $s$: if $k_1 \ge 2$ (Case 1), then $|s| = 2 + 2^{k_1^m} S(\mathbf{u}_1)$, so $2^{k_1^m} < |s| < 2|s| + 4$ and $S(\mathbf{u}_1) < |s| < |s| + 2$. If $k_1 = 1$ (Cases 2–5), write $\mathbf{u}_1 = [u]$; then $|u| \le |s|$ (since $|\varepsilon| = 0 < 2$, $|x| < |\mathrm{pair}(x, w)| < |s|$, $|u| = |s| - 2$, $|s| = |s|$), so $S(\mathbf{u}_1) = |u| + 2 \le |s| + 2$ and $2^{k_1^m} = 2 \le 2|s| + 4$. The same bounds hold for $t$. By convexity of $x \mapsto x^m$ on $[0, \infty)$ ($m \ge 1$), $\bigl(\frac{k_1 + k_2}{2}\bigr)^m \le \frac{k_1^m + k_2^m}{2}$, so $(k_1 + k_2)^m \le 2^{m-1}(k_1^m + k_2^m)$. Hence
  $$2^{(k_1 + k_2)^m} \le (2^{k_1^m})^{2^{m-1}} (2^{k_2^m})^{2^{m-1}} \le (2|s| + 4)^{2^{m-1}} (2|t| + 4)^{2^{m-1}},$$
  and $S(\mathbf{u}_1 \mathbin{+\mkern-8mu+} \mathbf{u}_2) = S(\mathbf{u}_1) + S(\mathbf{u}_2) \le |s| + |t| + 4$. $\square$

  Put $M := \max\{2, |s|, |t|\}$. We verify the **universal** polynomial bound $2 + L_m(\mathbf{u}_1 \mathbin{+\mkern-8mu+} \mathbf{u}_2) < M^{2^m + 4}$ for **all** $s, t \in \Sigma^*$ and all $m \ge 1$ (and note $2 + 4^{2^m + 1} M^{2^m + 1} < M^{2^m + 3}$ for all sufficiently large $M$):
  - *Case $k_1 = k_2 = 1$:* $S(\mathbf{u}_1), S(\mathbf{u}_2) \le M + 2$, so $S(\mathbf{u}_1) + S(\mathbf{u}_2) \le 2M + 4 \le 4M$ (since $M \ge 2$). Thus $2 + 2^{2^m}(S(\mathbf{u}_1) + S(\mathbf{u}_2)) \le 2 + 2^{2^m + 2} M \le 2 + M^{2^m + 3} < 2 M^{2^m + 3} \le M^{2^m + 4}$.
  - *Case $k_1 \ge 2, k_2 = 1$ (symmetrically $k_1 = 1, k_2 \ge 2$):* $S_1 := S(\mathbf{u}_1) \ge 4$ and $|s| = 2 + 2^{k_1^m} S_1$ imply $2^{k_1^m} < M/4$, $S_1 < M/4$, and $M \ge 2 + 4 \cdot 4 = 18$. Hence $S_1 + S_2 < M/4 + M + 2 < 2M$, and by convexity $2^{(k_1+1)^m} \le (2^{k_1^m} \cdot 2)^{2^{m-1}} < (M/2)^{2^{m-1}} < M^{2^{m-1}}$. Thus $2 + 2^{(k_1+1)^m}(S_1 + S_2) < 2 + 2 M^{2^{m-1} + 1} < M^{2^m + 4}$.
  - *Case $k_1 \ge 2, k_2 \ge 2$:* $2^{k_1^m}, 2^{k_2^m}, S_1, S_2 < M/4$ and $M \ge 18$, so $S_1 + S_2 < M/2$ and $2^{(k_1+k_2)^m} < (M^2/16)^{2^{m-1}} < M^{2^m}/16$, yielding $2 + L_m(\mathbf{u}_1 \mathbin{+\mkern-8mu+} \mathbf{u}_2) < 2 + M^{2^m + 1}/32 < M^{2^m + 4}$.

- **Strong Honesty Lemma (Lemma 1.3):** Whenever $z = 00\,\mathrm{enc}_m(\mathrm{tag}, \mathbf{u}) \in \Sigma^*$ ($n = |z|$, $k = |\mathbf{u}| \ge 2$) and $(s, t)$ satisfies $\mathbf{L}(s) \mathbin{+\mkern-8mu+} \mathbf{L}(t) = \mathbf{u}$ (resp. $\mathbf{L}(s) \uplus \mathbf{L}(t) = \mathbf{u}$ as multisets), we have $|s| + |t| \le 2(4 + 2n + \rho(n))$.
  *Proof:* For each element $u$ of $\mathbf{u}$, $|u| < S(\mathbf{u}) < n$. Examine $s$: in Case 1, $k_1 < k$ and $S(\mathbf{L}(s)) < S(\mathbf{u})$, so $|s| = 2 + 2^{k_1^m} S(\mathbf{L}(s)) < n$; in Case 2, $|s| = 2 < n$; in Case 3, $|s| = 2 + 2|u| + 2 + |w| \le 4 + 2n + \rho(n)$; in Case 4, $|s| = 2 + |u| < 2 + n$; in Case 5, $|s| = |u| < n$. The same bound holds for $t$. $\square$

---

## 2. Proof of Theorem 1 (Non-Commutative Upper Bound)

Map headers to bits as in Homan (`cs/0010005`): $G \mapsto (0, 0)$, $E \mapsto (1, 1)$, $W \mapsto (0, 1)$. For $h_1 = (a_1, a_2)$ and $h_2 = (b_1, b_2)$, define the $2$-bit tag $\tau_{\mathrm{nc}}(h_1, h_2) := (b_1 \cdot a_2)(a_1 \cdot b_2)$, and define
$$\sigma_m(s, t) := 00\,\mathrm{enc}_m\bigl(\tau_{\mathrm{nc}}(\mathrm{hdr}(s), \mathrm{hdr}(t)),\; \mathbf{L}(s) \mathbin{+\mkern-8mu+} \mathbf{L}(t)\bigr).$$

1. **Total, polynomial-time, honest:** For every $s, t \in \Sigma^*$, $|\mathbf{L}(s) \mathbin{+\mkern-8mu+} \mathbf{L}(t)| \ge 2$, so $\sigma_m(s, t)$ is always defined. By Lemma 1.2, $|\sigma_m(s, t)|$ is bounded by a fixed polynomial in $|s| + |t|$, and $\sigma_m$ runs in time $\mathrm{poly}(|s| + |t|)$ (note $k_1, k_2 \le |s| + |t| + 2$ and computing the output string takes time linear in its length). Strong honesty follows from Lemma 1.3.

2. **Associative:** For any $s, t \in \Sigma^*$, $\sigma_m(s, t)$ matches Case 1 of $\varphi$, so $\varphi(\sigma_m(s, t)) = (G, \mathbf{L}(s) \mathbin{+\mkern-8mu+} \mathbf{L}(t))$. Note $\tau_{\mathrm{nc}}(G, h) = \tau_{\mathrm{nc}}(h, G) = 00$ for every $h \in \{G, E, W\}$. Hence for all $s, t, u \in \Sigma^*$,
   $$\sigma_m(\sigma_m(s, t), u) = 00\,\mathrm{enc}_m\bigl(00,\; \mathbf{L}(s) \mathbin{+\mkern-8mu+} \mathbf{L}(t) \mathbin{+\mkern-8mu+} \mathbf{L}(u)\bigr) = \sigma_m(s, \sigma_m(t, u)).$$

3. **Ambiguity ($O((\log n)^{1/m} \cdot (f(n))^2)$-to-one):** Let $z \in \mathrm{im}(\sigma_m)$ with $n = |z|$. Then $z = 00\,\mathrm{enc}_m(\mathrm{tag}, \mathbf{u})$ with $k = |\mathbf{u}| \ge 2$ and $n = 2 + 2^{k^m} S(\mathbf{u}) > 2^{k^m}$, so $k < (\log n)^{1/m}$. Any $(s, t) \in \sigma_m^{-1}(z)$ must satisfy $\mathbf{L}(s) \mathbin{+\mkern-8mu+} \mathbf{L}(t) = \mathbf{u}$ with both lists nonempty. There are exactly $k - 1$ such splits of $\mathbf{u}$, and every element of $\mathbf{u}$ has length $< n$. By Lemma 1.1, each split yields at most $(f(n) + 3)^2$ pairs $(s, t)$. Therefore
   $$|\sigma_m^{-1}(z)| \le (k - 1)(f(n) + 3)^2 < (\log n)^{1/m}(f(n) + 3)^2 = O\!\left((\log n)^{1/m}(f(n))^2\right).$$

4. **Strong and one-way:** Given $x \in \Sigma^*$, set $c_R(x) := 00\,\mathrm{enc}_m(10, [x, \varepsilon])$ and $c_L(x) := 00\,\mathrm{enc}_m(01, [\varepsilon, x])$ (both of length $O(|x|)$ and polynomial-time computable).
   Observe $\tau_{\mathrm{nc}}((a_1, a_2), (b_1, b_2)) = 10 \iff (b_1 a_2 = 1 \land a_1 b_2 = 0) \iff ((a_1, a_2) = (0, 1) \land (b_1, b_2) = (1, 1))$, i.e., $\mathrm{hdr}(s) = W$ and $\mathrm{hdr}(t) = E$. Hence $\sigma_m(s, t) = c_R(x)$ iff $t = 11$ and $s = 10\,\mathrm{pair}(x, w)$ for some $w \in \mathrm{WIT}_M(x)$. In particular, $x \in L \iff c_R(x) \in \mathrm{im}(\sigma_m) \iff \exists s.\,\sigma_m(s, 11) = c_R(x)$.
   - If $g \in \mathrm{FP}$ inverts $\sigma_m$, decide $x \in L$ by computing $(s, t) = g(c_R(x))$ and accepting iff $s = 10\,\mathrm{pair}(x, w)$ for some $w \in \mathrm{WIT}_M(x)$.
   - If $g_2 \in \mathrm{FP}$ right-inverts $\sigma_m$ (given second argument $t$), decide $x \in L$ by computing $s = g_2(\langle 11, c_R(x) \rangle)$ and accepting iff $s = 10\,\mathrm{pair}(x, w)$ for some $w \in \mathrm{WIT}_M(x)$.
   - Symmetrically, $\sigma_m(s, t) = c_L(x)$ iff $s = 11$ and $t = 10\,\mathrm{pair}(x, w)$ with $w \in \mathrm{WIT}_M(x)$, so any $g_1 \in \mathrm{FP}$ left-inverting $\sigma_m$ (given first argument $s = 11$) decides $L$ in polynomial time.
   All three contradict $L \notin \mathrm{P}$.

Setting $L \in \mathrm{UP} \setminus \mathrm{P}$ and $f \equiv 1$ gives Corollary 1.1: $|\sigma_m^{-1}(z)| \le 16 (\log n)^{1/m} = O((\log n)^{1/m})$. $\square$

---

## 3. Proof of Theorem 2 (Commutative Upper Bound)

Use the sorted parser $\varphi^{\mathrm{s}}(z) = (\mathrm{hdr}(z), \mathbf{L}(z))$ (viewing $\mathbf{L}(z)$ as a nonempty finite multiset) and define the symmetric tag map $\tau_{\mathrm{c}} : \{G, E, W\}^2 \to \{00, 01, 10, 11\}$ by
$$\tau_{\mathrm{c}}(E, E) = 11, \qquad \tau_{\mathrm{c}}(E, W) = \tau_{\mathrm{c}}(W, E) = 10, \qquad \tau_{\mathrm{c}}(W, W) = 01,$$
$$\tau_{\mathrm{c}}(G, h) = \tau_{\mathrm{c}}(h, G) = 00 \quad \text{for all } h \in \{G, E, W\}.$$
Define
$$\sigma^{\mathrm{c}}_m(s, t) := 00\,\mathrm{enc}_m\bigl(\tau_{\mathrm{c}}(\mathrm{hdr}(s), \mathrm{hdr}(t)),\; \mathrm{sort}(\mathbf{L}(s) \uplus \mathbf{L}(t))\bigr).$$

1. **Total, polynomial-time, honest:** Identical to Theorem 1 (sorting $k_1 + k_2 \le |s| + |t| + 2$ strings takes polynomial time; Lemmas 1.2 and 1.3 apply verbatim because sorting preserves both cardinality and $S(\cdot)$).

2. **Commutative:** $\tau_{\mathrm{c}}$ is symmetric, and $\mathrm{sort}(\mathbf{L}(s) \uplus \mathbf{L}(t)) = \mathrm{sort}(\mathbf{L}(t) \uplus \mathbf{L}(s))$, so $\sigma^{\mathrm{c}}_m(s, t) = \sigma^{\mathrm{c}}_m(t, s)$ for all $s, t \in \Sigma^*$.

3. **Associative:** For all $s, t \in \Sigma^*$, $\sigma^{\mathrm{c}}_m(s, t)$ matches Case 1 of $\varphi^{\mathrm{s}}$, so $\mathrm{hdr}(\sigma^{\mathrm{c}}_m(s, t)) = G$. Since $\tau_{\mathrm{c}}(G, h) = \tau_{\mathrm{c}}(h, G) = 00$ for all $h$, and multiset union $\uplus$ is associative,
   $$\sigma^{\mathrm{c}}_m(\sigma^{\mathrm{c}}_m(s, t), u) = 00\,\mathrm{enc}_m\bigl(00,\; \mathrm{sort}(\mathbf{L}(s) \uplus \mathbf{L}(t) \uplus \mathbf{L}(u))\bigr) = \sigma^{\mathrm{c}}_m(s, \sigma^{\mathrm{c}}_m(t, u)).$$

4. **Ambiguity ($O(2^{(\log n)^{1/m}} \cdot (f(n))^2)$-to-one):** Let $z \in \mathrm{im}(\sigma^{\mathrm{c}}_m)$ with $n = |z|$. Then $z = 00\,\mathrm{enc}_m(\mathrm{tag}, \mathbf{u})$ represents a multiset $M$ of cardinality $k = |M| \ge 2$, with $n = 2 + 2^{k^m} S(\mathbf{u}) > 2^{k^m}$, so $k < (\log n)^{1/m}$. Any $(s, t) \in (\sigma^{\mathrm{c}}_m)^{-1}(z)$ satisfies $\mathbf{L}(s) \uplus \mathbf{L}(t) = M$ with both multisets nonempty. If $M$ has distinct-element multiplicities $c_1, \dots, c_r$ ($\sum_{i=1}^r c_i = k$), the number of ordered splits into two nonempty sub-multisets is $\prod_{i=1}^r (c_i + 1) - 2 \le 2^k - 2 < 2^{(\log n)^{1/m}}$ (using $c + 1 \le 2^c$ for all $c \ge 1$). By Lemma 1.1, each split yields at most $(f(n) + 3)^2$ pairs $(s, t)$. Hence
   $$|(\sigma^{\mathrm{c}}_m)^{-1}(z)| \le (2^k - 2)(f(n) + 3)^2 < 2^{(\log n)^{1/m}}(f(n) + 3)^2 = O\!\left(2^{(\log n)^{1/m}}(f(n))^2\right).$$

5. **Strong and one-way:** For any $x \in \Sigma^*$, define $c(x) := 00\,\mathrm{enc}_m(10, \mathrm{sort}([x, \varepsilon]))$. Since $\tau_{\mathrm{c}}(h_1, h_2) = 10 \iff \{h_1, h_2\} = \{E, W\}$, we have $\sigma^{\mathrm{c}}_m(s, t) = c(x)$ iff one of $s, t$ equals $11$ (contributing multiset $\{\varepsilon\}$) and the other equals $10\,\mathrm{pair}(u, w)$ with $w \in \mathrm{WIT}_M(u)$ (contributing $\{u\}$) such that $\{u, \varepsilon\} = \{x, \varepsilon\}$ as multisets, which forces $u = x$ and $w \in \mathrm{WIT}_M(x)$ (even when $x = \varepsilon$). Thus $x \in L \iff c(x) \in \mathrm{im}(\sigma^{\mathrm{c}}_m) \iff \exists s.\,\sigma^{\mathrm{c}}_m(s, 11) = c(x) \iff \exists t.\,\sigma^{\mathrm{c}}_m(11, t) = c(x)$. Any $g \in \mathrm{FP}$ inverting $\sigma^{\mathrm{c}}_m$ (check both coordinates of $g(c(x))$), or any $g_1 \in \mathrm{FP}$ left-inverting $\sigma^{\mathrm{c}}_m$ (check $g_1(\langle 11, c(x) \rangle)$), or any $g_2 \in \mathrm{FP}$ right-inverting $\sigma^{\mathrm{c}}_m$ (check $g_2(\langle 11, c(x) \rangle)$) decides $L$ in polynomial time, contradicting $L \notin \mathrm{P}$.

- **Corollary 2.1:** Take $L \in \mathrm{UP} \setminus \mathrm{P}$ and $f \equiv 1$: $|(\sigma^{\mathrm{c}}_m)^{-1}(z)| \le 16 \cdot 2^{(\log n)^{1/m}}$ (which is $O(n)$ for $m = 1$, and $n^{o(1)}$ for every fixed $m \ge 2$).
- **Corollary 2.2:** If $\mathrm{P} \neq \mathrm{FewP}$, take $L \in \mathrm{FewP} \setminus \mathrm{P}$ with nondecreasing polynomial bound $f$ and apply Theorem 2 with $m = 1$ to get $|(\sigma^{\mathrm{c}}_1)^{-1}(z)| \le n(f(n) + 3)^2 = n^{O(1)}$. Conversely, if an $n^{O(1)}$-to-one strong, total, commutative AOWF $\sigma$ exists, composing $\sigma$ with the inverse of a standard polynomial-time bijection $\langle \cdot, \cdot \rangle : \Sigma^* \times \Sigma^* \to \Sigma^*$ yields a $1$-ary $n^{O(1)}$-to-one OWF, whence $\mathrm{P} \neq \mathrm{FewP}$ by Allender's theorem (as in `cs/0010005`, Theorem `fewp`). $\square$

---

## 4. Proof of Theorem 3 (Commutative Lower Bounds)

We first state a general subset-product counting lemma for any total, commutative, associative function $\sigma : \Sigma^* \times \Sigma^* \to \Sigma^*$. Let $h : \mathbb{N} \to \mathbb{N}$ be such that $\sigma$ is $h(n)$-to-one, and define the nondecreasing envelope $H(M) := \max_{0 \le \ell \le M} h(\ell)$. For integers $n, k \ge 1$, let $L(k, n)$ be any upper bound on $|\sigma(x_1, \dots, x_k)|$ over all $x_1, \dots, x_k \in \Sigma^n$ (nondecreasing in $k$; note the product is order-independent by commutativity and associativity).

**Lemma 3.1 (Subset-Product Counting Lemma).** For all integers $n \ge 1$ and $1 \le r < k \le 2^n$,
$$\left(\frac{k}{r}\right)^r \le \binom{k}{r} \le H(L(k, n)) \cdot \prod_{t=2}^{r} H(L(t, n)).$$
*Proof.* Pick any $k$ distinct strings $S \subseteq \Sigma^n$. For any nonempty subset $T \subseteq S$, write $\Pi(T) := \prod_{x \in T} x$. We first prove by induction on $t \in \{1, \dots, r\}$ that for every $u \in \Sigma^*$,
$$N_t(u) := |\{T \subseteq S : |T| = t \land \Pi(T) = u\}| \le \prod_{i=2}^{t} H(L(i, n)).$$
For $t = 1$, $\Pi(\{x\}) = x$, so $N_1(u) \le 1$ (empty product). For $t \ge 2$, if $N_t(u) > 0$, then $|u| \le L(t, n)$. Every $T \subseteq S$ of size $t$ with $\Pi(T) = u$ can be written as $T = \{x\} \cup T'$ with $x \in T$, $|T'| = t - 1$, and $\sigma(x, \Pi(T')) = u$. There are at most $h(|u|) \le H(L(t, n))$ ordered pairs $(a, b) \in \sigma^{-1}(u)$; each fixes $x = a$ and, by the induction hypothesis, admits at most $\prod_{i=2}^{t-1} H(L(i, n))$ subsets $T'$ of size $t - 1$ with $\Pi(T') = b$. Thus $N_t(u) \le H(L(t, n)) \cdot \prod_{i=2}^{t-1} H(L(i, n))$.

Now let $z := \Pi(S)$ ($|z| \le L(k, n)$). For every $r$-element subset $T \subseteq S$, both $T$ and $S \setminus T$ are nonempty, so $\sigma(\Pi(T), \Pi(S \setminus T)) = z$. Hence $\Pi(T)$ takes at most $h(|z|) \le H(L(k, n))$ distinct values $u$. Summing $N_r(u)$ over these values yields $\binom{k}{r} \le H(L(k, n)) \cdot \prod_{t=2}^r H(L(t, n))$. Finally, $\binom{k}{r} = \prod_{i=0}^{r-1} \frac{k - i}{r - i} \ge (k/r)^r$ since $\frac{k-i}{r-i} \ge \frac{k}{r}$ for $0 \le i < r < k$. $\square$

### Proof of Theorem 3(a) (Polynomial output length)

Assume $|\sigma(s, t)| < (\max\{2, |s|, |t|\})^j$ ($j \ge 2$) for all $s, t \in \Sigma^*$. By balanced binary-tree evaluation (Homan's Lemma `image length`, `cs/0010005`), for all $n \ge 2$ and $t \ge 1$,
$$|\Pi(x_1, \dots, x_t)| \le n^{j^{\lceil \log t \rceil}} \le n^{j \cdot t^B} =: L(t, n), \qquad B := \log j \ge 1.$$
Suppose for contradiction that $\sigma$ is $h(n)$-to-one with $h(n) \le A \cdot 2^{c(\log\log \max(4, n))^D}$ for fixed constants $A \ge 1$, $c > 0$, $D \ge 1$. Then for every $M \ge 4$, $H(M) \le A \cdot 2^{c(\log\log M)^D}$.

For any sufficiently large integer $k$, set $n := \lceil \log k \rceil$ (so $n \ge 2$ and $k \le 2^n$) and $r := \lceil 2c(B + 1)^D (\log k)^{D - 1} \rceil$. As $k \to \infty$, we have $r = o(k)$, so $1 \le r < k \le 2^n$. Taking $\log_2$ in Lemma 3.1:
- **LHS:** $\log \bigl((k/r)^r\bigr) = r(\log k - \log r) = r\bigl(\log k - (D - 1)\log\log k - O(1)\bigr) = (1 - o(1)) r \log k$.
- **First term of RHS:** $\log L(k, n) = j k^B \log n = j k^B \log \lceil \log k \rceil$, so $\log\log L(k, n) = B \log k + O(\log\log\log k) \le (B + 1)\log k$ for large $k$. Hence
  $$\log H(L(k, n)) \le \log A + c(B + 1)^D (\log k)^D \le \tfrac{1}{2} r \log k + \log A.$$
- **Remaining product on RHS:** For every $t \in \{2, \dots, r\}$, $\log L(t, n) \le j r^B \log n$, so $\log\log L(t, n) \le B \log r + \log\log n + \log j = O(\log\log k)$ (since $B, D, j$ are constants). Therefore $\log H(L(t, n)) \le \log A + c \cdot O((\log\log k)^D) = o(\log k)$ uniformly over $t \le r$ (as $(\log\log k)^D = o(\log k)$ for every fixed $D \ge 1$). Summing over $t = 2, \dots, r$ gives $o(r \log k)$.

Thus $(1 - o(1)) r \log k \le (\tfrac{1}{2} + o(1)) r \log k$, a contradiction for sufficiently large $k$. (In particular, setting $D = 1$ rules out all $(\log n)^{O(1)}$-to-one bounds.) $\square$

### Proof of Theorem 3(b) (Linear output length)

Assume $|\sigma(s, t)| \le C(|s| + |t| + 1)$ ($C \ge 1$) for all $s, t \in \Sigma^*$. By induction on $k \ge 1$ using a balanced split $k_1 = \lfloor k/2 \rfloor$, $k_2 = \lceil k/2 \rceil$ (so $\lceil \log k_i \rceil \le \lceil \log k \rceil - 1$), we have
$$|\Pi(x_1, \dots, x_k)| \le (3C)^{\lceil \log k \rceil}(n + 1) \le 3C \cdot k^B (n + 1) =: L(k, n), \qquad B := \log(3C).$$
(Base $k = 1$: $n < n + 1$. Step $k \ge 2$: $C(2(3C)^{q-1}(n+1) + 1) \le 3C \cdot (3C)^{q-1}(n+1) = (3C)^q(n+1)$.)

Suppose for contradiction that $\sigma$ is $h(n)$-to-one with $h(n) \le A \cdot \max(1, n)^d$ ($A \ge 1, d \ge 1$). Then $H(M) \le A \cdot \max(1, M)^d$. Fix the constant integer $r := \lceil Bd \rceil + 1$ (so $r - Bd \ge 1$). For any $n \ge 1$ and $r < k \le 2^n$, Lemma 3.1 gives
$$\left(\frac{k}{r}\right)^r \le A\bigl(3C k^B (n + 1)\bigr)^d \cdot \prod_{t=2}^r A\bigl(3C t^B (n + 1)\bigr)^d \le A^r (3C)^{dr} (r!)^{Bd} (n + 1)^{dr} k^{Bd}.$$
Dividing by $k^{Bd}$ yields $k \le k^{r - Bd} \le K (n + 1)^{dr}$, where $K := r^r A^r (3C)^{dr} (r!)^{Bd}$ is independent of $n$ and $k$. Since $K(n + 1)^{dr} + 1 = \mathrm{poly}(n) = o(2^n)$, choosing $n$ sufficiently large and $k := \lfloor K(n + 1)^{dr} \rfloor + 1$ satisfies $r < k \le 2^n$ and contradicts $k \le K(n + 1)^{dr}$. $\square$

---

## 5. Proof of Theorem 4 (Sharpened Non-Commutative Lower Bound)

Let $\sigma : \Sigma^* \times \Sigma^* \to \Sigma^*$ be total and associative with $|\sigma(s, t)| < (\max\{2, |s|, |t|\})^j$ for an integer $j \ge 2$. (By Homan's Lemma `image length` in `cs/0010005`, any $\sigma$ satisfying the polynomial output bound $|\sigma(s, t)| < p(\max\{|s|, |t|\})$ satisfies this inequality for a suitable integer $j \ge 2$.)

Recall Homan's Corollary `preimage size` (`cs/0010005`, proved from Lemma `nolimit` — noting that in its inductive step $T$ is chosen disjoint from $S \cup \{t\}$, which has size $k + 1$, so $|S \cup \{t\}| + |T| = (k + 1)^2 + 1 < 2^{\lceil 2 \log(k + 2) \rceil + 1} - 1$): for every integer $q \ge 1$, there exist $q' \in \{2, \dots, q + 1\}$ and $s_1, \dots, s_{q'} \in \Sigma^*$ such that $|\sigma^{-1}(s_1 \sigma \cdots \sigma s_{q'})| \ge q$ and $2 \le \max\{|s_1|, \dots, |s_{q'}|\} \le \lceil 2 \log(q + 1) \rceil$.

Define $f_{j+1}(1) := 1$ and $f_{j+1}(r) := \lceil 2 \log r \rceil^{(j+1)^{\lceil \log r \rceil}}$ for $r \ge 2$, and set $g_{j+1}(0) := 0$ and $g_{j+1}(m) := \max\{r \in \mathbb{N}^+ : f_{j+1}(r) \le m\}$ for $m \ge 1$ (well-defined because $f_{j+1}$ is nondecreasing and unbounded on $\mathbb{N}^+$).

1. **Lower bound ($\sigma$ is not $o(g_{j+1}(n))$-to-one):** Assume for contradiction that $\sigma$ is $h$-to-one for some total function $h : \mathbb{N} \to \mathbb{N}$ with $h \in o(g_{j+1})$ (per `cs/0010005` Def. 2.5 / `cs/9911007` Def. 2.3), i.e., $|\sigma^{-1}(s)| \le h(|s|)$ for every $s \in \mathrm{im}(\sigma)$ (in particular, $|\sigma^{-1}(s')| \le h(|s'|) < \infty$ for every $s' \in \Sigma^*$), and there exists $N \in \mathbb{N}$ such that every $s \in \Sigma^*$ with $|s| > N$ satisfies $|\sigma^{-1}(s)| \le h(|s|) < g_{j+1}(|s|)$. Set
   $$n := 2^{2j^2 + 1} + \max\{|\sigma^{-1}(s')| : |s'| \le N\} < \infty.$$
   Apply Corollary `preimage size` with $q = n - 1$ to obtain $s_1, \dots, s_{q'}$ ($2 \le q' \le n$) such that $s := s_1 \sigma \cdots \sigma s_{q'}$ satisfies $|\sigma^{-1}(s)| \ge n - 1$ and $2 \le \max_i |s_i| \le \lceil 2 \log n \rceil$. Set $m := |s|$. By choice of $n$, $|\sigma^{-1}(s)| \ge n - 1 > \max_{|s'| \le N} |\sigma^{-1}(s')|$, so $m > N \ge 0$ (in particular $m \ge 1$). By Lemma `image length`,
   $$m < \bigl(\max_i |s_i|\bigr)^{j^{\lceil \log q' \rceil}} \le \lceil 2 \log n \rceil^{j^t}, \qquad t := \lceil \log n \rceil \ge 2j^2 + 1.$$
   On the other hand, $\lceil \log(n - 1) \rceil \ge t - 1 \ge 2j^2$, and by Bernoulli's inequality $(1 + 1/j)^j \ge 2$, so
   $$(j + 1)^{t - 1} = j^{t - 1}\!\left(1 + \frac{1}{j}\right)^{t - 1} \ge j^{t - 1}\!\left(1 + \frac{1}{j}\right)^{2j^2} \ge j^{t - 1} \cdot 4^j > 2j \cdot j^{t - 1} = 2 j^t$$
   (as $4^j > 2j$ for all $j \ge 1$). Moreover, since $n \ge 2^9 > 8$, we have $a := \lceil 2 \log n \rceil \ge 6$ and $\lceil 2 \log(n - 1) \rceil \ge a - 1$, where $(a - 1)^2 \ge a$ implies $\log(a - 1) \ge \tfrac{1}{2} \log a$. Hence
   $$\log f_{j+1}(n - 1) \ge (j + 1)^{t - 1} \log(a - 1) > (2 j^t)\!\left(\tfrac{1}{2} \log a\right) = j^t \log a > \log m,$$
   so $f_{j+1}(n - 1) > m$. Since $f_{j+1}$ is nondecreasing, every $r \ge n - 1$ satisfies $f_{j+1}(r) \ge f_{j+1}(n - 1) > m$, which yields $g_{j+1}(m) \le n - 2 < n - 1 \le |\sigma^{-1}(s)|$, contradicting $|\sigma^{-1}(s)| < g_{j+1}(m)$.

2. **Asymptotic evaluation of $g_{j+1}$:** Set $\alpha := \log(j + 1) > 1$. For any $m \ge 2^{16}$, put $u := \log\log\log m \ge 2$ and $r := \bigl\lfloor \bigl(\frac{\log m}{2(j + 1) u}\bigr)^{1/\alpha} \bigr\rfloor$. Whenever $r \ge 2$:
   - $r \le r^\alpha \le \frac{\log m}{2(j + 1) u} \le \log m$, so $\lceil 2 \log r \rceil \le 2\log\log m + 1 < 4\log\log m = 2^{u + 2}$, whence $\log\lceil 2 \log r \rceil < u + 2 \le 2u$.
   - $(j + 1)^{\lceil \log r \rceil} \le (j + 1) \cdot (j + 1)^{\log r} = (j + 1) r^\alpha \le \frac{\log m}{2u}$.
   Multiplying yields $\log f_{j+1}(r) < \frac{\log m}{2u} \cdot 2u = \log m$, so $f_{j+1}(r) < m$ and thus $g_{j+1}(m) \ge r = \Omega\bigl((\log m / \log\log\log m)^{1/\log(j+1)}\bigr)$. $\square$
