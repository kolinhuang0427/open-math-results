# Exact $O(1)$-Depth $O(n\log n)$-Size Quantum Circuits for $\mathrm{TH}_n^t$ and $\mathrm{CO}_n$

## 1. Exact Statement, Model, and Main Results

### 1.1 Verbatim Problem Statement

From Yasuhiro Takahashi and Seiichiro Tani, *"Collapse of the Hierarchy of Constant-Depth Exact Quantum Circuits"*, `arXiv:1112.6063v2` (`ccc1307-quant.tex`, 4 Sep 2012; published in *CCC 2013*, pp. 168–178, and *Computational Complexity* 25(4):849–881, 2016, `doi:10.1007/s00037-016-0140-0`), Section 6 ("Open Problems", lines 942–953):

> **Open Problem 2.** *"Does there exist an $O(1)$-depth $O(n\log n)$-size exact quantum circuit for $\mathrm{TH}_n^t$ for any $1 \leq t \leq n$?"*

### 1.2 Circuit Model (`ccc1307-quant.tex` §2.1, lines 294–361, 628–638)

We follow Takahashi and Tani's exact model verbatim:
- **Elementary gates:** Arbitrary one-qubit unitary gates $U(2)$, $\mathrm{CNOT}$ gates, and unbounded fan-out gates
  $$\mathrm{FO}_k : |y\rangle \bigotimes_{j=0}^{k-1} |x_j\rangle \longmapsto |y\rangle \bigotimes_{j=0}^{k-1} |x_j \oplus y\rangle \qquad (k \ge 1,\; y, x_j \in \{0,1\}),$$
  where $\mathrm{FO}_1 = \mathrm{CNOT}$. No restriction to a bounded set of distinct one-qubit gates is imposed in the exact setting (`ccc1307-quant.tex` lines 354–359; indeed, Takahashi and Tani themselves employ non-dyadic $U(2)$ rotations for one-step exact amplitude amplification in §5 / Appendix A.6, lines 1486–1493).
- **Size and depth:** The *size* of an elementary gate is the number of qubits it acts on ($1$ for any $U(2)$ gate, $2$ for $\mathrm{CNOT}$, and $k+1$ for $\mathrm{FO}_k$). The *size* of a circuit is the sum of the sizes of its elementary gates. The *depth* is the number of parallel layers of elementary gates acting on pairwise disjoint subsets of qubits.
- **Exactness and clean ancillas:** For $x = x_0 \cdots x_{n-1} \in \{0,1\}^n$ with Hamming weight $|x| = \sum_{j=0}^{n-1} x_j$ and $m := \lceil \log_2(n+1) \rceil$, writing $|x| = \sum_{j=0}^{m-1} s_j 2^j$ ($s_j \in \{0,1\}$), the exact quantum counting operation $\mathrm{CO}_n$ and threshold operation $\mathrm{TH}_n^t$ ($1 \le t \le n$) are the unitary maps
  $$\mathrm{CO}_n : |x\rangle |z_0 \cdots z_{m-1}\rangle |0^A\rangle \longmapsto |x\rangle |z_0 \oplus s_0, \dots, z_{m-1} \oplus s_{m-1}\rangle |0^A\rangle,$$
  $$\mathrm{TH}_n^t : |x\rangle |z\rangle |0^A\rangle \longmapsto |x\rangle |z \oplus \mathbf{1}[|x| \ge t]\rangle |0^A\rangle,$$
  extended by linearity to arbitrary input superpositions, with **zero intermediate measurements**, **exact $+1$ relative phase** on every computational basis state, and **every ancillary qubit cleanly restored to $|0\rangle$**.

### 1.3 Main Theorem and Corollary

**Theorem 1 (Affirmative Resolution of Takahashi–Tani Open Problem 2 and $O(n\log n)$ Exact Counting).**
*There exist absolute integer constants $D_{\mathrm{CO}}, D_{\mathrm{TH}}$ (explicitly $D_{\mathrm{CO}} \le 4641$ and $D_{\mathrm{TH}} \le 4728$) and an absolute constant $C > 0$ such that for every integer $n \ge 1$ and every $1 \le t \le n$, there exist logspace-uniform, measurement-free, clean-ancilla exact quantum circuits over $\{U(2), \mathrm{CNOT}, \mathrm{FO}\}$ computing:*
1. *$\mathrm{CO}_n$ in depth $\le D_{\mathrm{CO}} = O(1)$ and size $\le C n \max(1, \log_2 n)$ (i.e., $O(n\log n)$ for all $n \ge 2$, and depth $1$, size $2$ for $n = 1$);*
2. *$\mathrm{TH}_n^t$ in depth $\le D_{\mathrm{TH}} = O(1)$ and size $\le C n \max(1, \log_2 n)$ uniformly over all $1 \le t \le n$.*

In particular, the answer to Takahashi–Tani Open Problem 2 is **YES**.

**Corollary 2 (Improved $\mathsf{QTC}^0_f$-to-$\mathsf{QNC}^0_f$ Size Simulation).**
*Every $\mathsf{QTC}^0_f$ circuit of depth $d = O(1)$ and size $s(n) \ge 2$ on $n$ qubits is simulated exactly by a $\mathsf{QNC}^0_f$ circuit of depth $O(1)$ and size $O(s(n)\log s(n))$, improving the $O(s(n)\sqrt{s(n)\log n})$ bound of Takahashi and Tani (§1, lines 184–195).*

*Proof of Corollary 2.* Replace each threshold gate $\mathrm{TH}_k^t$ (of size $k+1$) in each of the $d$ layers in parallel by the circuit of Theorem 1 (depth $\le D_{\mathrm{TH}}$, size $\le C k \max(1, \log_2 k) \le C k \log_2 s(n)$). Since $\sum k \le s(n)$, total depth is $\le d D_{\mathrm{TH}} = O(1)$ and total size is $O(s(n)\log s(n))$. $\square$

---

## 2. Self-Contained Elementary Primitives

Throughout, all logarithms $\log_2$ are base $2$, and $Z(\theta) := \mathrm{diag}(1, e^{i\theta})$, $R_y(2\alpha) := \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}$. We adopt the universal **compute–copy–uncompute principle**:

**Observation 2.1 (Phase-Free Clean Uncomputation).**
*Let $W$ be a unitary circuit on input register $I$, workspace $W_0$, and flag register $F$ such that for every computational basis state $|x\rangle_I$,*
$$W \bigl(|x\rangle_I |0\rangle_{W_0} |0\rangle_F\bigr) = e^{i\gamma(x)} |x\rangle_I |\Phi(x)\rangle_{W_0} |f(x)\rangle_F$$
*for some normalized state $|\Phi(x)\rangle_{W_0}$, classical bitstring $f(x) \in \{0,1\}^k$, and real phase $\gamma(x)$. Let $C_{\mathrm{copy}} := \bigotimes_{r=0}^{k-1} \mathrm{CNOT}_{F_r \to Z_r}$ XOR $F$ into a target register $Z$. Then $(W^\dagger \otimes I_Z)(I_{IW_0} \otimes C_{\mathrm{copy}})(W \otimes I_Z)$ maps*
$$|x\rangle_I |z\rangle_Z |0\rangle_{W_0} |0\rangle_F \longmapsto +1 \cdot |x\rangle_I |z \oplus f(x)\rangle_Z |0\rangle_{W_0} |0\rangle_F$$
*with exact $+1$ relative phase for every $(x, z)$, and hence implements $|x\rangle |z\rangle \mapsto |x\rangle |z \oplus f(x)\rangle$ cleanly on every superposition by linearity.*

*Proof.* Because $C_{\mathrm{copy}}$ acts as $|f(x)\rangle_F |z\rangle_Z \mapsto |f(x)\rangle_F |z \oplus f(x)\rangle_Z$ independently of $W_0$, the state after $C_{\mathrm{copy}}$ is $\bigl(W |x\rangle_I |0\rangle_{W_0} |0\rangle_F\bigr) \otimes |z \oplus f(x)\rangle_Z$. Applying $W^\dagger$ cancels $W$ identically, including the phase $e^{i\gamma(x)}$, yielding $|x\rangle_I |0\rangle_{W_0} |0\rangle_F |z \oplus f(x)\rangle_Z$. $\square$

### Lemma 2.2 (Elementary Gates: $\mathrm{CP}(\theta)$, $\mathrm{PA}_k$, and Parallel Phase-State Preparation)

1. **Controlled-phase $\mathrm{CP}(\theta) : |a, b\rangle \mapsto e^{i\theta a b} |a, b\rangle$:**
   $$\mathrm{CP}(\theta) = \mathrm{CNOT}_{1\to 2} \cdot \bigl(I \otimes Z(-\theta/2)\bigr) \cdot \mathrm{CNOT}_{1\to 2} \cdot \bigl(Z(\theta/2) \otimes Z(\theta/2)\bigr)$$
   has **exact depth $4$**, **exact size $7$**, and **$0$ ancillas**.
2. **Parity $\mathrm{PA}_k : |x_0 \cdots x_{k-1}\rangle |z\rangle \mapsto |x_0 \cdots x_{k-1}\rangle |z \oplus \bigoplus_{j=0}^{k-1} x_j\rangle$ ($k \ge 1$):**
   For $k=1$, $\mathrm{PA}_1 = \mathrm{CNOT}_{x_0 \to z}$ (depth $1$, size $2$). For $k \ge 2$, $\mathrm{PA}_k = H^{\otimes (k+1)} \cdot \mathrm{FO}_{z \to x_0,\dots,x_{k-1}} \cdot H^{\otimes (k+1)}$ has **exact depth $3$**, **exact size $3(k+1)$**, and **$0$ ancillas**. (For $k=0$, $\mathrm{PA}_0 = I$, depth $0$, size $0$.)
3. **Parallel phase-state preparation $\mathsf{PhasePrep}(d, R; \theta_1, \dots, \theta_R)$:**
   Given $|x_0 \cdots x_{d-1}\rangle$ ($d \ge 1$) and real angles $\theta_1, \dots, \theta_R$ ($R \ge 1$), there is a clean unitary circuit of **depth $\le 7$** and **size $\le 11 R d + R$** preparing
   $$|x\rangle \otimes \bigotimes_{r=1}^{R} \frac{|0\rangle + e^{i\theta_r |x|}|1\rangle}{\sqrt{2}}$$
   with all temporary ancillas restored identically to $|0\rangle$.

