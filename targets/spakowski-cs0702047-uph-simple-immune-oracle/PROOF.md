# Simultaneous Immunity and Simplicity at All Levels of the Relativized Unambiguous Polynomial Hierarchy (Resolution of Spakowski–Tripathi 2007/2009 §8 Open Problem 1)

## 1. Exact Primary-Source Statement, Provenance, and Main Result

**Primary source:** Holger Spakowski and Rahul Tripathi, *"Hierarchical Unambiguity"*:
- Preliminary conference version: *MFCS 2006*, `LNCS 4162`, pp. 777–788 (`DOI:10.1007/11821069_67`).
- Full preprint inspected verbatim: `arXiv:cs/0702047v1 [cs.CC]` (8 Feb 2007; cached LaTeX source `tools/.arxiv_cache/eprint/cs_0702047.src`, `unambighr-CORR.tex`, 4,611 lines).
- Journal version: *SIAM Journal on Computing* **38**(5):2079–2112 (2009; `DOI:10.1137/07068196X`). *(Transparency note per [attack-4-lit.md](file:///Users/kolinhuang/Documents/open-math/targets/spakowski-cs0702047-uph-simple-immune-oracle/notes/attack-4-lit.md): direct access to the paywalled SIAM journal PDF is blocked by Cloudflare HTTP 403 and was not opened; Crossref and OpenAlex confirm the identical abstract and 49–51 references, and establish the corrected pagination `2079–2112`.)*

### 1.1 Verbatim Definitions and Open Problem (`unambighr-CORR.tex`)

1. **Unique Quantifier Operators (`Definition \ref{def:unique-quantifiers}`, Section 2, ll. 1684–1708):**
   For any complexity class $\mathcal{C}$ over $\Sigma = \{0, 1\}$:
   - $L \in \exists! \cdot \mathcal{C}$ iff there exist a polynomial $p$ and $L' \in \mathcal{C}$ such that for all $x \in \Sigma^*$:
     $$x \in L \implies (\exists! y \in \Sigma^{p(|x|)})[\langle x, y \rangle \in L'], \qquad x \notin L \implies (\forall y \in \Sigma^{p(|x|)})[\langle x, y \rangle \notin L'].$$
   - $L \in \forall! \cdot \mathcal{C}$ iff there exist a polynomial $p$ and $L' \in \mathcal{C}$ such that for all $x \in \Sigma^*$:
     $$x \in L \implies (\forall y \in \Sigma^{p(|x|)})[\langle x, y \rangle \in L'], \qquad x \notin L \implies (\exists! y \in \Sigma^{p(|x|)})[\langle x, y \rangle \notin L'].$$

2. **Unambiguity-Based Hierarchies (`Definition \ref{def:up-hierarchy}` & `Theorem \ref{thm:summary-unamb}`, Section 2, ll. 1989–2074):**
   Relative to any oracle $A \subseteq \Sigma^*$:
   - **Alternating unambiguous hierarchy ($\mathrm{AUPH}^A$):** $\mathrm{AU}\Sigma_0^{p, A} = \mathrm{AU}\Pi_0^{p, A} = \mathrm{P}^A$, and for $k \ge 1$, $\mathrm{AU}\Sigma_k^{p, A} = \exists! \cdot \mathrm{AU}\Pi_{k-1}^{p, A}$ and $\mathrm{AU}\Pi_k^{p, A} = \forall! \cdot \mathrm{AU}\Sigma_{k-1}^{p, A}$.
   - **Unambiguous polynomial hierarchy ($\mathrm{UPH}^A$):** $\mathrm{U}\Sigma_0^{p, A} = \mathrm{U}\Pi_0^{p, A} = \mathrm{P}^A$, and for $k \ge 1$, $\mathrm{U}\Sigma_k^{p, A} = \mathrm{UP}^{\mathrm{U}\Sigma_{k-1}^{p, A}}$ and $\mathrm{U}\Pi_k^{p, A} = \mathrm{coUP}^{\mathrm{U}\Sigma_{k-1}^{p, A}}$.
   - **Promise unambiguous polynomial hierarchy ($\mathrm{PrUPH}^A$):** $\mathrm{PrU}\Sigma_k^{p, A}$ and $\mathrm{PrU}\Pi_k^{p, A} = \mathrm{co}\text{-}\mathrm{PrU}\Sigma_k^{p, A}$.
   - **Relativized inclusion chain (for all $k \ge 0$ and every oracle $A$):**
     $$\mathrm{AU}\Sigma_k^{p, A} \subseteq \mathrm{U}\Sigma_k^{p, A} \subseteq \mathrm{PrU}\Sigma_k^{p, A} \subseteq \Sigma_k^{p, A}, \qquad \mathrm{AU}\Pi_k^{p, A} \subseteq \mathrm{U}\Pi_k^{p, A} \subseteq \mathrm{PrU}\Pi_k^{p, A} \subseteq \Pi_k^{p, A}.$$
     *(Verification of $\mathrm{AU}\Sigma_k^{p, A} \subseteq \mathrm{U}\Sigma_k^{p, A}$ by induction on $k$: base $k = 0$ is $\mathrm{P}^A = \mathrm{P}^A$; for $k \ge 1$, if $L \in \exists! \cdot \mathrm{AU}\Pi_{k-1}^{p, A}$ via $L' \in \mathrm{AU}\Pi_{k-1}^{p, A}$, then $\overline{L'} \in \mathrm{AU}\Sigma_{k-1}^{p, A} \subseteq \mathrm{U}\Sigma_{k-1}^{p, A}$, and a $\mathrm{UP}^{\overline{L'}}$ machine guesses $y \in \Sigma^{p(|x|)}$, queries $\langle x, y \rangle \in \overline{L'}$, and accepts iff the answer is `NO` — having at most one accepting path on every $x \in \Sigma^*$. Complementing gives $\mathrm{AU}\Pi_k^{p, A} \subseteq \mathrm{U}\Pi_k^{p, A}$.)*

3. **Open Problem 1 (`unambighr-CORR.tex`, Section 8, ll. 4498–4560):**
   > **1. Simultaneous Immunity and Simplicity in the Relativized Unambiguous Polynomial Hierarchy.**
   > A separation of a complexity class $\mathcal{C}_1$ from another class $\mathcal{C}_2$ by an *immune* set requires the existence of an infinite set $L$ in $\mathcal{C}_1$ such that no infinite set in $\mathcal{C}_2$ can be a subset of $L$; the set $L$ is called $\mathcal{C}_2$-*immune* or *immune* to $\mathcal{C}_2$. A separation of a complexity class $\mathcal{C}_1$ from a class $\mathcal{C}_2$ by a *simple* set requires the existence of a co-infinite set (i.e., a set whose complement is infinite) $L$ in $\mathcal{C}_1$ such that $L$ is not in $\mathcal{C}_2$ and $\overline{L}$ is immune to $\mathcal{C}_1$; the set $L$ is called $\mathcal{C}_1$-*simple* or *simple* for $\mathcal{C}_1$. Finally, a separation of a complexity class $\mathcal{C}_1$ from a class $\mathcal{C}_2$ by a set that is both *simple and immune* requires the existence of a set $L$ in $\mathcal{C}_1$ such that $L$ is $\mathcal{C}_1$-simple and $\mathcal{C}_2$-immune.
   > ...
   > We hope that it might be possible that an application of our proof technique in conjunction with the Kolmogorov arguments of Buhrman and Torenvliet lead to a construction of an oracle relative to which all the levels of the unambiguous polynomial hierarchy separate by sets that are both simple and immune.

### 1.2 Main Theorem

We settle Spakowski–Tripathi's Open Problem 1 affirmatively in a maximally strong simultaneous form — separating **both** sides ($\Sigma$-from-$\Pi$ and $\Pi$-from-$\Sigma$) at **every** level $k \ge 1$, across **all three** unambiguous hierarchies ($\mathrm{AUPH}$, $\mathrm{UPH}$, $\mathrm{PrUPH}$) as well as $\mathrm{PH}$, relative to a **single** oracle $A$:

**Theorem 1 (Main Theorem).** *There exists a single oracle $A \subseteq \{0, 1\}^*$ (in fact, $\mu$-almost every oracle $A$ under the explicit product probability measure $\mu$ of Section 3.2) such that, simultaneously for **every** integer $k \ge 1$, there exists a language $S_k^A \in \mathrm{AU}\Sigma_k^{p, A}$ such that:*
1. *$S_k^A$ is both **$\Sigma_k^{p, A}$-simple** and **$\Pi_k^{p, A}$-immune**; and*
2. *its complement $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A}$ is both **$\Pi_k^{p, A}$-simple** and **$\Sigma_k^{p, A}$-immune**.*

**Corollary 1.1 (Simultaneous Separation of All Levels of $\mathrm{AUPH}$, $\mathrm{UPH}$, and $\mathrm{PrUPH}$).** *Relative to the oracle $A$ of Theorem 1, simultaneously for every $k \ge 1$ and every hierarchy $\mathcal{H} \in \{\mathrm{AUPH}, \mathrm{UPH}, \mathrm{PrUPH}, \mathrm{PH}\}$:*
- *$S_k^A \in \mathcal{H}\Sigma_k^{p, A}$ separates $\mathcal{H}\Sigma_k^{p, A}$ from $\mathcal{H}\Pi_k^{p, A}$ (as well as from $\mathcal{H}\Sigma_k^{p, A} \cap \mathcal{H}\Pi_k^{p, A}$ and $\mathcal{H}\Sigma_{k-1}^{p, A}$) by a set that is both $\mathcal{H}\Sigma_k^{p, A}$-simple and $\mathcal{H}\Pi_k^{p, A}$-immune (hence also $(\mathcal{H}\Sigma_k^{p, A} \cap \mathcal{H}\Pi_k^{p, A})$-immune and $\mathcal{H}\Sigma_{k-1}^{p, A}$-immune);*
- *$\overline{S_k^A} \in \mathcal{H}\Pi_k^{p, A}$ separates $\mathcal{H}\Pi_k^{p, A}$ from $\mathcal{H}\Sigma_k^{p, A}$ (as well as from $\mathcal{H}\Sigma_k^{p, A} \cap \mathcal{H}\Pi_k^{p, A}$ and $\mathcal{H}\Pi_{k-1}^{p, A}$) by a set that is both $\mathcal{H}\Pi_k^{p, A}$-simple and $\mathcal{H}\Sigma_k^{p, A}$-immune (hence also $\mathcal{H}\Pi_{k-1}^{p, A}$-immune).*

*Proof of Corollary 1.1 from Theorem 1.* Since $S_k^A \in \mathrm{AU}\Sigma_k^{p, A} \subseteq \mathcal{H}\Sigma_k^{p, A} \subseteq \Sigma_k^{p, A}$ and $\overline{S_k^A}$ is infinite with no infinite subset in $\Sigma_k^{p, A}$, $\overline{S_k^A}$ has no infinite subset in $\mathcal{H}\Sigma_k^{p, A}$. Since $S_k^A$ is infinite with no infinite subset in $\Pi_k^{p, A}$, $S_k^A$ has no infinite subset in $\mathcal{H}\Pi_k^{p, A}$ (or in $\mathcal{H}\Sigma_{k-1}^{p, A} \subseteq \Pi_k^{p, A}$), and in particular $S_k^A \notin \mathcal{H}\Pi_k^{p, A}$ (otherwise $S_k^A$ would be an infinite $\mathcal{H}\Pi_k^{p, A}$ subset of itself). Thus $S_k^A$ is $\mathcal{H}\Sigma_k^{p, A}$-simple and $\mathcal{H}\Pi_k^{p, A}$-immune. Exactly dually, $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A} \subseteq \mathcal{H}\Pi_k^{p, A} \subseteq \Pi_k^{p, A}$ is infinite and co-infinite, its complement $\overline{\overline{S_k^A}} = S_k^A$ is $\Pi_k^{p, A}$-immune (hence $\mathcal{H}\Pi_k^{p, A}$-immune), and $\overline{S_k^A}$ itself is $\Sigma_k^{p, A}$-immune (hence $\mathcal{H}\Sigma_k^{p, A}$-immune, $\mathcal{H}\Pi_{k-1}^{p, A}$-immune, and $\overline{S_k^A} \notin \mathcal{H}\Sigma_k^{p, A}$). $\square$

