# Unconditional Lower Bounds and Constant-Rank Collapse for Depth-2 $\mathsf{QACC}[q]$

**Target:** [`targets/ghp-0002057-depth2-qacc`](TARGET.md) — Green–Homer–Pollett, *"On the Complexity of Quantum ACC"*, `arXiv:quant-ph/0002057v3` (*CCC 2000*), §*Discussion and Open Problems* (`main.tex` L2187–2190), repeated verbatim in Green–Homer–Moore–Pollett `arXiv:quant-ph/0106017v1` (*QIC* **2**(1):35–65, 2002, L2709–2713):

> *"How hard are the fixed levels of QACC? While lower bounds for QACC itself seem impossible at present, it might be fruitful to study the limitations of small depth QACC circuits (depth 2, for example)."*

## 1. Exact Model and Scope

Following `quant-ph/0002057v3` §2 (`main.tex` L610–864), a **depth-2 $\mathsf{QACC}[q]$ circuit** $C$ (for a fixed integer $q \ge 2$) on $n$ input qubits and an **arbitrary** number $a \ge 0$ of ancilla qubits (total $N = n + a$; no polynomial restriction is needed for our lower bounds) acts on initial basis state $|x, 0^a\rangle$ ($x \in \{0,1\}^n$) as
$$C = U_3 \, L_2 \, U_2 \, L_1 \, U_1,$$
where:
- $U_1, U_2, U_3 \in U(2)^{\otimes N}$ are arbitrary tensor products of single-qubit unitaries (our bounds hold even without restricting to a finite gate set, and even for any initial product state $|\alpha_1, \dots, \alpha_a\rangle$ on the ancillas);
- Each multi-qubit layer $L_1, L_2$ is a tensor product (up to an arbitrary wire permutation $\Pi$, which we absorb into qubit relabeling) of pairwise-disjoint gates from:
  1. **Generalized Toffoli:** $\mathrm{AND}_m(U)$ for any $m \ge 0$ and any $U \in U(2)$ (mapping $|c, t\rangle \mapsto |c, U t\rangle$ if $c = 1^m$, else identity; includes $\mathrm{CNOT} = \mathrm{AND}_1(X)$ and arbitrary controlled-not layers);
  2. **Modular gate:** $\mathrm{MOD}_{q', r}$ for any integer $2 \le q' \le q$ and $r \in \{0, \dots, q' - 1\}$ (mapping $|c, t\rangle \mapsto |c, t \oplus [\sum_j c_j \equiv r \pmod{q'}]\rangle$);
  3. **Quantum fan-out:** $\mathrm{FANOUT}_m$ (mapping $|c, t_1, \dots, t_m\rangle \mapsto |c, t_1 \oplus c, \dots, t_m \oplus c\rangle$, which is conjugate to $\mathrm{MOD}_{2,1}$ by $H^{\otimes (m+1)}$).

*(Remark on measurement convention.)* In `quant-ph/0002057v3` Definition (L832–849), `EQACC`, `NQACC`, and `BQACC` are written with a family $\{|\vec{z}_n\rangle\}$ and $|\langle \vec{z}_n | F_n | x, 0^{p(n)} \rangle|^2$; by unitarity ($\langle x, 0^a | x', 0^a \rangle = 0$ and Bessel's inequality $\sum_{x \in \{0,1\}^n} |\langle \vec{z}_n | F_n | x, 0^a \rangle|^2 \le 1$), literal full-register projection onto $|\vec{z}_n\rangle$ allows at most one accepted string **per input length $n$** ($|L \cap \{0,1\}^n| \le 1$) in `EQACC` and `BQACC` (for acceptance $> 3/4$). Fenner–Green–Homer–Zhang (`quant-ph/0312209` L477–486) resolved this degeneracy by allowing an arbitrary subset $S_{\mathrm{out}} \subseteq \{1, \dots, N\}$ of output qubits (accepting iff all qubits in $S_{\mathrm{out}}$ measure $0$). Standard constant-depth quantum circuit complexity (`QAC^0` / `QACC`, e.g., Moore 1999, Rosenthal 2021, Joshi–Tal–Vasconcelos–Wright `2512.14643`) takes $|S_{\mathrm{out}}| = 1$: accept upon measuring a designated single output qubit $o \in \{1, \dots, N\}$ (input or ancilla) in the computational basis $|1\rangle$, yielding acceptance probability $M_C(x) = \Pr[C(x) = 1] = \langle x, 0^a | C^\dagger (|1\rangle\langle 1|_o \otimes I) C | x, 0^a \rangle$ (which also subsumes clean computation $F_n |x, 0^a\rangle = |x, 0^{a-1}, f(x)\rangle$ and arbitrary single-qubit measurement bases). Corollary 1 generalizes this to any constant $|S_{\mathrm{out}}| = k = O(1)$, while $|S_{\mathrm{out}}| = \omega(1)$ and literal full-register `NQACC_2` ($|\langle \vec{z}_n | F_n | x, 0^a \rangle|^2 > 0$) remain outside our theorem's scope. We denote the resulting depth-2 language classes by $\mathsf{EQACC}_2[q]$ ($M_C(x) \in \{0,1\}$, accept iff $1$), $\mathsf{NQACC}_2[q]$ (accept iff $M_C(x) > 0$), and $\mathsf{BQACC}_2[q](\gamma)$ (for bias $0 < \gamma \le 1/2$: accept if $M_C(x) \ge \frac{1}{2} + \gamma$, reject if $M_C(x) \le \frac{1}{2} - \gamma$; standard `BQACC` is $\gamma = 1/4$). Since $\mathsf{QACC} = \bigcup_{q \ge 2} \mathsf{QACC}[q]$, any language in $\mathsf{EQACC}_2$, $\mathsf{NQACC}_2$, or $\mathsf{BQACC}_2$ uses a constant bound $q$ on its gate moduli (and notice our theorem holds for **all** $q \ge 2$ simultaneously).

