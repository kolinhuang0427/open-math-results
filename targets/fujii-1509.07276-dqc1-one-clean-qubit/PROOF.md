# Affirmative Resolution of Open Problem 1 (Fujii–Kobayashi–Morimae–Nishimura–Tamate–Tani 2015/2016)

## Verbatim Target Statement & Exact Scope

From Keisuke Fujii, Hirotada Kobayashi, Tomoyuki Morimae, Harumichi Nishimura, Shuhei Tamate, and Seiichiro Tani, *"Power of Quantum Computation with Few Clean Qubits"*, `arXiv:1509.07276v1` (2015-09-24; full version `DQCk.tex` in `tools/.arxiv_cache/eprint/1509.07276.src`), *ICALP 2016*, LIPIcs Vol. 55, Article No. 13, pp. 13:1–13:14, `doi:10.4230/LIPIcs.ICALP.2016.13` (note: LIPIcs VoR p. 13:1 footnote `*` cites `arXiv:1509.07276` as the full version and omits the Conclusion section):

- **Section 9 (`\section{Conclusion}`, `DQCk.tex` L5650; Open Problem 1 — Bullet 1, L5663–5670):**
  > *"In the case of one-sided bounded error, can any quantum computation with logarithmically many clean qubits be made to have exponentially small one-sided error by just using one clean qubit, rather than two? A similar question may be asked even in the case of two-sided bounded error whether both completeness and soundness errors can be made exponentially small simultaneously by just using one clean qubit."*

**Exact Scope:** This proof settles **Open Problem 1 completely and affirmatively — both its one-sided bounded-error part (perfect completeness AND perfect soundness) and its two-sided bounded-error part (simultaneous exponential completeness and soundness error reduction)** — strictly inside the exact unitary model, gate set $\{H, T, \mathrm{CNOT}\}$, single final computational-basis measurement (`|0>` = accept, `|1>` = reject), and all three uniformity notions (hard-coded polynomial-time, standard non-hard-coded polynomial-time, and logarithmic-space uniformity) of `1509.07276v1` (`DQCk.tex` §3.3–3.5, L2034–2468).

**Explicit Non-Claims:** The two subsequent independent bullets in `DQCk.tex` §9 — **Open Problem 2** (L5671–5675: two-sided error reduction from an inverse-polynomial gap with few clean qubits) and **Open Problem 3** (L5676–5681: classical-simulation hardness under stronger notions) — are **not** claimed or resolved here and remain open.

---

## Main Results

Following `DQCk.tex` §3.4 (Definitions 11–12, L2255–2318), let $\mathrm{Q}[k]\mathrm{P}(c, s)$ and $\mathrm{Q}[\log]\mathrm{P}(c, s) := \mathrm{Q}[O(\log)]\mathrm{P}(c, s)$ denote the classes of promise problems solvable by polynomial-time uniformly generated unitary quantum circuits over $\{H, T, \mathrm{CNOT}\}$ with $k$ (resp. $O(\log n)$) clean qubits initialized to $|0\rangle$ and $\mathrm{poly}(n)$ maximally mixed qubits initialized to $I/2$, measuring a single designated output qubit in $\{|0\rangle, |1\rangle\}$ at the end (`|0>` = accept, `|1>` = reject), with completeness $\ge c$ and soundness $\le s$.

**Theorem 1 (Affirmative Resolution of Open Problem 1).**
*For every polynomially bounded function $p : \mathbb{Z}_{\ge 0} \to \mathbb{N}$:*
1. *(One-sided error, perfect completeness)* *For any polynomial-time computable function $s : \mathbb{Z}_{\ge 0} \to [0, 1]$ satisfying $1 - s \ge 1/r$ for some polynomially bounded function $r : \mathbb{Z}_{\ge 0} \to \mathbb{N}$,*
   $$\mathrm{Q}[\log]\mathrm{P}(1, s) \;\subseteq\; \mathrm{Q}[1]\mathrm{P}\big(1,\; 2^{-p}\big).$$
2. *(One-sided error, perfect soundness)* *For any polynomial-time computable function $c : \mathbb{Z}_{\ge 0} \to [0, 1]$ satisfying $c \ge 1/r$ for some polynomially bounded function $r : \mathbb{Z}_{\ge 0} \to \mathbb{N}$,*
   $$\mathrm{Q}[\log]\mathrm{P}(c, 0) \;\subseteq\; \mathrm{Q}[1]\mathrm{P}\big(1 - 2^{-p},\; 0\big).$$
3. *(Two-sided error, simultaneous exponential suppression)* *For any constants $c, s \in \mathbb{R}$ satisfying $0 < s < c < 1$,*
   $$\mathrm{Q}[\log]\mathrm{P}(c, s) \;\subseteq\; \mathrm{Q}[1]\mathrm{P}\big(1 - 2^{-p},\; 2^{-p}\big).$$

*Moreover, as in `1509.07276v1` §3.5 (L2391–2468), all three inclusions hold equally under hard-coded polynomial-time uniformity, standard non-hard-coded polynomial-time uniformity, and logarithmic-space uniformity (with $s, c, p, r$ logarithmic-space computable in the last case).*

Theorem 1 follows directly by combining `1509.07276v1`'s $2$-clean-qubit exponential error-reduction theorems (Theorem 1, L1012–1021; Corollary 3(i), L1042–1058; Theorem 4, L1069–1078) with our **2-to-1 Clean-Qubit Compression Theorem (Theorem 2)** below.

---

## 1. Master Compression Theorem (2 Clean Qubits $\to$ 1 Clean Qubit)

