# External Citation Verification (`PROOF.md` Theorems 3A & 3B)

**Scope:** Primary-source verification of the two external theorems cited in `targets/chandrasekaran-2611.07266-cubic-decomp/PROOF.md` (Theorem 3A, L350 and Theorem 3B, L367), audited directly against the cached arXiv LaTeX sources:
- `tools/.arxiv_cache/eprint/1808.04965/dajversion.tex` (Hosseini–Lovett, *A bilinear Bogolyubov-Ruzsa lemma with polylogarithmic bounds*, Discrete Analysis 2019:10, `arXiv:1808.04965`)
- `tools/.arxiv_cache/eprint/2002.11667/quantitative-Uk.tex` (Gowers–Milićević, *An inverse theorem for Freiman multi-homomorphisms*, `arXiv:2002.11667`)

**Overall Verdict:** **PASS** on all mathematical hypotheses and conclusions cited in `PROOF.md` L350 and L367. One minor expositional typo found in `PROOF.md` L368 (`|c(y)|` written instead of $\mathrm{Re}(c(y))$ in the intermediate upper bound, though the argument holds verbatim with $\mathrm{Re}(c(y))$ because $F_{2k}$ is real-valued).

---

## 1. Hosseini–Lovett (`arXiv:1808.04965`) — Theorem 1.3 (cited in Theorem 3A, `PROOF.md` L350)

### Verbatim Quotes from `tools/.arxiv_cache/eprint/1808.04965/dajversion.tex`

**Field convention (L142):**
> `We assume that $\F=\F_p$ is a prime field, where $p$ is a fixed constant, and suppress the exact dependence on $p$ in the bounds.`

**Definitions of $\phi_\hr$, $\phi_\vr$, $\phi_w$, and bilinear variety (L154–165):**
```latex
Let $A \subset \F^n \times \F^n$. Define two operators, capturing subtraction on horizontal and vertical fibers as follows:
\begin{align*}
&\phi_\hr(A) := \{(x_1-x_2, y): (x_1,y),(x_2,y) \in A\},\\
&\phi_\vr(A) := \{(x, y_1-y_2): (x,y_1),(x,y_2) \in A\}.
\end{align*}
Given a word $w \in \{\hr,\vr\}^k$ define $\phi_w = \phi_{w_1} \circ \ldots \circ \phi_{w_k}$ to be their composition.
A \emph{bilinear variety} $B \subset \F^n \times \F^n$ of codimension $r=r_1+r_2+r_3$ is a set defined as follows:
$$
B = \{(x,y) \in V \times W: b_1(x,y)=\ldots=b_{r_3}(x,y)=0\},
$$
where $V, W \subset \F^n$ are subspaces of codimension $r_1,r_2$, respectively,
and $b_1,\ldots,b_{r_3}:\F^n \times \F^n \to \F$ are bilinear forms.
```

**Theorem 1.3 (`\label{theorem:main}`, L182–185 — third theorem in Section 1 after `theorem:sanders` 1.1 and `theorem:gowersbilinear` 1.2):**
```latex
\begin{theorem}[\textbf{Main theorem}]\label{theorem:main}
Let $A \subset \F^n \times \F^n$ be of density $\alpha$ and let $w = \hr\vr\vr\hr\vr\vr\vr\hr\hr$. Then there exists a bilinear variety $B \subset \phi_w(A)$
of codimension $r=O(\log^{80}\alpha^{-1})$.
\end{theorem}
```

**Field-size dependence remark (L219–220):**
> `As a final comment, we remark that if one keeps track of the dependence on the size of the field throughout the proofs, then the bound in \Cref{theorem:main} and \Cref{theorem:main2} is $r = O(\log^{80}\alpha^{-1} \cdot \log^{O(1)} |\F|)$.`

### Adversarial Checklist (1a–1d)

