# Counterexample to Conjecture `\ref{conj:generalizedconjecture}` (Borges–Bonet 2014)

## Statement Refuted

From N. Borges and B. Bonet, *"Universal First-Order Logic is Superfluous for NL, P, NP and coNP"*, `arXiv:1401.8046v2` / *LMCS* **10**(1:15) (Mar. 3, 2014; printed header `pp. 1–16`, actual PDF 18 pages, **Conjecture 6.1** verbatim on p. 16), Section 6 (`LMCS-2012-764-revised-submission-ver2.tex`, `L1389–1397`):

> Let $\mathcal{L}$ and $\mathcal{L}'$ be two logics capturing classes $\mathbf{C}$ and $\mathbf{C}'$ respectively and such that $\mathcal{L}' \subseteq \mathcal{L}$, and let $\Phi \in \mathcal{L}$ and $\Phi' \in \mathcal{L}'$ be two sentences. Then,
> $$\mathrm{Mod}(\Phi \land \Phi') \text{ is } \mathbf{C}\text{-complete} \implies \text{either } \mathrm{Mod}(\Phi) \text{ or } \mathrm{Mod}(\Phi') \text{ is } \mathbf{C}\text{-complete}.$$

Here, following `1401.8046v2` (`L289–293`, `L354–366`, `L505–542`):
- Every finite structure $\mathcal{A}$ over a relational vocabulary $\sigma$ has universe $|\mathcal{A}| = [n] = \{0, 1, \dots, n - 1\}$ with $n \ge 2$, equipped with standard numeric symbols $\{=, \le, \mathrm{BIT}, \mathrm{suc}, 0, \max\}$ where $(i, j) \in \mathrm{BIT}^{\mathcal{A}}$ iff bit $j$ (with $j = 0$ the least significant bit) of the binary expansion of $i$ is $1$, and $\max^{\mathcal{A}} = n - 1$.
- $\mathbf{C}$-completeness means completeness via first-order projections (fops) $\rho : \mathrm{Struc}(\tau) \to \mathrm{Struc}(\sigma)$ of arity $k \ge 1$ with $|\rho(\mathcal{A})| = |\mathcal{A}|^k$ (no universe-restricting formula $\varphi_0$).

---

## 1. Explicit Counterexample

Choose $\mathcal{L} = \mathcal{L}' = \mathrm{SO}\exists$ and $\mathbf{C} = \mathbf{C}' = \mathrm{NP}$ (by Fagin's theorem, $\mathrm{SO}\exists = \mathrm{NP}$, cited at `1401.8046v2` L459). *(See Section 4 for strict inclusions $\mathcal{L}' \subsetneq \mathcal{L}$, other classes $\mathrm{NL}, \mathrm{P}, \mathrm{coNP}$, and $\mathrm{BIT}$-free formulations.)*