---

## 2. Core Self-Contained Lemmas

The central technical obstacle to lifting block-restriction oracle constructions from $\mathrm{PH}$ to $\mathrm{UPH}$ is that standard Håstad block restrictions leave a binomial number of `*` (or witness) variables per block, violating $\exists!$ / $\forall!$ unambiguity, while conditioning Håstad's induction on an auxiliary forcing event $F$ fails for single-witness block restrictions $R_{q, \mathcal{B}}^{\mathrm{U}\pm}$ (see [probe_ru_switching.py](file:///Users/kolinhuang/Documents/open-math/targets/spakowski-cs0702047-uph-simple-immune-oracle/notes/probe_ru_switching.py)). We overcome this completely with a self-contained **unconditioned** Razborov encoding proof (**Lemma 2.1**) that maps `* -> 1` blocks into an auxiliary all-`1` space of size $\binom{K}{r_1}$ and requires **only $K \le M$** (enforced at every round by top-down exponentially growing fan-ins $b_r = 3^{r-1} t_j^3$ and deterministic block trimming).

### 2.1 Lemma 2.1: Unconditioned Single-Witness Block Switching Lemma

Let $V = \bigsqcup_{b=1}^K B_b$ be a finite set of Boolean variables partitioned into $K$ disjoint blocks $B_1, \dots, B_K$ of uniform size $|B_b| = M \ge 1$, and let $q \in (0, 1/2]$.

Define the **positive single-witness block restriction distribution** $\rho \sim R_{q, \mathcal{B}}^{\mathrm{U}+}$ as follows: independently for each block $b \in \{1, \dots, K\}$,
1. Sample a single special coordinate $v_b^* \sim \mathrm{Unif}(B_b)$ (probability $1/M$ each);
2. Independently sample $s_b \in \{*, 0\}$ with $\Pr[s_b = *] = q$ and $\Pr[s_b = 0] = 1 - q$;
3. Set $\rho(v_b^*) := s_b$, and set $\rho(v) := 1$ for all $v \in B_b \setminus \{v_b^*\}$.

Note that every $\rho \in \mathcal{R} := \mathrm{supp}(R_{q, \mathcal{B}}^{\mathrm{U}+})$ has a **unique** non-`1` coordinate $v_b^* \in B_b$ in each block $b$, so $\rho$ is bijectively identified with $((v_1^*, s_1), \dots, (v_K^*, s_K)) \in \prod_{b=1}^K (B_b \times \{*, 0\})$. The block projection $\pi(\rho)$ simply relabels each surviving star variable $v_b^*$ (where $s_b = *$) as the fresh block variable $y_b$. Symmetrically, the **negative single-witness block restriction distribution** $R_{q, \mathcal{B}}^{\mathrm{U}-}$ swaps $0 \leftrightarrow 1$ ($s_b \in \{*, 1\}$ with $\Pr[s_b = *] = q$, $\rho(v_b^*) = s_b$, and $\rho(v) = 0$ for all $v \in B_b \setminus \{v_b^*\}$).

For any Boolean function $f$, let $\mathrm{DT}(f)$ denote its minimum deterministic decision-tree depth ($\mathrm{DT}(0) = \mathrm{DT}(1) = 0$).

**Lemma 2.1 (Unconditioned Single-Witness Block Switching Lemma).** *Let $V = \bigsqcup_{b=1}^K B_b$ with $|B_b| = M$ for every $b \in \{1, \dots, K\}$, and assume **$K \le M$**. Then for every $q \in (0, 1/2]$, every integers $t \ge 1$ and $s \ge 1$, every $t$-CNF (or $t$-DNF) $G$ on $V$, and both signs $\sigma \in \{+, -\}$:*
$$\Pr_{\rho \sim R_{q, \mathcal{B}}^{\mathrm{U}\sigma}}\!\big[\,\mathrm{DT}(G|_{\pi(\rho)}) \ge s\,\big] \;\le\; \frac{3}{4} \left(\frac{4 q t}{1 - q}\right)^s \;\le\; (8 q t)^s.$$

*Proof.* First observe the two symmetries: negating $G$ swaps $t$-CNFs and $t$-DNFs while leaving $\mathrm{DT}(G|_{\pi(\rho)}) = \mathrm{DT}(\neg G|_{\pi(\rho)})$ unchanged, and flipping all input variables $v \mapsto \neg v$ swaps $R_{q, \mathcal{B}}^{\mathrm{U}+}$ and $R_{q, \mathcal{B}}^{\mathrm{U}-}$ while preserving $t$-CNFs and decision-tree depth. Thus it suffices to prove the bound for a $t$-CNF $G = C_1 \land C_2 \land \dots \land C_m$ under $\rho \sim R_{q, \mathcal{B}}^{\mathrm{U}+}$. Without loss of generality, drop any tautological clause containing both $+v$ and $\neg v$; if any clause is empty then $G \equiv 0$ has $\mathrm{DT} = 0 < s$ and the bound is trivial.

**Step 1: Canonical Decision Tree $\mathrm{CDT}(G, \rho)$ and Truncated Long Path.**
For each $\rho \in \mathcal{R}$, define the canonical decision tree $\mathrm{CDT}(G, \rho)$ over the surviving block variables $\{y_b : s_b = *\}$ recursively as follows. Maintaining the partial assignment $\beta$ of previously queried block variables (identified with their underlying star coordinates $v_b^*$, producing $\rho \circ \beta$ on $V$):
- Let $C_i$ be the **first** clause of $G$ ($1 \le i \le m$) not satisfied by $\rho \circ \beta$.
- If no such clause exists, output leaf `1`. If $C_i$ is falsified by $\rho \circ \beta$, output leaf `0`.
- Otherwise, let $U \subseteq C_i$ be the nonempty set of unassigned (`*`) literals of $C_i$ under $\rho \circ \beta$. Because each block $B_b$ has at most one `*`-variable ($v_b^*$) under $\rho$ and $C_i$ contains no complementary pair $(+v, \neg v)$, **distinct literals in $U$ lie in distinct unqueried `*`-blocks**. Ordered by their fixed positions inside $C_i$, let $U = (\lambda_1, \dots, \lambda_r)$ on distinct blocks $b_1, \dots, b_r$. Query $y_{b_1}, \dots, y_{b_r}$ in order (forming a complete binary subtree of depth $r$ with branches ordered lexicographically, `0` before `1`), and recurse on each branch.

Clearly $\mathrm{CDT}(G, \rho)$ computes $G|_{\pi(\rho)}$, so $\mathrm{DT}(G|_{\pi(\rho)}) \ge s \implies \mathrm{depth}(\mathrm{CDT}(G, \rho)) \ge s$. Let $\mathcal{B} := \{\rho \in \mathcal{R} : \mathrm{depth}(\mathrm{CDT}(G, \rho)) \ge s\}$. For each $\rho \in \mathcal{B}$, let $\pi$ be the lexicographically first root-to-leaf path of length $\ge s$ in $\mathrm{CDT}(G, \rho)$, truncated to its **first $s$ queried variables**. This decomposes $\pi$ into rounds $j = 1, 2, \dots, R$ querying clauses $C_{i_1}, \dots, C_{i_R}$ with literal subsets $L_j \subseteq U_j$ where:
- $L_j = U_j$ ($r_j := |L_j| \ge 1$) for $1 \le j < R$, and $L_R$ consists of the first $r_R := s - \sum_{j=1}^{R-1} r_j \ge 1$ literals of $U_R$ (so $\sum_{j=1}^R r_j = s$);
- the block sets $Q_j := \{b \in [K] : B_b \text{ contains a literal of } L_j\}$ are pairwise disjoint (each block is queried at most once along $\pi$);
- $\beta_j : Q_j \to \{0, 1\}$ denotes the branch assignment along $\pi$ on $Q_j$.