*Proof.*
(1) Evaluating the four layers on $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ gives phases $1$, $e^{i\theta/2} e^{-i\theta/2} = 1$, $e^{i\theta/2} e^{-i\theta/2} = 1$, and $e^{i\theta}$, respectively, leaving basis labels unchanged.
(2) On basis state $|x\rangle |z\rangle$, $H^{\otimes (k+1)}$ produces $2^{-(k+1)/2} \sum_{u \in \{0,1\}^k, v \in \{0,1\}} (-1)^{x \cdot u + z v} |u\rangle |v\rangle$. Applying $\mathrm{FO}_{z \to x_0,\dots,x_{k-1}}$ maps $|u\rangle |v\rangle \mapsto |u \oplus v\mathbf{1}\rangle |v\rangle$; relabeling $u' = u \oplus v\mathbf{1}$ replaces the phase exponent by $x \cdot (u' \oplus v\mathbf{1}) + z v = x \cdot u' + (z \oplus \bigoplus_j x_j) v$. The final $H^{\otimes (k+1)}$ recovers $|x\rangle |z \oplus \bigoplus_j x_j\rangle$ with exact $+1$ phase.
(3) Allocate $d(R-1)$ copy ancillas $\{x_j^{(r)} : 0 \le j < d,\, 2 \le r \le R\}$ (identifying $x_j^{(1)} := x_j$) and $R d$ cat ancillas $\{a_{r, j} : 1 \le r \le R,\, 0 \le j < d\}$.
- Layer 1: If $R \ge 2$, apply $d$ parallel $\mathrm{FO}_{R-1}$ gates copying $x_j$ to $x_j^{(2)}, \dots, x_j^{(R)}$ (size $d R$); simultaneously apply $H$ to $a_{1,0}, \dots, a_{R,0}$ (size $R$).
- Layer 2: If $d \ge 2$, apply $R$ parallel $\mathrm{FO}_{d-1}$ gates from $a_{r,0}$ to $a_{r,1}, \dots, a_{r,d-1}$ (size $R d$), preparing $\bigotimes_{r=1}^R (|0^d\rangle + |1^d\rangle)/\sqrt{2}$.
- Layers 3–6: Apply $R d$ pairwise-disjoint $\mathrm{CP}(\theta_r)$ gates to $(x_j^{(r)}, a_{r,j})$ (depth $4$, size $7 R d$). Each cat register acquires phase $e^{i\theta_r \sum_{j=0}^{d-1} x_j} = e^{i\theta_r |x|}$ on $|1^d\rangle$.
- Layer 7: Simultaneously uncompute all $R$ cat fan-outs $\mathrm{FO}_{d-1}$ (restoring $a_{r,1}, \dots, a_{r,d-1}$ to $|0\rangle$ and leaving $|\varphi_r\rangle = (|0\rangle + e^{i\theta_r |x|}|1\rangle)/\sqrt{2}$ in $a_{r,0}$, size $R d$) and all $d$ input fan-outs $\mathrm{FO}_{R-1}$ (acting on disjoint qubits, restoring $x_j^{(2)}, \dots, x_j^{(R)}$ to $|0\rangle$, size $d R$).

Total depth is $\le 1 + 1 + 4 + 1 = 7$; total size is $\le 2 d R + R + 2 R d + 7 R d = 11 R d + R$. $\square$

### Lemma 2.3 (Clean Exact $\mathrm{OR}_d$, $\mathrm{NOR}_d$, and $\mathrm{AND}_d$ — Clean Version of TT11 Lemma 2 & Theorem 1)

For every integer $d \ge 1$, there exist clean-ancilla, measurement-free exact quantum circuits computing:
- $\mathrm{OR}_d$ in **depth $\le 37$** and **size $\le 30 d \lceil \log_2(d+1) \rceil + 52 d + 2$**;
- $\mathrm{NOR}_d$ in **depth $\le 38$** and **size $\le 30 d \lceil \log_2(d+1) \rceil + 52 d + 3$**;
- $\mathrm{AND}_d$ in **depth $\le 39$** and **size $\le 30 d \lceil \log_2(d+1) \rceil + 54 d + 3$**.

*Proof.*
For $d = 1$: $\mathrm{OR}_1 = \mathrm{AND}_1 = \mathrm{CNOT}$ (depth $1$, size $2$) and $\mathrm{NOR}_1 = (I \otimes X)\mathrm{CNOT}$ (depth $2$, size $3$).

**Step A (Clean exponential-size $\mathrm{OR}_m$ for $m \ge 2$).** By TT11 Lemma 1 (`ccc1307-quant.tex` lines 430–433, 1086–1110), for all $y \in \{0,1\}^m$,
$$\mathrm{OR}_m(y) = \frac{1}{2^{m-1}} \sum_{a \in \{0,1\}^m \setminus \{0^m\}} \mathrm{PA}_m^a(y).$$
Define the forward unitary $W_m$ on input $|y_0 \cdots y_{m-1}\rangle$ and ancillas $R_j$ ($2^{m-1}-1$ qubits per $j$), $S$ ($2^m - m - 1$ qubits indexed by $|a| \ge 2$), and $T$ ($2^m - 1$ qubits):
1. Layer 1: Fan out each $y_j$ into $R_j$ via $\mathrm{FO}_{2^{m-1}-1}$ (size $m 2^{m-1}$); simultaneously apply $H$ to $T_0$ (size $1$).
2. Layers 2–4: For every $a \in \{0,1\}^m$ with $|a| \ge 2$, compute $\mathrm{PA}_m^a(y)$ into $S_a$ using $\mathrm{PA}_{|a|}$ on disjoint dedicated copies from $\{R_j : a_j = 1\}$ (each $y_j$ participates in exactly $2^{m-1}-1$ strings $a$ with $a_j = 1$ and $|a| \ge 2$, matching $|R_j|$; depth $3$, size $\le 3 \sum_{|a|\ge 2} (|a|+1) \le 3(m+2) 2^{m-1}$). Simultaneously in Layer 2, apply $\mathrm{FO}_{2^m-2}$ on $T$ from $T_0$ (size $2^m - 1$) to prepare $(|0^{2^m-1}\rangle + |1^{2^m-1}\rangle)/\sqrt{2}$.
3. Layers 5–8: Apply $2^m - 1$ disjoint $\mathrm{CP}(\pi/2^{m-1})$ gates pairing $(y_0, \dots, y_{m-1}, S)$ with $T$ (depth $4$, size $7(2^m - 1)$), producing $(|0^{2^m-1}\rangle + (-1)^{\mathrm{OR}_m(y)} |1^{2^m-1}\rangle)/\sqrt{2}$ in $T$.
4. Layers 9–10: Apply $\mathrm{FO}_{2^m-2}$ on $T$ (size $2^m - 1$) and $H$ on $T_0$ (size $1$), leaving $|\mathrm{OR}_m(y)\rangle$ in $T_0$ and $|0^{2^m-2}\rangle$ in $T_{1..2^m-2}$.

Forward depth is $\le 10$ and forward size is $\le m 2^{m-1} + 3(m+2)2^{m-1} + 9(2^m - 1) + 2 \le (2m + 12) 2^m$. Applying $\mathrm{CNOT}_{T_0 \to z}$ and $W_m^\dagger$ yields clean $\mathrm{OR}_m$ by Observation 2.1 in **depth $\le 21$** and **size $\le (4m + 24) 2^m + 2$**.

**Step B (Clean $\mathrm{OR}_d$ for $d \ge 2$).** Let $m := \lceil \log_2(d+1) \rceil \ge 2$; note $2^{m-1} \le d < 2^m$, so $2^m \le 2d$ and $m \le d$.
1. Run $V_{\mathrm{red}} := (I_x \otimes H^{\otimes m}) \cdot \mathsf{PhasePrep}(d, m; \pi/2^0, \dots, \pi/2^{m-1})$ on input $|x\rangle$ to prepare the $m$-qubit state $|Q(x)\rangle := \bigotimes_{k=0}^{m-1} H|\varphi_k(x)\rangle$ (depth $\le 8$, size $\le 11 m d + 2m$).
2. Apply Step A's clean $\mathrm{OR}_m$ from $Q$ into target $|z\rangle$ (depth $\le 21$, size $\le (4m+24)2^m + 2 \le (8m+48)d + 2$).
   - If $x = 0^d$, then $|Q(0^d)\rangle = |0^m\rangle$, so Step 2 maps $|Q(0^d)\rangle |z\rangle \mapsto |Q(0^d)\rangle |z \oplus 0\rangle$.
   - If $x \neq 0^d$, write $|x| = 2^a(2b+1)$ with $0 \le a \le m-1$ and $b \in \mathbb{Z}_{\ge 0}$. Then $e^{i\pi |x|/2^a} = -1$, so $H|\varphi_a(x)\rangle = |1\rangle$. Consequently, every computational basis state $|v\rangle$ with nonzero amplitude in $|Q(x)\rangle$ satisfies $v_a = 1$, hence $v \neq 0^m$ and $\mathrm{OR}_m(v) = 1$. By linearity, Step 2 maps $|Q(x)\rangle |z\rangle \mapsto |Q(x)\rangle |z \oplus 1\rangle$ with **zero entanglement** between $Q$ and $z$.
3. Apply $V_{\mathrm{red}}^\dagger$ (depth $\le 8$, size $\le 11 m d + 2m$), restoring $Q$ and all ancillas to $|0\rangle$ with exact $+1$ phase.

Total depth is $\le 8 + 21 + 8 = 37$; total size is $\le 22md + 4m + (8m+48)d + 2 \le 30 d m + 52 d + 2$. Appending $X$ on $|z\rangle$ gives $\mathrm{NOR}_d$ (depth $\le 38$, size $+1$). Wrapping the $d$ input qubits of $\mathrm{OR}_d$ with $X^{\otimes d}$ before and after, and placing $X$ on $|z\rangle$ in parallel with the post-$X^{\otimes d}$ layer, gives $\mathrm{AND}_d(x) = \neg \mathrm{OR}_d(\neg x)$ in depth $\le 39$ and size $\le 30 d m + 54 d + 3$. $\square$