Let $\sigma = \langle E^2 \rangle$ be the vocabulary of directed graphs. Recall the problem $\mathrm{0m-HP} \subseteq \mathrm{Struc}(\langle E^2 \rangle)$ (whether a directed graph has a Hamiltonian path from $0$ to $\max = n - 1$), which is proved $\mathrm{NP}$-complete via fops in `1401.8046v2` (L1285–1294; note that while Appendix A `L1516` informally writes *"finite simple graph"*, `L766–793` and `L1286–1290` define `0m-HP` in $\mathrm{SO}\exists$ over arbitrary $\mathrm{Struc}(\langle E^2 \rangle)$, and even under the undirected simple-graph reading, Borges–Bonet's own Corollary `\ref{co:superfluity}` and Theorem `\ref{th:dirvsundir}` at `L1348–1360`—since symmetry and irreflexivity are in $\mathrm{FO}\forall$—immediately imply that directed $\mathrm{Mod}(\Phi_{\mathrm{0m-HP}})$ is $\mathrm{NP}$-complete via fops) and defined by the $\mathrm{SO}\exists(\sigma)$ sentence
$$\Phi_{\mathrm{0m-HP}} := \exists L^2\,\psi_{\mathrm{0m-HP}}(L, E),$$
where the first-order formula $\psi_{\mathrm{0m-HP}}(L, E)$ asserts that $L$ is a strict linear order on $[n]$ with least element $0$, greatest element $\max$, and satisfying $E(x, y)$ for every pair $(x, y)$ with $y$ the immediate $L$-successor of $x$:
$$\begin{aligned}
\psi_{\mathrm{0m-HP}}(L, E) := &\;\forall x\,\neg L(x, x) \;\land\; \forall x y z\,\big((L(x, y) \land L(y, z)) \to L(x, z)\big) \\
&\land\; \forall x y\,\big(x \neq y \to (L(x, y) \lor L(y, x))\big) \\
&\land\; \forall x\,\big(x \neq 0 \to L(0, x)\big) \;\land\; \forall x\,\big(x \neq \max \to L(x, \max)\big) \\
&\land\; \forall x y\,\Big(\big(L(x, y) \land \neg \exists z\,(L(x, z) \land L(z, y))\big) \to E(x, y)\Big).
\end{aligned}$$

Next, define the abbreviation (using only $\le, =, \mathrm{BIT}$, with $x < y$ abbreviating $x \le y \land x \neq y$):
$$\mathrm{isMSB}(a, b) := \mathrm{BIT}(a, b) \;\land\; \forall z\,\big(b < z \to \neg \mathrm{BIT}(a, z)\big).$$
For any integer $a \in [n]$ with $a \ge 1$, the unique element $b \in [n]$ satisfying $\mathrm{isMSB}(a, b)$ is $b = \lfloor \log_2 a \rfloor$ (since $0 \le \lfloor \log_2 a \rfloor < a \le n - 1$).

Define the closed numeric $\mathrm{FO}$ sentence:
$$\theta_0 := \big(\neg \exists x_0 x_1 x_2 x_3 x_4\,(x_0 < x_1 < x_2 < x_3 < x_4)\big) \;\lor\; \exists y\,\exists t\,\exists u\,\big(\mathrm{isMSB}(\max, y) \land \mathrm{isMSB}(y, t) \land \mathrm{isMSB}(t, u) \land \neg \mathrm{BIT}(u, 0)\big).$$

Let $N_0 := \{n \ge 2 : \theta_0 \text{ holds on } [n]\}$ and $N_1 := \{n \ge 2 : \neg\theta_0 \text{ holds on } [n]\}$. For every $n \ge 5$, we have $\max = n - 1 \ge 4$, so:
- $y(n) := \lfloor \log_2(n - 1) \rfloor \in \{2, \dots, n - 1\}$,
- $t(n) := \lfloor \log_2 y(n) \rfloor \in \{1, \dots, y(n)\}$,
- $u(n) := \lfloor \log_2 t(n) \rfloor \in \{0, \dots, t(n)\}$,

are uniquely defined in $[n]$, the first disjunct of $\theta_0$ is false (witnessed by $0 < 1 < 2 < 3 < 4$), and $\theta_0$ holds on $[n]$ if and only if $u(n)$ is even (since $\mathrm{BIT}(u, 0)$ holds iff $u$ is odd). For $n \in \{2, 3, 4\}$, the first disjunct holds, so $\{2, 3, 4\} \subseteq N_0$.

For each integer $s \ge 0$, define the block
$$I_s := \big[2^{2^{2^s}} + 1,\; 2^{2^{2^{s+1}}}\big] \cap \mathbb{N}.$$
Claim: For all $n \ge 5$ and all integers $s \ge 0$, $u(n) = s \iff n \in I_s$.
*Proof:*
$$\begin{aligned}
u(n) = s &\iff 2^s \le t(n) \le 2^{s+1} - 1 \\
&\iff 2^{2^s} \le y(n) \le 2^{2^{s+1}} - 1 \\
&\iff 2^{2^{2^s}} \le n - 1 \le 2^{2^{2^{s+1}}} - 1 \\
&\iff 2^{2^{2^s}} + 1 \le n \le 2^{2^{2^{s+1}}}. \qquad \square
\end{aligned}$$
Hence $I_s \subseteq N_0$ for every even $s \ge 0$, and $I_s \subseteq N_1$ for every odd $s \ge 1$.

Now define the two prenex $\mathrm{SO}\exists(\sigma)$ sentences:
$$\Phi := \exists L^2\,\big(\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E)\big), \qquad \Phi' := \exists L^2\,\big(\neg\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E)\big).$$
Both sentences belong to $\mathrm{SO}\exists(\sigma) = \mathcal{L} = \mathcal{L}'$.

---

## 2. Proof that $\mathrm{Mod}(\Phi \land \Phi')$ is $\mathrm{NP}$-Complete