**Step 2: Auxiliary-All-`1` Encoding $\Phi(\rho) = (\rho', \mathrm{aux})$.**
For each $\rho \in \mathcal{B}$, define a modified $K$-block configuration $\rho'$ by starting from $\rho$ and modifying only the $s$ blocks in $Q := \bigsqcup_{j=1}^R Q_j$: for each $j \in \{1, \dots, R\}$ and each literal $\lambda \in L_j$ (on block $b \in Q_j$ with star coordinate $a = v_b^*$):
- If $\lambda = +v_{b, a}$ (needs $v_{b, a} = 0$ to falsify $C_{i_j}$): replace block $b$ by $(a, 0)$ (so $\rho'(v_{b, a}) = 0$, and $\rho'(z) = 1$ for $z \in B_b \setminus \{a\}$).
- If $\lambda = \neg v_{b, a}$ (needs $v_{b, a} = 1$ to falsify $C_{i_j}$): replace block $b$ by the **all-`1` block** $\mathbf{1}_{B_b}$ (setting $\rho'(z) = 1$ for all $z \in B_b$).

Let $T_0(\rho) \subseteq Q$ be the blocks modified via $(a, *) \mapsto (a, 0)$ and $T_1(\rho) \subseteq Q$ be the blocks modified via $(a, *) \mapsto \mathbf{1}_{B_b}$, with $r_1 := |T_1(\rho)| \in \{0, \dots, s\}$ and $r_0 := |T_0(\rho)| = s - r_1$. Notice that since $\rho \in \mathcal{R}$ had zero all-`1` blocks, $T_1(\rho)$ equals **precisely** the set $T_1(\rho') := \{b \in [K] : \rho'|_{B_b} = \mathbf{1}_{B_b}\}$ of all-`1` blocks in $\rho'$. Thus $\rho' \in \mathcal{R}^{(r_1)}$, the set of all $K$-block configurations having exactly $r_1$ all-`1` blocks and $K - r_1$ blocks in $B_b \times \{*, 0\}$.

Define the auxiliary string $\mathrm{aux} \in \big(\{1, \dots, t\} \times \{0, 1\} \times \{0, 1\}\big)^{s - 1} \times \{1, \dots, t\}$ by flattening the $s$ literals of $L_1, \dots, L_R$ in order as $\lambda^{(1)}, \dots, \lambda^{(s)}$:
- For each step $p \in \{1, \dots, s - 1\}$ (lying in round $j$): record $(\mathrm{idx}_p, \mathrm{end}_p, \mathrm{beta}_p)$, where $\mathrm{idx}_p \in \{1, \dots, t\}$ is the position of $\lambda^{(p)}$ inside $C_{i_j}$, $\mathrm{end}_p \in \{0, 1\}$ indicates whether $\lambda^{(p)}$ is the final literal of $L_j$, and $\mathrm{beta}_p \in \{0, 1\}$ is the branch bit $\beta_j(b_p)$.
- For the final step $p = s$: record only $\mathrm{idx}_s \in \{1, \dots, t\}$.

The total number of possible $\mathrm{aux}$ tuples is exactly:
$$|\mathcal{A}| \;=\; (4 t)^{s - 1} \cdot t \;=\; \frac{1}{4} (4 t)^s.$$

**Step 3: Exact Decoding (Injectivity of $\Phi$).**
We show that given $(\rho', \mathrm{aux}) = \Phi(\rho)$, the original restriction $\rho$ is uniquely reconstructed! Maintain a working restriction $\rho'_0 := \rho'$. At the start of round $j \in \{1, \dots, R\}$, suppose inductively the decoder has already recovered $\{(b, v_b^*) : b \in \bigcup_{u=1}^{j-1} Q_u\}$ and holds the hybrid restriction $\rho'_{j-1}$ equal to:
- $(\rho \circ \beta_1 \circ \dots \circ \beta_{j-1})|_{B_b}$ on every previously decoded block $b \in \bigcup_{u=1}^{j-1} Q_u$;
- $\rho'|_{B_b}$ on every block $b \in \bigcup_{u=j}^R Q_u$;
- $\rho|_{B_b}$ on every untouched block $b \notin Q$.

*Claim:* $C_{i_j}$ is the **unique first clause of $G$ not satisfied by $\rho'_{j-1}$**.
- **Every earlier clause $C_\ell$ ($\ell < i_j$) is satisfied by $\rho'_{j-1}$:** By definition of $\mathrm{CDT}(G, \rho)$ at round $j$, $C_\ell$ is satisfied by $\rho \circ \beta_1 \circ \dots \circ \beta_{j-1}$, so some literal $\lambda^* \in C_\ell$ on a variable $v \in B_b$ evaluates to `True` under $\rho \circ \beta_1 \circ \dots \circ \beta_{j-1}$. If $b \in \bigcup_{u=1}^{j-1} Q_u$, then $\rho'_{j-1}|_{B_b} = (\rho \circ \beta_1 \circ \dots \circ \beta_{j-1})|_{B_b}$, so $\lambda^*$ stays `True`. If $b \notin \bigcup_{u=1}^{j-1} Q_u$, then $v$ cannot be a `*`-variable of $\rho$ (since $\lambda^*$ evaluated to `True`, not `*`); because $\rho'_{j-1}$ only modifies `*`-variables of $\rho$ on $\bigcup_{u=j}^R Q_u$ and never changes any non-star variable of $\rho$, $\rho'_{j-1}(v) = \rho(v)$, so $\lambda^*$ stays `True`.
- **$C_{i_j}$ is NOT satisfied by $\rho'_{j-1}$:** Under $\rho \circ \beta_1 \circ \dots \circ \beta_{j-1}$, every literal $\lambda \in C_{i_j}$ evaluated either to `False` or to `*`. Every literal that evaluated to `False` stays `False` under $\rho'_{j-1}$ by the exact same case split (blocks in $\bigcup_{u=1}^{j-1} Q_u$ match $\rho \circ \beta_1 \circ \dots \circ \beta_{j-1}$; non-star variables outside $\bigcup_{u=1}^{j-1} Q_u$ are untouched). Every `*`-literal $\lambda \in L_j$ was explicitly assigned its falsifying value in $\rho'$, hence evaluates to `False` under $\rho'_{j-1}$. Finally, if $j = R$ and $\lambda \in U_R \setminus L_R$ is an unqueried `*`-literal of the truncated final clause, its block lies outside $Q$ (since $R$ is the final round), so it remains `*` under $\rho'_{R-1}$. Thus no literal of $C_{i_j}$ evaluates to `True` under $\rho'_{j-1}$.

Therefore the decoder scans $C_1, \dots, C_m$ once at the start of round $j$ to recover $C_{i_j}$ uniquely. It then reads all steps $p$ of round $j$ (until $\mathrm{end}_p = 1$ or $p = s$): each $\mathrm{idx}_p$ identifies a literal $+v_{b_p, a_p}$ or $\neg v_{b_p, a_p}$ in $C_{i_j}$, which **explicitly names both the block $b_p$ and the exact star coordinate $a_p = v_{b_p}^* \in B_{b_p}$** (even when block $b_p$ was turned into $\mathbf{1}_{B_{b_p}}$!). At the end of round $j$ (if $p < s$), the decoder overwrites each block $b_p$ of round $j$ with $v_{b_p, a_p} \mapsto \mathrm{beta}_p$ (and $z \mapsto 1$ for $z \in B_{b_p} \setminus \{a_p\}$) to form $\rho'_j$ and advances to round $j + 1$. After step $p = s$, all $s$ pairs $(b_1, a_1), \dots, (b_s, a_s)$ have been recovered; resetting each $B_{b_p}$ in the original $\rho'$ back to $(a_p, *)$ recovers $\rho$ uniquely. Thus $\Phi$ is injective.

**Step 4: Exact Probability Ratio and Counting Bound.**
Partition $\mathcal{B}$ into $\mathcal{B}(\mathrm{aux}, r_1) := \{\rho \in \mathcal{B} : \Phi(\rho) = (\rho', \mathrm{aux}) \text{ with } |T_1(\rho')| = r_1\}$ for $\mathrm{aux} \in \mathcal{A}$ and $r_1 \in \{0, \dots, s\}$. For every $\rho \in \mathcal{B}(\mathrm{aux}, r_1)$ with image $\rho' \in \mathcal{R}^{(r_1)}$, compare $\Pr_{\mathcal{R}}[\rho]$ block-by-block with $\prod_{b \notin T_1(\rho')} \Pr_{\mathcal{R}_b}[\rho'|_{B_b}]$:
- for $b \notin T_0(\rho) \cup T_1(\rho)$: $\rho|_{B_b} = \rho'|_{B_b}$;
- for $b \in T_0(\rho)$ ($s - r_1$ blocks): $\Pr_{\mathcal{R}_b}[(a_b, *)] = \frac{q}{M} = \frac{q}{1 - q} \cdot \frac{1 - q}{M} = \frac{q}{1 - q} \Pr_{\mathcal{R}_b}[(a_b, 0)]$;
- for $b \in T_1(\rho) = T_1(\rho')$ ($r_1$ blocks): $\Pr_{\mathcal{R}_b}[(a_b, *)] = \frac{q}{M}$.

Multiplying over all $b \in \{1, \dots, K\}$ yields the exact identity:
$$\Pr_{\mathcal{R}}[\rho] \;=\; \left(\frac{q}{M}\right)^{r_1} \left(\frac{q}{1 - q}\right)^{s - r_1} \prod_{b \notin T_1(\rho')} \Pr_{\mathcal{R}_b}[\rho'|_{B_b}].$$
By injectivity of $\rho \mapsto \rho'$ on $\mathcal{B}(\mathrm{aux}, r_1)$ into $\mathcal{R}^{(r_1)}$, grouping the sum over $\rho' \in \mathcal{R}^{(r_1)}$ by the $r_1$-element subset $T_1 = T_1(\rho') \subseteq [K]$ (for each fixed $T_1$, the remaining $K - r_1$ independent block probabilities sum to $1$):
$$\sum_{\rho \in \mathcal{B}(\mathrm{aux}, r_1)} \Pr_{\mathcal{R}}[\rho] \;\le\; \left(\frac{q}{M}\right)^{r_1} \left(\frac{q}{1 - q}\right)^{s - r_1} \sum_{\substack{T_1 \subseteq [K] \\ |T_1| = r_1}} \sum_{\rho'|_{[K] \setminus T_1}} \prod_{b \notin T_1} \Pr_{\mathcal{R}_b}[\rho'|_{B_b}] \;=\; \binom{K}{r_1} \left(\frac{q}{M}\right)^{r_1} \left(\frac{q}{1 - q}\right)^{s - r_1}.$$
Now sum over $r_1 = 0, \dots, s$. Using $\binom{K}{r_1} \le \frac{K^{r_1}}{r_1!}$, **$K \le M$**, $1 - q < 1$, and $\sum_{r_1 = 0}^s \frac{1}{r_1!} \le 1 + 1 + \sum_{r_1 = 2}^\infty 2^{-(r_1 - 1)} = 3$:
$$\sum_{r_1 = 0}^s \sum_{\rho \in \mathcal{B}(\mathrm{aux}, r_1)} \Pr_{\mathcal{R}}[\rho] \;\le\; \sum_{r_1 = 0}^s \frac{1}{r_1!} \left(\frac{K}{M}\right)^{r_1} q^{r_1} \left(\frac{q}{1 - q}\right)^{s - r_1} \;\le\; \left(\frac{q}{1 - q}\right)^s \sum_{r_1 = 0}^s \frac{1}{r_1!} \;\le\; 3 \left(\frac{q}{1 - q}\right)^s.$$
Finally, summing over all $|\mathcal{A}| = \frac{1}{4}(4t)^s$ tuples $\mathrm{aux} \in \mathcal{A}$ gives:
$$\Pr_{\rho \sim R_{q, \mathcal{B}}^{\mathrm{U}+}}\!\big[\,\mathrm{DT}(G|_{\pi(\rho)}) \ge s\,\big] \;\le\; \Pr_{\mathcal{R}}[\mathcal{B}] \;\le\; \frac{1}{4}(4t)^s \cdot 3 \left(\frac{q}{1 - q}\right)^s \;=\; \frac{3}{4} \left(\frac{4 q t}{1 - q}\right)^s \;\le\; (8 q t)^s,$$
where the last inequality uses $1 - q \ge 1/2$ for $q \in (0, 1/2]$. $\square$

---

### 2.2 Lemma 2.2: Simultaneous One-Sided Bounds on $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$

For any integer $m \ge 1$, let $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$ denote the probability distribution on $\{0, 1\}^m$ outputting $u = 0^m$ with probability $1/2$, and outputting a uniformly random unit vector $u = e_{\ell^*}$ ($\ell^* \sim \mathrm{Unif}(\{1, \dots, m\})$) with probability $1/2$.

**Lemma 2.2.** *Let $1 \le t \le m/2$ and $u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$.*
1. *For every $t$-DNF $C : \{0, 1\}^m \to \{0, 1\}$,*
   $$\Pr_u\!\big[C(u) = 1 \;\land\; \mathrm{OR}_m(u) = 0\big] \;\le\; \frac{1}{1 - t/m} \cdot \Pr_u\!\big[C(u) = 1 \;\land\; \mathrm{OR}_m(u) = 1\big] \;\le\; 2 \cdot \Pr_u\!\big[C(u) = 1 \;\land\; \mathrm{OR}_m(u) = 1\big].$$
2. *For every finite family $\{D_x\}_{x \in \mathcal{X}}$ of $t$-CNFs on $\{0, 1\}^m$, defining $A(u) := \big[\exists x \in \mathcal{X},\; D_x(u) = 1\big]$,*
   $$\Pr_u\!\big[A(u) = 1 \;\land\; \mathrm{OR}_m(u) = 1\big] \;\le\; \Pr_u\!\big[A(u) = 1 \;\land\; \mathrm{OR}_m(u) = 0\big] \;+\; |\mathcal{X}| \cdot \frac{t}{2m}.$$

*Proof.*
1. If $C(0^m) = 0$, the LHS is $0$. If $C(0^m) = 1$ (LHS $= 1/2$), some conjunction term $T$ of width $w \le t$ satisfies $T(0^m) = 1$, hence contains only negative literals $\neg u_{i_1} \land \dots \land \neg u_{i_w}$. All $\ge m - t$ unit vectors $e_{\ell^*}$ with $\ell^* \notin \{i_1, \dots, i_w\}$ satisfy $T$, so $\Pr_u[C(u) = 1 \land \mathrm{OR}_m(u) = 1] \ge \frac{1}{2} \cdot \frac{m - t}{m} \ge \frac{1}{4}$.
2. If $A(0^m) = 1$, then $\Pr_u[A(u) = 1 \land \mathrm{OR}_m(u) = 0] = 1/2 \ge \Pr_u[A(u) = 1 \land \mathrm{OR}_m(u) = 1]$. Otherwise $D_x(0^m) = 0$ for every $x \in \mathcal{X}$; each $D_x$ has a clause $K_x$ of width $\le t$ falsified by $0^m$, hence containing only positive literals, so at most $t$ unit vectors $e_{\ell^*}$ satisfy $D_x$, giving $\Pr_u[D_x(u) = 1 \land \mathrm{OR}_m(u) = 1] \le \frac{t}{2m}$. Union-bounding over $x \in \mathcal{X}$ gives Part 2. $\square$

---

### 2.3 Lemma 2.3: Purely Rational Product-Supermartingale Elimination Lemma

**Lemma 2.3.** *Let $(\Omega', \mathcal{F}', \mathbb{P})$ be a probability space with filtration $\{\emptyset, \Omega'\} = \mathcal{G}_{-1} \subseteq \mathcal{G}_0 \subseteq \mathcal{G}_1 \subseteq \cdots$. Suppose that for every $m \ge 0$, $E_m, H_m \in \mathcal{G}_m$ are disjoint ($E_m \cap H_m = \emptyset$) and satisfy*
$$\mathbb{P}[E_m \mid \mathcal{G}_{m - 1}] \;\le\; 2 \cdot \mathbb{P}[H_m \mid \mathcal{G}_{m - 1}] \;+\; \varepsilon_m \qquad \text{almost surely},$$
*where $\varepsilon_m \ge 0$ are deterministic constants with $\sum_{m = 0}^\infty \varepsilon_m \le 1$. Then*
$$\mathbb{P}\!\left[\,\Big(\sum_{m = 0}^\infty \mathbf{1}_{E_m} = \infty\Big) \;\land\; \Big(\sum_{m = 0}^\infty \mathbf{1}_{H_m} = 0\Big)\,\right] \;=\; 0.$$

*Proof.* Define nonnegative $\mathcal{G}_{m-1}$-measurable random variables recursively by $Y_0 := 1$ and
$$Y_{m + 1} \;:=\; Y_m \cdot \frac{\mathbf{1}_{H_m^c} \cdot \left(1 + \frac{1}{2}\mathbf{1}_{E_m}\right)}{1 + \frac{1}{2}\varepsilon_m} \qquad (m \ge 0).$$
Because $E_m \cap H_m = \emptyset$, $\mathbf{1}_{H_m^c}\left(1 + \frac{1}{2}\mathbf{1}_{E_m}\right) = \mathbf{1}_{H_m^c} + \frac{1}{2}\mathbf{1}_{E_m}$. Letting $p_m := \mathbb{P}[E_m \mid \mathcal{G}_{m-1}]$ and $q_m := \mathbb{P}[H_m \mid \mathcal{G}_{m-1}]$, we have $p_m \le 2 q_m + \varepsilon_m$ a.s., so
$$\mathbb{E}[Y_{m + 1} \mid \mathcal{G}_{m - 1}] \;=\; Y_m \cdot \frac{(1 - q_m) + \frac{1}{2} p_m}{1 + \frac{1}{2}\varepsilon_m} \;\le\; Y_m \qquad \text{a.s.},$$
giving $\mathbb{E}[Y_M] \le 1$ for every $M \ge 0$. Moreover, $1 + \frac{1}{2}\varepsilon_m \le (1 - \frac{1}{2}\varepsilon_m)^{-1}$ and $\prod_{m=0}^{M-1}(1 - \frac{1}{2}\varepsilon_m) \ge 1 - \frac{1}{2}\sum_{m=0}^{M-1}\varepsilon_m \ge \frac{1}{2}$ yield $\prod_{m=0}^{M-1}(1 + \frac{1}{2}\varepsilon_m) \le 2$ for every $M \ge 1$. On $\mathcal{B}_{M, T} := \{\sum_{m=0}^{M-1}\mathbf{1}_{E_m} \ge T \land \sum_{m=0}^{M-1}\mathbf{1}_{H_m} = 0\}$, $Y_M \ge \frac{1}{2}(3/2)^T$, so Markov's inequality gives $\mathbb{P}[\mathcal{B}_{M, T}] \le 2 (2/3)^T$. Consider the monotone increasing sequence of sub-events
$$\mathcal{A}_{M, T} \;:=\; \Big\{\sum_{m=0}^{M-1}\mathbf{1}_{E_m} \ge T \;\land\; \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\Big\} \;\subseteq\; \mathcal{B}_{M, T} \qquad (M \ge 1).$$
Then $\mathcal{A}_{1, T} \subseteq \mathcal{A}_{2, T} \subseteq \cdots$ with $\mathbb{P}[\mathcal{A}_{M, T}] \le \mathbb{P}[\mathcal{B}_{M, T}] \le 2(2/3)^T$, and $\bigcup_{M=1}^\infty \mathcal{A}_{M, T} = \{\sum_{m=0}^\infty \mathbf{1}_{E_m} \ge T \land \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\}$. By continuity of probability from below applied to $\{\mathcal{A}_{M, T}\}_{M \ge 1}$,
$$\mathbb{P}\!\left[\,\Big(\sum_{m=0}^\infty \mathbf{1}_{E_m} = \infty\Big) \;\land\; \Big(\sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\Big)\,\right] \;\le\; \lim_{M \to \infty} \mathbb{P}[\mathcal{A}_{M, T}] \;\le\; 2 \left(\frac{2}{3}\right)^T$$
for every $T \ge 1$; letting $T \to \infty$ gives $0$. $\square$

---

## 3. Unambiguous Alternating Tree Distribution $\mu$ and Correlation Bounds

### 3.1 Squaring Bands, Exponentially Growing Fan-Ins, and Default Trees

Define the squaring length sequence $t_j := 2^{2^j}$ for $j \ge 0$ ($t_0 = 2, t_1 = 4, t_2 = 16, t_3 = 256, \dots$; $t_{j+1} = t_j^2$). Every string $x \in \Sigma^*$ with $|x| \ge 2$ falls into a unique band $j(x) \ge 0$ satisfying $t_{j(x)} \le |x| < t_{j(x)}^2$. Write $\mathcal{X}_j := \{x \in \Sigma^* : t_j \le |x| < t_j^2\}$ (note $|\mathcal{X}_j| < 2^{t_j^2 + 1}$).

For each integer $k \ge 1$ and band index $j \ge 0$, write $n := t_j$ and $N := t_j^3$, and define **level-$r$ address bit-lengths** ($r = 1, \dots, k$, where $r = 1$ is the top/root quantifier and $r = k$ is the bottom quantifier):
$$b_r \;:=\; 3^{r - 1} N \;=\; 3^{r - 1} t_j^3, \qquad M_r \;:=\; 2^{b_r} \qquad (r = 1, \dots, k).$$
Define the **oracle block** $B(k, j) \subseteq \Sigma^*$ as the set of all strings
$$\mathrm{code}(k, j, y_1, \dots, y_k) \;:=\; 1^k \, 0 \, 1^j \, 0 \, y_1 \, y_2 \cdots y_k, \qquad (y_1, \dots, y_k) \in \{0, 1\}^{b_1} \times \dots \times \{0, 1\}^{b_k}.$$

**Fact 3.1 (Disjointness and Exact Length Bounds).**
1. The blocks $\{B(k, j) : k \ge 1,\, j \ge 0\}$ are pairwise disjoint, and $\mathrm{code}(k, j, y_1, \dots, y_k)$ uniquely determines $(k, j, y_1, \dots, y_k)$.
2. Every string $z \in B(k, j)$ has length
   $$t_j^3 \;<\; |z| \;=\; k + j + 2 + \frac{3^k - 1}{2} t_j^3 \;\le\; 3^k t_j^3 \qquad (\forall k \ge 1,\, j \ge 0),$$
   since $\sum_{r=1}^k b_r = \frac{3^k - 1}{2} t_j^3 \ge t_j^3$ and $k + j + 2 \le k + t_j \le \frac{3^k + 1}{2} t_j^3$ (as $t_j = 2^{2^j} \ge \max(2, j + 2)$ and $t_j^3 \ge 8$).

**Deterministic Unambiguous Default Trees $Z_{\mathrm{val}, \tau}^{(d)}$.** For any depth $d \ge 0$, fan-in sequence $(L_1, \dots, L_d)$ of positive integers, root gate type $\tau \in \{\bigvee, \bigwedge\}$, and target root value $\mathrm{val} \in \{0, 1\}$, define a deterministic leaf assignment $Z_{\mathrm{val}, \tau}^{(d)}$ on $\prod_{u=1}^d \{0, \dots, L_u - 1\}$ recursively:
- Base $d = 0$: the constant bit $\mathrm{val} \in \{0, 1\}$.
- Step $d \ge 1$ with $\tau = \bigvee$ (children of type $\bigwedge$):
  - if $\mathrm{val} = 0$, assign every child $y \in \{0, \dots, L_1 - 1\}$ the subtree $Z_{0, \bigwedge}^{(d-1)}$;
  - if $\mathrm{val} = 1$, assign child $0$ the subtree $Z_{1, \bigwedge}^{(d-1)}$ and every child $y \neq 0$ the subtree $Z_{0, \bigwedge}^{(d-1)}$.
- Step $d \ge 1$ with $\tau = \bigwedge$ (children of type $\bigvee$):
  - if $\mathrm{val} = 1$, assign every child $y \in \{0, \dots, L_1 - 1\}$ the subtree $Z_{1, \bigvee}^{(d-1)}$;
  - if $\mathrm{val} = 0$, assign child $0$ the subtree $Z_{0, \bigvee}^{(d-1)}$ and every child $y \neq 0$ the subtree $Z_{1, \bigvee}^{(d-1)}$.

By trivial induction on $d$, $Z_{\mathrm{val}, \tau}^{(d)}$ evaluates to $\mathrm{val}$ at the root **and** every internal gate in the entire tree satisfies exact at-most-one-witness unambiguity (at most one `1`-child at every $\bigvee$-gate; at most one `0`-child at every $\bigwedge$-gate).

---

### 3.2 Definition of the Product Measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k, j}$ and Tree-Wide Unambiguity

Fix every string outside $\bigcup_{k \ge 1, j \ge 0} B(k, j)$ to lie outside $A$ (bit `0`). For each $k \ge 1$ and $j \ge 0$, consider the complete depth-$k$ alternating tree $F_k^{(j)}$ on $B(k, j)$ whose level-$r$ gates ($r = 1, \dots, k$) have fan-in $M_r = 2^{b_r}$ and gate type $\tau_r = \bigvee$ if $r$ is odd and $\tau_r = \bigwedge$ if $r$ is even:
$$F_k^{(j)}(A) \;:=\; \exists y_1 \in \{0, 1\}^{b_1} \;\forall y_2 \in \{0, 1\}^{b_2} \;\cdots\; Q_k y_k \in \{0, 1\}^{b_k} \;\Big[ \mathrm{code}(k, j, y_1, \dots, y_k) \in A \Big],$$
where $Q_k = \exists$ ($k$ odd) or $\forall$ ($k$ even). Define the language
$$S_k^A \;:=\; \Big\{x \in \Sigma^* : |x| \ge 2 \;\land\; F_k^{(j(x))}(A) = 1\Big\}.$$

Define the distribution $\mathcal{D}_{k, j}$ on $\{0, 1\}^{B(k, j)}$ (writing $n = t_j$, $N = t_j^3$) as follows:
- **If $k = 1$ (any $j \ge 0$):** $B(1, j)$ has $M_1 = 2^N$ leaves; sample $Z \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(M_1)$ directly.
- **If $k \ge 2$ and $j = 0$:** Deterministically output the unambiguous default tree $Z_{0, \bigvee}^{(k)}$ on $B(k, 0)$.
- **If $k \ge 2$ and $j \ge 1$:** Since $n = t_j \ge 4$, $N = n^3 \ge 64$ is divisible by $4$. Set the exact power-of-two parameters:
  $$q \;:=\; 2^{-N / 4}, \qquad \bar{M}_k \;:=\; M_k \;=\; 2^{b_k}, \qquad \bar{M}_r \;:=\; \frac{1}{2} q M_r \;=\; 2^{b_r - N / 4 - 1} \quad (1 \le r \le k - 1).$$
  Starting from $F^{(0)} := F_k^{(j)}$ on $V^{(0)} := B(k, j)$, execute $k - 1$ sequential rounds $s = 1, 2, \dots, k - 1$ (where round $s$ collapses level $r := k + 1 - s \in \{k, k - 1, \dots, 2\}$):
  1. At the start of round $s$ (assuming $\mathcal{E}_1 \cap \dots \cap \mathcal{E}_{s-1}$ holds), the current active variables $V^{(s-1)}$ are partitioned into $K_r := \prod_{u=1}^{r-1} M_u = 2^{\frac{3^{r-1} - 1}{2} N}$ disjoint level-$r$ blocks $\mathcal{B}^{(s)}$, each of **exact uniform size $\bar{M}_r$**.
  2. Set $\sigma_s := +$ if $\tau_r = \bigwedge$ ($r$ even) and $\sigma_s := -$ if $\tau_r = \bigvee$ ($r$ odd). Sample $\rho_s \sim R_{q, \mathcal{B}^{(s)}}^{\mathrm{U}\sigma_s}$ independently of $(\rho_1, \dots, \rho_{s-1})$ and apply the block projection $\pi(\rho_s)$ (renaming each surviving single star $v_B^*$ of block $B$ with $s_B = *$ to $y_B$).
  3. Define the **round-$s$ good event $\mathcal{E}_s$** to hold iff every parent gate $u$ at level $r - 1$ (which has $M_{r-1}$ child blocks in $\mathcal{B}^{(s)}$) has at least $\bar{M}_{r-1} = \frac{1}{2} q M_{r-1}$ child blocks receiving $s_B = *$.
  4. **If $\mathcal{E}_s$ fails:** Abort immediately and deterministically output the unambiguous default tree $Z_{0, \bigvee}^{(k)}$ on the entire block $B(k, j)$.
  5. **If $\mathcal{E}_s$ holds (Deterministic Trimming $\tau_s$):** For each parent gate $u$ at level $r - 1$, keep the lexicographically first $\bar{M}_{r-1}$ surviving `*`-children $y_B$ active, and set every excess surviving `*`-child $y_B$ to the **neutral identity constant** of gate type $\tau_{r-1}$ (`0` if $\tau_{r-1} = \bigvee$, `1` if $\tau_{r-1} = \bigwedge$). This defines the deterministic substitution $\tau_s$ (depending solely on $\rho_s$), yielding the uniform-block active variable set $V^{(s)}$ of exact block size $\bar{M}_{r-1}$ per level-$(r-1)$ gate.
- **Final step (if $\mathcal{E}_{\mathrm{good}} := \bigcap_{s=1}^{k-1} \mathcal{E}_s$ holds):** After round $k - 1$ (which collapses level $2$, $\bigwedge$, using $R^{\mathrm{U}+}$ and trims level $1$ to $\bar{M}_1 = 2^{\frac{3}{4} N - 1}$ active variables $u_1, \dots, u_{\bar{M}_1}$), $F^{(k - 1)} = \mathrm{OR}_{\bar{M}_1}(u_1, \dots, u_{\bar{M}_1})$. Sample $(u_1, \dots, u_{\bar{M}_1}) \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(\bar{M}_1)$ independently of $(\rho_1, \dots, \rho_{k-1})$, and propagate back through $\tau_{k-1} \circ \pi(\rho_{k-1}) \circ \dots \circ \tau_1 \circ \pi(\rho_1)$ to determine every leaf of $B(k, j)$.

Let $\Omega := \prod_{k \ge 1, j \ge 0} \{0, 1\}^{B(k, j)}$ with product measure $\mu := \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k, j}$.

**Lemma 3.1 (Tree-Wide Unambiguity Invariant and Exact $\mathrm{AU}\Sigma_k^{p, A} / \mathrm{AU}\Pi_k^{p, A}$ Membership).** *For **every** oracle $A \in \mathrm{supp}(\mu)$ and **every** integer $k \ge 1$:*
1. *In every band $j \ge 0$, every internal node at every level $1, \dots, k$ of the complete depth-$k$ tree $F_k^{(j)}(A)$ (both live and dead branches) satisfies exact at-most-one-witness unambiguity (at most one `1`-child at every $\bigvee$-node; at most one `0`-child at every $\bigwedge$-node).*
2. *$S_k^A \in \mathrm{AU}\Sigma_k^{p, A} \subseteq \mathrm{U}\Sigma_k^{p, A}$ and $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A} \subseteq \mathrm{U}\Pi_k^{p, A}$.*

*Proof.*
1. For $k = 1$, $Z \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(M_1)$ has at most one `1`-leaf. For $k \ge 2$, on band $j = 0$ or whenever $\neg \mathcal{E}_{\mathrm{good}}$ occurs, $B(k, j)$ is assigned $Z_{0, \bigvee}^{(k)}$, which is everywhere unambiguous by Section 3.1. Assume now $k \ge 2$, $j \ge 1$, and $\mathcal{E}_{\mathrm{good}}$ holds. We verify by induction on $s = 0, 1, \dots, k - 1$ the invariant $\mathcal{I}(s)$:
   - *(a)* Every node $v$ at any collapsed level $r \in \{k - s + 1, \dots, k\}$ has at most one `*`-leaf in its underlying subtree of $B(k, j)$. If zero `*`-leaves remain, $v$ is fixed to a constant in $\{0, 1\}$ and every internal gate in $v$'s subtree (including $v$) already satisfies unambiguity. If one `*`-leaf remains (variable $y_v$), then for **both** substitutions $y_v \mapsto 0$ and $y_v \mapsto 1$, node $v$ evaluates identically to $y_v$ and every internal gate in $v$'s subtree (including $v$) satisfies unambiguity.
   - *(b)* Every node $w$ at level $k - s$ has exactly $\bar{M}_{k - s}$ active `*`-children and $M_{k - s} - \bar{M}_{k - s}$ constant children all fixed to the neutral constant of gate type $\tau_{k - s}$.

   Base $s = 0$ is immediate (leaves are single `*`-variables; every level-$k$ gate has $\bar{M}_k = M_k$ active `*`-children). For the step $s - 1 \to s$ collapsing level $r := k + 1 - s \ge 2$, suppose $\tau_r = \bigwedge$ (the $\tau_r = \bigvee$ case is identical with $0 \leftrightarrow 1$). By $\mathcal{I}(s - 1)$, each level-$r$ node $w$ has $\bar{M}_r$ active `*`-children (forming block $B_w^{(s)}$) and $M_r - \bar{M}_r$ constant `1`-children. Under $\rho_s \sim R_{q, \mathcal{B}^{(s)}}^{\mathrm{U}+}$, one active child $v_w^* \in B_w^{(s)}$ gets $s_w \in \{*, 0\}$ and all other $\bar{M}_r - 1$ active children get `1` (making each evaluate to `1` with its entire subtree unambiguous by $\mathcal{I}(s - 1)$(a)):
   - If $s_w = 0$: substituting $y_{v_w^*} \mapsto 0$ makes $v_w^*$ evaluate to `0` (subtree unambiguous), so $w$ has **exactly one** `0`-child ($v_w^*$) and $M_r - 1$ `1`-children — fixed to `0` (neutral for its parent level-$(r-1)$ $\bigvee$-gate!) and satisfying $\forall!$ unambiguously.
   - If $s_w = *$: $v_w^*$ remains the single `*`-leaf (variable $y_w := y_{v_w^*}$), and all other $M_r - 1$ children of $w$ are `1`. Under $y_w \mapsto 1$, $w$ has zero `0`-children and evaluates to `1`; under $y_w \mapsto 0$, $w$ has one `0`-child ($v_w^*$) and evaluates to `0`. Thus for both values of $y_w$, $w$ evaluates to $y_w$ with its entire subtree unambiguous.
   - On $\mathcal{E}_s$, deterministic trimming $\tau_s$ keeps the first $\bar{M}_{r-1}$ surviving `*`-children of each level-$(r-1)$ $\bigvee$-gate and sets every excess `*`-child $y_w \mapsto 0$, making each trimmed child evaluate to `0` (neutral for $\bigvee$) with its entire subtree unambiguous! Thus $\mathcal{I}(s)$ holds.

   At $s = k - 1$, the root $\bigvee$-gate has $\bar{M}_1$ active `*`-children and $M_1 - \bar{M}_1$ constant `0`-children; sampling $u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(\bar{M}_1)$ sets at most one active child to `1` and all others to `0`, making every subtree unambiguous by $\mathcal{I}(k - 1)$(a) and giving the root $\bigvee$-gate at most one `1`-child.

2. Fix $k \ge 1$ and $A \in \mathrm{supp}(\mu)$, fix a standard polynomial-time computable, polynomial-time invertible, length-nondecreasing pairing function $\langle u, v \rangle$ (satisfying $|\langle u, v \rangle| \ge \max(|u|, |v|)$), and define the fixed polynomial $p_k(m) := 3^{k - 1} m^3 + 1$. We verify $S_k^A \in \mathrm{AU}\Sigma_k^{p, A}$ literally via iterated application of `Definition \ref{def:unique-quantifiers}` using the witness-length polynomial $q_r(m) := p_k(m)$ at every level $r \in \{1, \dots, k\}$.

   Define nested tuples inductively by $w_0 := x$ and $w_r := \langle w_{r-1}, z_r \rangle$ for $r = 1, \dots, k$ where $z_r \in \Sigma^{p_k(|w_{r-1}|)}$. Note that on every valid $r$-tuple $w_r$, length-nondecreasingness gives $|w_r| \ge \dots \ge |w_0| = |x|$, so for $|x| \ge 2$ with $j = j(x)$ every witness length satisfies $|z_r| = p_k(|w_{r-1}|) \ge p_k(|x|) = 3^{k - 1} |x|^3 + 1 > 3^{r - 1} t_j^3 = b_r$ (and $|z_r| \le \mathrm{poly}_k(|x|)$ because $k$ is constant). For every $r \in \{0, 1, \dots, k\}$, call a string $w \in \Sigma^*$ a **valid level-$r$ tuple** if $w$ uniquely decodes as $w_r = \langle \cdots \langle x, z_1 \rangle \cdots, z_r \rangle$ with $|z_s| = p_k(|w_{s-1}|)$ for all $1 \le s \le r$; otherwise call $w$ **malformed at level $r$** (all $w \in \Sigma^*$ are valid at level $0$).

   Define the base language $L_k^A \subseteq \Sigma^*$ on any string $w \in \Sigma^*$ by peeling pairs recursively from the outside: set $w_k := w$, and for $s = k, k - 1, \dots, 1$, if $w_s$ decodes uniquely as $\langle u, z_s \rangle$ with $|z_s| = p_k(|u|)$, set $w_{s-1} := u$ and continue; otherwise stop immediately at $r^* := s \in \{1, \dots, k\}$. (If all $k$ peelings succeed, set $r^* := 0$ and $x := w_0$.) Thus $r^* \in \{0, 1, \dots, k\}$ is the **smallest** index such that $w$ peels backward from $k$ down to $r^*$ with valid witness lengths $|z_s| = p_k(|w_{s-1}|)$ for all $s \in \{r^* + 1, \dots, k\}$:
   - If $r^* \ge 1$ (so $w$ is not a valid level-$k$ tuple and $w_{r^*}$ fails to peel at level $r^*$): if $r^* = k$, output `0`; if $1 \le r^* < k$, output $Z_{0, \tau_{r^*+1}}^{(k - r^*)}(z_{r^*+1}, \dots, z_k)$ (using the unambiguous default tree on the exact witness spaces $\Sigma^{|z_{r^*+1}|} \times \dots \times \Sigma^{|z_k|}$, testing only whether each $z_s = 0^{|z_s|}$).
   - If $r^* = 0$ and $|x| < 2$: output $Z_{0, \bigvee}^{(k)}(z_1, \dots, z_k)$ on $\Sigma^{|z_1|} \times \dots \times \Sigma^{|z_k|}$.
   - If $r^* = 0$ and $|x| \ge 2$: compute $j = j(x)$, $t_j$, and $b_1, \dots, b_k$ in $O(|x|)$ time. Let $r_0 \in \{1, \dots, k\}$ be the smallest index (if any) for which the padding suffix $z_{r_0}[b_{r_0} : |z_{r_0}|]$ is not all zeros:
     - If no such $r_0$ exists, let $y_r := z_r[0 : b_r]$ ($r = 1, \dots, k$) and accept iff $\mathrm{code}(k, j, y_1, \dots, y_k) \in A$.
     - If such $r_0$ exists, accept iff $Z_{0, \bigwedge}^{(k - r_0)}(z_{r_0+1}, \dots, z_k) = 1$ (if $\tau_{r_0} = \bigvee$, i.e., $r_0$ odd) or $Z_{1, \bigvee}^{(k - r_0)}(z_{r_0+1}, \dots, z_k) = 1$ (if $\tau_{r_0} = \bigwedge$, i.e., $r_0$ even).

   Clearly $L_k^A \in \mathrm{P}^A$ (peeling up to $k$ pairings, checking witness lengths, testing zero suffixes, and issuing at most one oracle query of length $\le 3^k |x|^3 \le 3^k |w|^3$ all run in deterministic polynomial time in $|w|$). Define the intermediate languages $L_k^A, L_{k-1}^A, \dots, L_0^A$ upward by quantifying over $z_r \in \Sigma^{p_k(|w|)}$ with $\exists!$ (if $r$ is odd) or $\forall!$ (if $r$ is even):
   - On **any** string $w \in \Sigma^*$ at level $r \in \{1, \dots, k - 1\}$ that is malformed at level $r$, peeling from $w_k$ stops at some $r^* \in \{1, \dots, r\}$ (independent of $z_{r+1}, \dots, z_k$!), so the remaining quantifier levels $r + 1, \dots, k$ evaluate a sub-tree of the unambiguous default tree $Z_{0, \tau_{r^*+1}}^{(k - r^*)}$, which satisfies exact at-most-one-witness unambiguity at every level $r + 1, \dots, k$!
   - On **any** valid level-$r$ tuple $w_r = (x, z_1, \dots, z_r)$: if $|x| < 2$ or some earlier suffix $z_{r_0}[b_{r_0} : |z_{r_0}|]$ ($r_0 \le r$) is nonzero, the remaining levels evaluate an unambiguous default tree; otherwise, Part (1) combined with the neutrality of the padding defaults ensures exact at-most-one-witness unambiguity at every remaining level $r + 1, \dots, k$!
   - At the root ($r = 0$), $L_0^A = S_k^A$. Hence inductively $L_r^A \in \mathrm{AU}\Pi_{k - r}^{p, A}$ ($r$ odd) and $L_r^A \in \mathrm{AU}\Sigma_{k - r}^{p, A}$ ($r$ even), giving $S_k^A = L_0^A \in \mathrm{AU}\Sigma_k^{p, A} \subseteq \mathrm{U}\Sigma_k^{p, A}$, and complementing every level gives $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A} \subseteq \mathrm{U}\Pi_k^{p, A}$. $\square$

---

### 3.3 Lemma 3.2: Single-Band Correlation Lemma

For integers $k \ge 1$ and $c \ge 1$, define the explicit threshold
$$n_0(k, c) \;:=\; \max\big(12,\; 4(c + 2),\; 4k + 4\big).$$

**Lemma 3.2 (Single-Band Correlation Lemma).** *Fix integers $k \ge 1$ and $c \ge 1$, set $p(m) := m^c + c$, and fix any deterministic oracle TM $V$ clocked to run in at most $p(|x|)$ steps on input $(x, w_1, \dots, w_k)$ with $|w_1| = \dots = |w_k| = p(|x|)$. Define:*
$$M^A(x) := \exists w_1 \forall w_2 \cdots Q_k w_k \, V^A(x, w_1, \dots, w_k), \qquad N^A(x) := \forall w_1 \exists w_2 \cdots \overline{Q}_k w_k \, V^A(x, w_1, \dots, w_k)$$
*(all quantifiers over $\{0, 1\}^{p(|x|)}$). For any band $j \ge 1$ with $n = t_j \ge n_0(k, c)$, define the band events*
$$E_j^+ := \big\{\exists x \in \mathcal{X}_j,\, M^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 0\big\}, \qquad H_j^+ := \big\{\exists x \in \mathcal{X}_j,\, M^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 1\big\},$$
$$E_j^- := \big\{\exists x \in \mathcal{X}_j,\, N^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 1\big\}, \qquad H_j^- := \big\{\exists x \in \mathcal{X}_j,\, N^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 0\big\}.$$
*Then for **every** fixed assignment $\omega$ to all oracle blocks $A_{-B(k, j)}$ outside $B(k, j)$,*
$$\Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,E_j^+ \;\big|\; A_{-B(k, j)} = \omega\,\big] \;\le\; 2 \cdot \Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,H_j^+ \;\big|\; A_{-B(k, j)} = \omega\,\big] \;+\; 2^{-t_j^2}, \tag{C+}$$
$$\Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,E_j^- \;\big|\; A_{-B(k, j)} = \omega\,\big] \;\le\; \Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,H_j^- \;\big|\; A_{-B(k, j)} = \omega\,\big] \;+\; 2^{-t_j^2}. \tag{C-}$$
*Moreover, for every $k \ge 1$ and every $j \ge 1$ with $t_j \ge \max(12, 4k + 4)$, $\Pr_{Z \sim \mathcal{D}_{k, j}}[F_k^{(j)}(Z) = 1] \in \left[\frac{1}{2} - 2^{-t_j^3},\; \frac{1}{2} + 2^{-t_j^3}\right]$.*