**Theorem 2 (2-to-1 Clean-Qubit Exponential Error Compression).**
*Let $V$ be any unitary quantum circuit over $\{H, T, \mathrm{CNOT}\}$ acting on $w = 2 + m$ qubits (for some $m \ge 0$), with designated output qubit $\mathrm{out}$. On the $2$-clean-qubit initial state $\rho_{\mathrm{init}}^{(2+m, 2)} = |00\rangle\langle 00| \otimes (I/2)^{\otimes m}$, let*
$$p_{\mathrm{acc}}(V) := \mathrm{Tr}\!\left((|0\rangle\langle 0|_{\mathrm{out}} \otimes I_{2^{m+1}})\, V \rho_{\mathrm{init}}^{(2+m, 2)} V^\dagger\right), \qquad p_{\mathrm{rej}}(V) := 1 - p_{\mathrm{acc}}(V).$$
*Then for every integer $T \ge 1$, there exists a unitary quantum circuit $C_T(V)$ over $\{H, T, \mathrm{CNOT}\}$ acting on $W = 1 + T(3 + m)$ qubits ($1$ clean qubit $q$ and $T(3 + m)$ maximally mixed qubits), of gate size at most $16T |V| + O(T^2)$ over $\{H, T, \mathrm{CNOT}\}$ (or $4T |V| + O(T^2)$ over $\{H, T, T^\dagger, \mathrm{CNOT}\}$), constructible in deterministic logarithmic space from $(V, 1^T)$, whose $1$-clean-qubit acceptance probability $p_{\mathrm{acc}}^{(1)}(C_T(V))$ (measuring $q$ with $|0\rangle =$ accept) satisfies:*
1. *If $p_{\mathrm{rej}}(V) \le \varepsilon$, then*
   $$p_{\mathrm{acc}}^{(1)}\big(C_T(V)\big) \;\ge\; 1 - 4 T \sqrt{\varepsilon};$$
   *in particular, if $p_{\mathrm{rej}}(V) = 0$ (i.e., $p_{\mathrm{acc}}(V) = 1$), then $p_{\mathrm{acc}}^{(1)}(C_T(V)) = 1$ identically.*
2. *If $p_{\mathrm{acc}}(V) \le \varepsilon$ (i.e., $p_{\mathrm{rej}}(V) \ge 1 - \varepsilon$), then*
   $$p_{\mathrm{acc}}^{(1)}\big(C_T(V)\big) \;\le\; \left(\frac{3}{4}\right)^T + 4 T \sqrt{\varepsilon}.$$