### Lemma 2.4 (Clean Constant Comparators $\mathrm{LT}_{c, C}$, $\mathrm{GE}_{c, C}$, and Phase Oracle $S_{\mathrm{good}}$)

For any integer $c \ge 1$ and fixed classical integer $0 \le C \le 2^c$, acting on a $c$-bit unsigned integer $|j\rangle = |j_0 \cdots j_{c-1}\rangle$ ($j = \sum_{u=0}^{c-1} j_u 2^u$):
1. Clean $\mathrm{LT}_{c, C} : |j\rangle |z\rangle \mapsto |j\rangle |z \oplus \mathbf{1}[j < C]\rangle$ has **depth $\le 87$** and **size $\le 60 c^2 \lceil \log_2(c+1) \rceil + 114 c^2 + 9c + 3 = O(c^2 \log(c+1))$**; clean $\mathrm{GE}_{c, C} = (I^{\otimes c} \otimes X)\mathrm{LT}_{c, C}$ has **depth $\le 88$** and size $+1$.
2. For any integer $1 \le p \le 2^c$, the phase oracle $S_{\mathrm{good}} : |j\rangle |b\rangle \mapsto (-1)^{\mathbf{1}[j < p \land b = 1]} |j\rangle |b\rangle$ has **depth $\le 85$** and **size $O(c^2 \log(c+1))$** with clean ancillas.

*Proof.*
(1) If $C = 0$, $\mathrm{LT}_{c, 0} = I$ (depth $0$, size $0$). If $C = 2^c$, $\mathrm{LT}_{c, 2^c} = I^{\otimes c} \otimes X$ (depth $1$, size $1$). Assume $1 \le C < 2^c$ with binary expansion $C = \sum_{u=0}^{c-1} C_u 2^u$, and let $I_C := \{r \in \{0, \dots, c-1\} : C_r = 1\}$ ($1 \le |I_C| \le c$). A $c$-bit integer $j$ satisfies $j < C$ if and only if at the highest bit position $r$ where $j$ and $C$ differ, $j_r = 0$ and $C_r = 1$. Defining
$$E_r(j) := (1 \oplus j_r) \wedge \bigwedge_{u=r+1}^{c-1} (1 \oplus C_u \oplus j_u) \qquad (r \in I_C),$$
at most one $r \in I_C$ satisfies $E_r(j) = 1$, and $\mathbf{1}[j < C] = \bigoplus_{r \in I_C} E_r(j)$.
- Forward stage: Fan out each $j_u$ to at most $|I_C| - 1 \le c - 1$ copies (depth $1$, size $\le c^2$). For all $r \in I_C$ in parallel, apply $X$ to the copy of $j_r$ (for the factor $1 \oplus j_r$) and to the copies of $j_u$ ($r < u \le c - 1$) with $C_u = 0$ (depth $1$, size $\le c^2$), run clean $\mathrm{AND}_{c-r}$ (Lemma 2.3, depth $\le 39$, size $\le 30 c \lceil \log_2(c+1) \rceil + 54 c + 3$) into ancilla $a_r$, and undo the $X$ flips (depth $1$, size $\le c^2$). Forward depth $\le 42$.
- Output stage: Apply $\mathrm{PA}_{|I_C|}$ from $\{a_r\}_{r \in I_C}$ into $|z\rangle$ (depth $\le 3$, size $\le 3(c+1)$).
- Uncomputation: Run the forward stage in reverse (depth $\le 42$), restoring all $a_r$ and fan-out copies to $|0\rangle$.
Total depth is $\le 87$; total size is $\le 2 c \cdot (30 c \lceil \log_2(c+1) \rceil + 54 c + 3) + 6 c^2 + 3c + 3 = 60 c^2 \lceil \log_2(c+1) \rceil + 114 c^2 + 9c + 3$.

(2) If $p = 2^c$, then $j < p$ holds identically, so $S_{\mathrm{good}} = I^{\otimes c} \otimes Z$ (depth $1$, size $1$). For $1 \le p < 2^c$, since $\{E_r(j)\}_{r \in I_p}$ are mutually exclusive, $\mathbf{1}[j < p \land b = 1] = \sum_{r \in I_p} (b \wedge E_r(j))$, so $(-1)^{\mathbf{1}[j < p \land b = 1]} = \prod_{r \in I_p} (-1)^{b \wedge E_r(j)}$. Fan out each $j_u$ and $b$ to $\le c$ copies (depth $1$), compute $b \wedge E_r(j)$ into $a_r$ in parallel via $X$-flips and clean $\mathrm{AND}_{c-r+1}$ (depth $\le 41$), apply $Z$ to every $a_r$ in parallel (depth $1$), and uncompute in reverse (depth $\le 42$). Total depth $\le 85$, size $O(c^2 \log(c+1))$, clean ancillas. $\square$

### Lemma 2.5 (Clean Measurement-Free Exact Counting $\mathrm{CO}_B$ — Coherent Version of TT11 Lemma 4)

For every integer $B \ge 1$, there exists a measurement-free, clean-ancilla exact quantum circuit computing $\mathrm{CO}_B$ in **depth $\le 109$** and **size $O(B^2)$** (explicitly $\le 44 B^2 + 120 B m \lceil \log_2(m+1) \rceil + 228 B m + 40 B + 4$ where $m = \lceil \log_2(B+1) \rceil$ for $B \ge 2$, and depth $1$, size $2$ for $B = 1$).

*Proof.*
For $B = 1$, $\mathrm{CO}_1 = \mathrm{CNOT}$ (depth $1$, size $2$). For $B \ge 2$, let $m := \lceil \log_2(B+1) \rceil \ge 2$ (so $2^m \le 2B$) and write $|x| = \sum_{k=0}^{m-1} s_k(x) 2^k$.
We replace the parallel $A(\theta)$-measurements in TT11 Lemma 4 (`ccc1307-quant.tex` Appendix A.3) by unitary basis changes and prove exact disentanglement before uncomputation.

Allocate registers:
- $R$: $2^m - 1$ qubits indexed by $(0, \varepsilon)$ and $(k, y)$ for $1 \le k \le m-1$, $y = y_0 \cdots y_{k-1} \in \{0,1\}^k$;
- $S_0^\varepsilon$ ($2^m - 1$ copy qubits) and $S_k^y$ ($2^{m-k} - 1$ copy qubits for each $1 \le k \le m-1, y \in \{0,1\}^k$);
- $T_0$ ($1$ qubit) and $T_k$ ($2^k$ qubits $T_{k, y}$ for $y \in \{0,1\}^k$, $1 \le k \le m-1$);
- $O = (o_0, \dots, o_{m-1})$ ($m$ output-buffer qubits).