Let $\mathcal{A} \in \mathrm{Struc}(\sigma)$ be any finite directed graph with $|\mathcal{A}| = [n]$ ($n \ge 2$). Note that $\theta_0$ contains no occurrences of $L$ or $E$.
- If $n \in N_0$ ($\mathcal{A} \models \theta_0$): choosing $L = \emptyset$ makes $\neg\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E)$ vacuously true, so $\mathcal{A} \models \Phi'$; meanwhile $\mathcal{A} \models \Phi \iff \mathcal{A} \models \exists L^2\,\psi_{\mathrm{0m-HP}}(L, E) \iff \mathcal{A} \models \Phi_{\mathrm{0m-HP}}$.
- If $n \in N_1$ ($\mathcal{A} \models \neg\theta_0$): symmetrically, $\mathcal{A} \models \Phi$ holds vacuously (taking $L = \emptyset$), and $\mathcal{A} \models \Phi' \iff \mathcal{A} \models \Phi_{\mathrm{0m-HP}}$.

Therefore $\mathrm{Mod}(\Phi \land \Phi') = \mathrm{Mod}(\Phi_{\mathrm{0m-HP}}) = \mathrm{0m-HP}$, which is $\mathrm{NP}$-complete via fops (`1401.8046v2`, L1285–1294).

---

## 3. Proof that Neither $\mathrm{Mod}(\Phi)$ Nor $\mathrm{Mod}(\Phi')$ is $\mathrm{NP}$-Complete

Let $\tau := \langle P^1 \rangle$ and consider the trivial decision problem $S := \{\mathcal{A} \in \mathrm{Struc}(\tau) : P^{\mathcal{A}} \neq \emptyset\} \in \mathrm{FO} \subseteq \mathrm{NP}$.

1. **$\mathrm{Mod}(\Phi)$ is not $\mathrm{NP}$-complete via fops (nor via any fixed-blowup $\mathrm{FO}$-reduction):**
   Suppose for contradiction that $\rho : \mathrm{Struc}(\tau) \to \mathrm{Struc}(\sigma)$ is an fop of arity $k \ge 1$ reducing $S$ to $\mathrm{Mod}(\Phi)$. Choose an **odd** integer $s \ge 1$ such that $2^{2^s} \ge 2k$, and set
   $$n := 2^{2^{2^s + 1}}.$$
   Notice $n \ge 2^{2^3} = 256 \ge 5$, and consider the empty structure $\mathcal{A}_0 := ([n], \emptyset) \in \mathrm{Struc}(\tau)$. Clearly $\mathcal{A}_0 \notin S$. The output structure $\rho(\mathcal{A}_0)$ has universe size $m := n^k = 2^{k \cdot 2^{2^s + 1}} = 2^{2k \cdot 2^{2^s}}$. Since $2 \le 2k \le 2^{2^s}$, we have
   $$2^{2^{2^s}} + 1 < 2^{2 \cdot 2^{2^s}} \le 2^{2k \cdot 2^{2^s}} \le 2^{2^{2^s} \cdot 2^{2^s}} = 2^{2^{2^{s+1}}},$$
   so $m = n^k \in I_s$. Because $s$ is odd, $I_s \subseteq N_1$, so $\rho(\mathcal{A}_0) \models \neg\theta_0$, and therefore $\rho(\mathcal{A}_0) \models \Phi$ (taking $L = \emptyset$). Thus $\mathcal{A}_0 \notin S$ while $\rho(\mathcal{A}_0) \in \mathrm{Mod}(\Phi)$, a contradiction.

2. **$\mathrm{Mod}(\Phi')$ is not $\mathrm{NP}$-complete via fops (nor via any fixed-blowup $\mathrm{FO}$-reduction):**
   Symmetrically, suppose $\rho : \mathrm{Struc}(\tau) \to \mathrm{Struc}(\sigma)$ is an fop of arity $k \ge 1$ reducing $S$ to $\mathrm{Mod}(\Phi')$. Choose an **even** integer $s \ge 2$ such that $2^{2^s} \ge 2k$, and set $n := 2^{2^{2^s + 1}}$. By the exact same inequalities, $m = n^k \in I_s \subseteq N_0$ (since $s$ is even), so $\rho(\mathcal{A}_0) \models \theta_0$, hence $\rho(\mathcal{A}_0) \models \Phi'$ for $\mathcal{A}_0 = ([n], \emptyset) \notin S$, a contradiction.

*(Note: This argument uses only that $|\rho(\mathcal{A}_0)| = n^k$ lies in $I_s$, so it rules out **all** fixed-polynomial-blowup reductions — including fops, $\mathrm{FO}$-reductions, $\mathrm{AC}^0$-reductions, and even arbitrary polynomial-time reductions with output size $n^k$.)*

---

## 4. Robustness Remarks

1. **Even if *numeric* universe-restricting formulas $\varphi_0$ are allowed in fops** (if a formula $\varphi_0$ is restricted to be purely numeric, so that $|\rho(\mathcal{A})| = m_0(n) \le n^k$ depends only on $n$ with $m_0 \ge 2$ by the paper's $n > 1$ convention; note `1401.8046v2` L519–524 mentions $\varphi_0$ generally without restricting it to be numeric, and non-numeric projective $\varphi_0$ can make $|\rho(\mathcal{A})|$ depend on $P^{\mathcal{A}}$ and bypass this argument): replace $\tau$ by $\tau_3 := \langle P^3 \rangle$ and $S$ by $S_3 := \{\mathcal{A} \in \mathrm{Struc}(\tau_3) : P^{\mathcal{A}} \neq \emptyset\} \in \mathrm{FO} \subseteq \mathrm{NP}$. For the same odd $s$ and $n = 2^{2^{2^s+1}}$, since $\mathcal{A}_0 = ([n], \emptyset) \notin S_3$ requires $\rho(\mathcal{A}_0) \not\models \Phi$, we must have $m_0 \in N_0$ and $m_0 \le n^k \le 2^{2^{2^{s+1}}}$. Since $I_s \subseteq N_1$, this forces $m_0 \le 2^{2^{2^s}}$. By the definition of an fop (`L529–537`), for each fixed pair $(u, v) \in [m_0]^2$, the truth value of $E(u, v)$ in $\rho(\mathcal{A})$ is governed by mutually exclusive numeric guards $\alpha_j$, so it depends on at most one ground atom $P(\bar{a})$ of $\mathcal{A}$. Across all $m_0^2$ pairs, at most
   $$m_0^2 \le 2^{2 \cdot 2^{2^s}} < 2^{6 \cdot 2^{2^s}} = n^3$$
   triples in $[n]^3$ are ever queried on size-$n$ inputs. Picking any unqueried triple $\bar{a}^* \in [n]^3$ and setting $\mathcal{A}_1 := ([n], \{\bar{a}^*\}) \in S_3$ gives $\rho(\mathcal{A}_1) = \rho(\mathcal{A}_0) \not\models \Phi$, a contradiction. (The exact symmetric argument refutes $\mathrm{Mod}(\Phi')$ for even $s$.)

2. **Strict inclusion $\mathcal{L}' \subsetneq \mathcal{L}$:** Because the conjecture concludes *"either $\mathrm{Mod}(\Phi)$ or $\mathrm{Mod}(\Phi')$ is $\mathbf{C}$-complete"*, $\mathbf{C}' = \mathbf{C}$ is explicitly permitted. Even if one insists on strict syntactic inclusion $\mathcal{L}' \subsetneq \mathcal{L}$, take $\mathcal{L}' = \mathrm{SO}\exists$ and $\mathcal{L} = \mathrm{SO}\exists(\mathrm{LFP})$ (existential second-order quantifiers followed by an $\mathrm{FO}(\mathrm{LFP})$ matrix; both capture $\mathrm{NP}$, and $\mathcal{L}' \subsetneq \mathcal{L}$), or $\mathcal{L}' = \mathrm{FO}(\mathrm{LFP}) \subsetneq \mathrm{FO}(\mathrm{IFP}) = \mathcal{L}$ (both capturing $\mathrm{P}$ over ordered structures, using $\mathrm{AltReach}$ from `1401.8046v2` L1282 in place of $\mathrm{0m-HP}$).

3. **Other classes and $\mathrm{BIT}$-free vocabularies:** Replacing $\Phi_{\mathrm{0m-HP}}$ with $\Phi_{\mathrm{Reach}}$ ($\mathrm{NL}$-complete, `L1281`), $\Phi_{\mathrm{AltReach}}$ ($\mathrm{P}$-complete, `L1282`), or $\neg\Phi_{\mathrm{0m-HP}}$ ($\mathrm{coNP}$-complete, with $\Phi := \forall L^2\,(\theta_0 \to \neg\psi_{\mathrm{0m-HP}}(L, E))$ in $\mathrm{SO}\forall$) yields the identical unconditional disproof for $\mathrm{NL}$ ($\mathrm{FO}(\mathrm{TC})$), $\mathrm{P}$ ($\mathrm{FO}(\mathrm{LFP})$), and $\mathrm{coNP}$ ($\mathrm{SO}\forall$). Moreover, even over pure $\{=, \le\}$ without $\mathrm{BIT}$ (note $\theta_0$ itself is **not** $\mathrm{FO}(\{=, \le\})$-definable by EF games, so we quantify the arithmetic predicates inside $\mathrm{SO}\exists$), the constants and successor $0, \max, \mathrm{suc}$ are $\mathrm{FO}(\{=, \le\})$-definable by
   $$x = 0 \equiv \forall z\,(x \le z), \quad x = \max \equiv \forall z\,(z \le x), \quad \mathrm{suc}(x, y) \equiv x < y \land \neg\exists z\,(x < z \land z < y),$$
   and $\mathrm{PLUS}^3, \mathrm{TIMES}^3, \mathrm{POW2}^2, \mathrm{BIT}^2$ are uniquely axiomatized on $[n]$ ($n \ge 2$) by the conjunction $\chi(\mathrm{PLUS}, \mathrm{TIMES}, \mathrm{POW2}, \mathrm{BIT})$ of the following four $\mathrm{FO}(\{=, \le\})$ biconditional sentences:
   $$\begin{aligned}
   \chi_{\mathrm{PLUS}} &:= \forall a b c\,\Big(\mathrm{PLUS}(a, b, c) \leftrightarrow \big((b = 0 \land c = a) \lor \exists b' d\,(\mathrm{suc}(b', b) \land \mathrm{suc}(d, c) \land \mathrm{PLUS}(a, b', d))\big)\Big), \\
   \chi_{\mathrm{TIMES}} &:= \forall a b c\,\Big(\mathrm{TIMES}(a, b, c) \leftrightarrow \big((b = 0 \land c = 0) \lor \exists b' d\,(\mathrm{suc}(b', b) \land \mathrm{TIMES}(a, b', d) \land \mathrm{PLUS}(d, a, c))\big)\Big), \\
   \chi_{\mathrm{POW2}} &:= \forall j p\,\Big(\mathrm{POW2}(j, p) \leftrightarrow \big((j = 0 \land \mathrm{suc}(0, p)) \lor \exists j' z\,(\mathrm{suc}(j', j) \land \mathrm{POW2}(j', z) \land \mathrm{PLUS}(z, z, p))\big)\Big), \\
   \chi_{\mathrm{BIT}} &:= \forall i j\,\Big(\mathrm{BIT}(i, j) \leftrightarrow \exists p q t r h q'\,\big(\mathrm{POW2}(j, p) \land r < p \land \mathrm{TIMES}(q, p, t) \land \mathrm{PLUS}(t, r, i) \land \mathrm{PLUS}(h, h, q') \land \mathrm{suc}(q', q)\big)\Big).
   \end{aligned}$$
   *(Uniqueness follows immediately by induction on $b$ for $\chi_{\mathrm{PLUS}}$, on $b$ for $\chi_{\mathrm{TIMES}}$, on $j$ for $\chi_{\mathrm{POW2}}$, and directly for $\chi_{\mathrm{BIT}}$ since $\lfloor i/2^j\rfloor$ is odd iff $i = qp + r$ with $p = 2^j < n$, $0 \le r < p$, and $q = 2h + 1$, while if $2^j \ge n$ then bit $j$ of every $i \in [n]$ is $0$. Verified by exact Z3 `unsat` uniqueness check for $n = 2..8$ and satisfaction check for $n = 2..12$ in `verify.py`.)* Setting $\Phi_{\mathrm{noBIT}} := \exists \mathrm{PLUS}^3 \mathrm{TIMES}^3 \mathrm{POW2}^2 \mathrm{BIT}^2 L^2\,(\chi \land (\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E)))$ and $\Phi'_{\mathrm{noBIT}} := \exists \mathrm{PLUS}^3 \mathrm{TIMES}^3 \mathrm{POW2}^2 \mathrm{BIT}^2 L^2\,(\chi \land (\neg\theta_0 \to \psi_{\mathrm{0m-HP}}(L, E)))$ gives a $\mathrm{BIT}$-free $\mathrm{SO}\exists$ counterexample over pure $\{=, \le\}$.