*Symmetrically, setting $C'_T(V) := (X_q \otimes I)\, C_T\big((X_{\mathrm{out}} \otimes I) V\big)$ swaps the roles of accept and reject:*
- *if $p_{\mathrm{acc}}(V) \le \varepsilon$, then $p_{\mathrm{acc}}^{(1)}(C'_T(V)) \le 4 T \sqrt{\varepsilon}$ (and exact $0$ whenever $p_{\mathrm{acc}}(V) = 0$);*
- *if $p_{\mathrm{rej}}(V) \le \varepsilon$, then $p_{\mathrm{acc}}^{(1)}(C'_T(V)) \ge 1 - (3/4)^T - 4 T \sqrt{\varepsilon}$.*

### Proof of Theorem 1 from Theorem 2

Let $p : \mathbb{Z}_{\ge 0} \to \mathbb{N}$ be any polynomially bounded function. Define the polynomially bounded functions
$$T(n) := 3 p(n) + 3, \qquad q(n) := 2 p(n) + 2 \lceil \log_2(8 T(n)) \rceil + 2.$$
Then $\varepsilon(n) := 2^{-q(n)}$ satisfies:
- $\left(\frac{3}{4}\right)^{T(n)} = \left(\frac{27}{64}\right)^{p(n)+1} < \left(\frac{1}{2}\right)^{p(n)+1} = 2^{-(p(n)+1)}$, and
- $4 T(n) \sqrt{\varepsilon(n)} = 4 T(n) \cdot 2^{-p(n) - \lceil \log_2(8 T(n)) \rceil - 1} \le \frac{4 T(n)}{16 T(n)} \cdot 2^{-p(n)} = 2^{-(p(n)+2)} < 2^{-(p(n)+1)}$.

Now invoke `1509.07276v1`'s $2$-clean-qubit theorems at target error parameter $q(n)$ and apply Theorem 2 with $T = T(n)$:
1. **Perfect completeness:** If $A \in \mathrm{Q}[\log]\mathrm{P}(1, s)$ ($1 - s \ge 1/r$), Theorem 1 of `1509.07276v1` (`DQCk.tex` L1012–1021) yields a uniform $2$-clean-qubit circuit family $\{V_x\}$ putting $A \in \mathrm{Q}[2]\mathrm{P}(1, 2^{-q})$. Applying $C_{T(|x|)}(V_x)$ gives $p_{\mathrm{acc}}^{(1)} = 1$ on $x \in A_{\mathrm{yes}}$ ($p_{\mathrm{rej}}(V_x) = 0$) and $p_{\mathrm{acc}}^{(1)} \le (3/4)^T + 4T\sqrt{2^{-q}} < 2^{-(p+1)} + 2^{-(p+1)} = 2^{-p}$ on $x \in A_{\mathrm{no}}$. Thus $A \in \mathrm{Q}[1]\mathrm{P}(1, 2^{-p})$.
2. **Perfect soundness:** If $A \in \mathrm{Q}[\log]\mathrm{P}(c, 0)$ ($c \ge 1/r$), Corollary 3(i) of `1509.07276v1` (`DQCk.tex` L1042–1058) gives $A \in \mathrm{Q}[2]\mathrm{P}(1 - 2^{-q}, 0)$. Applying $C'_{T(|x|)}(V_x)$ gives $p_{\mathrm{acc}}^{(1)} \ge 1 - (3/4)^T - 4T\sqrt{2^{-q}} > 1 - 2^{-p}$ on $x \in A_{\mathrm{yes}}$ and $p_{\mathrm{acc}}^{(1)} = 0$ on $x \in A_{\mathrm{no}}$ ($p_{\mathrm{acc}}(V_x) = 0$). Thus $A \in \mathrm{Q}[1]\mathrm{P}(1 - 2^{-p}, 0)$.
3. **Two-sided constant gap:** If $A \in \mathrm{Q}[\log]\mathrm{P}(c, s)$ ($0 < s < c < 1$), Theorem 4 of `1509.07276v1` (`DQCk.tex` L1069–1078) gives $A \in \mathrm{Q}[2]\mathrm{P}(1 - 2^{-q}, 2^{-q})$. Applying $C_{T(|x|)}(V_x)$ gives $p_{\mathrm{acc}}^{(1)} \ge 1 - 4T\sqrt{2^{-q}} > 1 - 2^{-p}$ on $x \in A_{\mathrm{yes}}$ and $p_{\mathrm{acc}}^{(1)} \le (3/4)^T + 4T\sqrt{2^{-q}} < 2^{-p}$ on $x \in A_{\mathrm{no}}$. Thus $A \in \mathrm{Q}[1]\mathrm{P}(1 - 2^{-p}, 2^{-p})$.

Since `1509.07276v1`'s Theorems 1, Corollary 3(i), and Theorem 4 hold under all three uniformity models (`DQCk.tex` §3.5) and $(V, 1^T) \mapsto C_T(V)$ is deterministic logspace, Theorem 1 holds under all three uniformity models. $\blacksquare$

---

## 2. Construction of the 1-Clean-Qubit Circuit $C_T(V)$

Let $d := 2^m$ and $N := 2^{2+m} = 4d$. The circuit $C_T(V)$ acts on three disjoint registers totaling $W = 1 + T(2 + m) + T$ qubits:
- **Clean register $q$:** $1$ qubit initialized in $|0\rangle_q$.
- **Block registers $B_1, \dots, B_T$:** $T$ disjoint registers of $2 + m$ maximally mixed qubits each, where $B_j = (I_j, M_j)$ consists of a $2$-qubit indicator register $I_j = (I_{j,1}, I_{j,2})$ and an $m$-qubit work register $M_j$.
- **Dirty ancilla register $D_{\mathrm{anc}} = (a_0, \dots, a_{T-1})$:** $T$ maximally mixed qubits dedicated solely to implementing multi-controlled gates via Barenco's uninitialized-ancilla V-ladder (completely disjoint from $q$ and every $B_j$).

The initial state is $\rho_0 := |0\rangle\langle 0|_q \otimes (I_N / N)^{\otimes T} \otimes (I_2 / 2)^{\otimes T}$.

For each block $j \in \{1, \dots, T\}$, define the orthogonal projections:
- $\Pi_{0,j} := |00\rangle\langle 00|_{I_j} \otimes I_d$ on $B_j$ (rank $d = 2^m$),
- $\Pi_{1,j} := V_j^\dagger (|1\rangle\langle 1|_{\mathrm{out}_j} \otimes I_{2d}) V_j$ on $B_j$ (projection onto the **reject** subspace of $V$ acting on $B_j$),
- $P_j^{(<)} := \bigotimes_{i=1}^{j-1} (I_4 - |00\rangle\langle 00|_{I_i})$ on $I_1 \dots I_{j-1}$ (testing $\bigwedge_{i=1}^{j-1} [I_i \neq 00]$; for $j = 1$, $P_1^{(<)} := I$).

Let $A := e^{-i(\pi/4) Z} = \mathrm{diag}(e^{-i\pi/4}, e^{i\pi/4}) \in \mathrm{SU}(2)$ on $q$, and define two block unitaries:
$$\widetilde{U}_{A,j} := \big(P_j^{(<)} \otimes \Pi_{0,j}\big) \otimes A_q + \big(I - P_j^{(<)} \otimes \Pi_{0,j}\big) \otimes I_q,$$
$$U_{B,j} := \Pi_{1,j} \otimes X_q + (I_N - \Pi_{1,j}) \otimes I_q = (I_q \otimes V_j^\dagger)\, \mathrm{CNOT}_{\mathrm{out}_j \to q}\, (I_q \otimes V_j),$$
both acting as the identity on all other registers (including $D_{\mathrm{anc}}$). Note that $U_{B,j}^\dagger = U_{B,j}$ (Hermitian involution) and that **$U_{B,j}$ is NOT controlled on $P_j^{(<)}$**.

**Definition of $C_T(V)$:**
1. Apply $H_q$ to $q$ (mapping $|0\rangle_q \mapsto |+\rangle_q$).
2. For $j = 1, 2, \dots, T$ sequentially, apply the commutator unitary
   $$W_j := \widetilde{U}_{A,j}\, U_{B,j}\, \widetilde{U}_{A,j}^\dagger\, U_{B,j}^\dagger.$$
3. Apply $H_q$ to $q$ and measure $q$ in the computational basis (`|0>` = accept, `|1>` = reject).

### Exact $\{H, T, \mathrm{CNOT}\}$ Implementation with Zero Clean Ancillas

**Lemma 1 (Exact Dirty-Ancilla Synthesis of $\widetilde{U}_{A,j}$ and $W_j$).**
*For every $j \in \{1, \dots, T\}$, both $\widetilde{U}_{A,j}$ and $\widetilde{U}_{A,j}^\dagger$ can be implemented **exactly** over $\{H, T, \mathrm{CNOT}\}$ using $O(j)$ gates and only the uninitialized dirty ancillas $D_{\mathrm{anc}} = (a_0, \dots, a_{T-1})$ (leaving $D_{\mathrm{anc}}$ identically restored on every computational basis state). Consequently, $C_T(V)$ uses at most $16T |V| + O(T^2)$ gates over $\{H, T, \mathrm{CNOT}\}$ (or $4T |V| + O(T^2)$ gates if $T^\dagger$ is included as a primitive gate in $\{H, T, T^\dagger, \mathrm{CNOT}\}$) and is constructible in deterministic logarithmic space from $(V, 1^T)$.*

*Proof.* First, let $F_j$ denote the unitary on $(I_1 \dots I_j, q, D_{\mathrm{anc}})$ that applies $X_q$ iff $P_j^{(<)} \land [I_j = 00]$ holds, and acts as the identity on $(I_1 \dots I_j, D_{\mathrm{anc}})$. Since $T = \mathrm{diag}(1, e^{i\pi/4})$ and $T^\dagger = T^7 = \mathrm{diag}(1, e^{-i\pi/4})$, direct matrix multiplication gives:
$$T X T^\dagger X = \mathrm{diag}(1, e^{i\pi/4})\,\mathrm{diag}(e^{-i\pi/4}, 1) = \mathrm{diag}(e^{-i\pi/4}, e^{i\pi/4}) = A, \qquad T^\dagger X T X = A^\dagger,$$
while $T I T^\dagger I = T^\dagger I T I = I$. Hence
$$\widetilde{U}_{A,j} = (I \otimes T_q)\, F_j\, (I \otimes T_q^\dagger)\, F_j, \qquad \widetilde{U}_{A,j}^\dagger = (I \otimes T_q^\dagger)\, F_j\, (I \otimes T_q)\, F_j.$$
It remains to implement $F_j$ exactly in $O(j)$ gates using $D_{\mathrm{anc}}$ with zero clean qubits. Recall that $X = H T^4 H$ ($6$ gates over $\{H, T, \mathrm{CNOT}\}$) and the $3$-qubit Toffoli gate $\mathrm{CCX}$ is exact with $0$ ancillas using $15$ gates over $\{H, T, T^\dagger, \mathrm{CNOT}\}$ ($2H + 6\mathrm{CNOT} + 4T + 3T^\dagger$, the standard $S$-free simplification of Nielsen & Chuang, *Quantum Computation and Quantum Information*, 2000, Fig. 4.9, which draws $16$ gates over $\{H, T, T^\dagger, S, \mathrm{CNOT}\}$), expanding via $T^\dagger = T^7$ to $33 = O(1)$ gates strictly over $\{H, T, \mathrm{CNOT}\}$ (explicitly verified in `verify.py`). Furthermore, any $3$-controlled-NOT gate $\mathrm{C}^3\text{-}X(c_1, c_2, c_3 \to t)$ is realized exactly using $4$ Toffoli gates and the single dedicated spare dirty ancilla $a_{T-1}$ (Barenco et al., *Phys. Rev. A* **52**(5):3457–3467, 1995, `doi:10.1103/PhysRevA.52.3457`, Lemma 7.2):
$$\mathrm{CCX}(c_1, c_2 \to a_{T-1}),\quad \mathrm{CCX}(a_{T-1}, c_3 \to t),\quad \mathrm{CCX}(c_1, c_2 \to a_{T-1}),\quad \mathrm{CCX}(a_{T-1}, c_3 \to t),$$
which maps $(a_{T-1}, t) \mapsto (a_{T-1} \oplus c_1 c_2 \oplus c_1 c_2,\; t \oplus (a_{T-1} \oplus c_1 c_2) c_3 \oplus a_{T-1} c_3) = (a_{T-1},\; t \oplus c_1 c_2 c_3)$ for every $a_{T-1} \in \{0, 1\}$.

- For $j = 1$: $F_1$ toggles $q$ iff $I_1 = 00$, which is $(X_{I_{1,1}} \otimes X_{I_{1,2}} \otimes I_q)\, \mathrm{CCX}(I_{1,1}, I_{1,2} \to q)\, (X_{I_{1,1}} \otimes X_{I_{1,2}} \otimes I_q)$ ($0$ ancillas).
- For $j \ge 2$: set $r := j - 1 \ge 1$ and define the predicates $f_k := [I_{k+1} \neq 00]$ for $k = 0, \dots, r - 1$ and $f_r := [I_j = 00]$. We use the $r$ dirty ancillas $a_0, \dots, a_{r-1}$ (disjoint from $a_{T-1}$ since $r - 1 = j - 2 \le T - 2 < T - 1$). Note that each elementary toggle is exact in $O(1)$ gates using $a_{T-1}$:
  - $a_0 \leftarrow a_0 \oplus f_0$: $X_{a_0}$ followed by $\mathrm{CCX}(\neg I_{1,1}, \neg I_{1,2} \to a_0)$;
  - $a_k \leftarrow a_k \oplus (a_{k-1} f_k)$ ($1 \le k \le r-1$): since $a_{k-1} [I_{k+1} \neq 00] = a_{k-1} \oplus (a_{k-1} [I_{k+1} = 00])$, this is $\mathrm{CNOT}(a_{k-1} \to a_k)$ followed by $\mathrm{C}^3\text{-}X(a_{k-1}, \neg I_{k+1,1}, \neg I_{k+1,2} \to a_k)$;
  - $W_{\mathrm{tgt}}: q \leftarrow q \oplus (a_{r-1} f_r)$: one $\mathrm{C}^3\text{-}X(a_{r-1}, \neg I_{j,1}, \neg I_{j,2} \to q)$.

  Let $U_\downarrow$ execute $a_k \leftarrow a_k \oplus (a_{k-1} f_k)$ for $k = r - 1$ down to $1$ followed by $a_0 \leftarrow a_0 \oplus f_0$, and let $U_\uparrow$ execute $a_k \leftarrow a_k \oplus (a_{k-1} f_k)$ for $k = 1$ up to $r - 1$. By induction on $k = 0, \dots, r - 1$, $U_\uparrow U_\downarrow$ maps every basis state $(a_0, \dots, a_{r-1})$ to $(a_0 \oplus f_0,\; a_1 \oplus f_0 f_1,\; \dots,\; a_{r-1} \oplus f_0 \cdots f_{r-1})$: for $k = 0$, $a_0$ becomes $a_0 \oplus f_0$; for $k \ge 1$, $U_\downarrow$ first maps $a_k \mapsto a_k \oplus a_{k-1} f_k$ using the original $a_{k-1}$, and $U_\uparrow$ subsequently XORs $(a_{k-1} \oplus f_0 \cdots f_{k-1}) f_k$, cancelling $a_{k-1} f_k$ and leaving $a_k \oplus f_0 \cdots f_k$. Since $U_\uparrow U_\downarrow$ XORs a bit-vector depending only on $I_1 \dots I_r$ into $(a_0, \dots, a_{r-1})$, it is an involution: $(U_\uparrow U_\downarrow)^2 = I$. Therefore
  $$F_j := (U_\uparrow U_\downarrow)\, W_{\mathrm{tgt}}\, (U_\uparrow U_\downarrow)\, W_{\mathrm{tgt}}$$
  restores $(a_0, \dots, a_{r-1})$ identically and maps $q$ to
  $$q \oplus (a_{r-1} f_r) \oplus \big((a_{r-1} \oplus f_0 \cdots f_{r-1}) f_r\big) = q \oplus f_0 f_1 \cdots f_{r-1} f_r = q \oplus \big(P_j^{(<)} \land [I_j = 00]\big).$$

Each $F_j$ uses $O(j)$ gates, so $\widetilde{U}_{A,j}$ and $\widetilde{U}_{A,j}^\dagger$ together use $O(j)$ gates. Reversing $V_j$ to form $V_j^\dagger$ replaces each $T$ gate by $T^\dagger = T^7$ ($7$ gates over $\{H, T, \mathrm{CNOT}\}$, or $1$ gate over $\{H, T, T^\dagger, \mathrm{CNOT}\}$), so $|V_j^\dagger| \le 7|V|$ over $\{H, T, \mathrm{CNOT}\}$ (and $|V_j^\dagger| = |V|$ over $\{H, T, T^\dagger, \mathrm{CNOT}\}$). Hence each $U_{B,j} = (I_q \otimes V_j^\dagger)\,\mathrm{CNOT}_{\mathrm{out}_j \to q}\,(I_q \otimes V_j)$ uses at most $8|V| + 1$ gates over $\{H, T, \mathrm{CNOT}\}$ (or $2|V| + 1$ over $\{H, T, T^\dagger, \mathrm{CNOT}\}$), and $W_j$ invokes $U_{B,j} = U_{B,j}^\dagger$ twice (at most $16|V| + 2$ gates per block over $\{H, T, \mathrm{CNOT}\}$, or $4|V| + 2$ over $\{H, T, T^\dagger, \mathrm{CNOT}\}$). Summing over $j = 1, \dots, T$ (plus the two outer $H_q$ gates) gives at most $16T |V| + O(T^2)$ elementary $\{H, T, \mathrm{CNOT}\}$ gates in total (or $4T |V| + O(T^2)$ gates over $\{H, T, T^\dagger, \mathrm{CNOT}\}$). Because the gate sequence is indexed purely by counters $j \le T$ and $k \le j$, it is constructible in deterministic logarithmic space from $(V, 1^T)$. $\blacksquare$

---

## 3. Exact Analysis: Projection Rounding, Commutator Identity, and Mixed-State Hybrid Bound

### 3.1. Projection Commutator Rounding

**Lemma 2 (Frobenius Projection Rounding).**
*Let $\Pi_0, \Pi_1$ be orthogonal projections on $\mathbb{C}^N$ with $\mathrm{rank}(\Pi_0) = d$, and let $\varepsilon \in [0, 1]$.*
1. *If $\mathrm{Tr}(\Pi_0 \Pi_1) \le d \varepsilon$, then there exists an orthogonal projection $\widetilde{\Pi}_1$ on $\mathbb{C}^N$ commuting with $\Pi_0$ such that $\Pi_0 \widetilde{\Pi}_1 = 0$ and*
   $$\|\Pi_1 - \widetilde{\Pi}_1\|_F \;\le\; \sqrt{3 d \varepsilon} \;\le\; 2 \sqrt{d \varepsilon}.$$
   *Moreover, if $\varepsilon = 0$, then $\Pi_1 = \widetilde{\Pi}_1$ identically (so $\Pi_0 \Pi_1 = 0$ and $[\Pi_0, \Pi_1] = 0$).*
2. *If $\mathrm{Tr}(\Pi_0 (I_N - \Pi_1)) \le d \varepsilon$, then there exists an orthogonal projection $\widetilde{\Pi}_1$ on $\mathbb{C}^N$ commuting with $\Pi_0$ such that $\Pi_0 \widetilde{\Pi}_1 = \Pi_0$ and*
   $$\|\Pi_1 - \widetilde{\Pi}_1\|_F \;\le\; \sqrt{3 d \varepsilon} \;\le\; 2 \sqrt{d \varepsilon}.$$
   *Moreover, if $\varepsilon = 0$, then $\Pi_1 = \widetilde{\Pi}_1$ identically (so $\Pi_0 \Pi_1 = \Pi_0$ and $[\Pi_0, \Pi_1] = 0$).*

*Proof.* For (1), decompose $\mathbb{C}^N = \mathcal{H}_0 \oplus \mathcal{H}_\perp$ where $\mathcal{H}_0 = \mathrm{im}(\Pi_0)$ and $\mathcal{H}_\perp = \mathrm{im}(I_N - \Pi_0)$, and write $\Pi_1$ in block form
$$\Pi_1 = \begin{pmatrix} A & B \\ B^\dagger & M \end{pmatrix}.$$
Since $\Pi_1$ is an orthogonal projection, $\Pi_1^\dagger = \Pi_1$ and $\Pi_1^2 = \Pi_1$, which give $0 \le A \le I_{\mathcal{H}_0}$, $0 \le M \le I_{\mathcal{H}_\perp}$, and the two block equations
$$A^2 + B B^\dagger = A, \qquad B^\dagger B + M^2 = M.$$
From the first equation, $\|A\|_F^2 + \|B\|_F^2 = \mathrm{Tr}(A^2) + \mathrm{Tr}(B B^\dagger) = \mathrm{Tr}(A) = \mathrm{Tr}(\Pi_0 \Pi_1) \le d \varepsilon$, and $\|B^\dagger\|_F^2 = \|B\|_F^2 = \mathrm{Tr}(A - A^2) \le \mathrm{Tr}(A) \le d \varepsilon$. From the second equation, $\mathrm{Tr}(M - M^2) = \mathrm{Tr}(B^\dagger B) = \|B\|_F^2 \le d \varepsilon$.

Let $M = \sum_{i} \lambda_i |v_i\rangle\langle v_i|$ be a spectral decomposition of the Hermitian operator $M$ on $\mathcal{H}_\perp$ ($\lambda_i \in [0, 1]$), and define the orthogonal projection $\widetilde{M} := \sum_{i : \lambda_i \ge 1/2} |v_i\rangle\langle v_i|$ on $\mathcal{H}_\perp$. For every $\lambda \in [0, 1]$:
- if $\lambda \in [0, 1/2)$, then $(\lambda - 0)^2 = \lambda^2 \le \lambda(1 - \lambda)$;
- if $\lambda \in [1/2, 1]$, then $(\lambda - 1)^2 = (1 - \lambda)^2 \le \lambda(1 - \lambda)$.

Hence $\|M - \widetilde{M}\|_F^2 = \sum_i (\lambda_i - \mathbf{1}_{\lambda_i \ge 1/2})^2 \le \sum_i \lambda_i(1 - \lambda_i) = \mathrm{Tr}(M - M^2) \le d \varepsilon$. Setting $\widetilde{\Pi}_1 := 0 \oplus \widetilde{M}$ yields an orthogonal projection commuting with $\Pi_0$ with $\Pi_0 \widetilde{\Pi}_1 = 0$ and
$$\|\Pi_1 - \widetilde{\Pi}_1\|_F^2 = \big(\|A\|_F^2 + \|B\|_F^2\big) + \|B^\dagger\|_F^2 + \|M - \widetilde{M}\|_F^2 \le d\varepsilon + d\varepsilon + d\varepsilon = 3 d \varepsilon \le 4 d \varepsilon.$$
When $\varepsilon = 0$, $\|\Pi_1 - \widetilde{\Pi}_1\|_F^2 = 0$, so $\Pi_1 = \widetilde{\Pi}_1$ identically.

For (2), apply (1) to the complementary orthogonal projection $\Pi_1' := I_N - \Pi_1$ (which satisfies $\mathrm{Tr}(\Pi_0 \Pi_1') \le d\varepsilon$) to obtain $\widetilde{\Pi}_1' = 0 \oplus \widetilde{M}'$ with $\|\Pi_1' - \widetilde{\Pi}_1'\|_F \le \sqrt{3 d \varepsilon}$, and set $\widetilde{\Pi}_1 := I_N - \widetilde{\Pi}_1' = \Pi_0 \oplus (I_{\mathcal{H}_\perp} - \widetilde{M}')$. Then $\widetilde{\Pi}_1$ is an orthogonal projection commuting with $\Pi_0$ satisfying $\Pi_0 \widetilde{\Pi}_1 = \Pi_0$ and $\|\Pi_1 - \widetilde{\Pi}_1\|_F = \|\Pi_1' - \widetilde{\Pi}_1'\|_F \le \sqrt{3 d \varepsilon} \le 2\sqrt{d\varepsilon}$. $\blacksquare$

