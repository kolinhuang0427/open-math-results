# Proof Refuting $\mathrm{REG}$-Dissectibility of $\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$

**Theorem.** Neither $\mathrm{1\text{-}C_=LIN}$ nor $\mathrm{1\text{-}PLIN}$ is $\mathrm{REG}$-dissectible. Specifically, there exists an explicit infinite binary language $D_{\mathrm{bin}} \subseteq \{0, 1\}^+$ such that:
1. $D_{\mathrm{bin}} \in \mathrm{1\text{-}C_=LIN} \cap \mathrm{1\text{-}PLIN}$, and
2. for every regular language $R \subseteq \{0, 1\}^*$, either $|D_{\mathrm{bin}} \cap R| < \infty$ or $|D_{\mathrm{bin}} \setminus R| < \infty$.

*(The same construction immediately yields non-$\mathrm{REG}$-dissectibility over any finite alphabet $\Sigma$ with $|\Sigma| \ge 2$.)*

---

## 1. The Factorial-Computation Language $D$

Let $\Sigma_5 = \{a_0, a_1, a_2, a_3, a_4\}$ and let $\mathcal{F} = (a_0^+ a_1^+ a_2^+ a_3^+ a_4^+)^+ \subseteq \Sigma_5^+$. Every word $w \in \mathcal{F}$ decomposes uniquely into $m \ge 1$ **records** $w = R_1 R_2 \cdots R_m$, where the $t$-th record has the form
$$R_t = a_0^{B_t} a_1^{I_t} a_2^{F_t} a_3^{I'_t} a_4^{F'_t}$$
with strictly positive integer block lengths $B_t, I_t, F_t, I'_t, F'_t \ge 1$.

Define the nonnegative integer polynomial error $\mathrm{SOS}(w) \in \mathbb{Z}_{\ge 0}$ for $w \in \mathcal{F}$ as the sum of the following nonnegative terms:
1. **Initial configuration ($t = 1$):**
   $$E_{\mathrm{init}}(w) := (I_1 - 2B_1)^2 + (F_1 - 2B_1)^2.$$
2. **Per-record step-or-idle disjunction ($1 \le t \le m$):**
   $$P_t(w) := S_1(B_t, I_t, F_t, I'_t, F'_t) \cdot S_2(I_t, F_t, I'_t, F'_t),$$
   where
   $$S_1(B, I, F, I', F') := (I' - I - B)^2 + \big(B(F' - B) - (I' - B)(F - B)\big)^2, \qquad S_2(I, F, I', F') := (I' - I)^2 + (F' - F)^2.$$
3. **Multiplier consistency and record-to-record join ($2 \le t \le m$):**
   $$J_t(w) := (B_t - B_1)^2 + (I_t - I'_{t-1})^2 + (F_t - F'_{t-1})^2.$$
4. **Global length and factorial termination:**
   $$E_{\mathrm{end}}(w) := (m - B_1)^2 + \left(\sum_{t=1}^m B_t - (F'_m - B_1)\right)^2 + \big((F'_m - B_1) - B_1^2\big)^2.$$

Set
$$\mathrm{SOS}(w) := E_{\mathrm{init}}(w) + \sum_{t=1}^m P_t(w) + \sum_{t=2}^m J_t(w) + E_{\mathrm{end}}(w),$$
and define $D := \{w \in \mathcal{F} : \mathrm{SOS}(w) = 0\}$. Let $\phi : \Sigma_5^* \to \{0, 1\}^*$ be the prefix-free monoid homomorphism
$$\phi(a_j) := 0^{j+1} 1 \quad (j \in \{0, 1, 2, 3, 4\}),$$
and define $D_{\mathrm{bin}} := \phi(D) \subseteq \{0, 1\}^+$.

### Lemma 1 (Exact Characterization and Infiniteness of $D$)
For every word $w \in \mathcal{F}$ with records $(B_t, I_t, F_t, I'_t, F'_t)_{t=1}^m$, we have $\mathrm{SOS}(w) = 0$ if and only if there exists an integer $n \ge 1$ such that:
1. $B_t = B_1 = n!$ for every $1 \le t \le m$, and $m = n!$;
2. there is a subset $U \subseteq \{1, \dots, m\}$ of size $|U| = n - 1$ (the factorial-step indices) such that, letting $i_t := 1 + |U \cap \{1, \dots, t-1\}|$ and $i'_t := 1 + |U \cap \{1, \dots, t\}|$, we have
   $$I_t = B_1(i_t + 1), \quad F_t = B_1(i_t! + 1), \quad I'_t = B_1(i'_t + 1), \quad F'_t = B_1(i'_t! + 1)$$
   for all $1 \le t \le m$.

