# Proof of Hemaspaandra–Hemaspaandra–Rothe's Full-Profile Online Manipulation Conjecture (`arXiv:1202.6655v4`)

## Theorem

Fix any integer $k \ge 1$. There exists a deterministic polynomial-time-winner election system $\mathcal{E}_k$ (whose winner set on every nonempty candidate set is always a singleton) such that:

1. $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k]$ is $\mathrm{FP}^{\Sigma_{2k}^p[\mathcal{O}(\log n)]}$-complete under polynomial-time metric reductions (`[Kre88]`), and
2. $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k]$ is $\mathrm{FP}^{\Sigma_{2k}^p}_{\mathrm{tt}}$-complete under polynomial-time metric reductions (`[Kre88]`).

*(Remark: Defining $\mathcal{E}_k^{\mathrm{wt}}$ to ignore voter weights and run $\mathcal{E}_k$ yields the identical completeness results for $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}_k^{\mathrm{wt}}\text{-}\mathrm{WCM}[k]$ and $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}_k^{\mathrm{wt}}\text{-}\mathrm{WCM}[k]$. As in Theorems 4 and 5 (`thm:general-pspace` and `t:pptc`) of `arXiv:1202.6655v4`, the election system $\mathcal{E}_k$ reads candidate-name strings and orders voters lexicographically by name, so anonymity and neutrality are neither assumed by the conjecture nor claimed here.)*

---

## 1. Preliminaries