## 2. Main Theorem: Universal Constant-Rank Collapse

Define
$$R(q) := \max(4, q + 1), \qquad S(q) := \max(4, q^2), \qquad r(q) := R(q) \cdot S(q).$$
Thus $r(2) = 16$, $r(3) = 36$, and $r(q) = (q + 1) q^2$ for all $q \ge 3$.

> **Theorem 1 (Depth-2 $\mathsf{QACC}[q]$ Constant-Rank Collapse).** Let $q \ge 2$, $n \ge 4$, and let $C = U_3 L_2 U_2 L_1 U_1$ be any depth-2 $\mathsf{QACC}[q]$ circuit on $n$ input qubits and any number $a \ge 0$ of ancilla qubits (with arbitrary $U_1, U_2, U_3 \in U(2)^{\otimes(n+a)}$ and single-qubit measurement). Then there exists a bipartition $A \sqcup B = \{1, \dots, n\}$ satisfying
> $$\lceil n/4 \rceil \;\le\; |A|,\, |B| \;\le\; \lfloor 3n/4 \rfloor$$
> such that the $2^{|A|} \times 2^{|B|}$ real acceptance-probability matrix $M_C(x_A, x_B) := \Pr[C(x_A, x_B) = 1]$ satisfies
> $$\operatorname{rank}_{\mathbb{R}}(M_C) \;\le\; r(q) = \max(4, q + 1) \cdot \max(4, q^2).$$

### Lemma 1 (Heisenberg Expansion of the Output Gate)