In particular, every block length in $w \in D$ is a positive integer multiple of $n!$, the record count is $m = n!$, $D$ (and hence $D_{\mathrm{bin}}$) is infinite (since for every $n \ge 1$, $n! \ge n - 1$ allows taking $U = \{1, \dots, n-1\}$), and for any fixed $N \ge 1$ only finitely many words in $D$ satisfy $B_1 < N$.

*Proof.* ($\Leftarrow$) Direct substitution gives $E_{\mathrm{init}} = 0$, $J_t = 0$, $P_t = 0$ (via $S_1 = 0$ for $t \in U$ and $S_2 = 0$ for $t \notin U$), $m = n! = B_1$, $\sum_{t=1}^m B_t = m B_1 = B_1^2$, and $F'_m - B_1 = B_1 \cdot n! = B_1^2$, so $\mathrm{SOS}(w) = 0$.

($\Rightarrow$) Suppose $\mathrm{SOS}(w) = 0$. Because every summand in $\mathrm{SOS}(w)$ is a square or a product of sums of squares of integers, every summand is nonnegative and must vanish individually:
- $J_t(w) = 0$ for $2 \le t \le m$ gives $B_t = B_1 =: B \ge 1$ for all $t$, and $(I_t, F_t) = (I'_{t-1}, F'_{t-1})$.
- $E_{\mathrm{init}}(w) = 0$ gives $I_1 = 2B = B(1 + 1)$ and $F_1 = 2B = B(1! + 1)$.
- Inducting on $t = 1, \dots, m$: suppose $I_t = B(i_t + 1)$ and $F_t = B(i_t! + 1)$ for an integer $i_t \ge 1$. Since $P_t(w) = S_1 \cdot S_2 = 0$:
  - If $S_2 = 0$, then $I'_t = I_t = B(i_t + 1)$ and $F'_t = F_t = B(i_t! + 1)$ (idle step, $t \notin U$).
  - If $S_1 = 0$, then $I'_t = I_t + B = B((i_t + 1) + 1)$, and
    $$B(F'_t - B) = (I'_t - B)(F_t - B) = B(i_t + 1) \cdot B(i_t!) = B^2 (i_t + 1)!.$$
    Since $B \ge 1$, canceling $B$ yields $F'_t - B = B(i_t + 1)!$, so $F'_t = B((i_t + 1)! + 1)$ (factorial step, $t \in U$).
- At $t = m$, $F'_m - B = B \cdot n!$ where $n := i'_m = 1 + |U| \ge 1$.
- Finally $E_{\mathrm{end}}(w) = 0$ gives $m = B$ and $B \cdot n! = F'_m - B = B^2$; since $B \ge 1$, this yields $B = n!$ and $m = n!$. Moreover $|U| = n - 1 \le m$, and for fixed $B_1 = n! < N$ there are only finitely many choices of $n$ and $U \subseteq \{1, \dots, n!\}$. $\square$

---

## 2. Membership in $\mathrm{1\text{-}C_=LIN}$ via an Integer $1\mathrm{GPFA}$