- **Metric reduction (`[Kre88]`, Krentel, *J. Comput. Syst. Sci.* 36:490–509, 1988):** A total function $f : \Sigma^* \to \Sigma^*$ *metric-reduces* to $g : \Sigma^* \to \Sigma^*$ if there exist deterministic polynomial-time computable functions $T_1 : \Sigma^* \to \Sigma^*$ and $T_2 : \Sigma^* \times \Sigma^* \to \Sigma^*$ such that $f(x) = T_2(x, g(T_1(x)))$ for all $x \in \Sigma^*$. (Even under Krentel's strict $\mathbb{N}$-valued convention interpreting the length-$\|C\|$ output bit-vector of the full-profile problem as a binary integer, $T_2(x, \cdot)$ knows $\|C\|$ from $T_1(x)$ and therefore recovers all leading zeros unambiguously.)
- **$\mathrm{QBF}_{2k}$:** A *tiered $2k$-formula* is a quantifier-free Boolean formula $\Phi$ over $\{\land, \lor, \neg, \top, \bot\}$ whose variables are all of the form $x_{i, j}$ with $i \in \{1, \dots, 2k\}$ and $j \in \mathbb{Z}_{\ge 1}$, such that for every $i \in \{1, \dots, 2k\}$ at least one variable $x_{i, j}$ occurs in $\Phi$. Let $w(\Phi)$ be the maximum second subscript $j$ occurring in $\Phi$. Write $\Phi \in \mathrm{QBF}_{2k}$ iff
  $$\exists b_1 \in \{0, 1\}^{w(\Phi)}\; \forall b_2 \in \{0, 1\}^{w(\Phi)} \cdots \exists b_{2k-1} \in \{0, 1\}^{w(\Phi)}\; \forall b_{2k} \in \{0, 1\}^{w(\Phi)}\; \Phi(b_1, \dots, b_{2k}) = 1.$$
  Here $0$ encodes *false* and $1$ encodes *true*, and variables $x_{i, j}$ not occurring in $\Phi$ do not affect its truth value. We adopt a fixed prefix-free canonical string encoding $\mathrm{enc}(\Phi)$ over an ASCII alphabet disjoint from `#` (specifically `T`, `F`, `x(i,j)` with decimal $i, j \ge 1$, `N(...)`, `A(...,...)`, `O(...,...)`). Fix the false tiered $2k$-formula $\Phi_\bot := \bigwedge_{i=1}^{2k} (x_{i,1} \land \neg x_{i,1})$, which satisfies $w(\Phi_\bot) = 1 \le |\mathrm{enc}(\Phi_\bot)|$.
  By Meyer–Stockmeyer (1972) and Wrathall (1976), $\mathrm{QBF}_{2k}$ is $\Sigma_{2k}^p$-complete under deterministic polynomial-time many-one reductions. Moreover, given any language $A \in \Sigma_{2k}^p$ and any deterministic polynomial-time many-one reduction $g_0 : \Sigma^* \to \Sigma^*$ from $A$ to $\mathrm{QBF}_{2k}$, we obtain in deterministic polynomial time a reduction $g : \Sigma^* \to \Sigma^*$ with $y \in A \iff g(y) \in \mathrm{QBF}_{2k}$ such that for **every** $y \in \Sigma^*$, $\mathrm{enc}(g(y))$ is a **syntactically valid** tiered $2k$-formula satisfying $w(g(y)) \le |\mathrm{enc}(g(y))| = \mathrm{poly}(|y|)$: map any output of $g_0(y)$ failing tiered-$2k$ syntax to $\Phi_\bot$, and on any valid tiered $2k$-formula $\Phi$ collect for each block $i \in \{1, \dots, 2k\}$ its distinct occurring second subscripts $j_1 < j_2 < \cdots < j_{k_i}$ (with $1 \le k_i \le |\mathrm{enc}(\Phi)|$) and renumber $x_{i, j_r} \mapsto x_{i, r}$ (compare `arXiv:1202.6655v4` lines 1250–1268). This bijection per block preserves $\mathrm{QBF}_{2k}$ membership, keeps every block nonempty, never increases decimal subscript lengths (so $|\mathrm{enc}(g(y))| \le \max(|\mathrm{enc}(g_0(y))|, |\mathrm{enc}(\Phi_\bot)|) = \mathrm{poly}(|y|)$), and guarantees $w(g(y)) = \max_{1 \le i \le 2k} k_i \le |\mathrm{enc}(g(y))|$.
- **Closure of $\mathrm{QBF}_{2k}$ under polynomial conjunctions:** Let $\Phi^{(1)}, \dots, \Phi^{(\ell)}$ ($\ell \ge 1$) be tiered $2k$-formulas. Obtain $\widetilde{\Phi}^{(a)}$ from $\Phi^{(a)}$ by replacing every variable $x_{i, j}$ with $x_{i, j + \Delta_a}$, where $\Delta_1 = 0$ and $\Delta_a = \sum_{b=1}^{a-1} w(\Phi^{(b)})$ for $a \ge 2$. Set $\Psi := \bigwedge_{a=1}^\ell \widetilde{\Phi}^{(a)}$. Because the variable sets of $\widetilde{\Phi}^{(1)}, \dots, \widetilde{\Phi}^{(\ell)}$ are pairwise disjoint, every quantifier block $i \in \{1, \dots, 2k\}$ distributes over the conjunction ($\bigwedge_a \exists y_a\, P_a(y_a) \equiv \exists (y_a)_a \bigwedge_a P_a(y_a)$ and $\bigwedge_a \forall z_a\, P_a(z_a) \equiv \forall (z_a)_a \bigwedge_a P_a(z_a)$). Hence $\Psi$ is a tiered $2k$-formula with $w(\Psi) = \sum_{a=1}^\ell w(\Phi^{(a)})$ and encoding size (under decimal subscripts with fixed $k$)
  $$|\mathrm{enc}(\Psi)| = O\!\left(\Bigl(\sum_{a=1}^\ell |\mathrm{enc}(\Phi^{(a)})|\Bigr)\log\bigl(2 + w(\Psi)\bigr)\right),$$
  since each shifted subscript satisfies $j + \Delta_a \le w(\Psi)$ (so each variable occurrence takes $O(\log(2 + w(\Psi)))$ characters) and the $\ell - 1$ conjunction nodes `A(...,...)` add $3(\ell - 1) = O(\sum_a |\mathrm{enc}(\Phi^{(a)})|)$ characters. Moreover,
  $$\Psi \in \mathrm{QBF}_{2k} \iff \forall a \in \{1, \dots, \ell\},\; \Phi^{(a)} \in \mathrm{QBF}_{2k}.$$
  *(Check: we induct from the innermost block $i = 2k$ outward to $i = 1$. Writing $Q_i = \exists$ for odd $i$ and $Q_i = \forall$ for even $i$, for any family of formulas $\theta_a$ on disjoint variable tuples $\mathbf{u}_a$ and $\mathbf{v}_a$ we have $Q_i (\mathbf{u}_1, \dots, \mathbf{u}_\ell) \bigwedge_{a=1}^\ell \theta_a(\mathbf{u}_a, \mathbf{v}_a) \equiv \bigwedge_{a=1}^\ell Q_i \mathbf{u}_a\, \theta_a(\mathbf{u}_a, \mathbf{v}_a)$ for both $Q_i = \exists$ and $Q_i = \forall$, because the domain $\{0, 1\}^{w(\Phi^{(a)})}$ of every $\mathbf{u}_a$ is nonempty!)*
- **Self-delimiting binary encoding:** For any integer $r \ge 1$, let $\mathrm{sbin}(r) := 1^{|\mathrm{bin}(r)|} 0\,\mathrm{bin}(r)$, where $\mathrm{bin}(r) \in \{1\}\{0,1\}^*$ is the standard binary representation of $r$ without leading zeros. Clearly $\mathrm{sbin}$ is injective, uniquely decodable in linear time, and has length $O(\log(r + 1))$.

---

## 2. Construction of the Election System $\mathcal{E}_k$

Fix $k \ge 1$. On any standard election $(C, V)$ (with $C \neq \emptyset$, distinct candidate names in $C$, and total preference orders over $C$ for all voters in $V$), $\mathcal{E}_k$ computes its winner set as follows:

1. **Syntax check:** Verify that:
   - The candidate set $C$ contains the exact string `0#dummy`.
   - Every other candidate name in $C$ begins with either `1#` or `2#` (note that `'0' < '1' < '2'` in standard ASCII lexicographic order, so `0#dummy` is the unique lexicographically least candidate name in $C$).
   - Every `1#`-candidate has the exact form `1#` + $\mathrm{sbin}(r)$ + `#` + $\mathrm{enc}(\Phi_r)$, where $r \in \mathbb{Z}_{\ge 1}$ and $\Phi_r$ is a syntactically valid tiered $2k$-formula.
   - The parsed indices $r$ of all `1#`-candidates are pairwise distinct and form $\{1, 2, \dots, m_f\}$ for some integer $m_f \ge 1$.
   
   If any of these checks fails, $\mathcal{E}_k$ declares the lexicographically least candidate in $C$ the sole winner.

2. **Size check:** Define
   $$b_{\mathrm{sel}} := \lceil \log_2(m_f + 1) \rceil \ge 1, \qquad w := \max\bigl(\{b_{\mathrm{sel}}\} \cup \{w(\Phi_r) : 1 \le r \le m_f\}\bigr).$$
   If $\|V\| < 2k$ or $\|C\| < 1 + 2w$, $\mathcal{E}_k$ declares `0#dummy` the sole winner.

3. **Voter ordering and bit extraction (following `arXiv:1202.6655v4`, Theorem 4):** Sort the voters of $V$ in ascending lexicographic order of voter name, breaking ties between identical voter names by a fixed canonical order on total preference orders over $C$ (second-order ties have identical votes). Let $\sigma'_1, \dots, \sigma'_{2k}$ be the preference orders of the first $2k$ voters in this ordering.
   For each $i \in \{1, \dots, 2k\}$, delete `0#dummy` from $\sigma'_i$ to obtain a total order $\sigma''_i$ on $C \setminus \{\text{`0\#dummy`}\}$ (which has size $\ge 2w$). Let $d_{i,1} <_{\sigma''_i} d_{i,2} <_{\sigma''_i} \cdots <_{\sigma''_i} d_{i,2w}$ be the $2w$ least preferred candidates in $\sigma''_i$. Define $b_i = (b_{i,1}, \dots, b_{i,w}) \in \{0, 1\}^w$ by setting, for each $\ell \in \{1, \dots, w\}$,
   $$b_{i,\ell} := \begin{cases} 0 & \text{if } \mathrm{name}(d_{i, 2\ell-1}) <_{\mathrm{lex}} \mathrm{name}(d_{i, 2\ell}), \\ 1 & \text{otherwise.} \end{cases}$$

4. **Selector and formula evaluation:** Interpret the first $b_{\mathrm{sel}}$ bits of $b_1$ as an integer
   $$s := \sum_{\ell=1}^{b_{\mathrm{sel}}} b_{1,\ell} \cdot 2^{\ell - 1} \in \{0, 1, \dots, 2^{b_{\mathrm{sel}}} - 1\}.$$
   If $1 \le s \le m_f$, evaluate the quantifier-free formula $\Phi_s$ under the truth assignment $x_{i, j} \mapsto b_{i, j}$ for all $1 \le i \le 2k$ and $1 \le j \le w$ (note every variable occurring in $\Phi_s$ has $1 \le j \le w(\Phi_s) \le w$). If $\Phi_s$ evaluates to *true*, declare the unique candidate $c_s$ (with parsed index $s$) the sole winner. Otherwise (if $s = 0$, $s > m_f$, or $\Phi_s$ evaluates to *false*), declare `0#dummy` the sole winner.

**Claim 1 (Polynomial-time winner problem).** $\mathcal{E}_k$ computes its winner set in deterministic polynomial time in the input size of $(C, V)$, and returns a singleton subset of $C$ on every election with $C \neq \emptyset$.

*Proof.* Parsing and checking all candidate names, computing $m_f$, $b_{\mathrm{sel}}$, $w$, sorting $V$ (at most $O(|V| \log |V|)$ comparisons of strings and preference lists), reading the $2k$ bottom-$2w$ suffixes, computing $s \le 2^{b_{\mathrm{sel}}} - 1 < 2m_f$, and evaluating the single formula $\Phi_s$ all run in deterministic polynomial time in the encoding length of $(C, V)$. Every branch returns a single element of $C$. $\square$

*(Remark on bit-vector surjectivity: Whenever $\|C \setminus \{\text{`0\#dummy`}\}\| \ge 2w$, fix any $2w$ distinct candidates in $C \setminus \{\text{`0\#dummy`}\}$ and group them into $w$ disjoint pairs $(a_\ell, a'_\ell)$ with $\mathrm{name}(a_\ell) <_{\mathrm{lex}} \mathrm{name}(a'_\ell)$. For any target $b \in \{0, 1\}^w$, putting $(a_\ell, a'_\ell)$ in order $a_\ell < a'_\ell$ when $b_\ell = 0$ and $a'_\ell < a_\ell$ when $b_\ell = 1$, followed by all remaining candidates above them in arbitrary order, produces a total preference order over $C$ that decodes to exactly $b$. Thus the decoding map from total preference orders over $C$ to $\{0, 1\}^w$ is surjective.)*

---

## 3. Upper Bounds

Since $\mathcal{E}_k$ has a polynomial-time winner problem (Claim 1), Theorem 6 (`thm:fullprofile-general`) of `arXiv:1202.6655v4` immediately implies:
1. $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k] \in \mathrm{FP}^{\Sigma_{2k}^p[\mathcal{O}(\log n)]}$, and
2. $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k] \in \mathrm{FP}^{\Sigma_{2k}^p}_{\mathrm{tt}}$.

---

## 4. Key Profile Characterization Lemma

Given any integer $m \ge 1$ and any sequence of tiered $2k$-formulas $\Psi_1, \dots, \Psi_m$, define the OMS (without distinguished candidate) $I(\Psi_1, \dots, \Psi_m) := (C, u, V, \sigma)$ as follows:

1. **Block-1 index shift:** Let $t_{\mathrm{sel}} := \lceil \log_2(m + 1) \rceil \ge 1$. For each $r \in \{1, \dots, m\}$, let $\widehat{\Psi}_r$ be obtained from $\Psi_r$ by replacing every block-1 variable $x_{1, j}$ with $x_{1, j + t_{\mathrm{sel}}}$, leaving all variables $x_{i, j}$ with $i \ge 2$ unchanged. Then $\widehat{\Psi}_r$ is a tiered $2k$-formula with $\widehat{\Psi}_r \in \mathrm{QBF}_{2k} \iff \Psi_r \in \mathrm{QBF}_{2k}$, and its block-1 variables all satisfy $j > t_{\mathrm{sel}}$.
2. **Candidate set $C$:** Set $w := \max(\{t_{\mathrm{sel}}\} \cup \{w(\widehat{\Psi}_r) : 1 \le r \le m\})$. Let $L := \max(0, (1 + 2w) - (m + 1))$. Define $C$ to consist of:
   - $c_r := \text{`1\#`} + \mathrm{sbin}(r) + \text{`\#`} + \mathrm{enc}(\widehat{\Psi}_r)$ for each $r \in \{1, \dots, m\}$,
   - $c_{\mathrm{dummy}} := \text{`0\#dummy`}$, and
   - $p_\ell := \text{`2\#`} + \mathrm{sbin}(\ell)$ for each $\ell \in \{1, \dots, L\}$.
   
   Then $m_f = m$, $b_{\mathrm{sel}} = t_{\mathrm{sel}}$, $\|C\| = m + 1 + L \ge 1 + 2w$, and all candidate names in $C$ are distinct.
3. **Sequential election snapshot $V$:** Let $V_{<u} := ()$ (empty). Let $v_1, \dots, v_{2k}$ be $2k$ voters named by the fixed-width $\lceil \log_2(2k+1) \rceil$-bit binary encodings of $1, \dots, 2k$ (so $\mathrm{name}(v_1) <_{\mathrm{lex}} \mathrm{name}(v_2) <_{\mathrm{lex}} \cdots <_{\mathrm{lex}} \mathrm{name}(v_{2k})$). Set $u := v_1$ and
   $$V_{u<} := \bigl((v_2, 0),\, (v_3, 1),\, (v_4, 0),\, \dots,\, (v_{2k-1}, 1),\, (v_{2k}, 0)\bigr).$$
   Thus the manipulators from $u$ onward are precisely $v_1, v_3, \dots, v_{2k-1}$ (exactly $k$ manipulators), and the nonmanipulators are precisely $v_2, v_4, \dots, v_{2k}$.
4. **Coalition preference order $\sigma$:**
   $$c_1 >_\sigma c_2 >_\sigma \cdots >_\sigma c_m >_\sigma c_{\mathrm{dummy}} >_\sigma p_1 >_\sigma \cdots >_\sigma p_L.$$

**Lemma 2 (Exact Full-Profile Lemma).** Let $I = I(\Psi_1, \dots, \Psi_m) = (C, u, V, \sigma)$. Then:
1. For every $r \in \{1, \dots, m\}$,
   $$(C, u, V, \sigma, c_r) \in \mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k] \iff \exists s \in \{1, \dots, r\},\; \Psi_s \in \mathrm{QBF}_{2k}.$$