### 3.2. Ideal Commutator Action & Single-Step Mixed-State Trace-Distance Bound

Fix either Case (1) ($p_{\mathrm{rej}}(V) \le \varepsilon$, so $\mathrm{Tr}(\Pi_{0,j} \Pi_{1,j}) = d \cdot p_{\mathrm{rej}}(V) \le d\varepsilon$) or Case (2) ($p_{\mathrm{acc}}(V) \le \varepsilon$, so $\mathrm{Tr}(\Pi_{0,j}(I_N - \Pi_{1,j})) = d \cdot p_{\mathrm{acc}}(V) \le d\varepsilon$). Let $\widetilde{\Pi}_{1,j}$ be the commuting projection from Lemma 2, and define the ideal operators:
$$\widehat{U}_{B,j} := \widetilde{\Pi}_{1,j} \otimes X_q + (I_N - \widetilde{\Pi}_{1,j}) \otimes I_q, \qquad \widehat{W}_j := \widetilde{U}_{A,j}\, \widehat{U}_{B,j}\, \widetilde{U}_{A,j}^\dagger\, \widehat{U}_{B,j}^\dagger.$$
Also define the uncontrolled block commutators $K_j := U_{A,j} U_{B,j} U_{A,j}^\dagger U_{B,j}^\dagger$ and $\widetilde{K}_j := U_{A,j} \widehat{U}_{B,j} U_{A,j}^\dagger \widehat{U}_{B,j}^\dagger$ on $(q, B_j)$, where $U_{A,j} := \Pi_{0,j} \otimes A_q + (I_N - \Pi_{0,j}) \otimes I_q$.

