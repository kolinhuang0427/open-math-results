# Complete Proof: Exact Characterization of $p/q$-Recognisable Modulo-$n$ Functions

## 1. Setup and Statement

Let $p > q \ge 2$ be fixed coprime integers, $\mathbb{N} = \{0, 1, 2, \dots\}$, and $A_p = \{0, 1, \dots, p - 1\}$. Recall the definitions from Victor Marsault, *"On $p/q$-recognisable sets"*, *Logical Methods in Computer Science* **17**(3:12) (2021, `doi:10.46298/lmcs-17(3:12)2021`, `arXiv:1801.08707v5`):
- The **evaluation function** $\val : A_p^* \to \mathbb{Q}_{\ge 0}$ maps $u = a_{k-1}\cdots a_1 a_0$ to
  $$\val(u) = \sum_{i=0}^{k-1} \frac{a_i}{q}\left(\frac{p}{q}\right)^i,$$
  with $\val(\varepsilon) = 0$. It satisfies the concatenation identity $\val(uw) = \val(u)(p/q)^{|w|} + \val(w)$ for all $u, w \in A_p^*$, and in particular $\val(ua) = (p\,\val(u) + a)/q$ for $a \in A_p$.
- $\mathbb{N}_{p/q} := \val(A_p^*)$. Note that every $z \in \mathbb{N}_{p/q}$ has denominator (in lowest terms) dividing a power of $q$, and $\mathbb{N} \subseteq \mathbb{N}_{p/q}$.
- Every $z \in \mathbb{N}_{p/q}$ has a unique expansion $\rep(z) \in A_p^*$ not starting with $0$ (with $\rep(0) = \varepsilon$), and $\val^{-1}(\{z\}) = 0^* \rep(z)$ (`Theorem repr-uniq`, originally Akiyama–Frougny–Sakarovitch 2008). Let $L_{p/q} := \rep(\mathbb{N})$.
- A $d$-tuple $\mathbf{z} = (z_1, \dots, z_d) \in \mathbb{N}_{p/q}^d$ is represented by the unique word $\rep(\mathbf{z}) \in (A_p^d)^*$ not starting with $(0,\dots,0)$ whose $j$-th track belongs to $0^*\rep(z_j)$. A subset $S \subseteq \mathbb{N}_{p/q}^d$ is **$p/q$-recognisable** iff $(0,\dots,0)^* \rep(S) = \val^{-1}(S)$ is a regular language over $A_p^d$ (where $\val$ acts componentwise).
- A function $f : \mathbb{N}_{p/q} \to \mathbb{N}_{p/q}$ is **$p/q$-recognisable** iff its graph $\Gamma_f = \{(z, f(z)) : z \in \mathbb{N}_{p/q}\} \subseteq \mathbb{N}_{p/q}^2$ is $p/q$-recognisable.

*(Convention: For $n \in \mathbb{Z}$, $\mathbb{Z}/n\mathbb{Z}$ and $\bmod\, n$ with values in $\{0, \dots, |n|-1\}$ require $n \neq 0$; we state the theorem for $n \ge 1$, and remark that $n \le -1$ is identical upon replacing $n$ with $|n|$.)*

**Theorem 1 (Marsault 2021 Conjecture, `RatBaseLogicAuto_v6.tex` L2489–2501).**
Let $n \ge 1$ be an integer, and let $f : \mathbb{N}_{p/q} \to \mathbb{N}_{p/q}$ be any function satisfying
$$f\!\left(\frac{x}{y}\right) = (x y^{-1}) \bmod n \in \{0, 1, \dots, n - 1\}$$
for every $\frac{x}{y} \in \mathbb{N}_{p/q}$ (written with $x \in \mathbb{N}$, $y \in \mathbb{Z}_{\ge 1}$, $\gcd(x, y) = 1$) such that $\gcd(y, n) = 1$, where $y^{-1}$ denotes the multiplicative inverse of $y$ in $\mathbb{Z}/n\mathbb{Z}$. Then $f$ is $p/q$-recognisable if and only if $\gcd(n, q) = 1$.

*(Note: For $n = 1$, $\gcd(1, q) = 1$ and $f(z) = 0$ identically, which is trivially $p/q$-recognisable.)*