- **(a) Characteristic 2 ($\mathbb{F}_2$) validity:** **CONFIRMED.** L142 sets $\F = \F_p$ for any fixed prime $p$ (and L220 explicitly gives polynomial dependence in $\log |\F|$). Line-by-line inspection of Section 2 (L224–537) shows no $p > 2$ hypothesis and no division by $2$:
  - Step 1 (L234–246) & Step 2 (L248–266) invoke Sanders's Bogolyubov–Ruzsa lemma (Theorem 1.1) on $2A_y - 2A_y$ and $2S - 2S$, valid over every prime field $\F_p$ including $\F_2$.
  - Step 3 (L268–272) writes $y = y_1 - y_2$ with $z = y_2, y_1 = y + z$; over $\F_2$, $V_z \cap V_{y+z}$ is identical.
  - Step 4 (L274–435) uses additive energy $E(\Gamma, \Gamma')$, Lemma 2.3 (`lemma:strongsanders`), and random sampling $f(x) \in U_x$ with $a - b = c - d \neq 0$, none of which require $p > 2$. In L426–430, constant terms of affine maps $L \in \LL$ are killed by restricting $x$ to the orthogonal complement of $Q$ and those constant terms, making every $L \in \LL$ linear; then $\overline{\LL}(y') + \overline{\LL}(y+y') = \overline{\LL}(y') + \overline{\LL}(y)$ holds in every characteristic.
  - Step 5 (L437–462) uses Theorem 1.4 (`theorem:statsanders`, Schoen–Sisask/Sanders) with $y_4 = -y + y_1 + y_2 - y_3$; Step 6 (L466–536) uses Lemma 2.5 (`lemma:mapsubspace`), proved by induction on $\dim(\overline{\LL})$ with no characteristic condition.

- **(b) Exact word $w$, letter operations, and rank multiplier:** **CONFIRMED.**
  - Word: $w = \hr\vr\vr\hr\vr\vr\vr\hr\hr$ (`hvvhvvvhh`), length **$9$** (explicitly confirmed as "word $w = \hr\vr\vr\hr\vr\vr\vr\hr\hr$ of length 9" at L542, and L227 writes $\phi_{\hr} \circ \phi_{\vr\vr} \circ \phi_{\hr} \circ \phi_{\vr} \circ \phi_{\vr\vr} \circ \phi_{\hr\hr}$).
  - Each letter $\phi_\hr$ (resp. $\phi_\vr$) performs a **2-fold difference** $(x_1 - x_2, y)$ (resp. $(x, y_1 - y_2)$). By bilinearity of $(x,y) \mapsto T(z_{j+1}, x, y, \cdot)|_{W_j}$ and subadditivity of matrix rank, each letter $\phi_\hr$ or $\phi_\vr$ multiplies the strict upper bound on matrix rank by at most **$2$** (NOT $4$).
  - Across $9$ letters, every $(x,y) \in \phi_w(S_{j+1})$ satisfies $\mathrm{rank}(T(z_{j+1}, x, y, \cdot)|_{W_j}) < 2^9 R = 512 R$, matching `PROOF.md` L350 exactly.