**Lemma 3 (Ideal Action and Single-Step Mixed-State Error).**
1. *(Controlled-commutator factorization)* Since $P_j^{(<)}$ acts on $I_1 \dots I_{j-1}$ (disjoint from $q, B_j$) and commutes with $U_{A,j}, U_{B,j}, \widehat{U}_{B,j}$:
   - on $\mathrm{im}(I - P_j^{(<)})$, $\widetilde{U}_{A,j} = I$, so $W_j = I \cdot U_{B,j} \cdot I \cdot U_{B,j}^\dagger = I$ and $\widehat{W}_j = I \cdot \widehat{U}_{B,j} \cdot I \cdot \widehat{U}_{B,j}^\dagger = I$;
   - on $\mathrm{im}(P_j^{(<)})$, $W_j = K_j$ and $\widehat{W}_j = \widetilde{K}_j$.
   Hence $W_j - \widehat{W}_j = P_j^{(<)} \otimes (K_j - \widetilde{K}_j)_{q, B_j}$ (tensored with $I$ on all remaining qubits).
2. *(Exact ideal commutator action)*
   - In Case (1) ($\Pi_{0,j} \widetilde{\Pi}_{1,j} = 0$, $[\Pi_{0,j}, \widetilde{\Pi}_{1,j}] = 0$): $\widetilde{K}_j = I_{2N}$ on all of $(q, B_j)$, so $\widehat{W}_j = I$ identically.
   - In Case (2) ($\Pi_{0,j} \widetilde{\Pi}_{1,j} = \Pi_{0,j}$, $[\Pi_{0,j}, \widetilde{\Pi}_{1,j}] = 0$): on $\mathrm{im}(\Pi_{0,j})$, $U_{A,j} = A_q$ and $\widehat{U}_{B,j} = X_q$, so $\widetilde{K}_j = A_q X_q A_q^\dagger X_q = -i Z_q$; on $\mathrm{im}(I_N - \Pi_{0,j})$, $\widehat{U}_{B,j}$ preserves $\mathrm{im}(I_N - \Pi_{0,j})$ where $U_{A,j} = I$, so $\widetilde{K}_j = I$. Thus
     $$\widetilde{K}_j = \Pi_{0,j} \otimes (-i Z_q) + (I_N - \Pi_{0,j}) \otimes I_q.$$
