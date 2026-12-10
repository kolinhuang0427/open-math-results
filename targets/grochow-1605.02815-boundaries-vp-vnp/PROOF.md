# Settlement of Question 4.5 (ICALP Question 19) and Conjecture 5.1 (`cexp`) of Grochow–Mulmuley–Qiao (2016)

## 1. Source, Exact Verbatim Statements, and Scope

**Primary source:** Joshua A. Grochow, Ketan D. Mulmuley, and Youming Qiao, *"Boundaries of VP and VNP"*, in *43rd International Colloquium on Automata, Languages, and Programming (ICALP 2016)*, LIPIcs Vol. 55, Art. 34, pp. 34:1–34:14 (`DOI:10.4230/LIPIcs.ICALP.2016.34`), and full version `arXiv:1605.02815v1` (May 10, 2016; 31 pp.; cached `tools/.arxiv_cache/eprint/1605.02815/main.tex`).

We settle **two** of the three formal open problems in `arXiv:1605.02815v1` unconditionally:

1. **Question 4.5** (`arXiv:1605.02815v1`, §4.1, lines 1125–1130; identically **Question 19** in *ICALP 2016*, Art. 34) — **SETTLED AFFIRMATIVELY (`YES`, $a = 1$, exact total degree $2^{n+2} - 2 = \Omega(2^n)$):**
   > **Preliminaries (§3.1, lines 748–758; §4.1, lines 1077–1083):** Let $G = \mathrm{SL}(m, \mathbb{F})$ act on $\mathbb{F}[x_1,\dots,x_m]$ by $(\sigma \cdot h)(\mathbf{x}) := h(\sigma^{-1}\mathbf{x})$. A polynomial $f$ is *stable* if $G \cdot f$ is Zariski-closed, and $f$ is a *stable degeneration* of $g$ if $f$ lies in the unique closed $G$-orbit in $\overline{G \cdot g}$. Given a one-parameter subgroup (1-PS) $\lambda : \mathbb{F}^\times \to G$, express $\lambda(t) = A \operatorname{diag}(t^{k_1},\dots,t^{k_m}) A^{-1}$ with $A \in G$ and $k_j \in \mathbb{Z}$ ($\sum_{j=1}^m k_j = 0$); its *total degree* is $\sum_{j=1}^m |k_j|$.
   >
   > **Question 4.5 (ICALP 2016, Question 19):** *"For some positive constant $a$, does there exist a stable degeneration $\{f_n\}$ of some $\{g_n\} \in \mathrm{VP}$, with an $\Omega(2^{n^a})$ or a super-polynomial lower bound on the degree of the canonical Kempf-one-parameter subgroup [Kempf 1978] $\lambda_n$ driving $\{g_n\}$ to $\{f_n\}$?"*
   > *(In ICALP 2016 Question 19, the wording omits "or a super-polynomial" and asks directly for $\Omega(2^{n^a})$; our $\Omega(2^n)$ bound settles both identically with $a = 1$.)*

2. **Conjecture 5.1 (`\label{cexp}`)** (`arXiv:1605.02815v1`, §5, lines 1210–1236) — **DISPROVED UNCONDITIONALLY (under both quantifier readings):**
   > **Setup (§5, lines 1211–1223):** Fix a small enough constant $a > 0$, let $\ell$ be the nearest odd integer to $n^a$, and fix pairwise disjoint odd-size subsets $C_1,\dots,C_k \subseteq [n]$ of size $\ell$ with $k = \lfloor n^{1-a} \rfloor$ (more generally $k \le \lfloor n/\ell \rfloor$ so the disjoint subsets fit in $[n]$). Choose a random regular non-bipartite graph $G_n$ on $n$ vertices with degree $\sqrt{n}$. Let $T_{G_n}$ be the $n \times n$ skew-symmetric Tutte matrix of $G_n$, let $Q$ be the face of $\mathrm{Npt}(\det(T_{G_n}))$ obtained by setting the Edmonds odd-size constraints corresponding to $C_1,\dots,C_k$ to equalities, and let $f_n = \det(T_{G_n})|_Q$.
   >
   > **Conjecture 5.1 (`\label{cexp}`):** *"If $a > 0$ is small enough, then, with a high probability, $f_n$ cannot be expressed as a symbolic determinant of size $\le n^{1+\delta}$, for a small enough positive constant $\delta$."*

3. **Explicit scope boundary (what is NOT claimed):** **Question 4.4 (`\label{qcomplexity}`)** (`arXiv:1605.02815v1`, §4, lines 1064–1075; ICALP 2016 Question 17) — asking whether $\mathrm{VP} = \mathrm{Stable\text{-}VP}$, $\mathrm{VP} = \mathrm{Newton\text{-}VP}$, $\mathrm{VP} = \mathrm{VP}^*$, or $\mathrm{VP}^* = \overline{\mathrm{VP}}$ — **remains open** and is not claimed here.

4. **Distinction from prior literature:** Derksen and Makam (*Adv. Math.* 2020, `arXiv:1902.10773v1`; *J. Eur. Math. Soc.*, `arXiv:2107.06838v1`) proved exponential lower bounds on the *degrees of invariant polynomials* generating the invariant ring or defining the null cone for $\mathrm{SL}(V)$ acting on tuples of cubic forms ($\mathrm{Sym}^3(V)^{\oplus 4}$ and $\mathrm{Sym}^3(V)^{\oplus 3}$) and on $3$-tensor tuples. Those results concern invariant-ring generator degrees on direct sums of representations, not the degree of Kempf's optimal one-parameter subgroup driving a single polynomial $g_n \in \mathrm{VP}$ to a closed $\mathrm{SL}(m_n, \mathbb{F})$-orbit. Theorem 1 directly settles GMQ16's Question 4.5 / ICALP Question 19 for a single homogeneous degree-$6$ polynomial family $\{g_n\} \in \mathrm{VP}$.

---

## 2. Theorem 1 — Affirmative Resolution of Question 4.5 (ICALP Question 19)

### 2.1. Explicit Family and Statement

Let $\mathbb{F}$ be an algebraically closed field of characteristic $0$ (in particular $\mathbb{F} = \mathbb{C}$, the explicit setting of `arXiv:1605.02815v1` §4.1, line 1097; see Remark 2.1 for positive characteristic $p \notin \{2, 3\}$).

For every integer $n \ge 1$, set $N := n + 1 \ge 2$ and $m_n := 2N = 2n + 2$, with variable tuple $\mathbf{z} = (z_1,\dots,z_{2N}) := (x_1,\dots,x_N, y_1,\dots,y_N)$. Define the homogeneous degree-$6$ polynomials in $\mathbb{F}[\mathbf{z}]$:
$$f_n(\mathbf{x}, \mathbf{y}) := \sum_{r=1}^{N-1} x_r^4 x_{r+1}^2 \;+\; \sum_{r=1}^{N-1} y_r^4 y_{r+1}^2 \;+\; x_N^3 y_N^3, \qquad g_n(\mathbf{x}, \mathbf{y}) := f_n(\mathbf{x}, \mathbf{y}) + x_N^6.$$