*Proof.* Fix $\omega$ arbitrarily, and set $n := t_j \ge n_0(k, c)$, $N := n^3$, $w_0 := n^{2c} + c$, and $t := n^{2c + 2}$. For every $x \in \mathcal{X}_j$, $|x| < n^2$, so $p(|x|) \le w_0 \le t$.

**Step 1: Circuit translation.** For each $x \in \mathcal{X}_j$ and $(w_1, \dots, w_k) \in (\{0, 1\}^{p(|x|)})^k$, $V^{\omega, Z}(x, w_1, \dots, w_k)$ makes at most $w_0$ adaptive queries to $Z = B(k, j)$, hence is computed by a decision tree of depth $\le w_0$ over $Z$ (convertible to both a $w_0$-DNF and a $w_0$-CNF). Since Lemma 2.1 is independent of the number of clauses/terms in each $t$-CNF/$t$-DNF, merging a converted bottom decision tree into the gate above never increases gate counts at levels $2, \dots, k$:
- $\widetilde{M}(Z) := \bigvee_{x \in \mathcal{X}_j} M^{\omega, Z}(x)$: choose $w_0$-DNF ($k$ odd) or $w_0$-CNF ($k$ even) for $V$, merge into $Q_k$, and merge $\bigvee_{x \in \mathcal{X}_j}$ into $\exists w_1$. For $k = 1$, $\widetilde{M}$ is a $w_0$-DNF. For $k \ge 2$, $\widetilde{M}$ is a depth-$(k + 1)$ alternating circuit with top gate $\bigvee$, bottom width $\le w_0 \le t$, and at most $k \cdot 2^{n^2 + 1 + k w_0}$ gates across levels $2, \dots, k$.
- $\{N_x(Z) := N^{\omega, Z}(x)\}_{x \in \mathcal{X}_j}$: symmetrically, for $k = 1$ each $N_x$ is a $w_0$-CNF; for $k \ge 2$, each $N_x$ is a depth-$(k + 1)$ alternating circuit with top gate $\bigwedge$, bottom width $\le w_0 \le t$, and across all $x \in \mathcal{X}_j$ ($|\mathcal{X}_j| < 2^{n^2 + 1}$) there are at most $k \cdot 2^{n^2 + 1 + k w_0}$ gates in total across levels $2, \dots, k$.