3. *(Mixed-state trace-distance bound)* For every density matrix $\tau$ on $\mathcal{H}_{\mathrm{rest}}$ (all qubits except $B_j$),
   $$\left\| W_j \left(\tau \otimes \frac{I_N}{N}\right) W_j^\dagger - \widehat{W}_j \left(\tau \otimes \frac{I_N}{N}\right) \widehat{W}_j^\dagger \right\|_1 \;\le\; 8 \sqrt{\varepsilon}.$$

*Proof.* Parts (1) and (2) follow immediately from $A X A^\dagger X = \mathrm{diag}(e^{-i\pi/4}, e^{i\pi/4})^2 = \mathrm{diag}(-i, i) = -i Z$ and the fact that $[\Pi_{0,j}, \widetilde{\Pi}_{1,j}] = 0$ implies $\widehat{U}_{B,j}$ preserves both $\mathrm{im}(\Pi_{0,j}) \otimes \mathbb{C}^2$ and $\mathrm{im}(I_N - \Pi_{0,j}) \otimes \mathbb{C}^2$.

For (3), first observe that $U_{B,j} - \widehat{U}_{B,j} = (\Pi_{1,j} - \widetilde{\Pi}_{1,j}) \otimes (X_q - I_q)$. Since $\|X_q - I_q\|_F = \sqrt{1+1+1+1} = 2$, Lemma 2 gives
$$\|U_{B,j} - \widehat{U}_{B,j}\|_F = 2 \|\Pi_{1,j} - \widetilde{\Pi}_{1,j}\|_F \le 4\sqrt{d\varepsilon}.$$
By the telescoping identity $K_j - \widetilde{K}_j = U_{A,j}(U_{B,j} - \widehat{U}_{B,j})U_{A,j}^\dagger U_{B,j}^\dagger + U_{A,j}\widehat{U}_{B,j} U_{A,j}^\dagger (U_{B,j}^\dagger - \widehat{U}_{B,j}^\dagger)$ and unitary invariance of $\|\cdot\|_F$,
$$\|K_j - \widetilde{K}_j\|_F \le 2 \|U_{B,j} - \widehat{U}_{B,j}\|_F \le 8\sqrt{d\varepsilon}.$$

