# Relativized World with $(\Sigma_k^{\mathrm{P}} \cap \Pi_k^{\mathrm{P}})$-Immune $\Sigma_k^{\mathrm{P}}$-Simple Sets for Every $k \ge 2$ (Resolution of Yamakami–Suzuki 2004/2005 §7 Item 5)

## 1. Exact Primary-Source Statement and Summary of Result

**Primary source:** Tomoyuki Yamakami and Toshio Suzuki, *"Resource Bounded Immunity and Simplicity"*, *IFIP TCS 2004* / *Theoretical Computer Science* **347**(1–2):90–129 (2005), `DOI:10.1016/j.tcs.2005.03.055`, `arXiv:cs/0407015v1`, Section 7 (*Epilogue*), Item 5 (*Exploring new relativized worlds*), `tools/.arxiv_cache/eprint/cs_0407015/main.tex` line 1793:

> "An oracle separation by immune or simple sets is sometimes called a *strong separation*. Such a separation usually requires intricate tools and proof techniques. We need to develop new tools and techniques to exhibit tight separations of complexity classes. An important open problem, for instance, is to find a relativized world where a $\Sigma_k^{\mathrm{P}} \cap \Pi_k^{\mathrm{P}}$-immune $\Sigma_k^{\mathrm{P}}$-simple set exists for every $k \geq 2$."

### Exact Definitions (`main.tex` §2–§3, lines 544–547 and 600–613)

Fix the binary alphabet $\Sigma = \{0, 1\}$. For any oracle $A \subseteq \Sigma^*$, the relativized polynomial hierarchy is defined by $\Sigma_0^{\mathrm{P}}(A) = \Pi_0^{\mathrm{P}}(A) = \Delta_0^{\mathrm{P}}(A) = \mathrm{P}^A$, $\Sigma_{k+1}^{\mathrm{P}}(A) = \mathrm{NP}^{\Sigma_k^{\mathrm{P}}(A)}$, and $\Pi_{k+1}^{\mathrm{P}}(A) = \mathrm{co}\text{-}\Sigma_{k+1}^{\mathrm{P}}(A)$ for each $k \ge 0$. For any complexity class $\mathcal{C}$ of languages over $\Sigma^*$:
- A language $S \subseteq \Sigma^*$ is **$\mathcal{C}$-immune** if $S$ is infinite and contains no infinite subset $B \subseteq S$ with $B \in \mathcal{C}$.
- A language $S \subseteq \Sigma^*$ is **$\mathcal{C}$-simple** if $S \in \mathcal{C}$ and its complement $\overline{S} = \Sigma^* \setminus S$ is $\mathcal{C}$-immune (i.e., $\overline{S}$ is infinite and contains no infinite subset in $\mathcal{C}$).

### Main Theorem and Scope

We settle Yamakami–Suzuki's open problem affirmatively in a strictly stronger simultaneous form:

**Theorem 1 (Main Theorem).** *There exists a single oracle $A \subseteq \{0, 1\}^*$ such that, simultaneously for **every** integer $k \ge 1$ (and in particular for every $k \ge 2$), there exists a language $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ that is simultaneously:*
1. *$\Sigma_k^{\mathrm{P}}(A)$-simple (i.e., $\overline{S_k^A}$ is infinite and has no infinite subset in $\Sigma_k^{\mathrm{P}}(A)$), and*
2. *$\Pi_k^{\mathrm{P}}(A)$-immune (i.e., $S_k^A$ is infinite and has no infinite subset in $\Pi_k^{\mathrm{P}}(A)$).*

*In particular, since $\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A) \subseteq \Pi_k^{\mathrm{P}}(A)$, for every $k \ge 2$ the set $S_k^A$ is a $(\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A))$-immune $\Sigma_k^{\mathrm{P}}(A)$-simple set (and is also $\Delta_k^{\mathrm{P}}(A)$-bi-immune and $\mathrm{P}^A$-bi-immune).*

**Explicit Scope Note:**
- Our proof constructs an explicit product probability measure $\mu = \bigotimes_{k \ge 1,\, j \ge 0} \mathcal{D}_{k, j}$ on oracles $A \subseteq \{0, 1\}^*$ and proves that $\mu$-almost every oracle $A$ satisfies Theorem 1 (hence such an oracle $A$ exists, settling `cs/0407015` §7 Item 5 completely).
- We do **not** claim that $A$ is recursive/computable, nor that a *uniform Lebesgue* random oracle $R$ works with our witness languages; indeed, Section 5 records a brief structural observation showing why *any* random oracle in which $\{x \in S_k^A\}_{x \in \Sigma^*}$ are independent with constant rational density $p \in \mathbb{Q} \cap (0, 1)$ fails $\Sigma_k^{\mathrm{P}}$-simplicity almost surely (explaining why our band-constant $t_j = 2^{2^j}$ design is essential).
- The separate open question at `main.tex` L1776 (concerning $\mathrm{SUB}\Delta_k^{\mathrm{EXP}}$ and $\Delta_k^{\mathrm{P}}$-1tt-complete $\Sigma_k^{\mathrm{P}}$-simple sets) is not addressed here.

---

## 2. Architecture of the Proof: Why Band-Constant $t_j = 2^{2^j}$ + Håstad Block Restrictions + Weight-$\{0,1\}$ Final Layer Works

To simultaneously prevent both $\Sigma_k^{\mathrm{P}}(A)$ subsets of $\overline{S_k^A}$ and $\Pi_k^{\mathrm{P}}(A)$ subsets of $S_k^A$ across **all** strings $x \in \{0, 1\}^*$, two classical obstructions must be overcome simultaneously:
1. **No tally support:** Any tally set $S_k^A \subseteq \{1^n\}$ has $0^* \in \mathrm{P} \subseteq \overline{S_k^A}$ (failing $\Sigma_k^{\mathrm{P}}$-simplicity), and any co-tally set has $0^* \subseteq S_k^A$ (failing immunity).
2. **No independent constant-density strings at the same length:** If $\{x \in S_k^A\}_{x \in \{0,1\}^n}$ are independent with probability $p \in (0, 1)$, then the $\Sigma_k^{\mathrm{P}}(A)$ machine $M_{\mathrm{kill}}^A$ that accepts $x$ among the first $K(n) = \Theta(\log n)$ strings of length $n$ whenever all other $K(n) - 1$ strings lie in $S_k^A$ accepts infinitely many strings in $\overline{S_k^A}$ and only finitely many in $S_k^A$ almost surely (Section 5).

