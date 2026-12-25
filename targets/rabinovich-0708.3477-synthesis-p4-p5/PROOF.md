# Proof: Decidability of $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ Does Not Imply Computability of Synthesis Problems 4 or 5

**Theorem.** There exists a computable subset $\mathbf{P} \subseteq \mathbb{N}$ such that:
1. The monadic second-order theory $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ is decidable.
2. Both Synthesis Problem 4 and Synthesis Problem 5 for $\mathbf{P}$ are undecidable (in fact, even their pure existence decision parts are $\Sigma^0_1$-hard via computable many-one reductions from the halting set $K$).

Moreover, the reducing formulas $\psi^{(4)}_e(X, Y, P)$ and $\psi^{(5)}_e(X, Y, P)$ do not use $X$ or second-order quantifiers (they lie in $\mathrm{FO}[<, P, Y]$).

*(Note: Under $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ decidability, both existence problems are also $\Sigma^0_1$ by enumerating finite-state Moore automata $\mathcal{A}$ and testing $\langle \mathbb{N}, <, \mathbf{P} \rangle \models \forall X\, \psi(X, F_{\mathcal{A}}, \mathbf{P})$, so they are in fact $\Sigma^0_1$-complete.)*

---

## 1. Construction of $\mathbf{P}$

Fix a standard computable enumeration $M_0, M_1, M_2, \dots$ of all deterministic single-tape Turing machines started on the blank tape. For each $e \in \mathbb{N}$, let $s_e \in \mathbb{N}$ be the exact step count at which $M_e$ halts, or $s_e = \infty$ if $M_e$ does not halt. Let
$$K := \{e \in \mathbb{N} : s_e < \infty\}.$$

For integers $e, k \ge 0$, define:
$$L_{e,k} := (k + e + 3)!,$$
$$u_{e,k} := \begin{cases} L_{e,k} + (s_e + e + 3)! & \text{if } s_e \le k, \\ L_{e,k} & \text{otherwise.} \end{cases}$$

Observe the elementary bounds (valid for all $e, k \ge 0$):
- $L_{e,k} \ge 3! = 6$.
- If $s_e \le k$, then $s_e + e + 3 \le k + e + 3$, so $6 \le (s_e + e + 3)! \le L_{e,k}$ and hence
  $$L_{e,k} \le u_{e,k} \le 2 L_{e,k}, \qquad 3 L_{e,k} - u_{e,k} \ge L_{e,k} \ge 6.$$

We enumerate all pairs $(e, k)$ with $0 \le e \le k$ in rounds:
$$\text{round } k = (0, k), (1, k), \dots, (k, k) \qquad (k = 0, 1, 2, \dots).$$
The successor pair $(e', k')$ of $(e, k)$ in this enumeration is
$$(e', k') := \begin{cases} (e+1, k) & \text{if } e < k, \\ (0, k+1) & \text{if } e = k. \end{cases}$$

We construct the characteristic $\omega$-word $\alpha \in \{0, 1\}^\omega$ of $\mathbf{P} := \{t \in \mathbb{N} : \alpha(t) = 1\}$ by concatenation:
$$\alpha := P_0 \, R_0 \, R_1 \, R_2 \cdots, \qquad P_0 := 0^5, \qquad R_k := U_{0,k} \, U_{1,k} \cdots U_{k,k},$$
where each unit $U_{e,k}$ ($0 \le e \le k$) has the form
$$U_{e,k} := (C_{e,k})^{L_{e,k}} \, B_{e,k},$$
with:
$$C_{e,k} := 1^{e+2} \, 0^{L_{e,k} - 1} \, 1 \, 0 \, 0 \, 1 \, 0^{L_{e,k}},$$
$$B_{e,k} := 1^{e+2} \, 0^{u_{e,k} - 1} \, 1 \, 0^{3 L_{e,k} - u_{e,k} - 1} \, 1 \, 0^{w_{e,k}},$$
and $w_{e,k}$ is defined inductively so that the starting index $\mathrm{start}(U_{e,k}) \in \mathbb{N}$ satisfies
$$\mathrm{start}(U_{e,k}) \equiv -(e + 1) \pmod{L_{e,k}}. \tag{1}$$