### Lemma 2 (Explicit Integer $1\mathrm{GPFA}$ for $D$ and $D_{\mathrm{bin}}$)
There exists a finite-dimensional $1\mathrm{GPFA}$ $N_{\mathrm{bin}} = (Q_{\mathrm{bin}}, \{0, 1\}, \pi_{\mathrm{bin}}, \{T_{\mathrm{bin}}(0), T_{\mathrm{bin}}(1)\}, \eta_{\mathrm{bin}})$ with **integer** entries ($\pi_{\mathrm{bin}} \in \mathbb{Z}^{1 \times |Q_{\mathrm{bin}}|}$, $T_{\mathrm{bin}}(0), T_{\mathrm{bin}}(1) \in \mathbb{Z}^{|Q_{\mathrm{bin}}| \times |Q_{\mathrm{bin}}|}$, $\eta_{\mathrm{bin}} \in \mathbb{Z}^{|Q_{\mathrm{bin}}| \times 1}$) such that for every $y \in \{0, 1\}^*$:
$$p_{N_{\mathrm{bin}}}(y) = \begin{cases} \mathrm{SOS}(w) \in \mathbb{Z}_{\ge 0}, & \text{if } y = \phi(w) \text{ for some (unique) } w \in \mathcal{F}, \\ 1, & \text{otherwise.} \end{cases}$$
Consequently, $p_{N_{\mathrm{bin}}}(y) \in \mathbb{Z}_{\ge 0}$ for all $y \in \{0, 1\}^*$, and $D_{\mathrm{bin}} = \{y \in \{0, 1\}^* : p_{N_{\mathrm{bin}}}(y) = 0\} \in \mathrm{gSL}_=$.