2. For every $r \in \{1, \dots, m\}$,
   $$(C, u, V, \sigma, c_r) \in \mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k] \iff \Psi_r \in \mathrm{QBF}_{2k}.$$

*Proof.* Because $V_{<u}$ is empty and $\mathrm{name}(v_1) <_{\mathrm{lex}} \cdots <_{\mathrm{lex}} \mathrm{name}(v_{2k})$, step 3 of $\mathcal{E}_k$ maps the votes of $v_1, v_2, \dots, v_{2k}$ in that exact order to bit vectors $b_1, b_2, \dots, b_{2k} \in \{0, 1\}^w$, and because $\|C \setminus \{c_{\mathrm{dummy}}\}\| \ge 2w$, each voter independently chooses an arbitrary vector $b_i \in \{0, 1\}^w$. Write $b_1 = (s_{\mathrm{bits}}, y_1)$ where $s_{\mathrm{bits}} \in \{0, 1\}^{t_{\mathrm{sel}}}$ encodes $s \in \{0, \dots, 2^{t_{\mathrm{sel}}}-1\}$ and $y_1 \in \{0, 1\}^{w - t_{\mathrm{sel}}}$ encodes the bits at positions $t_{\mathrm{sel}}+1, \dots, w$. Notice that no formula $\widehat{\Psi}_j$ mentions any variable $x_{1, \ell}$ with $\ell \le t_{\mathrm{sel}}$, and that $s$ is chosen by $u = v_1$ in the outermost existential quantifier (before $v_2, \dots, v_{2k}$ vote). Let $W(s, y_1, b_2, \dots, b_{2k})$ be the singleton winner set returned by $\mathcal{E}_k$: it equals $\{c_s\}$ if $1 \le s \le m$ and $\widehat{\Psi}_s(y_1, b_2, \dots, b_{2k}) = 1$, and $\{c_{\mathrm{dummy}}\}$ otherwise.