Let us verify that (1) is well-defined and determine $w_{e,k}$ uniquely:
- **Base case:** $P_0 = 0^5$ occupies indices $0, \dots, 4$, so $\mathrm{start}(U_{0,0}) = 5 \equiv -1 \pmod{6 = L_{0,0}}$.
- **Inductive step:** Given $U_{e,k}$ starting at $\mathrm{start}(U_{e,k}) \equiv -(e+1) \pmod{L_{e,k}}$:
  - $|C_{e,k}| = (e+2) + (L_{e,k}-1) + 4 + L_{e,k} = 2 L_{e,k} + e + 5$.
  - Therefore $|(C_{e,k})^{L_{e,k}}| = L_{e,k}(2 L_{e,k} + e + 5) \equiv 0 \pmod{L_{e,k}}$, so
    $$\mathrm{start}(B_{e,k}) = \mathrm{start}(U_{e,k}) + L_{e,k}(2 L_{e,k} + e + 5) \equiv -(e+1) \pmod{L_{e,k}}.$$
  - Let $t_0(B_{e,k}) := \mathrm{start}(B_{e,k}) + e + 1$ be the index of the last $1$ in the prefix $1^{e+2}$ of $B_{e,k}$. Then:
    $$t_0(B_{e,k}) \equiv 0 \pmod{L_{e,k}}. \tag{2}$$
  - The two isolated $1$s inside $B_{e,k}$ sit at indices
    $$a_{e,k} := t_0(B_{e,k}) + u_{e,k}, \qquad b_{e,k} := t_0(B_{e,k}) + 3 L_{e,k}. \tag{3}$$
  - Define $w_{e,k}$ to be the unique integer in $[L_{e',k'}, \, 2 L_{e',k'} - 1]$ such that
    $$(b_{e,k} + 1) + w_{e,k} \equiv -(e' + 1) \pmod{L_{e',k'}}.$$
    Since $\mathrm{start}(U_{e',k'}) = b_{e,k} + 1 + w_{e,k}$, congruence (1) holds for $(e', k')$.

Clearly $\alpha$ is computable: to compute $\alpha(t)$, generate units $U_{0,0}, U_{0,1}, U_{1,1}, \dots$ (simulating $M_e$ for at most $k$ steps to determine $u_{e,k}$) until total length exceeds $t$.

Also record the residue of $w_{e,k}$ modulo any divisor $D$ of both $L_{e,k}$ and $L_{e',k'}$: by (2) and (3), $b_{e,k} = t_0(B_{e,k}) + 3 L_{e,k} \equiv 0 \pmod{D}$, so
$$w_{e,k} \equiv -(e' + 2) \pmod{D}, \qquad w_{e,k} \ge L_{e',k'} \ge D. \tag{4}$$

---

## 2. Unambiguous $\mathrm{FO}[<, P]$ Parsing of $\alpha$

Every maximal contiguous run of $1$s in $\alpha$ has length either $1$ or $e + 2$ (for some $e \ge 0$):
- In each copy of $C_{e,k}$, the header $1^{e+2}$ is preceded by $0^5$ (for the very first copy of $C_{0,0}$) or $0^{L}$ / $0^w$ (all $\ge 6$ zeros), and followed by $0^{L_{e,k}-1}$ ($\ge 5$ zeros). The two remaining $1$s are separated by $00$ and followed by $0^{L_{e,k}}$ ($\ge 6$ zeros), so each is a maximal run of length $1$.
- In each $B_{e,k}$, the header $1^{e+2}$ is preceded by $0^{L_{e,k}}$ ($\ge 6$ zeros) and followed by $0^{u_{e,k}-1}$ ($\ge 5$ zeros). The two remaining $1$s at $a_{e,k}$ and $b_{e,k}$ are separated by $0^{3 L_{e,k} - u_{e,k} - 1}$ ($\ge L_{e,k} - 1 \ge 5$ zeros) and followed by $0^{w_{e,k}}$ ($\ge L_{e',k'} \ge 6$ zeros), so each is a maximal run of length $1$.

Therefore, for every fixed $e \ge 0$, define the $\mathrm{FO}[<, P]$ formulas:
- $\mathrm{succ}(x, y) := x < y \land \neg \exists z\, (x < z \land z < y)$.
- $\mathrm{maxRun}_{e+2}(t_0) := \exists x_0 \cdots x_{e+1}\,\big(x_{e+1} = t_0 \land \bigwedge_{i=0}^{e} \mathrm{succ}(x_i, x_{i+1}) \land \bigwedge_{i=0}^{e+1} P(x_i) \land \neg\exists z\,(\mathrm{succ}(z, x_0) \land P(z)) \land \forall w\,(\mathrm{succ}(t_0, w) \to \neg P(w))\big)$.
- $\mathrm{first1}(t_0, a) := t_0 < a \land P(a) \land \forall z\,(t_0 < z < a \to \neg P(z))$.
- $\mathrm{second1}(a, b) := a < b \land P(b) \land \forall z\,(a < z < b \to \neg P(z))$.
- $\mathrm{isC}(a, b) := \exists z_1, z_2\,(\mathrm{succ}(a, z_1) \land \mathrm{succ}(z_1, z_2) \land \mathrm{succ}(z_2, b))$ (i.e., $b = a + 3$).

For every $t_0 \in \mathbb{N}$:
- $\langle \mathbb{N}, <, \mathbf{P} \rangle \models \mathrm{maxRun}_{e+2}(t_0)$ iff $t_0$ is the final $1$ of the header $1^{e+2}$ of either a copy of $C_{e,k}$ or the block $B_{e,k}$ for some $k \ge e$.
- For such $t_0$, the unique $a, b$ satisfying $\mathrm{first1}(t_0, a) \land \mathrm{second1}(a, b)$ are the two isolated $1$s inside that block.
- $\mathrm{isC}(a, b)$ holds iff the block is a copy of $C_{e,k}$ (since $b - a = 3$ in $C_{e,k}$, whereas $b - a = 3 L_{e,k} - u_{e,k} \ge L_{e,k} \ge 6$ in $B_{e,k}$).

---

## 3. Proof That $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ Is Decidable

By Theorem 4.1(2)–(3) of Rabinovich (2007) (Büchi–Elgot–Trakhtenbrot), given any $\mathrm{MLO}$ sentence $\Phi(P)$ we can compute a deterministic parity automaton $\mathcal{A} = \langle Q, \{0,1\}, \delta, q_{\mathrm{init}}, C, \mathrm{col} \rangle$ (with $Q$ finite, $r := |Q| \ge 1$, and $C := \mathrm{col}(Q) \subseteq \mathbb{N}$ finite non-empty) such that $\langle \mathbb{N}, <, \mathbf{P} \rangle \models \Phi(\mathbf{P})$ iff $\mathcal{A}$ accepts $\alpha$. Recall from §4.4 that $\mathcal{A}$ accepts $\alpha$ iff the minimum color occurring infinitely often in the state sequence $\delta_{\mathrm{init}}(\alpha(0)), \delta_{\mathrm{init}}(\alpha(0)\alpha(1)), \dots$ is even.

### 3.1. Colored Transition Semigroup

Define the finite semigroup $S$ of all functions $Q \to Q \times C$, written as pairs $(f, \gamma)$ with $f : Q \to Q$ and $\gamma : Q \to C$, under the associative multiplication
$$(f_1, \gamma_1) \star (f_2, \gamma_2) := \big(f_2 \circ f_1,\; q \mapsto \min(\gamma_1(q), \gamma_2(f_1(q)))\big).$$
Let $S^1 := S \cup \{\mathrm{id}\}$ denote $S$ with an adjoined identity element (so empty products evaluate to $\mathrm{id}$). For every non-empty word $v \in \{0,1\}^+$, define its profile $\Pi(v) = (f_v, \gamma_v) \in S$ by
$$f_v(q) := \delta(q, v), \qquad \gamma_v(q) := \min\{\mathrm{col}(\delta(q, v')) : \varepsilon \neq v' \preceq v\},$$
where $v' \preceq v$ ranges over non-empty prefixes of $v$. A direct check confirms $\Pi(v_1 v_2) = \Pi(v_1) \star \Pi(v_2)$ for all $v_1, v_2 \in \{0,1\}^+$, because the non-empty prefixes of $v_1 v_2$ are the non-empty prefixes of $v_1$ together with $v_1 v'_2$ for non-empty prefixes $v'_2$ of $v_2$, and $\delta(q, v_1 v'_2) = \delta(\delta(q, v_1), v'_2)$. (Also, associativity of $\star$ holds immediately: both $((f_1,\gamma_1)\star(f_2,\gamma_2))\star(f_3,\gamma_3)$ and $(f_1,\gamma_1)\star((f_2,\gamma_2)\star(f_3,\gamma_3))$ have state map $f_3 \circ f_2 \circ f_1$ and color map $q \mapsto \min(\gamma_1(q), \gamma_2(f_1(q)), \gamma_3(f_2(f_1(q))))$.)

**Lemma (Stabilization).** Set $N := 2r$ and $D := N! = (2r)!$. For every $g = (f, \gamma) \in S$ and all integers $a, b \ge N$ with $a \equiv b \pmod{D}$, we have $g^a = g^b$.

*Proof.* Fix $q \in Q$. In the sequence $q_0 = q, q_1 = f(q_0), q_2 = f(q_1), \dots$, since $|Q| = r$, by the pigeonhole principle there exist $0 \le t < t + p \le r$ (so $1 \le p \le r$) with $q_{t+p} = q_t$; hence $q_{j+p} = q_j$ for all $j \ge t$.
- *State component:* Since $a, b \ge N = 2r \ge r \ge t$ and $p \in \{1, \dots, r\}$ divides $r! \mid D$, we have $a - t \equiv b - t \pmod{p}$ with $a - t, b - t \ge 0$, so $f^a(q) = q_a = q_b = f^b(q)$.
- *Color component:* By induction on $m \ge 1$, the color component of $g^m$ at $q$ is $\min_{0 \le j < m} \gamma(q_j)$. Since $a, b \ge 2r \ge r \ge t + p$, both $\{0, \dots, a-1\}$ and $\{0, \dots, b-1\}$ contain $\{0, \dots, t+p-1\}$, and every $j \ge t + p$ has $q_j = q_{t + ((j-t) \bmod p)} \in \{q_t, \dots, q_{t+p-1}\}$. Hence $\min_{0 \le j < a} \gamma(q_j) = \min_{0 \le j < t+p} \gamma(q_j) = \min_{0 \le j < b} \gamma(q_j)$. $\square$

### 3.2. Computable Ultimate Periodicity of $s_k := \Pi(R_k)$

Note that $N = 2r \ge 2$ and $D = (2r)! \ge 2r = N$. Consider any round $k \ge N$ and any unit $U_{e,k}$ with $0 \le e \le k$. Since $k + e + 3 \ge N + 3 > N$:
- $D \mid L_{e,k}$ and $L_{e,k} \ge (N + 3)! > D \ge N$, so $L_{e,k} - 1 \ge N$ and $L_{e,k} - 1 \equiv 2D - 1 \pmod{D}$ with $2D - 1 \ge 3$ and for $r \ge 1$, $2D - 1 \ge 2r - 1$ — indeed for $r = 1$, $D = 2$, $2D - 1 = 3 \ge 2 = N$; for $r \ge 2$, $D = (2r)! \ge 2r(2r-1) \ge 6r > N$, so $2D - 1 \ge N$ always.
- Likewise $D \mid L_{e',k'}$ and $L_{e',k'} \ge D \ge N$ (since $k' + e' + 3 \ge k + 3 > N$).
- By (4), $w_{e,k} \ge D \ge N$ and $w_{e,k} \equiv -(e' + 2) \pmod{D}$. Letting $\rho(x) := D + ((-x) \bmod D)$ (with $(-x) \bmod D \in \{0, \dots, D-1\}$), we have $\rho(e' + 2) \ge D \ge N$ and $\rho(e' + 2) \equiv w_{e,k} \pmod{D}$.
- By the Stabilization Lemma:
  $$\Pi(C_{e,k}) = \Pi(1)^{e+2} \star \Pi(0)^{2D-1} \star \Pi(1001) \star \Pi(0)^D =: \gamma(e),$$
  $$\Pi((C_{e,k})^{L_{e,k}}) = \gamma(e)^{L_{e,k}} = \gamma(e)^D.$$
  (Note $\Pi(1)^{e+2}$ depends only on $e \bmod D$ once $e + 2 \ge N$, and for $0 \le e < N$ it is just the fixed element $\Pi(1)^{e+2}$.)
- For $B_{e,k}$, we always have $u_{e,k} - 1 \ge L_{e,k} - 1 \ge N$ and $3 L_{e,k} - u_{e,k} - 1 \ge L_{e,k} - 1 \ge N$.

Now partition the units of $R_k = U_{0,k} \cdots U_{k,k}$ ($k \ge N$) into three ranges:

1. **Prefix ($0 \le e < N$):** Since $e < N \le k$, the successor is $(e', k') = (e+1, k)$, so $e' + 2 = e + 3$. By simulating $M_e$ for at most $N - 1$ steps, we decide computably whether $s_e < N$:
   - *Subcase 1a ($s_e < N$):* Since $k \ge N > s_e$, we have $u_{e,k} = L_{e,k} + (s_e + e + 3)!$. Because $D \mid L_{e,k}$, setting $\sigma_e := (s_e + e + 3)!$, we have
     $$u_{e,k} - 1 \equiv \sigma_e - 1 \pmod{D}, \qquad 3 L_{e,k} - u_{e,k} - 1 \equiv -\sigma_e - 1 \pmod{D}.$$
     Define $d_1(e) := D + ((\sigma_e - 1) \bmod D) \ge N$ and $d_2(e) := D + ((-\sigma_e - 1) \bmod D) \ge N$.
   - *Subcase 1b ($s_e \ge N$, including $s_e = \infty$):* Whether $s_e > k$ (so $u_{e,k} = L_{e,k}$) or $N \le s_e \le k$ (so $u_{e,k} = L_{e,k} + (s_e + e + 3)!$ with $s_e + e + 3 > N$, hence $D \mid (s_e + e + 3)!$), we have
     $$u_{e,k} - 1 \equiv -1 \pmod{D}, \qquad 3 L_{e,k} - u_{e,k} - 1 \equiv -1 \pmod{D}.$$
     Define $d_1(e) := 2D - 1 \ge N$ and $d_2(e) := 2D - 1 \ge N$.

   In both subcases, by the Stabilization Lemma,
   $$\Pi(U_{e,k}) = \gamma(e)^D \star \Pi(1)^{e+2} \star \Pi(0)^{d_1(e)} \star \Pi(1) \star \Pi(0)^{d_2(e)} \star \Pi(1) \star \Pi(0)^{\rho(e+3)} =: a_e \in S,$$
   a **computable constant independent of $k$**. Hence $A_{\mathrm{pref}} := a_0 \star a_1 \star \cdots \star a_{N-1} \in S$ is computable and independent of $k$.

2. **Middle ($N \le e \le k - 1$):** Here $e' = e + 1$, so $e' + 2 = e + 3$. Moreover, even if $s_e \le k$ (including $s_e = 0$), we have $s_e + e + 3 \ge N + 3 > N$, so $D \mid (s_e + e + 3)!$. Thus $u_{e,k} - 1 \equiv 3 L_{e,k} - u_{e,k} - 1 \equiv 2D - 1 \pmod{D}$, and by the Stabilization Lemma,
   $$\Pi(U_{e,k}) = \gamma(e)^D \star \Pi(1)^{e+2} \star \Pi(0)^{2D-1} \star \Pi(1) \star \Pi(0)^{2D-1} \star \Pi(1) \star \Pi(0)^{\rho(e+3)} =: b(e) \in S.$$
   Because $e + 2 \ge N$, $\Pi(1)^{e+2}$ depends only on $e \bmod D$ (Stabilization Lemma), and $\rho(e+3)$ depends only on $e \bmod D$. Therefore $b(e)$ is **computably purely periodic for $e \ge N$ with period $D$**.

3. **Last unit ($e = k$):** Same as Case 2, except $e' = 0$, so $e' + 2 = 2$:
   $$\Pi(U_{k,k}) = \gamma(k)^D \star \Pi(1)^{k+2} \star \Pi(0)^{2D-1} \star \Pi(1) \star \Pi(0)^{2D-1} \star \Pi(1) \star \Pi(0)^{\rho(2)} =: b_{\mathrm{last}}(k) \in S,$$
   which is **computably purely periodic for $k \ge N$ with period $D$**.

Combining 1–3, for every $k \ge N$ (working in $S^1$ for the empty product when $k = N$),
$$s_k = \Pi(R_k) = A_{\mathrm{pref}} \star \Big(\prod_{e=N}^{k-1} b(e)\Big) \star b_{\mathrm{last}}(k).$$
Let $H := b(N) \star b(N+1) \star \cdots \star b(N + D - 1) \in S$. Since $S^1$ is finite, we can computably find integers $0 \le q_1 < q_2 \le |S^1|$ such that $H^{q_1} = H^{q_2}$; set $p_0 := q_2 - q_1 \ge 1$, $K_0 := N + q_1 D$, and $T_0 := p_0 D \ge 1$. For every $k \ge K_0$, write $k - N = q D + j$ with $q \ge q_1$ and $0 \le j < D$. Then:
- $\prod_{e=N}^{k-1} b(e) = H^q \star \prod_{e=N}^{N+j-1} b(e)$, and since $(k + T_0) - N = (q + p_0) D + j$ with $H^{q + p_0} = H^q$ (because $q \ge q_1$ and $H^{q_1 + p_0} = H^{q_1}$), the middle product is unchanged when $k$ is replaced by $k + T_0$.
- Since $D \mid T_0$, we also have $b_{\mathrm{last}}(k + T_0) = b_{\mathrm{last}}(k)$.

Hence $s_{k + T_0} = s_k$ for all $k \ge K_0$.

### 3.3. Deciding Acceptance of $\alpha$

Compute the finite prefix $P_0 R_0 \cdots R_{K_0 - 1}$ (computable since $\alpha$ is computable) and its ending state $q_{K_0} := \delta_{\mathrm{init}}(P_0 R_0 \cdots R_{K_0 - 1}) \in Q$. Compute the macro-round profile
$$(F, \Gamma) := s_{K_0} \star s_{K_0 + 1} \star \cdots \star s_{K_0 + T_0 - 1} \in S.$$
Since $s_{k + T_0} = s_k$ for all $k \ge K_0$, for each $t \ge 0$ the state entering round $K_0 + t T_0$ is $q^{(t)} := F^t(q_{K_0})$, and the minimum color visited during the non-empty block $R_{K_0 + t T_0} \cdots R_{K_0 + (t+1) T_0 - 1}$ is $\Gamma(q^{(t)})$.

Since $|Q| = r$, compute the smallest $0 \le t_1 < t_2 \le r$ with $F^{t_1}(q_{K_0}) = F^{t_2}(q_{K_0})$. Then $q^{(t)}$ is purely periodic for $t \ge t_1$ with period $t_2 - t_1$, visiting exactly $\{q^{(t_1)}, \dots, q^{(t_2 - 1)}\}$. Because the blocks $R_{K_0 + t T_0} \cdots R_{K_0 + (t+1) T_0 - 1}$ ($t \ge t_1$) partition a cofinite suffix of $\alpha$ into finite non-empty segments, the minimum color appearing infinitely often in the run of $\mathcal{A}$ on $\alpha$ is precisely
$$c_{\min} := \min_{t_1 \le t < t_2} \Gamma(q^{(t)}).$$
Accept iff $c_{\min}$ is even. This decides $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$. $\square$

---

## 4. Undecidability of Problem 4 for $\mathbf{P}$

For each $e \in \mathbb{N}$, define the computable $\mathrm{FO}[<, P, Y]$ formula $\psi^{(4)}_e(X, Y, P)$ (ignoring $X$):
$$\psi^{(4)}_e(X, Y, P) := \exists m\, \forall t_0\, \forall a\, \forall a'\, \forall b\; \Big[\big(m < t_0 \land \mathrm{maxRun}_{e+2}(t_0) \land \mathrm{first1}(t_0, a) \land \mathrm{second1}(a, b) \land \mathrm{succ}(a', a)\big) \to \big((\mathrm{isC}(a, b) \to \neg Y(a')) \land (\neg \mathrm{isC}(a, b) \to Y(a'))\big)\Big].$$

We claim that $e \in K$ if and only if there exists a finite-state Moore automaton $\mathcal{A}$ over $\{0,1\} \times \{0,1\}$ with output alphabet $\{0,1\}$ such that $\mathbb{N} \models \forall X\, \psi^{(4)}_e(X, F_{\mathcal{A}}(X, \mathbf{P}), \mathbf{P})$.

- **($\Rightarrow$) Suppose $e \in K$, halting at step $s_e$.** Set $q := (s_e + e + 3)! + 1 \ge 7$. Construct a finite-state Moore automaton $\mathcal{A}_q$ reading $(x, p) \in \{0,1\}^2$ (ignoring $x$) with state set
  $$Q_q := \{0, 1, \dots, e+3\} \cup \{(\mathrm{cnt}, j) : 0 \le j < q\}, \qquad q_{\mathrm{init}} := 0,$$
  and transition/output functions:
  - From $c \in \{0, \dots, e+3\}$ on $(x, 1)$: move to $\min(c+1, e+3)$, output $0$.
  - From $c \in \{0, \dots, e+3\}$ on $(x, 0)$: if $c = e+2$, move to $(\mathrm{cnt}, 1)$ and output $0$ (note $1 \neq q - 2$ since $q \ge 7$); otherwise move to $0$ and output $0$.
  - From $(\mathrm{cnt}, j)$ on $(x, 1)$: move to $1$, output $0$.
  - From $(\mathrm{cnt}, j)$ on $(x, 0)$: set $j' := (j + 1) \bmod q$; move to $(\mathrm{cnt}, j')$, and output $1$ iff $j' = q - 2$.

  Let $K_1 := \max(e, s_e, q)$, and let $m$ be the last index of round $K_1 - 1$ (or $m := 0$ if $K_1 = 0$; actually $q \ge 7$ so $K_1 \ge 7$). Take any block $C_{e,k}$ or $B_{e,k}$ with $t_0 > m$; then $k \ge K_1 = \max(e, s_e, q)$. In particular $k + e + 3 \ge q$, so $q \mid L_{e,k}$.
  - The index immediately before the header $1^{e+2}$ has $\alpha$-bit $0$, so the state leaving that index is either $0$ or $(\mathrm{cnt}, j)$. Reading the $e+2$ consecutive $1$s of the header therefore drives $\mathcal{A}_q$ to state $c = e + 2$ immediately after $t_0$.
  - Over the ensuing $u - 1$ zeros (where $u = L_{e,k}$ for $C_{e,k}$ and $u = u_{e,k} = L_{e,k} + (s_e + e + 3)!$ for $B_{e,k}$; note $u - 1 \ge 5$), $\mathcal{A}_q$ enters $(\mathrm{cnt}, 1)$ at $t_0 + 1$ and, by induction on $\ell \in \{1, \dots, u - 1\}$, sits in state $(\mathrm{cnt}, \ell \bmod q)$ after $t_0 + \ell$ and outputs $1$ at $t_0 + \ell$ iff $\ell \equiv q - 2 \pmod{q}$.
  - At $a' = a - 1 = t_0 + (u - 1)$:
    - For $C_{e,k}$: $u - 1 = L_{e,k} - 1 \equiv q - 1 \not\equiv q - 2 \pmod{q}$, so $\mathcal{A}_q$ outputs $0$ ($\neg Y(a')$).
    - For $B_{e,k}$: $u - 1 = L_{e,k} + (s_e + e + 3)! - 1 \equiv (q - 1) - 1 = q - 2 \pmod{q}$, so $\mathcal{A}_q$ outputs $1$ ($Y(a')$).

  Since $\mathcal{A}_q$ ignores $x$, $\mathbb{N} \models \forall X\, \psi^{(4)}_e(X, F_{\mathcal{A}_q}(X, \mathbf{P}), \mathbf{P})$ holds.

- **($\Leftarrow$) Suppose $e \notin K$.** Assume for contradiction that some finite-state Moore automaton $\mathcal{A} = \langle Q, \{0,1\}^2, \delta, q_{\mathrm{init}}, \{0,1\}, \mathrm{out} \rangle$ with $S := |Q| \ge 1$ states satisfies $\mathbb{N} \models \forall X\, \psi^{(4)}_e(X, F_{\mathcal{A}}(X, \mathbf{P}), \mathbf{P})$. Instantiate $X := 0^\omega$ and let $Y := F_{\mathcal{A}}(0^\omega, \mathbf{P})$. By $\psi^{(4)}_e(0^\omega, Y, \mathbf{P})$, there exists $m \in \mathbb{N}$ such that every block of $U_{e,k}$ with $t_0 > m$ has $Y(a-1) = 0$ (for $C_{e,k}$) and $Y(a-1) = 1$ (for $B_{e,k}$).

  Choose $k := \max(e, m, S)$, and write $L := L_{e,k} = (k + e + 3)!$. Since $k \ge e$, the unit $U_{e,k}$ appears in round $k$, and every block header inside $U_{e,k}$ has $t_0 \ge \mathrm{start}(U_{e,k}) \ge 5 + k > m$ (since each round $0, \dots, k-1$ has length $\ge 1$). Since $e \notin K$, we have $u_{e,k} = L$.

  Label the $L$ consecutive copies of $C_{e,k}$ in $U_{e,k}$ as $C_1, \dots, C_L$. On input $(0^\omega, \mathbf{P})$, let $q_j \in Q$ ($1 \le j \le L$) be the state of $\mathcal{A}$ immediately after reading the header $1^{e+2}$ of $C_j$, and let $q_{L+1} \in Q$ be the state immediately after reading the header $1^{e+2}$ of $B_{e,k}$. Between the end of the header of $C_j$ and the end of the header of $C_{j+1}$ (or $B_{e,k}$ when $j = L$), $\mathcal{A}$ reads the exact same word
  $$z := (0,0)^{L-1}(0,1)(0,0)(0,0)(0,1)(0,0)^L(0,1)^{e+2}.$$
  Letting $T(q) := \delta(q, z)$, we have $q_{j+1} = T(q_j)$ for all $1 \le j \le L$.

  Because $L = (k + e + 3)! \ge (S + 3)! \ge 6S > 2S + 1$ (for every $S \ge 1$), we have $S + 1 \le L + 1$. By the pigeonhole principle on $q_1, \dots, q_{S+1} \in Q$, there exist $1 \le i < i' \le S + 1$ with $q_i = q_{i'}$. Set $p := i' - i \in \{1, \dots, S\}$ and $j^* := L + 1 - p$. Then:
  - $1 \le j^* \le L$ (since $1 \le p \le S < L$), and
  - $j^* - i \ge (L + 1 - S) - S = L + 1 - 2S \ge 0$, so $q_{j^*} = T^{j^* - i}(q_i)$, and hence
    $$q_{L+1} = T^p(q_{j^*}) = T^{j^* - i}(T^p(q_i)) = T^{j^* - i}(q_{i'}) = T^{j^* - i}(q_i) = q_{j^*}.$$
  Starting from $q_{j^*}$ in $C_{j^*}$ and from $q_{L+1} = q_{j^*}$ in $B_{e,k}$, $\mathcal{A}$ reads the exact same input $(0,0)^{L-1}$ up to $a - 1$ (since $u_{e,k} = L$). Therefore
  $$Y(a(C_{j^*}) - 1) = \mathrm{out}\big(\delta(q_{j^*}, (0,0)^{L-2}),\, (0,0)\big) = \mathrm{out}\big(\delta(q_{L+1}, (0,0)^{L-2}),\, (0,0)\big) = Y(a(B_{e,k}) - 1),$$
  contradicting $Y(a(C_{j^*}) - 1) = 0$ and $Y(a(B_{e,k}) - 1) = 1$.

Since $K$ is undecidable ($\Sigma^0_1$-complete), Problem 4 for $\mathbf{P}$ is undecidable. $\square$

---

## 5. Undecidability of Problem 5 for $\mathbf{P}$

For each $e \in \mathbb{N}$, define the computable $\mathrm{FO}[<, P, Y]$ formula $\psi^{(5)}_e(X, Y, P)$ (ignoring $X$):
$$\psi^{(5)}_e(X, Y, P) := \exists m\, \forall t_0\, \forall a\, \forall b\; \Big[\big(m < t_0 \land \mathrm{maxRun}_{e+2}(t_0) \land \mathrm{first1}(t_0, a) \land \mathrm{second1}(a, b) \land \neg\mathrm{isC}(a, b)\big) \to \big(Y(a) \leftrightarrow \neg Y(b)\big)\Big].$$

By §2, the antecedent picks out precisely the pairs $(a_{e,k}, b_{e,k})$ inside blocks $B_{e,k}$ with $k \ge e$ and $t_0(B_{e,k}) > m$. We claim that $e \in K$ iff there exists a finite-state Moore automaton $\mathcal{A}$ over $\{0,1\}$ with output alphabet $\{0,1\}$ such that $\mathbb{N} \models \forall X\, \psi^{(5)}_e(X, F_{\mathcal{A}}(X), \mathbf{P})$.

- **($\Rightarrow$) Suppose $e \in K$, halting at step $s_e$.** Set $q := (s_e + e + 3)! + 1 \ge 7$. Let $\mathcal{A}_q$ be the $q$-state Moore automaton with state set $\{0, \dots, q-1\}$, initial state $0$, $\delta(j, x) := (j + 1) \bmod q$, and $\mathrm{out}(j, x) := 1$ iff $j = 0$. For every $X \in \{0,1\}^\omega$ and every $t \in \mathbb{N}$, we have $F_{\mathcal{A}_q}(X)(t) = 1$ iff $t \equiv 0 \pmod{q}$.

  Set $K_1 := \max(e, s_e, q)$, and let $m$ be the last index of round $K_1 - 1$. For any $B_{e,k}$ with $t_0(B_{e,k}) > m$, we have $k \ge K_1$, so $q \mid L_{e,k}$. By (2) and (3):
  - $t_0(B_{e,k}) \equiv 0 \pmod{L_{e,k}}$, hence $t_0(B_{e,k}) \equiv 0 \pmod{q}$.
  - $b_{e,k} = t_0(B_{e,k}) + 3 L_{e,k} \equiv 0 \pmod{q}$, so $F_{\mathcal{A}_q}(X)(b_{e,k}) = 1$.
  - $a_{e,k} = t_0(B_{e,k}) + L_{e,k} + (s_e + e + 3)! \equiv (s_e + e + 3)! = q - 1 \not\equiv 0 \pmod{q}$, so $F_{\mathcal{A}_q}(X)(a_{e,k}) = 0$.

  Thus $Y(a_{e,k}) \leftrightarrow \neg Y(b_{e,k})$ holds for all such $B_{e,k}$, and $\mathbb{N} \models \forall X\, \psi^{(5)}_e(X, F_{\mathcal{A}_q}(X), \mathbf{P})$.

- **($\Leftarrow$) Suppose $e \notin K$.** Assume for contradiction that some finite-state Moore automaton $\mathcal{A}$ with $S \ge 1$ states satisfies $\mathbb{N} \models \forall X\, \psi^{(5)}_e(X, F_{\mathcal{A}}(X), \mathbf{P})$. Set $X := 0^\omega$ and $Y := F_{\mathcal{A}}(0^\omega)$. Because $\mathcal{A}$ is finite state and $0^\omega$ is constant, the state sequence $q_t = \delta_{\mathrm{init}}(0^t)$ is ultimately periodic: there exist $d \ge 0$ and $p \in \{1, \dots, S\}$ such that $q_{t+p} = q_t$, and hence $Y(t+p) = Y(t)$, for all $t \ge d$.

  Let $m$ witness $\psi^{(5)}_e(0^\omega, Y, \mathbf{P})$, and pick $k := \max(e, m, d, p)$. Then $U_{e,k}$ appears in round $k$, $a_{e,k} > t_0(B_{e,k}) \ge 5 + k > \max(m, d)$, and $b_{e,k} > a_{e,k} > d$. Since $e \notin K$, we have $u_{e,k} = L_{e,k}$, so
  $$b_{e,k} - a_{e,k} = 2 L_{e,k} = 2(k + e + 3)!.$$
  Since $k + e + 3 > p$, we have $p \mid (b_{e,k} - a_{e,k})$. By ultimate periodicity of $Y$ with period $p$ from $d$ onward, $Y(a_{e,k}) = Y(b_{e,k})$, contradicting $Y(a_{e,k}) \leftrightarrow \neg Y(b_{e,k})$.

Since $K$ is undecidable, Problem 5 for $\mathbf{P}$ is undecidable. $\square$