**Step 2: Exact arithmetic bounds for $k \ge 2$ and $n \ge n_0(k, c)$.**
Note $N = n^3 \ge 1728$ (divisible by $4$) and $q = 2^{-N/4} < 1/2$.
1. *Block-count condition $K_r \le \bar{M}_r$ at every round $s = 1, \dots, k - 1$ ($r = k + 1 - s \in \{2, \dots, k\}$):*
   For $r = k$, $\log_2 K_k = \frac{3^{k-1} - 1}{2} N < 3^{k-1} N = \log_2 \bar{M}_k$. For $2 \le r \le k - 1$:
   $$\log_2 \bar{M}_r - \log_2 K_r \;=\; \left(3^{r - 1} - \frac{1}{4} - \frac{3^{r-1} - 1}{2}\right) N - 1 \;=\; \frac{2 \cdot 3^{r - 1} + 1}{4} N - 1 \;\ge\; \frac{7}{4} N - 1 \;>\; 0.$$
   Thus $K_r < \bar{M}_r$ holds identically at every round, satisfying the hypothesis of Lemma 2.1!
2. *Switching base bound:* Since $n \ge 4(c + 2) \ge 12$, $n^2 \ge 16(c + 2)$, so $N/8 = n^3 / 8 \ge (2c + 4)n > (2c + 2)n + 3 > (2c + 2)\log_2 n + \log_2 8$, giving $8 n^{2c + 2} < 2^{N / 8}$. Since $1 - q > 1/2$:
   $$\frac{4 q t}{1 - q} \;<\; 8 q t \;=\; 8 n^{2c + 2} \cdot 2^{-N / 4} \;<\; 2^{-N / 8}.$$