- **For (1):** Fix $r \in \{1, \dots, m\}$. Since $c_1 >_\sigma \cdots >_\sigma c_m >_\sigma c_{\mathrm{dummy}}$, we have
  $$W(s, y_1, b_2, \dots, b_{2k}) \cap \{c \in C : c \ge_\sigma c_r\} \neq \emptyset \iff \bigl(1 \le s \le r \;\land\; \widehat{\Psi}_s(y_1, b_2, \dots, b_{2k}) = 1\bigr).$$
  Because $(s, y_1)$ is chosen in the outermost $\exists$-quantifier, the coalition wins the $2k$-round game for $d = c_r$ iff
  $$\exists s \in \{1, \dots, r\}\; \exists y_1 \in \{0, 1\}^{w - t_{\mathrm{sel}}}\; \forall b_2 \in \{0, 1\}^w \cdots \exists b_{2k-1} \in \{0, 1\}^w\; \forall b_{2k} \in \{0, 1\}^w\; \widehat{\Psi}_s(y_1, b_2, \dots, b_{2k}) = 1,$$
  which holds iff there exists $s \in \{1, \dots, r\}$ such that $\widehat{\Psi}_s \in \mathrm{QBF}_{2k}$, equivalently $\Psi_s \in \mathrm{QBF}_{2k}$. (Note: extra unused variables in $y_1, b_2, \dots, b_{2k}$ beyond $w(\widehat{\Psi}_s)$ do not affect the truth value of the quantified sentence, since $\{0, 1\}$ is nonempty.)