Next, by the spectral decomposition of $\tau$ and convexity of $\|\cdot\|_1$, it suffices to prove (3) for a pure state $\tau = |\phi\rangle\langle\phi|$ on $\mathcal{H}_{\mathrm{rest}}$. Recall that for any two unit vectors $|u\rangle, |v\rangle$, $\||u\rangle\langle u| - |v\rangle\langle v|\|_1 = 2\sqrt{1 - |\langle u|v\rangle|^2} \le 2\||u\rangle - |v\rangle\|_2$ (since for $t = |\langle u|v\rangle| \in [0, 1]$, $\||u\rangle - |v\rangle\|_2^2 = 2 - 2\operatorname{Re}\langle u|v\rangle \ge 2(1 - t) = (1 - t^2) + (1 - t)^2 \ge 1 - t^2$). Expanding $I_N / N = \frac{1}{N} \sum_{z=0}^{N-1} |z\rangle\langle z|$ on $B_j$ and applying the triangle inequality and Cauchy–Schwarz gives:
$$\left\| W_j \left(|\phi\rangle\langle\phi| \otimes \frac{I_N}{N}\right) W_j^\dagger - \widehat{W}_j \left(|\phi\rangle\langle\phi| \otimes \frac{I_N}{N}\right) \widehat{W}_j^\dagger \right\|_1 \le \frac{2}{N} \sum_{z=0}^{N-1} \big\| (W_j - \widehat{W}_j) |\phi\rangle |z\rangle \big\|_2 \le 2 \sqrt{\frac{1}{N} \sum_{z=0}^{N-1} \big\| (W_j - \widehat{W}_j) |\phi\rangle |z\rangle \big\|_2^2}.$$
Let $\mathcal{H}_{\mathrm{other}}$ denote all qubits in $\mathcal{H}_{\mathrm{rest}}$ other than $q$, and choose an orthonormal basis $\{|e_\mu\rangle\}$ of $\mathcal{H}_{\mathrm{other}}$ that diagonalizes $P_j^{(<)}$. Write $|\phi\rangle = \sum_\mu \alpha_\mu |e_\mu\rangle |\chi_\mu\rangle_q$ with $\sum_\mu |\alpha_\mu|^2 = 1$ and $\||\chi_\mu\rangle_q\|_2 = 1$. Using part (1), $W_j - \widehat{W}_j = P_j^{(<)} \otimes (K_j - \widetilde{K}_j)_{q, B_j}$ preserves $\{|e_\mu\rangle\}$, so by orthogonality of $\{|e_\mu\rangle\}$:
$$\sum_{z=0}^{N-1} \big\| (W_j - \widehat{W}_j) |\phi\rangle |z\rangle \big\|_2^2 = \sum_{\mu : P_j^{(<)} |e_\mu\rangle = |e_\mu\rangle} |\alpha_\mu|^2 \sum_{z=0}^{N-1} \big\| (K_j - \widetilde{K}_j) |\chi_\mu\rangle_q |z\rangle_{B_j} \big\|_2^2.$$
For every unit vector $|\chi\rangle_q \in \mathbb{C}^2$, extending $\{|\chi\rangle_q\}$ to an orthonormal basis $\{|\chi\rangle_q, |\chi^\perp\rangle_q\}$ of $\mathbb{C}^2$ gives $\sum_{z=0}^{N-1} \|(K_j - \widetilde{K}_j) |\chi\rangle_q |z\rangle\|_2^2 \le \|K_j - \widetilde{K}_j\|_F^2$. Substituting into the sum above and recalling $N = 4d$ yields
$$\left\| W_j \left(\tau \otimes \frac{I_N}{N}\right) W_j^\dagger - \widehat{W}_j \left(\tau \otimes \frac{I_N}{N}\right) \widehat{W}_j^\dagger \right\|_1 \le \frac{2}{\sqrt{N}} \|K_j - \widetilde{K}_j\|_F \le \frac{2}{\sqrt{4d}} \cdot 8\sqrt{d\varepsilon} = 8\sqrt{\varepsilon}. \qquad \blacksquare$$

### 3.3. Proof of Theorem 2 (The $T$-Step Hybrid Argument)

Let $\rho_+ := (H_q \otimes I)\rho_0(H_q \otimes I) = |+\rangle\langle +|_q \otimes (I_N / N)^{\otimes T} \otimes (I_2 / 2)^{\otimes T}$. Define the $T + 1$ hybrid density matrices for $t = 0, 1, \dots, T$:
$$\eta_t := \big(W_T \cdots W_{t+1} \widehat{W}_t \cdots \widehat{W}_1\big)\, \rho_+\, \big(W_T \cdots W_{t+1} \widehat{W}_t \cdots \widehat{W}_1\big)^\dagger,$$
so $\eta_0$ is the real state right before the final $H_q$ and $\eta_T$ is the ideal state right before the final $H_q$.

For every $j \in \{1, \dots, T\}$, unitary invariance of $\|\cdot\|_1$ cancels $W_T \cdots W_{j+1}$, giving
$$\|\eta_{j-1} - \eta_j\|_1 = \big\| W_j \sigma_{j-1} W_j^\dagger - \widehat{W}_j \sigma_{j-1} \widehat{W}_j^\dagger \big\|_1, \qquad \sigma_{j-1} := (\widehat{W}_{j-1} \cdots \widehat{W}_1)\, \rho_+\, (\widehat{W}_{j-1} \cdots \widehat{W}_1)^\dagger.$$
Crucially, none of the ideal unitaries $\widehat{W}_1, \dots, \widehat{W}_{j-1}$ acts on block $B_j$ (recall $D_{\mathrm{anc}}$ is disjoint from $B_j$, and each $\widehat{W}_i$ touches only $q, B_1, \dots, B_i$). Therefore $\sigma_{j-1}$ is an **exact product state** $\tau_{j-1} \otimes (I_N / N)_{B_j}$ with $B_j$ still in the maximally mixed state $I_N / N$. Applying Lemma 3(3) at each step $j = 1, \dots, T$ and summing via the triangle inequality gives
$$\|\eta_0 - \eta_T\|_1 \le \sum_{j=1}^T \|\eta_{j-1} - \eta_j\|_1 \le 8 T \sqrt{\varepsilon}.$$
Since applying the final $H_q$ is unitary and measuring $q$ in $\{|0\rangle, |1\rangle\}$ is a projection $\Pi_{\mathrm{acc}} := |0\rangle\langle 0|_q \otimes I$, the standard trace-distance bound $|\mathrm{Tr}(\Pi_{\mathrm{acc}}(\rho - \sigma))| \le \frac{1}{2}\|\rho - \sigma\|_1$ (for density matrices $\rho, \sigma$) yields
$$\Big| p_{\mathrm{acc}}^{(1)}\big(C_T(V)\big) - \mathrm{Tr}\!\left((|+\rangle\langle +|_q \otimes I)\, \eta_T\right) \Big| \le \frac{1}{2}\|\eta_0 - \eta_T\|_1 \le 4 T \sqrt{\varepsilon}.$$