Let $G$ be any gate from $\{\mathrm{AND}_m(U), \mathrm{MOD}_{q', r}, \mathrm{FANOUT}_m\}$ ($2 \le q' \le q$) acting on a qubit set $W$, and let $E_o$ be any single-qubit operator on qubit $o \in \{1, \dots, N\}$. Then $G^\dagger (E_o \otimes I) G$ is a $\mathbb{C}$-linear combination of at most $R(q) = \max(4, q + 1)$ pure tensor products $\bigotimes_{j \in W \cup \{o\}} O_j$.

*Proof.* If $o \notin W$, then $G^\dagger E_o G = E_o$ ($1$ term). Otherwise $o \in W$; let $t \in W$ be the target (or control $c$ for $\mathrm{FANOUT}_m$) and $W' = W \setminus \{t\}$. Write $E_o = E_o^{\mathrm{diag}} + E_o^{\mathrm{off}}$ with $E_o^{\mathrm{diag}} = \alpha_0 |0\rangle\langle 0|_o + \alpha_1 |1\rangle\langle 1|_o$ and $E_o^{\mathrm{off}} = \alpha_+ |0\rangle\langle 1|_o + \alpha_- |1\rangle\langle 0|_o$.

1. **$G = \mathrm{AND}_m(U)$:** Write $P = \bigotimes_{j \in W'} |1\rangle\langle 1|_j$, so $G = I + P \otimes (U_t - I_t)$.
   - If $o = t$: since $P$ commutes with $E_o$ and $U_o$, and $P^2 = P$,
     $$G^\dagger E_o G = (I - P) E_o + P(U_o^\dagger E_o U_o) = E_o + P \otimes (U_o^\dagger E_o U_o - E_o) \quad (2\text{ terms}).$$
   - If $o \in W'$: let $P' = \bigotimes_{j \in W' \setminus \{o\}} |1\rangle\langle 1|_j$, so $P = |1\rangle\langle 1|_o \otimes P'$. Then $E_o^{\mathrm{diag}}$ commutes with $P$ and $U_t$ (so $G^\dagger E_o^{\mathrm{diag}} G = E_o^{\mathrm{diag}}$), while $P |0\rangle\langle 1|_o = 0$, $|1\rangle\langle 0|_o P = 0$, $|0\rangle\langle 1|_o P = |0\rangle\langle 1|_o \otimes P'$, and $P |1\rangle\langle 0|_o = |1\rangle\langle 0|_o \otimes P'$, giving
     $$G^\dagger |0\rangle\langle 1|_o G = |0\rangle\langle 1|_o + |0\rangle\langle 1|_o P'(U_t - I_t), \qquad G^\dagger |1\rangle\langle 0|_o G = |1\rangle\langle 0|_o + |1\rangle\langle 0|_o P'(U_t^\dagger - I_t).$$
     Summing gives at most $1 + 1 + 2 = 4$ pure tensor products (for $E_o^{\mathrm{diag}}$, $E_o^{\mathrm{off}}$, $|0\rangle\langle 1|_o P'(U_t - I_t)$, and $|1\rangle\langle 0|_o P'(U_t^\dagger - I_t)$).

2. **$G = \mathrm{MOD}_{q', r}$ ($2 \le q' \le q$):** Set $\omega = e^{2\pi i / q'}$ and $Z_{q'} = \mathrm{diag}(1, \omega)$. By discrete Fourier inversion, the projector onto $\{\sum_{j \in W'} y_j \equiv r \pmod{q'}\}$ is
   $$\Pi_{q', r}(W') = \frac{1}{q'} \sum_{k=0}^{q'-1} \omega^{-kr} \bigotimes_{j \in W'} Z_{q'}^k,$$
   and $G = I + \Pi_{q', r}(W') \otimes (X_t - I_t)$.
   - If $o = t$: since $\Pi_{q', r}(W')$ is a projector commuting with $E_o$ and $X_o$,
     $$G^\dagger E_o G = E_o + \Pi_{q', r}(W') \otimes (X_o E_o X_o - E_o) = \bigl(E_o + \tfrac{1}{q'}(X_o E_o X_o - E_o)\bigr) + \sum_{k=1}^{q'-1} \frac{\omega^{-kr}}{q'} \Bigl(\bigotimes_{j \in W'} Z_{q'}^k\Bigr) \otimes (X_o E_o X_o - E_o),$$
     which has at most $q' \le q$ pure tensor products.
   - If $o \in W'$: set $W'' = W' \setminus \{o\}$. Clearly $G^\dagger E_o^{\mathrm{diag}} G = E_o^{\mathrm{diag}}$. For $|0\rangle\langle 1|_o$, we have $\Pi_{q', r}(W') |0\rangle\langle 1|_o = |0\rangle\langle 1|_o \Pi_{q', r}(W'')$ and $|0\rangle\langle 1|_o \Pi_{q', r}(W') = |0\rangle\langle 1|_o \Pi_{q', r-1}(W'')$ (indices mod $q'$). Because $q' \ge 2$, the projectors $\Pi_{q', r}(W'')$ and $\Pi_{q', r-1}(W'')$ are orthogonal, so
     $$G^\dagger |0\rangle\langle 1|_o G = |0\rangle\langle 1|_o \otimes \Bigl(I + \bigl(\Pi_{q', r}(W'') + \Pi_{q', r-1}(W'')\bigr) \otimes (X_t - I_t)\Bigr).$$
     By taking adjoints, $G^\dagger |1\rangle\langle 0|_o G$ has the exact same factor on $W'' \cup \{t\}$ (since $\Pi_{q', r} + \Pi_{q', r-1}$ and $X_t - I_t$ are Hermitian). Factoring out $E_o^{\mathrm{off}}$ and merging the $k = 0$ term into $E_o^{\mathrm{off}} \otimes (I_t + \frac{2}{q'}(X_t - I_t))$ gives
     $$G^\dagger E_o G = E_o^{\mathrm{diag}} + E_o^{\mathrm{off}} \otimes \bigl(I_t + \tfrac{2}{q'}(X_t - I_t)\bigr) + \sum_{k=1}^{q'-1} \frac{\omega^{-kr} + \omega^{-k(r-1)}}{q'} E_o^{\mathrm{off}} \otimes \Bigl(\bigotimes_{j \in W''} Z_{q'}^k\Bigr) \otimes (X_t - I_t),$$
     which has at most $1 + 1 + (q' - 1) = q' + 1 \le q + 1$ pure tensor products (for $q' = 2$, $\omega^{-r} + \omega^{-(r-1)} = 0$, leaving just $2$ terms).

3. **$G = \mathrm{FANOUT}_m$:** Here $G = |0\rangle\langle 0|_c \otimes I_{W'} + |1\rangle\langle 1|_c \otimes X^{\otimes W'}$.
   - If $o = c$: $G^\dagger E_o G = E_o^{\mathrm{diag}} + E_o^{\mathrm{off}} \otimes X^{\otimes W'}$ ($2$ terms).
   - If $o \in W'$: $G^\dagger E_o G = |0\rangle\langle 0|_c \otimes E_o + |1\rangle\langle 1|_c \otimes (X_o E_o X_o)$ ($2$ terms).

In every case, at most $R(q) = \max(4, q + 1)$ pure tensor products suffice. $\square$

### Lemma 2 (Operator Schmidt Rank of a Single Layer-1 Gate)

Let $g$ be any gate from $\{\mathrm{AND}_m(U), \mathrm{MOD}_{q', r}, \mathrm{FANOUT}_m\}$ ($2 \le q' \le q$) acting on qubit set $V$, let $V = V_1 \sqcup V_2$ be any partition of $V$, and let $O_V = O_{V_1} \otimes O_{V_2}$ be any product operator respecting $(V_1, V_2)$. Then $g^\dagger O_V g$ is a sum of at most $S(q) = \max(4, q^2)$ pure tensor products of the form $A_j \otimes B_j$ ($A_j$ acting on $V_1$, $B_j$ acting on $V_2$).

*Proof.* It suffices to express $g$ itself as a sum of at most $\max(2, q)$ product operators across $(V_1, V_2)$, since then $g^\dagger O_V g$ expands into at most $(\max(2, q))^2 = \max(4, q^2)$ terms.
- For $g = \mathrm{AND}_m(U)$: $g = I + P_{V_1} \otimes P_{V_2} \otimes (U_t - I_t)$ has $2$ terms (putting $U_t - I_t$ on whichever side contains $t$).
- For $g = \mathrm{FANOUT}_m$: $g = |0\rangle\langle 0|_c \otimes I_{W'} + |1\rangle\langle 1|_c \otimes X^{\otimes W'}$ has $2$ terms (each factor splits cleanly across $V_1 \sqcup V_2$).
- For $g = \mathrm{MOD}_{q', r}$: let $t$ be the target and $W' = V \setminus \{t\}$; without loss of generality (by swapping $V_1, V_2$ if needed) assume $t \in V_2$. Partitioning the sum $\sum_{j \in W'} y_j$ into $s = \sum_{j \in W' \cap V_1} y_j \bmod q'$ and $\sum_{j \in W' \cap V_2} y_j \bmod q'$ yields
  $$g = \sum_{s=0}^{q'-1} \Pi_{q', s}(W' \cap V_1) \otimes \bigl(I_{V_2} + \Pi_{q', r - s}(W' \cap V_2)(X_t - I_t)\bigr),$$
  a sum of $q' \le q$ product operators across $(V_1, V_2)$ (if $W' \cap V_1 = \emptyset$ or $W' \cap V_2 = \emptyset$, the empty projector is $\mathbf{1}[s = 0] I$ or $\mathbf{1}[r - s \equiv 0 \pmod{q'}] I$). $\square$

### Proof of Theorem 1

Let $o \in \{1, \dots, N\}$ be the designated output qubit (input or ancilla), let $w_o$ be the single-qubit gate in $U_3$ acting on qubit $o$, and set $E_o := w_o^\dagger |1\rangle\langle 1|_o w_o$. Every gate in $L_2$ and $U_3$ not touching qubit $o$ commutes with $E_o$ and cancels with its adjoint. Let $G$ be the unique gate in $L_2$ touching qubit $o$ (taking $G = I$ if none does). Then
$$M_C(x) = \langle x, 0^a | U_1^\dagger L_1^\dagger \bigl(U_2^\dagger (G^\dagger E_o G) U_2\bigr) L_1 U_1 | x, 0^a \rangle.$$
By Lemma 1, $G^\dagger E_o G = \sum_{\alpha=1}^R O_{\alpha}$, where $R \le R(q)$ and each $O_\alpha$ is a tensor product of single-qubit operators. Since $U_2$ is a tensor product of single-qubit gates, each $\widetilde{O}_\alpha := U_2^\dagger O_\alpha U_2 = \bigotimes_{j=1}^N \widetilde{O}_{\alpha, j}$ remains a pure tensor product.

Let $g_1, \dots, g_s$ be the pairwise-disjoint gates of $L_1$ (treating every qubit not touched by any gate in $L_1$ as a $1$-qubit identity gate), acting on disjoint sets $V_1, \dots, V_s$ partitioning $\{1, \dots, N\}$. Let $T_\ell := V_\ell \cap \{1, \dots, n\}$ be the input qubits of $g_\ell$, so $T_1, \dots, T_s$ partition $\{1, \dots, n\}$. Because $U_1 |x, 0^a\rangle = \bigotimes_{\ell=1}^s |\phi_\ell(x_{T_\ell})\rangle$ is a product state across $V_1, \dots, V_s$, each term factors as
$$\langle x, 0^a | U_1^\dagger L_1^\dagger \widetilde{O}_\alpha L_1 U_1 | x, 0^a \rangle = \prod_{\ell=1}^s f_{\alpha, \ell}(x_{T_\ell}), \qquad f_{\alpha, \ell}(x_{T_\ell}) := \langle \phi_\ell(x_{T_\ell}) | g_\ell^\dagger \widetilde{O}_{\alpha, V_\ell} g_\ell | \phi_\ell(x_{T_\ell}) \rangle.$$
(Notice the ancilla count $a$ vanishes completely from the factorization.) Now consider two cases:

- **Case A ($\max_\ell |T_\ell| \le \lfloor n/2 \rfloor$):** Greedily add gates $g_\ell$ to a subset $\mathcal{A} \subseteq \{1, \dots, s\}$ until $A := \bigcup_{\ell \in \mathcal{A}} T_\ell$ first reaches size $\ge \lceil n/4 \rceil$, and let $B := \{1, \dots, n\} \setminus A$. Before the last added gate, $|A| \le \lceil n/4 \rceil - 1$, and adding one gate increases $|A|$ by at most $\lfloor n/2 \rfloor$, so $|A| \le \lceil n/4 \rceil - 1 + \lfloor n/2 \rfloor \le \lfloor 3n/4 \rfloor$ (verified for all $n = 4k + t$, $t \in \{0,1,2,3\}$: $3k-1, 3k, 3k+1, 3k+1 \le \lfloor 3n/4 \rfloor$). Thus $\lceil n/4 \rceil \le |A|, |B| \le \lfloor 3n/4 \rfloor$. Each term $\prod_{\ell=1}^s f_{\alpha, \ell}(x_{T_\ell})$ splits into $\bigl(\prod_{\ell \in \mathcal{A}} f_{\alpha, \ell}(x_{T_\ell})\bigr) \bigl(\prod_{\ell \notin \mathcal{A}} f_{\alpha, \ell}(x_{T_\ell})\bigr)$, a rank-1 matrix over $(x_A, x_B)$. Hence $\operatorname{rank}_{\mathbb{C}}(M_C) \le R \le R(q) \le r(q)$.

- **Case B (there is a unique $\ell^*$ with $|T_{\ell^*}| > \lfloor n/2 \rfloor$):** Pick any subset $A \subseteq T_{\ell^*}$ of size $\lfloor n/2 \rfloor$ (note $\lceil n/4 \rceil \le \lfloor n/2 \rfloor \le \lfloor 3n/4 \rfloor$ for all $n \ge 4$), and set $B := \{1, \dots, n\} \setminus A$. Place all ancillas of $V_{\ell^*}$ on side $B$ (so $V_{\ell^*} = A \sqcup (V_{\ell^*} \setminus A)$). By Lemma 2, for each $\alpha \in \{1, \dots, R\}$, $g_{\ell^*}^\dagger \widetilde{O}_{\alpha, V_{\ell^*}} g_{\ell^*}$ is a sum of at most $S(q)$ product operators across $(A, V_{\ell^*} \setminus A)$, so $f_{\alpha, \ell^*}(x_A, x_{T_{\ell^*} \cap B})$ has matrix rank at most $S(q)$ over $(x_A, x_B)$. Every other gate $g_\ell$ ($\ell \neq \ell^*$) satisfies $T_\ell \subseteq B$, multiplying only the $x_B$-side vectors. Hence
  $$\operatorname{rank}_{\mathbb{C}}(M_C) \le R \cdot S(q) \le R(q) \cdot S(q) = r(q).$$

Since $M_C$ has real entries, $\operatorname{rank}_{\mathbb{R}}(M_C) = \operatorname{rank}_{\mathbb{C}}(M_C) \le r(q)$. $\square$

> **Corollary 1 (Constant-$k$-Qubit Measurement).** If $C$ accepts upon measuring any constant number $k \ge 1$ of qubits in a fixed basis $|z_1, \dots, z_k\rangle$ (i.e. $E = \bigotimes_{i=1}^k w_i^\dagger |z_i\rangle\langle z_i| w_i$), then at most $k$ distinct gates $G_1, \dots, G_t$ ($t \le k$) in $L_2$ touch $\{1, \dots, k\}$. For each $G_j$, expanding $G_j = I + \Pi_j(X - I)$ (or $2$ terms for $\mathrm{AND}_m(U), \mathrm{FANOUT}_m$) gives at most $\max(4, (q+1)^2) = (q+1)^2$ pure tensor products in $G_j^\dagger E_{S_j} G_j$ (regardless of $|S_j \cap \{1,\dots,k\}|$), so $\operatorname{rank}_{\mathbb{R}}(M_C) \le (q+1)^{2k} S(q) = O_{q,k}(1)$ across a balanced bipartition.

## 3. Unconditional Exact, Nondeterministic, and Bounded-Error Separations

Recall the symmetric Boolean functions on $\{0,1\}^n$:
- $\mathrm{MAJ}_n(x) = [|x| \ge \lceil n/2 \rceil]$,
- $\mathrm{EXACT}_{k,n}(x) = [|x| = k]$,
- $\mathrm{MOD}_{p,n}(x) = [|x| \equiv 0 \pmod p]$.

### Submatrix Extraction

For any bipartition $A \sqcup B = \{1, \dots, n\}$ with $\lceil n/4 \rceil \le |A|, |B| \le \lfloor 3n/4 \rfloor$, let $m := \lceil n/4 \rceil$ and choose one representative string $x_A^{(i)} \in \{0,1\}^A$ of Hamming weight $a_0 + i$ and one string $x_B^{(j)} \in \{0,1\}^B$ of Hamming weight $b_0 + (m - 1 - j)$ for $0 \le i, j \le m - 1$:
- For $\mathrm{MAJ}_n$ ($n \ge 6$, or $n = 4$): since $0 \le \lceil n/2 \rceil - m + 1 \le n - 2m$ (equivalently $m \le \lfloor n/2 \rfloor - 1$, which holds for all $n \ge 6$: writing $n = 4k + t$ with $t \in \{0,1,2,3\}$ gives $k \le 2k-1$ for $t=0$, $k+1 \le 2k-1$ for $t=1, k\ge 2$, and $k+1 \le 2k$ for $t \in \{2,3\}, k \ge 1$; also $1 \le 1$ at $n=4$), there exist $a_0 \in [0, |A| - m]$ and $b_0 \in [0, |B| - m]$ with $a_0 + b_0 + m - 1 = \lceil n/2 \rceil$. Then $|x_A^{(i)}| + |x_B^{(j)}| = \lceil n/2 \rceil + (i - j)$, so the induced $m \times m$ submatrix $M_{i,j} = M_C(x_A^{(i)}, x_B^{(j)})$ computes the Greater-Than predicate $\mathrm{GT}_m(i, j) = [i \ge j]$.
- For $\mathrm{EXACT}_{k,n}$ ($\lceil n/4 \rceil - 1 \le k \le \lfloor 3n/4 \rfloor - 1$): similarly $0 \le k - (m - 1) \le n - 2m$, so choosing $a_0 + b_0 + m - 1 = k$ yields an $m \times m$ submatrix computing the identity $I_m(i, j) = \delta_{i,j}$.
- For $\mathrm{MOD}_{p,n}$ ($n \ge 4p$): since $|A|, |B| \ge \lceil n/4 \rceil \ge p$, setting $a_0 = 0, b_0 = 1$ and $0 \le i, j \le p - 1$ gives $|x_A^{(i)}| + |x_B^{(j)}| = p + (i - j) \in \{1, \dots, 2p - 1\}$, which is divisible by $p$ iff $i = j$, yielding a $p \times p$ submatrix computing $I_p(i, j) = \delta_{i,j}$.

### Lemma 3 (Approximate Rank of $\mathrm{GT}_m$ via Hilbert–Toeplitz Duality)

Let $M \in [0, 1]^{m \times m}$ ($m \ge 1$) have $\operatorname{rank}_{\mathbb{R}}(M) \le r$ and satisfy $M_{i,j} \ge \frac{1}{2} + \gamma$ for $i \ge j$ and $M_{i,j} \le \frac{1}{2} - \gamma$ for $i < j$ (with $0 < \gamma \le 1/2$). Then
$$\sqrt{r + 1} \;\ge\; \frac{4\gamma}{\pi}\left(\ln m + \frac{1}{2}\right).$$

*Proof.* Define the $m \times m$ Hilbert–Toeplitz matrix $W_{i,j} := \frac{1}{i - j + 1/2}$ ($0 \le i, j \le m - 1$).

1. **Spectral norm ($\|W\|_2 \le \pi$):** For any $a, b \in \mathbb{R}^m$, set $A(\theta) = \sum_{j=0}^{m-1} a_j e^{ij\theta}$ and $B(\theta) = \sum_{l=0}^{m-1} b_l e^{-il\theta}$. Since $\frac{i}{2} \int_0^{2\pi} e^{i(k+1/2)\theta}\,d\theta = \frac{e^{2\pi i(k+1/2)} - 1}{2(k+1/2)} = \frac{-1}{k+1/2}$ for every $k \in \mathbb{Z}$, we have
   $$\left|a^T W b\right| = \left|\frac{1}{2\pi} \int_0^{2\pi} (-i\pi e^{i\theta/2}) A(\theta) B(\theta)\,d\theta\right| \le \frac{\pi}{2\pi}\int_0^{2\pi} |A(\theta)|\,|B(\theta)|\,d\theta \le \pi \|a\|_2 \|b\|_2$$
   by Cauchy–Schwarz and Parseval's identity. Hence $\|W\|_2 \le \pi$.

2. **Upper bound on $\langle W, M' \rangle$:** Let $M' := 2M - J \in [-1, 1]^{m \times m}$, where $J$ is the all-ones matrix. Then $\|M'\|_F \le m$ and $\operatorname{rank}_{\mathbb{R}}(M') \le r + 1$. Writing the SVD $M' = \sum_{t=1}^{r+1} \sigma_t u_t v_t^T$,
   $$\langle W, M' \rangle = \sum_{t=1}^{r+1} \sigma_t u_t^T W v_t \le \|W\|_2 \sum_{t=1}^{r+1} \sigma_t \le \pi \sqrt{r + 1}\,\|M'\|_F \le \pi \sqrt{r + 1}\,m.$$

3. **Lower bound on $\langle W, M' \rangle$:** For $i \ge j$, $W_{i,j} > 0$ and $M'_{i,j} \ge 2\gamma$; for $i < j$, $W_{i,j} < 0$ and $M'_{i,j} \le -2\gamma$. Thus $W_{i,j} M'_{i,j} \ge 2\gamma |W_{i,j}|$ for all $i, j$. Let $H'_m := \sum_{d=0}^{m-1} \frac{1}{d+1/2}$. Counting diagonals ($d = i - j \ge 0$ has $m - d$ pairs; $d = j - i - 1 \ge 0$ has $m - 1 - d$ pairs) gives the exact identity
   $$\sum_{i,j=0}^{m-1} |W_{i,j}| = \sum_{d=0}^{m-1} \frac{m - d}{d + 1/2} + \sum_{d=0}^{m-2} \frac{m - 1 - d}{d + 1/2} = 2\sum_{d=0}^{m-1}\frac{m-d}{d+1/2} - H'_m = 2\bigl((m + \tfrac{1}{2})H'_m - m\bigr) - H'_m = 2m(H'_m - 1).$$
   Since $t \mapsto \frac{1}{t+1/2}$ is strictly decreasing, $H'_m = 2 + \sum_{d=1}^{m-1} \frac{1}{d+1/2} \ge 2 + \int_1^m \frac{dt}{t+1/2} = 2 + \ln\frac{2m+1}{3} > \ln m + 2 - \ln\frac{3}{2} > \ln m + \frac{3}{2}$ (as $e^{1/2} > \frac{3}{2} \iff e > \frac{9}{4}$). Thus $\langle W, M' \rangle \ge 4\gamma m(\ln m + \frac{1}{2})$.

Combining (2) and (3) and dividing by $\pi m$ yields the lemma. $\square$

### Lemma 4 (Approximate Rank of $I_p$ via Hadamard Powers)

Let $M \in [0, 1]^{p \times p}$ ($p \ge 1$) have $\operatorname{rank}_{\mathbb{R}}(M) \le r$ and satisfy $M_{i,i} \ge \beta := \frac{1}{2} + \gamma$ and $M_{i,j} \le \alpha := \frac{1}{2} - \gamma$ for $i \neq j$ ($0 < \gamma \le 1/2$). If $\alpha = 0$ then $p \le r$; if $\alpha > 0$, setting $d := \lfloor \ln p / \ln(\beta/\alpha) \rfloor + 1$, we have
$$p \;\le\; \binom{r + d - 1}{d}.$$

*Proof.* If $\alpha = 0$, $M$ is diagonal with positive diagonal entries, so $\operatorname{rank}(M) = p \le r$. For $\alpha > 0$, we have $(\beta/\alpha)^d > p > p - 1$, so the $d$-th entrywise (Hadamard) power $M^{\circ d}$ satisfies $(M^{\circ d})_{ii} \ge \beta^d > (p-1)\alpha^d \ge \sum_{j \neq i} |(M^{\circ d})_{ij}|$. By strict diagonal dominance (if $M^{\circ d} v = 0$, take $i$ maximizing $|v_i| > 0$: then $(M^{\circ d})_{ii}|v_i| \le \sum_{j \neq i} |(M^{\circ d})_{ij}||v_i|$, contradiction), $M^{\circ d}$ is invertible, so $\operatorname{rank}_{\mathbb{R}}(M^{\circ d}) = p$. On the other hand, writing $M_{ij} = \sum_{t=1}^r u_{i,t} v_{j,t}$, expanding $(M_{ij})^d = \sum_{t_1, \dots, t_d \in [r]} (\prod_s u_{i, t_s})(\prod_s v_{j, t_s})$ and grouping terms by the multiset $\{t_1, \dots, t_d\}$ expresses $M^{\circ d}$ as a sum of at most $\binom{r+d-1}{d}$ rank-1 matrices. Thus $p \le \binom{r+d-1}{d}$. $\square$

### Theorem 2 (Explicit Unconditional Separations for Depth-2 $\mathsf{QACC}[q]$)

For every integer $q \ge 2$ and every bias $0 < \gamma \le 1/2$ (even with **unbounded** ancillas and **arbitrary** $U(2)$ single-qubit gates):

1. **Exact and Nondeterministic (`EQACC_2[q]` and `NQACC_2[q]`):**
   - $\mathrm{MAJ}_n \notin \mathsf{NQACC}_2[q]$ (hence $\notin \mathsf{EQACC}_2[q]$) for all $n \ge 4(r(q) + 1)$.
   - $\mathrm{EXACT}_{k,n} \notin \mathsf{NQACC}_2[q]$ for all $\lceil n/4 \rceil - 1 \le k \le \lfloor 3n/4 \rfloor - 1$ with $\lceil n/4 \rceil > r(q)$.
   - $\mathrm{MOD}_{p,n} \notin \mathsf{NQACC}_2[q]$ for all $p > r(q)$ and $n \ge 4p$.
   *(Proof: in `NQACC_2[q]`, the induced submatrix $M$ is either lower-triangular ($\mathrm{GT}_m$) or diagonal ($I_m, I_p$) with strictly positive diagonal entries, so $\det(M) > 0$ and $\operatorname{rank}_{\mathbb{R}}(M) \ge m$ or $p$, contradicting Theorem 1.)*

2. **Bounded-Error (`BQACC_2[q](γ)`):**
   - $\mathrm{MAJ}_n \notin \mathsf{BQACC}_2[q](\gamma)$ for all $n \ge 6$ with $\lceil n/4 \rceil > \exp\!\left(\frac{\pi}{4\gamma}\sqrt{r(q)+1} - \frac{1}{2}\right)$ (by Theorem 1 and Lemma 3).
   - $\mathrm{EXACT}_{k,n} \notin \mathsf{BQACC}_2[q](\gamma)$ (for $\lceil n/4 \rceil - 1 \le k \le \lfloor 3n/4 \rfloor - 1$) and $\mathrm{MOD}_{p,n} \notin \mathsf{BQACC}_2[q](\gamma)$ (for $n \ge 4p$) whenever $p > r(q)$ (if $\gamma = 1/2$, $\alpha = 0$) or, for $0 < \gamma < 1/2$, whenever $p > \binom{r(q)+d-1}{d}$ with $d = \lfloor \ln p / \ln(\frac{1/2+\gamma}{1/2-\gamma}) \rfloor + 1$ (resp. with $m = \lceil n/4 \rceil$ in place of $p$ for $\mathrm{EXACT}_{k,n}$; by Theorem 1 and Lemma 4). Since $\binom{r+d-1}{d} = O_{r,\gamma}((\ln p)^r) = o(p)$, this rules out all sufficiently large $p$: accounting for the non-monotonicity where $d$ jumps at powers of $3$, for $\gamma = 1/4$ the **exact universal thresholds** are $p \ge 5{,}567{,}902{,}561$ ($= \binom{36}{21} + 1$) for $q = 2$ and $p \ge 2{,}528{,}946{,}030{,}092{,}040{,}985{,}256{,}119$ ($= \binom{87}{52} + 1 \approx 2.53 \times 10^{24}$) for $q = 3$, since $\binom{r+d_0}{d_0+1} < 3^{d_0}$ and $\frac{r+d}{d+1} < 3$ for all $d \ge d_0$ ($d_0 = 21, 52$).
   - Consequently, for the full language classes $\mathsf{QACC}_2 = \bigcup_{q \ge 2} \mathsf{QACC}_2[q]$ (fixed constant $q$ per language), $\mathrm{MAJ} \notin \mathsf{EQACC}_2, \mathsf{NQACC}_2, \mathsf{BQACC}_2(\gamma)$ and $\mathrm{EXACT}_{\lfloor n/2 \rfloor} \notin \mathsf{EQACC}_2, \mathsf{NQACC}_2, \mathsf{BQACC}_2(\gamma)$. In Moore's arbitrary-$U(2)$ model (using $n$-dependent single-qubit rotations), $\mathrm{MAJ} \in \mathsf{BQACC}[2]$ (with polynomially small error, Høyer–Špalek 2005) and $\mathrm{MAJ} \in \mathsf{EQACC}[2] = \mathsf{EQTC}^0_f$ (Takahashi–Tani 2013/2016 `arXiv:1112.6063`), giving a strict unconditional separation between depth-2 $\mathsf{QACC}$ and constant-depth $\mathsf{QACC}$. Moreover, even under GHP's strict fixed-finite-gate-set restriction (`main.tex` L763), GHP's own theorem $\mathsf{QACC}[q] = \mathsf{QACC}$ (`main.tex` §3) places fixed-modulus $\mathrm{MOD}_{p,n} \in \mathsf{EQACC}[q] \subseteq \mathsf{NQACC}[q] \cap \mathsf{BQACC}[q](\gamma)$ for any fixed $p$ (taking $p > r(q)$ for `EQACC`/`NQACC`, or $p$ above the Lemma 4 threshold for `BQACC`; note a single fixed $p$ requires only finitely many $n$-independent single-qubit gates), yielding the unconditional strict separations $\mathsf{EQACC}_2[q] \subsetneq \mathsf{EQACC}[q]$, $\mathsf{NQACC}_2[q] \subsetneq \mathsf{NQACC}[q]$, and $\mathsf{BQACC}_2[q](\gamma) \subsetneq \mathsf{BQACC}[q](\gamma)$ for every $q \ge 2$.

3. **Exact Positive Witnesses (Sharpness of Theorem 1):**
   - $\mathrm{PARITY}_n$, $\mathrm{AND}_n$, $\mathrm{OR}_n \in \mathsf{EQACC}_1[2]$ (single $\mathrm{MOD}_{2,1}$ or $\mathrm{AND}_n(X)$ gate, $1$ ancilla).
   - $\mathrm{IP}_{2n}(x, y) = \bigoplus_{i=1}^n x_i y_i$ and $\mathrm{DISJ}_{2n}(x, y) = \bigwedge_{i=1}^n \neg(x_i \wedge y_i)$ lie in $\mathsf{EQACC}_2[2]$ ($L_1$ computes $n$ disjoint $\mathrm{AND}_2(X)$ gates on $(x_i, y_i)$ into $n$ ancillas; $L_2$ applies $\mathrm{MOD}_{2,1}$ or $\mathrm{AND}_n(X)$ with $X$-gates). Since their matrices across the fixed bipartition $(x, y)$ have rank $2^n - 1$ (for $\{0,1\}$-valued $\mathrm{IP}_{2n} = \frac{1}{2}(J - H_{2^n})$, or $2^n$ for $\overline{\mathrm{IP}}_{2n}$) and $2^n$ (for $\mathrm{DISJ}_{2n}$), Theorem 1's adaptation of $(A, B)$ to $L_1$ is strictly necessary.

## 4. Verification Summary

Independent pure-stdlib, zero-float, zero-`ast.Div` verification script [`verify.py`](verify.py) executes 6 exact suites over $\mathbb{Z}[i]$ / $\mathbb{Z}[\omega]$ / $\mathbb{Z}$ (fraction-free Bareiss rank, exact Pythagorean unitaries, zero floating-point operations, AST-clean under `.venv/bin/python -B -W error -u`):
1. Exact $\mathbb{Z}[i]$ / $\mathbb{Z}[\omega]$ verification of Lemma 1 (`G^\dagger E_o G`) for $\mathrm{AND}_m(U)$ (target & control), $\mathrm{MOD}_{2,r}$ (target & control), $\mathrm{MOD}_{3,r}$ (target & control), and $\mathrm{FANOUT}_m$ (control & target), matching the exact term counts ($2, 4, 2, 2, 3, 4, 2, 2$).
2. Exact fraction-free Bareiss rank verification of Theorem 1 on full statevector simulations of $n = 8$ ($16 \times 16$ matrices, $a = 1$ ancilla) Case A ($\le 4$, non-vacuous; observed $2, 2$) and Case B (observed $2, 4, 2, 8$, strictly below $16$) circuits for $q = 2$ and $q = 3$.
3. Exact verification of the greedy balanced-bipartition inequality $\lceil n/4 \rceil \le |A|, |B| \le \lfloor 3n/4 \rfloor$ across all $n \in [4, 40]$.
4. Exact verification of $\mathrm{GT}_m$ / $I_m$ / $I_p$ submatrix extraction and of the positive depth-1/depth-2 witnesses $\mathrm{PARITY}_n$, $\mathrm{AND}_n$, $\mathrm{OR}_n$, $\mathrm{IP}_{2n}$, $\mathrm{DISJ}_{2n}$.
5. Exact rational verification of the Hilbert–Toeplitz diagonal identity $\sum_{i,j}|W_{i,j}| = 2m(H'_m - 1)$, $H'_m > \ln m + 3/2$ (via exact rational lower bounds), and Hadamard-power threshold inequalities for $r(2) = 16, r(3) = 36$.
6. Exact rational check of the Hilbert–Toeplitz quadratic form bound $|a^T W b| \le \frac{31416}{10000}\|a\|_2\|b\|_2$ across adversarial vectors for $m = 1..12$.

*(Note: this settles the limitations of the explicitly named depth-2 level of $\mathsf{QACC}[q]$ under single-qubit and $O(1)$-qubit fixed-basis measurement; FGHZ's $|S_{\mathrm{out}}| = \omega(1)$ output-subset model, literal full-register `NQACC_2`, fixed depths $d \ge 3$, and the full unbounded-depth question $\mathsf{NQACC} \subseteq \mathsf{TC}^0$ remain open.)*