- **For (2):** Fix $r \in \{1, \dots, m\}$. We have
  $$c_r \in W(s, y_1, b_2, \dots, b_{2k}) \iff \bigl(s = r \;\land\; \widehat{\Psi}_r(y_1, b_2, \dots, b_{2k}) = 1\bigr).$$
  Hence the coalition wins the $2k$-round pinpoint game for $d = c_r$ iff
  $$\exists y_1 \in \{0, 1\}^{w - t_{\mathrm{sel}}}\; \forall b_2 \in \{0, 1\}^w \cdots \forall b_{2k} \in \{0, 1\}^w\; \widehat{\Psi}_r(y_1, b_2, \dots, b_{2k}) = 1,$$
  i.e., iff $\widehat{\Psi}_r \in \mathrm{QBF}_{2k}$, equivalently $\Psi_r \in \mathrm{QBF}_{2k}$. $\square$

*(Check of non-candidate positions: In (1), $b(c_{\mathrm{dummy}}) = b(p_\ell) = 1$; in (2), $b(c_{\mathrm{dummy}}) = 1$ (achieved via $s = 0$) and $b(p_\ell) = 0$. Neither is read by the reductions below.)*

---

## 5. Completeness Proofs (Metric Reductions)

### Part 1: $\mathrm{FP}^{\Sigma_{2k}^p[\mathcal{O}(\log n)]}$-hardness of $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k]$

