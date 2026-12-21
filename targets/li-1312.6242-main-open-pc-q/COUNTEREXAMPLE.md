# Disproof of Li–Tzameret Conjecture II (`arXiv:1312.6242v4`, Section 3.2 & Appendix E: $|\vdash_{\mathbb{P}_c(\mathbb{F})} \llbracket F = 0 \rrbracket_d| = \Omega(Q_{\mathcal{B}}(f))$)

## 1. Exact Problem Statement and Main Theorem

**Primary Source.** Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"*, `arXiv:1312.6242v4` (`ECCC TR13-185 Rev. 3`, `MatrixProofs.tex`, Section 3.2 L846–850 and Appendix E L2009–2011); journal version *"Witnessing matrix identities and proof complexity"*, *Int. J. Algebra Comput.* **28**(2):217–256, 2018, `doi:10.1142/S021819671850011X` (paywalled VoR body unverified; author-hosted Aug. 4, 2016 manuscript `https://www.doc.ic.ac.uk/~itzamere/MatrixProofs.pdf` renames Conjecture II to **Open problem II**, §6.2 Eq. (11), p. 31, still covering all positive $d$ including $d = 2$ and measuring minimal proof **size** $\sum (|A| + |B|)$).

In `MatrixProofs.tex` (L92, Appendix E Definition `def:arithmetic_proofs` L1967–1997), the macro `\PC(\F)` denotes **Hrubeš–Tzameret's arithmetic circuit proof system $\mathbb{P}_c(\mathbb{F})$** (NOT Polynomial Calculus), which derives equations $A = B$ between non-commutative arithmetic circuits over $\mathbb{F}$ using standard ring axioms (including product commutativity) and equality congruence rules.

**Verbatim Statement (`MatrixProofs.tex`, Section 3.2 L846–850; restated verbatim in Appendix E L2009–2011):**

> **Conjecture II (`main-open`).** Let $d$ be a positive natural number and let $\mathcal{B}$ be a (finite) basis of the [T-ideal of the] identities of $\mathrm{Mat}_d(\mathbb{F})$. Assume that $f \in \mathbb{F}\langle X \rangle$ is an identity of $\mathrm{Mat}_d(\mathbb{F})$, and let $F$ be a non-commutative arithmetic circuit computing $f$. Then, the minimal number of lines in a $\mathbb{P}_c(\mathbb{F})$ proof of the collection of $d^2$ (entry-wise) equations $\llbracket F = 0 \rrbracket_d$ corresponding to $F$, is lower bounded (up to a constant factor) by $Q_{\mathcal{B}}(f)$. And in symbols:
> $$\big|\vdash_{\mathbb{P}_c(\mathbb{F})} \llbracket F = 0 \rrbracket_d\big| \;=\; \Omega\big(Q_{\mathcal{B}}(f)\big).$$

**Verdict:** **DISPROVED (FALSE).**