3. *Block-survival failure bound ($\Pr[\neg \mathcal{E}_{\mathrm{good}}]$):* At round $s \in \{1, \dots, k - 1\}$ (collapsing block level $r = k + 1 - s \in \{2, \dots, k\}$, whose parent gates lie at level $r_{\mathrm{par}} := k - s = r - 1 \in \{1, \dots, k - 1\}$), conditioned on any fixed $(\rho_1, \dots, \rho_{s-1}) \in \mathcal{E}_1 \cap \dots \cap \mathcal{E}_{s-1}$, each of the $K_{r_{\mathrm{par}}} = \prod_{u=1}^{r_{\mathrm{par}}-1} M_u = 2^{\frac{3^{r_{\mathrm{par}}-1} - 1}{2} N}$ parent gates at level $r_{\mathrm{par}}$ has $X \sim \mathrm{Bin}(M_{r_{\mathrm{par}}}, q)$ surviving `*`-children with mean $\mu_{r_{\mathrm{par}}} := q M_{r_{\mathrm{par}}} = 2^{(3^{r_{\mathrm{par}}-1} - 1/4)N}$. By Markov's inequality on $2^{-X}$:
   $$\Pr\!\left[X < \frac{\mu_{r_{\mathrm{par}}}}{2}\right] \;=\; \Pr\!\left[2^{-X} > 2^{-\mu_{r_{\mathrm{par}}} / 2}\right] \;\le\; 2^{\mu_{r_{\mathrm{par}}} / 2}\left(1 - \frac{q}{2}\right)^{M_{r_{\mathrm{par}}}} \;\le\; \left(\frac{2}{e}\right)^{\mu_{r_{\mathrm{par}}} / 2} \;<\; 2^{-\mu_{r_{\mathrm{par}}} / 8},$$
   where $(2/e)^{1/2} < 2^{-1/8} \iff 32 < e^4$ holds since $e > 5/2$ and $(5/2)^4 = 625/16 > 32$. Setting $A_{r_{\mathrm{par}}} := 3^{r_{\mathrm{par}}-1} N \ge N \ge 1728$, we have $(3^{r_{\mathrm{par}}-1} - 1/4) N - 3 = A_{r_{\mathrm{par}}} - N/4 - 3 \ge \frac{3}{4} A_{r_{\mathrm{par}}} - 3 > \frac{1}{2} A_{r_{\mathrm{par}}} \ge 864$. Since $2^y \ge 4y$ for all $y \ge 4$, $\mu_{r_{\mathrm{par}}} / 8 = 2^{(3^{r_{\mathrm{par}}-1} - 1/4) N - 3} \ge 2^{A_{r_{\mathrm{par}}} / 2} \ge 2 A_{r_{\mathrm{par}}}$. Meanwhile, since $n \ge \max(12, 4k + 4)$ gives $\log_2(4k) + 2 < 4k + 2 \le n + 2 < \frac{1}{2} N \le \frac{1}{2} A_{r_{\mathrm{par}}}$, we obtain
   $$\log_2 K_{r_{\mathrm{par}}} + N + 2 + \log_2(4k) \;=\; \frac{3^{r_{\mathrm{par}}-1} - 1}{2} N + N + 2 + \log_2(4k) \;<\; \frac{1}{2} A_{r_{\mathrm{par}}} + A_{r_{\mathrm{par}}} + \frac{1}{2} A_{r_{\mathrm{par}}} \;=\; 2 A_{r_{\mathrm{par}}} \;\le\; \frac{\mu_{r_{\mathrm{par}}}}{8}.$$
   Hence $K_{r_{\mathrm{par}}} \cdot 2^{-\mu_{r_{\mathrm{par}}} / 8} \le \frac{1}{4k} \cdot 2^{-N - 2}$ for each $r_{\mathrm{par}} \in \{1, \dots, k - 1\}$, and summing over $r_{\mathrm{par}} = 1, \dots, k - 1$ gives
   $$\Pr[\neg \mathcal{E}_{\mathrm{good}}] \;\le\; \sum_{r_{\mathrm{par}}=1}^{k-1} K_{r_{\mathrm{par}}} \cdot 2^{-\mu_{r_{\mathrm{par}}} / 8} \;<\; 2^{-N - 2}.$$
   In particular, since $\Pr[F_k^{(j)} = 1 \mid \mathcal{E}_{\mathrm{good}}] = 1/2$ and $F_k^{(j)} = 0$ on $\neg\mathcal{E}_{\mathrm{good}}$ ($Z_{0, \bigvee}^{(k)}$), $\Pr[F_k^{(j)}(Z) = 1] \in [\frac{1}{2} - 2^{-N}, \frac{1}{2} + 2^{-N}]$.
