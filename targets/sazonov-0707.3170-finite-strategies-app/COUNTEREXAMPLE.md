# Counterexample — Sazonov (2007), Note 7.15: Finite Sequential Strategies Are Not Closed Under Application

**Verdict:** **CONFIRMED (NOT CLOSED)** — An explicit 3-strategy, 6-entry finite (and $0$-restricted) system of sequential strategies $\langle M, \mathcal{M}\rangle$ contains finite strategies $p : \sigma \to (\sigma \to \iota) \to \iota$ and $s_0 : \sigma$ (where $\rho = \iota \to \iota$ and $\sigma = \rho \to \iota$) whose application $\langle\!\langle p\, s_0\rangle\!\rangle \in \mathcal{Q}$ in the universal system $\langle \mathcal{Q}, \mathcal{Q}\rangle$ is **not** finite: its domain on $\mathbb{N}^*$ is exactly $\{0^k : k \in \mathbb{N}\}$ (infinite) and it has countably infinitely many pairwise distinct descendant strategies $\{q_k : k \in \mathbb{N}\}$ in $\mathcal{Q}$.

This resolves **Note 7.15** (p. 36, recalled in Section 9, p. 46) of Vladimir Sazonov, *"Inductive Definition and Domain Theoretic Properties of Fully Abstract Models for PCF and PCF+"*, *LMCS* **3**(3:7):1–50 (2007), `doi:10.2168/LMCS-3(3:7)2007`, `arXiv:0707.3170`:

> *"Also, arbitrary finite strategies are probably not closed under application (note that ranking is essentially used in the proof of the following theorem), however evidently giving rise to finitely restricted strategies."*

> **Scope note (why $\langle \mathcal{Q}, \mathcal{Q}\rangle$ and not modulo $\simeq$):** Modulo the extensional equivalence $\simeq$ (i.e., in $\widetilde{\mathcal{Q}} = \mathcal{Q}/{\simeq}$), Theorem 7.13(a) states that every finite strategy is $\simeq$-equivalent to a finitary strategy, Theorem 7.16 proves that finitary strategies are closed under $\langle\!\langle - \rangle\!\rangle$, and Lemma 6.4 shows $\langle\!\langle - \rangle\!\rangle$ respects $\simeq$; thus modulo $\simeq$ finite strategies are trivially closed under application. Note 7.15 therefore concerns closure of finite strategies (Definition 7.4) as strategies in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ itself (contrasted directly with $k$-restricted strategies in the first sentence of Note 7.15 and finitary strategies in Theorem 7.16).

---

## 1. Exact Definitions (Sazonov 2007)

- **System of strategies** (Def. 3.1, pp. 14–15; §3.1.3, p. 16): a pair $\langle M, \mathcal{M}\rangle$ with typed elements $M$ and a partial function $\mathcal{M} : M \times \mathbb{N}^* \rightharpoonup \mathrm{Basic\text{-}Terms}(M) \cup \mathbb{N}$ such that for $m : (\alpha_1, \dots, \alpha_n \to \iota)$, every defined query uses only canonical variables $x_1:\alpha_1, \dots, x_n:\alpha_n$ and has type $\iota$, plus:
  1. If $\mathcal{M}(m, w) \in \mathbb{N}$ then $\mathcal{M}(m, wu) = \bot$ for all non-empty $u \in \mathbb{N}^*$.
  2. $\mathcal{M}(m, w)$ is defined only for $m$-self-consistent $w = v_1\cdots v_k$: for all proper prefixes $w^i, w^j$, $\mathcal{M}(m, w^i) = \mathcal{M}(m, w^j) \in \mathrm{Basic\text{-}Terms}(M) \implies v_{i+1} = v_{j+1}$.
