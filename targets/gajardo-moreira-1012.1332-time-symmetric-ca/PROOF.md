# Disproof of Gajardo–Moreira (2010): Time-Symmetric 1D Cellular Automata Are Strictly Inside $\ker(h_-)$ and Not Closed Under Composition

**Primary-source problem:** Anahí Gajardo and Andrés Moreira, *"Time-symmetric Cellular Automata"*, *Proc. JAC 2010* (TUCS, Dec 2010), pp. 180–190; `arXiv:1012.1332v1` (6 Dec 2010; `tools/.arxiv_cache/eprint/1012.1332/{ts,conclusiones}.tex`):

- **Question Q3** (`ts.tex:95`, `conclusiones.tex:15–18`): *"Do time-symmetric CA correspond to the kernel of Kari's $h_-$ morphism? We conjecture a positive answer for these three questions, at least in dimension 1."*
- **Question Q4** (`conclusiones.tex:20`): *"Notice that if the answer to the third question is positive, then time-symmetric CA would be closed under composition. This is by no means obvious, and in fact it is a further interesting open question."*

*(Context note: Question Q2 of `1012.1332v1` — decidability of 1D time-symmetry — was settled negatively in `arXiv:2612.11063v1` [8 Dec 2026], which does not address Q4 or give an explicit element of $\ker(h_-)$ that is not time-symmetric. Below we give a completely elementary, self-contained 10-line counterexample on $A = \{0, 1\}^3$ that directly refutes **both** Q3 and Q4, and in fact refutes even weak time-symmetry — conjugacy to $F^{-1}$ by **any** shift-commuting bijection.)*

---

## Theorem

