# Proof: $\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$

**Resolves:** First separation in **Section 7 (*Challenging Open Questions*), item (1)** of Harumichi Nishimura and Tomoyuki Yamakami, *"Interactive Proofs with Quantum Finite Automata"*, `arXiv:1401.2929v2` (*Theor. Comput. Sci.* **568**:1–18, 2015, `doi:10.1016/j.tcs.2014.11.030`), `NY-QIP-III-posting-2014.tex` lines 1722–1725 (12.9 years old):

> **Theorem.** Let $L_{\mathrm{eq}} := \{a^n b^n : n \in \mathbb{N}\} \subseteq \{a, b\}^*$. For every constant $\epsilon \in (0, 1)$, there exists an always-halting, rational-amplitude, measure-many 1qfa verifier $V$ and a classical prover $P$ witnessing $L_{\mathrm{eq}} \in \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ under the exact formalism of `arXiv:1401.2929v2` §2.1 and §3. Consequently, for every $\epsilon \in (0, 1)$,
> $$\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG} \;\subsetneq\; \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover}).$$

*(Scope boundary: Does NOT address the second separation $\mathrm{QIP}(2\mathrm{qfa}, \mathrm{poly\text{-}time}) \neq \mathrm{QIP}(2\mathrm{qfa}, \mathrm{poly\text{-}time}, c\text{-prover})$, nor footnote 6's stricter variant where the communication cell itself is restricted to behave classically.)*

---

## 1. Exact Model Check (`arXiv:1401.2929v2` §2.1 & §3)

Recall from `NY-QIP-III-posting-2014.tex` L562–811:
- A measure-many 1qfa verifier $V = (Q, \check{\Sigma}, \Gamma, \delta, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}})$ has finite $Q = Q_{\mathrm{non}} \sqcup Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}}$ with $q_0 \in Q_{\mathrm{non}}$, input alphabet $\Sigma = \{a, b\}$, $\check{\Sigma} = \{a, b, \cent, \$\}$, finite communication alphabet $\Gamma \ni \#$, and for each $\sigma \in \check{\Sigma}$ a unitary operator $V_\sigma$ on $\mathcal{V} \otimes \mathcal{M} = \mathrm{span}\{|q, \gamma\rangle : q \in Q, \gamma \in \Gamma\}$. The head always moves right ($d = +1$), so $V$ is automatically unidirectional and well-formed (since $U_\delta^x$ shifts head coordinate $k \mapsto k+1 \pmod{|x|+2}$ and applies unitary $V_{x_{(k)}}$ on each slice $k$).
- On input $x = x_1 \cdots x_\ell \in \Sigma^\ell$ (with $x_{(0)} = \cent$, $x_{(\ell+1)} = \$$), the computation starts at $|\Phi_0\rangle = |q_0, 0\rangle |\#\rangle |\#^\infty\rangle$ (we suppress the deterministic head index $t$ from step $t$), and alternates:
  $$|\Phi_{2i+1}\rangle = (E_{\mathrm{non}} \otimes I_1)(V_{x_{(i)}} \otimes I_1)|\Phi_{2i}\rangle, \qquad |\Phi_{2i+2}\rangle = (I_2 \otimes U_{P, i+1}^x)|\Phi_{2i+1}\rangle$$
  for $i = 0, \dots, \ell$, ending with $|\Phi_{2\ell+3}\rangle = (E_{\mathrm{non}} \otimes I_1)(V_\$ \otimes I_1)|\Phi_{2\ell+2}\rangle$. Accepting (rejecting) probabilities are the sums of $\|(E_{\mathrm{acc}} \otimes I_1)(V_{x_{(i)}} \otimes I_1)|\Phi_{2i}\rangle\|^2$ (resp. $E_{\mathrm{rej}}$) over $i = 0, \dots, \ell + 1$.