Let $f \in \mathrm{FP}^{\Sigma_{2k}^p[\mathcal{O}(\log n)]}$ be arbitrary. Fix a deterministic polynomial-time oracle Turing machine $M$ (clocked by a polynomial $p(n)$ on every oracle path), an oracle $A \in \Sigma_{2k}^p$, and constants $c, d \ge 0$ such that on every input $x \in \Sigma^*$ of length $n = |x|$, $M^A(x)$ outputs $f(x)$ after making at most $t(n) := \max(1, \lceil c \log_2(n + 2) + d \rceil)$ adaptive queries to $A$. By §1, fix a deterministic polynomial-time many-one reduction $g : \Sigma^* \to \Sigma^*$ from $A$ to $\mathrm{QBF}_{2k}$ ($y \in A \iff g(y) \in \mathrm{QBF}_{2k}$) such that every $g(y)$ is a syntactically valid tiered $2k$-formula with $w(g(y)) \le |\mathrm{enc}(g(y))| = \mathrm{poly}(|y|)$, and recall the false tiered $2k$-formula $\Phi_\bot$ with $w(\Phi_\bot) = 1 \le |\mathrm{enc}(\Phi_\bot)|$.

Define $m(n) := 2^{t(n)} - 1$. Observe that $1 \le m(n) < 2^{d+2}(n + 2)^c = \mathrm{poly}(n)$.

- **Reduction $T_1(x)$:**
  1. For every binary prefix $u \in \{0, 1\}^{< t(n)}$ (there are $2^{t(n)} - 1 = m(n)$ such prefixes), simulate $M(x)$ using the bits of $u$ as answers to the first $|u|$ oracle queries. If $M(x)$ makes an $(|u|+1)$-th query $y_u$ before halting, set $\Theta_u := g(y_u)$; if $M(x)$ has already halted before making an $(|u|+1)$-th query, set $\Theta_u := \Phi_\bot$. (Each $\Theta_u$ is a tiered $2k$-formula of size $\mathrm{poly}(n)$ computable in time $\mathrm{poly}(n)$.)
  2. For every integer $j \in \{1, \dots, m(n)\}$, let $\beta(j) = \beta_1 \beta_2 \cdots \beta_{t(n)} \in \{0, 1\}^{t(n)} \setminus \{0^{t(n)}\}$ be the $t(n)$-bit big-endian binary representation of $j$ (so $j = \sum_{i=1}^{t(n)} \beta_i 2^{t(n) - i}$). Since $j \ge 1$, the set $S_j := \{i \in \{1, \dots, t(n)\} : \beta_i = 1\}$ is nonempty. Using the disjoint-variable conjunction construction from §1, form the tiered $2k$-formula
     $$\Gamma_j := \bigwedge_{i \in S_j} \Theta_{\beta_1 \cdots \beta_{i-1}}.$$
     *(Here $\beta_1 \cdots \beta_{i-1}$ is the empty string $\varepsilon$ when $i = 1$.)*
     Because $|S_j| \le t(n) = O(\log n)$ and every query $y_u$ has length $|y_u| \le p(n)$, there is a polynomial $B(n)$ such that $|\mathrm{enc}(\Theta_u)| \le B(n)$ and $w(\Theta_u) \le |\mathrm{enc}(\Theta_u)| \le B(n)$ for all $u \in \{0, 1\}^{< t(n)}$. Hence $w(\Gamma_j) = \sum_{i \in S_j} w(\Theta_{\beta_1 \cdots \beta_{i-1}}) \le t(n) B(n) = \mathrm{poly}(n)$, and by §1 each $\Gamma_j$ is a syntactically valid tiered $2k$-formula with $|\mathrm{enc}(\Gamma_j)| = O\bigl(t(n) B(n) \log(2 + t(n) B(n))\bigr) = \mathrm{poly}(n)$, computable in time $\mathrm{poly}(n)$.
  3. Reverse the order by setting $\Psi_s := \Gamma_{m(n) + 1 - s}$ for $s \in \{1, \dots, m(n)\}$, and output $T_1(x) := I(\Psi_1, \dots, \Psi_{m(n)})$.

  Since $m(n) = \mathrm{poly}(n)$ and each $\Psi_s$ is a syntactically valid tiered $2k$-formula with $w(\Psi_s) \le t(n) B(n) = \mathrm{poly}(n)$ and $|\mathrm{enc}(\Psi_s)| = \mathrm{poly}(n)$, after shifting block-1 subscripts by $t_{\mathrm{sel}} = \lceil \log_2(m(n) + 1) \rceil = O(\log n)$ we have $w \le t_{\mathrm{sel}} + t(n) B(n) = \mathrm{poly}(n)$ and $L = \max(0, 1 + 2w - (m(n) + 1)) = \mathrm{poly}(n)$. Thus $T_1$ runs in deterministic polynomial time in $|x|$.