---

## 2. Proof of ($\Leftarrow$): $\gcd(n, q) = 1 \implies f$ is $p/q$-Recognisable

Suppose $\gcd(n, q) = 1$, and let $q^{-1} \in \{0, \dots, n-1\}$ satisfy $q q^{-1} \equiv 1 \pmod n$.

Every $z \in \mathbb{N}_{p/q}$ equals $\val(u) = m / q^{|u|}$ for some $u \in A_p^*$ and $m \in \mathbb{N}$. Writing $z = x/y$ in lowest terms ($\gcd(x, y) = 1$, $y \ge 1$), we have $m y = x q^{|u|}$, hence $y \mid q^{|u|}$. Because $\gcd(n, q) = 1$, it follows that $\gcd(y, n) = 1$ for *every* $z \in \mathbb{N}_{p/q}$, and multiplying $my = xq^{|u|}$ by $y^{-1}(q^{-1})^{|u|}$ in $\mathbb{Z}/n\mathbb{Z}$ gives
$$f(z) = (x y^{-1}) \bmod n = m (q^{-1})^{|u|} \bmod n.$$
Thus $f$ is uniquely determined on all of $\mathbb{N}_{p/q}$ (coinciding with the generalized modulo-$n$ operator of `Section modu-pqrec`).

Consider the deterministic complete left-to-right automaton $\mathcal{A} = \langle A_p, \mathbb{Z}/n\mathbb{Z}, \delta, 0 \rangle$ with transition function
$$\delta(s, a) = q^{-1}(s p + a) \bmod n \qquad (s \in \mathbb{Z}/n\mathbb{Z},\; a \in A_p).$$
We prove by induction on $|u|$ that $\delta(0, u) = \val(u) \bmod n$ for every $u \in A_p^*$:
- Base case $u = \varepsilon$: $\delta(0, \varepsilon) = 0 = 0 \bmod n = \val(\varepsilon) \bmod n$.
- Inductive step $u = w a$ ($w \in A_p^*$, $a \in A_p$): writing $\val(w) = m / q^{|w|}$, we have $\val(wa) = (pm + a q^{|w|}) / q^{|w|+1}$, so
  $$\val(wa) \bmod n = \big(pm(q^{-1})^{|w|+1} + a q^{-1}\big) \bmod n = q^{-1}\big(p(\val(w) \bmod n) + a\big) \bmod n = \delta(\delta(0, w), a) = \delta(0, wa).$$

For each $k \in \{0, 1, \dots, n - 1\}$, let $\mathcal{B}_k$ be a complete deterministic automaton over $A_p$ accepting the regular language $0^* \rep(k) = \val^{-1}(\{k\})$, and let $\mathcal{A}_k$ be $\mathcal{A}$ with accepting set $\{k\}$. Form the synchronous 2-tape product automaton $\mathcal{C}_k = \mathcal{A}_k \times \mathcal{B}_k$ over $A_p^2$ (accepting $(u, v) \in (A_p^2)^*$ iff $u \in L(\mathcal{A}_k)$ and $v \in L(\mathcal{B}_k)$). Then
$$\bigcup_{k=0}^{n-1} L(\mathcal{C}_k) = \{(u, v) \in (A_p^2)^* : \val(v) \in \{0,\dots,n-1\} \text{ and } \val(u) \bmod n = \val(v)\} = \val^{-1}(\Gamma_f),$$
and since $\delta(0, 0) = 0$ and $0^* \rep(k)$ is closed under stripping/prepending leading $0$'s, this equals $(0, 0)^* \rep(\Gamma_f)$. As a finite union of regular languages over $A_p^2$, it is regular; hence $f$ is $p/q$-recognisable. $\square$

*(This also directly matches `Corollary pqrec.modu` of Marsault 2021.)*

---

## 3. Proof of ($\Rightarrow$): $\gcd(n, q) > 1 \implies f$ is Not $p/q$-Recognisable

We first establish a general non-recognisability lemma strictly strengthening Marsault's `Proposition npqrec.modu` (which assumed $r = q$).