- A **classical prover** $P$ (L807) has a finite private tape alphabet $\Delta \ni \#$, private Hilbert space $\mathcal{P} = \mathrm{span}\{|y\rangle : y \in \Delta^\infty_{\mathrm{fin}}\}$, and on each input $x$ applies a sequence of operators $U_{P, i}^x = S_{P, i}^x \otimes I$ on $\mathcal{M} \otimes \mathcal{P}$ (where $\dim(S_{P, i}^x) < \infty$) that are **unitary matrices with all entries in $\{0, 1\}$** — i.e., **bijections (permutations)** on the computational basis $\Gamma \times \Delta^\infty_{\mathrm{fin}}$.
- Notice `1401.2929v2` L787 defines $\mathrm{QIP}(\mathcal{R}) := \bigcup_{\epsilon' > 0} \mathrm{QIP}_{1/2+\epsilon', 1/2+\epsilon'}(\mathcal{R})$, so showing $L_{\mathrm{eq}} \in \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ for every $\epsilon \in (0, 1)$ gives $L_{\mathrm{eq}} \in \mathrm{QIP}_{1-\epsilon, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ for every $\epsilon \in (0, 1/2)$, hence $L_{\mathrm{eq}} \in \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$.

*(Intuition: On $a^n b^m$, $V$ splits into $2^t$ branches indexed by $w \in \{A, B\}^t$. Branch $w$ multiplies its branch count by $K^{k_A(w)}$ on each $a$ and by $K^{k_B(w)}$ on each $b$, leaving a uniform superposition of $K^{n k_A(w) + m k_B(w)}$ copies of equal amplitude. A quantum prover could recombine each split back into one branch via a Hadamard gate and cheat on $n \neq m$. A classical $\{0, 1\}$-unitary prover cannot take linear combinations — it can only permute basis states — so branches with different exponents $n k_A(w) + m k_B(w)$ cannot align in amplitude when $n \neq m$.)*

---

## 2. Explicit Verifier $V_{s, d}$

Fix any $\epsilon \in (0, 1)$. Choose positive integers
$$s := \lceil 1/\epsilon^2 \rceil \ge 1, \qquad t := 2s, \qquad d := \lceil \log_2(2/\epsilon) \rceil \ge 1, \qquad K := 4^d.$$
Set $W := \{A, B\}^t$ (so $|W| = 2^t = 4^s$) and $\mathcal{D} := \{0, 1, \dots, K - 1\}$ (so $|\mathcal{D}| = 4^d$ and $\sqrt{K} = 2^d$). For each $w = (w_1, \dots, w_t) \in W$, define
$$k_A(w) := |\{j \in \{1, \dots, t\} : w_j = A\}|, \qquad k_B(w) := t - k_A(w) = |\{j \in \{1, \dots, t\} : w_j = B\}|.$$
Write $B^t = (B, \dots, B)$ (the unique word with $k_A(w) = 0$) and $W' := W \setminus \{B^t\}$. Note that for every $m \in \mathbb{N}$, the **Sylvester–Hadamard matrix** $H_{4^m} := \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}^{\otimes 2m}$ is a $4^m \times 4^m$ real matrix with entries in $\{-1, +1\}$, first column identically $+1$, and satisfying $(2^{-m} H_{4^m})^T (2^{-m} H_{4^m}) = I_{4^m}$.

### States and Communication Alphabet
- $Q_{\mathrm{non}} := \{q_0\} \cup \{q_{w, 0} : w \in W\} \cup \{q_{w, 1} : w \in W'\}$, so $|Q_{\mathrm{non}}| = 2 \cdot 4^s$.
- $Q_{\mathrm{acc}} := \{q_{\mathrm{acc}, 0}, q_{\mathrm{acc}, 1}\}$.
- $Q_{\mathrm{rej}}$: any finite set of size $2 |Q_{\mathrm{non}}| = 4 \cdot 4^s$ (disjoint from $Q_{\mathrm{non}} \cup Q_{\mathrm{acc}}$).
- $\Gamma$ is the finite disjoint union:
  - $\{\#\}$ (blank symbol);
  - $\{(w, 0) : w \in W\}$ and $\{(w, 1) : w \in W\}$;
  - $\{(w, \mathrm{split}_a, u) : w \in W',\; u \in \mathcal{D}^{k_A(w)}\}$;
  - $\{(w, \mathrm{split}_b, v) : w \in W,\; v \in \mathcal{D}^{k_B(w)}\}$;
  - $\{(w, \mathrm{split}_{b1}, v) : w \in W',\; v \in \mathcal{D}^{k_B(w)}\}$.
  (Here $\mathcal{D}^0 = \{()\}$ is a singleton; $|\Gamma| = 3(K+1)^t - K^t + 2 \cdot 4^s < \infty$.)

### Transitions $V_\cent, V_a, V_b, V_\$$ (All Exact Rational Orthogonal Matrices)
We specify the action of each $V_\sigma$ ($\sigma \in \{\cent, a, b, \$\}$) on an active subset $A_\sigma \subseteq Q_{\mathrm{non}} \times \Gamma$ onto pairwise disjoint target sets $T_i \subseteq Q \times \Gamma$ of size $4^{m_i}$:

1. **$V_\cent$:** $A_\cent = \{(q_0, \#)\}$, with $m = s$, mapping
   $$|q_0, \#\rangle \;\longmapsto\; 2^{-s} \sum_{w \in W} |q_{w, 0}, (w, 0)\rangle.$$
2. **$V_a$:** $A_a = \{(q_{w, 0}, (w, 0)) : w \in W\}$, mapping:
   - for each $w \in W'$ ($m = d k_A(w) \ge 1$):
     $$|q_{w, 0}, (w, 0)\rangle \;\longmapsto\; 2^{-d k_A(w)} \sum_{u \in \mathcal{D}^{k_A(w)}} |q_{w, 0}, (w, \mathrm{split}_a, u)\rangle;$$
   - for $w = B^t$ ($m = 0$): $|q_{B^t, 0}, (B^t, 0)\rangle \longmapsto |q_{B^t, 0}, (B^t, 0)\rangle$.
3. **$V_b$:** $A_b = \{(q_{w, 0}, (w, 0)) : w \in W\} \cup \{(q_{w, 1}, (w, 1)) : w \in W'\}$, mapping:
   - for each $w \in W'$ ($m = d k_B(w)$):
     $$|q_{w, 0}, (w, 0)\rangle \;\longmapsto\; 2^{-d k_B(w)} \sum_{v \in \mathcal{D}^{k_B(w)}} |q_{w, 1}, (w, \mathrm{split}_b, v)\rangle,$$
     $$|q_{w, 1}, (w, 1)\rangle \;\longmapsto\; 2^{-d k_B(w)} \sum_{v \in \mathcal{D}^{k_B(w)}} |q_{w, 1}, (w, \mathrm{split}_{b1}, v)\rangle;$$
   - for $w = B^t$ ($m = d t$):
     $$|q_{B^t, 0}, (B^t, 0)\rangle \;\longmapsto\; 2^{-d t} \sum_{v \in \mathcal{D}^t} |q_{B^t, 0}, (B^t, \mathrm{split}_b, v)\rangle.$$
4. **$V_\$$:** Define the two disjoint ordered subsets of $Q_{\mathrm{non}} \times \Gamma$ of size $2^t = 4^s$:
   $$S_0 := \{(q_{w, 0}, (w, 0)) : w \in W\}, \qquad S_1 := \{(q_{w, 1}, (w, 1)) : w \in W'\} \cup \{(q_{B^t, 0}, (B^t, 1))\}.$$
   Fix an arbitrary ordering of each $S_\beta$ ($\beta \in \{0, 1\}$), and choose disjoint sets $R_0, R_1 \subseteq Q_{\mathrm{rej}} \times \Gamma$ each of size $4^s - 1$. Map $\mathrm{span}(S_\beta)$ onto $\mathrm{span}(\{(q_{\mathrm{acc}, \beta}, \#)\} \cup R_\beta)$ via the rational orthogonal matrix $2^{-s} H_{4^s}$ (whose first row is identically $2^{-s}$, so for any vector $\sum_{w \in W} c_w |e_w\rangle \in \mathrm{span}(S_\beta)$, the amplitude on $|q_{\mathrm{acc}, \beta}, \#\rangle$ is $2^{-s} \sum_{w \in W} c_w$, and all remaining amplitude lands in $Q_{\mathrm{rej}} \times \Gamma$).

**Exact rational orthogonal completion:**
- For $\sigma \in \{\cent, a, b\}$, the target sets $T_i \subseteq Q_{\mathrm{non}} \times \Gamma$ ($i \in A_\sigma$) are manifestly pairwise disjoint (distinct $w$'s yield distinct states $q_{w, \cdot}$, and for fixed $w \in W'$, the $\mathrm{split}_b$ and $\mathrm{split}_{b1}$ tags are distinct). Let $B_\sigma := \bigsqcup_{i \in A_\sigma} T_i$. Since $|B_\sigma| - |A_\sigma| \le |Q_{\mathrm{non}}||\Gamma| - |A_\sigma|$ and $|(Q_{\mathrm{non}} \times \Gamma) \setminus A_\sigma| = |Q_{\mathrm{non}}||\Gamma| - |A_\sigma|$, their sum is at most $2|Q_{\mathrm{non}}||\Gamma| = |Q_{\mathrm{rej}} \times \Gamma|$. Thus we can choose pairwise disjoint subsets $U_i \subseteq Q_{\mathrm{rej}} \times \Gamma$ of size $|T_i| - 1$ for each $i \in A_\sigma$ and distinct unused elements $r_j \in Q_{\mathrm{rej}} \times \Gamma$ for each $j \in (Q_{\mathrm{non}} \times \Gamma) \setminus A_\sigma$. Define $V_\sigma$ on $\mathrm{span}(\{i\} \cup U_i)$ onto $\mathrm{span}(T_i)$ via $2^{-m_i} H_{4^{m_i}}$ (first column maps $|i\rangle$ to $2^{-m_i}\sum_{y \in T_i} |y\rangle$), set $V_\sigma |j\rangle := |r_j\rangle$ for all $j \in (Q_{\mathrm{non}} \times \Gamma) \setminus A_\sigma$, and map the remaining unmapped basis states of $Q \times \Gamma$ bijectively onto the remaining unhit basis states of $Q \times \Gamma$ (both sets have identical finite cardinality).
- For $\sigma = \$$, map the remaining $|Q_{\mathrm{non}}||\Gamma| - 2 \cdot 4^s$ basis states in $(Q_{\mathrm{non}} \times \Gamma) \setminus (S_0 \cup S_1)$ bijectively to distinct elements of $(Q_{\mathrm{rej}} \times \Gamma) \setminus (R_0 \cup R_1)$ (possible since $|Q_{\mathrm{rej}} \times \Gamma| = 2|Q_{\mathrm{non}}||\Gamma| > |Q_{\mathrm{non}}||\Gamma| - 2$), and map all remaining basis states of $Q \times \Gamma$ bijectively onto the remaining target basis states.

Thus every $V_\sigma$ is a finite-dimensional real orthogonal (hence unitary) matrix with exact rational entries. Moreover, $V_\$$ maps **every** basis state of $Q_{\mathrm{non}} \times \Gamma$ into $(Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}) \times \Gamma$, so **$V_{s, d}$ always halts with probability $1$** on every input and against every prover (classical or quantum).

---

## 3. Completeness: $p_{\mathrm{acc}}(a^n b^n, P, V_{s, d}) = 1$ for Every $n \in \mathbb{N}$

Define the honest classical prover $P$ with finite private tape alphabet $\Delta := \mathcal{D} \cup \{\#\}$ ($|\Delta| = K + 1$).

- **Case $n = 0$ ($x = \varepsilon$):** Set $U_{P, 1}^\varepsilon := I$. After reading $\cent$, $|\Phi_1\rangle = 2^{-s} \sum_{w \in W} |q_{w, 0}, (w, 0), \#^\infty\rangle$, which lies entirely in $\mathrm{span}(S_0) \otimes |\#^\infty\rangle$ and equals the exact preimage of $|q_{\mathrm{acc}, 0}, \#, \#^\infty\rangle$ under $V_\$ \otimes I_1$. Hence $p_{\mathrm{acc}}(\varepsilon, P, V_{s, d}) = 1$.

- **Case $n \ge 1$ ($x = a^n b^n$):** Partition the first $nt$ cells of $P$'s private tape into $n$ blocks of $t$ cells each, denoting cell $(i - 1)t + j$ by $(i, j)$ for $i \in \{1, \dots, n\}$ and $j \in \{1, \dots, t\}$. Define finite-support $\{0, 1\}$-unitary **involutions** $U_{P, 1}^x, \dots, U_{P, 2n+1}^x$ (each acting nontrivially on at most $\Gamma \times \Delta^t$, of dimension $|\Gamma|(K+1)^t < \infty$) as follows:
  1. $U_{P, 1}^x := I$ (after $\cent$).
  2. For each $i \in \{1, \dots, n\}$, $U_{P, i+1}^x$ (after the $i$-th symbol $a$) acts only on $\Gamma$ and block $i$: for each $w \in W'$, let $j_1 < \dots < j_{k_A(w)}$ be the positions with $w_j = A$, and for every tuple $u = (u_1, \dots, u_{k_A(w)}) \in \mathcal{D}^{k_A(w)}$ and every block content $c = (c_1, \dots, c_t) \in \Delta^t$ with $c_{j_r} = \#$ for all $r$, swap
     $$\big((w, \mathrm{split}_a, u),\; c\big) \;\longleftrightarrow\; \big((w, 0),\; c[c_{j_r} \leftarrow u_r]\big)$$
     (leaving all coordinates $c_j$ with $w_j = B$ unchanged, and fixing all other basis states of $\Gamma \times \Delta^t$). Since the tags $(w, \mathrm{split}_a, u)$ and $(w, 0)$ are disjoint from each other and across distinct $w \in W'$, this is a well-defined involution (permutation matrix with entries in $\{0, 1\}$).
  3. For $i = 1$ (step $n + 2$, after the first symbol $b$), let $\tau_1(w) := \mathrm{split}_b$ for all $w \in W$. For each $i \in \{2, \dots, n\}$ (step $n + 1 + i$, after the $i$-th symbol $b$), let $\tau_i(w) := \mathrm{split}_{b1}$ for $w \in W'$ and $\tau_i(B^t) := \mathrm{split}_b$. Define $U_{P, n+1+i}^x$ acting only on $\Gamma$ and block $i$: for each $w \in W$, let $\ell_1 < \dots < \ell_{k_B(w)}$ be the positions with $w_j = B$, set $\lambda_i(w) := 0$ if $w = B^t$ and $i < n$, and $\lambda_i(w) := 1$ otherwise. For every $v = (v_1, \dots, v_{k_B(w)}) \in \mathcal{D}^{k_B(w)}$ and every $c \in \Delta^t$ with $c_{\ell_r} = \#$ for all $r$, swap
     $$\big((w, \tau_i(w), v),\; c\big) \;\longleftrightarrow\; \big((w, \lambda_i(w)),\; c[c_{\ell_r} \leftarrow v_r]\big)$$
     (fixing all other basis states of $\Gamma \times \Delta^t$; for $w = A^t$, $k_B(A^t) = 0$ and this simply swaps $((A^t, \tau_i(A^t), ()), c) \leftrightarrow ((A^t, 1), c)$). Again all swapped pairs are pairwise disjoint, so each $U_{P, n+1+i}^x$ is a $\{0, 1\}$-unitary involution.

  **Trace of the exact state:** For each $w \in W$ and $p, q \in \{0, \dots, n\}$, let $\mathcal{Z}_{w}(p, q) \subseteq \Delta^{nt}$ be the set of strings $z = (z_{i,j})$ such that:
  - if $w_j = A$, then $z_{i, j} \in \mathcal{D}$ for $i \le p$ and $z_{i, j} = \#$ for $i > p$;
  - if $w_j = B$, then $z_{i, j} \in \mathcal{D}$ for $i \le q$ and $z_{i, j} = \#$ for $i > q$.
  Note $|\mathcal{Z}_w(p, q)| = K^{p k_A(w) + q k_B(w)}$, and $\mathcal{Z}_w(n, n) = \mathcal{D}^{nt}$ for every $w \in W$ (independent of $w$!).
  By straightforward induction:
  - After reading $\cent a^p$ and applying $U_{P, p+1}^x$ ($0 \le p \le n$), no halting probability has occurred and
    $$|\Phi_{2p+2}\rangle = 2^{-s} \sum_{w \in W} K^{-p k_A(w)/2} \sum_{z \in \mathcal{Z}_w(p, 0)} |q_{w, 0}, (w, 0), z \#^\infty\rangle.$$
  - After reading $\cent a^n b^q$ and applying $U_{P, n+1+q}^x$ ($1 \le q \le n$), no halting probability has occurred and
    $$|\Phi_{2n+2q+2}\rangle = 2^{-s} \sum_{w \in W} K^{-(n k_A(w) + q k_B(w))/2} \sum_{z \in \mathcal{Z}_w(n, q)} |q'(w, q), (w, \lambda_q(w)), z \#^\infty\rangle,$$
    where $q'(w, q) := q_{w, 1}$ for $w \in W'$ and $q'(B^t, q) := q_{B^t, 0}$ (noting that for $w = B^t$, $\lambda_q(B^t) = 0$ for $q < n$, which matches the active input $(q_{B^t, 0}, (B^t, 0))$ of $V_b$ at the next step!).
  - At $q = n$, $\lambda_n(w) = 1$ for ALL $w \in W$, $n k_A(w) + n k_B(w) = tn$, and $\mathcal{Z}_w(n, n) = \mathcal{D}^{nt}$, so
    $$|\Phi_{4n+2}\rangle = K^{-tn/2} \sum_{z \in \mathcal{D}^{nt}} \left( 2^{-s} \sum_{w \in W'} |q_{w, 1}, (w, 1)\rangle + 2^{-s} |q_{B^t, 0}, (B^t, 1)\rangle \right) \otimes |z \#^\infty\rangle.$$
  Applying $V_\$ \otimes I_1$ maps each parenthesized vector exactly to $|q_{\mathrm{acc}, 1}, \#\rangle$, giving
  $$p_{\mathrm{acc}}(a^n b^n, P, V_{s, d}) = \sum_{z \in \mathcal{D}^{nt}} K^{-tn} = K^{tn} \cdot K^{-tn} = 1.$$

---

## 4. Soundness: $p_{\mathrm{rej}}(x, P^*, V_{s, d}) > 1 - \epsilon$ for Every $x \notin L_{\mathrm{eq}}$ and Every Classical Prover $P^*$

Fix any input $x = x_1 \cdots x_\ell \in \{a, b\}^* \setminus L_{\mathrm{eq}}$ and any classical prover $P^*$ (with arbitrary finite private alphabet $\Delta^* \ni \#$ and arbitrary sequence of $\{0, 1\}$-unitary operators $\{U_{P^*, i}^x\}_{i \ge 1}$ on $\mathcal{M} \otimes \mathcal{P}^*$, each acting as a bijection $\pi_i$ on the computational basis $\Gamma \times (\Delta^*)^\infty_{\mathrm{fin}}$).

### Key Structural Invariant
For any prefix $x_1 \cdots x_r$ ($0 \le r \le \ell$), write $p := \#_a(x_1 \cdots x_r)$ and $q := \#_b(x_1 \cdots x_r)$, and set
$$q^*(w, q) := \begin{cases} q_{w, 1} & \text{if } q \ge 1 \text{ and } w \in W', \\ q_{w, 0} & \text{if } q = 0 \text{ or } w = B^t. \end{cases}$$
We claim by induction on $r \in \{0, \dots, \ell\}$ that the surviving state $|\Phi_{2r+1}\rangle$ (after reading $\cent x_1 \cdots x_r$ and projecting onto $E_{\mathrm{non}}$) has the form
$$|\Phi_{2r+1}\rangle = \sum_{w \in W} \sum_{(\gamma, y) \in S_w^{(r)}} \alpha^{(r)}_{w, \gamma, y} \, |q^*(w, q), \gamma, y\rangle,$$
where for every $w \in W$:
1. $S_w^{(r)} \subseteq \Gamma \times (\Delta^*)^\infty_{\mathrm{fin}}$ is a finite set satisfying $|S_w^{(r)}| \le K^{p k_A(w) + q k_B(w)}$;
2. $|\alpha^{(r)}_{w, \gamma, y}| = 2^{-s} K^{-(p k_A(w) + q k_B(w))/2}$ for every $(\gamma, y) \in S_w^{(r)}$ (hence $\sum_{(\gamma, y) \in S_w^{(r)}} |\alpha^{(r)}_{w, \gamma, y}|^2 \le 2^{-t}$);
3. if $x_1 \cdots x_r \notin a^* b^*$, then $S_w^{(r)} = \emptyset$ for every $w \in W'$.

**Proof of invariant.**
- *Base ($r = 0$, $p = q = 0$):* $|\Phi_1\rangle = 2^{-s} \sum_{w \in W} |q_{w, 0}, (w, 0), \#^\infty\rangle$, so $S_w^{(0)} = \{((w, 0), \#^\infty)\}$ has size $1 = K^0$ and amplitude $2^{-s} = 2^{-s} K^0$.
- *Step ($r \to r + 1$):* First, applying $I_2 \otimes U_{P^*, r+1}^x$ replaces each $(\gamma, y) \in S_w^{(r)}$ by $\pi_{r+1}(\gamma, y)$; because $\pi_{r+1}$ is a bijection, the sets $\widetilde{S}_w^{(r)} := \pi_{r+1}(S_w^{(r)})$ keep the exact same cardinalities and amplitude magnitudes (and $\widetilde{S}_w^{(r)} = \emptyset$ whenever $S_w^{(r)} = \emptyset$). Next, apply $(E_{\mathrm{non}} V_{x_{r+1}} \otimes I_1)$:
  - Notice that $E_{\mathrm{non}} V_\sigma$ preserves the orthogonality of distinct $w$'s (mapping $q^*(w, q)$ either to $q^*(w, q')$ or to $0$) and leaves $y$ unchanged!
  - *If $x_{r+1} = a$ ($p' = p+1, q' = q$):*
    - For $w \in W'$: if $q \ge 1$ (so $q^*(w, q) = q_{w, 1}$), then $E_{\mathrm{non}} V_a |q_{w, 1}, \gamma\rangle = 0$ for **all** $\gamma \in \Gamma$, giving $S_w^{(r+1)} = \emptyset$ (note $x_1 \cdots x_{r+1}$ contains $b$ followed by $a$, so $x_1 \cdots x_{r+1} \notin a^* b^*$, establishing (3)!). If $q = 0$, only pairs $((w, 0), y) \in \widetilde{S}_w^{(r)}$ survive; each maps to $K^{k_A(w)}$ distinct pairs $((w, \mathrm{split}_a, u), y)$ ($u \in \mathcal{D}^{k_A(w)}$) with amplitude multiplied by $K^{-k_A(w)/2}$. Since distinct $y$'s stay distinct, $|S_w^{(r+1)}| \le K^{k_A(w)} |\widetilde{S}_w^{(r)}| \le K^{p' k_A(w)}$ and every amplitude has magnitude $2^{-s} K^{-p' k_A(w)/2}$.
    - For $w = B^t$: only pairs $((B^t, 0), y) \in \widetilde{S}_{B^t}^{(r)}$ survive unchanged, keeping $|S_{B^t}^{(r+1)}| \le K^{q t} = K^{p' \cdot 0 + q' t}$ and magnitude $2^{-s} K^{-q' t / 2}$.
  - *If $x_{r+1} = b$ ($p' = p, q' = q+1$):*
    - For $w \in W'$: if $S_w^{(r)} = \emptyset$ (in particular if $x_1 \cdots x_r \notin a^* b^*$), then $S_w^{(r+1)} = \emptyset$. Otherwise, $E_{\mathrm{non}} V_b$ keeps only pairs $((w, 0), y) \in \widetilde{S}_w^{(r)}$ (when $q = 0$) or $((w, 1), y) \in \widetilde{S}_w^{(r)}$ (when $q \ge 1$), mapping each to $K^{k_B(w)}$ distinct pairs $((w, \tau, v), y)$ ($v \in \mathcal{D}^{k_B(w)}$) with verifier state $q_{w, 1} = q^*(w, q')$ and amplitude multiplied by $K^{-k_B(w)/2}$. Thus $|S_w^{(r+1)}| \le K^{k_B(w)} |\widetilde{S}_w^{(r)}| \le K^{p' k_A(w) + q' k_B(w)}$ and every amplitude has magnitude $2^{-s} K^{-(p' k_A(w) + q' k_B(w))/2}$.
    - For $w = B^t$: only pairs $((B^t, 0), y) \in \widetilde{S}_{B^t}^{(r)}$ survive, each splitting into $K^t$ distinct pairs $((B^t, \mathrm{split}_b, v), y)$ with state $q_{B^t, 0} = q^*(B^t, q')$ and amplitude multiplied by $K^{-t/2}$, giving $|S_{B^t}^{(r+1)}| \le K^{q' t}$ and magnitude $2^{-s} K^{-q' t/2}$.

This completes the induction.

### Final Acceptance Probability Bound
At $r = \ell$, apply the final classical prover bijection $\pi_{\ell+1}$ to get $\widetilde{S}_w := \pi_{\ell+1}(S_w^{(\ell)})$, preserving cardinalities and amplitude magnitudes. Set $e(w) := p k_A(w) + q k_B(w)$ (where $p = \#_a(x)$ and $q = \#_b(x)$).

For each $\beta \in \{0, 1\}$, $w \in W$, and $y \in (\Delta^*)^\infty_{\mathrm{fin}}$, let $c_{w, y}^{(\beta)}$ be the coefficient of the basis vector of $S_\beta$ indexed by $w$ (tensored with $|y\rangle$) in $|\Phi_{2\ell+2}\rangle$:
- $c_{w, y}^{(0)}$ is the coefficient of $|q_{w, 0}, (w, 0), y\rangle$ (so $c_{w, y}^{(0)} = 0$ if $q \ge 1$ and $w \in W'$, or if $((w, 0), y) \notin \widetilde{S}_w$);
- $c_{w, y}^{(1)}$ is the coefficient of $|q_{w, 1}, (w, 1), y\rangle$ for $w \in W'$ (so $c_{w, y}^{(1)} = 0$ if $q = 0$, or if $((w, 1), y) \notin \widetilde{S}_w$), and of $|q_{B^t, 0}, (B^t, 1), y\rangle$ for $w = B^t$ (nonzero iff $((B^t, 1), y) \in \widetilde{S}_{B^t}$).

Because $((w, 0), y)$ and $((w, 1), y)$ are distinct pairs in $\Gamma \times (\Delta^*)^\infty_{\mathrm{fin}}$, setting $N_w^{(\beta)} := |\{y : c_{w, y}^{(\beta)} \neq 0\}|$, we have for every $w \in W$:
$$N_w^{(0)} + N_w^{(1)} \le |\widetilde{S}_w| \le K^{e(w)}, \qquad \sum_{\beta \in \{0, 1\}} \sum_y |c_{w, y}^{(\beta)}|^2 \le 2^{-t},$$
and every nonzero $|c_{w, y}^{(\beta)}|$ equals $2^{-s} K^{-e(w)/2}$.

Since $V_\$$ maps $S_\beta$ via $2^{-s} H_{4^s}$ (whose accepting row is identically $2^{-s}$) and maps all other states of $Q_{\mathrm{non}} \times \Gamma$ to $Q_{\mathrm{rej}} \times \Gamma$, the total acceptance probability (recalling $2^{-t} = 4^{-s}$) is
$$p_{\mathrm{acc}}(x, P^*, V_{s, d}) = \sum_{\beta \in \{0, 1\}} \sum_y \left| 2^{-s} \sum_{w \in W} c_{w, y}^{(\beta)} \right|^2 \le 2^{-t} \sum_{w, w' \in W} \underbrace{\sum_{\beta \in \{0, 1\}} \sum_y |c_{w, y}^{(\beta)}| \, |c_{w', y}^{(\beta)}|}_{=: \, I(w, w')}.$$

- **Case 1: $x \notin a^* b^*$.** By invariant (3), $c_{w, y}^{(\beta)} = 0$ for all $w \in W'$. Only $(w, w') = (B^t, B^t)$ survives, so
  $$p_{\mathrm{acc}}(x, P^*, V_{s, d}) \le 2^{-t} I(B^t, B^t) \le 4^{-t} \le \frac{\binom{2t}{t}}{4^t}.$$

- **Case 2: $x = a^n b^m$ with $n \neq m$** (so $p = n$, $q = m$, and $|n - m| \ge 1$).
  - *Subcase 2a ($k_A(w) = k_A(w')$):* By Cauchy–Schwarz,
    $$I(w, w') \le \left(\sum_{\beta, y} |c_{w, y}^{(\beta)}|^2\right)^{1/2} \left(\sum_{\beta, y} |c_{w', y}^{(\beta)}|^2\right)^{1/2} \le 2^{-t}.$$
    The number of pairs $(w, w') \in W \times W$ with $k_A(w) = k_A(w')$ is $\sum_{k=0}^t \binom{t}{k}^2 = \binom{2t}{t}$ (Vandermonde's identity).
  - *Subcase 2b ($k_A(w) \neq k_A(w')$):* Since $k_B(w) = t - k_A(w)$, we have $e(w) - e(w') = (n - m)(k_A(w) - k_A(w'))$, hence $|e(w) - e(w')| \ge |n - m| \ge 1$. Moreover,
    $$\sum_{\beta \in \{0, 1\}} |\{y : c_{w, y}^{(\beta)} c_{w', y}^{(\beta)} \neq 0\}| \le \sum_{\beta \in \{0, 1\}} \min(N_w^{(\beta)}, N_{w'}^{(\beta)}) \le \min\!\big(N_w^{(0)} + N_w^{(1)},\; N_{w'}^{(0)} + N_{w'}^{(1)}\big) \le K^{\min(e(w), e(w'))}.$$
    Because every nonzero summand equals $2^{-t} K^{-(e(w) + e(w'))/2}$, we obtain
    $$I(w, w') \le K^{\min(e(w), e(w'))} \cdot 2^{-t} K^{-(e(w) + e(w'))/2} = 2^{-t} K^{-|e(w) - e(w')|/2} \le 2^{-t} K^{-1/2} = 2^{-t - d}.$$
    There are at most $|W|^2 = 4^t$ such pairs.

  Summing both subcases gives
  $$p_{\mathrm{acc}}(x, P^*, V_{s, d}) \le 2^{-t} \left( \binom{2t}{t} 2^{-t} + 4^t \cdot 2^{-t - d} \right) = \frac{\binom{2t}{t}}{4^t} + 2^{-d}.$$

Finally, we verify the elementary inequality $\frac{\binom{2t}{t}}{4^t} \le \frac{1}{\sqrt{2t + 1}}$ for all integers $t \ge 1$ by induction: at $t = 1$, $\frac{2}{4} = \frac{1}{2} \le \frac{1}{\sqrt{3}}$; for $t \to t + 1$,
$$\frac{\binom{2t+2}{t+1} / 4^{t+1}}{\binom{2t}{t} / 4^t} = \frac{2t + 1}{2t + 2} = \sqrt{\frac{(2t + 1)^2}{(2t + 2)^2}} < \sqrt{\frac{(2t + 1)^2}{(2t + 1)(2t + 3)}} = \sqrt{\frac{2t + 1}{2t + 3}}.$$
By our choice $t = 2s = 2\lceil 1/\epsilon^2 \rceil$ (so $2t + 1 > 4/\epsilon^2$) and $d = \lceil \log_2(2/\epsilon) \rceil$ (so $2^{-d} \le \epsilon/2$), in both Cases 1 and 2 we conclude
$$p_{\mathrm{acc}}(x, P^*, V_{s, d}) \le \frac{1}{\sqrt{2t + 1}} + 2^{-d} < \frac{\epsilon}{2} + \frac{\epsilon}{2} = \epsilon.$$
Since $V_{s, d}$ always halts with probability $1$, we obtain $p_{\mathrm{rej}}(x, P^*, V_{s, d}) = 1 - p_{\mathrm{acc}}(x, P^*, V_{s, d}) > 1 - \epsilon$.

---

## 5. Conclusion

By Sections 3 and 4, $L_{\mathrm{eq}} \in \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ for every constant $\epsilon \in (0, 1)$. On the other hand, $L_{\mathrm{eq}} \notin \mathrm{REG}$: for any distinct $n_1, n_2 \in \mathbb{N}$, the strings $a^{n_1}$ and $a^{n_2}$ are distinguished by the suffix $b^{n_1}$ ($a^{n_1} b^{n_1} \in L_{\mathrm{eq}}$ while $a^{n_2} b^{n_1} \notin L_{\mathrm{eq}}$), so $L_{\mathrm{eq}}$ has infinite Myhill–Nerode index. Since $\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$ (Nishimura–Yamakami *JCSS* 2009, Theorem 4.1, cited at `arXiv:1401.2929v2` L822; see also `targets/nishimura-0410040-qip-1qfa-hierarchy/PROOF.md` §3 for a self-contained proof) and $\mathrm{QIP}(1\mathrm{qfa}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ (`arXiv:1401.2929v2` Proposition `\ref{public-cprover}`, L815–823), we conclude:
$$\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG} \;\subsetneq\; \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover}) \qquad \forall\, \epsilon \in (0, 1). \qquad \square$$

*(Remark: A completely analogous construction with $W = \{A, B, C\}^{2s}$ places the non-context-free language $\{a^n b^n c^n : n \in \mathbb{N}\}$ in $\mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ as well, and a quantum prover can break soundness of $V_{s, d}$ on every $a^n b^m$ by applying the inverse Sylvester–Hadamard unitary $2^{-r} H_{4^r}$ to undo each branch split of size $4^r$.)*