- **Key Recovery Claim:** Let $q^* = (q_1^*, \dots, q_{t(n)}^*) \in \{0, 1\}^{t(n)}$ be the padded true oracle answer sequence of $M^A(x)$, defined inductively by setting $q_i^* := 1$ iff $\Theta_{q_1^* \cdots q_{i-1}^*} \in \mathrm{QBF}_{2k}$ (and $q_i^* := 0$ otherwise). Note that if $M^A(x)$ has not halted before step $i$, then $q_i^* = 1 \iff y_{q_1^* \cdots q_{i-1}^*} \in A$; if it has already halted, then $\Theta_{q_1^* \cdots q_{i-1}^*} = \Phi_\bot \notin \mathrm{QBF}_{2k}$, so $q_i^* = 0$. Let $J^* := \sum_{i=1}^{t(n)} q_i^* 2^{t(n) - i} \in \{0, 1, \dots, m(n)\}$. Then:
  $$\max\bigl(\{0\} \cup \{j \in \{1, \dots, m(n)\} : \Gamma_j \in \mathrm{QBF}_{2k}\}\bigr) = J^*.$$
  *Proof.*
  - If $J^* \ge 1$, then $\beta(J^*) = q^*$. For every $i \in S_{J^*}$, we have $q_i^* = 1$ and $\beta_1 \cdots \beta_{i-1} = q_1^* \cdots q_{i-1}^*$, so $\Theta_{\beta_1 \cdots \beta_{i-1}} = \Theta_{q_1^* \cdots q_{i-1}^*} \in \mathrm{QBF}_{2k}$. By §1 conjunction closure, $\Gamma_{J^*} \in \mathrm{QBF}_{2k}$.
  - For every $j \in \{J^* + 1, \dots, m(n)\}$, compare $\beta(j)$ and $q^*$ from the most significant bit ($i = 1$) onward. Since $j > J^*$, there is a least index $i_0 \in \{1, \dots, t(n)\}$ where $\beta_{i_0} \neq q_{i_0}^*$, and it satisfies $\beta_1 \cdots \beta_{i_0 - 1} = q_1^* \cdots q_{i_0 - 1}^*$, $\beta_{i_0} = 1$, and $q_{i_0}^* = 0$. Hence $i_0 \in S_j$, so $\Theta_{q_1^* \cdots q_{i_0 - 1}^*}$ is a conjunct of $\Gamma_j$. Since $q_{i_0}^* = 0$, we have $\Theta_{q_1^* \cdots q_{i_0 - 1}^*} \notin \mathrm{QBF}_{2k}$. By §1 conjunction closure, $\Gamma_j \notin \mathrm{QBF}_{2k}$.
  Combining both bullets proves the maximum equals $J^*$ (including when $J^* = 0$, where every $j \in \{1, \dots, m(n)\}$ satisfies $j > 0 = J^*$ and thus $\Gamma_j \notin \mathrm{QBF}_{2k}$). $\square$

- **Reduction $T_2(x, \mathrm{vec})$:**
  Given $x$ and the length-$\|C\|$ bit-vector $\mathrm{vec}$ returned by $\mathrm{fullprofile}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k]$ on $T_1(x) = I(\Psi_1, \dots, \Psi_{m(n)})$:
  1. Compute $r_1, \dots, r_{m(n)}$, the entries of $\mathrm{vec}$ corresponding to candidates $c_1, \dots, c_{m(n)}$ (note $T_2$ knows the exact candidate list $C$ produced by $T_1(x)$ and the fixed canonical ordering of the output vector, so it locates each $c_r$ in polynomial time regardless of whether $\mathrm{vec}$ is indexed by $\sigma$ or by lexicographic name order).
  2. Set $J := \sum_{r=1}^{m(n)} r_r \in \{0, 1, \dots, m(n)\}$.
  3. Let $q = (q_1, \dots, q_{t(n)}) \in \{0, 1\}^{t(n)}$ be the $t(n)$-bit big-endian binary representation of $J$. Simulate $M(x)$ using $q_i$ as the answer to its $i$-th oracle query (if it makes an $i$-th query), and output the resulting string.