**Lemma 1 (Myhill–Nerode Obstruction for Divisors of $q$).**
Let $r \ge 2$ be any integer dividing $q$. Then there is no $p/q$-recognisable set $S \subseteq \mathbb{N}_{p/q}$ such that $S \cap \mathbb{N} = r\mathbb{N}$.

*Proof.*
Since $\gcd(p, q) = 1$ and $r \mid q$, we have $\gcd(p, r) = 1$. We construct inductively sequences $(m_i)_{i \ge 0}$ in $\mathbb{N}$ and $(v_i)_{i \ge 0}$ with $v_i \in \{0, \dots, q - 1\}^{i+1} \subseteq A_p^{i+1}$ (using $p > q$) as follows:

- **Base step ($i = 0$):** Set $m_0 := 0$ and $v_0 := 0 \in A_p^1$. Then $\val(\rep(m_0) v_0) = \val(0) = 0 \in r\mathbb{N}$.
- **Inductive step ($i \ge 1$):** Assume $m_{i-1} \in \mathbb{N}$ has been defined.
  1. Set $b_i := m_{i-1} + q^i \in \mathbb{N}$.
  2. Define $c_0, c_1, \dots, c_{i+1} \in \mathbb{N}$ and digits $d_0, d_1, \dots, d_i \in \{0, \dots, q - 1\} \subseteq A_p$ by setting $c_0 := b_i$ and, for each $s = 0, \dots, i$, letting $d_s$ be the unique integer in $\{0, \dots, q - 1\}$ such that $p c_s + d_s \equiv 0 \pmod q$ (namely $d_s = (-p c_s) \bmod q$), and setting $c_{s+1} := (p c_s + d_s)/q \in \mathbb{N}$. Set $v_i := d_0 d_1 \cdots d_i \in A_p^{i+1}$.
     Let $w \in A_p^*$ be any word with $\val(w) = b_i$. By induction on $s \in \{0, \dots, i+1\}$, $\val(w d_0 \cdots d_{s-1}) = c_s$ (since $\val(w' d_s) = (p\,\val(w') + d_s)/q = (p c_s + d_s)/q = c_{s+1}$). Hence
     $$b_i \left(\frac{p}{q}\right)^{i+1} + \val(v_i) = \val(w v_i) = c_{i+1} \in \mathbb{N}.$$
  3. Since $\gcd(p, r) = 1$, we have $\gcd(p^{i+1}, r) = 1$, so there exists a unique $t_i \in \{0, \dots, r - 1\}$ satisfying
     $$c_{i+1} + t_i p^{i+1} \equiv 0 \pmod r.$$
     Set $m_i := b_i + t_i q^{i+1} = m_{i-1} + q^i + t_i q^{i+1} \in \mathbb{N}$.

For each $i \ge 0$, write $u_i := \rep(m_i) \in L_{p/q}$ (so $\val(u_i) = m_i$; note $m_i \ge q^i > 0$ for all $i \ge 1$, so $u_i$ does not start with $0$). We verify two properties:

1. **Acceptance of $u_i v_i$ for all $i \ge 0$:** For $i = 0$, $\val(u_0 v_0) = 0 \in r\mathbb{N}$. For $i \ge 1$,
   $$\val(u_i v_i) = m_i \left(\frac{p}{q}\right)^{i+1} + \val(v_i) = (b_i + t_i q^{i+1})\left(\frac{p}{q}\right)^{i+1} + \val(v_i) = c_{i+1} + t_i p^{i+1} \in r\mathbb{N}.$$
   Since $S \cap \mathbb{N} = r\mathbb{N}$, we have $\val(u_i v_i) \in S$, hence $u_i v_i \in \val^{-1}(S)$.