Our construction overcomes both obstructions via four interlocking ingredients:
- **Squaring length bands $t_j := 2^{2^j}$ ($t_{j+1} = t_j^2$):** Every string $x$ with $|x| \ge 2$ falls into a unique band $j(x) \ge 0$ with $t_{j(x)} \le |x| < t_{j(x)}^2$, and all strings in band $j$ share a single oracle-defined depth-$k$ alternating tree $F_k^{(j)}$ on a dedicated block $B(k, j)$ of oracle strings of length $> t_j^3$ and $\le 2k |x|^3$. Because $t_j \le |x| < t_j^2$, every polynomial in $|x|$ is polynomial in $t_j$ (preventing brute-force evaluation of $B(k, j)$), while any fixed $n^c + c$ time-bounded machine on band $j$ can query at most a **constant** number $D(c) = \lceil \log_2(c + 1) \rceil + 1$ of future bands!
- **Self-contained Håstad Block Switching Lemma with Projection $\pi(\rho)$ (Lemma 2.1):** For $k \ge 2$, $k - 1$ rounds of block-structured restrictions $R_{q, \mathcal{B}}^\pm$ with $q = 2^{-t_j^3 / 4}$ collapse $F_k^{(j)}$ exactly to $\mathrm{OR}_{m_1'}(u_1, \dots, u_{m_1'})$ ($m_1' \ge 2^{\frac{3}{4} t_j^3 - 1}$), while collapsing both the band-level $\Sigma_k$ circuit $\widetilde{M}(j) = \bigvee_{x \in [t_j, t_j^2)} M(x)$ to a $t$-DNF and every $\Pi_k$ circuit $N(x)$ ($x \in [t_j, t_j^2)$) simultaneously to a $t$-CNF ($t = t_j^{2c+2}$).
- **Exact Weight-$\{0, 1\}$ Final Distribution $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}$ (Lemma 2.2):** Sampling $(u_1, \dots, u_{m_1'})$ as $0^{m_1'}$ with probability $1/2$ and a uniformly random unit vector $e_{\ell^*}$ with probability $1/2$ simultaneously enforces one-sided correlation bounds for **both** $t$-DNFs ($\Pr[C=1 \land \mathrm{OR}=0] \le 2\Pr[C=1 \land \mathrm{OR}=1]$) and $t$-CNFs ($\Pr[D=1 \land \mathrm{OR}=1] \le \Pr[D=1 \land \mathrm{OR}=0] + t/(2m_1')$).
- **Residue-Class Filtration & Purely Rational Product Supermartingale (Lemma 2.3):** Splitting bands into $D(c)$ residue classes modulo $D(c)$ eliminates all future-band queries within each residue class, allowing a 5-line elementary Markov-inequality supermartingale argument to force failure probability $0$ for every machine.

---

## 3. Core Self-Contained Lemmas

### 3.1 Lemma 2.1: Block Switching Lemma with Projection $\pi(\rho)$

Let $V$ be a finite set of Boolean variables partitioned into disjoint nonempty blocks $\mathcal{B} = \{B_1, \dots, B_M\}$, and let $q \in (0, 1/2)$. Define the **positive block restriction distribution** $\rho \sim R_{q, \mathcal{B}}^+$ as follows: independently for each block $B_i \in \mathcal{B}$,
1. Choose $s_i \in \{*, 0\}$ with $\Pr[s_i = *] = q$ and $\Pr[s_i = 0] = 1 - q$.
2. Independently for each variable $v \in B_i$, set $\rho(v) = s_i$ with probability $q$ and $\rho(v) = 1$ with probability $1 - q$.

Let $V_i(\rho) := \{v \in B_i : \rho(v) = *\}$. The **block projection** $\pi(\rho)$ maps every variable $v \in B_i$ to $\rho(v) \in \{0, 1\}$ if $\rho(v) \neq *$, and maps every variable $v \in V_i(\rho)$ to a **single** fresh block variable $y_i$ (so all variables in $V_i(\rho)$ are identified with $y_i$; if $V_i(\rho) = \emptyset$, no variable $y_i$ is created). Symmetrically, the **negative block restriction distribution** $R_{q, \mathcal{B}}^-$ is obtained by swapping the roles of $0$ and $1$ ($s_i \in \{*, 1\}$ with $\Pr[s_i = *] = q$, and $\rho(v) = s_i$ with prob $q$, $\rho(v) = 0$ with prob $1 - q$), with the same projection $\pi(\rho)$ identifying all `*`s in $B_i$ with $y_i$.

For any Boolean function $f$, let $\mathrm{DT}(f)$ denote the minimum depth of a deterministic decision tree computing $f$ (with $\mathrm{DT}(0) = \mathrm{DT}(1) = 0$). A **$t$-CNF** (resp. **$t$-DNF**) is a conjunction of clauses (resp. disjunction of terms) each containing at most $t$ literals.

**Lemma 2.1 (Block Switching Lemma).** *Let $\mathcal{B} = \{B_1, \dots, B_M\}$ partition $V$, let $t \ge 1$ and $s \ge 0$ be integers, and let $q \in (0, 1/2)$ satisfy $q t \le \frac{1}{24}$. For every $t$-CNF (or $t$-DNF) $G$ on $V$ and both signs $\sigma \in \{+, -\}$:*
$$\Pr_{\rho \sim R_{q, \mathcal{B}}^\sigma}\!\big[\,\mathrm{DT}(G|_{\pi(\rho)}) \ge s\,\big] \;\le\; (6 q t)^s.$$

*Proof.* By negating $G$ (which swaps $t$-DNFs and $t$-CNFs without changing decision-tree depth) and flipping all input variables $v \mapsto \neg v$ (which swaps $R_{q, \mathcal{B}}^+$ and $R_{q, \mathcal{B}}^-$ while preserving $t$-CNFs and decision-tree depth), it suffices to prove the bound for a $t$-CNF $G = C_1 \land C_2 \land \dots \land C_m$ under $\rho \sim R_{q, \mathcal{B}}^+$.

For any clause $D$ over $V$ and any $\rho \in \mathrm{supp}(R_{q, \mathcal{B}}^+)$, define the event
$$\mathrm{Forced}(D, \rho) \;:=\; \big\{\exists \text{ literal } \lambda \in D \text{ such that } \rho(\lambda) = 1\big\}$$
(meaning $\rho(v) = 1$ if $\lambda = v$, or $\rho(v) = 0$ if $\lambda = \neg v$). Notice that $\mathrm{Forced}(D, \rho)$ depends **only** on variables already set to $\{0, 1\}$ by $\rho$ — never on `*` variables — so changing any subset of `*` entries of $\rho$ to $0$ or $1$ can never falsify $\mathrm{Forced}(D, \rho)$.

We prove the following strengthened statement by induction on $(m, s)$ (lexicographically on the number of clauses $m \ge 0$ and then $s \ge 0$): for **every** finite variable set $V$ partitioned into disjoint nonempty blocks $\mathcal{B} = \{B_1, \dots, B_M\}$, every $t$-CNF $G = C_1 \land \dots \land C_m$ over $V$, every $s \ge 0$, and every finite collection of clauses $D_1, \dots, D_r$ over $V$, letting
$$F \;:=\; \bigcap_{\ell = 1}^r \mathrm{Forced}(D_\ell, \rho),$$
if $\Pr[F] > 0$ then
$$\Pr_{\rho \sim R_{q, \mathcal{B}}^+}\!\big[\,\mathrm{DT}(G|_{\pi(\rho)}) \ge s \;\big|\; F\,\big] \;\le\; \alpha^s, \qquad \text{where } \alpha := 6 q t \le \frac{1}{4}. \tag{SL}$$

**Base cases:** If $s = 0$, then $\alpha^0 = 1$ and $(\mathrm{SL})$ is trivial. If $m = 0$ and $s \ge 1$, then $G \equiv 1$ has $\mathrm{DT}(1) = 0 < s$, so the LHS is $0 \le \alpha^s$.

**Inductive step ($m \ge 1$, $s \ge 1$):** Write $G = C_1 \land G'$ where $G' = C_2 \land \dots \land C_m$ has $m - 1$ clauses. If $C_1$ is empty, then $G \equiv 0$ has $\mathrm{DT}(0) = 0 < s$ and $(\mathrm{SL})$ is trivial. If $C_1$ contains both $v$ and $\neg v$ for some $v \in V$, then $C_1 \equiv 1$ identically, so $G = G'$ and $(\mathrm{SL})$ follows immediately from the induction hypothesis on $G'$.

Thus we may assume $C_1$ is a nonempty clause of width $\le t$ containing no complementary pair $(v, \neg v)$. Let $T \subseteq \{1, \dots, M\}$ be the set of block indices touched by $C_1$, and for each $i \in T$ let
$$P_i := \{v \in B_i : (+v) \in C_1\}, \qquad N_i := \{w \in B_i : (\neg w) \in C_1\}, \qquad p_i := |P_i|, \quad n_i := |N_i|, \quad k_i := p_i + n_i \ge 1,$$
so $P_i \cap N_i = \emptyset$ and $\sum_{i \in T} k_i \le t$.

By the law of total probability, it suffices to bound $\Pr[\mathrm{DT}(G|_{\pi(\rho)}) \ge s \mid F \land \mathrm{Forced}(C_1, \rho)]$ and $\Pr[\mathrm{DT}(G|_{\pi(\rho)}) \ge s \mid F \land \neg\mathrm{Forced}(C_1, \rho)]$ each by $\alpha^s$ (whenever the respective conditioning event has positive probability):

- **Case A ($\mathrm{Forced}(C_1, \rho)$ holds):** Then $C_1|_{\pi(\rho)} \equiv 1$, so $G|_{\pi(\rho)} = G'|_{\pi(\rho)}$. Since $F \land \mathrm{Forced}(C_1, \rho)$ has the exact same form as $F$, the induction hypothesis for $G'$ ($m - 1$ clauses) immediately gives $\Pr[\mathrm{DT}(G|_{\pi(\rho)}) \ge s \mid F \land \mathrm{Forced}(C_1, \rho)] \le \alpha^s$.

- **Case B ($\neg\mathrm{Forced}(C_1, \rho)$ holds):** Let $Y(\rho) := \{i \in T : \exists v \in P_i \cup N_i \text{ with } \rho(v) = *\}$ be the set of blocks in $T$ containing at least one `*` variable of $C_1$. If $Y(\rho) = \emptyset$, then since $\neg\mathrm{Forced}(C_1, \rho)$ holds, every literal of $C_1$ evaluates to $0$ under $\rho$, so $C_1|_{\pi(\rho)} \equiv 0$, hence $G|_{\pi(\rho)} \equiv 0$ and $\mathrm{DT}(G|_{\pi(\rho)}) = 0 < s$. Therefore $\mathrm{DT}(G|_{\pi(\rho)}) \ge s$ forces $Y(\rho) \neq \emptyset$.

  Moreover, for any $\rho$ with $Y(\rho) = Y \neq \emptyset$, querying all $|Y|$ block variables $\{y_i : i \in Y\}$ at the top of a decision tree for $G|_{\pi(\rho)}$ reduces $G|_{\pi(\rho)}$ on each branch $\sigma : Y \to \{0, 1\}$ to either $0$ (if $\sigma$ falsifies $C_1|_{\pi(\rho)}$) or $G'|_{\pi(\rho)\sigma}$ (if $\sigma$ satisfies $C_1|_{\pi(\rho)}$). Hence
  $$\mathrm{DT}(G|_{\pi(\rho)}) \;\le\; |Y| + \max_{\sigma : Y \to \{0, 1\}} \mathrm{DT}(G'|_{\pi(\rho)\sigma}),$$
  so $\mathrm{DT}(G|_{\pi(\rho)}) \ge s$ implies $\exists \sigma : Y \to \{0, 1\}$ with $\mathrm{DT}(G'|_{\pi(\rho)\sigma}) \ge \max(0, s - |Y|)$. Taking a union bound over all nonempty $Y \subseteq T$ and all $2^{|Y|}$ assignments $\sigma : Y \to \{0, 1\}$:
  $$\begin{aligned}
  &\Pr\!\big[\,\mathrm{DT}(G|_{\pi(\rho)}) \ge s \;\big|\; F \land \neg\mathrm{Forced}(C_1, \rho)\,\big] \\
  &\;\le\; \sum_{\emptyset \neq Y \subseteq T} \Pr\!\big[\,Y(\rho) = Y \;\big|\; F \land \neg\mathrm{Forced}(C_1, \rho)\,\big] \cdot \sum_{\sigma : Y \to \{0,1\}} \Pr\!\big[\,\mathrm{DT}(G'|_{\pi(\rho)\sigma}) \ge \max(0, s - |Y|) \;\big|\; F \land \neg\mathrm{Forced}(C_1, \rho) \land (Y(\rho) = Y)\,\big].
  \end{aligned} \tag{B1}$$

  **Bounding the second factor in (B1):** Fix any nonempty $Y \subseteq T$ with $\Pr[F \land \neg\mathrm{Forced}(C_1, \rho) \land (Y(\rho) = Y)] > 0$, any $\sigma : Y \to \{0, 1\}$, and condition further on any fixed realization $\rho_Y$ of $\rho$ on $\bigcup_{i \in Y} B_i$ having positive conditional probability. Set $V' := V \setminus \bigcup_{i \in Y} B_i$ and $\mathcal{B}' := \mathcal{B} \setminus \{B_i : i \in Y\}$. Because $R_{q, \mathcal{B}}^+$ is a product distribution over blocks, conditional on $\rho|_Y = \rho_Y$ the remaining restriction $\rho' := \rho|_{V'}$ is distributed as $R_{q, \mathcal{B}'}^+$. Under $\rho_Y$ and $\sigma$, every variable in $\bigcup_{i \in Y} B_i$ is fixed to a constant in $\{0, 1\}$, so $G'' := G'|_{\pi(\rho_Y)\sigma}$ is a $t$-CNF with at most $m - 1$ clauses over $V'$ (deleting satisfied clauses and falsified literals; if any clause becomes empty, $G'' \equiv 0$ and the conditional probability is $0$). Meanwhile, on $V'$:
  1. Each clause $D_\ell$ in $F$ is either already satisfied by $\rho_Y$ (drop it) or reduces to its sub-clause $D'_\ell$ over $V'$ satisfying $\mathrm{Forced}(D'_\ell, \rho')$.
  2. The condition $\neg\mathrm{Forced}(C_1, \rho) \land (Y(\rho) = Y)$ restricts every literal $\lambda \in C_1$ lying in $\bigcup_{i \in T \setminus Y} B_i$ to satisfy $\rho'(\lambda) = 0$, i.e., $\mathrm{Forced}(\neg \lambda, \rho')$ (a conjunction of unit-clause forcing events over $V'$).
  Hence the conditioned event on $V'$ has the exact form $F' = \bigcap \mathrm{Forced}(\cdot, \rho')$ with $\Pr[F'] > 0$. Applying the induction hypothesis on $(V', \mathcal{B}', G'', F')$ (which has $\le m - 1$ clauses) and averaging over $\rho_Y$ gives:
  $$\Pr\!\big[\,\mathrm{DT}(G'|_{\pi(\rho)\sigma}) \ge \max(0, s - |Y|) \;\big|\; F \land \neg\mathrm{Forced}(C_1, \rho) \land (Y(\rho) = Y)\,\big] \;\le\; \alpha^{\max(0, s - |Y|)} \;\le\; \alpha^{s - |Y|} \tag{B2}$$
  (using $0 < \alpha \le 1$ when $s < |Y|$).

  **Bounding the first factor in (B1):** Fix any nonempty $Y \subseteq T$. For any $\rho \in (Y(\rho) = Y) \land F \land \neg\mathrm{Forced}(C_1, \rho)$ and every $i \in Y$, we must have $s_i = *$ (since $B_i$ contains a `*` variable of $C_1$), $\rho(v) = *$ for every $v \in P_i$ (since $\rho(v) \neq 1$ by $\neg\mathrm{Forced}(C_1, \rho)$ and $s_i = *$ forbids $0$), and $\rho(w) \in \{1, *\}$ for every $w \in N_i$. Let $S_i(\rho) := \{w \in N_i : \rho(w) = *\}$. Partition $Y$ into
  $$Y_1 := \{i \in Y : P_i \neq \emptyset\}, \qquad Y_2 := \{i \in Y : P_i = \emptyset\}.$$
  Note that for every $i \in Y_2$, we have $N_i \neq \emptyset$ and $S_i(\rho) \neq \emptyset$ (since $i \in Y(\rho)$).

  Fix any tuple of subsets $\vec{S} = (S_i)_{i \in Y}$ with $S_i \subseteq N_i$ for $i \in Y_1$ and $\emptyset \neq S_i \subseteq N_i$ for $i \in Y_2$, and define $\mathcal{E}_{Y, \vec{S}} := \{(\vec{s}, \rho) \in (Y(\rho) = Y) \land F \land \neg\mathrm{Forced}(C_1, \rho) : \forall i \in Y,\, S_i(\rho) = S_i\}$ on the joint sample space $(\vec{s}, \rho) \in \mathrm{supp}(R_{q, \mathcal{B}}^+)$ (recording both the block tags $\vec{s} = (s_1, \dots, s_M) \in \{*, 0\}^M$ and the variable assignments $\rho$). Define a map $\Phi_{\vec{S}} : \mathcal{E}_{Y, \vec{S}} \to \mathrm{supp}(R_{q, \mathcal{B}}^+)$ sending $(\vec{s}, \rho) \mapsto (\tilde{\vec{s}}, \tilde{\rho})$ by leaving all blocks outside $Y$ unchanged and modifying each block $i \in Y$ as follows:
  - If $i \in Y_1$: set $\tilde{s}_i := 0$; set $\tilde{\rho}(u) := 1$ for every $u \in B_i$ with $\rho(u) = 1$ or $u \in S_i$; set $\tilde{\rho}(u) := 0$ for every $u \in B_i \setminus S_i$ with $\rho(u) = *$.
  - If $i \in Y_2$: keep $\tilde{s}_i := *$; set $\tilde{\rho}(u) := 1$ for every $u \in S_i$; keep $\tilde{\rho}(u) := \rho(u)$ for every $u \in B_i \setminus S_i$.

  Check the three properties of $\Phi_{\vec{S}}$:
  1. **Injectivity:** Given $(\tilde{\vec{s}}, \tilde{\rho}) = \Phi_{\vec{S}}(\vec{s}, \rho)$ and $\vec{S}$, $(\vec{s}, \rho)$ is uniquely recovered on every block $i \in Y$: for $i \in Y_1$, $s_i = *$, $\rho(u) = *$ iff $u \in S_i$ or $\tilde{\rho}(u) = 0$, and $\rho(u) = 1$ otherwise; for $i \in Y_2$, $s_i = \tilde{s}_i = *$, $\rho(u) = *$ if $u \in S_i$, and $\rho(u) = \tilde{\rho}(u)$ otherwise.
  2. **Image inclusion $\Phi_{\vec{S}}(\mathcal{E}_{Y, \vec{S}}) \subseteq F \land \neg\mathrm{Forced}(C_1, \tilde{\rho})$:** Since $\Phi_{\vec{S}}$ never changes any variable that $\rho$ already fixed to $0$ or $1$, every $\mathrm{Forced}(D_\ell, \rho)$ continues to hold for $\tilde{\rho}$, so $(\tilde{\vec{s}}, \tilde{\rho}) \in F$. Moreover, for $C_1$: outside $Y$, $\tilde{\rho} = \rho$; on $i \in Y_1$, every $v \in P_i$ has $\tilde{\rho}(v) = 0$ and every $w \in N_i$ has $\tilde{\rho}(w) = 1$; on $i \in Y_2$, $P_i = \emptyset$ and every $w \in N_i$ has $\tilde{\rho}(w) = 1$. Hence no literal of $C_1$ evaluates to $1$ under $\tilde{\rho}$, so $\neg\mathrm{Forced}(C_1, \tilde{\rho})$ holds.
  3. **Exact probability ratio:** On each block $i \in Y$, let $a_i := |\{u \in B_i : \rho(u) = *\}|$ and $b_i := |B_i| - a_i$. For $i \in Y_1$, $\Pr[(s_i, \rho|_{B_i})] = q \cdot q^{a_i} (1 - q)^{b_i}$ and $\Pr[(\tilde{s}_i, \tilde{\rho}|_{B_i})] = (1 - q) \cdot q^{a_i - |S_i|} (1 - q)^{b_i + |S_i|}$, giving exact ratio $\left(\frac{q}{1 - q}\right)^{|S_i| + 1}$. For $i \in Y_2$, $\Pr[(s_i, \rho|_{B_i})] = q \cdot q^{a_i} (1 - q)^{b_i}$ and $\Pr[(\tilde{s}_i, \tilde{\rho}|_{B_i})] = q \cdot q^{a_i - |S_i|} (1 - q)^{b_i + |S_i|}$ (including when $a_i = |S_i|$, where $(\tilde{s}_i = *, \tilde{\rho}|_{B_i} = \vec{1})$ has joint probability $q(1 - q)^{|B_i|}$), giving exact ratio $\left(\frac{q}{1 - q}\right)^{|S_i|}$.

  Summing $\Pr[\mathcal{E}_{Y, \vec{S}}] \le \left(\prod_{i \in Y_1} \left(\frac{q}{1-q}\right)^{|S_i|+1}\right)\left(\prod_{i \in Y_2} \left(\frac{q}{1-q}\right)^{|S_i|}\right) \Pr[F \land \neg\mathrm{Forced}(C_1)]$ over all valid $\vec{S}$ (which partition $(Y(\rho) = Y) \land F \land \neg\mathrm{Forced}(C_1)$) and dividing by $\Pr[F \land \neg\mathrm{Forced}(C_1)]$ yields:
  $$\begin{aligned}
  \Pr\!\big[\,Y(\rho) = Y \;\big|\; F \land \neg\mathrm{Forced}(C_1)\,\big]
  &\;\le\; \left(\prod_{i \in Y_1} \frac{q}{1 - q}\left(1 + \frac{q}{1 - q}\right)^{n_i}\right) \left(\prod_{i \in Y_2} \left[\left(1 + \frac{q}{1 - q}\right)^{n_i} - 1\right]\right) \\
  &\;=\; \left(\prod_{i \in Y_1} \frac{q}{(1 - q)^{n_i + 1}}\right) \left(\prod_{i \in Y_2} \frac{1 - (1 - q)^{n_i}}{(1 - q)^{n_i}}\right).
  \end{aligned}$$
  By Bernoulli's inequality, $1 - (1 - q)^{n_i} \le n_i q = k_i q$ for $i \in Y_2$, and $q \le k_i q$ for $i \in Y_1$. Moreover, since $p_i \ge 1$ for $i \in Y_1$ and $p_i = 0$ for $i \in Y_2$, the total exponent of $(1 - q)^{-1}$ is
  $$\sum_{i \in Y_1} (n_i + 1) + \sum_{i \in Y_2} n_i \;\le\; \sum_{i \in Y} (n_i + p_i) \;=\; \sum_{i \in Y} k_i \;\le\; t.$$
  Since $q t \le \frac{1}{24} < \frac{1}{4}$, Bernoulli's inequality gives $(1 - q)^t \ge 1 - q t \ge \frac{3}{4}$, so $(1 - q)^{-t} \le \frac{4}{3}$, and thus
  $$\Pr\!\big[\,Y(\rho) = Y \;\big|\; F \land \neg\mathrm{Forced}(C_1)\,\big] \;\le\; \frac{4}{3} \cdot q^{|Y|} \prod_{i \in Y} k_i. \tag{B3}$$

  **Closing Case B:** Substituting (B2) and (B3) into (B1) and using $1 + x \le e^x$ and $\sum_{i \in T} k_i \le t$:
  $$\begin{aligned}
  \Pr\!\big[\,\mathrm{DT}(G|_{\pi(\rho)}) \ge s \;\big|\; F \land \neg\mathrm{Forced}(C_1)\,\big]
  &\;\le\; \frac{4}{3} \alpha^s \sum_{\emptyset \neq Y \subseteq T} \prod_{i \in Y} \left(\frac{2 q k_i}{\alpha}\right)
  \;=\; \frac{4}{3} \alpha^s \left(\prod_{i \in T} \left(1 + \frac{2 q k_i}{\alpha}\right) - 1\right) \\
  &\;\le\; \frac{4}{3} \alpha^s \left(\exp\!\left(\frac{2 q t}{\alpha}\right) - 1\right)
  \;=\; \frac{4}{3} \alpha^s \left(e^{1/3} - 1\right) \;<\; \alpha^s,
  \end{aligned}$$
  where the final strict inequality holds because $\frac{4}{3}(e^{1/3} - 1) < 1 \iff e^{1/3} < \frac{7}{4} \iff e < \frac{343}{64} = 5.359375$ (true since $e < 3$). Combining Case A and Case B completes the induction. $\square$

---

### 3.2 Lemma 2.2: Simultaneous One-Sided Bounds on the Weight-$\{0, 1\}$ Distribution $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}$

For any integer $m \ge 1$, let $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$ denote the probability distribution on $\{0, 1\}^m$ defined by:
- with probability $1/2$, output $u = 0^m$ (so $\mathrm{OR}_m(u) = 0$);
- with probability $1/2$, choose $\ell^* \in \{1, \dots, m\}$ uniformly at random and output the unit vector $u = e_{\ell^*}$ (so $\mathrm{OR}_m(u) = 1$).

**Lemma 2.2.** *Let $1 \le t \le m/2$ and $u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$.*
1. *(One-sided bound for $t$-DNFs):* *For every $t$-DNF $C : \{0, 1\}^m \to \{0, 1\}$,*
   $$\Pr_u\!\big[C(u) = 1 \;\land\; \mathrm{OR}_m(u) = 0\big] \;\le\; \frac{1}{1 - t/m} \cdot \Pr_u\!\big[C(u) = 1 \;\land\; \mathrm{OR}_m(u) = 1\big] \;\le\; 2 \cdot \Pr_u\!\big[C(u) = 1 \;\land\; \mathrm{OR}_m(u) = 1\big].$$
2. *(One-sided bound for collections of $t$-CNFs):* *For every finite family $\{D_x\}_{x \in \mathcal{X}}$ of $t$-CNFs on $\{0, 1\}^m$, defining $A(u) := \big[\exists x \in \mathcal{X},\; D_x(u) = 1\big]$,*
   $$\Pr_u\!\big[A(u) = 1 \;\land\; \mathrm{OR}_m(u) = 1\big] \;\le\; \Pr_u\!\big[A(u) = 1 \;\land\; \mathrm{OR}_m(u) = 0\big] \;+\; |\mathcal{X}| \cdot \frac{t}{2m}.$$

*Proof.*
1. If $C(0^m) = 0$, the LHS is $0$ and the bound is trivial. Suppose $C(0^m) = 1$, so the LHS equals $\frac{1}{2}$. Then at least one conjunction term $T$ of $C$ (of width $w \le t$) satisfies $T(0^m) = 1$. Hence $T$ contains only negative literals: $T(u) = \bigwedge_{a=1}^w \neg u_{i_a}$ for some indices $i_1, \dots, i_w \in \{1, \dots, m\}$. For every $\ell^* \in \{1, \dots, m\} \setminus \{i_1, \dots, i_w\}$ (at least $m - t$ choices), $T(e_{\ell^*}) = 1$ and thus $C(e_{\ell^*}) = 1$. Therefore $\Pr_u[C(u) = 1 \land \mathrm{OR}_m(u) = 1] \ge \frac{1}{2} \cdot \frac{m - t}{m} = \frac{1}{2}(1 - t/m)$, proving Part 1 (and $1 - t/m \ge 1/2$ since $t \le m/2$).
2. **Case 1:** There exists $x_0 \in \mathcal{X}$ with $D_{x_0}(0^m) = 1$. Then $A(0^m) = 1$, so $\Pr_u[A(u) = 1 \land \mathrm{OR}_m(u) = 0] = \frac{1}{2} \ge \Pr_u[A(u) = 1 \land \mathrm{OR}_m(u) = 1]$, and Part 2 holds.
   **Case 2:** For every $x \in \mathcal{X}$, $D_x(0^m) = 0$. Fix any $x \in \mathcal{X}$; since $D_x(0^m) = 0$, at least one clause $K_x$ of $D_x$ (of width $w_x \le t$) satisfies $K_x(0^m) = 0$. Hence $K_x$ contains only positive literals: $K_x(u) = \bigvee_{a=1}^{w_x} u_{i_a}$ for some indices $i_1, \dots, i_{w_x} \in \{1, \dots, m\}$. For any $\ell^* \in \{1, \dots, m\}$, $D_x(e_{\ell^*}) = 1 \implies K_x(e_{\ell^*}) = 1 \implies \ell^* \in \{i_1, \dots, i_{w_x}\}$, so at most $w_x \le t$ unit vectors satisfy $D_x$. Thus $\Pr_u[D_x(u) = 1 \land \mathrm{OR}_m(u) = 1] \le \frac{1}{2} \cdot \frac{t}{m}$. Taking a union bound over all $x \in \mathcal{X}$ gives $\Pr_u[A(u) = 1 \land \mathrm{OR}_m(u) = 1] \le |\mathcal{X}| \cdot \frac{t}{2m}$, proving Part 2. $\square$

---

### 3.3 Lemma 2.3: Purely Rational Product-Supermartingale Elimination Lemma

**Lemma 2.3.** *Let $(\Omega', \mathcal{F}', \mathbb{P})$ be a probability space with filtration $\{\emptyset, \Omega'\} = \mathcal{G}_{-1} \subseteq \mathcal{G}_0 \subseteq \mathcal{G}_1 \subseteq \cdots$. Suppose that for every $m \ge 0$, $E_m, H_m \in \mathcal{G}_m$ are **disjoint** events ($E_m \cap H_m = \emptyset$) satisfying*
$$\mathbb{P}[E_m \mid \mathcal{G}_{m - 1}] \;\le\; 2 \cdot \mathbb{P}[H_m \mid \mathcal{G}_{m - 1}] \;+\; \varepsilon_m \qquad \text{almost surely},$$
*where $\varepsilon_m \ge 0$ are deterministic constants with $\sum_{m=0}^\infty \varepsilon_m \le 1$. Then*
$$\mathbb{P}\!\left[\,\Big(\sum_{m = 0}^\infty \mathbf{1}_{E_m} = \infty\Big) \;\land\; \Big(\sum_{m = 0}^\infty \mathbf{1}_{H_m} = 0\Big)\,\right] \;=\; 0.$$

*Proof.* Define a sequence of nonnegative $\mathcal{G}_{m - 1}$-measurable random variables $\{Y_m\}_{m \ge 0}$ recursively by $Y_0 := 1$ and
$$Y_{m + 1} \;:=\; Y_m \cdot \frac{\mathbf{1}_{H_m^c} \cdot \left(1 + \frac{1}{2}\mathbf{1}_{E_m}\right)}{1 + \frac{1}{2}\varepsilon_m} \qquad (m \ge 0).$$
Since $E_m \cap H_m = \emptyset$, we have $\mathbf{1}_{H_m^c} \cdot \mathbf{1}_{E_m} = \mathbf{1}_{E_m}$ identically, so $\mathbf{1}_{H_m^c}\left(1 + \frac{1}{2}\mathbf{1}_{E_m}\right) = \mathbf{1}_{H_m^c} + \frac{1}{2}\mathbf{1}_{E_m}$. Letting $p_m := \mathbb{P}[E_m \mid \mathcal{G}_{m-1}]$ and $q_m := \mathbb{P}[H_m \mid \mathcal{G}_{m-1}]$ (so $p_m \le 2 q_m + \varepsilon_m$ a.s.), taking conditional expectation given $\mathcal{G}_{m - 1}$ yields:
$$\mathbb{E}[Y_{m + 1} \mid \mathcal{G}_{m - 1}] \;=\; Y_m \cdot \frac{(1 - q_m) + \frac{1}{2} p_m}{1 + \frac{1}{2}\varepsilon_m} \;\le\; Y_m \cdot \frac{(1 - q_m) + q_m + \frac{1}{2}\varepsilon_m}{1 + \frac{1}{2}\varepsilon_m} \;=\; Y_m \qquad \text{a.s.}$$
By induction on $M \ge 0$, $\mathbb{E}[Y_M] \le \mathbb{E}[Y_0] = 1$ for every integer $M \ge 0$.

Now bound the product of denominators: for every $m \ge 0$, $0 \le \frac{1}{2}\varepsilon_m \le \frac{1}{2}$ implies $1 + \frac{1}{2}\varepsilon_m \le \left(1 - \frac{1}{2}\varepsilon_m\right)^{-1}$; by induction, $\prod_{m=0}^{M-1} \left(1 - \frac{1}{2}\varepsilon_m\right) \ge 1 - \frac{1}{2}\sum_{m=0}^{M-1} \varepsilon_m \ge \frac{1}{2}$, so
$$\prod_{m = 0}^{M - 1} \left(1 + \frac{1}{2}\varepsilon_m\right) \;\le\; 2 \qquad \forall M \ge 1.$$
Fix any integer $T \ge 1$ and any $M \ge T$. On the event $\mathcal{B}_{M, T} := \big\{\sum_{m=0}^{M-1} \mathbf{1}_{E_m} \ge T \;\land\; \sum_{m=0}^{M-1} \mathbf{1}_{H_m} = 0\big\}$, every factor $\mathbf{1}_{H_m^c}$ equals $1$ and at least $T$ factors $\left(1 + \frac{1}{2}\mathbf{1}_{E_m}\right)$ equal $\frac{3}{2}$, so $Y_M \ge \frac{1}{2}\left(\frac{3}{2}\right)^T$. By Markov's inequality,
$$\mathbb{P}[\mathcal{B}_{M, T}] \;\le\; \frac{\mathbb{E}[Y_M]}{\frac{1}{2}(3/2)^T} \;\le\; 2 \cdot \left(\frac{2}{3}\right)^T.$$
Letting $\mathcal{B}_{\infty} := \big\{\sum_{m=0}^\infty \mathbf{1}_{E_m} = \infty \;\land\; \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\big\}$, observe that for every $T \ge 1$ the events $\mathcal{B}_{M, T}' := \big\{\sum_{m=0}^{M-1} \mathbf{1}_{E_m} \ge T \;\land\; \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\big\} \subseteq \mathcal{B}_{M, T}$ are monotone increasing in $M \ge T$ and satisfy $\mathcal{B}_{\infty} \subseteq \bigcup_{M \ge T} \mathcal{B}_{M, T}'$. By continuity of probability from below,
$$\mathbb{P}[\mathcal{B}_{\infty}] \;\le\; \lim_{M \to \infty} \mathbb{P}[\mathcal{B}_{M, T}'] \;\le\; 2 \cdot \left(\frac{2}{3}\right)^T.$$
Since this holds for every $T \ge 1$, letting $T \to \infty$ gives $\mathbb{P}[\mathcal{B}_{\infty}] = 0$. $\square$

---

## 4. Construction of the Oracle Distribution $\mu$ and Proof of Theorem 1

### 4.1 Band-Constant Languages $S_k^A$ and Disjoint Oracle Encoding

Define the squaring length sequence $t_j := 2^{2^j}$ for every integer $j \ge 0$ (so $t_0 = 2, t_1 = 4, t_2 = 16, t_3 = 256, \dots$, and $t_{j + 1} = t_j^2$). For every string $x \in \Sigma^*$ with $|x| \ge 2$, let $j(x) \ge 0$ be the unique integer such that
$$t_{j(x)} \;\le\; |x| \;<\; t_{j(x) + 1} \;=\; t_{j(x)}^2.$$
For each integer $k \ge 1$ and each band index $j \ge 0$, set $n := t_j$ and $N := t_j^3$, and define the **oracle block** $B(k, j) \subseteq \Sigma^*$ as the set of all strings of the form
$$\mathrm{code}(k, j, y_1, \dots, y_k) \;:=\; 1^k \, 0 \, 1^j \, 0 \, y_1 \, y_2 \cdots y_k, \qquad (y_1, \dots, y_k) \in \big(\{0, 1\}^N\big)^k.$$

**Fact 4.1 (Disjointness, Length Bounds, and $\Sigma_k^{\mathrm{P}}(A)$ Membership).**
1. The blocks $\{B(k, j) : k \ge 1,\, j \ge 0\}$ are pairwise disjoint, and $\mathrm{code}(k, j, y_1, \dots, y_k)$ uniquely determines $(k, j, y_1, \dots, y_k)$: the leading run $1^k 0$ fixes $k$, the next run $1^j 0$ fixes $j$ (hence $N = t_j^3$), and the remaining $k N$ bits split uniquely into $y_1, \dots, y_k \in \{0, 1\}^N$.
2. Every string $z \in B(k, j)$ has length
   $$t_j^3 \;<\; |z| \;=\; k + j + 2 + k t_j^3 \;\le\; 2k \, t_j^3$$
   (since $t_j = 2^{2^j} \ge j + 2$ for every $j \ge 0$, hence $k(t_j^3 - 1) \ge t_j^3 - 1 \ge j + 2$ for every $k \ge 1, j \ge 0$).
3. For any oracle $A \subseteq \Sigma^*$ and any $k \ge 1$, define the depth-$k$ alternating tree predicate on $B(k, j)$:
   $$F_k^{(j)}(A) \;:=\; \exists y_1 \in \{0, 1\}^N \;\forall y_2 \in \{0, 1\}^N \;\cdots\; Q_k y_k \in \{0, 1\}^N \;\Big[ \mathrm{code}(k, j, y_1, \dots, y_k) \in A \Big],$$
   where $Q_k = \exists$ if $k$ is odd and $Q_k = \forall$ if $k$ is even; and define the language
   $$S_k^A \;:=\; \Big\{x \in \Sigma^* : |x| \ge 2 \;\land\; F_k^{(j(x))}(A) = 1\Big\}.$$
   Then **$S_k^A \in \Sigma_k^{\mathrm{P}}(A)$** for every oracle $A$ and every fixed $k \ge 1$: on input $x$ ($|x| \ge 2$), computing $j = j(x)$ and $t_j$ takes deterministic time $O(|x|)$ by repeated squaring from $2$, we have $N = t_j^3 \le |x|^3$, and the alternating formula has $k$ alternations (starting with $\exists$) over strings of length $N \le |x|^3$ followed by a single $O_k(|x|^3)$-time query to $A$.

### 4.2 Definition of the Product Measure $\mu = \bigotimes_{k \ge 1,\, j \ge 0} \mathcal{D}_{k, j}$

We fix every string outside $\bigcup_{k \ge 1, j \ge 0} B(k, j)$ to lie outside $A$ (value $0$). For each $k \ge 1$ and $j \ge 0$, we define a probability distribution $\mathcal{D}_{k, j}$ on $\{0, 1\}^{B(k, j)}$ (writing $n = t_j$, $N = t_j^3$, and $M = 2^N$):

- **If $k = 1$ (any $j \ge 0$):** $B(1, j)$ has $M = 2^N$ variables. Sample $Z \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(M)$ directly.
- **If $k \ge 2$ and $j = 0$:** Set all bits of $B(k, 0)$ to $0$ deterministically (band $j = 0$ is finite and plays no role asymptotically).
- **If $k \ge 2$ and $j \ge 1$:** Since $t_j = 2^{2^j}$ and $j \ge 1$, $t_j \ge 4$, so $N = t_j^3 \ge 64$ is **exactly divisible by $4$**. Define the exact power-of-two parameter
  $$q \;:=\; 2^{-N / 4}.$$
  Starting with the complete depth-$k$ alternating tree $F^{(0)} := F_k^{(j)}$ on $V^{(0)} := B(k, j)$ (where level $r \in \{1, \dots, k\}$ has $\bigvee$ gates if $r$ is odd and $\bigwedge$ gates if $r$ is even, and every gate has fan-in $2^N$), execute $k - 1$ sequential rounds $r = 1, 2, \dots, k - 1$:
  - At round $r$, if no earlier round aborted, $F^{(r - 1)}$ is a depth-$(k + 1 - r)$ alternating tree whose bottom level (level $k + 1 - r \ge 2$) partitions the current variable set $V^{(r - 1)}$ into disjoint blocks $\mathcal{B}^{(r)}$ of sizes $\ge m_{\min} := \frac{1}{2} q \cdot 2^N = 2^{\frac{3}{4} N - 1}$ (for $r = 1$, every block has size $2^N > m_{\min}$), and every parent gate at level $k - r$ has exactly $2^N$ child blocks in $\mathcal{B}^{(r)}$.
  - Let $\sigma_r := +$ if $k + 1 - r$ is even (bottom gates are $\bigwedge$, parents are $\bigvee$), and $\sigma_r := -$ if $k + 1 - r$ is odd (bottom gates are $\bigvee$, parents are $\bigwedge$). Sample $\rho_r \sim R_{q, \mathcal{B}^{(r)}}^{\sigma_r}$ and apply the block projection $\pi(\rho_r)$ (identifying all `*` variables in each block $B \in \mathcal{B}^{(r)}$ with a single fresh variable $y_B$).
  - Define the **round-$r$ good event $\mathcal{E}_r$** to hold iff:
    1. For every block $B \in \mathcal{B}^{(r)}$: if $s_B = *$, then at least one $v \in B$ has $\rho_r(v) = *$; and if $s_B \neq *$, then at least one $v \in B$ has $\rho_r(v) = s_B$ ($0$ for $\sigma_r = +$, $1$ for $\sigma_r = -$).
    2. For every parent gate at level $k - r$ (which has $2^N$ child blocks in $\mathcal{B}^{(r)}$): at least $m_{\min} = \frac{1}{2} q \cdot 2^N = 2^{\frac{3}{4} N - 1}$ of its child blocks receive $s_B = *$.
  - **If $\mathcal{E}_r$ fails:** Abort immediately and assign $0$ to all remaining unassigned variables of $B(k, j)$.
  - **If $\mathcal{E}_r$ holds:** Every bottom block $B$ with $s_B = *$ collapses under $\pi(\rho_r)$ **exactly** to the single fresh variable $y_B$ (since $\bigwedge_{v \in V_B} y_B = y_B$ and $\bigvee_{v \in V_B} y_B = y_B$ for nonempty $V_B$), while every bottom block $B$ with $s_B \neq *$ collapses **exactly** to the identity element of its parent gate ($0$ for $\bigvee$, $1$ for $\bigwedge$) and disappears. Thus $F^{(r)} := F^{(r - 1)}|_{\pi(\rho_r)}$ is a depth-$(k - r)$ alternating tree whose bottom blocks all have size $\ge m_{\min}$ and whose higher levels $1, \dots, k - r - 1$ retain exact fan-in $2^N$.
  - **Final step (if $\mathcal{E}_{\mathrm{good}} := \bigcap_{r = 1}^{k - 1} \mathcal{E}_r$ holds):** Since $k + 1 - (k - 1) = 2$ is even, round $k - 1$ collapses level $2$ ($\bigwedge$) using $R_{q, \mathcal{B}^{(k-1)}}^+$, leaving $F^{(k - 1)} = \mathrm{OR}_{m_1'}(u_1, \dots, u_{m_1'})$ on $m_1' \ge 2^{\frac{3}{4} N - 1}$ surviving variables $u_1, \dots, u_{m_1'}$. Sample $(u_1, \dots, u_{m_1'}) \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m_1')$ independently of $(\rho_1, \dots, \rho_{k - 1})$ (and propagate each value $u_\ell \in \{0, 1\}$ back through the projections $\pi(\rho_{k-1}) \circ \dots \circ \pi(\rho_1)$ to determine all bits of $B(k, j)$).

Let $\Omega := \prod_{k = 1}^\infty \prod_{j = 0}^\infty \{0, 1\}^{B(k, j)}$ equipped with the product probability measure $\mu := \bigotimes_{k = 1}^\infty \bigotimes_{j = 0}^\infty \mathcal{D}_{k, j}$.

---

### 4.3 Lemma 2.4: Block-Collapse Probability & Single-Band One-Sided Correlation Bounds

For any integers $k \ge 1$ and $c \ge 1$, define the explicit threshold
$$n_0(k, c) \;:=\; \max\big(12,\; 4(c + 2),\; 4k + 4\big).$$

**Lemma 2.4 (Single-Band Correlation Lemma).** *Fix integers $k \ge 1$ and $c \ge 1$, and let $p(m) := m^c + c$. Fix any deterministic oracle Turing machine $V$ clocked to run in at most $p(|x|)$ steps on input $(x, w_1, \dots, w_k)$ with $|w_1| = \dots = |w_k| = p(|x|)$. Define the corresponding $\Sigma_k^{\mathrm{P}}$ and $\Pi_k^{\mathrm{P}}$ oracle predicates:*
$$M^A(x) := \exists w_1 \forall w_2 \cdots Q_k w_k \, V^A(x, w_1, \dots, w_k), \qquad N^A(x) := \forall w_1 \exists w_2 \cdots \overline{Q}_k w_k \, V^A(x, w_1, \dots, w_k)$$
*(with all quantifiers over $\{0, 1\}^{p(|x|)}$). For any band $j \ge 1$ with $n = t_j \ge n_0(k, c)$, let $\mathcal{X}_j := \{x \in \Sigma^* : t_j \le |x| < t_j^2\}$ (note $|\mathcal{X}_j| < 2^{n^2 + 1}$), and define the band events*
$$E_j^+ := \big\{\exists x \in \mathcal{X}_j,\, M^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 0\big\}, \qquad H_j^+ := \big\{\exists x \in \mathcal{X}_j,\, M^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 1\big\},$$
$$E_j^- := \big\{\exists x \in \mathcal{X}_j,\, N^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 1\big\}, \qquad H_j^- := \big\{\exists x \in \mathcal{X}_j,\, N^A(x) = 1\big\} \cap \big\{F_k^{(j)}(A) = 0\big\}.$$
*Then for **every** fixed assignment $\omega$ to all oracle blocks $A_{-B(k, j)}$ outside $B(k, j)$,*
$$\Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,E_j^+ \;\big|\; A_{-B(k, j)} = \omega\,\big] \;\le\; 2 \cdot \Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,H_j^+ \;\big|\; A_{-B(k, j)} = \omega\,\big] \;+\; 2^{-t_j^2}, \tag{C+}$$
$$\Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,E_j^- \;\big|\; A_{-B(k, j)} = \omega\,\big] \;\le\; \Pr_{Z \sim \mathcal{D}_{k, j}}\!\big[\,H_j^- \;\big|\; A_{-B(k, j)} = \omega\,\big] \;+\; 2^{-t_j^2}. \tag{C-}$$
*Moreover, for every $k \ge 1$ and every $j \ge 1$ with $t_j \ge \max(12, 4k + 4)$, $\Pr_{Z \sim \mathcal{D}_{k, j}}[F_k^{(j)}(Z) = 1] \in \left[\frac{1}{2} - 2^{-t_j^3},\; \frac{1}{2} + 2^{-t_j^3}\right]$.*

*Proof.* Fix $\omega$ arbitrarily, and write $n := t_j \ge n_0(k, c)$, $N := n^3$, $w_0 := n^{2c} + c$, and $t := n^{2c + 2}$. Notice that $w_0 = n^{2c} + c \le n^{2c + 2} = t$, and for every $x \in \mathcal{X}_j$ we have $|x| < n^2$, so $p(|x|) \le n^{2c} + c = w_0$.

**Step 1: Circuit translation.** For each $x \in \mathcal{X}_j$ and each $(w_1, \dots, w_k) \in (\{0, 1\}^{p(|x|)})^k$, the deterministic oracle computation $V^{\omega, Z}(x, w_1, \dots, w_k)$ makes at most $w_0$ adaptive queries to $Z = B(k, j)$, hence is computed by a decision tree of depth $\le w_0$ over $Z$. Every depth-$\le w_0$ decision tree can be written both as a $w_0$-DNF and as a $w_0$-CNF. Crucially, Lemma 2.1's switching bound $(6 q t)^t$ is independent of the number of clauses/terms (fan-in) of each $t$-CNF/$t$-DNF gate, so merging a converted decision tree's top gate into the level above never increases the gate count at levels $2, \dots, k$.
- For the band-level $\Sigma_k$ predicate $\widetilde{M}(Z) := \bigvee_{x \in \mathcal{X}_j} M^{\omega, Z}(x)$: choose the $w_0$-DNF representation of $V$ if $Q_k = \exists$ ($k$ odd) or the $w_0$-CNF representation if $Q_k = \forall$ ($k$ even), and merge its top gate into $Q_k$ (and merge $\bigvee_{x \in \mathcal{X}_j}$ into the top $\exists w_1$). For $k = 1$, $\widetilde{M}(Z)$ is already a $w_0$-DNF. For $k \ge 2$, $\widetilde{M}(Z)$ is an alternating depth-$(k + 1)$ circuit with top gate $\bigvee$, bottom fan-in $\le w_0 \le t$, and at most $|\mathcal{X}_j| \cdot 2^{(k - r) w_0} < 2^{n^2 + 1 + (k - r) w_0}$ gates at level $k + 1 - r$ for each $r \in \{1, \dots, k - 1\}$ (summing to at most $k \cdot 2^{n^2 + 1 + k w_0}$ gates across levels $2, \dots, k$).
- For each individual $\Pi_k$ predicate $N_x(Z) := N^{\omega, Z}(x)$ ($x \in \mathcal{X}_j$): symmetrically choose the $w_0$-CNF representation of $V$ if $\overline{Q}_k = \forall$ ($k$ odd) or the $w_0$-DNF representation if $\overline{Q}_k = \exists$ ($k$ even), and merge into $\overline{Q}_k$. For $k = 1$, each $N_x(Z)$ is already a $w_0$-CNF. For $k \ge 2$, each $N_x(Z)$ is an alternating depth-$(k + 1)$ circuit with top gate $\bigwedge$, bottom fan-in $\le w_0 \le t$, and across all $x \in \mathcal{X}_j$ ($|\mathcal{X}_j| < 2^{n^2 + 1}$) and all levels $2, \dots, k$ there are at most $k \cdot 2^{n^2 + 1 + k w_0}$ gates in total.

**Step 2: Exact arithmetic bounds for $n \ge n_0(k, c) = \max(12, 4(c + 2), 4k + 4)$.**
Since $n \ge 4(c + 2) \ge 12$, we have $N = n^3 \ge 1728$ (divisible by $4$) and $q = 2^{-N/4}$.
1. *Switching parameter:* Since $n \ge 4(c + 2)$ implies $n^2 \ge 16(c + 2)$, we have $n^3 / 8 \ge (2c + 4)n > (2c + 2)n + 3 > \log_2 6 + (2c + 2)\log_2 n$ (as $\log_2 n < n$ and $\log_2 6 < 3$). Hence $6 n^{2c + 2} \le 2^{N / 8}$, which gives
   $$6 q t \;=\; 6 n^{2c + 2} \cdot 2^{-N / 4} \;\le\; 2^{-N / 8} \;\le\; 2^{-216} \;<\; \frac{1}{4}$$
   (and in particular $q t \le \frac{1}{24}$, satisfying the hypothesis of Lemma 2.1!).
2. *Block-collapse failure bound (for $k \ge 2$):* At each round $r \in \{1, \dots, k - 1\}$, conditioned on any fixed $(\rho_1, \dots, \rho_{r-1}) \in \mathcal{E}_1 \cap \dots \cap \mathcal{E}_{r-1}$:
   - Every bottom block $B \in \mathcal{B}^{(r)}$ has size $|B| \ge m_{\min} = 2^{\frac{3}{4} N - 1}$, so $q |B| \ge 2^{\frac{1}{2} N - 1}$. Failure of Condition (1) of $\mathcal{E}_r$ for a single block has probability $(1 - q)^{|B|} \le e^{-q|B|} \le 2^{-q|B|} \le 2^{-2^{N/2 - 1}}$ (since $e > 2$). Union-bounded over at most $2^{(k - r) N} \le 2^{k N}$ blocks: $\le 2^{k N} \cdot 2^{-2^{N/2 - 1}}$.
   - Every parent gate at level $k - r$ has $2^N$ child blocks, so the number $X \sim \mathrm{Bin}(2^N, q)$ of children receiving $s_B = *$ has mean $\mu = q \cdot 2^N = 2^{\frac{3}{4} N}$. By Markov's inequality on $2^{-X}$:
     $$\Pr\!\left[X < \frac{\mu}{2}\right] \;=\; \Pr\!\left[2^{-X} > 2^{-\mu / 2}\right] \;\le\; 2^{\mu / 2} \mathbb{E}[2^{-X}] \;=\; 2^{\mu / 2} \left(1 - \frac{q}{2}\right)^{2^N} \;\le\; \left(\frac{2}{e}\right)^{\mu / 2} \;<\; 2^{-\mu / 8},$$
     where $(2/e)^{1/2} < 2^{-1/8} \iff 32 < e^4$ holds since $e > \frac{5}{2}$ and $\left(\frac{5}{2}\right)^4 = \frac{625}{16} > 32$. Since $\mu / 8 = 2^{\frac{3}{4} N - 3} \ge 2^{\frac{1}{2} N - 1}$ (for $N \ge 8$), union-bounding over at most $2^{(k - r - 1)N} \le 2^{k N}$ parent gates gives $\le 2^{k N} \cdot 2^{-2^{N/2 - 1}}$.
   - Summing both bounds over $r = 1, \dots, k - 1$ gives
     $$\Pr\!\left[\neg \mathcal{E}_{\mathrm{good}}\right] \;\le\; 2 k \cdot 2^{k N} \cdot 2^{-2^{N/2 - 1}} \;\le\; 2^{-N - 2},$$
     because $n \ge \max(12, 4k + 4)$ gives $N/2 - 1 = n^3/2 - 1 \ge 6 n^2 - 1 > 4n$, so $2^{N/2 - 1} > (2^n)^4 > n^4 > (k + 2) N > (k + 1) N + \log_2(8k)$ (since $k + 1 \le n/4$ implies $k + 2 \le n/4 + 1 < n$ for $n \ge 12$, and $\log_2(8k) < 8k < 2n < N$). Since $\Pr[F_k^{(j)} = 1 \mid \mathcal{E}_{\mathrm{good}}] = \frac{1}{2}$ and $\delta := \Pr[\neg\mathcal{E}_{\mathrm{good}}] \le 2^{-N - 2}$, we obtain $\Pr[F_k^{(j)}(Z) = 1] \in \left[\frac{1}{2}(1 - \delta),\, \frac{1}{2}(1 - \delta) + \delta\right] \subseteq \left[\frac{1}{2} - 2^{-N},\, \frac{1}{2} + 2^{-N}\right]$ immediately.
3. *Switching failure bound (for $k \ge 2$):* At each round $r \in \{1, \dots, k - 1\}$, conditioned on any fixed $(\rho_1, \dots, \rho_{r-1})$ for which $\mathcal{E}_1 \cap \dots \cap \mathcal{E}_{r-1}$ and all earlier switching steps succeeded, $\rho_r \sim R_{q, \mathcal{B}^{(r)}}^{\sigma_r}$ is fresh and unconditioned, and every level-$(k + 1 - r)$ gate of $\widetilde{M}$ (resp. of every $N_x$, $x \in \mathcal{X}_j$) is a $t$-CNF or $t$-DNF. By Lemma 2.1, each such gate fails to simplify under $\pi(\rho_r)$ to a decision tree of depth $< t$ (and hence to an opposite-type depth-2 formula of bottom fan-in $< t$, which merges into level $k - r$) with probability at most $(6 q t)^t \le 2^{-(N/8) t} = 2^{-n^{2c + 5} / 8}$. Union-bounding over all $\le k \cdot 2^{n^2 + 1 + k w_0}$ gates across all $k - 1$ rounds gives total switching failure probability at most
   $$k \cdot 2^{n^2 + 1 + k w_0} \cdot 2^{-n^{2c + 5} / 8} \;\le\; 2^{-N - 2},$$
   because $n \ge \max(12, 4(c + 2), 4k + 4)$ implies $\frac{1}{8} n^{2c + 5} \ge 18 n^{2c + 3}$, whereas $\log_2(4k) < n < n^5$, $n^2 + 1 < n^5$, $n^3 < n^5$, and $k(n^{2c} + c) \le 2 k n^{2c} < n^{2c + 1} < n^{2c + 3}$, summing to $< 4 n^{2c + 3} < 18 n^{2c + 3}$.

**Step 3: Applying Lemma 2.2 on the good event.**
- **Case $k \ge 2$:** Let $\mathcal{G}_{\mathrm{all}}^+$ (resp. $\mathcal{G}_{\mathrm{all}}^-$) be the event on $(\rho_1, \dots, \rho_{k-1})$ that $\mathcal{E}_{\mathrm{good}}$ holds and every switching step succeeds for $\widetilde{M}$ (resp. for all $\{N_x\}_{x \in \mathcal{X}_j}$). By Step 2, $\Pr[\neg\mathcal{G}_{\mathrm{all}}^\pm] \le 2^{-N - 2} + 2^{-N - 2} = 2^{-N - 1} \le \frac{1}{2} \cdot 2^{-n^2}$.
  Conditioned on any fixed $\vec{\rho} \in \mathcal{G}_{\mathrm{all}}^+$ (resp. $\vec{\rho} \in \mathcal{G}_{\mathrm{all}}^-$):
  - $F_k^{(j)}|_{\pi(\vec{\rho})} = \mathrm{OR}_{m_1'}(u_1, \dots, u_{m_1'})$ with $m_1' \ge 2^{\frac{3}{4} N - 1}$ and $u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m_1')$ independent of $\vec{\rho}$;
  - Note $t = n^{2c + 2} \le \frac{1}{6} 2^{N / 8} < \frac{1}{2} \cdot 2^{\frac{3}{4} N - 1} \le m_1' / 2$;
  - For $\Sigma_k$: $\widetilde{M}|_{\pi(\vec{\rho})}$ is a $t$-DNF on $u$, so Lemma 2.2(1) gives $\Pr_u[E_j^+ \mid \vec{\rho}] \le 2 \Pr_u[H_j^+ \mid \vec{\rho}]$. Averaging over $\vec{\rho}$ yields
    $$\Pr_Z[E_j^+] \;\le\; \Pr[\neg\mathcal{G}_{\mathrm{all}}^+] + 2 \Pr_Z[H_j^+] \;\le\; 2 \Pr_Z[H_j^+] + 2^{-n^2},$$
    proving (C+).
  - For $\Pi_k$: every $N_x|_{\pi(\vec{\rho})}$ ($x \in \mathcal{X}_j$) is a $t$-CNF on $u$, so Lemma 2.2(2) gives
    $$\Pr_u[E_j^- \mid \vec{\rho}] \;\le\; \Pr_u[H_j^- \mid \vec{\rho}] + |\mathcal{X}_j| \cdot \frac{t}{2 m_1'}.$$
    Since $|\mathcal{X}_j| < 2^{n^2 + 1}$, $t < 2^{N / 8}$, and $2 m_1' \ge 2^{\frac{3}{4} N}$, we have
    $$|\mathcal{X}_j| \cdot \frac{t}{2 m_1'} \;<\; 2^{n^2 + 1 + N/8 - 3N/4} \;=\; 2^{n^2 + 1 - \frac{5}{8} n^3} \;\le\; 2^{-n^2 - 1}$$
    (since $2 n^2 + 2 \le \frac{5}{8} n^3 \iff 16 n^2 + 16 \le 5 n^3$, which holds for all $n \ge 4$). Averaging over $\vec{\rho}$ yields
    $$\Pr_Z[E_j^-] \;\le\; \Pr[\neg\mathcal{G}_{\mathrm{all}}^-] + \Pr_Z[H_j^-] + 2^{-n^2 - 1} \;\le\; \Pr_Z[H_j^-] + 2^{-n^2},$$
    proving (C-).
- **Case $k = 1$:** No restriction rounds are needed: $Z = u \sim \mathcal{U}_{\mathrm{wt}\in\{0,1\}}(2^N)$ directly, $\widetilde{M}$ is already a $w_0$-DNF, each $N_x$ is already a $w_0$-CNF, $w_0 \le t < \frac{1}{2} 2^N$, and $|\mathcal{X}_j| \cdot \frac{w_0}{2 \cdot 2^N} < 2^{-n^2}$. Lemma 2.2 yields (C+) and (C-) directly (and $\Pr[F_1^{(j)} = 1] = \frac{1}{2}$ identically). $\square$

---

### 4.4 Proof of Theorem 1 (Residue-Class Filtration & Countable Measure-1 Intersection)

*Proof of Theorem 1.* Sample $A \sim \mu = \bigotimes_{k \ge 1,\, j \ge 0} \mathcal{D}_{k, j}$. By Fact 4.1(3), $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ for every $k \ge 1$ and every $A$. We show that each of the countably many failure events below has $\mu$-probability $0$:

1. **$S_k^A$ and $\overline{S_k^A}$ are both infinite (for each $k \ge 1$):**
   For every $j \ge 1$ with $t_j \ge \max(12, 4k + 4)$, Lemma 2.4 gives $\Pr[F_k^{(j)}(A) = 1] \in [\frac{1}{2} - 2^{-t_j^3}, \frac{1}{2} + 2^{-t_j^3}] \subseteq [\frac{1}{4}, \frac{3}{4}]$ and hence $\Pr[F_k^{(j)}(A) = 0] \in [\frac{1}{4}, \frac{3}{4}]$. Since the blocks $B(k, j)$ are mutually independent across $j$, for any $J \ge 1$ with $t_J \ge \max(12, 4k + 4)$ we have $\Pr[\forall j \ge J,\, F_k^{(j)}(A) = 0] \le \lim_{M \to \infty} (3/4)^M = 0$ and $\Pr[\forall j \ge J,\, F_k^{(j)}(A) = 1] \le \lim_{M \to \infty} (3/4)^M = 0$. Taking the countable union over $J$ shows that with $\mu$-probability $1$, both $\{j : F_k^{(j)}(A) = 1\}$ and $\{j : F_k^{(j)}(A) = 0\}$ are infinite, so $S_k^A$ and $\overline{S_k^A}$ are both infinite.

2. **$\Sigma_k^{\mathrm{P}}(A)$-simplicity and $\Pi_k^{\mathrm{P}}(A)$-immunity (for each $k \ge 1$ and each clocked machine pair $(V, c)$):**
   Fix $k \ge 1$, $c \ge 1$, and any deterministic oracle TM $V$ clocked to run in time $p(m) = m^c + c$, defining $M^A \in \Sigma_k^{\mathrm{P}}(A)$ and $N^A \in \Pi_k^{\mathrm{P}}(A)$ as in Lemma 2.4. Let $j_{\min} \ge 1$ be the least band index with $t_{j_{\min}} \ge n_0(k, c)$, and define the constant **locality step**
   $$D \;:=\; \lceil \log_2(c + 1) \rceil + 1 \;\ge\; 2.$$
   **Exact Locality Fact:** For every $j \ge 0$ and every $j' \ge j + D$, since $2^D \ge 2c + 2$ and $t_j \ge 2$, every string $z \in B(k, j')$ satisfies
   $$|z| \;>\; t_{j'}^3 \;\ge\; t_{j + D}^3 \;=\; t_j^{3 \cdot 2^D} \;\ge\; t_j^{6c + 6} \;>\; t_j^{2c} + c \;=\; p(t_j^2) \;>\; p(|x|) \qquad \forall x \in \mathcal{X}_j.$$
   Consequently, on any input $x \in \mathcal{X}_j$, neither $M^A(x)$ nor $N^A(x)$ can query **any** string in $B(k, j')$ for any $j' \ge j + D$!

   Partition $\{j \in \mathbb{N} : j \ge j_{\min}\}$ into $D$ residue classes $R_r := \{j_m(r) : m \ge 0\}$ for $r \in \{0, 1, \dots, D - 1\}$, where $j_m(r) := j_{\min} + r + m D$ (so $j_{m+1}(r) = j_m(r) + D$).

   Fix any residue class $r \in \{0, \dots, D - 1\}$, and write $j_m := j_m(r)$. Factor the product probability space as
   $$\Omega \;=\; \Omega_{\mathrm{other}} \times \prod_{m = 0}^\infty \{0, 1\}^{B(k, j_m)}, \qquad \mu \;=\; \mu_{\mathrm{other}} \otimes \bigotimes_{m = 0}^\infty \mathcal{D}_{k, j_m},$$
   where $\Omega_{\mathrm{other}}$ collects all blocks $B(k', j')$ outside $\{B(k, j_m) : m \ge 0\}$. Fix an arbitrary realization $\omega_{\mathrm{other}} \in \Omega_{\mathrm{other}}$, write $Z_m := B(k, j_m)$, and define the filtration $\mathcal{G}_{-1} := \{\emptyset, \Omega'\}$ and $\mathcal{G}_m := \sigma(Z_0, Z_1, \dots, Z_m)$ ($m \ge 0$).

   - By the Exact Locality Fact, for every $m \ge 0$ the band events $E_{j_m}^+, H_{j_m}^+, E_{j_m}^-, H_{j_m}^-$ depend **only** on $(\omega_{\mathrm{other}}, Z_0, \dots, Z_m)$ (never on $Z_{m+1}, Z_{m+2}, \dots$), so they are $\mathcal{G}_m$-measurable!
   - Because $Z_m$ is independent of $\mathcal{G}_{m - 1} = \sigma(Z_0, \dots, Z_{m-1})$ and $E_{j_m}^\pm, H_{j_m}^\pm$ do not depend on $Z_{m+1}, Z_{m+2}, \dots$, conditioning on $\mathcal{G}_{m - 1}$ is identical to conditioning on all blocks outside $B(k, j_m)$! Hence Lemma 2.4 (`C+` and `C-`) gives, pointwise on every atom of $\mathcal{G}_{m - 1}$:
     $$\Pr[E_{j_m}^+ \mid \mathcal{G}_{m-1}] \;\le\; 2 \Pr[H_{j_m}^+ \mid \mathcal{G}_{m-1}] + 2^{-t_{j_m}^2}, \qquad \Pr[E_{j_m}^- \mid \mathcal{G}_{m-1}] \;\le\; 2 \Pr[H_{j_m}^- \mid \mathcal{G}_{m-1}] + 2^{-t_{j_m}^2}.$$
   - Note that $\sum_{m = 0}^\infty 2^{-t_{j_m}^2} \le \sum_{j = 0}^\infty 2^{-t_j^2} = 2^{-4} + 2^{-16} + 2^{-256} + \dots < \frac{1}{8} < 1$, and $E_{j_m}^+ \cap H_{j_m}^+ = \emptyset$, $E_{j_m}^- \cap H_{j_m}^- = \emptyset$.
   - Applying Lemma 2.3 to $(E_{j_m}^+, H_{j_m}^+)$ and to $(E_{j_m}^-, H_{j_m}^-)$ yields, for every $\omega_{\mathrm{other}} \in \Omega_{\mathrm{other}}$:
     $$\Pr\!\left[\,\Big(\sum_{m=0}^\infty \mathbf{1}_{E_{j_m}^\pm} = \infty\Big) \;\land\; \Big(\sum_{m=0}^\infty \mathbf{1}_{H_{j_m}^\pm} = 0\Big) \;\middle|\; \omega_{\mathrm{other}}\,\right] \;=\; 0.$$
   - Integrating over $\omega_{\mathrm{other}} \sim \mu_{\mathrm{other}}$ by Fubini's theorem (each $E_{j_m}^\pm, H_{j_m}^\pm$ is a finite cylinder event depending only on blocks of length $\le p(t_{j_m}^2)$), the unconditional $\mu$-probability is $0$ for every $r \in \{0, \dots, D - 1\}$.

   Now observe the set inclusions:
   - If $L(M^A)$ is infinite and $L(M^A) \subseteq \overline{S_k^A}$, then since each $\mathcal{X}_j$ (and $\Sigma^{<2}$) is finite, $L(M^A)$ must intersect $\mathcal{X}_j$ for infinitely many $j \ge j_{\min}$, hence for infinitely many $j_m(r)$ in some residue class $r \in \{0, \dots, D - 1\}$. On every such $j_m(r)$, $L(M^A) \cap S_k^A = \emptyset$ forces $F_k^{(j_m(r))}(A) = 0$ (otherwise $\mathcal{X}_{j_m(r)} \subseteq S_k^A$), so $E_{j_m(r)}^+$ occurs infinitely often while $H_{j_m(r)}^+$ never occurs. Hence
     $$\mu\!\big(\{L(M^A) \text{ is infinite} \land L(M^A) \subseteq \overline{S_k^A}\}\big) \;\le\; \sum_{r = 0}^{D - 1} \mu\!\left(\sum_{m=0}^\infty \mathbf{1}_{E_{j_m(r)}^+} = \infty \;\land\; \sum_{m=0}^\infty \mathbf{1}_{H_{j_m(r)}^+} = 0\right) \;=\; 0.$$
   - Symmetrically, if $L(N^A)$ is infinite and $L(N^A) \subseteq S_k^A$, then $L(N^A)$ intersects $\mathcal{X}_{j_m(r)}$ infinitely often for some $r \in \{0, \dots, D - 1\}$, and $L(N^A) \subseteq S_k^A$ forces $F_k^{(j_m(r))}(A) = 1$ on every such band, so $E_{j_m(r)}^-$ occurs infinitely often while $H_{j_m(r)}^-$ never occurs. Hence
     $$\mu\!\big(\{L(N^A) \text{ is infinite} \land L(N^A) \subseteq S_k^A\}\big) \;\le\; \sum_{r = 0}^{D - 1} \mu\!\left(\sum_{m=0}^\infty \mathbf{1}_{E_{j_m(r)}^-} = \infty \;\land\; \sum_{m=0}^\infty \mathbf{1}_{H_{j_m(r)}^-} = 0\right) \;=\; 0.$$

3. **Countable union:** There are countably many levels $k \ge 1$ and countably many clocked pairs $(V, c)$ enumerating all languages in $\Sigma_k^{\mathrm{P}}(A)$ and $\Pi_k^{\mathrm{P}}(A)$ (every language in $\Sigma_k^{\mathrm{P}}(A)$ or $\Pi_k^{\mathrm{P}}(A)$ is recognized by some such pair by the standard relativized Meyer–Stockmeyer / Wrathall characterization). The countable union of all failure events in (1) and (2) has $\mu$-measure $0$. Thus $\mu$-almost every oracle $A \subseteq \Sigma^*$ — and in particular at least one oracle $A$ — satisfies Theorem 1 simultaneously for every $k \ge 1$. $\blacksquare$

---

## 5. Structural Remark: Why Independent Constant-Density Blocks Across $x \in \{0, 1\}^n$ Fail Simplicity

We record why the band-constant structure $S_k^A = \{x : F_k^{(j(x))}(A) = 1\}$ (rather than assigning an independent balanced block to every string $x \in \Sigma^*$) is mathematically necessary for any probabilistic construction:

**Proposition 5.1.** *Let $k \ge 1$ and suppose an oracle distribution makes the membership events $\{x \in S_k^A\}_{x \in \Sigma^*}$ mutually independent with constant rational probability $\Pr[x \in S_k^A] = p = a/b \in \mathbb{Q} \cap (0, 1)$ (e.g., $p = 1/2$, where $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$). Then with probability $1$, $S_k^A$ is **not** $\Sigma_k^{\mathrm{P}}(A)$-simple (and is **not** $\Pi_k^{\mathrm{P}}(A)$-immune).*

*Proof.* For each $n \ge 4$, let $K(n) := \max\big\{K \ge 1 : b^{2K} \le a^{2K} n^2 \lfloor \log_2 n \rfloor^3\big\} = \left\lfloor \log_{1/p}\!\left(n \lfloor \log_2 n \rfloor^{3/2}\right) \right\rfloor = \Theta(\log n)$, which is computable in deterministic time $\mathrm{poly}(n)$ via exact integer arithmetic and satisfies $2 \le K(n) \le 2^n$ for all $n \ge n_1$. Let $I_n \subseteq \{0, 1\}^n$ be the lexicographically first $K(n)$ strings of length $n$. Define
$$L_{\mathrm{kill}}^A \;:=\; \Big\{x \in \{0, 1\}^* : |x| \ge n_1 \;\land\; x \in I_{|x|} \;\land\; \forall y \in I_{|x|} \setminus \{x\},\; y \in S_k^A\Big\}.$$
Because $K(n) = O(\log n)$ is polynomially bounded and $\Sigma_k^{\mathrm{P}}(A)$ is closed under polynomial-size intersections (merging $K(n) - 1$ parallel quantifier blocks into a single $O(K(n) \cdot \mathrm{poly}(n))$-bit quantifier block of the same alternation depth $k$), we have $L_{\mathrm{kill}}^A \in \Sigma_k^{\mathrm{P}}(A)$. At each length $n \ge n_1$:
- $L_{\mathrm{kill}}^A \cap S_k^A \cap \{0, 1\}^n \neq \emptyset$ iff all $K(n)$ strings in $I_n$ lie in $S_k^A$, which has probability $p^{K(n)} = \Theta\!\left(\frac{1}{n (\log_2 n)^{3/2}}\right)$ — **summable** over $n$, so by the first Borel–Cantelli lemma, $L_{\mathrm{kill}}^A \cap S_k^A$ is **finite** almost surely.
- $L_{\mathrm{kill}}^A \cap \overline{S_k^A} \cap \{0, 1\}^n \neq \emptyset$ iff exactly $K(n) - 1$ strings in $I_n$ lie in $S_k^A$, which has probability $K(n)(1 - p) p^{K(n) - 1} = \Theta\!\left(\frac{1}{n (\log_2 n)^{1/2}}\right)$ — **divergent** over $n$, and independent across lengths $n$, so by the second Borel–Cantelli lemma, $L_{\mathrm{kill}}^A \cap \overline{S_k^A}$ is **infinite** almost surely.

Removing the finite set $L_{\mathrm{kill}}^A \cap S_k^A$ leaves an infinite $\Sigma_k^{\mathrm{P}}(A)$ subset of $\overline{S_k^A}$ a.s., refuting $\Sigma_k^{\mathrm{P}}(A)$-simplicity. (Replacing $y \in S_k^A$ by $y \notin S_k^A$ and $p$ by $1 - p$ produces an infinite $\Pi_k^{\mathrm{P}}(A)$ subset of $S_k^A$ a.s., refuting $\Pi_k^{\mathrm{P}}(A)$-immunity.) $\square$

---

## 6. Mechanical Verification

All core exact-arithmetic mechanisms of this proof — exact multi-block enumeration of Lemma 2.1 (including Factor-1 bijection $\Phi_{\vec{S}}$, exact probability ratios, and conditional decision-tree depth bounds), exact enumeration of Lemma 2.2 on $\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$, exact multi-step adaptive supermartingale verification of Lemma 2.3, exact integer checks of all encoding, locality, threshold $n_0(k, c)$, Chernoff, and switching inequalities in Lemma 2.4 / Theorem 1, and exact asymptotic ratio checks for Proposition 5.1 — are verified with zero floating-point arithmetic (`int` and `fractions.Fraction` only, AST-audited) in [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-2004-ph-immune-simple-oracle/verify.py).