**Main Theorem (Unconditional Disproof of Conjecture II at $d = 2$).** *Let $\mathbb{F}$ be any infinite field (of arbitrary characteristic, in particular every field of characteristic $0$), let $d = 2$, and let $\mathcal{B} \subseteq T(\mathrm{Mat}_2(\mathbb{F}))$ be any finite basis of the T-ideal of polynomial identities of $\mathrm{Mat}_2(\mathbb{F})$ (more generally, any finite subset $\mathcal{B} \subseteq T(\mathrm{Mat}_2(\mathbb{F}))$ generating $\{P_n\}_{n \ge 1}$), with $R(\mathcal{B}) := \max\big(1,\, \max_{B \in \mathcal{B}} \operatorname{vars}(B)\big)$. Then for every integer $n \ge 1$, the explicit homogeneous degree-$5$ identity $P_n \in T(\mathrm{Mat}_2(\mathbb{F}))$ in $4n + 1$ variables and its explicit non-commutative arithmetic circuit $F_n$ constructed in Section 2 satisfy:*
1. *(Linear NC circuit size):* $|F_n| = 14n + 7 = O(n)$ vertices.
2. *(Quadratic generative complexity lower bound):*
   $$Q_{\mathcal{B}}(P_n) \;\ge\; \frac{n^2}{R(\mathcal{B})^2} \;=\; \Omega_{\mathcal{B}}(n^2)$$
   *(and for Drensky's finite basis $\mathcal{B}_{\mathrm{Dre}} = \{S_4(x_1, x_2, x_3, x_4),\, [[x_1, x_2]^2, x_3]\}$ over characteristic $0$, $Q_{\mathcal{B}_{\mathrm{Dre}}}(P_n) \ge \lceil n^2 / 8 \rceil$).*
3. *(Linear $\mathbb{P}_c(\mathbb{F})$ line count):* There is an explicit $\mathbb{P}_c(\mathbb{F})$ proof $\pi_n$ of $\llbracket F_n = 0 \rrbracket_2$ (using $0$ instances of the Circuit axiom) having at most $192n + 383 = O(n)$ proof lines (and at most $160n + 351$ lines for all $n \ge 1$ — exact for $n \ge 2$, $509$ for $n = 1$ — under edge-weight subtraction).
4. *(Quasilinear unshared total proof size):* Even under the stronger proof-size measure summing the DAG vertex counts $|A|_{\mathrm{nodes}} + |B|_{\mathrm{nodes}}$ (or edge counts $|A|_{\mathrm{edges}} + |B|_{\mathrm{edges}}$) of both circuits across every line of $\pi_n$ with **zero cross-line DAG sharing**, $\operatorname{size}_{\mathrm{unshared}}(\pi_n) = O(n \log n)$.

*Consequently, for every finite basis $\mathcal{B}$ of $T(\mathrm{Mat}_2(\mathbb{F}))$,*
$$\frac{\big|\vdash_{\mathbb{P}_c(\mathbb{F})} \llbracket F_n = 0 \rrbracket_2\big|}{Q_{\mathcal{B}}(P_n)} \;=\; O_{\mathcal{B}}\!\left(\frac{1}{n}\right) \;\longrightarrow\; 0 \qquad \text{and} \qquad \frac{\operatorname{size}_{\mathrm{unshared}}(\pi_n)}{Q_{\mathcal{B}}(P_n)} \;=\; O_{\mathcal{B}}\!\left(\frac{\log n}{n}\right) \;\longrightarrow\; 0$$
*as $n \to \infty$, refuting Conjecture II (`MatrixProofs.tex` L846–850 & L2009–2011) and its refinement Assumption 1 (L879 & L2032) under both line-count and total-proof-size measures.*

**Corollary (Unconditional Proof of Conjecture I and Quadratic Speedup of $\mathbb{P}_c(\mathbb{F})$ over $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$).** *Over every field $\mathbb{F}$ of characteristic $0$, the family $\{P_n\}_{n \ge 1}$ in $N = 4n + 1$ variables satisfies $Q_{\mathcal{B}}(P_n) = \Omega_{\mathcal{B}}(N^2)$ and $|F_n| = O(N)$, unconditionally proving Conjecture I (`MatrixProofs.tex` Section 3.1, L777–781) for $d = 2$ and $r = 1 < 2$. In particular, every $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$ proof of $F_n = 0$ requires $\Omega(n^2)$ lines, whereas $\mathbb{P}_c(\mathbb{F})$ proves $\llbracket F_n = 0 \rrbracket_2$ in $O(n)$ lines and $O(n \log n)$ unshared total circuit size — settling Informal Conjecture II (`MatrixProofs.tex` Section 3, L747–750) in the negative.*

---

## 2. The Counterexample Family $P_n$ and Non-Commutative Circuit $F_n$

For each integer $n \ge 1$, introduce $4n + 1$ non-commuting variables
$$X_n \;:=\; \{A_1, \dots, A_n,\; B_1, \dots, B_n,\; C_1, \dots, C_n,\; D_1, \dots, D_n,\; Z\}$$
and write $[X, Y] := XY - YX$. Define the linearized degree-$5$ Hall polynomial
$$H_5(x_0, x_1, x_2, x_3, x_4) \;:=\; \big[\, [x_0, x_1][x_2, x_3] + [x_2, x_3][x_0, x_1],\; x_4 \,\big] \;\in\; \mathbb{Z}\langle x_0, x_1, x_2, x_3, x_4 \rangle,$$
and set
$$U_n \;:=\; \sum_{i=1}^n [A_i, B_i], \qquad V_n \;:=\; \sum_{j=1}^n [C_j, D_j], \qquad M_n \;:=\; U_n V_n + V_n U_n,$$
$$P_n \;:=\; [M_n, Z] \;=\; (U_n V_n + V_n U_n) Z - Z (U_n V_n + V_n U_n) \;=\; \sum_{i=1}^n \sum_{j=1}^n H_5(A_i, B_i, C_j, D_j, Z).$$

**Proposition 1 ($P_n$ is a Polynomial Identity of $\mathrm{Mat}_2(\mathbb{F})$ over Every Field $\mathbb{F}$).** *For every commutative ring (in particular every field) $\mathbb{F}$ and every $n \ge 1$, $P_n \in T(\mathrm{Mat}_2(\mathbb{F}))$.*

*Proof.* For any $A, B \in \mathrm{Mat}_2(\mathbb{F})$, $\operatorname{tr}([A, B]) = \operatorname{tr}(AB) - \operatorname{tr}(BA) = 0$. By linearity of trace, under any assignment $X_n \to \mathrm{Mat}_2(\mathbb{F})$, the evaluated matrices $U = \begin{pmatrix} u_{11} & u_{12} \\ u_{21} & u_{22} \end{pmatrix}$ and $V = \begin{pmatrix} v_{11} & v_{12} \\ v_{21} & v_{22} \end{pmatrix}$ of $U_n$ and $V_n$ satisfy $u_{11} + u_{22} = 0$ and $v_{11} + v_{22} = 0$, i.e., $u_{22} = -u_{11}$ and $v_{22} = -v_{11}$. Direct $2 \times 2$ multiplication yields:
- $(UV + VU)_{12} = (u_{11} + u_{22}) v_{12} + u_{12}(v_{11} + v_{22}) = 0$,
- $(UV + VU)_{21} = (u_{11} + u_{22}) v_{21} + u_{21}(v_{11} + v_{22}) = 0$,
- $(UV + VU)_{22} = u_{21}v_{12} + (-u_{11})(-v_{11}) + v_{21}u_{12} + (-v_{11})(-u_{11}) = 2 u_{11}v_{11} + u_{12}v_{21} + u_{21}v_{12} = (UV + VU)_{11}$.

Hence $UV + VU = \lambda I_2$ is a scalar matrix, so $[UV + VU, Z] = \lambda Z - Z \lambda = 0$. $\blacksquare$

### Explicit Non-Commutative Arithmetic Circuit $F_n$

Let $\mu := -1 \in \mathbb{F}$ be the additive inverse of $1$ in $\mathbb{F}$ (so $1 + \mu = 0$ and $\mu \cdot \mu = 1$ in every field $\mathbb{F}$; when $\mathrm{char}(\mathbb{F}) = 2$, $\mu = 1$). Construct the fan-in-$2$ non-commutative arithmetic circuit $F_n$ as a DAG with unweighted edges and a single constant leaf $\mu$:
1. **Leaves ($4n + 2$ vertices):** the $4n + 1$ variables in $X_n$ plus the scalar leaf $\mu$.
2. **Commutator subcircuits ($8n$ internal gates):** for each $i \in [n]$, $K_i := (A_i \cdot B_i) + (\mu \cdot (B_i \cdot A_i))$ ($4$ gates); for each $j \in [n]$, $L_j := (C_j \cdot D_j) + (\mu \cdot (D_j \cdot C_j))$ ($4$ gates).
3. **Balanced binary sum trees ($2n - 2$ internal gates):** build a balanced binary addition tree $\mathcal{T}_U$ over the $n$ leaves $K_1, \dots, K_n$ (recursively splitting each block of size $s > 1$ into $\lfloor s/2 \rfloor$ and $\lceil s/2 \rceil$) computing $U_n$, and identically a balanced binary addition tree $\mathcal{T}_V$ over $L_1, \dots, L_n$ computing $V_n$. Every leaf in $\mathcal{T}_U$ or $\mathcal{T}_V$ has depth at most $\lceil \log_2 n \rceil$.
4. **Top gadget ($7$ internal gates):** sharing the DAG nodes $U_n, V_n, Z, \mu$, compute $M_n := (U_n \cdot V_n) + (V_n \cdot U_n)$ ($3$ gates) and $F_n := (M_n \cdot Z) + (\mu \cdot (Z \cdot M_n))$ ($4$ gates).

Clearly $F_n$ computes $P_n$ identically in $\mathbb{F}\langle X_n \rangle$, and its exact vertex count is
$$|F_n| \;=\; (4n + 2) + 8n + (2n - 2) + 7 \;=\; 14n + 7 \;=\; O(n).$$

### Entry-Wise Translation $\llbracket F_n \rrbracket_2$ (Both Conventions Covered)

Following Definition `def:double-bracket` (`MatrixProofs.tex` Appendix E, L1944–1955), each variable $x \in X_n$ translates to $4$ entry variables $(x_{11}, x_{12}, x_{21}, x_{22})$, each addition gate translates entry-wise, and each multiplication gate $X \cdot Y$ translates to $4$ entry circuits $(X \cdot Y)_{ij} = X_{i1} Y_{1j} + X_{i2} Y_{2j}$. For the scalar negation $\mu \cdot Y$ (where $\mu = -1$), we handle **both** possible readings of scalar multiplication in `MatrixProofs.tex`:
- **Convention A (edge-weight negation, matching the Example on L834 and L1152):** $\llbracket \mu \cdot Y \rrbracket_{ij} := \mu \cdot Y_{ij}$.
- **Convention B (strict unweighted scalar-matrix leaf $\mu \mapsto \mu I_2 = \begin{pmatrix}\mu & 0 \\ 0 & \mu\end{pmatrix}$ multiplied via Rule 3 of L1952):** $\llbracket \mu \cdot Y \rrbracket_{1j} := \mu \cdot Y_{1j} + 0 \cdot Y_{2j}$ and $\llbracket \mu \cdot Y \rrbracket_{2j} := 0 \cdot Y_{1j} + \mu \cdot Y_{2j}$.

Our $\mathbb{P}_c(\mathbb{F})$ proof in Section 4 (and strict verifier in `verify.py`) works under **both** conventions.

---

## 3. Completely Self-Contained Lower Bound $Q_{\mathcal{B}}(P_n) \ge n^2 / R(\mathcal{B})^2$

The entire lower bound below is completely elementary and self-contained: it uses **zero** external structure theorems (neither Drensky's basis theorem, nor Leron's theorem, nor Kemer's finite-basis theorem) and holds over **every infinite field $\mathbb{F}$ of arbitrary characteristic**.

Write $E_{11}, E_{12}, E_{21}, E_{22} \in \mathrm{Mat}_2(\mathbb{F})$ for the standard matrix units (entries in $\{0, 1\} \subseteq \mathbb{F}$) and $I_2 = E_{11} + E_{22}$.

**Lemma 1 (No Homogeneous Degree-$\le 3$ Identities of $\mathrm{Mat}_2(\mathbb{F})$ over Infinite $\mathbb{F}$).** *Let $\mathbb{F}$ be an infinite field (of any characteristic). Every polynomial identity $h \in T(\mathrm{Mat}_2(\mathbb{F}))$ decomposes into homogeneous components $h = \sum_{e \ge 0} h^{(e)}$ with every $h^{(e)} \in T(\mathrm{Mat}_2(\mathbb{F}))$, and $h^{(0)} = h^{(1)} = h^{(2)} = h^{(3)} = 0$.*

*Proof.* First, for any polynomial identity $h(y_1, \dots, y_r) \in T(\mathrm{Mat}_2(\mathbb{F}))$, any $M_1, \dots, M_r \in \mathrm{Mat}_2(\mathbb{F})$, and any $\lambda_1, \dots, \lambda_r \in \mathbb{F}$, we have $h(\lambda_1 M_1, \dots, \lambda_r M_r) = 0$. Expanding entry-wise as a polynomial in $(\lambda_1, \dots, \lambda_r)$ over the infinite field $\mathbb{F}$ shows every multihomogeneous component (and hence every homogeneous component $h^{(e)}$) vanishes on all $M_1, \dots, M_r \in \mathrm{Mat}_2(\mathbb{F})$, so every multihomogeneous component lies in $T(\mathrm{Mat}_2(\mathbb{F}))$.

It therefore suffices to verify that every multihomogeneous identity of $\mathrm{Mat}_2(\mathbb{F})$ of total degree $e \le 3$ is identically zero. Up to renaming variables, the only multidegrees of total degree $\le 3$ are:
- **Degree $0$:** $c \cdot I_2 = 0 \implies c = 0$.
- **Degree $1$, $(1)$:** $c x = 0$; evaluating at $x = I_2$ gives $c = 0$.
- **Degree $2$, $(2)$:** $c x^2 = 0$; evaluating at $x = I_2$ gives $c = 0$.
- **Degree $2$, $(1, 1)$:** $c_1 xy + c_2 yx = 0$; evaluating at $(x, y) = (E_{11}, E_{12})$ gives $c_1 E_{12} = 0 \implies c_1 = 0$, and symmetrically $c_2 = 0$.
- **Degree $3$, $(3)$:** $c x^3 = 0$; evaluating at $x = I_2$ gives $c = 0$.
- **Degree $3$, $(2, 1)$:** $c_1 x^2 y + c_2 xyx + c_3 yx^2 = 0$. Evaluating at $(x, y) = (E_{11}, E_{12})$ gives $c_1 E_{12} = 0 \implies c_1 = 0$; evaluating at $(x, y) = (E_{22}, E_{12})$ gives $c_3 E_{12} = 0 \implies c_3 = 0$; evaluating at $(x, y) = (I_2, I_2)$ gives $c_2 I_2 = 0 \implies c_2 = 0$.
- **Degree $3$, $(1, 1, 1)$:** $\sum_{\sigma \in S_3} c_\sigma x_{\sigma(1)} x_{\sigma(2)} x_{\sigma(3)} = 0$. For any fixed $\tau \in S_3$, assign $x_{\tau(1)} = E_{11}$, $x_{\tau(2)} = E_{12}$, $x_{\tau(3)} = E_{22}$. Among all $6$ permutations of $(E_{11}, E_{12}, E_{22})$, only $E_{11} E_{12} E_{22} = E_{12}$ is nonzero, forcing $c_\tau = 0$. $\blacksquare$

**Lemma 2 (Uniqueness of $S_4$ in Multilinear Degree $4$ over Every Field $\mathbb{F}$).** *Let $\mathbb{F}$ be any field (of any characteristic, finite or infinite). Every multilinear degree-$4$ polynomial identity $g(x_1, x_2, x_3, x_4) = \sum_{\sigma \in S_4} c_\sigma x_{\sigma(1)} x_{\sigma(2)} x_{\sigma(3)} x_{\sigma(4)} \in T(\mathrm{Mat}_2(\mathbb{F}))$ is a scalar multiple of $S_4(x_1, x_2, x_3, x_4)$.*

*Proof.* Fix any $\sigma \in S_4$; we show $c_{\sigma \cdot (k, k+1)} = -c_\sigma$ for each adjacent transposition $(k, k+1)$, $k \in \{1, 2, 3\}$:
- **$k = 1$:** Assign $(x_{\sigma(1)}, x_{\sigma(2)}, x_{\sigma(3)}, x_{\sigma(4)}) := (E_{11}, E_{11}, E_{12}, E_{22})$. A product of these four matrix units is nonzero if and only if both copies of $E_{11}$ precede $E_{12}$ and $E_{22}$ follows $E_{12}$. Thus only $\sigma$ and $\sigma \cdot (1, 2)$ survive, both evaluating to $E_{12}$, giving $(c_\sigma + c_{\sigma \cdot (1, 2)}) E_{12} = 0 \implies c_{\sigma \cdot (1, 2)} = -c_\sigma$.
- **$k = 3$:** Assign $(x_{\sigma(1)}, x_{\sigma(2)}, x_{\sigma(3)}, x_{\sigma(4)}) := (E_{11}, E_{12}, E_{22}, E_{22})$. Symmetrically, only $\sigma$ and $\sigma \cdot (3, 4)$ survive (both evaluating to $E_{12}$), giving $c_{\sigma \cdot (3, 4)} = -c_\sigma$.
- **$k = 2$:** Assign $(x_{\sigma(1)}, x_{\sigma(2)}, x_{\sigma(3)}, x_{\sigma(4)}) := (E_{12}, E_{22}, E_{22}, E_{21})$. For a product of four matrix units to have a nonzero $(1, 1)$-entry, its leftmost factor must have row index $1$ (uniquely $E_{12}$) and its rightmost factor must have column index $1$ (uniquely $E_{21}$). Hence only $\sigma$ and $\sigma \cdot (2, 3)$ contribute to the $(1, 1)$-entry (each contributing $+1$), giving $c_\sigma + c_{\sigma \cdot (2, 3)} = 0 \implies c_{\sigma \cdot (2, 3)} = -c_\sigma$.

Since $(1, 2), (2, 3), (3, 4)$ generate $S_4$, we obtain $c_\sigma = \mathrm{sgn}(\sigma) \, c_{\mathrm{id}}$ for all $\sigma \in S_4$, so $g = c_{\mathrm{id}} S_4$. $\blacksquare$

### Explicit 8-Term $\pm 1$ Functional $\varphi$ Separating $H_5$ from $T_5(S_4)$

Let $V_5 \subseteq \mathbb{F}\langle x_0, x_1, x_2, x_3, x_4 \rangle$ be the $120$-dimensional space of multilinear degree-$5$ polynomials, with monomial basis $\{x_{w_0} x_{w_1} x_{w_2} x_{w_3} x_{w_4} : w = (w_0, \dots, w_4) \in S_5\}$. Let $T_5(S_4) \subseteq V_5$ be the subspace spanned by the $30$ degree-$5$ multilinear consequences of $S_4$:
- the $5$ left products $x_a S_4(x_{b_1}, x_{b_2}, x_{b_3}, x_{b_4})$ ($a \in \{0..4\}$, $\{b_1 < b_2 < b_3 < b_4\} = \{0..4\} \setminus \{a\}$);
- the $5$ right products $S_4(x_{b_1}, x_{b_2}, x_{b_3}, x_{b_4}) x_a$;
- the $20$ ordered pair substitutions $S_4(x_a x_b, x_{c_1}, x_{c_2}, x_{c_3})$ ($a \neq b \in \{0..4\}$, $\{c_1 < c_2 < c_3\} = \{0..4\} \setminus \{a, b\}$).

Define the linear functional $\varphi : V_5 \to \mathbb{F}$ (with integer coefficients in $\{-1, 0, +1\}$, hence well-defined over **every** field $\mathbb{F}$) by reading off the following $8$ monomial coefficients (writing `[w]` for the coefficient of $x_{w_0} x_{w_1} x_{w_2} x_{w_3} x_{w_4}$):
$$\varphi(f) \;:=\; -[01342] - [01423] + [03412] - [04123] - [12034] - [12304] - [20134] + [23014].$$

**Lemma 3 (Exact Annihilation of $T_5(S_4)$ and Unit Evaluation on $H_5$).** *Over $\mathbb{Z}$ (and therefore over every field $\mathbb{F}$ of any characteristic):*
1. $\varphi(g) = 0$ *for every $g \in T_5(S_4)$.*
2. $\varphi\big(H_5(x_0, x_1, x_2, x_3, x_4)\big) = +1$.

*Proof.* (1) Each of the $30$ generators of $T_5(S_4)$ is a signed sum of permutations of $4$ blocks; a word $w$ in the support of $\varphi$ contributes $\varphi(w) \cdot \mathrm{sgn}(\pi_w)$ whenever $w$ matches the block structure. Twelve generators hit $0$ of the $8$ words (namely: left $a \in \{3, 4\}$; right $a \in \{0, 1\}$; and pairs $(0,2), (1,0), (2,1), (2,4), (3,1), (3,2), (4,0), (4,3)$). Every remaining generator hits either $2$ or $4$ words and cancels identically over $\mathbb{Z}$:

| Generator of $T_5(S_4)$ | Matching words `(w, coeff in phi, sgn in S_4)` | Exact $\mathbb{Z}$-sum |
|---|---|---|
| $x_0 S_4(x_1,x_2,x_3,x_4)$ | `(01342,-1,+1)`, `(01423,-1,+1)`, `(03412,+1,+1)`, `(04123,-1,-1)` | $-1-1+1+1=0$ |
| $x_1 S_4(x_0,x_2,x_3,x_4)$ | `(12034,-1,-1)`, `(12304,-1,+1)` | $+1-1=0$ |
| $x_2 S_4(x_0,x_1,x_3,x_4)$ | `(20134,-1,+1)`, `(23014,+1,+1)` | $-1+1=0$ |
| $S_4(x_0,x_1,x_3,x_4) x_2$ | `(01342,-1,+1)`, `(03412,+1,+1)` | $-1+1=0$ |
| $S_4(x_0,x_1,x_2,x_4) x_3$ | `(01423,-1,-1)`, `(04123,-1,+1)` | $+1-1=0$ |
| $S_4(x_0,x_1,x_2,x_3) x_4$ | `(12034,-1,+1)`, `(12304,-1,-1)`, `(20134,-1,+1)`, `(23014,+1,+1)` | $-1+1-1+1=0$ |
| $S_4(x_0 x_1, x_2, x_3, x_4)$ | `(01342,-1,+1)`, `(01423,-1,+1)`, `(20134,-1,-1)`, `(23014,+1,+1)` | $-1-1+1+1=0$ |
| $S_4(x_0 x_3, x_1, x_2, x_4)$ | `(03412,+1,+1)`, `(12034,-1,+1)` | $+1-1=0$ |
| $S_4(x_0 x_4, x_1, x_2, x_3)$ | `(04123,-1,+1)`, `(12304,-1,-1)` | $-1+1=0$ |
| $S_4(x_1 x_2, x_0, x_3, x_4)$ | `(03412,+1,-1)`, `(04123,-1,-1)`, `(12034,-1,+1)`, `(12304,-1,-1)` | $-1+1-1+1=0$ |
| $S_4(x_1 x_3, x_0, x_2, x_4)$ | `(01342,-1,+1)`, `(20134,-1,-1)` | $-1+1=0$ |
| $S_4(x_1 x_4, x_0, x_2, x_3)$ | `(01423,-1,-1)`, `(23014,+1,-1)` | $+1-1=0$ |
| $S_4(x_2 x_0, x_1, x_3, x_4)$ | `(12034,-1,-1)`, `(20134,-1,+1)` | $+1-1=0$ |
| $S_4(x_2 x_3, x_0, x_1, x_4)$ | `(01423,-1,-1)`, `(04123,-1,+1)`, `(12304,-1,+1)`, `(23014,+1,+1)` | $+1-1-1+1=0$ |
| $S_4(x_3 x_0, x_1, x_2, x_4)$ | `(12304,-1,+1)`, `(23014,+1,+1)` | $-1+1=0$ |
| $S_4(x_3 x_4, x_0, x_1, x_2)$ | `(01342,-1,+1)`, `(03412,+1,-1)`, `(12034,-1,-1)`, `(20134,-1,-1)` | $-1-1+1+1=0$ |
| $S_4(x_4 x_1, x_0, x_2, x_3)$ | `(03412,+1,-1)`, `(04123,-1,-1)` | $-1+1=0$ |
| $S_4(x_4 x_2, x_0, x_1, x_3)$ | `(01342,-1,-1)`, `(01423,-1,+1)` | $+1-1=0$ |

(2) Every monomial in $H_5(x_0, x_1, x_2, x_3, x_4) = [[x_0, x_1][x_2, x_3] + [x_2, x_3][x_0, x_1],\, x_4]$ has $x_4$ either first or last, and $\{x_0, x_1\}$ adjacent and $\{x_2, x_3\}$ adjacent. Among the $8$ words in $\operatorname{supp}(\varphi)$, none starts with $4$, and among the $4$ ending with $4$ (`12034`, `12304`, `20134`, `23014`), only `23014` has $\{0, 1\}$ adjacent and $\{2, 3\}$ adjacent! In $H_5$, the word $x_2 x_3 x_0 x_1 x_4$ appears uniquely with coefficient $+1$ (from $(x_2 x_3)(x_0 x_1) x_4$). Hence $\varphi(H_5) = (+1) \cdot (+1) = +1$. $\blacksquare$

### Theorem 4 (Quadratic Lower Bound on $Q_{\mathcal{B}}(P_n)$)

For each quadruple $(i, i', j, j') \in [n]^4$, let $\Pi_{i, i', j, j'} : \mathbb{F}\langle X_n \rangle \to V_5$ be the linear operator extracting the multilinear $(1, 1, 1, 1, 1)$-component in the $5$ distinct variables $(A_i, B_{i'}, C_j, D_{j'}, Z)$ and renaming $(A_i, B_{i'}, C_j, D_{j'}, Z) \mapsto (x_0, x_1, x_2, x_3, x_4)$. Define the linear map $M : \mathbb{F}\langle X_n \rangle \to \mathbb{F}^{n^2 \times n^2}$ assigning to each $f \in \mathbb{F}\langle X_n \rangle$ the $n^2 \times n^2$ matrix (with rows indexed by $(i, j) \in [n]^2$ and columns indexed by $(i', j') \in [n]^2$)
$$M(f)_{(i, j),\, (i', j')} \;:=\; \varphi\big(\Pi_{i, i', j, j'}(f)\big).$$

**Theorem 4.** *Let $\mathbb{F}$ be any infinite field (of any characteristic) and let $\mathcal{B} \subseteq T(\mathrm{Mat}_2(\mathbb{F}))$ be any finite set of polynomial identities of $\mathrm{Mat}_2(\mathbb{F})$ generating $P_n$ as a T-ideal, with $R(\mathcal{B}) := \max\big(1,\, \max_{B \in \mathcal{B}} \operatorname{vars}(B)\big)$. Then*
$$Q_{\mathcal{B}}(P_n) \;\ge\; \frac{n^2}{R(\mathcal{B})^2}.$$
*In particular, for Drensky's basis $\mathcal{B}_{\mathrm{Dre}} = \{S_4(x_1, x_2, x_3, x_4),\, W(x_1, x_2, x_3)\}$ ($W = [[x_1, x_2]^2, x_3]$) over characteristic $0$, $Q_{\mathcal{B}_{\mathrm{Dre}}}(P_n) \ge \lceil n^2 / 8 \rceil$.*

*Proof.* First compute $M(P_n)$: since $P_n = \sum_{a=1}^n \sum_{b=1}^n H_5(A_a, B_a, C_b, D_b, Z)$, we have $\Pi_{i, i', j, j'}(P_n) = \delta_{i i'} \delta_{j j'} H_5(x_0, x_1, x_2, x_3, x_4)$, so by Lemma 3(2),
$$M(P_n)_{(i, j),\, (i', j')} \;=\; \delta_{i i'} \delta_{j j'} \cdot \varphi(H_5) \;=\; \delta_{i i'} \delta_{j j'}.$$
Thus $M(P_n) = I_{n^2}$, which has exact matrix rank **$n^2$**.

Now suppose $Q_{\mathcal{B}}(P_n) = k$, so $P_n = \sum_{\ell=1}^k S_\ell$ where each $S_\ell = \sum_{a=1}^{m_\ell} p_{\ell, a} \, g_\ell \, q_{\ell, a}$ with $g_\ell = B_\ell(G_{\ell, 1}, \dots, G_{\ell, r_\ell})$ for some $B_\ell \in \mathcal{B}$ ($r_\ell \le R(\mathcal{B})$) and polynomials $p_{\ell, a}, q_{\ell, a}, G_{\ell, t} \in \mathbb{F}\langle X \rangle$. Applying the algebra endomorphism of $\mathbb{F}\langle X \rangle$ fixing $X_n$ pointwise and mapping every auxiliary variable $y \in X \setminus X_n$ to $0$ preserves $P_n$ and the ideal identity $P_n = \sum_{\ell=1}^k S_\ell$, so without loss of generality all $p_{\ell, a}, q_{\ell, a}, G_{\ell, t}$ lie in $\mathbb{F}\langle X_n \rangle$. Fix one $\ell \in [k]$ and drop the subscript $\ell$: write $S = \sum_{a=1}^m p_a \, B(G_1, \dots, G_r) \, q_a$. We prove $\operatorname{rank}(M(S)) \le r^2$!

1. **Constant shift and homogeneous decomposition:** Write $G_t = c_t + \widetilde{G}_t$ where $c_t \in \mathbb{F}$ is the constant term of $G_t$ and every monomial of $\widetilde{G}_t$ has total degree $\ge 1$. Set $B_{\vec{c}}(y_1, \dots, y_r) := B(c_1 + y_1, \dots, c_r + y_r) \in \mathbb{F}\langle y_1, \dots, y_r \rangle$. For any $M_1, \dots, M_r \in \mathrm{Mat}_2(\mathbb{F})$, $c_t I_2 + M_t \in \mathrm{Mat}_2(\mathbb{F})$, so $B_{\vec{c}} \in T(\mathrm{Mat}_2(\mathbb{F}))$. By Lemma 1 (using that $\mathbb{F}$ is infinite), every homogeneous component $B_{\vec{c}}^{(e)}$ lies in $T(\mathrm{Mat}_2(\mathbb{F}))$ and $B_{\vec{c}}^{(0)} = B_{\vec{c}}^{(1)} = B_{\vec{c}}^{(2)} = B_{\vec{c}}^{(3)} = 0$. Hence
   $$g \;=\; B_{\vec{c}}^{(4)}(\widetilde{G}) \;+\; B_{\vec{c}}^{(5)}(\widetilde{G}) \;+\; B_{\vec{c}}^{(\ge 6)}(\widetilde{G}).$$
   Decompose $S = S^{(4)} + S^{(5)} + S^{(\ge 6)}$ accordingly. Since every $\widetilde{G}_t$ has minimum degree $\ge 1$, every monomial of $S^{(\ge 6)}$ has total degree $\ge 6$, so $\Pi_{i, i', j, j'}(S^{(\ge 6)}) = 0$ and $M(S^{(\ge 6)}) = 0$.

2. **Exact annihilation of $S^{(4)}$:** Write each polynomial by homogeneous degree in $X_n$: $p_a = p_a^{(0)} + p_a^{(1)} + \cdots$, $q_a = q_a^{(0)} + q_a^{(1)} + \cdots$, $\widetilde{G}_t = G_t^{(1)} + G_t^{(2)} + \cdots$. Since $B_{\vec{c}}^{(4)}$ is homogeneous of degree $4$, the degree-$5$ component of $p_a \, B_{\vec{c}}^{(4)}(\widetilde{G}) \, q_a$ is
   $$p_a^{(1)} B_{\vec{c}}^{(4)}(G^{(1)}) q_a^{(0)} \;+\; p_a^{(0)} B_{\vec{c}}^{(4)}(G^{(1)}) q_a^{(1)} \;+\; p_a^{(0)} q_a^{(0)} \big(B_{\vec{c}}^{(4)}(G^{(1)} + G^{(2)})\big)^{(5)}.$$
   Fix any $(i, i', j, j') \in [n]^4$ and rename $(A_i, B_{i'}, C_j, D_{j'}, Z) \mapsto (x_0, x_1, x_2, x_3, x_4)$. Recall that for any degree-$4$ identity $H(u_1, u_2, u_3, u_4) \in T(\mathrm{Mat}_2(\mathbb{F}))$, its $(1, 1, 1, 1)$-multilinear part $H^{(1,1,1,1)}(u_1, u_2, u_3, u_4) = \sum_{I \subseteq [4]} (-1)^{4 - |I|} H(u_1 \mathbf{1}_{1 \in I}, \dots, u_4 \mathbf{1}_{4 \in I})$ lies in $T(\mathrm{Mat}_2(\mathbb{F}))$ over every field $\mathbb{F}$, and therefore equals a scalar multiple of $S_4(u_1, u_2, u_3, u_4)$ by Lemma 2! Applying this to each of the three pieces under $\Pi_{i, i', j, j'}$:
   - In $p_a^{(1)} B_{\vec{c}}^{(4)}(G^{(1)}) q_a^{(0)}$: each variable $x_s$ ($s \in \{0..4\}$) picked from $p_a^{(1)}$ multiplies the $(1,1,1,1)$-multilinear part of $B_{\vec{c}}^{(4)}(G^{(1)}|_{\{x_0..x_4\}\setminus\{x_s\}})$, which by Lemma 2 is a scalar multiple of $S_4$ in the remaining $4$ variables; hence it lies in $T_5(S_4)$.
   - In $p_a^{(0)} B_{\vec{c}}^{(4)}(G^{(1)}) q_a^{(1)}$: symmetrically lies in $T_5(S_4)$.
   - In $\big(B_{\vec{c}}^{(4)}(G^{(1)} + G^{(2)})\big)^{(5)}$: write the linear-and-squarefree-quadratic restriction of $G_t^{(1)} + G_t^{(2)}$ to $\{x_0..x_4\}$ as $\bar{G}_t = \sum_{p=0}^4 \alpha_{t, p} x_p + \sum_{p \neq q} \beta_{t, p, q} x_p x_q$. Every multilinear $(1,1,1,1,1)$-monomial in the expansion of $B_{\vec{c}}^{(4)}(\bar{G}_1, \dots, \bar{G}_r)$ arises by selecting one ordered pair $(p, q)$ ($p \neq q$) from the quadratic part in one factor and the remaining three distinct variables $\{r_1, r_2, r_3\} = \{0..4\} \setminus \{p, q\}$ from the linear parts in the other three factors. Introducing a fresh variable $w$ and defining the homogeneous degree-$4$ identity
     $$H_{p, q}(w, x_{r_1}, x_{r_2}, x_{r_3}) \;:=\; B_{\vec{c}}^{(4)}\!\Big(\beta_{1, p, q} w + \sum_{s=1}^3 \alpha_{1, r_s} x_{r_s},\; \dots,\; \beta_{r, p, q} w + \sum_{s=1}^3 \alpha_{r, r_s} x_{r_s}\Big) \;\in\; T(\mathrm{Mat}_2(\mathbb{F})),$$
     we have the exact polynomial identity
     $$\Pi_{i, i', j, j'}\!\big(B_{\vec{c}}^{(4)}(G^{(1)} + G^{(2)})\big) \;=\; \sum_{p \neq q \in \{0..4\}} H_{p, q}^{(1, 1, 1, 1)}(w, x_{r_1}, x_{r_2}, x_{r_3})\Big|_{w \leftarrow x_p x_q}.$$
     By Lemma 2, each $H_{p, q}^{(1,1,1,1)}$ is a scalar multiple of $S_4(w, x_{r_1}, x_{r_2}, x_{r_3})$, so substituting $w \leftarrow x_p x_q$ yields a linear combination of $S_4(x_p x_q, x_{r_1}, x_{r_2}, x_{r_3}) \in T_5(S_4)$.

   Hence $\Pi_{i, i', j, j'}(S^{(4)}) \in T_5(S_4)$ for every $(i, i', j, j') \in [n]^4$, so **by Lemma 3(1), $M(S^{(4)}) = 0$ identically!**

3. **Constant rank bound on $S^{(5)}$:** Because $B_{\vec{c}}^{(5)}$ has homogeneous degree $5$ and every $\widetilde{G}_t$ has minimum degree $\ge 1$, the degree-$5$ component of $S^{(5)} = \sum_{a=1}^m p_a B_{\vec{c}}^{(5)}(\widetilde{G}) q_a$ collapses to the single scalar multiple
   $$\big(S^{(5)}\big)^{(5)} \;=\; C \cdot B_{\vec{c}}^{(5)}(L_1, \dots, L_r), \qquad C := \sum_{a=1}^m p_a^{(0)} q_a^{(0)} \in \mathbb{F}, \qquad L_t := G_t^{(1)}.$$
   Expand each linear form $L_t$ ($t \in [r]$) as
   $$L_t \;=\; \sum_{i=1}^n \alpha_{t, i} A_i + \sum_{i'=1}^n \beta_{t, i'} B_{i'} + \sum_{j=1}^n \gamma_{t, j} C_j + \sum_{j'=1}^n \delta_{t, j'} D_{j'} + \zeta_t Z,$$
   and write $B_{\vec{c}}^{(5)}(y_1, \dots, y_r) = \sum_{\vec{t} = (t_0, t_1, t_2, t_3, t_4) \in [r]^5} \kappa_{\vec{t}} \, y_{t_0} y_{t_1} y_{t_2} y_{t_3} y_{t_4}$. For each word $w = (w_0, \dots, w_4) \in \operatorname{supp}(\varphi)$, let $p_v(w) \in \{0..4\}$ be the unique position where $w_{p_v(w)} = v$ (so $p_0(w)$ is the position of $A_i$, $p_1(w)$ of $B_{i'}$, $p_2(w)$ of $C_j$, $p_3(w)$ of $D_{j'}$, $p_4(w)$ of $Z$). Then
   $$M(S^{(5)})_{(i, j),\, (i', j')} \;=\; \sum_{w \in \operatorname{supp}(\varphi)} \sum_{\vec{t} \in [r]^5} C\, \varphi(w)\, \kappa_{\vec{t}}\, \zeta_{t_{p_4(w)}} \cdot \big(\alpha_{t_{p_0(w)}, i}\, \gamma_{t_{p_2(w)}, j}\big) \cdot \big(\beta_{t_{p_1(w)}, i'}\, \delta_{t_{p_3(w)}, j'}\big).$$
   Grouping terms by the ordered pair $(u, v) := (t_{p_0(w)}, t_{p_2(w)}) \in [r]^2$ shows that every **column** $M(S^{(5)})_{\cdot,\, (i', j')}$ of the $n^2 \times n^2$ matrix $M(S^{(5)})$ lies in the linear span of the at most $r^2$ column vectors $\{\alpha_u \otimes \gamma_v : (u, v) \in [r]^2\} \subseteq \mathbb{F}^{n^2}$ (where $(\alpha_u \otimes \gamma_v)_{(i, j)} := \alpha_{u, i} \gamma_{v, j}$; symmetrically, every row lies in $\operatorname{span}\{\beta_{u'} \otimes \delta_{v'}\}$)! Therefore
   $$\operatorname{rank}\big(M(S)\big) \;=\; \operatorname{rank}\big(M(S^{(5)})\big) \;\le\; r^2 \;\le\; R(\mathcal{B})^2.$$
   *(Refinement for Drensky's basis $\mathcal{B}_{\mathrm{Dre}} = \{S_4, W\}$ over characteristic $0$: for $B = S_4$, $B_{\vec{c}}^{(5)} = 0$ so $\operatorname{rank}(M(S)) = 0$; for $B = W(y_1, y_2, y_3) = [[y_1, y_2]^2, y_3]$, $B_{\vec{c}} = W$ is already homogeneous of degree $5$ and every monomial $y_{t_0} \cdots y_{t_4}$ of $W$ contains $y_3$ exactly once, so $(t_{p_0(w)}, t_{p_2(w)}) \neq (3, 3)$, restricting $(u, v)$ to at most $3^2 - 1 = 8$ pairs and yielding $\operatorname{rank}(M(S)) \le 8$!)*

4. **Rank subadditivity:** By linearity of $M$ and subadditivity of matrix rank,
   $$n^2 \;=\; \operatorname{rank}\big(M(P_n)\big) \;\le\; \sum_{\ell=1}^k \operatorname{rank}\big(M(S_\ell)\big) \;\le\; k \cdot R(\mathcal{B})^2,$$
   whence $Q_{\mathcal{B}}(P_n) = k \ge n^2 / R(\mathcal{B})^2$ (and $Q_{\mathcal{B}_{\mathrm{Dre}}}(P_n) \ge \lceil n^2 / 8 \rceil$). $\blacksquare$

---

## 4. Explicit $O(n)$-Line, $O(n \log n)$-Size $\mathbb{P}_c(\mathbb{F})$ Proof of $\llbracket F_n = 0 \rrbracket_2$

We now exhibit an explicit $\mathbb{P}_c(\mathbb{F})$ proof $\pi_n$ of all $4$ equations in $\llbracket F_n = 0 \rrbracket_2$, adhering literally to the axioms and inference rules of Definition `def:arithmetic_proofs` (`MatrixProofs.tex` Appendix E, L1967–1997) over **any** field $\mathbb{F}$ (char $0$ or char $p > 0$), using **$0$ instances of the Circuit axiom**.

### 4.1 Constant-Line Derived Schemas

Recall the exact axiom schemas of $\mathbb{P}_c(\mathbb{F})$ (L1979–1988): Identity ($F=F$), Product commutativity ($FG = GF$), Addition commutativity ($F+G = G+F$), Add/Mul Associativity ($F+(G+H)=(F+G)+H$, $F(GH)=(FG)H$), Left distributivity ($F(G+H) = FG + FH$), Zero element ($F+0 = F$, $F \cdot 0 = 0$), Unit element ($F \cdot 1 = F$), Field identities ($c = a+b$, $d = a' \cdot b'$), and the $4$ rules Symmetry, Transitivity, Addition congruence, Multiplication congruence. Writing $\mu := -1 \in \mathbb{F}$ (so $0 = 1 + \mu$ and $1 = \mu \cdot \mu$ are valid field identities in every field $\mathbb{F}$), each of the following derived schemas takes $O(1)$ lines and preserves circuit size up to an additive $O(1)$ overhead on its arguments:
1. `zero_add_left(F)`: $0 + F = F$ ($3$ lines: `comm_add`, `zero_add`, `trans`).
2. `zero_mul_left(F)`: $0 \cdot F = 0$ ($3$ lines: `comm_mul`, `zero_mul`, `trans`).
3. `unit_mul_left(F)`: $1 \cdot F = F$ ($3$ lines: `comm_mul`, `unit_mul`, `trans`).
4. `right_dist(G, H, F)`: $(G + H)F = GF + HF$ ($7$ lines via `comm_mul` and `dist`).
5. `cancel_self(F)`: $F + \mu F = 0$ ($14$ lines: $F + \mu F = F \cdot 1 + F \cdot \mu = F(1 + \mu) = F \cdot 0 = 0$).
6. `swap_2x2_add(A, B, C, D)`: $(A + B) + (C + D) = (A + C) + (B + D)$ ($\le 15$ lines via `assoc_add` and `comm_add`).
7. `neg_from_sum0(A, B)` (from $A + B = 0$, derive $B = \mu A$): $B = B + 0 = B + (A + \mu A) = (A + B) + \mu A = 0 + \mu A = \mu A$ ($\le 32$ lines excluding premise, including `cancel_self`).
8. `mu_mul_pair(A, B)`: $(\mu A)(\mu B) = A B$ ($\le 16$ lines via `assoc_mul`, `comm_mul`, $1 = \mu \cdot \mu$, `unit_mul_left`).
9. `sum_zero_pair` (from $X = 0$ and $Y = 0$, derive $X + Y = 0$): $X + Y = 0 + 0 = 0$ ($\le 3$ lines).
10. `simplify_mu_entry`: under Convention B, $\mu \cdot Y + 0 \cdot Y' = \mu \cdot Y$ takes $\le 7$ lines (row 1) and $0 \cdot Y' + \mu \cdot Y = \mu \cdot Y$ takes $\le 9$ lines (row 2) via `zero_mul_left` and `zero_add`/`zero_add_left` (under Convention A, $1$ `id` line).

### 4.2 Three-Phase Construction of $\pi_n$

Let $u_{ij} := (U_n)_{ij}$, $v_{ij} := (V_n)_{ij}$, $m_{ij} := (M_n)_{ij}$, $z_{ij} := Z_{ij}$, $f_{ij} := (F_n)_{ij}$ in $\llbracket F_n \rrbracket_2$.

- **Phase 1 (Leaf commutator traces — $2n$ leaves $K_1, \dots, K_n, L_1, \dots, L_n$):**
  For each leaf $K_i = (A_i B_i) + (\mu (B_i A_i))$, simplify $(\mu(B_i A_i))_{11} = \mu (B_i A_i)_{11}$ and $(\mu(B_i A_i))_{22} = \mu (B_i A_i)_{22}$ via `simplify_mu_entry`, apply `swap_2x2_add` and `dist` to obtain
  $$(K_i)_{11} + (K_i)_{22} \;=\; \big((A_i B_i)_{11} + (A_i B_i)_{22}\big) + \mu \cdot \big((B_i A_i)_{11} + (B_i A_i)_{22}\big),$$
  prove $(B_i A_i)_{11} + (B_i A_i)_{22} = (A_i B_i)_{11} + (A_i B_i)_{22}$ via one `swap_2x2_add` and four `comm_mul` axioms on $(b_{11}a_{11} + b_{12}a_{21}) + (b_{21}a_{12} + b_{22}a_{22})$, and finish with `cancel_self` to obtain $(K_i)_{11} + (K_i)_{22} = 0$ (and identically $(L_j)_{11} + (L_j)_{22} = 0$).
  - *Cost per leaf:* $O(1)$ lines ($\le 81$ lines in Conv B [`81` first leaf, `78` thereafter with cached field axioms]; $\le 66$ in Conv A [`66` first leaf, `63` thereafter]), every circuit depending only on the $8$ entry variables of $(A_i, B_i)$ (or $(C_j, D_j)$) plus $\{0, 1, \mu\}$ ($\le 120$ DAG nodes per line).
  - *Phase 1 total:* $\le 156 n + 3 = O(n)$ lines in Conv B ($\le 126 n + 3$ in Conv A) and $O(n)$ unshared DAG nodes.

- **Phase 2 (Balanced binary tree trace propagation — $2(n - 1)$ internal nodes across $\mathcal{T}_U, \mathcal{T}_V$):**
  Proceed bottom-up on $\mathcal{T}_U$ and $\mathcal{T}_V$. At each internal addition node $S = S^{(1)} + S^{(2)}$ covering $s = s(S)$ leaves, we already have $S^{(1)}_{11} + S^{(1)}_{22} = 0$ and $S^{(2)}_{11} + S^{(2)}_{22} = 0$. Apply `swap_2x2_add`, `sum_zero_pair`, and `trans` ($\le 19$ lines; $18$ lines once $0 + 0 = 0$ is cached) to deduce
  $$S_{11} + S_{22} \;=\; (S^{(1)}_{11} + S^{(2)}_{11}) + (S^{(1)}_{22} + S^{(2)}_{22}) \;=\; (S^{(1)}_{11} + S^{(1)}_{22}) + (S^{(2)}_{11} + S^{(2)}_{22}) \;=\; 0 + 0 \;=\; 0.$$
  At the roots we obtain the two lines $u_{11} + u_{22} = 0$ and $v_{11} + v_{22} = 0$.
  - *Size bound:* Under Convention B (which dominates Convention A), each leaf commutator entry $(K_i)_{pq}$ has $\le 25$ DAG nodes, so for any subtree $S$ on $s$ leaves, $|S_{pq}|_{\mathrm{nodes}} \le 25 s + (s - 1) < 26 s$. On every one of the $\le 19$ lines at node $S$, both circuits combine at most the four subcircuits $S^{(1)}_{11}, S^{(1)}_{22}, S^{(2)}_{11}, S^{(2)}_{22}$ and $0$ with $\le 3$ `+` gates, so $|lhs|_{\mathrm{nodes}} + |rhs|_{\mathrm{nodes}} \le 2(52 s + 4) \le 112 s$.
  - Because $\mathcal{T}_U$ and $\mathcal{T}_V$ are balanced binary trees on $n$ leaves, every leaf has depth $\le \lceil \log_2 n \rceil$, so
    $$\sum_{\text{internal node } S \in \mathcal{T}_U} s(S) \;=\; \sum_{i=1}^n \operatorname{depth}_{\mathcal{T}_U}(K_i) \;\le\; n \lceil \log_2 n \rceil,$$
    and identically for $\mathcal{T}_V$.
  - *Phase 2 total:* $\le 36(n - 1) + 1 = O(n)$ lines and $\le 2 \cdot 19 \cdot 112 \cdot n \lceil \log_2 n \rceil = 4256\, n \lceil \log_2 n \rceil = O(n \log n)$ unshared DAG nodes!

- **Phase 3 (Top $2 \times 2$ scalar-matrix gadget — $O(1)$ lines treating $u_{ij}, v_{ij}$ as opaque subcircuits):**
  1. Apply `neg_from_sum0` to $u_{11} + u_{22} = 0$ and $v_{11} + v_{22} = 0$ to derive $u_{22} = \mu u_{11}$ and $v_{22} = \mu v_{11}$.
  2. Rearrange $m_{12} = (u_{11} v_{12} + u_{12} v_{22}) + (v_{11} u_{12} + v_{12} u_{22})$ via `comm_add`, `swap_2x2_add`, `comm_mul`, `right_dist`, `dist` into $(u_{11} + u_{22}) v_{12} + u_{12}(v_{11} + v_{22}) = 0 \cdot v_{12} + u_{12} \cdot 0 = 0$; symmetrically prove $m_{21} = 0$.
  3. Using `mu_mul_pair`, derive $u_{22} v_{22} = u_{11} v_{11}$ and $v_{22} u_{22} = v_{11} u_{11}$, and substitute into $m_{22} = (u_{21} v_{12} + u_{22} v_{22}) + (v_{21} u_{12} + v_{22} u_{22})$, then rearrange via `comm_add`, `swap_2x2_add`, and `comm_mul` ($v_{21} u_{12} = u_{12} v_{21}$, $u_{21} v_{12} = v_{12} u_{21}$) to obtain $m_{22} = m_{11}$.
  4. For each of the $4$ entries $(i, j) \in \{1, 2\}^2$, substitute $m_{12} = 0$, $m_{21} = 0$, $m_{22} = m_{11}$ to derive $(M_n Z)_{ij} = m_{11} z_{ij}$ and $(Z M_n)_{ij} = z_{ij} m_{11} = m_{11} z_{ij}$, apply `simplify_mu_entry` to get $(\mu (Z M_n))_{ij} = \mu (m_{11} z_{ij})$, and finish with `cancel_self` to obtain $f_{ij} = 0$!
  - *Phase 3 total:* A fixed constant number of lines ($\le 425$ lines in Conv B, $\le 390$ in Conv A; combining Phases 1–3 gives exact total counts verified in `verify.py`: $192n + 383$ in Conv B and $160n + 351$ in Conv A for $n \ge 2$). Since all $8$ subcircuits $u_{pq}, v_{pq}$ together contain $\le 208 n$ DAG nodes and every Phase 3 line adds $O(1)$ gates atop $\{u_{pq}, v_{pq}, z_{pq}\}$, every circuit in Phase 3 has $O(n)$ DAG nodes, giving $O(n)$ unshared DAG nodes total!

### 4.3 Combined Bounds and Refutation of Conjecture II

Summing Phases 1–3 yields a literal $\mathbb{P}_c(\mathbb{F})$ proof $\pi_n$ of $\llbracket F_n = 0 \rrbracket_2$ (using $0$ Circuit axioms) with:
- **Exact line count:** $|\pi_n| = 192n + 383$ (Convention B, $\mathrm{char}(\mathbb{F}) \neq 2$; $192n + 381$ in char $2$) and $|\pi_n| = 160n + 351$ for $n \ge 2$ ($509$ at $n = 1$; Convention A, $\mathrm{char}(\mathbb{F}) \neq 2$; $160n + 349$ / $507$ in char $2$).
- **Unshared total vertex & edge proof sizes:** $\operatorname{size}_{\mathrm{unshared}}(\pi_n) = O(n \log n)$ vertices, and since every gate has in-degree $\le 2$, $\operatorname{edges}_{\mathrm{unshared}}(\pi_n) \le 2 \operatorname{size}_{\mathrm{unshared}}(\pi_n) = O(n \log n)$ edges.

Combining with Theorem 4 ($Q_{\mathcal{B}}(P_n) \ge n^2 / R(\mathcal{B})^2$) proves the Main Theorem and disproves Conjecture II (`MatrixProofs.tex` L846–850 & L2009–2011). $\blacksquare$

---

## 5. Remarks

1. **Simultaneous Resolution of Conjecture I and Speedup Between $\mathbb{P}_c(\mathbb{F})$ and $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$:** Over characteristic $0$, $|F_n| = 14n + 7 = \Theta(N)$ (where $N = 4n + 1$ is the number of variables) while $Q_{\mathcal{B}}(P_n) = \Omega_{\mathcal{B}}(N^2)$. This unconditionally proves **Conjecture I** (`MatrixProofs.tex` Section 3.1, L777–781) at $d = 2, r = 1 < 2$, giving an explicit quadratic $\Omega(s_n^2)$ line-count lower bound on $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$ proofs (`prop:Pmatd-connection`, L666–669), while simultaneously separating $\mathbb{P}_c(\mathbb{F})$ ($O(n)$ lines, $O(n \log n)$ total size) from $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$ ($\Omega(n^2)$ lines) by a quadratic factor.
2. **Comparison with $d = 1$:** For $d = 1$, Hrubeš (`[Hru11]`, cited in `MatrixProofs.tex` L615, L633) proved $|\vdash_{\mathbb{P}_c(\mathbb{F})} F = 0| \ge Q_{\{[x,y]\}}(f)$, because every commutativity axiom in $\mathbb{P}_c(\mathbb{F})$ is literally a single substitution instance of the basis element $[x, y]$. Our counterexample shows that this correspondence breaks down immediately at **$d = 2$**: entry-wise reasoning in $\mathbb{P}_c(\mathbb{F})$ accesses linear matrix invariants (such as $\operatorname{tr}(U_n) = 0$) that compress $n^2$ degree-$5$ Hall instances into $O(n)$ entry-wise trace cancellations.
3. **Separate Finite-Field $GF(2)$ Propositional Variant (Appendix E.2, L2110–2114):** Our $\mathbb{P}_c(\mathbb{F})$ upper bound (Section 4) holds verbatim over every field $\mathbb{F}$, including $\mathbb{F} = GF(2)$. However, our lower bound (Theorem 4) uses Lemma 1 (homogeneous decomposition over an **infinite** field $\mathbb{F}$): over the finite field $GF(2)$, $\mathrm{Mat}_2(GF(2))$ possesses non-homogeneous identities with low-degree components such as $B(y) = (y^2 + y)^2(y^2 + y + 1) = y^6 + y^5 + y^3 + y^2$, whose substitution $y \mapsto U_n + V_n$ produces a degree-$4$ term $(U_n + V_n)^2$ directly inside degree $5$ when commuted with $Z$. Thus the separate speculative $GF(2)$ propositional conjecture in Appendix E.2 (L2110–2114) is not settled by the degree-$5$ functional $\varphi$ alone.

---

## 6. Computational Verification Scope

The companion exact-arithmetic script `verify.py` (pure integers and `Fraction` without any floating-point literals or `/` true-division operators; AST-checked) independently verifies four suites under `.venv/bin/python -B -W error -u`:
1. **Suite 1 (Lemmas 1–2 Witnesses & Identity Check):** Verifies all matrix-unit witnesses in Lemmas 1 and 2 over $\mathbb{Z}$ across all $6$ permutations of $S_3$ and all $24$ permutations of $S_4$, and evaluates $H_5 = 0$ identically on $500$ non-commuting $2 \times 2$ integer matrix $5$-tuples.
2. **Suite 2 (8-Term Functional $\varphi$ & Rank Bounds):** Exhaustively checks $\varphi(g) = 0$ over $\mathbb{Z}$ on all $30$ generators of $T_5(S_4)$, checks $\varphi(H_5) = +1$ (uniquely hitting `23014`), verifies $M(P_n) = I_{n^2}$ of exact rank $n^2$ for $n \in \{1..4\}$, computes exact $\mathbb{Q}$-rank $\operatorname{rank}(M(W(L_1, L_2, L_3))) = 5 \le 8$ on a deterministic $16 \times 16$ ($n = 4$) instance, and verifies $\varphi$ kills a full nonlinear $p \cdot S_4(G_1, G_2, G_3, G_4) \cdot q$ ideal term with constant and quadratic terms in all four slots.
3. **Suite 3 (Literal Circuit $F_n$, $\llbracket F_n \rrbracket_2$, Proof Generator $\pi_n$, and Independent Strict $\mathbb{P}_c(\mathbb{F})$ Verifier):** Builds $F_n$ ($|F_n| = 14n + 7$), applies Definition `def:double-bracket` under **both** Conventions A and B across both $\mathrm{char}(\mathbb{F}) = 0$ and $\mathrm{char}(\mathbb{F}) = 2$, generates $\pi_n$, and runs a completely independent strict syntax-level $\mathbb{P}_c(\mathbb{F})$ verifier (using $0$ Circuit axioms) across $n \in \{1, 2, 3, 4, 8, 16, 32, 64\}$, verifying the exact line formulas ($192n + 383$, $160n + 351$, $192n + 381$, $160n + 349$) and unshared total node/edge sizes ($\le 2000\, n \lceil \log_2 n \rceil + 58000\, n$ nodes and $\le 3200\, n \lceil \log_2 n \rceil + 87000\, n$ edges).
4. **Suite 4 (Exact NC Polynomial Identity & Concrete Crossover at $n = 2048$):** Expands $F_n$ symbolically in $\mathbb{Z}\langle X_n \rangle$ to confirm $F_n = P_n$ verbatim ($n = 1, 2$: $16, 64$ monomials), strictly syntax-verifies all $393,599$ lines of $\pi_{2048}$ under Convention B ($|F_{2048}| = 28,679$, $393,599 < 524,288 = \lceil 2048^2 / 8 \rceil \le Q_{\mathcal{B}_{\mathrm{Dre}}}(P_{2048})$), and verifies the exact integer unshared-size crossover at $n = 2^{20}$.