2. **Rejection of $u_j v_i$ for all $0 \le i < j$:** Telescoping the recurrence $m_s - m_{s-1} = q^s + t_s q^{s+1}$ from $s = i + 1$ to $j$ gives
   $$m_j - m_i = \sum_{s=i+1}^{j} (q^s + t_s q^{s+1}) = q^{i+1} Q_{i,j},$$
   where
   $$Q_{i,j} := 1 + \sum_{s=i+2}^{j} q^{s-i-1} + \sum_{s=i+1}^{j} t_s q^{s-i} \in \mathbb{N}.$$
   (Note that for $i = 0$, $t_0 := 0$ is not used in the sum since $s$ starts at $i + 1 = 1$.) Every summand of $Q_{i,j}$ after the leading $1$ is divisible by $q$, so $Q_{i,j} \equiv 1 \pmod q$. Because $r \mid q$, we also have $Q_{i,j} \equiv 1 \pmod r$. Consequently,
   $$\val(u_j v_i) = m_j \left(\frac{p}{q}\right)^{i+1} + \val(v_i) = \val(u_i v_i) + (m_j - m_i)\left(\frac{p}{q}\right)^{i+1} = \val(u_i v_i) + p^{i+1} Q_{i,j}.$$
   Because $\val(u_i v_i) \in \mathbb{N}$ and $p^{i+1} Q_{i,j} \in \mathbb{N}$, we have $\val(u_j v_i) \in \mathbb{N}$. Moreover, reducing modulo $r$:
   $$\val(u_j v_i) \equiv 0 + p^{i+1} \cdot 1 = p^{i+1} \not\equiv 0 \pmod r,$$
   because $\gcd(p, r) = 1$ and $r \ge 2$. Therefore $\val(u_j v_i) \in \mathbb{N} \setminus r\mathbb{N} = \mathbb{N} \setminus S$, so $u_j v_i \notin \val^{-1}(S)$.

Now suppose for contradiction that some $p/q$-recognisable set $S \subseteq \mathbb{N}_{p/q}$ satisfies $S \cap \mathbb{N} = r\mathbb{N}$. Then $L := \val^{-1}(S) = 0^* \rep(S)$ is a regular language over $A_p$. Yet for every pair $0 \le i < j$, the suffix $v_i \in A_p^{i+1}$ distinguishes $u_i$ from $u_j$ ($u_i v_i \in L$ while $u_j v_i \notin L$). By the Myhill–Nerode theorem, $L$ has infinitely many right-congruence classes and cannot be regular — contradiction. $\square$

*(Remark: Even if one only tested words strictly inside $L_{p/q}$ with no leading zeros, restricting to $1 \le i < j$ ensures $m_i, m_j \ge q > 0$, so $u_i, u_j$ start with nonzero digits and all $u_i v_i, u_j v_i \in L_{p/q}$!)*

---

**Completing the proof of ($\Rightarrow$) in Theorem 1:**
Assume $r := \gcd(n, q) \ge 2$ and suppose for contradiction that $f$ is $p/q$-recognisable. Then $L_f := \val^{-1}(\Gamma_f) = (0, 0)^* \rep(\Gamma_f)$ is a regular language over $A_p^2$. Let
$$R_0 := \{k \in \{0, 1, \dots, n - 1\} : r \mid k\}, \qquad S := f^{-1}(R_0) = \{z \in \mathbb{N}_{p/q} : f(z) \in R_0\}.$$

We show directly (without even needing `Theorem pq-defi<->pq-reco`) that $S$ is $p/q$-recognisable. Let $B := \bigcup_{k \in R_0} 0^* \rep(k) = \val^{-1}(R_0) \subseteq A_p^*$, which is a regular language (a finite union of $0^* w_k$). Consider the regular language
$$L_{\mathrm{proj}} := \{u \in A_p^* : \exists v \in B \text{ with } |v| = |u| \text{ and } (u, v) \in L_f\}$$
obtained by intersecting $L_f$ with $A_p^* \times B$ and projecting onto the first track. Let $\ell := \max_{k \in R_0} |\rep(k)|$, and let $F_{\mathrm{short}} := \{u \in \val^{-1}(S) : |u| < \ell\}$ (a finite, hence regular, set of words).
- For any $u \in A_p^*$ with $|u| \ge \ell$: since $f(\val(u)) \in \mathbb{N}_{p/q}$ satisfies $u \in \val^{-1}(S) \iff f(\val(u)) \in R_0$, if $f(\val(u)) = k \in R_0$ then $|\rep(k)| \le \ell \le |u|$, so $v := 0^{|u| - |\rep(k)|} \rep(k) \in B$ has $|v| = |u|$ and $(u, v) \in \val^{-1}(\Gamma_f) = L_f$; conversely, if $(u, v) \in L_f$ with $v \in B$, then $f(\val(u)) = \val(v) \in R_0$, so $u \in \val^{-1}(S)$.
- For any $u \in A_p^*$ with $|u| < \ell$: $u \in L_{\mathrm{proj}} \implies u \in \val^{-1}(S) \implies u \in F_{\mathrm{short}}$.