4. *Switching failure bound across $k - 1$ rounds:* At round $s \in \{1, \dots, k - 1\}$, conditioned on any fixed $(\rho_1, \dots, \rho_{s-1})$ for which $\mathcal{E}_1 \cap \dots \cap \mathcal{E}_{s-1}$ and all earlier switching steps succeeded, $\rho_s \sim R_{q, \mathcal{B}^{(s)}}^{\mathrm{U}\sigma_s}$ is completely fresh and unconditioned on the uniform-block partition $\mathcal{B}^{(s)}$ ($K_r < \bar{M}_r$), and every current bottom gate of $\widetilde{M}$ (resp. of every $N_x$) is a $t$-CNF or $t$-DNF. By Lemma 2.1, each such gate fails to simplify under $\pi(\rho_s)$ to a decision tree of depth $< t$ with probability at most $\frac{3}{4}(\frac{4qt}{1-q})^t < 2^{-Nt / 8} = 2^{-n^{2c+5}/8}$. Whenever all gates simplify to depth $< t$, applying the deterministic trimming substitution $\tau_s$ (which only fixes variables to constants, preserving or decreasing decision-tree depth $< t$) still leaves every bottom gate expressible as an opposite-type formula of width $< t$, which merges into the level above. Union-bounding over all $\le k \cdot 2^{n^2 + 1 + k w_0}$ gates across all $k - 1$ rounds yields total switching failure probability at most
   $$k \cdot 2^{n^2 + 1 + k w_0} \cdot 2^{-n^{2c + 5} / 8} \;\le\; 2^{-N - 2},$$
   because $n \ge \max(12, 4(c + 2), 4k + 4)$ gives $\frac{1}{8} n^{2c + 5} \ge 18 n^{2c + 3}$, whereas $\log_2(4k) + n^2 + 1 + N + k(n^{2c} + c) < 4 n^{2c + 3} < 18 n^{2c + 3}$.

**Step 3: Applying Lemma 2.2 on the good event.**
- **Case $k \ge 2$:** Let $\mathcal{G}_{\mathrm{all}}^+$ (resp. $\mathcal{G}_{\mathrm{all}}^-$) be the event on $(\rho_1, \dots, \rho_{k-1})$ that $\mathcal{E}_{\mathrm{good}}$ holds and every switching step succeeds for $\widetilde{M}$ (resp. all $\{N_x\}_{x \in \mathcal{X}_j}$). By Step 2, $\Pr[\neg \mathcal{G}_{\mathrm{all}}^\pm] \le 2^{-N - 2} + 2^{-N - 2} = 2^{-N - 1} \le 2^{-n^2 - 1}$. Conditioned on any $\vec{\rho} \in \mathcal{G}_{\mathrm{all}}^\pm$, $F_k^{(j)}$ has collapsed to $\mathrm{OR}_{\bar{M}_1}(u_1, \dots, u_{\bar{M}_1})$ with $\bar{M}_1 = 2^{\frac{3}{4} N - 1}$ and $u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(\bar{M}_1)$ independent of $\vec{\rho}$, with $t < \frac{1}{8} 2^{N/8} < \bar{M}_1 / 2$:
  - For $\Sigma_k$: $\widetilde{M}$ is a $t$-DNF on $u$, so Lemma 2.2(1) gives $\Pr_u[E_j^+ \mid \vec{\rho}] \le 2 \Pr_u[H_j^+ \mid \vec{\rho}]$; averaging over $\vec{\rho}$ yields $\Pr_Z[E_j^+] \le \Pr[\neg \mathcal{G}_{\mathrm{all}}^+] + 2 \Pr_Z[H_j^+] \le 2 \Pr_Z[H_j^+] + 2^{-n^2}$, proving (`C+`).
  - For $\Pi_k$: every $N_x$ ($x \in \mathcal{X}_j$) is a $t$-CNF on $u$, so Lemma 2.2(2) gives $\Pr_u[E_j^- \mid \vec{\rho}] \le \Pr_u[H_j^- \mid \vec{\rho}] + |\mathcal{X}_j| \cdot \frac{t}{2 \bar{M}_1}$. Since $|\mathcal{X}_j| \cdot \frac{t}{2 \bar{M}_1} < 2^{n^2 + 1 + N/8 - 3N/4} = 2^{n^2 + 1 - \frac{5}{8} n^3} \le 2^{-n^2 - 1}$ (as $16 n^2 + 16 \le 5 n^3$ for all $n \ge 4$), averaging over $\vec{\rho}$ yields $\Pr_Z[E_j^-] \le \Pr[\neg \mathcal{G}_{\mathrm{all}}^-] + \Pr_Z[H_j^-] + 2^{-n^2 - 1} \le \Pr_Z[H_j^-] + 2^{-n^2}$, proving (`C-`).
- **Case $k = 1$:** Directly $Z = u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(2^N)$, $\widetilde{M}$ is a $w_0$-DNF, each $N_x$ is a $w_0$-CNF, $w_0 \le t < 2^{N - 1}$, $|\mathcal{X}_j| \cdot \frac{w_0}{2 \cdot 2^N} < 2^{-n^2}$, and $\Pr[F_1^{(j)} = 1] = 1/2$, so Lemma 2.2 gives (`C+`) and (`C-`) directly. $\square$

---

## 4. Proof of Theorem 1