**Theorem 1.** *For every integer $n \ge 1$ and $G_n := \mathrm{SL}(2N, \mathbb{F})$:*
1. *(Small circuits)* $\{g_n\} \in \mathrm{VP}$ (and $\{f_n\} \in \mathrm{VP}$): each $g_n$ has $m_n = 2n + 2$ variables, constant degree $6$, and $2n + 2$ monomials with coefficient $1$, computable by a depth-$2$ $\Sigma\Pi$ arithmetic formula of size $O(n)$.
2. *(Stable degeneration)* $f_n \in \overline{G_n \cdot g_n}$, the orbit $G_n \cdot f_n$ is Zariski-closed in $\mathrm{Sym}^6((\mathbb{F}^{2N})^*)$, and $g_n \notin G_n \cdot f_n$. Thus $f_n$ lies in the unique closed $G_n$-orbit inside $\overline{G_n \cdot g_n}$, i.e., $\{f_n\}$ is a stable degeneration of $\{g_n\}$.
3. *(Universal exponential lower bound on every driving 1-PS)* Every algebraic one-parameter subgroup $\lambda : \mathbb{F}^\times \to \mathrm{SL}(2N, \mathbb{F})$ such that $\lim_{t \to 0} \lambda(t) \cdot g_n$ exists and lies in $G_n \cdot f_n$ is conjugate in $G_n$ to $\lambda_n^*(t^r)$ for some nonzero integer $r \in \mathbb{Z} \setminus \{0\}$, where $\lambda_n^*$ has diagonal exponents $\pm((-2)^{r'-1}, -(-2)^{r'-1})_{r'=1}^N$. Consequently, the total degree of $\lambda$ satisfies
   $$\sum_{j=1}^{2N} |k_j| = |r| \cdot \bigl(2^{N+1} - 2\bigr) \ge 2^{n+2} - 2 = \Omega(2^n)$$
   (and $\max_j |k_j| = |r| \cdot 2^{N-1} \ge 2^n$). In particular, every canonical Kempf one-parameter subgroup $\lambda_n$ driving $g_n$ into $G_n \cdot f_n$ (Kempf 1978, Theorem 3.4) is indivisible ($|r| = 1$) and has total degree **exactly** $2^{n+2} - 2 = \Omega(2^n)$.

*Conceptual consequence for GMQ16's program:* Theorem 1 answers Question 4.5 (ICALP Question 19) affirmatively with $a = 1$, matching GMQ16's $2^{O(m_n)}$ upper bound in Theorem 7 (`\label{thmk1}`) up to the constant in the exponent. It rules out proving $\mathrm{Stable\text{-}VP} = \mathrm{VP}$ by establishing a polynomial upper bound on the Kempf 1-PS degree (via GMQ16 Lemma 4.3 `\label{lstrassen}`). At the same time, because $\{f_n\}$ itself lies in $\mathrm{VP}$, Theorem 1 shows that an exponential lower bound on the canonical Kempf 1-PS degree does not by itself force the stable degeneration $\{f_n\}$ outside $\mathrm{VP}$.

### 2.2. Proof of Theorem 1

Fix $n \ge 1$, $N = n + 1 \ge 2$, and $m = 2N$. For an exponent vector $\alpha = (\alpha_{x_1},\dots,\alpha_{x_N}, \alpha_{y_1},\dots,\alpha_{y_N}) \in \mathbb{Z}_{\ge 0}^{2N}$, write $\mathbf{z}^\alpha = \prod_{r=1}^N x_r^{\alpha_{x_r}} y_r^{\alpha_{y_r}}$. Let
$$M_r := 4 e_{x_r} + 2 e_{x_{r+1}}, \quad N_r := 4 e_{y_r} + 2 e_{y_{r+1}} \quad (1 \le r \le N - 1), \qquad L := 3 e_{x_N} + 3 e_{y_N}, \qquad \gamma := 6 e_{x_N}.$$
Then $S := \operatorname{supp}(f_n) = \{M_1,\dots,M_{N-1}, N_1,\dots,N_{N-1}, L\}$ ($|S| = 2N - 1$) and $S_g := \operatorname{supp}(g_n) = S \cup \{\gamma\}$ ($|S_g| = 2N$).

Part (1) is immediate: $g_n$ is a sum of $2N = 2n + 2$ degree-$6$ monomials with coefficient $1$.

#### Step 1: Explicit 1-PS showing $f_n \in \overline{G_n \cdot g_n}$.
Define the primitive integer vector $k^* \in \mathbb{Z}^{2N}$ by
$$k^*_{x_r} := (-2)^{r-1}, \qquad k^*_{y_r} := -(-2)^{r-1} \qquad (1 \le r \le N).$$
Observe three immediate properties of $k^*$:
- $\sum_{j=1}^{2N} k^*_j = \sum_{r=1}^N \bigl((-2)^{r-1} - (-2)^{r-1}\bigr) = 0$.
- $\gcd(k^*_1,\dots,k^*_{2N}) = 1$ since $k^*_{x_1} = 1$.
- All $2N$ entries of $k^*$ are pairwise distinct: for $r \neq s$, $|k^*_{x_r}| = |k^*_{y_r}| = 2^{r-1} \neq 2^{s-1} = |k^*_{x_s}| = |k^*_{y_s}|$, while $k^*_{x_r} = -k^*_{y_r} \neq 0$.

Set $\varepsilon_N := (-1)^N \in \{+1, -1\}$ and define the algebraic 1-PS $\lambda_n^* : \mathbb{F}^\times \to \mathrm{SL}(2N, \mathbb{F})$ by
$$\lambda_n^*(t) := \operatorname{diag}\bigl(t^{\varepsilon_N k^*_{x_1}}, \dots, t^{\varepsilon_N k^*_{x_N}}, t^{\varepsilon_N k^*_{y_1}}, \dots, t^{\varepsilon_N k^*_{y_N}}\bigr).$$
Since $\det(\lambda_n^*(t)) = t^{\varepsilon_N \sum_j k^*_j} = 1$, $\lambda_n^*(\mathbb{F}^\times) \subseteq \mathrm{SL}(2N, \mathbb{F})$. Under the action $(\sigma \cdot h)(\mathbf{z}) = h(\sigma^{-1}\mathbf{z})$, $\lambda_n^*(t) \cdot \mathbf{z}^\alpha = t^{-\varepsilon_N \langle k^*, \alpha \rangle} \mathbf{z}^\alpha$. Evaluating $\langle k^*, \alpha \rangle$:
- $\langle k^*, M_r \rangle = 4(-2)^{r-1} + 2(-2)^r = 0$ and $\langle k^*, N_r \rangle = -4(-2)^{r-1} - 2(-2)^r = 0$ for $1 \le r \le N - 1$;
- $\langle k^*, L \rangle = 3(-2)^{N-1} - 3(-2)^{N-1} = 0$;
- $-\varepsilon_N \langle k^*, \gamma \rangle = -(-1)^N \cdot 6(-2)^{N-1} = -(-1)^N (-1)^{N-1} \cdot 3 \cdot 2^N = +3 \cdot 2^N > 0$.

Therefore $\lambda_n^*(t) \cdot g_n = f_n + t^{3 \cdot 2^N} x_N^6$ for all $t \in \mathbb{F}^\times$. This extends to a morphism $\mathbb{A}^1 \to \mathrm{Sym}^6((\mathbb{F}^{2N})^*)$ mapping $0$ to $f_n$, so $\lim_{t \to 0} \lambda_n^*(t) \cdot g_n = f_n$ and hence $f_n \in \overline{G_n \cdot g_n}$.

#### Step 2: Pairwise $L^1$ separation of $S$ and $S_g$.
We check the $L^1$ distance $\|\alpha - \beta\|_1$ for every pair of distinct vectors in $S_g$:
- $\|M_r - M_s\|_1 = 4 + |2 - 4| + 2 = 8$ if $|r - s| = 1$, and $12$ if $|r - s| \ge 2$ (disjoint supports); symmetrically $\|N_r - N_s\|_1 \ge 8$.
- $\|M_r - N_s\|_1 = 12$ for all $r, s$ (disjoint supports).
- $\|M_r - L\|_1 = 4 + |2 - 3| + 3 = 8$ if $r = N - 1$, and $12$ if $r \le N - 2$; symmetrically $\|N_r - L\|_1 \ge 8$.
- $\|\gamma - M_r\|_1 = 4 + |6 - 2| = 8$ if $r = N - 1$, and $12$ if $r \le N - 2$; $\|\gamma - N_r\|_1 = 12$ for all $r$.
- $\|\gamma - L\|_1 = |6 - 3| + |0 - 3| = 6$.

Hence:
$$\|\alpha - \beta\|_1 \ge 8 \quad (\forall \alpha \neq \beta \in S), \qquad \|\alpha - \beta\|_1 \ge 6 \quad (\forall \alpha \neq \beta \in S_g).$$

#### Step 3: Exact rational barycenter and Zariski-closedness of $G_n \cdot f_n$.
Define positive rational weights $w_\alpha > 0$ ($\alpha \in S$) by
$$w_{M_r} = w_{N_r} := \frac{1 - (-1/2)^r}{6} \quad (1 \le r \le N - 1), \qquad w_L := \frac{2 + (-1/2)^{N-1}}{9}.$$
Since $(-1/2)^r \in [-1/2, 1/4]$ for all integers $r \ge 1$, we have $w_{M_r} = w_{N_r} \in [\frac{1}{8}, \frac{1}{4}]$ and $w_L \in [\frac{1}{6}, \frac{1}{4}]$, so every $w_\alpha > 0$. Computing each coordinate of $\sum_{\alpha \in S} w_\alpha \alpha$:
- Coordinate $x_1$: $4 w_{M_1} = 4 \cdot \frac{1 + 1/2}{6} = 1$.
- Coordinate $x_r$ ($2 \le r \le N - 1$): $2 w_{M_{r-1}} + 4 w_{M_r} = \frac{2 - 2(-1/2)^{r-1} + 4 - 4(-1/2)^r}{6} = \frac{6 - 2(-1/2)^{r-1} + 2(-1/2)^{r-1}}{6} = 1$.
- Coordinate $x_N$: $2 w_{M_{N-1}} + 3 w_L = \frac{1 - (-1/2)^{N-1}}{3} + \frac{2 + (-1/2)^{N-1}}{3} = 1$.
- By $x \leftrightarrow y$ symmetry, coordinates $y_1,\dots,y_N$ also equal $1$.

Thus $\sum_{\alpha \in S} w_\alpha \alpha = (1, 1, \dots, 1) =: \mathbf{1}_{2N}$.

**Closedness over $\mathbb{C}$ via the Kempf–Ness Theorem.** Equip $V_{\mathbb{C}} := \mathrm{Sym}^6((\mathbb{C}^{2N})^*)$ with the Bombieri–Weyl (Fischer) Hermitian inner product
$$\left\langle \sum_{|\alpha|=6} a_\alpha \mathbf{z}^\alpha,\; \sum_{|\beta|=6} b_\beta \mathbf{z}^\beta \right\rangle := \sum_{|\alpha|=6} \alpha!\, a_\alpha \overline{b_\alpha}, \qquad \alpha! := \prod_{j=1}^{2N} \alpha_j!.$$
For $A = (A_{ij}) \in \mathfrak{gl}(2N, \mathbb{C})$, the derived action of $(\exp(sA)\cdot P)(\mathbf{z}) = P(\exp(-sA)\mathbf{z})$ at $s = 0$ is
$$(D(A) P)(\mathbf{z}) = -\sum_{i,j=1}^{2N} A_{ij} z_j \frac{\partial P}{\partial z_i}.$$
For any monomials $\mathbf{z}^\alpha, \mathbf{z}^\beta$ and any $1 \le i, j \le 2N$, we have
$$\left\langle z_j \frac{\partial(\mathbf{z}^\alpha)}{\partial z_i}, \mathbf{z}^\beta \right\rangle = \alpha_i (\alpha - e_i + e_j)!\, \delta_{\alpha - e_i + e_j, \beta} = \beta_j \alpha!\, \delta_{\alpha, \beta - e_j + e_i} = \left\langle \mathbf{z}^\alpha, z_i \frac{\partial(\mathbf{z}^\beta)}{\partial z_j} \right\rangle.$$
(When $i = j$ both sides equal $\alpha_i \alpha! \delta_{\alpha, \beta}$; when $i \neq j$ and $\beta = \alpha - e_i + e_j$ with $\alpha_i \ge 1$, $\alpha_i (\alpha_i - 1)! (\alpha_j + 1)! = \alpha_i! (\alpha_j + 1) \alpha_j! = \beta_j \alpha_i! \alpha_j!$; when $\alpha_i = 0$ and $i \neq j$, both sides vanish.) By sesquilinearity, $\langle D(A) P, Q \rangle = \langle P, D(A^*) Q \rangle$ for all $A \in \mathfrak{gl}(2N, \mathbb{C})$, where $A^* = \overline{A}^T$. In particular, for $A \in \mathfrak{su}(2N)$ ($A^* = -A$), $\frac{d}{ds}\|\exp(sA)\cdot P\|^2\big|_{s=0} = 2\operatorname{Re}\langle D(A)P, P \rangle = 0$; since $\mathrm{SU}(2N)$ is connected, $\|\cdot\|$ is $\mathrm{SU}(2N)$-invariant.

Next we exhibit a diagonal rescaling $\operatorname{diag}(d) \in \mathrm{SL}(2N, \mathbb{R}) \subset \mathrm{SL}(2N, \mathbb{C})$ sending $f_n$ to a critical point $f_{\mathrm{crit}} := \operatorname{diag}(d) \cdot f_n$. Set $s_\alpha := \frac{1}{2}\ln(w_\alpha / \alpha!) \in \mathbb{R}$ for $\alpha \in S$; note that $s_{M_r} = s_{N_r} = \frac{1}{2}\ln(w_{M_r}/48)$ (as $4!2! = 48$) and $s_L = \frac{1}{2}\ln(w_L/36)$ (as $3!3! = 36$). Define $\beta_N := \frac{1}{6} s_L$ and inductively $\beta_r := \frac{1}{4}(s_{M_r} - 2\beta_{r+1})$ for $r = N - 1, \dots, 1$. Set
$$C := -\frac{6}{N}\sum_{r=1}^N \beta_r \in \mathbb{R}, \qquad v_r := \frac{1}{6} C + \beta_r \in \mathbb{R} \quad (1 \le r \le N).$$
Then:
- $6 v_N = C + 6\beta_N = C + s_L$;
- $4 v_r + 2 v_{r+1} = C + (4\beta_r + 2\beta_{r+1}) = C + s_{M_r}$ for every $1 \le r \le N - 1$;
- $2\sum_{r=1}^N v_r = \frac{N}{3} C + 2\sum_{r=1}^N \beta_r = 0$.

Define $d := (e^{-v_1},\dots,e^{-v_N}, e^{-v_1},\dots,e^{-v_N}) \in (\mathbb{R}_{>0})^{2N}$. Then $\det(\operatorname{diag}(d)) = e^{-2\sum_{r=1}^N v_r} = 1$, so $\operatorname{diag}(d) \in \mathrm{SL}(2N, \mathbb{C})$, and
$$f_{\mathrm{crit}}(\mathbf{z}) := (\operatorname{diag}(d) \cdot f_n)(\mathbf{z}) = f_n(e^{v_1} x_1,\dots,e^{v_N} y_N) = \sum_{\alpha \in S} c_\alpha \mathbf{z}^\alpha,$$
where $c_\alpha = e^{C + s_\alpha} > 0$, hence $c_\alpha^2 \alpha! = e^{2C} w_\alpha$ for every $\alpha \in S$.

We check $\langle D(A) f_{\mathrm{crit}}, f_{\mathrm{crit}} \rangle = 0$ for every $A \in \mathfrak{sl}(2N, \mathbb{C})$:
- For any off-diagonal basis matrix $E_{ij}$ ($i \neq j$), every monomial in $D(E_{ij}) f_{\mathrm{crit}}$ has exponent $\alpha - e_i + e_j$ ($\alpha \in S$), which lies at $L^1$-distance $2$ from $\alpha$. By Step 2, all distinct elements of $S$ have $L^1$-distance $\ge 8 > 2$, so $\operatorname{supp}(D(E_{ij}) f_{\mathrm{crit}}) \cap S = \emptyset$, and hence $\langle D(E_{ij}) f_{\mathrm{crit}}, f_{\mathrm{crit}} \rangle = 0$.
- For any traceless diagonal matrix $H = \operatorname{diag}(h_1,\dots,h_{2N}) \in \mathfrak{sl}(2N, \mathbb{C})$ ($\sum_{j=1}^{2N} h_j = 0$),
  $$\langle D(H) f_{\mathrm{crit}}, f_{\mathrm{crit}} \rangle = -\sum_{\alpha \in S} c_\alpha^2 \alpha! \langle h, \alpha \rangle = -e^{2C}\left\langle h,\, \sum_{\alpha \in S} w_\alpha \alpha \right\rangle = -e^{2C}\langle h, \mathbf{1}_{2N} \rangle = 0.$$

By linearity, $\langle D(A) f_{\mathrm{crit}}, f_{\mathrm{crit}} \rangle = 0$ for all $A \in \mathfrak{sl}(2N, \mathbb{C})$, so $\left.\frac{d}{ds}\right|_{s=0} \|\exp(sA)\cdot f_{\mathrm{crit}}\|^2 = 0$ for all $A \in \mathfrak{sl}(2N, \mathbb{C})$. By the **Kempf–Ness Theorem** (Kempf & Ness 1979, Theorem 0.1), the orbit $\mathrm{SL}(2N, \mathbb{C}) \cdot f_{\mathrm{crit}} = \mathrm{SL}(2N, \mathbb{C}) \cdot f_n$ is Zariski-closed in $V_{\mathbb{C}}$.

**Descent to every algebraically closed field $\mathbb{F}$ of characteristic $0$.** Since $f_n$ has integer coefficients, the orbit map $\phi: \mathrm{SL}_{2N} \to \mathrm{Sym}^6((\mathbb{A}^{2N})^*)$, $\sigma \mapsto \sigma \cdot f_n$, is a morphism of $\mathbb{Q}$-varieties. By Chevalley's theorem, the boundary $B := \overline{\phi(\mathrm{SL}_{2N})} \setminus \phi(\mathrm{SL}_{2N})$ is a constructible subset defined over $\mathbb{Q}$ (a finite union of locally closed subsets $\{v : p_i(v) = 0, q_j(v) \neq 0\}$ with $p_i, q_j \in \mathbb{Q}[V]$). By Hilbert's Nullstellensatz, $B(\mathbb{F}) = \emptyset \iff B(\overline{\mathbb{Q}}) = \emptyset \iff B(\mathbb{C}) = \emptyset$. Since $B(\mathbb{C}) = \emptyset$, $G_n \cdot f_n$ is Zariski-closed over every algebraically closed field $\mathbb{F}$ of characteristic $0$.

#### Step 4: Exact Lie algebra stabilizers of $f_n$ and $g_n$.
Let $\mathcal{E} \in \{S, S_g\}$ and $h := \sum_{\alpha \in \mathcal{E}} \mathbf{z}^\alpha$. For any $A = (A_{ij}) \in \mathfrak{sl}(2N, \mathbb{F})$,
$$D(A) h = -\sum_{\alpha \in \mathcal{E}} \langle \operatorname{diag}(A), \alpha \rangle \mathbf{z}^\alpha \;-\; \sum_{i \neq j} A_{ij} \sum_{\substack{\alpha \in \mathcal{E} \\ \alpha_i \ge 1}} \alpha_i \mathbf{z}^{\alpha - e_i + e_j}.$$
We claim that for all $i \neq j$ and $\alpha \in \mathcal{E}$ with $\alpha_i \ge 1$, the shifted exponent $\alpha - e_i + e_j$ occurs *uniquely* among all terms in the right-hand side:
- It cannot equal any $\beta \in \mathcal{E}$, since $\|\alpha - \beta\|_1 = \|e_i - e_j\|_1 = 2$, whereas $\|\alpha - \beta\|_1 \in \{0\} \cup [6, \infty)$ on $\mathcal{E}$ by Step 2.
- It cannot equal $\beta - e_{i'} + e_{j'}$ for any $i' \neq j'$, $\beta \in \mathcal{E}$ with $(\alpha, i, j) \neq (\beta, i', j')$: if $\alpha = \beta$, then $e_j - e_i = e_{j'} - e_{i'}$ forces $(i, j) = (i', j')$; if $\alpha \neq \beta$, then $\|\alpha - \beta\|_1 = \|e_i - e_j - e_{i'} + e_{j'}\|_1 \le 4 < 6$, contradicting Step 2.

Every variable $z_i$ ($1 \le i \le 2N$) appears in some $\alpha \in S \subseteq \mathcal{E}$ with $\alpha_i \in \{2, 3, 4\}$. Since $\operatorname{char}(\mathbb{F}) = 0$ (in fact any $\operatorname{char}(\mathbb{F}) \notin \{2, 3\}$), $\alpha_i \neq 0$ in $\mathbb{F}$, so the isolated coefficient $-A_{ij} \alpha_i = 0$ forces $A_{ij} = 0$ for all $i \neq j$. Thus $A = \operatorname{diag}(a_1,\dots,a_{2N})$ is diagonal, and $D(A) h = 0$ holds if and only if $\langle a, \alpha \rangle = 0$ for all $\alpha \in \mathcal{E}$ (with $\sum_j a_j = 0$).

- For $\mathcal{E} = S$: the equations $4 a_{x_r} + 2 a_{x_{r+1}} = 0$, $4 a_{y_r} + 2 a_{y_{r+1}} = 0$ ($1 \le r \le N-1$), and $3 a_{x_N} + 3 a_{y_N} = 0$ uniquely force $a_{x_r} = (-2)^{r-1} a_{x_1}$ and $a_{y_r} = -(-2)^{r-1} a_{x_1}$ for all $1 \le r \le N$, i.e., $a = a_{x_1} k^*$ (which automatically satisfies $\sum_j a_j = 0$). Hence
  $$\mathfrak{stab}_{\mathfrak{sl}(2N, \mathbb{F})}(f_n) = \mathbb{F} \cdot \operatorname{diag}(k^*), \qquad \dim \mathfrak{stab}_{\mathfrak{sl}(2N, \mathbb{F})}(f_n) = 1.$$
- For $\mathcal{E} = S_g = S \cup \{6 e_{x_N}\}$: we additionally require $6 a_{x_N} = 6(-2)^{N-1} a_{x_1} = 0$, forcing $a_{x_1} = 0$, so
  $$\mathfrak{stab}_{\mathfrak{sl}(2N, \mathbb{F})}(g_n) = \{0\}, \qquad \dim \mathfrak{stab}_{\mathfrak{sl}(2N, \mathbb{F})}(g_n) = 0.$$

#### Step 5: Universal exponential lower bound on every driving 1-PS.
First, $g_n \notin G_n \cdot f_n$: if $g_n = \sigma \cdot f_n$ for some $\sigma \in G_n$, then $\operatorname{Stab}_{G_n}(g_n) = \sigma \operatorname{Stab}_{G_n}(f_n) \sigma^{-1}$, contradicting
$$\dim \operatorname{Stab}_{G_n}(g_n) \le \dim \mathfrak{stab}_{\mathfrak{sl}(2N, \mathbb{F})}(g_n) = 0 < 1 = \dim \lambda_n^*(\mathbb{F}^\times) \le \dim \operatorname{Stab}_{G_n}(f_n).$$
Combined with Steps 1 and 3, this proves Part (2): $G_n \cdot f_n$ is the unique closed orbit in $\overline{G_n \cdot g_n}$ and $g_n \notin G_n \cdot f_n$.

Now let $\lambda : \mathbb{F}^\times \to G_n = \mathrm{SL}(2N, \mathbb{F})$ be **any** algebraic 1-PS such that $\lim_{t \to 0} \lambda(t) \cdot g_n = \tilde{f}_n$ exists and lies in $G_n \cdot f_n$. Write $\tilde{f}_n = \gamma \cdot f_n$ with $\gamma \in G_n$.
1. **$\lambda$ is nontrivial:** if $\lambda(t) \equiv I$, then $g_n = \tilde{f}_n \in G_n \cdot f_n$, impossible.
2. **$\lambda$ stabilizes $\tilde{f}_n$:** let $\psi : \mathbb{A}^1 \to V$ be the unique morphism extending $t \mapsto \lambda(t) \cdot g_n$ ($t \in \mathbb{F}^\times$) with $\psi(0) = \tilde{f}_n$. For every fixed $s \in \mathbb{F}^\times$, the two morphisms $t \mapsto \lambda(s) \cdot \psi(t)$ and $t \mapsto \psi(st)$ agree on the dense open set $\mathbb{F}^\times \subset \mathbb{A}^1$, hence agree at $t = 0$: $\lambda(s) \cdot \tilde{f}_n = \psi(0) = \tilde{f}_n$. Therefore $\lambda(\mathbb{F}^\times) \subseteq \operatorname{Stab}_{G_n}(\tilde{f}_n) = \gamma \operatorname{Stab}_{G_n}(f_n) \gamma^{-1}$.
3. **Conjugation into $T_1 = \lambda_n^*(\mathbb{F}^\times)$:** define the nontrivial 1-PS $\mu(t) := \gamma^{-1} \lambda(t) \gamma$; then $\mu(\mathbb{F}^\times) \subseteq \operatorname{Stab}_{G_n}(f_n)$. Let $H := \operatorname{Stab}_{G_n}(f_n)_{\mathrm{red}}^\circ$ be the identity component of the reduced stabilizer subgroup. Since $\mathbb{F}^\times$ is connected, $\mu(\mathbb{F}^\times) \subseteq H$. Because $H$ is a smooth connected closed subgroup of $G_n$, $\dim H = \dim \operatorname{Lie}(H) \le \dim \mathfrak{stab}_{\mathfrak{sl}(2N, \mathbb{F})}(f_n) = 1$, while $T_1 := \lambda_n^*(\mathbb{F}^\times) \subseteq H$ is a closed connected $1$-dimensional subgroup. As $H$ is irreducible of dimension $1$, $H = T_1$.
4. **Exact exponent scaling:** the morphism $\lambda_n^* : \mathbb{F}^\times \to T_1$ is an isomorphism of algebraic groups, with regular inverse $\operatorname{diag}(d_1,\dots,d_{2N}) \mapsto d_1^{\varepsilon_N}$ (since $\varepsilon_N k^*_{x_1} = \varepsilon_N \in \{\pm 1\}$). Hence $(\lambda_n^*)^{-1} \circ \mu : \mathbb{F}^\times \to \mathbb{F}^\times$ is a nontrivial algebraic group endomorphism of $\mathbb{F}^\times$, so it is $t \mapsto t^r$ for some nonzero integer $r \in \mathbb{Z} \setminus \{0\}$. Thus
   $$\gamma^{-1} \lambda(t) \gamma = \lambda_n^*(t^r) = \operatorname{diag}\bigl(t^{r \varepsilon_N k^*_1}, \dots, t^{r \varepsilon_N k^*_{2N}}\bigr) \qquad (\forall t \in \mathbb{F}^\times).$$
5. **Total degree lower bound:** writing $\lambda(t) = A \operatorname{diag}(t^{k_1},\dots,t^{k_{2N}}) A^{-1}$ with $A \in G_n$ and $k_j \in \mathbb{Z}$, comparing characteristic polynomials $\det(z I - \lambda(t)) = \det(z I - \gamma^{-1}\lambda(t)\gamma)$ in $\mathbb{F}[t, t^{-1}][z]$ shows that the multisets $\{k_1,\dots,k_{2N}\}$ and $\{r \varepsilon_N k^*_1,\dots,r \varepsilon_N k^*_{2N}\}$ coincide. Therefore
   $$\sum_{j=1}^{2N} |k_j| = |r| \sum_{j=1}^{2N} |k^*_j| = |r| \cdot 2 \sum_{j=0}^{N-1} 2^j = |r| \cdot (2^{N+1} - 2) \ge 2^{n+2} - 2 = \Omega(2^n),$$
   and $\max_j |k_j| = |r| \cdot 2^{N-1} \ge 2^n$. By Kempf (1978, Theorem 3.4), every canonical Kempf 1-PS $\lambda_n$ driving $g_n$ into the closed orbit $G_n \cdot f_n$ is indivisible ($|r| = 1$), so its total degree equals $2^{n+2} - 2$ identically. $\square$

**Remark 2.1 (Independent torus-centralizer proof & positive characteristic $p \notin \{2, 3\}$).** Because the $1$-dimensional torus $T_1 = \lambda_n^*(\mathbb{F}^\times) \subseteq \operatorname{Stab}_{G_n}(f_n)$ has $2N$ pairwise distinct weights $\varepsilon_N k^*_1,\dots,\varepsilon_N k^*_{2N}$, its centralizer $\operatorname{Cent}_{G_n}(T_1)$ is the full diagonal maximal torus $T \subset \mathrm{SL}(2N, \mathbb{F})$. By Luna (1975, Corollaire 1) / Kempf (1978, Corollary 4.5) in characteristic $0$, and Richardson (1982, Theorem C) / Bate–Martin–Röhrle (2005) in arbitrary characteristic, $G_n \cdot f_n$ is closed if and only if $T \cdot f_n$ is closed. For any diagonal 1-PS $\nu(t) = \operatorname{diag}(t^{a_1},\dots,t^{a_{2N}}) \in T$ ($\sum_j a_j = 0$), $\lim_{t\to 0}\nu(t)\cdot f_n$ exists iff $\langle a, \alpha \rangle \le 0$ for all $\alpha \in S$; multiplying by $w_\alpha > 0$ and summing gives $0 \ge \sum_{\alpha \in S} w_\alpha \langle a, \alpha \rangle = \langle a, \mathbf{1}_{2N} \rangle = 0$, forcing $\langle a, \alpha \rangle = 0$ for all $\alpha \in S$ and hence $\nu(t)\cdot f_n = f_n$. Thus $T \cdot f_n$ (and hence $G_n \cdot f_n$) is closed. Since Steps 1, 2, 4, and 5 use only $2, 3, 4, 6 \neq 0$ in $\mathbb{F}$, Theorem 1 holds verbatim over every algebraically closed field $\mathbb{F}$ of characteristic $p \notin \{2, 3\}$.

---

## 3. Theorem 2 — Unconditional Disproof of Conjecture 5.1 (`cexp`)

We disprove Conjecture 5.1 (`\label{cexp}`) under **both** possible quantifier readings:
- **Part (a)** proves that on GMQ16's literal random $\sqrt{n}$-regular non-bipartite graph model, for *every* $0 < a < 1/4$ (hence for all sufficiently small $a > 0$), $Q = \emptyset$ and $f_n = \det(T_{G_n})|_Q \equiv 0$ with probability $1 - O(n^{2a - 1/2}) = 1 - o(1)$, giving $\operatorname{dc}(f_n) = 1 \le n^{1+\delta}$ for **every** $\delta \ge 0$ (even if $\delta = \delta(a)$ depends on $a$).
- **Part (b)** shows that even when the density defect is removed completely — for **every** simple graph $G$ on an even number $n$ of vertices (including $K_n$, dense random graphs $G(n, 1/2)$ where $f_n \not\equiv 0$, and GMQ16's deterministic Ramanujan graph construction on lines 1304–1317, regardless of whether $f_n$ vanishes) and **any** pairwise disjoint odd-size subsets $C_1,\dots,C_k \subseteq [n]$ of sizes $\le \ell$ — there is an explicit division-free affine-linear symbolic matrix $\mathcal{M}$ of size at most $\frac{\ell^2 + 27}{4} n$ satisfying $\det(\mathcal{M}) = \det(T_G)|_Q$ identically. For $\ell = n^a + O(1)$, this gives $\operatorname{dc}(\det(T_{G_n})|_Q) \le (\frac{1}{4} + o(1)) n^{1+2a}$, deterministically refuting the fixed-$\delta$ reading of Conjecture 5.1 for *every* graph whenever $0 < a < \delta/2$.

### 3.1. Newton Polytope of $\det(T_G)$ and Edmonds Odd-Cut Faces

Let $G = ([n], E)$ be a simple graph on $n$ vertices, with $n \times n$ skew-symmetric Tutte matrix $T_G$: for $u < v$, $(T_G)_{u, v} = x_{\{u,v\}}$ and $(T_G)_{v, u} = -x_{\{u,v\}}$ if $\{u, v\} \in E$, and $0$ otherwise. If $n$ is odd, $\det(T_G) \equiv 0$ identically; assume henceforth that $n$ is even.

**Lemma 3.1.** *$\mathrm{Npt}(\det(T_G)) = 2\,\mathrm{Npt}(\operatorname{Pf}(T_G))$. Moreover, for pairwise disjoint odd-size subsets $C_1,\dots,C_k \subseteq [n]$, let $Q' := \{x \in \mathrm{Npt}(\operatorname{Pf}(T_G)) : \sum_{e \sim C_i} x_e = 1 \;\forall i \in [k]\}$ and $Q := \{z \in \mathrm{Npt}(\det(T_G)) : \sum_{e \sim C_i} z_e = 2 \;\forall i \in [k]\}$ be the faces obtained by setting the Edmonds odd-size constraints for $C_1,\dots,C_k$ to equalities. Then $Q = 2 Q'$ and $\det(T_G)|_Q = (\operatorname{Pf}(T_G)|_{Q'})^2$.*

*Proof.* If $G$ has no perfect matching, both polynomials are $0$ and both polytopes are empty. Otherwise, $\det(T_G) = (\operatorname{Pf}(T_G))^2$. Every monomial of $(\operatorname{Pf}(T_G))^2$ has exponent $\mathbf{e}_1 + \mathbf{e}_2 \in 2\,\mathrm{Npt}(\operatorname{Pf}(T_G))$ by convexity. Conversely, every vertex $\mathbf{v} = \mathbf{1}_M$ of $\mathrm{Npt}(\operatorname{Pf}(T_G))$ (for a perfect matching $M$ of $G$) maps to an extreme point $2\mathbf{v}$ of $2\,\mathrm{Npt}(\operatorname{Pf}(T_G))$, which has the unique decomposition $2\mathbf{v} = \mathbf{v} + \mathbf{v}$ in $\mathrm{Npt}(\operatorname{Pf}(T_G))$; hence $\mathbf{x}^{2\mathbf{v}}$ appears in $(\operatorname{Pf}(T_G))^2$ with coefficient $(\operatorname{sgn}(M))^2 = 1 \neq 0$, so $2\mathbf{v} \in \mathrm{Npt}(\det(T_G))$. Taking convex hulls gives $\mathrm{Npt}(\det(T_G)) = 2\,\mathrm{Npt}(\operatorname{Pf}(T_G))$.

By Edmonds' matching polytope theorem (GMQ16 Theorem 9), every $x \in \mathrm{Npt}(\operatorname{Pf}(T_G))$ satisfies $\sum_{e \sim C_i} x_e \ge 1$ for every $i \in [k]$, hence $\sum_{i=1}^k \sum_{e \sim C_i} x_e \ge k$, with equality iff $x \in Q'$. Substituting $x_e \mapsto y^{k_e} x_e$ where $k_e = |\{i \in [k] : e \in \delta(C_i)\}|$ (as in GMQ16 Theorem 11 `\label{thm:tutte}`), we have $\operatorname{Pf}(\widetilde{T_G}) = y^k \cdot \operatorname{Pf}(T_G)|_{Q'} + O(y^{k+1})$ and therefore $\det(\widetilde{T_G}) = (\operatorname{Pf}(\widetilde{T_G}))^2 = y^{2k} \cdot (\operatorname{Pf}(T_G)|_{Q'})^2 + O(y^{2k+1})$, whose coefficient of $y^{2k}$ (the lowest possible $y$-degree, equal to $0$ iff $Q = \emptyset$) is simultaneously $\det(T_G)|_Q$ and $(\operatorname{Pf}(T_G)|_{Q'})^2$. $\square$

### 3.2. Part (a): Exact Empty-Face Collapse for Random $\sqrt{n}$-Regular Graphs

**Theorem 2(a).** *Fix any constant $0 < a < 1/4$, let $\ell = n^a + O(1)$ be the nearest odd integer to $n^a$, and let $C_1,\dots,C_k \subseteq [n]$ ($k \ge 1$) be fixed pairwise disjoint subsets of size $\ell$. Let $G_n$ be drawn from any $S_n$-invariant distribution on $d$-regular simple graphs on $[n]$ with $d = \Theta(\sqrt{n})$ (in particular, the uniform distribution on $d$-regular non-bipartite simple graphs on $[n]$). Then for all $n$ sufficiently large that $\ell \ge 3$:*
$$\Pr\bigl[Q = \emptyset \text{ and } f_n = \det(T_{G_n})|_Q \equiv 0\bigr] \;\ge\; 1 - \frac{\ell(\ell - 1) d}{2(n - 1)} \;=\; 1 - O\bigl(n^{2a - 1/2}\bigr) \;\xrightarrow{n \to \infty}\; 1.$$
*In particular, with probability $1 - o(1)$, $\operatorname{dc}(f_n) = 1 \le n^{1+\delta}$ for every $\delta \ge 0$.*

*Proof.* Every $d$-regular simple graph on $[n]$ has exactly $nd/2$ edges. Because the set of all $d$-regular non-bipartite simple graphs on $[n]$ is invariant under vertex relabeling by $S_n$, its uniform distribution (and any $S_n$-invariant distribution on $d$-regular graphs on $[n]$) assigns the exact same marginal probability to every unordered pair $\{u, v\} \in \binom{[n]}{2}$:
$$\Pr\bigl[\{u, v\} \in E(G_n)\bigr] = \frac{nd / 2}{\binom{n}{2}} = \frac{d}{n - 1}.$$
By linearity of expectation and Markov's inequality on the nonnegative integer $|E(G_n[C_1])|$,
$$\Pr\bigl[E(G_n[C_1]) \neq \emptyset\bigr] \le \mathbb{E}\bigl[|E(G_n[C_1])|\bigr] = \binom{\ell}{2} \frac{d}{n - 1} = \frac{\ell(\ell - 1) d}{2(n - 1)} = O\bigl(n^{2a - 1/2}\bigr).$$
Since $0 < a < 1/4$, $2a - 1/2 < 0$, so $E(G_n[C_1]) = \emptyset$ with probability $1 - O(n^{2a - 1/2}) = 1 - o(1)$.

Whenever $E(G_n[C_1]) = \emptyset$ and $\ell \ge 3$, every vertex of $C_1$ in any perfect matching $M$ of $G_n$ must be matched to a vertex outside $C_1$, so $|M \cap \delta(C_1)| = |C_1| = \ell \ge 3 > 1$. Hence every point $z \in \mathrm{Npt}(\det(T_{G_n})) = 2\,\mathrm{Npt}(\operatorname{Pf}(T_{G_n}))$ satisfies $\sum_{e \sim C_1} z_e = 2\ell \ge 6 > 2$, so $Q = \emptyset$ and $f_n = \det(T_{G_n})|_Q \equiv 0$, which is the determinant of the $1 \times 1$ zero matrix ($\operatorname{dc}(f_n) = 1$). $\square$

### 3.3. Part (b): Universal Odd-Cut Block-Contraction & Exact $O(n^{1+2a})$ Symbolic Determinant for Every Simple Graph

We now prove a deterministic upper bound for **every** simple graph $G$ on an even number $n$ of vertices, completely independent of sparsity or randomness.

**Theorem 2(b).** *Let $G = ([n], E)$ be any simple graph on an even number $n$ of vertices, and let $C_1,\dots,C_k \subseteq [n]$ be any pairwise disjoint odd-size subsets with $|C_i| = \ell_i \le \ell$ ($\ell \ge 1$ odd). Let $Q$ be the Edmonds odd-cut equality face of $\mathrm{Npt}(\det(T_G))$ for $C_1,\dots,C_k$. Then there is an explicit affine-linear symbolic matrix $\mathcal{M}$ over $\mathbb{Z}[\{x_e : e \in E\}]$ of dimension at most $\frac{\ell^2 + 27}{4}\, n$ satisfying $\det(\mathcal{M}) = \det(T_G)|_Q$ identically. In particular, when $\ell = n^a + O(1)$,*
$$\operatorname{dc}\bigl(\det(T_G)|_Q\bigr) \;\le\; \frac{\ell^2 + 27}{4}\, n \;=\; \left(\frac{1}{4} + o(1)\right) n^{1 + 2a}.$$
*Hence, for any fixed $\delta > 0$ and any $0 < a < \delta/2$, $\operatorname{dc}(\det(T_{G_n})|_Q) \le n^{1+\delta}$ holds deterministically for all sufficiently large even $n$ and every graph $G_n$ (including $K_n$, dense random graphs, and GMQ16's Ramanujan graphs).*

Theorem 2(b) follows from three self-contained lemmas (Lemmas 3.2, 3.3, and 3.4).

#### Lemma 3.2 (Exact Odd-Cut Contraction Identity).
*Let $G = ([n], E)$ ($n$ even) and let $C_1,\dots,C_k \subseteq [n]$ be pairwise disjoint odd-size subsets with $|C_i| = \ell_i$, and $R := [n] \setminus \bigcup_{i=1}^k C_i$, $r := |R|$ (note $m := k + r \equiv \sum_{i=1}^k \ell_i + r = n \equiv 0 \pmod 2$). Order each $C_i = (c_{i,1} < \dots < c_{i,\ell_i})$ and $R = (r_1 < \dots < r_r)$ increasingly, and let $\pi \in S_n$ be the permutation mapping $(1,\dots,n)$ to $(C_1,\dots,C_k, R)$. For each $i \in [k]$, define the column vector $v^{(i)} \in \mathbb{Z}[\{x_e\}]^{\ell_i}$ by*
$$v^{(i)}_{c_{i, p}} := (-1)^{p - 1} \operatorname{Pf}\bigl(T_{G[C_i \setminus \{c_{i, p}\}]}\bigr) \qquad (1 \le p \le \ell_i),$$
*where $T_{G[S]}$ is the principal submatrix of $T_G$ on $S$ in increasing vertex order (with $\operatorname{Pf}(\emptyset) = 1$). Let $V$ be the $n \times m$ matrix whose $i$-th column ($1 \le i \le k$) equals $v^{(i)}$ on $C_i$ and $0$ elsewhere, and whose $(k + j)$-th column ($1 \le j \le r$) is the standard basis vector $e_{r_j}$. Let $T_{\mathrm{ext}}$ be obtained from $T_G$ by zeroing out all entries $(u, w)$ with $u, w \in C_i$ for some $i \in [k]$. Then*
$$\operatorname{Pf}(T_G)|_{Q'} = \operatorname{sgn}(\pi) \cdot \operatorname{Pf}\bigl(V^T T_{\mathrm{ext}} V\bigr), \qquad \det(T_G)|_Q = \det\bigl(V^T T_{\mathrm{ext}} V\bigr).$$

*Proof.* Let $P_\pi$ be the permutation matrix of $\pi$, and set $T' := P_\pi^T T_G P_\pi$, $T'_{\mathrm{ext}} := P_\pi^T T_{\mathrm{ext}} P_\pi$, and $V' := P_\pi^T V$. By the Pfaffian congruence identity $\operatorname{Pf}(P_\pi^T T_G P_\pi) = \det(P_\pi)\operatorname{Pf}(T_G) = \operatorname{sgn}(\pi)\operatorname{Pf}(T_G)$, and $V'^T T'_{\mathrm{ext}} V' = V^T T_{\mathrm{ext}} V$, it suffices to prove $\operatorname{Pf}(T')|_{Q'} = \operatorname{Pf}(V'^T T'_{\mathrm{ext}} V')$ for the vertex ordering $(C_1,\dots,C_k, R)$.

A perfect matching $M$ of $G$ lies in $Q'$ iff $|M \cap \delta(C_i)| = 1$ for all $i \in [k]$. Since each $|C_i| = \ell_i$ is odd, each such $M$ decomposes uniquely into:
- a choice of exit vertex $u_i = c_{i, p_i} \in C_i$ ($1 \le i \le k$),
- an internal perfect matching $M_i$ of $G[C_i \setminus \{u_i\}]$ ($1 \le i \le k$), and
- an external perfect matching $M_{\mathrm{ext}}$ on the $m = k + r$ vertices $\{u_1,\dots,u_k\} \cup R$, corresponding canonically to a perfect matching $\widehat{M}_{\mathrm{ext}}$ on the contracted index set $\{1,\dots,k\} \cup R$ (using only edges in $T'_{\mathrm{ext}}$).

Recall that the contribution of $M$ to $\operatorname{Pf}(T')$ is $\operatorname{sgn}(\tau_M)\prod_{e \in M} T'_e$, where $\tau_M$ lists the $n/2$ directed pairs of $M$ in any order (skew-symmetry makes this independent of pair ordering and orientation). Choose $\tau_M$ by listing the $(\ell_1-1)/2$ pairs of $M_1$, ..., the $(\ell_k-1)/2$ pairs of $M_k$, and then the $m/2$ pairs of $M_{\mathrm{ext}}$. Starting from the reference order $(C_1,\dots,C_k, R)$, we obtain $\tau_M$ in three stages:
1. Within each block $C_i$, move $u_i = c_{i, p_i}$ past the remaining $\ell_i - p_i$ vertices to the right end of $C_i$. Since $\ell_i$ is odd, $\ell_i - p_i \equiv p_i - 1 \pmod 2$, contributing sign $\prod_{i=1}^k (-1)^{p_i - 1}$.
2. Move each $u_i$ rightward past the subsequent blocks $C_j \setminus \{u_j\}$ ($j > i$) while preserving the relative order $(u_1,\dots,u_k, R)$. Every block $C_j \setminus \{u_j\}$ has *even* length $\ell_j - 1$, so this takes an even number of transpositions and contributes sign $+1$.
3. Permute each $C_i \setminus \{u_i\}$ into the pair list of $M_i$ (sign $\operatorname{sgn}(M_i)$) and permute $(u_1,\dots,u_k, R)$ into the pair list of $M_{\mathrm{ext}}$ (sign $\operatorname{sgn}(\widehat{M}_{\mathrm{ext}})$).

Multiplying all signs and edge weights and summing over all $(M_1,\dots,M_k)$ for fixed $(u_1,\dots,u_k)$ and $\widehat{M}_{\mathrm{ext}}$ gives
$$\operatorname{Pf}(T')|_{Q'} = \sum_{\widehat{M}_{\mathrm{ext}}} \operatorname{sgn}(\widehat{M}_{\mathrm{ext}}) \sum_{(u_1,\dots,u_k) \in C_1 \times \dots \times C_k} \left(\prod_{i=1}^k v^{(i)}_{u_i}\right) \prod_{e \in M_{\mathrm{ext}}(u_1,\dots,u_k)} T'_e.$$
Because $\widehat{M}_{\mathrm{ext}}$ is a perfect matching on $\{1,\dots,k\} \cup R$, each index $i \in [k]$ appears in *exactly one* edge of $\widehat{M}_{\mathrm{ext}}$, so the inner sum over $(u_1,\dots,u_k)$ factors edge-by-edge:
- an edge $\{i, j\}$ ($1 \le i < j \le k$) contributes $\sum_{u_i \in C_i, u_j \in C_j} v^{(i)}_{u_i} T'_{u_i, u_j} v^{(j)}_{u_j} = (V'^T T'_{\mathrm{ext}} V')_{i, j}$;
- an edge $\{i, w\}$ ($i \in [k], w \in R$) contributes $\sum_{u_i \in C_i} v^{(i)}_{u_i} T'_{u_i, w} = (V'^T T'_{\mathrm{ext}} V')_{i, w}$;
- an edge $\{w, w'\}$ ($w, w' \in R$) contributes $T'_{w, w'} = (V'^T T'_{\mathrm{ext}} V')_{w, w'}$.

Thus $\operatorname{Pf}(T')|_{Q'} = \sum_{\widehat{M}_{\mathrm{ext}}} \operatorname{sgn}(\widehat{M}_{\mathrm{ext}}) \prod_{e \in \widehat{M}_{\mathrm{ext}}} (V'^T T'_{\mathrm{ext}} V')_e = \operatorname{Pf}(V'^T T'_{\mathrm{ext}} V')$. Restoring $\operatorname{sgn}(\pi)$ yields $\operatorname{Pf}(T_G)|_{Q'} = \operatorname{sgn}(\pi)\operatorname{Pf}(V^T T_{\mathrm{ext}} V)$, and squaring both sides via Lemma 3.1 gives $\det(T_G)|_Q = (\operatorname{Pf}(T_G)|_{Q'})^2 = \det(V^T T_{\mathrm{ext}} V)$. $\square$

#### Lemma 3.3 (Reordered Mahajan–Subramanya–Vinay Single-Source $\ell$-Sink Pfaffian ABP).
*Let $A$ be an $\ell \times \ell$ skew-symmetric matrix ($\ell = 2r - 1 \ge 1$ odd) with entries in a commutative ring $\mathcal{R}$. There is an explicit strictly upper-triangular matrix $N$ of size $s(\ell) \times s(\ell)$ with*
$$s(\ell) \le r^3 - 2r^2 + 5r - 1,$$
*whose nonzero entries are either $\pm 1$ or $\pm A_{a, b}$, together with one source index $\mathrm{src}$ and $\ell$ sink indices $\mathrm{sink}_1,\dots,\mathrm{sink}_\ell$, such that for all $1 \le p \le \ell$ simultaneously,*
$$\bigl((I - N)^{-1}\bigr)_{\mathrm{src},\, \mathrm{sink}_p} = (-1)^{p - 1} \operatorname{Pf}\bigl(A[\hat p, \hat p]\bigr).$$

*Proof.* Border $A$ into the even-order $m \times m$ ($m = \ell + 1 = 2r$) skew-symmetric matrix
$$M := \begin{pmatrix} 0 & z^T \\ -z & A \end{pmatrix}$$
on vertex set $\{0, 1, \dots, m - 1\}$, where $M_{0, p} = z_p$ and $M_{p, 0} = -z_p$ for $1 \le p \le \ell$, and $M_{a, b} = A_{a, b}$ for $1 \le a, b \le \ell$. Expanding $\operatorname{Pf}(M)$ along row $0$ gives $\operatorname{Pf}(M) = \sum_{p=1}^\ell z_p \cdot (-1)^{p-1} \operatorname{Pf}(A[\hat p, \hat p])$.

Fix the reference matching $P_0 := \{\{0, 1\}, \{2, 3\}, \dots, \{m - 2, m - 1\}\}$. For $u \in \{0,\dots,m-1\}$, denote its $P_0$-partner by $\bar u := u \oplus 1$, its $P_0$-pair by $\mathrm{pair}(u) := \{u, \bar u\}$, and its orientation sign by $s_0(u) := +1$ if $u$ is even and $-1$ if $u$ is odd (so $s_0(\bar u) = -s_0(u)$).

An *alternating clow* of length $L \ge 1$ with even head $h \in \{0, 2, \dots, m - 2\}$ is a sequence $C = (u_1,\dots,u_L)$ with $u_1 = h$ and $u_t \ge h + 2$ for all $2 \le t \le L$; its weight is
$$w(C) := -\prod_{t=1}^L s_0(u_t) M_{\bar u_t, u_{t+1}} \qquad (u_{L+1} := u_1 = h).$$
An *alternating clow sequence with first head $0$* is a tuple $\mathcal{C} = (C_1,\dots,C_q)$ of alternating clows with strictly increasing even heads $0 = h_1 < h_2 < \dots < h_q \le m - 2$ and $\sum_{j=1}^q \operatorname{len}(C_j) = r$, weighted by $w(\mathcal{C}) := \prod_{j=1}^q w(C_j)$.

**Claim (Alternating Clow Identity with Forced $h_1 = 0$, after Mahajan–Subramanya–Vinay 2004).** *The sum $\sum_{\mathcal{C}} w(\mathcal{C})$ over all alternating clow sequences with $h_1 = 0$ equals $\operatorname{Pf}(M)$ identically.*

*Proof of Claim.* First, consider $\mathcal{C}$ whose $r$ steps visit all $r$ pairs of $P_0$ once each (a *disjoint alternating cycle cover*). Each cycle $C_j = (u_1,\dots,u_L)$ alternates $P_0$-edges $(u_t, \bar u_t)$ and $M$-edges $(\bar u_t, u_{t+1})$ starting at its unique minimum vertex $h_j$ (necessarily even, since $\bar h_j = h_j + 1 > h_j$), and the cycle containing $0$ necessarily has head $h_1 = 0$. The $M$-edges of $\mathcal{C}$ form a perfect matching $P$ of $K_m$, and conversely $P \cup P_0$ decomposes uniquely into disjoint alternating cycles uniquely oriented by starting each cycle at its minimum (even) vertex. On a cycle of length $L$, comparing the vertex list $(u_1, \bar u_1, \dots, u_L, \bar u_L)$ (whose sign multiplied by $\prod_{t=1}^L s_0(u_t)$ equals $+1$) with the cyclically shifted list $(\bar u_1, u_2, \dots, \bar u_L, u_1)$ requires moving $u_1$ past $2L - 1$ elements, contributing sign $(-1)^{2L - 1} = -1$. Hence $w(\mathcal{C})$ equals the exact signed matching term of $P$ in $\operatorname{Pf}(M)$, so the cycle-cover terms sum to $\operatorname{Pf}(M)$.

Second, restrict to non-cycle alternating clow sequences $\mathcal{C}$ with $h_1 = 0$ and no step $u \to \bar u$ (since $M_{\bar u, \bar u} = 0$, any sequence with such a step has $w(\mathcal{C}) = 0$). Note that reversing any simple alternating cycle $K = (v_1,\dots,v_L)$ to $K^{\mathrm{rev}} := (\bar v_1, \bar v_L, \dots, \bar v_2)$ preserves its step-weight product identically: at every step,
$$s_0(\bar v_s) M_{v_s, \bar v_{s-1}} = \bigl(-s_0(v_s)\bigr)\bigl(-M_{\bar v_{s-1}, v_s}\bigr) = +s_0(v_s) M_{\bar v_{s-1}, v_s}.$$
Now define a map $\iota$ on nonzero non-cycle sequences $\mathcal{C} = (C_1,\dots,C_q)$ as follows. Let $j \in \{1,\dots,q\}$ be the largest index such that $(C_{j+1},\dots,C_q)$ consists of pairwise pair-disjoint simple cycles while $C_j$ either repeats a $P_0$-pair or shares a $P_0$-pair with $(C_{j+1},\dots,C_q)$. Write $C_j = (u_1,\dots,u_L)$ and let $t^* \in \{2,\dots,L\}$ be the smallest index where either (A) $\mathrm{pair}(u_{t^*}) = \mathrm{pair}(u_{t_1})$ for some $t_1 < t^*$, or (B) $\mathrm{pair}(u_{t^*})$ appears in some $C_p$ ($p > j$). Note that $t^* \ge 2$ (as $\mathrm{pair}(u_1) = \{h_j, h_j+1\}$ cannot occur in $C_p$ for $p > j$, where all vertices are $\ge h_p \ge h_j + 2$), and (A) and (B) are mutually exclusive by minimality of $t^*$ (if both held, $\mathrm{pair}(u_{t_1})$ would already trigger (B) at $t_1 < t^*$). Also in (A), $t_1 \ge 2$ since $u_t \ge h_j + 2$ for $t \ge 2$. Three cases occur:
- **Case (A1): $u_{t^*} = u_{t_1}$.** The sub-walk $K = (u_{t_1},\dots,u_{t^*-1})$ uses pairwise distinct $P_0$-pairs disjoint from $(C_{j+1},\dots,C_q)$ and all $\ge h_j + 2$. Let $h'$ be the minimum even vertex among pairs of $K$; orient $K$ (reversing if needed, preserving step-weight product) to start at $h'$, forming a simple clow $C'$ with head $h' > h_j$ distinct from $\{h_{j+1},\dots,h_q\}$. Replace $C_j$ by $(u_1,\dots,u_{t_1}, u_{t^*+1},\dots,u_L)$ and insert $C'$ into $(C_{j+1},\dots,C_q)$ in head order. The step-weight product is unchanged, while $q \mapsto q + 1$, so $w(\iota(\mathcal{C})) = -w(\mathcal{C})$; moreover $\iota(\mathcal{C})$ falls in Case (B) with the same $j$ and $t^*_{\mathrm{new}} = t_1$.
- **Case (B): $\mathrm{pair}(u_{t^*})$ appears in a unique $C_p$ ($p > j$).** Orient $C_p$ (reversing if needed, preserving step-weight product) and cyclically shift it to start at $u_{t^*}$, obtaining $K = (u_{t^*}, w_2,\dots,w_d)$. Splice $K$ into $C_j$ to form $(u_1,\dots,u_{t^*}, w_2,\dots,w_d, u_{t^*}, u_{t^*+1},\dots,u_L)$ and remove $C_p$. Every vertex in $K$ is $\ge h_p \ge h_j + 2$, the step-weight product is unchanged, $q \mapsto q - 1$, so $w(\iota(\mathcal{C})) = -w(\mathcal{C})$, and $\iota(\mathcal{C})$ falls in Case (A1) with $t_1 = t^*$, $t^*_{\mathrm{new}} = t^* + d$, inverting Case (A1) exactly.
- **Case (A2): $u_{t^*} = \bar u_{t_1}$.** Since $u_{t_1} \to \bar u_{t_1}$ is forbidden (weight $0$), $t^* \ge t_1 + 2$, so the interior segment $(u_{t_1+1},\dots,u_{t^*-1})$ has length $s := t^* - t_1 - 1 \ge 1$. Replace it by $(\bar u_{t^*-1},\dots,\bar u_{t_1+1})$. All vertices remain $\ge h_j + 2$ (as $h_j$ is even), no step becomes $u \to \bar u$, and comparing the $s + 1$ steps from $t_1$ through $t^* - 1$ shows that $s_0(u_{t_1})$ is unchanged while the $s$ interior signs flip as $s_0(\bar u_j) = -s_0(u_j)$ (contributing $(-1)^s$), and all $s + 1$ skew-symmetric $M$-factors reverse their endpoints (contributing $(-1)^{s+1}$), for a net factor of $(-1)^s (-1)^{s+1} = -1$, so $w(\iota(\mathcal{C})) = -w(\mathcal{C})$. No fixed point exists: equality of the segment with its partner-reversal would force either $u_s = \bar u_s$ (odd interior length, impossible) or $u_{s+1} = \bar u_s$ (even interior length, contradicting minimality of $t^*$ and $M_{\bar u_s, \bar u_s} = 0$). Applying $\iota$ again reverses the same interior segment back, so $\iota^2 = \mathrm{id}$.

Crucially, in all three cases the first head $h_1 = 0$ is preserved (Case (A1) only inserts heads $h' > h_j \ge h_1$; Case (B) only removes $C_p$ with $p > j \ge 1$; Case (A2) leaves all heads unchanged). Thus $\iota$ is a fixed-point-free, sign-reversing involution on nonzero non-cycle clow sequences with $h_1 = 0$, proving the Claim.

**Reordering and DAG construction.** Moving $C_1$ (the unique clow with head $h_1 = 0$) from first to last gives a weight-preserving bijection $(C_1, C_2, \dots, C_q) \leftrightarrow (C_2, \dots, C_q, C_1)$. In the reordered tuple $(C_2, \dots, C_q, C_1)$, every head $h_2,\dots,h_q$ is $\ge 2$ and every intermediate vertex in every clow is $\ge 2$; hence **no** step of $C_2,\dots,C_q$ and **no** non-closing step of $C_1$ ever accesses row $0$ or column $0$ of $M$. The *only* step touching vertex $0$ is the final step closing $C_1$ at layer $r - 1 \to r$ from some vertex $u \in \{0, 2, 3, \dots, m - 1\}$ back to $0$, whose weight is
$$-s_0(u) M_{\bar u, 0} = -s_0(u)(-z_{\bar u}) = +s_0(u) z_{\bar u} \qquad (\bar u \in \{1,\dots,\ell\}).$$
Construct a layered DAG (ABP) with:
- source $\mathrm{START}$, with weight-$1$ edges to $(0, h, h)$ for $h = 0$ and (if $r \ge 2$) every even $h \in \{2, 4, \dots, m - 2\}$;
- states $(\mathrm{lay}, h, u)$ for $h \in \{2, 4, \dots, m - 2\}$, $\mathrm{lay} \in \{0,\dots,r-2\}$, with $u = h$ (at $\mathrm{lay} = 0$) or $u \in \{h, h+2, \dots, m-1\}$ (at $\mathrm{lay} \ge 1$):
  - if $\mathrm{lay} + 1 \le r - 2$: edge to $(\mathrm{lay}+1, h, u')$ ($u' \ge h + 2$) of weight $s_0(u) A_{\bar u, u'}$, and closing edge to $(\mathrm{lay}+1, h', h')$ (even $h' \ge h + 2$) of weight $-s_0(u) A_{\bar u, h}$;
  - for all $\mathrm{lay} \le r - 2$: closing edge to $(\mathrm{lay}+1, 0, 0)$ (opening the final head-$0$ clow) of weight $-s_0(u) A_{\bar u, h}$;
- states $(\mathrm{lay}, 0, u)$ for $\mathrm{lay} \in \{0,\dots,r-1\}$, with $u = 0$ (at $\mathrm{lay} = 0$) or $u \in \{0, 2, 3, \dots, m-1\}$ (at $\mathrm{lay} \ge 1$):
  - if $\mathrm{lay} + 1 \le r - 1$: edge to $(\mathrm{lay}+1, 0, u')$ ($u' \in \{2,\dots,m-1\}$) of weight $s_0(u) A_{\bar u, u'}$;
  - if $\mathrm{lay} = r - 1$: edge to $\mathrm{sink}_{\bar u}$ of constant weight $+s_0(u)$;
- $\ell$ sink vertices $\mathrm{sink}_1, \dots, \mathrm{sink}_\ell$.

Ordering states topologically by layer gives a strictly upper-triangular weighted adjacency matrix $N$ whose entries are sums of $\pm 1$ and $\pm A_{a, b}$ (each transition has a single term, hence every entry of $N$ is either $0$, $\pm 1$, or $\pm A_{a,b}$!). By the bijection and Claim above, $((I - N)^{-1})_{\mathrm{src},\, \mathrm{sink}_p} = \sum_{\text{paths }\mathrm{src}\to\mathrm{sink}_p} w(\text{path}) = [z_p]\operatorname{Pf}(M) = (-1)^{p-1}\operatorname{Pf}(A[\hat p, \hat p])$ for every $1 \le p \le \ell$.

**State count bound.** For any $r \ge 1$ ($\ell = 2r - 1$), counting vertices across all categories yields:
- $\mathrm{START}$ ($1$) + $\mathrm{sink}_1,\dots,\mathrm{sink}_\ell$ ($\ell = 2r - 1$);
- $h = 0$: $1$ state at $\mathrm{lay} = 0$, and at most $\ell = 2r - 1$ states at each $\mathrm{lay} \in \{1,\dots,r-1\}$, totaling $1 + (r - 1)(2r - 1)$;
- $h \in \{2, 4, \dots, 2r - 2\}$ (only present for $r \ge 2$): $r - 1$ states at $\mathrm{lay} = 0$, and at each $\mathrm{lay} \in \{1,\dots,r-2\}$ at most $\sum_{b=1}^{r-1} (2r - 1 - 2b) = (r - 1)^2$ states, totaling $(r - 1) + (r - 2)(r - 1)^2$ (for $r = 1$, this category has $0$ states, matching $(r-1) + (r-2)(r-1)^2 = 0$!).

Summing all terms for every $r \ge 1$ gives
$$s(\ell) \le 1 + (2r - 1) + 1 + (r - 1)(2r - 1) + (r - 1) + (r - 2)(r - 1)^2 = r^3 - 2r^2 + 5r - 1. \qquad \square$$

#### Lemma 3.4 (Schur-Complement Linear Symbolic Determinant $\mathcal{M}$).
*In the setting of Lemma 3.2 with $|C_i| = \ell_i = 2r_i - 1 \le \ell$, let $N_i$ ($s(\ell_i) \times s(\ell_i)$) be the strictly upper-triangular linear matrix from Lemma 3.3 applied to $T_{G[C_i]}$. Set $D := \sum_{i=1}^k s(\ell_i) + r$ and $m := k + r$ (even). Define the $D \times D$ block-diagonal strictly upper-triangular matrix $N := \operatorname{diag}(N_1,\dots,N_k, 0_{r \times r})$, the $m \times D$ $0/1$ matrix $E$ with $E_{i, \mathrm{src}_i} = 1$ ($1 \le i \le k$) and $E_{k+j, \mathrm{rem}_j} = 1$ ($1 \le j \le r$), and the $D \times n$ $0/1$ matrix $P$ with $P_{\mathrm{sink}_{i, p}, c_{i, p}} = 1$ ($1 \le i \le k, 1 \le p \le \ell_i$) and $P_{\mathrm{rem}_j, r_j} = 1$ ($1 \le j \le r$). Define the $(m + 2D) \times (m + 2D)$ matrix*
$$\mathcal{M} := \begin{pmatrix} 0_{m \times m} & E & 0_{m \times D} \\ 0_{D \times m} & I_D - N & -P T_{\mathrm{ext}} P^T \\ E^T & 0_{D \times D} & I_D - N^T \end{pmatrix}.$$
*Then every entry of $\mathcal{M}$ is affine-linear in $\{x_e : e \in E\}$ (in fact $0$, $\pm 1$, or $\pm x_e$), $\det(\mathcal{M}) = \det(T_G)|_Q$ identically, and*
$$\dim(\mathcal{M}) = k + 3r + 2\sum_{i=1}^k s(\ell_i) \le \frac{\ell^2 + 27}{4}\, n.$$

*Proof.* **Linearity:** $E$ and $E^T$ are constant $0/1$ matrices; $I_D - N$ and $I_D - N^T$ have entries in $\{0, \pm 1, \pm x_e\}$ by Lemma 3.3; each row of $P$ has at most one $1$ and each column of $P$ has exactly one $1$, so every entry of $-P T_{\mathrm{ext}} P^T$ is either $0$ or $\pm x_e$ for a single cross-edge $e$. Thus $\mathcal{M}$ is an affine-linear symbolic matrix.

**Determinant identity:** By Lemma 3.3, $E (I_D - N)^{-1} P = V^T$ (size $m \times n$), and taking transposes gives $P^T (I_D - N^T)^{-1} E^T = V$. Let
$$U := \begin{pmatrix} I_D - N & -P T_{\mathrm{ext}} P^T \\ 0 & I_D - N^T \end{pmatrix}.$$
Since $N$ is strictly upper-triangular, $\det(I_D - N) = \det(I_D - N^T) = 1$, hence $\det(U) = 1$, and
$$U^{-1} = \begin{pmatrix} (I_D - N)^{-1} & (I_D - N)^{-1} P T_{\mathrm{ext}} P^T (I_D - N^T)^{-1} \\ 0 & (I_D - N^T)^{-1} \end{pmatrix}.$$
By the Schur complement determinant formula (valid over any commutative ring since $U$ is unimodular over $\mathbb{Z}[\{x_e\}]$):
$$\det(\mathcal{M}) = \det(U) \cdot \det\left(0_{m \times m} - \begin{pmatrix} E & 0 \end{pmatrix} U^{-1} \begin{pmatrix} 0 \\ E^T \end{pmatrix}\right) = \det\bigl(-E(I_D - N)^{-1} P T_{\mathrm{ext}} P^T (I_D - N^T)^{-1} E^T\bigr) = \det\bigl(-V^T T_{\mathrm{ext}} V\bigr).$$
Because $m = k + r$ is even, $(-1)^m = +1$, so $\det(\mathcal{M}) = \det(V^T T_{\mathrm{ext}} V) = \det(T_G)|_Q$ by Lemma 3.2.

**Dimension bound:** Substituting $r_i = (\ell_i + 1)/2$ into Lemma 3.3's bound $s(\ell_i) \le r_i^3 - 2r_i^2 + 5r_i - 1$ gives
$$2 s(\ell_i) + 1 \le 2r_i^3 - 4r_i^2 + 10r_i - 1 = \frac{\ell_i^3 - \ell_i^2 + 15\ell_i + 13}{4}.$$
For every odd integer $\ell_i \ge 1$, the function $x \mapsto -x + 13/x$ is strictly decreasing on $[1, \infty)$ with maximum $12$ at $x = 1$, so $-\ell_i + 15 + 13/\ell_i \le 27$, and hence
$$2 s(\ell_i) + 1 \le \frac{\ell_i^2 + 27}{4}\,\ell_i \le \frac{\ell^2 + 27}{4}\,\ell_i.$$
Since $3 \le \frac{\ell^2 + 27}{4}$ for every $\ell \ge 1$ and $r + \sum_{i=1}^k \ell_i = n$, we obtain
$$\dim(\mathcal{M}) = m + 2D = 3r + \sum_{i=1}^k \bigl(2 s(\ell_i) + 1\bigr) \le \frac{\ell^2 + 27}{4}\left(r + \sum_{i=1}^k \ell_i\right) = \frac{\ell^2 + 27}{4}\, n. \qquad \square$$

Combining Theorem 2(a) and Theorem 2(b) completes the unconditional disproof of Conjecture 5.1 (`\label{cexp}`).

---

## 4. Independent Exact Computational Verification (`verify.py`)

The standalone pure-stdlib script [`verify.py`](verify.py) (using only `ast`, `fractions`, `itertools`, `math`, `pathlib`, `random`, `sys`; zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`) passes `.venv/bin/python -B -W error -u targets/grochow-1605.02815-boundaries-vp-vnp/verify.py` with exit code `0` across all 6 verification suites:

- **Suite 1 (Theorem 1, $n = 1,\dots,7$, $N = 2,\dots,8$, $m_n = 4,\dots,16$):** Exhaustively verifies pairwise $L^1$ distances ($\min = 8$ on $S$, $\min = 6$ on $S_g$), exact rational barycenter $\sum_{\alpha \in S} w_\alpha \alpha = \mathbf{1}_{2N}$ with $w_{M_r} = w_{N_r} \in [1/8, 1/4]$ and $w_L \in [1/6, 1/4]$, Bombieri–Weyl criticality conditions on all basis elements of $\mathfrak{sl}(2N)$, non-singularity of the $(N+1) \times (N+1)$ log-scaling linear system, exact RREF Lie algebra stabilizers over $\mathbb{Q}$ ($\dim \mathfrak{stab}_{\mathfrak{sl}(2N)}(f_n) = 1$ spanned by $\operatorname{diag}(k^*)$, $\dim \mathfrak{stab}_{\mathfrak{sl}(2N)}(g_n) = 0$), positive-characteristic stabilizer dimensions over $\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{11}$ ($n = 1,\dots,4$), and $\lambda_n^*(t)\cdot g_n = f_n + t^{3\cdot 2^N} x_N^6$ with total degree $2^{n+2} - 2 \in \{6, 14, 30, 62, 126, 254, 510\}$.
- **Suite 2 (Theorem 2(a)):** Exhaustively enumerates all $60$ labeled $3$-regular non-bipartite simple graphs on $[6]$ and verifies exact marginal edge probability $3/5 = d/(n-1)$ for all $15$ edges and $\mathbb{E}[|E(G_6[C_1])|] = 9/5$; verifies an explicit non-bipartite graph on $n = 8$ vertices with independent $C_1 = \{0,1,2\}$ having $36$ perfect matchings all crossing $C_1$ three times ($Q = \emptyset$, $f = 0$); verifies exact rational Markov decay for $a = 1/5$ at $n = 2^{10}, 2^{20}, 2^{30}, 2^{60}$ ($< 1/100$ at $n = 2^{60}$).
- **Suite 3 (Lemma 3.2):** Verifies the exact multivariate polynomial identity $\operatorname{Pf}(T_G)|_{Q'} = \operatorname{sgn}(\pi)\operatorname{Pf}(V^T T_{\mathrm{ext}} V)$ in $\mathbb{Z}[\{x_e\}]$ (and $V^T T_{\mathrm{ext}} V = V^T T_G V$) on $K_6$ contiguous $[3,3]$ ($\operatorname{sgn}(\pi)=+1$, $9$ terms), $K_6$ non-contiguous $\{0,2,4\},\{1,3,5\}$ ($\operatorname{sgn}(\pi)=-1$, $9$ terms), $K_6$ single cut $[3]$ ($9$ terms), $K_8$ cuts $[3,3]$ ($27$ terms), $K_8$ single cut $[5]$ ($45$ terms), and the Petersen graph on $n = 10$ with cuts $[5,5]$ ($5$ terms).
- **Suite 4 (Lemma 3.3):** Exhaustively tests the MSV sign-reversing involution $\iota$ on *every* nonzero non-cycle alternating clow sequence with $h_1 = 0$ for $m = 4$ ($3$ cycle covers, $0$ non-cycle), $m = 6$ ($15$ cycle covers, $8$ non-cycle: $4$ A1, $4$ B), and $m = 8$ ($105$ cycle covers, $216$ non-cycle: $96$ A1, $24$ A2, $96$ B), verifying $\iota(\mathcal{C}) \neq \mathcal{C}$, $h_1(\iota(\mathcal{C})) = 0$, $\iota^2 = \mathrm{id}$, $w(\iota(\mathcal{C})) = -w(\mathcal{C})$, and exact cycle-cover sum $= \operatorname{Pf}(M)$ in $\mathbb{Z}[x_{ij}]$. Symbolically verifies the reordered single-source $\ell$-sink ABP computes all $\ell$ signed sub-Pfaffians identically in $\mathbb{Z}[a_{ij}]$ for $\ell = 1, 3, 5$ ($3, 9, 22$ states $\le 3, 9, 23$), and verifies $T v \equiv 0$, $v_u^2 \equiv \det(T[\hat u, \hat u]) \pmod{1000003}$ and $s(\ell) \le r^3 - 2r^2 + 5r - 1$ for $\ell = 7, 9, 11, 13$ ($49, 96, 169, 274$ states $\le 51, 99, 173, 279$).
- **Suite 5 (Lemma 3.4):** Verifies symbolic affine-linearity of every entry of the full $38\times 38$ matrix $\mathcal{M}$ on $K_6$ (every entry in $\{0, \pm 1, \pm x_e\}$) and exact identity $\det(\mathcal{M}) \equiv (+1)\cdot \det(T_G)|_Q \pmod{1000003}$ (computed independently by Lagrange interpolation of $[y^{2k}]\det(\widetilde{T_G}(y))$) across 3 random integer evaluations each on $K_6$ contiguous ($38\times 38$), $K_6$ non-contiguous ($38\times 38$), $K_8$ ($44\times 44$), $K_{10}$ ($90\times 90$), $K_{12}$ ($76\times 76$), $K_{14}$ ($112\times 112$), Petersen ($90\times 90$), and the $n = 8$ empty-face witness ($34\times 34$).
- **Suite 6 (Self-AST Purity):** Parses `verify.py` via `ast` and verifies pure-stdlib imports and zero `float`, `complex`, `ast.Div`, or negative `ast.Pow` nodes.

---

## 5. References

- M. Bate, B. Martin, and G. Röhrle, *A geometric approach to complete reducibility*, Invent. Math. 161 (2005), 177–218.
- H. Derksen and V. Makam, *An exponential lower bound for the degrees of invariants of cubic forms and tensor actions*, Adv. Math. 368 (2020), 107136 (`arXiv:1902.10773v1`).
- H. Derksen and V. Makam, *Polystability in positive characteristic and degree lower bounds for invariant rings*, J. Eur. Math. Soc. (`arXiv:2107.06838v1`).
- J. Edmonds, *Maximum matching and a polyhedron with 0,1-vertices*, J. Res. Nat. Bur. Standards B 69 (1965), 125–130.
- J. A. Grochow, K. D. Mulmuley, and Y. Qiao, *Boundaries of VP and VNP*, ICALP 2016, LIPIcs Vol. 55, Art. 34, pp. 34:1–34:14 (`DOI:10.4230/LIPIcs.ICALP.2016.34`), and full version `arXiv:1605.02815v1` (2016).
- G. R. Kempf, *Instability in invariant theory*, Ann. of Math. (2) 108(2) (1978), 299–316.
- G. R. Kempf and L. Ness, *The length of vectors in representation spaces*, in *Algebraic Geometry (Copenhagen, 1978)*, Lecture Notes in Math. 732, Springer (1979), 233–243.
- D. Luna, *Adhérences d'orbite et invariants*, Invent. Math. 29 (1975), 231–238.
- M. Mahajan, P. R. Subramanya, and V. Vinay, *The combinatorial approach yields an NC algorithm for computing Pfaffians*, Discrete Appl. Math. 143 (2004), 1–16.
- R. W. Richardson, *On orbits of algebraic groups and Lie groups*, Bull. Austral. Math. Soc. 25 (1982), 1–28.