- **Finite strategy** (Def. 7.4, p. 32): a system $\langle M', \mathcal{M}'\rangle$ is *finite* if both the set $M'$ and the partial function $\mathcal{M}'$ are finite; a strategy in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ is *finite* if it is the unique homomorphic image in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ of some $m \in M'$ in a finite system (equivalently, lies in a finite restriction of $\langle \mathcal{Q}, \mathcal{Q}\rangle$).
- **Homomorphism** (§6, p. 24; Thm. A.3, p. 50): a type-preserving map $\phi : \langle M, \mathcal{M}\rangle \to \langle M', \mathcal{M}'\rangle$ satisfying $\mathcal{M}'(\phi(m), w) = (\mathcal{M}(m, w))^\phi$ for all $m \in M$, $w \in \mathbb{N}^*$ (with $\bot^\phi = \bot$). Note that this preserves definedness identically:
  $$\{w \in \mathbb{N}^* : \mathcal{M}'(\phi(m), w) \neq \bot\} = \{w \in \mathbb{N}^* : \mathcal{M}(m, w) \neq \bot\}.$$
- **Operational semantics $\widehat{\mathcal{M}}(\langle\!\langle A\rangle\!\rangle, u)$** (§6.2, pp. 26–28): deterministic rules on $H^* = (\mathrm{Basic\text{-}Terms}(M) \cup \mathbb{N})^*$:
  - `(H1)` $h C w \vdash h v$ if $C = m D_1\cdots D_n$ and $\mathcal{M}(m, w) = v \in \mathbb{N}$;
  - `(H2)` $h C w \vdash h C w C'$ if $C = m D_1\cdots D_n$ and $\mathcal{M}(m, w) = B\{x_1,\dots,x_n\} \in \mathrm{Basic\text{-}Terms}(M)$, with $C' = B\{D_1,\dots,D_n\}$;
  - `(H3)` $v h C \vdash h v$ if $C$ is headed by a variable $y_j$;
  with initial configuration $u (A\bar y)$:
  - `(^1)` $u(A\bar y) \vdash v \in \mathbb{N}$ ($u$ exhausted) $\implies \widehat{\mathcal{M}}(\langle\!\langle A\rangle\!\rangle, u) = v$;
  - `(^2)` $u(A\bar y) \vdash (A\bar y) h C$ ($u$ exhausted, $C$ variable-headed) $\implies \widehat{\mathcal{M}}(\langle\!\langle A\rangle\!\rangle, u) = \delta(C)$, where $\delta$ wraps every maximal variable-free subterm in $\langle\!\langle - \rangle\!\rangle$;
  - `(^3)` infinite, dead-ended, or proper-prefix-terminating $\implies \widehat{\mathcal{M}}(\langle\!\langle A\rangle\!\rangle, u) = \bot$.

---

## 2. Minimal Counterexample $\langle M_{\min}, \mathcal{M}_{\min}\rangle$ ($|M_{\min}| = 3$, $|\mathrm{dom}(\mathcal{M}_{\min})| = 6$)

Let $\rho := \iota \to \iota$ and $\sigma := \rho \to \iota = (\iota \to \iota) \to \iota$. Set $M_{\min} = \{s_0, q, p\}$ with types:
- $s_0 : \sigma$ (no arguments; $\bar x = ()$);
- $q : \sigma \to \sigma = (\sigma, \rho \to \iota)$ (canonical variables $x_1 : \sigma$, $x_2 : \rho$);
- $p : \sigma \to (\sigma \to \iota) \to \iota$ (canonical variables $x_1 : \sigma$, $x_2 : \sigma \to \iota$).

Define $\mathcal{M}_{\min}$ on exactly $6$ pairs (undefined everywhere else):
$$\begin{aligned}
\mathcal{M}_{\min}(s_0, \Lambda) &= 0, \\
\mathcal{M}_{\min}(q, \Lambda) &= x_2(x_1 x_2), \\
\mathcal{M}_{\min}(q, 0) &= x_1 x_2, \\
\mathcal{M}_{\min}(q, 00) &= 0, \\
\mathcal{M}_{\min}(p, \Lambda) &= x_2 x_1, \\
\mathcal{M}_{\min}(p, 0) &= p(q x_1) x_2.
\end{aligned}$$

### Static validity
1. **Typing (Def. 3.1):** $x_1 x_2 : \iota$ and $x_2(x_1 x_2) : \iota$ for $q$; $x_2 x_1 : \iota$ and $p(q x_1)x_2 : \iota$ for $p$; $0 \in \mathbb{N}$ for $s_0$ and $(q,00)$. All free variables belong to the canonical lists.
2. **No extension after $\mathbb{N}$ (§3.1.3(1)):** outputs in $\mathbb{N}$ occur only at $(s_0, \Lambda)$ and $(q, 00)$, neither of which has a proper extension in $\mathrm{dom}(\mathcal{M}_{\min})$.
3. **Self-consistency (§3.1.3(2)):** $s_0$ has no query histories; $q$'s two queries $x_2(x_1 x_2)$ and $x_1 x_2$ are distinct; $p$'s two queries $x_2 x_1$ and $p(q x_1) x_2$ are distinct. Every history in $\mathrm{dom}(\mathcal{M}_{\min})$ is prefix-closed.
4. **Finiteness & $0$-restriction (Defs. 7.4–7.5):** $|M_{\min}| = 3$, $|\mathrm{dom}(\mathcal{M}_{\min})| = 6$, and every integer appearing in prompts or outputs is $0$, so $\langle M_{\min}, \mathcal{M}_{\min}\rangle$ is $0$-restricted.

*(Note: $\langle M_{\min}, \mathcal{M}_{\min}\rangle$ is not ranked because $p$ calls itself on prompt $0$, matching Sazonov's parenthetical remark on ranking.)*

---

## 3. Complete Proof That $\langle\!\langle p\, s_0\rangle\!\rangle \in \mathcal{Q}$ Is Not Finite

Write $A_n := q^n s_0 : \sigma$ (with $A_0 = s_0$, $A_{n+1} = q A_n$). Let $z = y_1 : \rho$ be the canonical variable for $A_n$, and let $y = y_1 : \sigma \to \iota$ be the canonical variable for $p s_0 : (\sigma \to \iota) \to \iota$.

### Lemma 1 (Exact behavior of $\langle\!\langle A_n\rangle\!\rangle$)
For every $n \ge 0$, every $r \in \mathbb{N}^*$, and every $h \in H^*$:
1. *(Termination at $0^n$)*: $0^n r h (A_n z) \vdash r h 0$.
2. *(Partial trace for $0 \le j < n$)*: $0^j r h (A_n z) \vdash r h (A_n z) 0 (A_{n-1} z) 0 \cdots (A_{n-j} z) (z (A_{n-1-j} z))$.

*Proof.* Both follow by straightforward induction.
1. For $n = 0$: $r h (s_0 z) \vdash_{\text{(H1)}} r h 0$ since $\mathcal{M}_{\min}(s_0, \Lambda) = 0$. For $n \ge 1$:
   $$\begin{aligned}
   0^n r h (A_n z)
   &\vdash_{\text{(H2)}} 0^n r h (A_n z) (z (A_{n-1} z)) && (\mathcal{M}_{\min}(q, \Lambda) = x_2(x_1 x_2)) \\
   &\vdash_{\text{(H3)}} 0^{n-1} r h (A_n z) 0 \\
   &\vdash_{\text{(H2)}} 0^{n-1} r h (A_n z) 0 (A_{n-1} z) && (\mathcal{M}_{\min}(q, 0) = x_1 x_2) \\
   &\vdash_{\text{IH}} r h (A_n z) 0 0 && (\text{with } h' = h (A_n z) 0) \\
   &\vdash_{\text{(H1)}} r h 0 && (\mathcal{M}_{\min}(q, 00) = 0).
   \end{aligned}$$
2. For $j = 0$ ($n \ge 1$): $r h (A_n z) \vdash_{\text{(H2)}} r h (A_n z) (z (A_{n-1} z))$. For $1 \le j < n$: the first three steps above yield $0^{j-1} r h (A_n z) 0 (A_{n-1} z)$, and applying the IH to $(j-1, n-1)$ with $h' = h (A_n z) 0$ completes the trace. $\square$

**Consequence for $\widehat{\mathcal{M}}_{\min}(\langle\!\langle A_n\rangle\!\rangle, u)$:**
- For $0 \le j < n$: setting $r = h = \Lambda$ in (2), $u = 0^j$ is exhausted and the final task $z (A_{n-1-j} z)$ is variable-headed (`^2`), so $\widehat{\mathcal{M}}_{\min}(\langle\!\langle A_n\rangle\!\rangle, 0^j) = \delta(z (A_{n-1-j} z)) = z(\langle\!\langle A_{n-1-j}\rangle\!\rangle z)$.
- For $u = 0^n$: setting $r = h = \Lambda$ in (1), $0^n (A_n z) \vdash 0$ (`^1`), so $\widehat{\mathcal{M}}_{\min}(\langle\!\langle A_n\rangle\!\rangle, 0^n) = 0$.
- For $u = 0^k$ with $k > n$: the proper prefix $0^n$ already yields $0$, so case `^3` gives $\bot$.
- For $u = 0^j v w'$ with $v \neq 0$: if $j \ge n$, proper prefix $0^n$ yields $0$ (`^3`, $\bot$). If $j < n$, part (2) with $r = v w'$ and $h = \Lambda$ reaches $v w' (A_n z) 0 \cdots (A_{n-j} z) (z (A_{n-1-j} z))$, and `(H3)` pops $v$ to give $w' (A_n z) 0 \cdots (A_{n-j} z) v$. Because $n - j \ge 1$, the head of $A_{n-j} z$ is $q$, and its trailing prompt is $v \neq 0$; since $\mathcal{M}_{\min}(q, v) = \bot$, the derivation dead-ends (`^3`, $\bot$).

Hence $\mathrm{dom}(\widehat{\mathcal{M}}_{\min}(\langle\!\langle A_n\rangle\!\rangle, \cdot)) = \{0^0, 0^1, \dots, 0^n\}$, with unique $\mathbb{N}$-output $0$ at $u = 0^n$.

### Lemma 2 (Exact behavior of $\langle\!\langle p\, s_0\rangle\!\rangle$)
For every $k \ge 0$, $n \ge 0$, $r \in \mathbb{N}^*$, and $h \in H^*$:
$$0^k r h (p A_n y) \vdash r h (p A_n y) 0 (p A_{n+1} y) 0 \cdots (p A_{n+k} y) (y A_{n+k}).$$

*Proof.* Induction on $k$. For $k = 0$: $r h (p A_n y) \vdash_{\text{(H2)}} r h (p A_n y) (y A_n)$ since $\mathcal{M}_{\min}(p, \Lambda) = x_2 x_1$. For $k \ge 1$:
$$\begin{aligned}
0^k r h (p A_n y)
&\vdash_{\text{(H2)}} 0^k r h (p A_n y) (y A_n) \\
&\vdash_{\text{(H3)}} 0^{k-1} r h (p A_n y) 0 \\
&\vdash_{\text{(H2)}} 0^{k-1} r h (p A_n y) 0 (p A_{n+1} y) && (\mathcal{M}_{\min}(p, 0) = p(q x_1) x_2) \\
&\vdash_{\text{IH}} r h (p A_n y) 0 (p A_{n+1} y) 0 \cdots (p A_{n+k} y) (y A_{n+k}). \quad\square
\end{aligned}$$

**Consequence for $\widehat{\mathcal{M}}_{\min}(\langle\!\langle p\, s_0\rangle\!\rangle, u)$:**
- For $u = 0^k$ ($k \ge 0$): setting $n = 0$, $r = h = \Lambda$, $u = 0^k$ is exhausted and $y A_k$ is variable-headed (`^2`), so $\widehat{\mathcal{M}}_{\min}(\langle\!\langle p\, s_0\rangle\!\rangle, 0^k) = \delta(y A_k) = y \langle\!\langle A_k\rangle\!\rangle$.
- For $u = 0^k v w'$ with $v \neq 0$: Lemma 2 with $n = 0$, $r = v w'$, $h = \Lambda$ followed by `(H3)` ends at $w' (p s_0 y) 0 \cdots (p A_k y) v$. Since $\mathcal{M}_{\min}(p, v) = \bot$, the derivation dead-ends (`^3`, $\bot$).

Hence $\mathrm{dom}(\widehat{\mathcal{M}}_{\min}(\langle\!\langle p\, s_0\rangle\!\rangle, \cdot)) = \{0^k : k \in \mathbb{N}\}$.

### Theorem (Non-finiteness in $\langle \mathcal{Q}, \mathcal{Q}\rangle$)
Let $\phi : \langle M_{\min}, \mathcal{M}_{\min}\rangle \to \langle \mathcal{Q}, \mathcal{Q}\rangle$ and $\psi : \langle \widehat{M}_{\min}, \widehat{\mathcal{M}}_{\min}\rangle \to \langle \mathcal{Q}, \mathcal{Q}\rangle$ be the unique homomorphisms (Theorem A.3, p. 50). Put $\bar p = \phi(p)$, $\bar s_0 = \phi(s_0)$, $\bar q = \phi(q)$, $q_k := \psi(\langle\!\langle A_k\rangle\!\rangle) \in \mathcal{Q}_\sigma$, and $r := \psi(\langle\!\langle p\, s_0\rangle\!\rangle) \in \mathcal{Q}_{(\sigma\to\iota)\to\iota}$.

1. **Identity with application in $\langle \mathcal{Q}, \mathcal{Q}\rangle$:** The homomorphism $\phi$ transports every `(H1)`–`(H3)` derivation over $M_{\min}$ identically to a derivation over $\mathcal{Q}$, inducing a homomorphism $\hat\phi : \langle \widehat{M}_{\min}, \widehat{\mathcal{M}}_{\min}\rangle \to \langle \widehat{\mathcal{Q}}, \widehat{\mathcal{Q}}\rangle$ sending $\langle\!\langle A\rangle\!\rangle \mapsto \langle\!\langle A^\phi\rangle\!\rangle$. Composing with the unique homomorphism $\langle \widehat{\mathcal{Q}}, \widehat{\mathcal{Q}}\rangle \to \langle \mathcal{Q}, \mathcal{Q}\rangle$ yields a homomorphism $\langle \widehat{M}_{\min}, \widehat{\mathcal{M}}_{\min}\rangle \to \langle \mathcal{Q}, \mathcal{Q}\rangle$, which equals $\psi$ by Theorem A.3 uniqueness. Thus $r = \langle\!\langle \bar p\, \bar s_0\rangle\!\rangle$ in $\langle \mathcal{Q}, \mathcal{Q}\rangle$.
2. **$\bar p$ and $\bar s_0$ are finite strategies in $\langle \mathcal{Q}, \mathcal{Q}\rangle$:** $\{\bar s_0, \bar q, \bar p\}$ with $\mathcal{Q}$ restricted to the 6 pairs corresponding to $\mathrm{dom}(\mathcal{M}_{\min})$ is a finite restriction of $\langle \mathcal{Q}, \mathcal{Q}\rangle$ (notice $\mathcal{Q}(\bar p, 0) = \bar p(\bar q x_1) x_2$ references only $\bar p, \bar q$).
3. **Distinctness and §3.1.3 validity of $r$ and $q_k$ in $\langle \mathcal{Q}, \mathcal{Q}\rangle$:**
   - For all $k \ge 0$, $\mathcal{Q}(q_k, 0^k) = 0$ whereas for $j \neq k$, $\mathcal{Q}(q_j, 0^k) \neq 0$ (it is a query when $k < j$ and $\bot$ when $k > j$). Thus the strategies $q_k$ ($k \in \mathbb{N}$) are **pairwise distinct** elements of $\mathcal{Q}_\sigma$.
   - For each $q_k$, $\mathcal{Q}(q_k, 0^j) = z(q_{k-1-j} z)$ ($0 \le j < k$) are pairwise distinct in $\mathrm{Basic\text{-}Terms}(\mathcal{Q})$ and $0$ occurs only at $0^k$ with no proper extensions; thus $q_k$ satisfies §3.1.3.
   - For $r$, $\mathcal{Q}(r, 0^k) = y q_k$ ($k \in \mathbb{N}$) are pairwise distinct in $\mathrm{Basic\text{-}Terms}(\mathcal{Q})$ and $r$ never outputs $\mathbb{N}$; thus $r$ satisfies §3.1.3 (and Appendix A conditions (1)–(5) directly, with $r(0^k) = y\,\square_\sigma$ and $\lambda w.\,r(0^k\bar 1 w) = q_k$, and $q_k(0^j) = z(\square_\sigma z)$ and $\lambda w.\,q_k(0^j\bar 1 w) = q_{k-1-j}$).
4. **Not finite:** Suppose for contradiction that $r = \phi'(m')$ for some homomorphism $\phi' : \langle M', \mathcal{M}'\rangle \to \langle \mathcal{Q}, \mathcal{Q}\rangle$ with $\langle M', \mathcal{M}'\rangle$ finite (Def. 7.4). Then
   $$\{u \in \mathbb{N}^* : \mathcal{M}'(m', u) \neq \bot\} = \{u \in \mathbb{N}^* : \mathcal{Q}(r, u) \neq \bot\} = \{0^k : k \in \mathbb{N}\},$$
   contradicting that $\mathcal{M}'$ is finite. (Independently, $r$ has infinitely many pairwise distinct descendant strategies $\{q_k : k \in \mathbb{N}\}$ in $\mathcal{Q}$.)

Also, $r$ is $0$-restricted and satisfies $[r] = \bot_{(\sigma\to\iota)\to\iota}$ (never returning a value in $\mathbb{N}$), matching Note 7.15's remark that application of arbitrary finite strategies yields finitely restricted (though not necessarily finite) strategies. $\square$

---

## 4. Strengthened Variants (Also Verified in `verify.py`)

1. **All-queries-variable-headed system $M_{\mathrm{var}}$ ($|M_{\mathrm{var}}| = 4$, $|\mathrm{dom}(\mathcal{M}_{\mathrm{var}})| = 8$, $0$-restricted):**
   Add $f : \rho$ with $\mathcal{M}(f, \Lambda) = x_1$, $\mathcal{M}(f, 0) = 0$, and take $p : \rho \to \sigma \to (\sigma \to \iota) \to \iota$ with $\mathcal{M}(p, \Lambda) = x_3 x_2$, $\mathcal{M}(p, 0) = x_1(p\, x_1 (q\, x_2) x_3)$ (keeping $s_0, q$ unchanged). Every query in $M_{\mathrm{var}}$ is variable-headed. The term $\langle\!\langle p\, f\, s_0\rangle\!\rangle$ has $\widehat{\mathcal{M}}(\langle\!\langle p\, f\, s_0\rangle\!\rangle, 0^k) = y_1 \langle\!\langle A_k\rangle\!\rangle$ for all $k \ge 0$, and even the single binary application $\langle\!\langle p\, f\rangle\!\rangle$ has $\widehat{\mathcal{M}}(\langle\!\langle p\, f\rangle\!\rangle, 0^k) = y_2 (\langle\!\langle q\rangle\!\rangle^k y_1)$ for all $k \ge 0$ (pairwise distinct nesting depths in $\mathrm{Basic\text{-}Terms}(\mathcal{Q})$).
2. **Non-bottom functional extension $M_{\mathrm{ext}}$ ($|M_{\mathrm{ext}}| = 3$, $|\mathrm{dom}(\mathcal{M}_{\mathrm{ext}})| = 8$, $1$-restricted):**
   Extend $M_{\min}$ by $\mathcal{M}(p, 1) = 1$ and $\mathcal{M}(p, 01) = 1$. Then $\widehat{\mathcal{M}}(\langle\!\langle p\, s_0\rangle\!\rangle, 0^k) = y_1 \langle\!\langle A_k\rangle\!\rangle$ still holds for all $k \ge 0$, while $\widehat{\mathcal{M}}(\langle\!\langle p\, s_0\rangle\!\rangle, 0^k 1) = 1$ for all $k \ge 0$, so $[\langle\!\langle p\, s_0\rangle\!\rangle] \neq \bot$ (it returns $1$ on any $y$ with $y(q^j s_0) = 0$ for $j < k$ and $y(q^k s_0) = 1$).
3. **Remark on canonical form (5.1) (Def. 5.1, p. 21):** Note 7.15 concerns *"arbitrary finite strategies"* (Def. 7.4), without assuming canonical form (5.1) (just as Theorem 7.16 proves closure of finitary strategies without assuming (5.1)). Also, Note 6.2's canonicalization of $\langle\!\langle p\, s_0\rangle\!\rangle$'s outputs replaces $y q_k$ by $y(K q_k y)$, which leaves $\mathrm{dom}(\mathcal{Q}(r, \cdot)) = \{0^k : k \in \mathbb{N}\}$ infinite.

---

## 5. Computational Verification

Run `.venv/bin/python -B -W error -u targets/sazonov-0707.3170-finite-strategies-app/verify.py`:
- Exit code `0`, `EXT_AST: {'floats': [], 'divs': [], 'float_calls': []} lines= 561` (`2026-12-24T08:36:36Z`).
- Exact static checks (Def. 3.1 typing, §3.1.3 no-extension-after-$\mathbb{N}$ and self-consistency, $k$-restriction), exact deterministic `(H1)`–`(H3)` simulation for $M_{\min}$ ($n, k \le 12$), $M_{\mathrm{var}}$ ($k \le 12$, both $\langle\!\langle p\, f\, s_0\rangle\!\rangle$ and $\langle\!\langle p\, f\rangle\!\rangle$), $M_{\mathrm{ext}}$ ($k \le 8$), and finitary sanity check ($\langle\!\langle q^3 s_0\rangle\!\rangle$ has exactly $4$ live prompts $\{0^0, 0^1, 0^2, 0^3\}$ in $\{0,1\}^{\le 5}$).