Define the forward unitary $V_{\mathrm{CO}, B}$:
1. **Phase states:** Run $\mathsf{PhasePrep}(B, 2^m - 1; \dots)$ (Lemma 2.2(3)) to place $|\varphi_k(x)\rangle = (|0\rangle + e^{i\pi |x|/2^k}|1\rangle)/\sqrt{2}$ into qubit $(k, y)$ of $R$ for every $0 \le k \le m-1$ and $y \in \{0,1\}^k$ (depth $\le 7$, size $\le (2^m - 1)(11B + 1) \le (2B - 1)(11B + 1) < 22 B^2$).
2. **Coherent basis rotation:** Apply $H$ to qubit $(0, \varepsilon)$ of $R$, and apply $H \cdot Z(-\theta_{k, y})$ with $\theta_{k, y} := \pi \sum_{j=0}^{k-1} y_j 2^{j-k}$ to each qubit $(k, y)$ ($1 \le k \le m-1$) in parallel (depth $2$, size $\le 2(2^m - 1) \le 4B$).
3. **Fan-out:** For every $(k, y)$ ($0 \le k \le m-1, y \in \{0,1\}^k$) in parallel, fan out qubit $(k, y)$ of $R$ into the $2^{m-k} - 1$ qubits of $S_k^y$ (depth $1$, size $\sum_{k=0}^{m-1} 2^k \cdot 2^{m-k} = m 2^m \le 2 m B$). Note that $(0, \varepsilon)$ is needed once for $T_0$ and once for each of the $2^m - 2$ pairs $(k, y)$ with $k \ge 1$ ($2^m - 1$ total copies); each $(k, y)$ ($k \ge 1$) is needed once for $T_{k, y}$ and once for every $(k', y')$ with $k' > k$ whose length-$k$ prefix is $y$ ($1 + \sum_{k'=k+1}^{m-1} 2^{k'-k} = 2^{m-k} - 1$ total copies). Thus all copies are pairwise disjoint.
4. **Parallel conjunctions $t_k(y)$:** Apply $\mathrm{CNOT}$ from the dedicated copy in $S_0^\varepsilon$ to $T_0$; simultaneously, for every $1 \le k \le m-1$ and $y \in \{0,1\}^k$ in parallel, apply $X$ to the dedicated copy of $S_j^{y_0 \cdots y_{j-1}}$ whenever $y_j = 0$ ($0 \le j \le k-1$), run clean $\mathrm{AND}_{k+1}$ (Lemma 2.3) on the $k+1$ qubits $(S_0^\varepsilon, S_1^{y_0}, \dots, S_{k-1}^{y_0 \cdots y_{k-2}}, S_k^y)$ with target $T_{k, y}$, and undo those $X$ flips (depth $\le 1 + 39 + 1 = 41$, size $\le 2 + \sum_{k=1}^{m-1} 2^k (30(k+1)\lceil \log_2(k+2)\rceil + 56(k+1) + 3) = O(B \log B \log\log B)$).
5. **Parities:** Apply $\mathrm{CNOT}_{T_0 \to o_0}$ and, for $1 \le k \le m-1$ in parallel, apply $\mathrm{PA}_{2^k}$ from $T_k$ into $o_k$ (depth $\le 3$, size $\le 2 + 3 \sum_{k=1}^{m-1} (2^k + 1) \le 6 \cdot 2^m \le 12 B$).

**Exact Disentanglement Proof.** Fix any computational basis input $|x\rangle$ and write $s_k := s_k(x)$. For any $0 \le k \le m-1$, $|x| = \sum_{j=0}^{m-1} s_j 2^j$ gives
$$\frac{\pi |x|}{2^k} \equiv \pi s_k + \pi \sum_{j=0}^{k-1} \frac{s_j}{2^{k-j}} \pmod{2\pi}.$$
Hence at the *true prefix* $y = s_0 \cdots s_{k-1}$, Step 2 cancels the fractional phase identically and yields the exact computational basis state
$$H Z(-\theta_{k, s_0\cdots s_{k-1}}) |\varphi_k(x)\rangle = H \frac{|0\rangle + (-1)^{s_k} |1\rangle}{\sqrt{2}} = |s_k\rangle.$$
For *wrong prefixes* $y \neq s_0 \cdots s_{k-1}$, qubit $(k, y)$ of $R$ after Step 2 is generally a nontrivial superposition $\alpha_{k, y} |0\rangle + \beta_{k, y} |1\rangle$. Expand the state of $R$ after Step 2 in the computational basis as $|R(x)\rangle = \sum_{\mathbf{b}} \gamma_{\mathbf{b}}(x) |\mathbf{b}\rangle$. Every basis string $\mathbf{b} = (b_k^y)$ with $\gamma_{\mathbf{b}}(x) \neq 0$ satisfies $b_k^{s_0 \cdots s_{k-1}} = s_k$ for all $0 \le k \le m-1$. On each such branch $|\mathbf{b}\rangle$, Steps 3–4 compute (with clean internal $\mathrm{AND}$ ancillas)
$$t_k(y; \mathbf{b}) = b_k^y \wedge \bigwedge_{j=0}^{k-1} \bigl(1 \oplus y_j \oplus b_j^{y_0 \cdots y_{j-1}}\bigr).$$
- If $y = s_0 \cdots s_{k-1}$: every factor $1 \oplus s_j \oplus b_j^{s_0 \cdots s_{j-1}} = 1 \oplus s_j \oplus s_j = 1$ and $b_k^y = s_k$, so $t_k(y; \mathbf{b}) = s_k$.
- If $y \neq s_0 \cdots s_{k-1}$: let $j^* := \min\{j \in \{0, \dots, k-1\} : y_j \neq s_j\}$. Then $y_0 \cdots y_{j^*-1} = s_0 \cdots s_{j^*-1}$ is a true prefix, so $b_{j^*}^{y_0 \cdots y_{j^*-1}} = s_{j^*}$ deterministically on every branch $\mathbf{b}$ with $\gamma_{\mathbf{b}}(x) \neq 0$. Thus the $j^*$-th factor is $1 \oplus y_{j^*} \oplus s_{j^*} = 0$, forcing $t_k(y; \mathbf{b}) = 0$ identically across every nonzero branch $\mathbf{b}$!

Therefore, after Step 5, for every nonzero branch $\mathbf{b}$ simultaneously, $o_k = \bigoplus_{y \in \{0,1\}^k} t_k(y; \mathbf{b}) = s_k$ ($0 \le k \le m-1$). Thus register $O$ factors out cleanly as the product state $|s_0 \cdots s_{m-1}\rangle_O$, completely unentangled from $R, S, T$. Copying $O$ into the target register $|z_0 \cdots z_{m-1}\rangle$ via $m$ parallel $\mathrm{CNOT}$s (depth $1$, size $2m$) and applying $V_{\mathrm{CO}, B}^\dagger$ restores $R, S, T, O$ to $|0\rangle$ with exact $+1$ phase by Observation 2.1. Total depth is $\le 2(7 + 2 + 1 + 41 + 3) + 1 = 109$, and total size is $2 \cdot (22 B^2 + O(B \log B \log\log B)) + 2m = O(B^2)$. $\square$

---

## 3. Elementary Prime-Product Bound and Exact One-Step Grover State Preparation

### Lemma 3.1 (Self-Contained Elementary Chebyshev Prime-Product Bound)

*Let $p_1 < p_2 < \dots$ be the primes in increasing order. For every integer $n \ge 1$, let $L \ge 1$ be the smallest integer such that $M_{\mathrm{CRT}} := \prod_{\ell=1}^L p_\ell > n$. Setting $X(n) := 2 \max(200, \lceil \log_2(n+1) \rceil)$, we have:*
1. *$p_L \le X(n) = O(\log(n+1))$;*
2. *$L \le \lfloor \log_2 n \rfloor + 1 = O(\log(n+1))$;*
3. *$n < M_{\mathrm{CRT}} \le n \cdot X(n)$, so $W := \lceil \log_2 M_{\mathrm{CRT}} \rceil \le \lceil \log_2 n \rceil + \lceil \log_2 X(n) \rceil = O(\log(n+1))$;*
4. *With $c_\ell := \lceil \log_2 p_\ell \rceil$, the index-qubit count $K := \sum_{\ell=1}^L p_\ell c_\ell$ satisfies $K \le L \cdot X(n) \cdot \lceil \log_2 X(n) \rceil = O(\log^2 n \log\log n)$ (for $n \ge 4$).*

*Proof.*
Let $k := \max(200, \lceil \log_2(n+1) \rceil)$, so $2^k \ge n + 1 > n$ and $X(n) = 2k$.
First, $(2k+1)\binom{2k}{k} \ge \sum_{j=0}^{2k} \binom{2k}{j} = 4^k$, so $\binom{2k}{k} \ge \frac{4^k}{2k+1}$.
Second, by Legendre's formula, for every prime $p \le 2k$,
$$v_p\!\left(\binom{2k}{k}\right) = \sum_{j=1}^{\lfloor \log_p(2k) \rfloor} \left(\left\lfloor \frac{2k}{p^j} \right\rfloor - 2\left\lfloor \frac{k}{p^j} \right\rfloor\right) \le \lfloor \log_p(2k) \rfloor,$$
since $\lfloor 2\alpha \rfloor - 2\lfloor \alpha \rfloor \in \{0, 1\}$ for all $\alpha \in \mathbb{R}$. Hence $p^{v_p(\binom{2k}{k})} \le 2k$ for every prime $p \le 2k$, and $v_p(\binom{2k}{k}) \le 1$ whenever $p > \sqrt{2k}$. Because there are fewer than $\sqrt{2k}$ primes $\le \sqrt{2k}$,
$$\frac{4^k}{2k+1} \le \binom{2k}{k} = \prod_{p \le 2k} p^{v_p(\binom{2k}{k})} \le \left(\prod_{p \le \sqrt{2k}} 2k\right) \left(\prod_{\sqrt{2k} < p \le 2k} p\right) \le (2k)^{\sqrt{2k}} \prod_{p \le 2k} p.$$
Therefore $\prod_{p \le 2k} p \ge \frac{4^k}{(2k+1)(2k)^{\sqrt{2k}}}$. We show that $2^k > (2k+1)(2k)^{\sqrt{2k}}$ for all $k \ge 200$, i.e., $f(k) := k \ln 2 - \ln(2k+1) - \sqrt{2k}\ln(2k) > 0$:
- At $k = 200$, $400 = 2^4 \cdot 25 < 2^4 \cdot 32 = 2^9$ implies $400^{20} < 2^{180}$, and $401 < 2^9$, so $401 \cdot 400^{20} < 2^{189} < 2^{200}$, giving $f(200) > 0$.
- For all $k \ge 200$, $f'(k) = \ln 2 - \frac{2}{2k+1} - \frac{\ln(2k) + 2}{\sqrt{2k}}$. Since $\frac{d}{du}\bigl(\frac{\ln u + 2}{\sqrt{u}}\bigr) = -\frac{\ln u}{2 u^{3/2}} < 0$ for all $u > 1$, both subtracted terms are strictly decreasing on $k \ge 200$. Using $e > \sum_{j=0}^5 \frac{1}{j!} = \frac{163}{60}$, we have $e^6 > (163/60)^6 = \frac{18755369578009}{46656000000} > 401 > 400$, so $\ln 400 < 6$. Hence at $k = 200$, $\frac{2}{401} < 0.005$ and $\frac{\ln 400 + 2}{20} < 0.4$, giving $f'(k) \ge f'(200) > 0.693 - 0.005 - 0.4 = 0.288 > 0$ for all $k \ge 200$.

Thus $\prod_{p \le X(n)} p > 2^k > n$, which proves (1): $p_L \le X(n)$.
For (2) and (3), minimality of $L$ implies $\prod_{\ell=1}^{L-1} p_\ell \le n$. Since each $p_\ell \ge 2$, $2^{L-1} \le n \implies L \le \lfloor \log_2 n \rfloor + 1$; and $M_{\mathrm{CRT}} = p_L \prod_{\ell=1}^{L-1} p_\ell \le n \cdot X(n)$, giving $W = \lceil \log_2 M_{\mathrm{CRT}} \rceil \le \lceil \log_2 n \rceil + \lceil \log_2 X(n) \rceil$. Part (4) follows immediately from $p_\ell \le X(n)$ and $c_\ell \le \lceil \log_2 X(n) \rceil$. $\square$

### Lemma 3.2 (Exact One-Step Grover Preparation of $|+_p, 0\rangle$)

*For every prime $p \ge 2$, let $c := \lceil \log_2 p \rceil \ge 1$ and $M_p := 2^c \in [p, 2p)$. Define $\alpha_p \in (0, \pi/2)$ by $\sin^2 \alpha_p := \frac{M_p}{4p} \in \bigl[\frac{1}{4}, \frac{1}{2}\bigr)$, and define the $(c+1)$-qubit unitary*
$$U_p := (I^{\otimes c} \otimes X) \cdot A_p \cdot S_0 \cdot A_p^\dagger \cdot S_{\mathrm{good}} \cdot A_p,$$
*where $A_p := H^{\otimes c} \otimes R_y(2\alpha_p)$, $S_{\mathrm{good}}|j, b\rangle := (-1)^{\mathbf{1}[j < p \land b = 1]} |j, b\rangle$, and $S_0|y\rangle := (-1)^{\mathrm{OR}_{c+1}(y)} |y\rangle = (2|0^{c+1}\rangle\langle 0^{c+1}| - I)|y\rangle$. Then:*
1. *$U_p |0^{c+1}\rangle = |+_p, 0\rangle := \left(\frac{1}{\sqrt{p}} \sum_{j=0}^{p-1} |j\rangle\right) \otimes |0\rangle$ with exact $+1$ phase;*
2. *$U_p$ is implemented cleanly (all internal ancillas restored to $|0\rangle$) in **depth $\le 164$** and **size $O(c^2 \log(c+1))$**.*

*Proof.*
(1) Since $p \le M_p < 2p$, we have $\frac{1}{4} \le \frac{M_p}{4p} < \frac{1}{2}$, so $\alpha_p \in [\pi/6, \pi/4)$ is well defined with $\sin\alpha_p = \sqrt{M_p/(4p)}$ and $\cos\alpha_p = \sqrt{1 - M_p/(4p)}$. Applying $A_p$ to $|0^{c+1}\rangle$ gives
$$|\Psi_0\rangle := A_p |0^{c+1}\rangle = \frac{1}{\sqrt{M_p}} \sum_{j=0}^{M_p - 1} |j\rangle \bigl(\cos\alpha_p |0\rangle + \sin\alpha_p |1\rangle\bigr).$$
Observe that $\frac{2\sin\alpha_p}{\sqrt{M_p}} = \frac{2\sqrt{M_p/(4p)}}{\sqrt{M_p}} = \frac{1}{\sqrt{p}}$. Therefore, negating the amplitudes of $|j, 1\rangle$ for $0 \le j < p$ yields
$$S_{\mathrm{good}} |\Psi_0\rangle = |\Psi_0\rangle - \frac{2\sin\alpha_p}{\sqrt{M_p}} \sum_{j=0}^{p-1} |j, 1\rangle = |\Psi_0\rangle - |+_p, 1\rangle.$$
Taking the inner product with $|\Psi_0\rangle$:
$$\langle \Psi_0 | S_{\mathrm{good}} | \Psi_0 \rangle = 1 - \langle \Psi_0 | +_p, 1 \rangle = 1 - \sum_{j=0}^{p-1} \frac{\sin\alpha_p}{\sqrt{M_p}} \cdot \frac{1}{\sqrt{p}} = 1 - p \cdot \frac{1}{2\sqrt{p}} \cdot \frac{1}{\sqrt{p}} = \frac{1}{2}.$$
Because $A_p S_0 A_p^\dagger = 2|\Psi_0\rangle\langle\Psi_0| - I$,
$$(A_p S_0 A_p^\dagger) S_{\mathrm{good}} |\Psi_0\rangle = 2 \cdot \frac{1}{2} |\Psi_0\rangle - \bigl(|\Psi_0\rangle - |+_p, 1\rangle\bigr) = |+_p, 1\rangle.$$
Finally, applying $I^{\otimes c} \otimes X$ gives $U_p |0^{c+1}\rangle = |+_p, 0\rangle$. (Note that this holds verbatim for $p = 2$, where $c = 1$, $M_2 = 2$, $\sin^2\alpha_2 = 1/4$, $\alpha_2 = \pi/6$, and $S_{\mathrm{good}} = I \otimes Z$.)

(2) $A_p$ and $A_p^\dagger$ have depth $1$ and size $c+1$. By Lemma 2.4(2), $S_{\mathrm{good}}$ has depth $\le 85$ and size $O(c^2 \log(c+1))$. For $S_0$, compute $\mathrm{OR}_{c+1}(y)$ into a clean ancilla (Lemma 2.3, depth $\le 37$), apply $Z$ to that ancilla (depth $1$), and uncompute $\mathrm{OR}_{c+1}$ (depth $\le 37$): total depth $\le 75$, size $O(c \log(c+1))$. Including $I^{\otimes c} \otimes X$ (depth $1$), the total depth of $U_p$ is $\le 1 + 85 + 1 + 75 + 1 + 1 = 164$ and its total size is $O(c^2 \log(c+1))$ with all internal ancillas restored to $|0\rangle$. $\square$

---

## 4. Self-Contained Exact Parallel Addition Modules (Zero Black Boxes)

### Lemma 4.1 (Clean Two-Number Carry-Lookahead Modular Adder)

*For any integer $w \ge 1$, there exists a clean-ancilla, measurement-free exact quantum circuit mapping $|A\rangle |B\rangle |z\rangle \mapsto |A\rangle |B\rangle |z \oplus ((A + B) \bmod 2^w)\rangle$ for $w$-bit unsigned integers $A, B$ in **depth $\le 241$** and **size $O(w^3 \log(w+1))$**.*

*Proof.*
Let $A = \sum_{i=0}^{w-1} A_i 2^i$ and $B = \sum_{i=0}^{w-1} B_i 2^i$. Define the forward circuit $V_{\mathrm{add}, 2}$:
1. For $0 \le i \le w-1$ in parallel: fan out $A_i, B_i$ to one extra copy each (depth $1$, size $4w$), compute $g_i := A_i \wedge B_i$ via clean $\mathrm{AND}_2$ (depth $\le 39$, size $O(w)$) and $p_i := A_i \oplus B_i$ via two CNOTs (in parallel, depth $2$), and uncompute the fan-outs (depth $1$). (For $w = 1$, output $p_0$ directly!)
2. For $w \ge 2$: fan out each $g_a$ ($0 \le a \le w-2$) to $w - 1 - a \le w$ copies and each $p_b$ ($1 \le b \le w-2$) to at most $w^2$ copies (depth $1$, size $O(w^3)$). For all $0 \le a \le i \le w-2$ in parallel, compute $t_{i, a} := g_a \wedge \bigwedge_{b=a+1}^{i} p_b$ via clean $\mathrm{AND}_{i-a+1}$ (depth $\le 39$, total size $O(w^3 \log(w+1))$). For all $0 \le i \le w-2$ in parallel, compute the carry-out bit $\delta_i := \bigvee_{a=0}^i t_{i, a}$ via clean $\mathrm{OR}_{i+1}$ (depth $\le 37$, total size $O(w^2 \log(w+1))$).
3. Compute $y_0 := p_0$ (CNOT) and $y_i := p_i \oplus \delta_{i-1}$ ($1 \le i \le w-1$, two CNOTs; depth $2$).

Induction on $i = 0, \dots, w-1$ shows that $\delta_i = g_i \lor (p_i \land \delta_{i-1})$ equals the exact binary carry out of bit position $i$ ($\delta_{-1} := 0$) and $y_i = A_i \oplus B_i \oplus \delta_{i-1}$ equals bit $i$ of $(A + B) \bmod 2^w$. Forward depth is $\le 1 + 39 + 1 + 1 + 39 + 37 + 2 = 120$. Copying $y_0, \dots, y_{w-1}$ into $|z\rangle$ (depth $1$) and applying $V_{\mathrm{add}, 2}^\dagger$ yields depth $\le 241$ and size $O(w^3 \log(w+1))$. $\square$

### Lemma 4.2 (Self-Contained Clean $k$-Number Block Carry-Lookahead Adder via $\mathrm{CO}$)

*For any integers $k \ge 1$ and $w \ge 1$, given $k$ unsigned $w$-bit integers $u_0, \dots, u_{k-1} \in \{0, \dots, 2^w - 1\}$, set $s := \max(2, \lceil \log_2(k+1) \rceil)$ and $T := \lceil w / s \rceil$. There exists a clean-ancilla, measurement-free exact quantum circuit computing the exact $(T+1)s$-bit binary representation of $S = \sum_{j=0}^{k-1} u_j$ in **depth $\le 903$** ($O(1)$) and **size $O(T k^4 + T^3 \log(T+1))$**.*

*Proof.*
Note $2^s \ge \max(4, k+1) > k$. Partition the $w$ bit positions into $T$ contiguous blocks of width $s$ (padding bit positions $\ge w$ with classical zeros): block $t \in \{0, \dots, T-1\}$ covers bit positions $[ts, (t+1)s - 1]$.
1. **Block sums $B_t = q_t^{(0)} 2^s + b_t$ ($0 \le t < T$):**
   For each $t, j, u$ ($0 \le u < s$, $ts + u < w$), fan out bit $u_{j, ts+u}$ to $2^u - 1$ clean ancillas (depth $1$, producing $2^u$ identical copies including the source qubit). Concatenating all copies in block $t$ gives a register of length $N_{\mathrm{block}} \le k (2^s - 1) \le 2k(k+1) = O(k^2)$ whose Hamming weight equals
   $$B_t = \sum_{j=0}^{k-1} \sum_{u=0}^{s-1} 2^u u_{j, ts+u} \le k(2^s - 1) \le (2^s - 1)^2 < 2^{2s} - 1.$$
   Run clean $\mathrm{CO}_{N_{\mathrm{block}}}$ (Lemma 2.5, depth $\le 109$, size $O(N_{\mathrm{block}}^2) = O(k^4)$) into a clean $2s$-bit register (padding top bits to $2s$ if $\lceil \log_2(N_{\mathrm{block}}+1)\rceil < 2s$) and immediately uncompute the unary-repeat fan-outs (depth $1$). The low $s$ bits hold $b_t := B_t \bmod 2^s \in [0, 2^s - 1]$, and the high $s$ bits hold $q_t^{(0)} := \lfloor B_t / 2^s \rfloor \in [0, k-1] \subseteq [0, 2^s - 2]$.
   *(Depth $\le 111$, total size across $T$ blocks: $O(T k^4)$.)*
2. **Pre-carry block sums $r_t := b_t + q_{t-1}^{(0)}$ ($0 \le t < T$, with $q_{-1}^{(0)} := 0$):**
   In parallel for each $t$, unary-repeat bit $u$ of $b_t$ ($2^u$ copies) and bit $u$ of $q_{t-1}^{(0)}$ ($2^u$ copies) for $0 \le u < s$ (total $2(2^s - 1) \le 4k + 2$ bits), run clean $\mathrm{CO}_{2(2^s - 1)}$ into a clean $(s+1)$-bit register (note $0 \le r_t \le (2^s - 1) + (2^s - 2) = 2^{s+1} - 3 < 2^{s+1}$), and immediately uncompute the unary repeats!
   *(Depth $\le 111$, total size: $O(T k^2)$.)*
3. **1-bit block generate $G_t$ and propagate $P_t$:**
   - $G_t := \mathbf{1}[r_t \ge 2^s]$ is identically bit $s$ (the MSB) of $r_t$: depth $0$, size $0$!
   - $P_t := \mathbf{1}[r_t = 2^s - 1] = (\neg r_{t, s}) \wedge \bigwedge_{u=0}^{s-1} r_{t, u}$: flip $r_{t, s}$ with $X$, run clean $\mathrm{AND}_{s+1}$ into ancilla $P_t$, undo $X$ (depth $\le 41$, total size $O(T s \log s)$).
4. **Parallel prefix 1-bit block carries $\delta_t$ ($0 \le t < T$):**
   Fan out each $G_i$ to $T - i \le T$ copies and each $P_j$ to at most $T^2$ copies (depth $1$, size $O(T^3)$). Compute $C_{t, i} := G_i \wedge \bigwedge_{j=i+1}^t P_j$ for all $0 \le i \le t < T$ via clean $\mathrm{AND}_{t-i+1}$ (depth $\le 39$, total size $O(T^3 \log(T+1))$), and $\delta_t := \bigvee_{i=0}^t C_{t, i}$ via clean $\mathrm{OR}_{t+1}$ (depth $\le 37$, total size $O(T^2 \log(T+1))$).
   *(Depth $\le 77$, total size: $O(T^3 \log(T+1))$.)*
5. **Final block digits $v_t := (r_t + \delta_{t-1}) \bmod 2^s$ ($0 \le t < T$, $\delta_{-1} := 0$) and top carry $c_{\mathrm{final}} := q_{T-1}^{(0)} + \delta_{T-1}$:**
   In parallel across all $t$ and the top carry:
   - For each $t$, unary-repeat the low $s$ bits of $r_t$ ($2^u$ copies of $r_{t, u}$) together with $1$ copy of $\delta_{t-1}$ (total $2^s$ bits), run clean $\mathrm{CO}_{2^s}$ into a clean $(s+1)$-bit register (whose low $s$ bits are $v_t = ((r_t \bmod 2^s) + \delta_{t-1}) \bmod 2^s$), and uncompute the unary repeats!
   - Simultaneously, unary-repeat the $s$ bits of $q_{T-1}^{(0)}$ together with $1$ copy of $\delta_{T-1}$ (total $2^s$ bits), run clean $\mathrm{CO}_{2^s}$ into a clean $(s+1)$-bit register, and uncompute the unary repeats! Since $q_{T-1}^{(0)} \le 2^s - 2$ and $\delta_{T-1} \le 1$, we have $c_{\mathrm{final}} \le 2^s - 1$, so its low $s$ bits give $c_{\mathrm{final}}$ exactly (and its $(s+1)$-th bit is identically $0$).
   *(Depth $\le 111$, total size: $O(T k^2)$.)*

**Exactness Proof.** We prove by induction on $t \ge 0$ that $\delta_t = \lfloor (r_t + \delta_{t-1}) / 2^s \rfloor \in \{0, 1\}$. The base $\delta_{-1} = 0$ holds. Assume $\delta_{t-1} \in \{0, 1\}$:
- If $r_t \ge 2^s$ ($G_t = 1, P_t = 0$): since $r_t \le 2^{s+1} - 3$, we have $2^s \le r_t + \delta_{t-1} \le 2^{s+1} - 2 < 2 \cdot 2^s$, so $\lfloor (r_t + \delta_{t-1})/2^s \rfloor = 1 = G_t \lor (P_t \land \delta_{t-1})$.
- If $r_t = 2^s - 1$ ($G_t = 0, P_t = 1$): $r_t + \delta_{t-1} = 2^s - 1 + \delta_{t-1}$, so $\lfloor (r_t + \delta_{t-1})/2^s \rfloor = \delta_{t-1} = G_t \lor (P_t \land \delta_{t-1})$.
- If $r_t \le 2^s - 2$ ($G_t = 0, P_t = 0$): $r_t + \delta_{t-1} \le 2^s - 1 < 2^s$, so $\lfloor (r_t + \delta_{t-1})/2^s \rfloor = 0 = G_t \lor (P_t \land \delta_{t-1})$.

Unrolling $\delta_t = G_t \lor (P_t \land \delta_{t-1})$ yields precisely $\delta_t = \bigvee_{i=0}^t (G_i \wedge \bigwedge_{j=i+1}^t P_j)$. Since $r_t + \delta_{t-1} = v_t + \delta_t 2^s$ for every $0 \le t < T$, multiplying by $2^{ts}$ and telescoping gives:
$$\sum_{t=0}^{T-1} v_t 2^{ts} + c_{\mathrm{final}} 2^{Ts} = \sum_{t=0}^{T-1} \bigl(b_t + q_{t-1}^{(0)} + \delta_{t-1} - \delta_t 2^s\bigr) 2^{ts} + \bigl(q_{T-1}^{(0)} + \delta_{T-1}\bigr) 2^{Ts} = \sum_{t=0}^{T-1} \bigl(b_t + q_t^{(0)} 2^s\bigr) 2^{ts} = \sum_{t=0}^{T-1} B_t 2^{ts} = \sum_{j=0}^{k-1} u_j = S.$$

Forward depth is $\le 111 + 111 + 41 + 77 + 111 = 451$. Copying the $(T+1)s$ output bits $(v_0, \dots, v_{T-1}, c_{\mathrm{final}})$ into the target register (depth $1$) and uncomputing Steps 5→1 in reverse yields a clean circuit of **depth $\le 903$** and **size $O(T k^4 + T^3 \log(T+1))$**. $\square$

---

## 5. Proof of Theorem 1: Full Construction, Exactness, Complexity, and Uniformity

### 5.1 Base Cases ($1 \le n < 64$)

- For $n = 1$ (where $t = 1$): $\mathrm{CO}_1 = \mathrm{TH}_1^1 = \mathrm{CNOT}$ (depth $1$, size $2$, $0$ ancillas).
- For $2 \le n < 64$: compute $\mathrm{CO}_n$ directly via Lemma 2.5 (depth $\le 109$, size $O(n^2) = O(1)$). For $\mathrm{TH}_n^t$, run $\mathrm{CO}_n$ into an $m$-qubit ancilla register ($m = \lceil \log_2(n+1)\rceil \le 6$), apply $\mathrm{GE}_{m, t}$ (Lemma 2.4(1), depth $\le 88$, size $O(1)$) into target $|z\rangle$, and uncompute $\mathrm{CO}_n$ (total depth $\le 306$, size $O(1)$, clean ancillas).

### 5.2 General Construction ($n \ge 64$)

Fix $n \ge 64$, so $B_1 = B_2 := \lceil \log_2 n \rceil \ge 6$, $r_1 := \lceil n / B_1 \rceil$, $b_1 := \lceil \log_2(B_1 + 1) \rceil \ge 3$, $r_2 := \lceil r_1 / B_2 \rceil$, and $b_2 := \lceil \log_2(B_2 + 1) \rceil = b_1$. Let $p_1 < \dots < p_L$ be the smallest prefix of primes with $M_{\mathrm{CRT}} := \prod_{\ell=1}^L p_\ell > n$; since $2 \cdot 3 \cdot 5 = 30 < 64 < 210 = 2 \cdot 3 \cdot 5 \cdot 7$, we have $L \ge 4$, $M_{\mathrm{CRT}} \ge 210$, $W := \lceil \log_2 M_{\mathrm{CRT}} \rceil \ge 8$, and $W_S := \lceil \log_2(L \cdot M_{\mathrm{CRT}}) \rceil$.

We construct a forward unitary circuit $V_{\mathrm{fwd}}$ consisting of Steps 1, 1.5, 2, 3a, 3b, 3c that maps $|x\rangle |0^A\rangle \mapsto |x\rangle |\text{hist}(x)\rangle |\mathrm{bin}_m(|x|)\rangle$ where every intermediate register holds a deterministic classical basis state for each input $|x\rangle \in \{0,1\}^n$ (and all internal quantum subroutine ancillas are already restored to $|0\rangle$).

#### Step 1 — First-Level Block Counting
Partition $x_0, \dots, x_{n-1}$ into $r_1$ blocks of size $B_1$ (padding the final block with $r_1 B_1 - n \in [0, B_1 - 1]$ clean $|0\rangle$ ancillas). Run $r_1$ copies of clean $\mathrm{CO}_{B_1}$ (Lemma 2.5) in parallel.
- **Output:** $r_1$ unsigned $b_1$-bit integers $w_1, \dots, w_{r_1} \in \{0, \dots, B_1\}$ satisfying $\sum_{j=1}^{r_1} w_j = |x|$.
- **Depth:** $\le 109$.
- **Size:** $r_1 \cdot O(B_1^2) = O\!\left(\left(\frac{n}{\log n} + 1\right) \log^2 n\right) = O(n \log n)$.

#### Step 1.5 — Second-Level Bit-Plane Block Counting
Write $w_j = \sum_{\tau=0}^{b_1 - 1} w_{j, \tau} 2^\tau$. For each bit plane $\tau \in \{0, \dots, b_1 - 1\}$ in parallel, partition $(w_{1, \tau}, \dots, w_{r_1, \tau})$ into $r_2$ blocks of size $B_2$ (padding the last block with $r_2 B_2 - r_1$ clean $|0\rangle$ ancillas) and run $r_2$ copies of clean $\mathrm{CO}_{B_2}$ (Lemma 2.5) in parallel, obtaining $b_2$-bit counts $v_{\tau, i} = \sum_{\nu=0}^{b_2 - 1} v_{\tau, i, \nu} 2^\nu$ ($1 \le i \le r_2$).
- **Output:** $M := b_1 r_2 b_2$ weighted bits $(z_q, 2^{e_q})_{q=1}^M$, where $q = (\tau, i, \nu)$, $z_q = v_{\tau, i, \nu} \in \{0,1\}$, and $e_q = \tau + \nu$, satisfying
  $$\sum_{q=1}^{M} 2^{e_q} z_q = \sum_{\tau=0}^{b_1-1} 2^\tau \sum_{i=1}^{r_2} \sum_{\nu=0}^{b_2-1} 2^\nu v_{\tau, i, \nu} = \sum_{\tau=0}^{b_1-1} 2^\tau \sum_{j=1}^{r_1} w_{j, \tau} = \sum_{j=1}^{r_1} w_j = |x|.$$
- **Number of weighted bits:** $M = b_1 b_2 \lceil r_1 / B_2 \rceil = O\!\left(\frac{n(\log\log n)^2}{\log^2 n} + (\log\log n)^2\right)$.
- **Depth:** $\le 109$.
- **Size:** $b_1 r_2 \cdot O(B_2^2) = O\bigl(b_1 (r_1 + B_2) B_2\bigr) = O(n \log\log n + \log^2 n \log\log n) = O(n \log\log n)$.

#### Step 2 — Exact CRT Residues via One-Step Exact Grover and Phase Orthogonality
For every $\ell \in \{1, \dots, L\}$ and $s \in \{0, \dots, p_\ell - 1\}$, allocate a $(c_\ell + 1)$-qubit work register $R_{\ell, s}$ ($c_\ell := \lceil \log_2 p_\ell \rceil$: $c_\ell$ index qubits $j_0^{(\ell, s)}, \dots, j_{c_\ell - 1}^{(\ell, s)}$ and one flag qubit $f^{(\ell, s)}$) and a single output bit $b_{\ell, s}$, all initialized to $|0\rangle$. Let $K := \sum_{\ell=1}^L p_\ell c_\ell$.
Execute the following unitary sequence $V_{\mathrm{CRT}}$ on $|z_1 \cdots z_M\rangle$ and $\bigotimes_{\ell, s} R_{\ell, s}$:
1. Apply $U_{p_\ell}$ (Lemma 3.2) to $R_{\ell, s}$ for all $(\ell, s)$ in parallel (depth $\le 164$, total size $\sum_{\ell=1}^L p_\ell \cdot O(c_\ell^2 \log(c_\ell + 1)) = O(\log^2 n (\log\log n)^2 \log\log\log n)$), preparing $\bigotimes_{\ell, s} |+_{p_\ell}, 0\rangle_{R_{\ell, s}}$.
2. **Parallel double fan-out (depth $1$):** Simultaneously fan out each $z_q$ ($1 \le q \le M$) to $K$ ancillas $z_q^{(\ell, s, u)}$ ($M$ parallel $\mathrm{FO}_K$ gates, size $M(K+1)$) and each index qubit $j_u^{(\ell, s)}$ ($1 \le \ell \le L, 0 \le s < p_\ell, 0 \le u < c_\ell$) to $M$ ancillas $j_u^{(\ell, s, q)}$ ($K$ parallel $\mathrm{FO}_M$ gates, size $K(M+1)$). Note that the $M$ source qubits $z_q$ and $K$ source qubits $j_u^{(\ell, s)}$ are disjoint, so both fan-out sets execute in the same layer!
3. **Parallel diagonal phase layer (depth $4$):** For every $(q, \ell, s, u)$ in parallel ($M K$ pairwise-disjoint qubit pairs), apply $\mathrm{CP}(\theta_{q, \ell, u})$ (Lemma 2.2(1), depth $4$, size $7 MK$) to $(z_q^{(\ell, s, u)}, j_u^{(\ell, s, q)})$ with
   $$\theta_{q, \ell, u} := \frac{2\pi \cdot \bigl(2^{u + e_q} \bmod p_\ell\bigr)}{p_\ell}.$$
   Simultaneously (on the original index qubits $j_u^{(\ell, s)}$, disjoint from the ancilla copies!), apply the single-qubit phase gate $Z(\phi_{\ell, s, u})$ with
   $$\phi_{\ell, s, u} := -\frac{2\pi \cdot \bigl((2^u s) \bmod p_\ell\bigr)}{p_\ell}$$
   (size $K$).
4. **Uncompute double fan-out (depth $1$, size $2MK + M + K$):** Because Step 3 is diagonal in the computational basis, on every basis component $|z\rangle \otimes \bigotimes_{\ell, s} |j^{(\ell, s)}, 0\rangle$, the copies still identically equal $z_q$ and $j_u^{(\ell, s)}$. Re-applying the two fan-out layers XORs every fan-out ancilla identically back to $|0\rangle$ with zero residual entanglement!
   Computing the accumulated phase on basis component $|j^{(\ell, s)}, 0\rangle$ of $R_{\ell, s}$ ($\omega_p := e^{2\pi i / p}$):
   $$\prod_{u=0}^{c_\ell - 1} \omega_{p_\ell}^{-2^u s j_u^{(\ell, s)}} \prod_{q=1}^{M} \omega_{p_\ell}^{2^{u + e_q} z_q j_u^{(\ell, s)}} = \omega_{p_\ell}^{\left(\sum_{u=0}^{c_\ell-1} 2^u j_u^{(\ell, s)}\right)\left(\sum_{q=1}^M 2^{e_q} z_q - s\right)} = \omega_{p_\ell}^{j^{(\ell, s)}(|x| - s)}.$$
   Thus the joint state of $\bigotimes_{\ell, s} R_{\ell, s}$ is the exact tensor product $\bigotimes_{\ell, s} |\chi_{\ell, s}(x)\rangle$, where
   $$|\chi_{\ell, s}(x)\rangle := \left(\frac{1}{\sqrt{p_\ell}} \sum_{j=0}^{p_\ell - 1} \omega_{p_\ell}^{j(|x| - s)} |j\rangle\right) \otimes |0\rangle.$$
5. Apply $U_{p_\ell}^\dagger$ to $R_{\ell, s}$ for all $(\ell, s)$ in parallel (depth $\le 164$), producing $|\psi_{\ell, s}(x)\rangle := U_{p_\ell}^\dagger |\chi_{\ell, s}(x)\rangle$.

**Exact Orthogonality and Clean Readout:** By Lemma 3.2(1), $U_{p_\ell} |0^{c_\ell + 1}\rangle = |+_{p_\ell}, 0\rangle$, so
$$\langle 0^{c_\ell + 1} | \psi_{\ell, s}(x) \rangle = \langle +_{p_\ell}, 0 | \chi_{\ell, s}(x) \rangle = \frac{1}{p_\ell} \sum_{j=0}^{p_\ell - 1} \omega_{p_\ell}^{j(|x| - s)} = \begin{cases} 1 & \text{if } |x| \equiv s \pmod{p_\ell}, \\ 0 & \text{if } |x| \not\equiv s \pmod{p_\ell}. \end{cases}$$
Because $|\psi_{\ell, s}(x)\rangle$ is a unit vector:
- If $|x| \equiv s \pmod{p_\ell}$, then $|\psi_{\ell, s}(x)\rangle = |0^{c_\ell + 1}\rangle$ identically.
- If $|x| \not\equiv s \pmod{p_\ell}$, then $|\psi_{\ell, s}(x)\rangle$ lies strictly in $\mathrm{span}\{|y\rangle : y \in \{0,1\}^{c_\ell + 1} \setminus \{0^{c_\ell + 1}\}\}$ (note that $|0^{c_\ell}, 1\rangle$ may have nonzero amplitude, which is why we test all $c_\ell + 1$ qubits!).

Therefore, applying clean $\mathrm{NOR}_{c_\ell + 1}$ (Lemma 2.3, depth $\le 38$, total size $\sum_\ell p_\ell \cdot O(c_\ell \log(c_\ell + 1))$) to all $c_\ell + 1$ qubits of $R_{\ell, s}$ with target $b_{\ell, s}$ maps $|\psi_{\ell, s}(x)\rangle |0\rangle \mapsto |\psi_{\ell, s}(x)\rangle |\mathbf{1}[|x| \equiv s \pmod{p_\ell}]\rangle$ with **zero entanglement** between $R_{\ell, s}$ and $b_{\ell, s}$. Applying $V_{\mathrm{CRT}}^\dagger$ restores every $R_{\ell, s}$ and all fan-out ancillas identically to $|0\rangle$ by Observation 2.1!
- **Step 2 Depth:** $\le 2(164 + 1 + 4 + 1 + 164) + 38 = 706$.
- **Step 2 Size:** $O(M K + \mathrm{polylog}(n))$. By Lemma 3.1(4), $K = O(\log^2 n \log\log n)$, so
  $$M \cdot K = O\!\left(\frac{n(\log\log n)^2}{\log^2 n} + (\log\log n)^2\right) \cdot O(\log^2 n \log\log n) = O\bigl(n(\log\log n)^3\bigr) = o(n \log n).$$

#### Step 3 — Self-Contained Exact CRT Reconstruction and Threshold Comparison

- **Step 3a (CRT summands $a_1, \dots, a_L$):** For each $1 \le \ell \le L$ and $0 \le s < p_\ell$, let $M_\ell := M_{\mathrm{CRT}} / p_\ell$ and precompute the $W$-bit classical integer
  $$C_{\ell, s} := \bigl(s \cdot M_\ell \cdot (M_\ell^{-1} \bmod p_\ell)\bigr) \bmod M_{\mathrm{CRT}} \in \{0, \dots, M_{\mathrm{CRT}} - 1\},$$
  with bits $C_{\ell, s, r} \in \{0, 1\}$ ($0 \le r < W$). Because $\sum_{s=0}^{p_\ell - 1} b_{\ell, s} = 1$ for every $\ell$, bit $r$ of the unique active summand $a_\ell := \sum_{s=0}^{p_\ell - 1} b_{\ell, s} C_{\ell, s}$ is $a_{\ell, r} = \bigoplus_{s : C_{\ell, s, r} = 1} b_{\ell, s}$.
  Fan out each $b_{\ell, s}$ to at most $W$ copies (depth $1$, size $\le L p_L (W+1)$), compute all $L W$ parities $a_{\ell, r}$ in parallel via $\mathrm{PA}$ (Lemma 2.2(2), depth $\le 3$, size $O(L W p_L)$), and uncompute the fan-outs of $b_{\ell, s}$ (depth $1$).
  *(Depth $\le 5$, size $O(L W p_L) = O(\log^3 n)$.)*

- **Step 3b (Exact sum $S = \sum_{\ell=1}^L a_\ell$):**
  1. For each bit position $r \in \{0, \dots, W-1\}$ in parallel, apply clean $\mathrm{CO}_L$ (Lemma 2.5, depth $\le 109$, total size $W \cdot O(L^2) = O(\log^3 n)$) to $(a_{1, r}, \dots, a_{L, r})$, producing $L' := \lceil \log_2(L+1) \rceil = O(\log\log n)$ bits $c_{r, 0}, \dots, c_{r, L'-1}$.
  2. Define the $L'$ shifted unsigned integers $u_j := \sum_{r=0}^{W-1} c_{r, j} 2^{r+j}$ ($0 \le j < L'$), each of bit-width $W' := W + L' - 1 = O(\log n)$, satisfying $\sum_{j=0}^{L'-1} u_j = \sum_{\ell=1}^L a_\ell = S$.
  3. Apply the self-contained clean $L'$-number block carry-lookahead adder of Lemma 4.2 to $u_0, \dots, u_{L'-1}$ with $s = \max(2, \lceil \log_2(L'+1) \rceil)$ and $T = \lceil W'/s \rceil \le W' = O(\log n)$.
     - Note $(T+1)s \ge W' + 2 = W + L' + 1 > \log_2 M_{\mathrm{CRT}} + \log_2(L+1) + 1 > \lceil \log_2(L \cdot M_{\mathrm{CRT}}) \rceil = W_S$. Since $0 \le S \le L(M_{\mathrm{CRT}} - 1) < L \cdot M_{\mathrm{CRT}} \le 2^{W_S}$, the low $W_S$ output bits of Lemma 4.2 hold the exact $W_S$-bit binary representation of $S$ (and all bits at positions $\ge W_S$ are identically $0$).
     - Invoking Lemma 4.2 as a clean module yields Step 3b **depth $\le 109 + 903 = 1012$** and **size $O(\log^3 n + \log n (\log\log n)^4 + \log^3 n \log\log n) = O(\log^3 n \log\log n)$**.

- **Step 3c (Exact CRT modular reduction $|x| = S \bmod M_{\mathrm{CRT}}$):**
  By the Chinese Remainder Theorem, $S \equiv \sum_{\ell=1}^L a_\ell \equiv |x| \pmod{p_\ell}$ for every $1 \le \ell \le L$, so $S \equiv |x| \pmod{M_{\mathrm{CRT}}}$. Since $0 \le |x| \le n < M_{\mathrm{CRT}}$ and $0 \le S < L \cdot M_{\mathrm{CRT}}$, there is a unique integer $q^* \in \{0, \dots, L-1\}$ such that $q^* M_{\mathrm{CRT}} \le S < (q^* + 1) M_{\mathrm{CRT}}$, and $|x| = S - q^* M_{\mathrm{CRT}}$.
  1. Fan out each bit of $S$ to $L$ copies (total $L+1$ copies, depth $1$, size $W_S(L+1)$) and compute $g_q := \mathbf{1}[S \ge q M_{\mathrm{CRT}}]$ for $q = 0, \dots, L$ in parallel via clean $\mathrm{GE}_{W_S, q M_{\mathrm{CRT}}}$ (Lemma 2.4(1), depth $\le 88$, total size $O(L W_S^2 \log W_S) = O(\log^3 n \log\log n)$), then uncompute the fan-outs of $S$ (depth $1$). Note $g_0 = 1$ and $g_L = 0$.
  2. Fan out each $g_q$ to one extra copy (depth $1$) and compute the one-hot quotient indicator $h_q := g_q \wedge \neg g_{q+1}$ for $0 \le q \le L-1$ in parallel via $X$ + clean $\mathrm{AND}_2$ + $X$ (depth $\le 41$, size $O(L)$), then uncompute the fan-outs of $g_q$ (depth $1$). Exactly one $q = q^*$ has $h_q = 1$.
  3. Precompute the $W_S$-bit two's-complement constants $D_q := (2^{W_S} - q M_{\mathrm{CRT}}) \bmod 2^{W_S}$ for $0 \le q \le L-1$. Compute the $W_S$-bit integer $D := \bigoplus_{q=0}^{L-1} h_q D_q$ using fan-out + $\mathrm{PA}$ + un-fan-out exactly as in Step 3a (depth $\le 5$, size $O(L W_S) = O(\log^2 n)$).
  4. Apply the clean two-number modular adder of Lemma 4.1 to $S$ and $D$ (depth $\le 241$, size $O(W_S^3 \log W_S) = O(\log^3 n \log\log n)$), producing the $W_S$-bit register holding
     $$(S + D_{q^*}) \bmod 2^{W_S} = (S - q^* M_{\mathrm{CRT}}) \bmod 2^{W_S} = |x|,$$
     since $0 \le S - q^* M_{\mathrm{CRT}} = |x| \le n < M_{\mathrm{CRT}} < 2^{W_S}$.
  - **Step 3c Depth:** $\le 90 + 43 + 5 + 241 = 379$.
  - **Step 3c Size:** $O(\log^3 n \log\log n)$.

#### Step 3d (Target Output) and Step 4 (Global Clean Uncomputation)
- For **$\mathrm{CO}_n$**: apply $m = \lceil \log_2(n+1) \rceil$ parallel $\mathrm{CNOT}$ gates XORing the low $m$ bits of $|x|$ into the target register $|z_0 \cdots z_{m-1}\rangle$ (depth $1$, size $2m$).
- For **$\mathrm{TH}_n^t$** ($1 \le t \le n$): apply clean $\mathrm{GE}_{m, t}$ (Lemma 2.4(1), depth $\le 88$, size $O(m^2 \log m) = O(\log^2 n \log\log n)$) from the low $m$ bits of $|x|$ into the target qubit $|z\rangle$.
- **Step 4:** Apply Steps 3c, 3b, 3a, 2, 1.5, 1 in exact reverse order ($V_{\mathrm{fwd}}^\dagger$). Since every intermediate register holds a deterministic classical basis state for each computational basis input $|x\rangle$ and every internal subroutine restored its own internal ancillas to $|0\rangle$, Observation 2.1 guarantees that all ancillary qubits return identically to $|0\rangle$ with exact $+1$ relative phase.

### 5.3 Total Depth, Size, and Uniformity Summary

- **Total Depth (for all $n \ge 64$, and hence all $n \ge 1$):**
  - Forward depth of $V_{\mathrm{fwd}}$: $\le 109\text{ (Step 1)} + 109\text{ (Step 1.5)} + 706\text{ (Step 2)} + 5\text{ (Step 3a)} + 1012\text{ (Step 3b)} + 379\text{ (Step 3c)} = 2320$.
  - Total depth of $\mathrm{CO}_n$: $\le 2 \cdot 2320 + 1 = 4641 = O(1)$ (and $\le 109$ for $n < 64$).
  - Total depth of $\mathrm{TH}_n^t$: $\le 2 \cdot 2320 + 88 = 4728 = O(1)$ (and $\le 306$ for $n < 64$).
  *(Remark: if Step 3b/3c internal uncomputations are deferred to Step 4 rather than performed inside Lemmas 4.1–4.2, the constant drops further below $3600$; using Lemmas 4.1–4.2 as clean black boxes keeps every module independently clean with an explicit absolute constant $\le 4728$.)*
- **Total Size (for $n \ge 64$):**
  $$S(n) = \underbrace{O(n \log n)}_{\text{Step 1}} + \underbrace{O(n \log\log n)}_{\text{Step 1.5}} + \underbrace{O\bigl(n(\log\log n)^3\bigr)}_{\text{Step 2}} + \underbrace{O(\log^3 n \log\log n)}_{\text{Step 3a–3d}} = O(n \log n),$$
  uniformly over all $1 \le t \le n$.
- **Logspace Uniformity:** Given $(1^n, t)$, all structural parameters $B_1, B_2, r_1, r_2, b_1, b_2$ have $O(\log n)$ bits. Testing primality of $p \le X(n) = O(\log n)$ by trial division uses $O(\log\log n)$ bits of space; accumulating $M_{\mathrm{CRT}} \le n X(n)$ uses $O(\log n)$ bits; computing $M_\ell^{-1} \bmod p_\ell$ uses $O(\log\log n)$ bits; and computing $C_{\ell, s}, q M_{\mathrm{CRT}}, D_q$ uses $O(\log n)$ bits. Every single-qubit gate executed by the circuit (including uncomputation $V_{\mathrm{fwd}}^\dagger$) is one of $H, X, Z$, a dyadic phase $Z(\pm \pi a / 2^k)$ ($0 \le a < 2^k$, $k = O(\log\log n)$), a rational phase $Z(\pm \pi a / p_\ell)$ ($0 \le a < 2 p_\ell$, $p_\ell = O(\log n)$), or $R_y(\pm 2\alpha_{p_\ell})$ specified by the exact $O(\log\log n)$-bit integers $(M_{p_\ell}, p_\ell)$ via $\sin^2\alpha_{p_\ell} = M_{p_\ell}/(4p_\ell)$. Hence the entire circuit family is deterministic logspace-uniform. $\square$

---

## 6. Scope and What Is Not Established

- **Gate-set note (strict compliance with TT11 §2.1):** Takahashi and Tani explicitly define the exact $\mathsf{QNC}^0_f$ model with arbitrary one-qubit gates $U(2)$, $\mathrm{CNOT}$, and unbounded fan-out (`ccc1307-quant.tex` §2.1 lines 294–296, 354–359), and themselves use non-dyadic $U(2)$ rotations in §5 / Appendix A.6 (lines 1486–1493). Our construction uses non-dyadic one-qubit gates $R_y(\pm 2\alpha_p)$ and $Z(\pm \pi a/p)$ ($0 \le a < 2p$, $p \le O(\log n)$), as well as multi-bit dyadic phases $Z(\pm \pi a / 2^k)$ ($0 \le a < 2^k$, $k = O(\log\log n)$), whereas TT11's own constructions for $\mathrm{OR}_n$ and $\mathrm{TH}_n^t$ (Theorems 1–2) used only $\{H, Z(\pm\pi/2^k)\}$. Whether $O(1)$-depth $O(n\log n)$-size exact $\mathrm{TH}_n^t$ is achievable over the strictly restricted dyadic gate set $\{H, Z(\pm\pi/2^k), \mathrm{CNOT}, \mathrm{FO}\}$ alone is not established here.
- **Exact $O(n)$ size (TT11 Open Problem 1):** This proof resolves Open Problem 2 ($O(n\log n)$ size for exact $\mathrm{TH}_n^t$ and $\mathrm{CO}_n$). Whether exact $\mathrm{OR}_n$ or $\mathrm{TH}_n^t$ admits linear $O(n)$ size remains open.
- **Peer review status:** This is a written proof verified by exact symbolic/integer computation (`verify.py`) and internal swarm audit; it has not undergone external peer review.