*Proof.* First construct an integer $1\mathrm{GPFA}$ $N_5$ over $\Sigma_5$. Consider the DFA skeleton $\mathcal{A}$ recognizing $\mathcal{F}$ with $11$ non-error states plus sink $\mathrm{ERR}$ ($12$ states total):
$$\mathrm{S}_0 \text{ (start)},\quad \mathrm{R}^{(1)}_0, \dots, \mathrm{R}^{(1)}_4,\quad \mathrm{R}^{(N)}_0, \dots, \mathrm{R}^{(N)}_4,\quad \text{plus sink } \mathrm{ERR},$$
where:
- $\mathrm{S}_0 \xrightarrow{a_0} \mathrm{R}^{(1)}_0$; $\mathrm{R}^{(1)}_j \xrightarrow{a_j} \mathrm{R}^{(1)}_j$ ($0 \le j \le 4$); $\mathrm{R}^{(1)}_j \xrightarrow{a_{j+1}} \mathrm{R}^{(1)}_{j+1}$ ($0 \le j \le 3$);
- $\mathrm{R}^{(1)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$; $\mathrm{R}^{(N)}_j \xrightarrow{a_j} \mathrm{R}^{(N)}_j$ ($0 \le j \le 4$); $\mathrm{R}^{(N)}_j \xrightarrow{a_{j+1}} \mathrm{R}^{(N)}_{j+1}$ ($0 \le j \le 3$); $\mathrm{R}^{(N)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$;
- every undefined transition enters $\mathrm{ERR}$, which self-loops on all $a_j$.

Along any word $w \in \mathcal{F}$ currently inside record $t$, maintain the $11$ integer counters
$$\mathbf{z} = (B, I, F, I', F', B_{\mathrm{ref}}, p_{I'}, p_{F'}, m, s_B, \mathrm{ACC}),$$
where $(B, I, F, I', F')$ count the lengths of $a_0^+, \dots, a_4^+$ in the current record, $B_{\mathrm{ref}} = B_1$, $(p_{I'}, p_{F'}) = (I'_{t-1}, F'_{t-1})$, $m = t - 1$, $s_B = \sum_{r=1}^{t-1} B_r$, and $\mathrm{ACC}$ accumulates $\mathrm{SOS}$ over records $1, \dots, t - 1$:
- On $\mathrm{S}_0 \xrightarrow{a_0} \mathrm{R}^{(1)}_0$ and $\mathrm{R}^{(r)}_0 \xrightarrow{a_0} \mathrm{R}^{(r)}_0$: $B \leftarrow B + 1$.
- On $\mathrm{R}^{(r)}_{j-1} \xrightarrow{a_j} \mathrm{R}^{(r)}_j$ and $\mathrm{R}^{(r)}_j \xrightarrow{a_j} \mathrm{R}^{(r)}_j$ ($j = 1,2,3,4$): increment the $j$-th record counter ($I, F, I', F'$ respectively).
- On $\mathrm{R}^{(1)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$:
  $$\mathrm{ACC} \leftarrow \mathrm{ACC} + E_{\mathrm{init}} + P_1,\quad (B_{\mathrm{ref}}, p_{I'}, p_{F'}, m, s_B) \leftarrow (B, I', F', 1, B),\quad (B, I, F, I', F') \leftarrow (1, 0, 0, 0, 0).$$
- On $\mathrm{R}^{(N)}_4 \xrightarrow{a_0} \mathrm{R}^{(N)}_0$ ($B_{\mathrm{ref}}$ unchanged):
  $$\mathrm{ACC} \leftarrow \mathrm{ACC} + P_t + J_t,\quad (p_{I'}, p_{F'}, m, s_B) \leftarrow (I', F', m + 1, s_B + B),\quad (B, I, F, I', F') \leftarrow (1, 0, 0, 0, 0).$$

Each valid transition $\mathbf{z} \mapsto \Phi_e(\mathbf{z})$ replaces every counter by a fixed polynomial in $\mathbf{z}$ with integer coefficients, while every undefined transition $(s, a_j)$ (entering $\mathrm{ERR}$) maps the constant basis coordinate $(s, 1) \mapsto e_{\mathrm{ERR}}$ with weight $1$ and all non-constant coordinates $(s, \mu)$ ($\mu \neq 1$) to $0$. Define the finite-dimensional subspace
$$\mathcal{V} := \mathbb{Z} \cdot \mathrm{ACC} \;\oplus\; \mathbb{Z}_{\le 6}[B, I, F, I', F', B_{\mathrm{ref}}, p_{I'}, p_{F'}, m, s_B],$$
where $\mathbb{Z}_{\le 6}[\dots]$ is the span of all monomials of **total degree at most $6$** in the $10$ non-$\mathrm{ACC}$ counters ($\dim \mathcal{V} = 1 + \binom{16}{6} = 8{,}009$). In $\mathrm{R}^{(1)}_4$ and $\mathrm{R}^{(N)}_4$, the final output polynomials $\eta_{\mathrm{R}^{(1)}_4}(\mathbf{z}) := \mathrm{ACC} + E_{\mathrm{init}} + P + (1-B)^2 + (B - (F'-B))^2 + ((F'-B) - B^2)^2$ and $\eta_{\mathrm{R}^{(N)}_4}(\mathbf{z}) := \mathrm{ACC} + P + J + ((m+1) - B_{\mathrm{ref}})^2 + ((s_B + B) - (F' - B_{\mathrm{ref}}))^2 + ((F' - B_{\mathrm{ref}}) - B_{\mathrm{ref}}^2)^2$ (as well as the constant $1$) all lie in $\mathcal{V}$, since $\mathrm{ACC}$ enters purely additively as $+1\cdot \mathrm{ACC}$ and every other term has total degree $\le 6$ in the $10$ non-$\mathrm{ACC}$ counters ($\deg(P) = 6$, $\deg((F' - B_{\mathrm{ref}} - B_{\mathrm{ref}}^2)^2) = 4$, and all remaining squares have total degree $2$). Under every valid edge substitution $\Phi_e$, each of the $10$ non-$\mathrm{ACC}$ counters is substituted by a polynomial of total degree at most $1$ in those $10$ counters (so $\Phi_e^*(\mathbb{Z}_{\le 6}[\dots]) \subseteq \mathbb{Z}_{\le 6}[\dots]$), while $\Phi_e^*(\mathrm{ACC}) \in \mathrm{ACC} + \mathbb{Z}_{\le 6}[\dots] \subseteq \mathcal{V}$ (since $E_{\mathrm{init}} + P_1$ and $P + J$ lie in $\mathbb{Z}_{\le 6}[\dots]$). Hence $\Phi_e^*(\mathcal{V}) \subseteq \mathcal{V}$ for every edge $e$, so the backward closure under pullback along all transitions of $\mathcal{A}$ of $\{\eta_{\mathrm{R}^{(1)}_4}, \eta_{\mathrm{R}^{(N)}_4}\}$ together with the constant $1$ per state is a **finite** set of monomials $\mathcal{M}_s$ per state $s$ (exploiting the per-state zero-counter invariants along reachable paths of $\mathcal{A}$ yields the exact minimal closed basis size $\sum_s |\mathcal{M}_s| + 1 = 830$ states, computed and verified in `verify.py`). Defining $\pi_5$ to have $1$ at $(\mathrm{S}_0, 1)$, $T_5(a_j)$ as the linear pullback matrix on $\bigoplus_s \mathbb{Z}^{\mathcal{M}_s} \oplus \mathbb{Z} e_{\mathrm{ERR}}$, and $\eta_5$ to evaluate $\eta_{\mathrm{R}^{(1)}_4}$ on $\mathrm{R}^{(1)}_4$, $\eta_{\mathrm{R}^{(N)}_4}$ on $\mathrm{R}^{(N)}_4$, and $1$ on $(\text{other state}, 1)$ (including $e_{\mathrm{ERR}}$) yields $p_{N_5}(w) = \mathrm{SOS}(w)$ for $w \in \mathcal{F}$ and $p_{N_5}(w) = 1$ for $w \notin \mathcal{F}$.

To lift $N_5$ to $\{0, 1\}$, observe $\phi(a_j) = 0^{j+1} 1$ is uniquely decodable in real time: track the count $k \in \{0, 1, 2, 3, 4, 5\}$ of consecutive $0$'s read since the last $1$ (or start) alongside each non-error basis coordinate $(i, k)$ ($6$ copies of the $829$ non-error states, plus $1$ sink $\mathrm{ERR}_{\mathrm{bin}}$, total $4{,}975$ states), where $\mathrm{ERR}_{\mathrm{bin}}$ self-loops with weight $1$ on both $0$ and $1$:
- Reading $0$ shifts $(i, k) \mapsto (i, k+1)$ for $k < 5$, sends $(\text{const}_s, 5) \mapsto \mathrm{ERR}_{\mathrm{bin}}$ with weight $1$, and maps non-constant $(i, 5) \mapsto 0$ (rejecting $\ge 6$ consecutive $0$'s).
- Reading $1$ sends $(\text{const}_s, 0) \mapsto \mathrm{ERR}_{\mathrm{bin}}$ with weight $1$ and non-constant $(i, 0) \mapsto 0$ (rejecting adjacent $1$'s or leading $1$), and for $1 \le k \le 5$ applies $T_5(a_{k-1})$ from $(i, k)$ to $(j, 0)$ (mapping $e_{\mathrm{ERR}}$ to $\mathrm{ERR}_{\mathrm{bin}}$).
- $\eta_{\mathrm{bin}}$ agrees with $\eta_5$ on $k = 0$ states (in particular, the empty string $\lambda$ sits at $((\mathrm{S}_0, 1), 0)$ and is rejected via $\eta_5((\mathrm{S}_0, 1)) = 1$), equals $1$ on $\mathrm{ERR}_{\mathrm{bin}}$, and equals $1$ on $(\text{const}_s, k)$ for $k \in \{1..5\}$ (rejecting trailing $0$'s).

Since $\phi$ is injective, $p_{N_{\mathrm{bin}}}(\phi(w)) = p_{N_5}(w) = \mathrm{SOS}(w)$ for $w \in \mathcal{F}$, and $p_{N_{\mathrm{bin}}}(y) = 1$ for $y \notin \phi(\mathcal{F})$. $\square$

---

## 3. Explicit Normalization to $\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$

### Lemma 3 ($D_{\mathrm{bin}} \in \mathrm{1\text{-}C_=LIN} \cap \mathrm{1\text{-}PLIN}$)
For every integer $1\mathrm{GPFA}$ $N$ over $\{0, 1\}$ with $p_N(y) \in \mathbb{Z}_{\ge 0}$ for all $y \in \{0, 1\}^*$, the zero-set $L = \{y : p_N(y) = 0\}$ belongs to both $\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$.

*Proof.* First, $L \in \mathrm{gSL}_= = \mathrm{SL}_= = \mathrm{1\text{-}C_=LIN}$ by `arXiv:cs/0310046` (`Theorem cequallin-slrateq`, `L2025`, and `L624–625`).

Second, we give the explicit Turakainen normalization placing $L$ in $\mathrm{SL}_> = \mathrm{1\text{-}PLIN}$ (`Theorem 1plin-rstcl-complete`, `L1556`). Since $p_N(y) \in \mathbb{Z}_{\ge 0}$, we have $1 - 2 p_N(y) \ge 1 > 0$ when $p_N(y) = 0$, and $1 - 2 p_N(y) \le -1 < 0$ when $p_N(y) \ge 1$. Write $d = |Q_{\mathrm{bin}}|$ and construct a $(d+2)$-dimensional integer $1\mathrm{GPFA}$ $N'$ computing $p_{N'}(y) = 1 - 2 p_N(y)$ with $\eta' = e_{d+2} \in \{0, 1\}^{d+2}$:
- Maintain state vector $(1, v, 1 - 2 z) \in \mathbb{Z}^{1 + d + 1}$ where $v = \pi_{\mathrm{bin}} T_{\mathrm{bin}}(y)$ and $z = \pi_{\mathrm{bin}} T_{\mathrm{bin}}(y) \eta_{\mathrm{bin}}$, via initial vector $\pi' = (1, \pi_{\mathrm{bin}}, 1 - 2 \pi_{\mathrm{bin}} \eta_{\mathrm{bin}})$ and block matrices
  $$T'(\sigma) = \begin{pmatrix} 1 & 0 & 1 \\ 0 & T_{\mathrm{bin}}(\sigma) & -2 T_{\mathrm{bin}}(\sigma)\eta_{\mathrm{bin}} \\ 0 & 0 & 0 \end{pmatrix}, \qquad \eta' = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.$$
By induction on $|y|$, $\pi' T'(y) = (1, \pi_{\mathrm{bin}} T_{\mathrm{bin}}(y), 1 - 2 p_N(y))$, so $\pi' T'(y) \eta' = 1 - 2 p_N(y)$ and $\eta' \in \{0, 1\}^{d'}$ ($d' = d + 2$).

Now let $m := d' + 2 \ge 4$, and embed each $T'(\sigma)$ into an $m \times m$ zero-row-sum, zero-column-sum integer matrix $A(\sigma)$ and zero-sum row vector $\pi'' \in \mathbb{Z}^{1 \times m}$ by setting
$$A(\sigma) := \begin{pmatrix} 0 & 0 & 0 \\ r(\sigma) & T'(\sigma) & 0 \\ s(\sigma) & c(\sigma) & 0 \end{pmatrix}, \qquad \pi'' := \Big(-\sum_{i=1}^{d'} \pi'_i,\; \pi',\; 0\Big), \qquad \eta'' := \begin{pmatrix} 0 \\ \eta' \\ 0 \end{pmatrix} \in \{0, 1\}^m,$$
where $r(\sigma)_i = -\sum_j T'(\sigma)_{i,j}$, $c(\sigma)_j = -\sum_i T'(\sigma)_{i,j}$, and $s(\sigma) = \sum_{i,j} T'(\sigma)_{i,j}$. Then $A(\sigma)\mathbf{1} = 0$, $\mathbf{1}^T A(\sigma) = 0$, and $\pi'' \mathbf{1} = 0$. Pick integers $K \ge \max_{\sigma, i, j} |A(\sigma)_{i,j}| + 1$ and $\alpha \ge \max_i |\pi''_i| + 1$, let $J = \mathbf{1}\mathbf{1}^T$, and set
$$\tilde{\pi}_0 := \frac{1}{m \alpha}(\pi'' + \alpha \mathbf{1}^T), \qquad \tilde{T}_0(\sigma) := \frac{1}{m K}(A(\sigma) + K J), \qquad \tilde{\eta}_0 := \eta'' \in \{0, 1\}^m.$$
Every entry of $\tilde{\pi}_0$ and $\tilde{T}_0(\sigma)$ is strictly positive rational and every row sums to $1$. Since $A(\sigma) J = J A(\sigma) = 0$ and $J^2 = m J$, we have $\tilde{T}_0(y) = (mK)^{-|y|}(A(y) + K^{|y|} m^{|y|-1} J)$ for $|y| \ge 1$ (and $I$ for $|y|=0$), and $\mathbf{1}^T \eta'' = 1$, $\pi'' \mathbf{1} = 0$, so for every $y \in \{0, 1\}^*$:
$$\tilde{\pi}_0 \tilde{T}_0(y) \tilde{\eta}_0 = \frac{1}{m} + \frac{1}{m \alpha (mK)^{|y|}} (1 - 2 p_N(y)).$$
Adding one absorbing accepting dummy state with initial weight $1 - \beta$ where $\beta := \frac{m}{2(m-1)} \in (0, 1)$ shifts the cut point to exactly $1/2$:
$$p_{\tilde{N}}(y) = \beta \tilde{\pi}_0 \tilde{T}_0(y) \tilde{\eta}_0 + (1 - \beta) = \frac{1}{2} + \frac{1}{2(m-1)\alpha(mK)^{|y|}}(1 - 2 p_N(y)),$$
which is $> 1/2$ if and only if $p_N(y) = 0$, i.e., $y \in D_{\mathrm{bin}}$. Thus $D_{\mathrm{bin}} \in \mathrm{SL}_> = \mathrm{1\text{-}PLIN}$. $\square$

---

## 4. Non-$\mathrm{REG}$-Dissectibility of $D_{\mathrm{bin}}$

### Lemma 4 (Finite Power Lemma)
Let $Q$ be a finite set of size $q \ge 1$ and let $e := q!$. For every map $\tau : Q \to Q$ and every integer $k \ge 1$, $\tau^{k e} = \tau^e$.

*Proof.* For each $x \in Q$, the sequence $x, \tau(x), \tau^2(x), \dots$ enters a cycle of some length $c \in \{1, \dots, q\}$ after at most $q - c \le q - 1 \le q! = e$ steps. Since $c \mid q! = e$, we have $(k - 1)e \equiv 0 \pmod c$, so $\tau^{ke}(x) = \tau^e(x)$. $\square$

### Proof of Main Theorem (Non-Dissection by Any Regular Language)
Let $R \subseteq \{0, 1\}^*$ be an arbitrary regular language, recognized by a deterministic finite automaton $M = (Q, \{0, 1\}, \delta, s_0, F)$ with $q := |Q| \ge 1$ states, and set $e := q!$. For each $j \in \{0, 1, 2, 3, 4\}$, let $\tau_j : Q \to Q$ be the transition function of $M$ induced by reading $\phi(a_j) = 0^{j+1} 1$:
$$\tau_j(s) := \delta^*(s, 0^{j+1} 1).$$
Let $y \in D_{\mathrm{bin}}$, so $y = \phi(w)$ for a unique $w \in D$ with parameter $n = n(w) \ge 1$ from Lemma 1. Whenever $n \ge q$:
1. Every integer $1, \dots, q$ divides $n!$, so $e = q!$ divides $B_1 = n!$.
2. By Lemma 1, every block length $c \in \{B_t, I_t, F_t, I'_t, F'_t\}$ in every record $R_t$ of $w$ is a positive integer multiple of $n!$, hence a positive integer multiple of $e$.
3. By Lemma 4, reading the $c$-fold repetition $\phi(a_j)^c = (0^{j+1} 1)^c$ induces $\tau_j^c = \tau_j^e$, independent of $c$.
4. Consequently, reading each record $\phi(R_t)$ induces the single fixed map
   $$g := \tau_4^e \circ \tau_3^e \circ \tau_2^e \circ \tau_1^e \circ \tau_0^e : Q \to Q,$$
   independent of $t$ and $n$.
5. Because $w$ has $m = n!$ records and $e \mid n!$, reading the entire word $y = \phi(w)$ applies $g^{n!} = g^e$ (again by Lemma 4). Hence $\delta^*(s_0, y) = g^e(s_0)$ for every $y \in D_{\mathrm{bin}}$ with $n(y) \ge q$.

By Lemma 1, the subset $\{y \in D_{\mathrm{bin}} : n(y) < q\}$ is finite. Therefore:
- if $g^e(s_0) \in F$, then $D_{\mathrm{bin}} \setminus R \subseteq \{y \in D_{\mathrm{bin}} : n(y) < q\}$ is finite;
- if $g^e(s_0) \notin F$, then $D_{\mathrm{bin}} \cap R \subseteq \{y \in D_{\mathrm{bin}} : n(y) < q\}$ is finite.

In either case, $R$ does not dissect $D_{\mathrm{bin}}$. Since $D_{\mathrm{bin}}$ is an infinite language in $\mathrm{1\text{-}C_=LIN} \cap \mathrm{1\text{-}PLIN}$ (Lemmas 1–3), neither $\mathrm{1\text{-}C_=LIN}$ nor $\mathrm{1\text{-}PLIN}$ is $\mathrm{REG}$-dissectible, resolving both open questions of Yamakami and Kato (`arXiv:1202.4883v3`, Section 6, `L625`) in the negative. $\blacksquare$