*Let $A := \{0, 1\}^3$ (alphabet size $8$), let $\sigma : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$ denote the left shift $\sigma(x, y, z)_i := (x_{i + 1}, y_{i + 1}, z_{i + 1})$, and define the two 1D reversible cellular automata $P_1, P_2 : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$ by*
$$P_1(x, y, z)_i := (x_{i - 1},\; y_{i + 1},\; z_i), \qquad P_2(x, y, z)_i := (x_{i - 1},\; y_i,\; z_{i + 1}).$$
*Set $F := P_1 \circ P_2$, so $F(x, y, z)_i = (x_{i - 2},\; y_{i + 1},\; z_{i + 1})$. Then:*
1. *Both $P_1$ and $P_2$ are radius-$1$ **time-symmetric** 1D reversible cellular automata on $A^{\mathbb{Z}}$ (each is a composition of two explicit 1D CA involutions).*
2. *$F = P_1 \circ P_2$ is a radius-$2$ 1D reversible cellular automaton belonging to $\ker(h_-)$ (where $h_- : \mathrm{Aut}(A^{\mathbb{Z}}) \to (\mathbb{Q} \setminus \{0\}, \cdot)$ is Kari's homomorphism).*
3. *There is **no** shift-commuting bijection $H : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$ (in particular, no 1D CA involution, and not even a non-continuous or non-involutive shift-commuting bijection) satisfying $H \circ F \circ H^{-1} = F^{-1}$. Hence $F$ is **not** time-symmetric (and not even weakly time-symmetric).*
4. *On periodic configurations, $\big|\mathrm{Fix}(\sigma^2 \circ F) \cap \mathrm{Fix}(\sigma^{3m})\big| = 2^{3m + 6}$ for every integer $m \ge 1$, whereas $\big|\mathrm{Fix}(\sigma^{-2} \circ F)\big| = 64$. Thus for every $m \ge 1$, $F$ is not conjugate to $F^{-1}$ by any shift-commuting bijection even when restricted to $\mathrm{Fix}(\sigma^{3m})$.*
5. *By contrast, $F$ **is** abstractly time-symmetric: the continuous (non-shift-commuting) involution $R(x, y, z)_i := (x_{-i}, y_{-i}, z_{-i})$ satisfies $R \circ F \circ R = F^{-1}$.*

*Consequently:*
- ***(Refutes Q3):*** *Time-symmetric 1D cellular automata are a **proper** subset of $\ker(h_-)$.*
- ***(Refutes Q4):*** *Time-symmetric 1D cellular automata are **not** closed under composition.*
- ***(Corollary):*** *Abstract time-symmetry does not imply weak time-symmetry on $A^{\mathbb{Z}}$ ($|A| = 8$).*

---

## Proof

**Part 1 ($P_1$ and $P_2$ are time-symmetric 1D RCAs).**
Both $P_1$ and $P_2$ are continuous (radius $1$) and commute with $\sigma$, with continuous shift-commuting inverses
$$P_1^{-1}(x, y, z)_i = (x_{i + 1},\; y_{i - 1},\; z_i), \qquad P_2^{-1}(x, y, z)_i = (x_{i + 1},\; y_i,\; z_{i - 1}),$$
so $P_1, P_2 \in \mathrm{Aut}(A^{\mathbb{Z}})$. Define four radius-$\le 1$ 1D cellular automata on $A^{\mathbb{Z}}$:
$$\begin{aligned}
H_1(x, y, z)_i &:= (y_i,\; x_i,\; z_i), & G_1(x, y, z)_i &:= (y_{i - 1},\; x_{i + 1},\; z_i),\\
H_2(x, y, z)_i &:= (z_i,\; y_i,\; x_i), & G_2(x, y, z)_i &:= (z_{i - 1},\; y_i,\; x_{i + 1}).
\end{aligned}$$
All four commute with $\sigma$ and are continuous (hence are 1D CAs). Direct evaluation checks that all four are involutions:
- $H_1^2(x, y, z)_i = (x_i, y_i, z_i)$ and $H_2^2(x, y, z)_i = (x_i, y_i, z_i)$;
- $G_1^2(x, y, z)_i = G_1\big((y_{j - 1}, x_{j + 1}, z_j)_{j \in \mathbb{Z}}\big)_i = (x_{(i - 1) + 1}, y_{(i + 1) - 1}, z_i) = (x_i, y_i, z_i)$;
- $G_2^2(x, y, z)_i = G_2\big((z_{j - 1}, y_j, x_{j + 1})_{j \in \mathbb{Z}}\big)_i = (x_{(i - 1) + 1}, y_i, z_{(i + 1) - 1}) = (x_i, y_i, z_i)$.

Moreover:
- $(G_1 \circ H_1)(x, y, z)_i = G_1(y, x, z)_i = (x_{i - 1}, y_{i + 1}, z_i) = P_1(x, y, z)_i$, and $(H_1 \circ P_1 \circ H_1)(x, y, z)_i = H_1(y_{i - 1}, x_{i + 1}, z_i) = (x_{i + 1}, y_{i - 1}, z_i) = P_1^{-1}(x, y, z)_i$.
- $(G_2 \circ H_2)(x, y, z)_i = G_2(z, y, x)_i = (x_{i - 1}, y_i, z_{i + 1}) = P_2(x, y, z)_i$, and $(H_2 \circ P_2 \circ H_2)(x, y, z)_i = H_2(z_{i - 1}, y_i, x_{i + 1}) = (x_{i + 1}, y_i, z_{i - 1}) = P_2^{-1}(x, y, z)_i$.

Thus both $P_1$ and $P_2$ are time-symmetric 1D RCAs (note: also $P_1, P_2$ have radius $1$ and involve only the identity and swaps on two coordinates).

**Part 2 ($F = P_1 \circ P_2 \in \ker(h_-)$).**
Direct composition gives
$$F(x, y, z)_i = P_1\big((x_{j - 1}, y_j, z_{j + 1})_{j \in \mathbb{Z}}\big)_i = (x_{i - 2},\; y_{i + 1},\; z_{i + 1}),$$
which is a radius-$2$ 1D RCA with inverse $F^{-1}(x, y, z)_i = (x_{i + 2}, y_{i - 1}, z_{i - 1})$. Since $F = G_1 \circ H_1 \circ G_2 \circ H_2$ is a composition of four CA involutions, and Kari's $h_-$ is a group homomorphism from $(\mathrm{Aut}(A^{\mathbb{Z}}), \circ)$ into $(\mathbb{Q} \setminus \{0\}, \cdot)$ whose kernel contains every involution (Gajardo–Moreira `arXiv:1012.1332v1`, `ts.tex:95`: $h_-(I)^2 = h_-(I^2) = h_-(\mathrm{id}) = 1$, and $h_-$ takes positive rational values — note that even if one only knows $h_-(I) \in \{+1, -1\}$, $h_-(P_1) = 1$ since $P_1$ is conjugate to a permutation-free swap of two identical tracks, or directly because in Kari [1996] $h_-$ maps into $(\mathbb{Q}_{>0}, \cdot)$ so $h_-(I)^2 = 1 \implies h_-(I) = 1$ — indeed `ts.tex:95` explicitly states *"Clearly, involutions and every periodic CA are in the kernel of $h_-$"*), we have
$$h_-(F) = h_-(G_1) h_-(H_1) h_-(G_2) h_-(H_2) = 1 \cdot 1 \cdot 1 \cdot 1 = 1,$$
so $F \in \ker(h_-)$.

*(Cross-check via the definition of the Welch index / Kari's $h_-$ directly: $F$ is a partial shift moving $1$ bit right by $2$ cells [factor $2^2 = 4$] and $2$ bits left by $1$ cell [factor $2^{-2} = \frac{1}{4}$], giving $h_-(F) = 4 \cdot \frac{1}{4} = 1$!)*

**Part 3 ($F$ is not conjugate to $F^{-1}$ by any shift-commuting bijection).**
Suppose for contradiction that there exists a bijection $H : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$ such that $H \circ \sigma = \sigma \circ H$ and $H \circ F \circ H^{-1} = F^{-1}$. (In particular, this includes every time-symmetric witness $H$ with $H^2 = \mathrm{id}$ and $H \in \mathrm{Aut}(A^{\mathbb{Z}})$, and every weak time-symmetry witness $H \in \mathrm{Aut}(A^{\mathbb{Z}})$.)

Since $H$ commutes with $\sigma$, it commutes with $\sigma^2$. Since $F^{-1}$ is a CA, it also commutes with $\sigma^2$. Therefore:
$$H \circ (\sigma^2 \circ F) \circ H^{-1} = \sigma^2 \circ H \circ F \circ H^{-1} = \sigma^2 \circ F^{-1} = F^{-1} \circ \sigma^2 = (\sigma^{-2} \circ F)^{-1}.$$
For any bijection $\Phi : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$, we have $\mathrm{Fix}(\Phi^{-1}) = \mathrm{Fix}(\Phi)$, and conjugation by the bijection $H$ maps $\mathrm{Fix}(\sigma^2 \circ F)$ bijectively onto $\mathrm{Fix}\big((\sigma^{-2} \circ F)^{-1}\big) = \mathrm{Fix}(\sigma^{-2} \circ F)$. Hence
$$\big|\mathrm{Fix}(\sigma^2 \circ F)\big| = \big|\mathrm{Fix}(\sigma^{-2} \circ F)\big|.$$

Now evaluate both maps directly:
- $(\sigma^2 \circ F)(x, y, z)_i = F(x, y, z)_{i + 2} = (x_i,\; y_{i + 3},\; z_{i + 3})$. Thus $(x, y, z) \in \mathrm{Fix}(\sigma^2 \circ F)$ iff $y_{i + 3} = y_i$ and $z_{i + 3} = z_i$ for all $i \in \mathbb{Z}$, while $x \in \{0, 1\}^{\mathbb{Z}}$ is completely unrestricted. Hence $|\mathrm{Fix}(\sigma^2 \circ F)| = 2^{\aleph_0}$ (infinite).
- $(\sigma^{-2} \circ F)(x, y, z)_i = F(x, y, z)_{i - 2} = (x_{i - 4},\; y_{i - 1},\; z_{i - 1})$. Thus $(x, y, z) \in \mathrm{Fix}(\sigma^{-2} \circ F)$ iff $x_{i - 4} = x_i$, $y_{i - 1} = y_i$, and $z_{i - 1} = z_i$ for all $i \in \mathbb{Z}$. Such a configuration is uniquely determined by $(x_0, x_1, x_2, x_3, y_0, z_0) \in \{0, 1\}^6$, so $|\mathrm{Fix}(\sigma^{-2} \circ F)| = 2^6 = 64$ (finite).

This contradicts $|\mathrm{Fix}(\sigma^2 \circ F)| = |\mathrm{Fix}(\sigma^{-2} \circ F)|$.

**Part 4 (Periodic configurations).**
If $H$ commutes with $\sigma$, it preserves $\mathrm{Fix}(\sigma^p)$ for every $p \ge 1$ (since $\sigma^p(c) = c \iff \sigma^p(H(c)) = H(c)$). For $p = 3m$ ($m \ge 1$):
- $(x, y, z) \in \mathrm{Fix}(\sigma^2 \circ F) \cap \mathrm{Fix}(\sigma^{3m})$ iff $x$ has period $3m$ ($2^{3m}$ choices) and $y, z$ have period $\gcd(3, 3m) = 3$ ($2^3$ choices each), giving cardinality $2^{3m + 6} \ge 512$.
- $(x, y, z) \in \mathrm{Fix}(\sigma^{-2} \circ F) \cap \mathrm{Fix}(\sigma^{3m})$ is a subset of $\mathrm{Fix}(\sigma^{-2} \circ F)$, so its cardinality is at most $64$ (in fact $2^{\gcd(4, 3m)} \cdot 2 \cdot 2 \in \{8, 16, 64\}$).

Since $2^{3m + 6} > 64$ for all $m \ge 1$, no shift-commuting bijection conjugates $F$ to $F^{-1}$ even on the finite space $\mathrm{Fix}(\sigma^{3m})$.

**Part 5 (Abstract time-symmetry).**
Define $R : A^{\mathbb{Z}} \to A^{\mathbb{Z}}$ by $R(x, y, z)_i := (x_{-i}, y_{-i}, z_{-i})$. Then $R$ is a continuous involution in the product topology on $A^{\mathbb{Z}}$ (not shift-commuting: $R \circ \sigma = \sigma^{-1} \circ R$), and
$$(R \circ F \circ R)(x, y, z)_i = R\big((x_{-(j - 2)}, y_{-(j + 1)}, z_{-(j + 1)})_{j \in \mathbb{Z}}\big)_i = (x_{i + 2},\; y_{i - 1},\; z_{i - 1}) = F^{-1}(x, y, z)_i.$$
Hence $F$ is abstractly time-symmetric, while by Part 3 it is not weakly time-symmetric (and hence not time-symmetric). $\square$

---

## Verification

Run `.venv/bin/python -B -W error -u targets/gajardo-moreira-1012.1332-time-symmetric-ca/verify.py` (pure Python stdlib, exact integer/tuple arithmetic, zero floats). On finite periodic rings $\mathbb{Z} / p\mathbb{Z}$, it verifies:
1. $G_1^2 = H_1^2 = G_2^2 = H_2^2 = \mathrm{id}$, $P_1 = G_1 H_1$, $P_2 = G_2 H_2$, $H_1 P_1 H_1 = P_1^{-1}$, $H_2 P_2 H_2 = P_2^{-1}$, $F = P_1 P_2$, $R^2 = \mathrm{id}$, $R F R = F^{-1}$, and shift-commutation of $G_1, H_1, G_2, H_2, P_1, P_2, F$ exhaustively on random configurations across all ring sizes $p = 1..15$.
2. Exact cardinality formulas $|\mathrm{Fix}(\sigma^2 F) \cap \mathrm{Fix}(\sigma^p)| = 2^p \cdot 4^{\gcd(3, p)}$ and $|\mathrm{Fix}(\sigma^{-2} F) \cap \mathrm{Fix}(\sigma^p)| = 2^{\gcd(4, p)} \cdot 4$ exhaustively over all $8^p$ configurations for $p = 1..6$ (up to $262{,}144$ configurations), confirming $512 \ne 8$ at $p = 3$ and $4096 \ne 16$ at $p = 6$ (and by formula at $p = 12$: $262{,}144$ vs $64$).
3. Exact proof that the number of fixed points of $\sigma^2 F$ on $A^{\mathbb{Z}}$ is infinite while $|\mathrm{Fix}(\sigma^{-2} F)| = 64$.