Finally, evaluate $\mathrm{Tr}((|+\rangle\langle +|_q \otimes I) \eta_T)$ in both cases using Lemma 3(2):
- **Case (1) ($p_{\mathrm{rej}}(V) \le \varepsilon$):** Every $\widehat{W}_j = I$, so $\eta_T = \rho_+$ and $\mathrm{Tr}((|+\rangle\langle +|_q \otimes I) \eta_T) = 1$. Hence $p_{\mathrm{acc}}^{(1)}(C_T(V)) \ge 1 - 4 T \sqrt{\varepsilon}$. Moreover, if $p_{\mathrm{rej}}(V) = 0$, Lemma 2(1) gives $\Pi_{1,j} = \widetilde{\Pi}_{1,j}$ identically, so $W_j = \widehat{W}_j = I$ for all $j$, $\eta_0 = \eta_T = \rho_+$, and $p_{\mathrm{acc}}^{(1)}(C_T(V)) = 1$ identically.
- **Case (2) ($p_{\mathrm{acc}}(V) \le \varepsilon$):** Every $\widehat{W}_j$ is diagonal in the computational basis of the indicator registers $(I_1, \dots, I_T)$: on any basis tuple $(I_1, \dots, I_T) \in (\{0,1\}^2)^T$, $\widehat{W}_j$ applies $-i Z_q$ to $q$ iff $I_1, \dots, I_{j-1} \neq 00$ and $I_j = 00$, and applies $I_q$ otherwise (never altering $(I_1, \dots, I_T)$!).
  - If $I_j \neq 00$ for all $j \in \{1, \dots, T\}$ (which occurs with exact probability $(3/4)^T$ under the uniform distribution on $(I_1, \dots, I_T)$), every $\widehat{W}_j$ acts as $I_q$, leaving $q$ in $|+\rangle_q$ (acceptance probability $1$).
  - Otherwise, there is a unique smallest index $j^* \in \{1, \dots, T\}$ with $I_{j^*} = 00$. Then $\widehat{W}_j = I_q$ for all $j < j^*$ (since $I_j \neq 00$), $\widehat{W}_{j^*}$ applies $-i Z_q$ mapping $|+\rangle_q \mapsto -i|-\rangle_q$ while preserving $I_{j^*} = 00$, and $\widehat{W}_j = I_q$ for all $j > j^*$ (since $P_j^{(<)} = 0$ once $I_{j^*} = 00$). Thus $q$ ends in $-i|-\rangle_q$ (orthogonal to $|+\rangle_q$, acceptance probability $0$).
  Hence $\mathrm{Tr}((|+\rangle\langle +|_q \otimes I) \eta_T) = (3/4)^T$, and therefore $p_{\mathrm{acc}}^{(1)}(C_T(V)) \le (3/4)^T + 4 T \sqrt{\varepsilon}$.

The symmetric statement for $C'_T(V) = (X_q \otimes I) C_T((X_{\mathrm{out}} \otimes I) V)$ holds because replacing $V$ by $(X_{\mathrm{out}} \otimes I) V$ swaps $p_{\mathrm{acc}}(V) \leftrightarrow p_{\mathrm{rej}}(V)$, and the final $X_q$ replaces $p_{\mathrm{acc}}^{(1)}$ by $1 - p_{\mathrm{acc}}^{(1)}$. This completes the proof of Theorem 2 (and hence Theorem 1). $\blacksquare$

---

## 4. Exact Algebraic Verification (`verify.py`)

The accompanying pure-stdlib, zero-float, zero-division, zero-exponentiation script `verify.py` (passes `.venv/bin/python -B -W error -u targets/fujii-1509.07276-dqc1-one-clean-qubit/verify.py` with exit code `0`, `PASS`, `AST_BAD: []` in ~2.5s) independently verifies all building blocks in the exact cyclotomic field $\mathbb{Q}(\zeta_8)$ (`fractions.Fraction` 4-tuples):
1. Exact $\{H, T, \mathrm{CNOT}\}$ identities $T X T^\dagger X = A = e^{-i(\pi/4)Z}$, $A X A^\dagger X = -i Z$, the $S$-free $15$-gate $\{H, T, T^\dagger, \mathrm{CNOT}\}$ Toffoli $\mathrm{CCX}$ ($33$ gates over $\{H, T, \mathrm{CNOT}\}$ via $T^\dagger = T^7$; all $8$ basis states), and the $4$-Toffoli Barenco $\mathrm{C}^3\text{-}X$ with $1$ dirty ancilla (all $32$ basis states).
2. Exhaustive verification of the Barenco dirty-ancilla V-ladder $F_j$ across all $2^{3j}$ computational basis states for $j = 1, \dots, 5$ (up to $32{,}768$ states), confirming exact target flip and exact restoration of all dirty ancillas.
3. Exact 7-qubit ($T = 2$, $\dim = 128$) mixed-state simulation of $C_2(V)$ and $C'_2(V)$ over $\mathbb{Q}(\zeta_8)$ on concrete unitaries $V$: exact $p_{\mathrm{acc}}^{(1)} = 1$ (perfect completeness with non-trivial $\mathcal{H}_\perp$), exact $p_{\mathrm{acc}}^{(1)} = 0$ (perfect soundness with non-trivial $\mathcal{H}_\perp$), and genuinely non-commuting $[\Pi_0, \Pi_1] \neq 0$ Pythagorean Givens unitaries ($\varepsilon = (100/2501)^2$), directly confirming Lemma 2 ($\|\Pi_1 - \widetilde{\Pi}_1\|_F^2 \le 3 d \varepsilon$), Lemma 3 ($\|K - \widetilde{K}\|_F^2 \le 64 d \varepsilon$), and Theorem 2's exact acceptance bounds.
4. Exact pure-integer parameter bounds $(3/4)^T < 2^{-(p+1)}$ and $(4T)^2 2^{-q} \le 2^{-2(p+1)}$ for all $p \in \{1, \dots, 200\}$.