*Proof of Theorem 1.* Sample $A \sim \mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k, j}$. By Lemma 3.1(2), for **every** $A \in \mathrm{supp}(\mu)$ and every $k \ge 1$, we have $S_k^A \in \mathrm{AU}\Sigma_k^{p, A}$ and $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A}$. We show that each of the countably many bad events below has $\mu$-measure $0$:

1. **Both $S_k^A$ and $\overline{S_k^A}$ are infinite (for each $k \ge 1$):**
   For every $j \ge 1$ with $t_j \ge \max(12, 4k + 4)$, Lemma 3.2 gives $\Pr[F_k^{(j)}(A) = 1] \in [\frac{1}{4}, \frac{3}{4}]$ and $\Pr[F_k^{(j)}(A) = 0] \in [\frac{1}{4}, \frac{3}{4}]$. By mutual independence across bands $j$, for every $J$ with $t_J \ge \max(12, 4k + 4)$, $\Pr[\forall j \ge J,\, F_k^{(j)}(A) = 0] = \Pr[\forall j \ge J,\, F_k^{(j)}(A) = 1] = 0$. Taking the countable union over $J$ shows both $S_k^A$ and $\overline{S_k^A}$ are infinite $\mu$-almost surely.

2. **$\Sigma_k^{p, A}$-simplicity and $\Pi_k^{p, A}$-immunity of $S_k^A$ (and dually $\Pi_k^{p, A}$-simplicity and $\Sigma_k^{p, A}$-immunity of $\overline{S_k^A}$):**
   Fix $k \ge 1$, $c \ge 1$, and any deterministic oracle TM $V$ clocked to run in time $p(m) = m^c + c$, defining $M^A \in \Sigma_k^{p, A}$ and $N^A \in \Pi_k^{p, A}$ as in Lemma 3.2. Let $j_{\min} \ge 1$ be the least band index with $t_{j_{\min}} \ge n_0(k, c)$, and set the constant locality step
   $$D \;:=\; \lceil \log_2(c + 1) \rceil + 1 \;\ge\; 2.$$
   **Exact Locality Fact:** For every $j \ge 0$ and every $j' \ge j + D$, since $2^D \ge 2c + 2$ and $t_j \ge 2$, Fact 3.1(2) guarantees that every string $z \in B(k, j')$ satisfies
   $$|z| \;>\; t_{j'}^3 \;\ge\; t_{j + D}^3 \;=\; t_j^{3 \cdot 2^D} \;\ge\; t_j^{6c + 6} \;>\; t_j^{2c} + c \;=\; p(t_j^2) \;>\; p(|x|) \qquad \forall x \in \mathcal{X}_j.$$
   Hence on any input $x \in \mathcal{X}_j$, neither $M^A(x)$ nor $N^A(x)$ can query any string in $B(k, j')$ for any $j' \ge j + D$.

   Partition $\{j \ge j_{\min}\}$ into $D$ residue classes $R_r := \{j_m(r) := j_{\min} + r + m D : m \ge 0\}$ ($0 \le r < D$). For each fixed $r \in \{0, \dots, D - 1\}$, factor the product space as
   $$\Omega \;=\; \Omega_{\mathrm{other}} \times \prod_{m = 0}^\infty \{0, 1\}^{B(k, j_m)}, \qquad \mu \;=\; \mu_{\mathrm{other}} \otimes \bigotimes_{m = 0}^\infty \mathcal{D}_{k, j_m},$$
   where $\Omega_{\mathrm{other}}$ collects all blocks outside $\{B(k, j_m) : m \ge 0\}$. Fix any realization $\omega_{\mathrm{other}} \in \Omega_{\mathrm{other}}$, write $Z_m := B(k, j_m)$, and define the filtration $\mathcal{G}_{-1} := \{\emptyset, \Omega'\}$ and $\mathcal{G}_m := \sigma(Z_0, \dots, Z_m)$ ($m \ge 0$):
   - By the Exact Locality Fact, $E_{j_m}^+, H_{j_m}^+, E_{j_m}^-, H_{j_m}^-$ depend only on $(\omega_{\mathrm{other}}, Z_0, \dots, Z_m)$, hence are $\mathcal{G}_m$-measurable (with $E_{j_m}^+ \cap H_{j_m}^+ = \emptyset$ and $E_{j_m}^- \cap H_{j_m}^- = \emptyset$).
   - Because $Z_m$ is independent of $\mathcal{G}_{m - 1}$ and the band-$j_m$ events do not depend on $(Z_{m+1}, Z_{m+2}, \dots)$, conditioning on $\mathcal{G}_{m - 1}$ is identical to conditioning on all blocks outside $B(k, j_m)$. Hence Lemma 3.2 (`C+` and `C-`) gives, pointwise on every atom of $\mathcal{G}_{m - 1}$:
     $$\Pr[E_{j_m}^+ \mid \mathcal{G}_{m - 1}] \;\le\; 2 \Pr[H_{j_m}^+ \mid \mathcal{G}_{m - 1}] + 2^{-t_{j_m}^2}, \qquad \Pr[E_{j_m}^- \mid \mathcal{G}_{m - 1}] \;\le\; \Pr[H_{j_m}^- \mid \mathcal{G}_{m - 1}] + 2^{-t_{j_m}^2} \;\le\; 2 \Pr[H_{j_m}^- \mid \mathcal{G}_{m - 1}] + 2^{-t_{j_m}^2},$$
     so Lemma 2.3 applies directly to both $(E_{j_m}^+, H_{j_m}^+)$ and $(E_{j_m}^-, H_{j_m}^-)$.
   - Since $\sum_{m=0}^\infty 2^{-t_{j_m}^2} \le \sum_{j=0}^\infty 2^{-t_j^2} = 2^{-4} + 2^{-16} + 2^{-256} + \dots < \frac{1}{8} < 1$, Lemma 2.3 gives
     $$\Pr\!\left[\,\Big(\sum_{m=0}^\infty \mathbf{1}_{E_{j_m}^\pm} = \infty\Big) \;\land\; \Big(\sum_{m=0}^\infty \mathbf{1}_{H_{j_m}^\pm} = 0\Big) \;\middle|\; \omega_{\mathrm{other}}\,\right] \;=\; 0.$$
   - Integrating over $\omega_{\mathrm{other}} \sim \mu_{\mathrm{other}}$ by Fubini's theorem (each $E_{j_m}^\pm, H_{j_m}^\pm$ is a finite cylinder event depending only on strings of length $\le p(t_{j_m}^2)$), the unconditional $\mu$-probability is $0$ for every $r \in \{0, \dots, D - 1\}$.

   If $L(M^A)$ is infinite and $L(M^A) \subseteq \overline{S_k^A}$, then since $\Sigma^{<2}$ and each $\mathcal{X}_j$ are finite, $L(M^A)$ intersects $\mathcal{X}_{j_m(r)}$ infinitely often for some $r \in \{0, \dots, D - 1\}$, and $L(M^A) \cap S_k^A = \emptyset$ forces $F_k^{(j_m(r))}(A) = 0$ on every such band; hence $E_{j_m(r)}^+$ occurs infinitely often while $H_{j_m(r)}^+$ never occurs, which has $\mu$-measure $0$. Symmetrically, if $L(N^A)$ is infinite and $L(N^A) \subseteq S_k^A$, then for some $r \in \{0, \dots, D - 1\}$, $E_{j_m(r)}^-$ occurs infinitely often while $H_{j_m(r)}^-$ never occurs, which has $\mu$-measure $0$.

3. **Countable union and exact duality:** Taking the countable union of all measure-$0$ failure events over all $k \ge 1$ and all countably many clocked pairs $(V, c)$ (which enumerate all languages in $\Sigma_k^{p, A}$ and $\Pi_k^{p, A}$ by the relativized Meyer–Stockmeyer / Wrathall characterization), $\mu$-almost every oracle $A$ satisfies Part (1) simultaneously for every $k \ge 1$. Part (2) follows identically for the exact same oracle $A$: since $S_k^A$ is $\Sigma_k^{p, A}$-simple and $\Pi_k^{p, A}$-immune, $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p, A}$ is infinite and co-infinite, its complement $S_k^A$ is $\Pi_k^{p, A}$-immune (so $\overline{S_k^A}$ is $\Pi_k^{p, A}$-simple), and $\overline{S_k^A}$ itself is $\Sigma_k^{p, A}$-immune. $\blacksquare$

---

## 5. Verification Summary and Explicit Scope Note

### 5.1 Independent Exact-Arithmetic Verification (`verify.py`)

The standalone zero-float script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/spakowski-cs0702047-uph-simple-immune-oracle/verify.py) (`int` and `fractions.Fraction` only, AST-audited) passes all 6 suites (~5 s):

| Suite | What Is Verified | Coverage / Result |
|---|---|---|
| **Suite 1** | Lemma 2.1: Exact Auxiliary-All-`1` Razborov encoder $\Phi$, lossless decoder $\Phi^{-1}$, strict injectivity, exact `Fraction` block-ratio identity, per-`(aux, r_1)` and global switching bounds on $R_{q, \mathcal{B}}^{\mathrm{U}\pm}$ (incl. same-block literals, width-3 partial truncation, and `scout-3`'s adversarial $F$-trap) | 3,309 decoded cases across full supports: `PASS` |
| **Suite 2** | Lemma 3.1: Tree-wide unambiguity at EVERY internal node (live & dead) for $k = 1..4$ (defaults $Z_{0,\bigvee}^{(k)}, Z_{1,\bigwedge}^{(k)}$, multi-round $R^{\mathrm{U}\pm}$ + trimming + $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}$, and padded fixed-length `AU-Sigma/Pi` trees) | 176 trees / 15,816 nodes audited: `PASS` |
| **Suite 3** | Lemma 2.2: Exact `Fraction` verification of both one-sided $t$-DNF and $t$-CNF family bounds on $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(8)$ | `PASS` |
| **Suite 4** | Lemma 2.3: Exact `Fraction` 6-step adaptive filtration supermartingale, denominator product $\le 2$, and Markov bounds $\le 2(2/3)^T$ | `PASS` |
| **Suite 5** | Lemma 3.2 & Section 4: Exact integer checks of encoding lengths, $K_r < \bar{M}_r$, switching base $8qt < 2^{-N/8}$, Chernoff survival $(5/2)^4 > 32$ and $K_r 2^{-\mu_r/8}$, switching union bound, final-layer error, locality step $D$, and $\sum 1/r_1! < 3$ | 144 `(k, c, n)` configs + all $(k, j)$ ranges: `PASS` |
| **Suite 6** | AST audit confirming zero `float` literals, zero `float()` calls, and zero `/` (`ast.Div`) operators | `PASS` |

### 5.2 Explicit Scope Note

- Our oracle $A$ is proved to exist with $\mu$-probability $1$ under the explicit product measure $\mu = \bigotimes_{k \ge 1, j \ge 0} \mathcal{D}_{k, j}$. We do **not** claim that $A$ is recursive/computable, nor that a uniform Lebesgue random oracle works.
- Spakowski–Tripathi Section 8 **Open Problem 2** (*Random Oracle Separation of the Relativized Unambiguous Polynomial Hierarchy*, `unambighr-CORR.tex` ll. 4561–4596 — probability-one separation of all levels of $\mathrm{UPH}$ relative to a uniform Lebesgue random oracle) is a distinct open question and remains open.