Thus $\val^{-1}(S) = L_{\mathrm{proj}} \cup F_{\mathrm{short}}$ is regular (and equals $0^*\rep(S)$ since $S \subseteq \mathbb{N}_{p/q}$ and $\val^{-1}(\{z\}) = 0^*\rep(z)$). Hence $S$ is $p/q$-recognisable!

Finally, compute $S \cap \mathbb{N}$: every $m \in \mathbb{N}$ has lowest-terms form $m/1$ with $\gcd(1, n) = 1$, so by hypothesis $f(m) = (m \cdot 1^{-1}) \bmod n = m \bmod n \in \{0, \dots, n - 1\}$. Because $r \mid n$, we have $r \mid (m \bmod n) \iff r \mid m$, so $f(m) \in R_0 \iff r \mid m$. Hence $S \cap \mathbb{N} = r\mathbb{N}$ with $r \ge 2$ and $r \mid q$, contradicting Lemma 1. $\square$

*(Remark on $n \le -1$: For any negative integer $n \le -1$, $\mathbb{Z}/n\mathbb{Z} = \mathbb{Z}/|n|\mathbb{Z}$, $\gcd(y, n) = \gcd(y, |n|)$, and $\gcd(n, q) = \gcd(|n|, q)$. Under the standard representative convention $x \bmod n \in \{0, \dots, |n|-1\}$, Theorem 1 holds verbatim for $n \le -1$ as well.)*

---

## 4. Strengthening of `Proposition insep` (Immediate Corollary)

Applying Marsault's `Claim div` reduction (`RatBaseLogicAuto_v6.tex` L2440–2473) with Lemma 1 in place of `Proposition npqrec.modu` yields:

**Corollary 1.** Let $P \subseteq \mathbb{N}$ be any ultimately periodic set whose smallest period $T \ge 1$ satisfies $\gcd(T, q) > 1$. Then there is no $p/q$-recognisable set $S \subseteq \mathbb{N}_{p/q}$ such that $S \cap \mathbb{N} = P$.

*Proof.* Modifying finitely many elements of $S$ preserves $p/q$-recognisability (finite sets are $p/q$-recognisable), so we may assume $P$ is purely periodic with smallest period $T$, i.e., $P = R + T\mathbb{N}$ for some $R \subseteq \mathbb{Z}/T\mathbb{Z}$. Let $r := \gcd(T, q) \ge 2$ and write $T = k r$ ($k \ge 1$). Because $T$ is the smallest period of $P$, an integer $m \in \mathbb{N}$ is divisible by $T$ iff $(m + a) \bmod T \in R$ for all $a \in R$. Thus $X := \bigcap_{a \in R} (S - a)$ (definable in $\mathrm{FO}[\mathbb{N}_{p/q}, +, V_{p/q}]$, hence $p/q$-recognisable by `Theorem pq-defi<->pq-reco`) satisfies $X \cap \mathbb{N} = T\mathbb{N} = kr\mathbb{N}$. Setting $Y := \bigcup_{j=0}^{k-1} (X + jr)$ yields a $p/q$-recognisable set with $Y \cap \mathbb{N} = r\mathbb{N}$, contradicting Lemma 1. $\square$

---

## References
- V. Marsault, *"On $p/q$-recognisable sets"*, *Logical Methods in Computer Science* **17**(3:12), July 28, 2021 (`doi:10.46298/lmcs-17(3:12)2021`, `arXiv:1801.08707v5`).
- S. Akiyama, Ch. Frougny, and J. Sakarovitch, *"Powers of rationals modulo 1 and rational base number systems"*, *Israel J. Math.* **168**:53–91, 2008.