- **(c) Strict homogeneity of the bilinear variety:** **CONFIRMED.**
  - By definition (L160–165), $B = \{(x,y) \in V \times W : b_1(x,y) = \dots = b_{r_3}(x,y) = 0\}$ where $V, W \subset \F^n$ are **linear subspaces** (in the proof: $W \subset 2T - 2T$ is a linear subspace from Sanders's theorem, L442/596; $V$ is an intersection of orthogonal complements to constant vectors and a linear subspace from Lemma 2.5, L428–430, L519) and $b_1, \dots, b_{r_3}$ are **purely bilinear forms** (explicitly made homogeneous/linear in $y$ at L426–430 by absorbing constant shifts into $r_1$, so $b_q(x,y) = \langle L_q(y), x \rangle$ has no affine shifts and zero constant RHS).
  - Minor notation comparison: Hosseini–Lovett uses $r = r_1 + r_2 + r_3$ for total codimension and $r_3 = |\LL|$ for the number of bilinear forms; `PROOF.md` L350 writes $r_{j+1}$ for $r_3$ and bounds $\mathrm{codim}(V_{j+1}) + \mathrm{codim}(V'_{j+1}) + r_{j+1} \le C_1 (k')^{80}$, which is completely consistent. (Also note: for large $\alpha$, e.g. $\alpha \ge 1/2$, $S_{j+1}$ can be thinned to density $\le 1/2$ or $C_1$ absorbs $(k')^{80} \ge 1$, so $\le C_1 (k')^{80}$ holds for all $\alpha > 2^{-(3k'+1)}$.)

- **(d) Exact exponent on $\log(1/\alpha)$:** **CONFIRMED.**
  - Theorem 1.3 (L184) gives $r = O(\log^{80} \alpha^{-1})$ (L530–536: $d = O(\log^4 \alpha^{-1})$, $r_1 = O(d^7) = O(\log^{28}\alpha^{-1})$, $r_2 = O(d^{20}) = O(\log^{80}\alpha^{-1})$, $r_3 = O(d) = O(\log^4 \alpha^{-1})$). Thus exponent **$80$** in `PROOF.md` L341, L350, L355 is exact. (Remark at L344 notes Konyagin's $3+o(1)$ bootstrapping could improve $80$ to $64+o(1)$, not used in Theorem 1.3 itself.)

---

## 2. Gowers–Milićević (`arXiv:2002.11667`) — Theorem 11 (`convApproxMain`) & Theorem 102 (`AlmostLinftyApproxThm`) (cited in Theorem 3B, `PROOF.md` L367)

*(Statement numbering verified by counting all environments sharing the `theorem` counter outside LaTeX `%` comments and `comment` blocks: `convApproxMain` is #11 at L331; `AlmostLinftyApproxThm` is #102 at L4289.)*

### Verbatim Quotes from `tools/.arxiv_cache/eprint/2002.11667/quantitative-Uk.tex`

**Directional convolution operator $\mathbf{C}_d$ (`\bigconv{d}`, L320–324 and L447–448):**
```latex
To state it, given a function $f \colon G_1 \tdt G_k\to\mathbb C$, we define its \emph{convolution in direction $d$} as  
\begin{align*}
\bigconv{d} f(x_1, \dots,x_{d-1}&,y_d,x_{d+1},\dots, x_k) \\
&= \exx_{z_d \in G_d} f(x_1, \dots, x_{d-1}, y_d + z_d, x_{d+1}, \dots, x_k) \overline{f(x_1, \dots, x_{d-1}, z_d, x_{d+1}, \dots, x_k)}.\\
\end{align*}
```
(Note `G_{[k]}` denotes $G_1 \times \dots \times G_k$ and `x_{[k]}` denotes $(x_1, \dots, x_k)$, L328, L441.)

**Multiaffine map (Definition 4, L267):**
```latex
Let $G, G_1, \dots, G_k$ and $H$ be finite-dimensional vector spaces over $\mathbb{F}_p$, and let $A$ be a subset of $G_1 \tdt G_k$. A function $\phi : G \to H$ is \emph{affine} if $\phi(a + b - c) = \phi(a) + \phi(b) - \phi(c)$ holds for all $a,b,c \in G$. A function $\phi\colon A \to H$ is \textit{multiaffine} if for every $d\in\{1,2,\dots,k\}$ and every $(a_1,\dots,a_{d-1},a_{d+1},\dots,a_k)\in G_1\tdt G_{d-1}\times G_{d+1}\tdt G_k$, the map from $\{x_d \in G_d \colon (a_1,\dots,a_{d-1},x_d, a_{d+1}, \dots, a_k) \in A\}$ to $H$, defined by the formula $x_d\mapsto\phi(a_1,\dots,a_{d-1},x_d,a_{d+1},\dots,a_k)$, is a restriction of an affine map from $G_d$ to $H$.
```

**Big-O dependence convention (L452):**
> `Throughout the paper, unless explicitly stated otherwise the implicit constants in the big-O notation depend on $p$ and $k$ only.`

**Theorem 11 (`\label{convApproxMain}`, L331–339):**
```latex
\begin{theorem}[Approximating multiconvolutions in $L^\infty$ norm; multilinear Bogolyubov argument]\label{convApproxMain}Let $f \colon G_{[k]} \to \mathbb{D}$ be a function, let $d_1, \dots, d_r \in [k]$ be directions such that every direction $d\in[k]$ is included at least once, and let $\varepsilon > 0$. Then there exist
\begin{itemize}
\item a positive integer $l = \exp^{(O_k(1))}\Big(O_{k,p}(2^{O_{k,p}(r)}\varepsilon^{-O_{k,p}(1)})\Big)$, 
\item a multiaffine map $\phi \colon G_{[k]} \to \mathbb{F}^l_p$,
\item a subset $M \subset \mathbb{F}_p^l$, such that $|\phi^{-1}(M)| \geq (1-\varepsilon) |G_{[k]}|$,
\item a function $c \colon M \to \mathbb{D}$
\end{itemize}
such that for every $x_{[k]}\in\phi^{-1}(M)$ we have that
\[\Big|\bigconv{d_r} \dots \bigconv{d_1}\bigconv{k} \dots \bigconv{1} f(x_{[k]}) - c\Big(\phi(x_{[k]})\Big)\Big|\leq \varepsilon.\]\end{theorem}
```

**Theorem 102 (`\label{AlmostLinftyApproxThm}`, L4289–4299):**
```latex
\begin{theorem}\label{AlmostLinftyApproxThm}Let $f \colon G_{[k]} \to \mathbb{D}$, let $d_1, \dots, d_r \in [k]$ directions such that $\{d_1, \dots, d_r\} = [k]$, and let $\varepsilon > 0$. Then there exist
\begin{itemize}
\item a positive integer $l = \exp^{(O(1))}\big(2^{O(r)}\varepsilon^{-O(1)}\big)$,
\item a multiaffine map $\phi \colon G_{[k]} \to \mathbb{F}^l_p$,
\item a set of values $M \subset \mathbb{F}_p^l$, such that $|\phi^{-1}(M)| \geq (1-\varepsilon) |G_{[k]}|$,
\item a map $c \colon M \to \mathbb{D}$
\end{itemize}
such that
\[\Big|\bigconv{d_r} \dots \bigconv{d_1}\bigconv{k} \dots \bigconv{1} f(x_{[k]}) - c(\phi(x_{[k]}))\Big|\leq \varepsilon\]
for every $x_{[k]}\in\phi^{-1}(M)$.
\end{theorem}
```

### Adversarial Checklist (2a–2d)

- **(a) Characteristic 2 ($p = 2$) validity:** **CONFIRMED.**
  - There is NO characteristic restriction in Theorem 11 (`convApproxMain`) or Theorem 102 (`AlmostLinftyApproxThm`), nor in any of their ingredients (`MixedConvApprox` Theorem 51 at L1146, `LinftyConvApprox` Lemma at L615, `simFibresThm` Corollary 43 at L977, `linftyforMLmaps` Lemma 103 at L4303, or `multiaffineInvThm` Theorem 5 at L274).
  - High-characteristic assumptions (`p \ge k` / `p > d`) in `quantitative-Uk.tex` are strictly confined to `approxPolyMain` / `ApproxPolyThmGen` (polynomial inverse theorem) and `inverseUniformityMain` / `UkInverseTheorem` (Gowers norm inverse theorem, where polarization divides by $(k-1)!$ at L4279).
  - Indeed, the Abstract (L243) explicitly states `(without additional characteristic assumptions)` for the principal-direction subspace structure theorem (Theorem 12 `alldirsubspacestheorem`, L347), whose proof at L4368–4372 directly applies Theorem 102 (`AlmostLinftyApproxThm`).

- **(b) Exact sequence of convolutions:** **CONFIRMED.**
  - Both Theorem 11 and Theorem 102 take $f : G_{[k]} \to \mathbb{D}$, directions $d_1, \dots, d_r \in [k]$ with $\{d_1, \dots, d_r\} = [k]$, and approximate $\mathbf{C}_{d_r} \cdots \mathbf{C}_{d_1} \mathbf{C}_k \cdots \mathbf{C}_1 f$.
  - Choosing $r = k$ and $(d_1, \dots, d_k) = (1, \dots, k)$ satisfies $\{d_1, \dots, d_k\} = [k]$ and yields **exactly $2k$ convolutions**: $F_{2k} = \mathbf{C}_k \cdots \mathbf{C}_1 \mathbf{C}_k \cdots \mathbf{C}_1 \mathbf{1}_S$.
  - Note that Gowers–Milićević's own proof of Theorem 12 (`alldirsubspacestheorem`) at L4369–4370 uses this exact $2k$-convolution sequence: `where we applied 2k convolutions in total. Apply Theorem~\ref{AlmostLinftyApproxThm} with \varepsilon = \delta^{2^{2k}}/2.`
  - Each $\mathbf{C}_j$ is the 2-fold directional difference-convolution (L322–323, L448), matching `PROOF.md` L365 (for real-valued $g : W^k \to [0,1]$, $\overline{g} = g$). Every $x \in \mathrm{supp}(\mathbf{C}_j g)$ is a coordinate-$j$ difference of two elements of $\mathrm{supp}(g)$, multiplying the rank bound by $2$, so $2k$ convolutions give $\mathrm{rank}(F(x)) < 2^{2k} R = 4^k R$ on $\mathrm{supp}(F_{2k})$.

- **(c) Fiber-uniformity vs. exceptions inside fibers (CRITICAL):** **CONFIRMED — holds for EVERY $x \in \phi^{-1}(M)$ (entire fibers of $\phi$, zero bad points inside $\phi^{-1}(y)$ for $y \in M$).**
  - In both Theorem 11 (L335–339) and Theorem 102 (L4293–4298), $M \subset \mathbb{F}_p^l$ is a subset of the *codomain* $\mathbb{F}_p^l$ with $|\phi^{-1}(M)| \ge (1-\varepsilon)|G_{[k]}|$, and the bound $|F_{2k}(x_{[k]}) - c(\phi(x_{[k]}))| \le \varepsilon$ holds **for every** $x_{[k]} \in \phi^{-1}(M)$. Thus for any $y \in M$ with $\phi^{-1}(y) \neq \emptyset$, **every** point in the entire fiber $\phi^{-1}(y)$ satisfies $|F_{2k}(x) - c(y)| \le \varepsilon$.
  - Also checked the proof of Theorem 102 (L4355–4364) for internal soundness: Lemma 103 (`linftyforMLmaps`, L4303–4307) produces $\beta : G_{[k]} \to \mathbb{F}_p^s$, $\alpha : G_{[k]} \to \mathbb{F}_p^l$, $B \subset \mathbb{F}_p^s$ with $|\beta^{-1}(B)| \ge (1-\varepsilon)|G_{[k]}|$ and $|\mathbf{C}_{d_r}\dots\mathbf{C}_{d_1} g(x) - c(\alpha(x))| \le \varepsilon/2$ for all $x \in \beta^{-1}(B)$. Combining $(\alpha, \beta)$ into $\phi := (\alpha, \beta) : G_{[k]} \to \mathbb{F}_p^{l+s}$ and setting $M := \mathbb{F}_p^l \times B$ gives $\phi^{-1}(M) = \beta^{-1}(B)$ as an exact union of complete fibers of $\phi$ on which $c(\alpha(x))$ depends only on $\phi(x)$. And Gowers–Milićević themselves use this exact property at L4370–4372 (`contains a non-empty variety V`).

- **(d) Codimension bound:** **CONFIRMED.**
  - Theorem 11 (L333) gives $l = \exp^{(O_k(1))}\big(O_{k,p}(2^{O_{k,p}(r)} \varepsilon^{-O_{k,p}(1)})\big)$; Theorem 102 (L4291) writes $l = \exp^{(O(1))}(2^{O(r)} \varepsilon^{-O(1)})$ with $k, p$ suppressed in $O(\cdot)$ per L452.
  - At $p = 2$, $r = k$, and $\varepsilon = \frac{1}{4}\alpha^{2^{2k}}$ with $\alpha > 2^{-((d-1)k' + 1)}$ ($d = k+2$), we have $\varepsilon^{-1} = 4\alpha^{-2^{2k}} < 2^{O_k(k')}$ and $2^{O_k(k)} = O_k(1)$, yielding $l \le \exp^{(O_k(1))}(O_k(\varepsilon^{-O_k(1)})) = \exp^{(O_d(1))}(2^{O_d(k')}) =: L_d(k')$, matching `PROOF.md` L359 & L367.

---

## 3. Minor Expositional Nit Noted in `PROOF.md` (No Mathematical Impact)

- **`PROOF.md` L368:** Writes $\alpha^{2^{2k}} \le \mathbb{E}[F_{2k}] \le \varepsilon + \max_{y \in M}(|c(y)| + \varepsilon)$, and immediately concludes $\mathrm{Re}(c(y)) \ge \alpha^{2^{2k}} - 2\varepsilon = 2\varepsilon$. Strictly speaking, $|c(y)|$ should be $\mathrm{Re}(c(y))$ in the intermediate bound (which is valid because $F_{2k}(x) \in \mathbb{R}$, so $F_{2k}(x) = \mathrm{Re}(F_{2k}(x)) \le \mathrm{Re}(c(y)) + |F_{2k}(x) - c(y)| \le \mathrm{Re}(c(y)) + \varepsilon$ on $\phi^{-1}(y)$).