- **Correctness:** By Lemma 2(1), for every $r \in \{1, \dots, m(n)\}$,
  $$r_r = 1 \iff \exists s \in \{1, \dots, r\},\; \Psi_s \in \mathrm{QBF}_{2k} \iff \exists j \in \{m(n) + 1 - r, \dots, m(n)\},\; \Gamma_j \in \mathrm{QBF}_{2k}.$$
  By the Key Recovery Claim, this holds iff $J^* \ge m(n) + 1 - r$, i.e., iff $r \in \{m(n) + 1 - J^*, \dots, m(n)\}$ (which is empty when $J^* = 0$ and has cardinality exactly $J^*$ for every $0 \le J^* \le m(n)$). Therefore $J = \sum_{r=1}^{m(n)} r_r = J^*$, so $q = q^*$, and simulating $M(x)$ with answers $q^*$ outputs exactly $M^A(x) = f(x)$. Clearly $T_2$ runs in deterministic polynomial time in $|x| + |\mathrm{vec}|$. $\square$

---

### Part 2: $\mathrm{FP}^{\Sigma_{2k}^p}_{\mathrm{tt}}$-hardness of $\mathrm{fullprofile}\text{-}\mathrm{pinpoint}\text{-}\mathrm{online}\text{-}\mathcal{E}_k\text{-}\mathrm{UCM}[k]$

Let $f \in \mathrm{FP}^{\Sigma_{2k}^p}_{\mathrm{tt}}$ be arbitrary. There exist an oracle $A \in \Sigma_{2k}^p$, a deterministic polynomial-time query generator producing a list of $m(x) \in [0, p(|x|)]$ non-adaptive queries $(Q_1(x), \dots, Q_{m(x)}(x))$ for some polynomial $p$ on any input $x$ of length $n$, and a deterministic polynomial-time evaluator $E(x, a_1, \dots, a_{m(x)})$ such that $f(x) = E(x, \mathbf{1}_A(Q_1(x)), \dots, \mathbf{1}_A(Q_{m(x)}(x)))$. (Padding with a fixed dummy query when $m(x) = 0$ — or padding every list to length $m(n) := \max(1, p(n))$ and having $E$ ignore padded positions — ensures $1 \le m(n) = \mathrm{poly}(n)$.) By §1, fix a deterministic polynomial-time many-one reduction $g : \Sigma^* \to \Sigma^*$ from $A$ to $\mathrm{QBF}_{2k}$ ($y \in A \iff g(y) \in \mathrm{QBF}_{2k}$) such that every $g(y)$ is a syntactically valid tiered $2k$-formula satisfying $w(g(y)) \le |\mathrm{enc}(g(y))| = \mathrm{poly}(|y|)$.

- **Reduction $T_1(x)$:** Compute $\Psi_r := g(Q_r(x))$ for each $r \in \{1, \dots, m(n)\}$, and output $T_1(x) := I(\Psi_1, \dots, \Psi_{m(n)})$.
- **Reduction $T_2(x, \mathrm{vec})$:** Read the entries $(a_1, \dots, a_{m(n)})$ of $\mathrm{vec}$ at the positions corresponding to candidates $c_1, \dots, c_{m(n)}$, and output $E(x, a_1, \dots, a_{m(n)})$.

- **Correctness and time bound:** Since $m(n) = \mathrm{poly}(n)$, each $|Q_r(x)| = \mathrm{poly}(n)$, and each $\Psi_r = g(Q_r(x))$ is a syntactically valid tiered $2k$-formula with $w(\Psi_r) \le |\mathrm{enc}(\Psi_r)| = \mathrm{poly}(n)$, we have $w \le t_{\mathrm{sel}} + \max_r w(\Psi_r) = \mathrm{poly}(n)$ and $L = \mathrm{poly}(n)$. Hence both $T_1$ and $T_2$ run in deterministic polynomial time. By Lemma 2(2), for every $r \in \{1, \dots, m(n)\}$,
  $$a_r = 1 \iff \Psi_r \in \mathrm{QBF}_{2k} \iff g(Q_r(x)) \in \mathrm{QBF}_{2k} \iff Q_r(x) \in A \iff a_r = \mathbf{1}_A(Q_r(x)).$$
  Hence $T_2(x, \mathrm{vec}) = E(x, \mathbf{1}_A(Q_1(x)), \dots, \mathbf{1}_A(Q_{m(n)}(x))) = f(x)$. $\square$
