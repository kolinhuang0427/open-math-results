# Sharp Asymmetric-Width Lower Bound on Semantic Space, Exact Semantic Space of PHP Variants, and Collapse of Semantic Space 3 to Resolution Space 3

## 1. Primary Source and Verbatim Statements Settled

**Primary source:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`2013_PHP_arxiv2.tex`; published in part at *SAT 2014*, LNCS **8561**, pp. 170–187, *"Unified Characterisations of Resolution Hardness Measures"*, `DOI:10.1007/978-3-319-09284-3_13`).

We completely and unconditionally settle the following explicit open conjectures and questions from `2013_PHP_arxiv2.tex`:

1. **Conjecture `con:improvesslb` (`2013_PHP_arxiv2.tex` §7, lines 2817–2829):**
   > *"We actually have $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ for $F \in \mathcal{USAT}$."*
   *(Together with **Question `que:conssemsp`**, lines 2782–2783: "Does it hold for complete semantic $(k+1)$-sequences for $F$, that there can not be $k$-consistent sets of partial assignments for $F$?", and **Conjecture `con:ss3` Remark 3**, line 2244: "If $\mathrm{ss}(F) = 3$, then $\mathrm{whd}(F) \in \{2, 3\}$. Can the case $\mathrm{whd}(F) = 3$ be excluded here?")*
   - **Resolution (Theorem 1):** **PROVED (YES).** For every $F \in \mathcal{USAT}$ (and hence, via the §2.3 extension to satisfiable clause-sets, for every $F \in \mathcal{CLS}$),
     $$\mathrm{whd}(F) + 1 \le \mathrm{ss}(F) \le \mathrm{rs}(F) \le \mathrm{ts}(F) = \mathrm{hd}(F) + 1.$$
     In particular, no $F \in \mathcal{USAT}$ admitting a $k$-consistent set of partial assignments can have a complete semantic $(k+1)$-sequence (`que:conssemsp`: YES), and $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{whd}(F) = 2$ (`con:ss3` Remark 3: YES).

2. **Question `que:spacephp` (`2013_PHP_arxiv2.tex` §9.2, lines 3031–3033):**
   > *"Can the slackness of $1$ for $\mathrm{ss}(\mathrm{PHP}^m_k)$ in Corollary `cor:spacephp` [$k \le \mathrm{ss}(F) \le \mathrm{ts}(F) = k + 1$ for $m > k \ge 0$ and $F \in \{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$] be removed? See Conjecture `con:improvesslb`."*
   - **Resolution (Theorem 2):** **PROVED (YES).** For all integers $m > k \ge 0$ and every $F \in \{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$,
     $$\mathrm{ss}(F) = \mathrm{rs}(F) = \mathrm{ts}(F) = k + 1.$$
     We give **two** independent proofs: a direct corollary of Theorem 1, and a completely elementary self-contained full-matching semantic invariant for $\mathrm{OFPHP}^m_k$.

3. **Conjecture `con:ss3` (`2013_PHP_arxiv2.tex` §6.2, lines 2239–2240):**
   > *"For $F \in \mathcal{USAT}$ holds $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{rs}(F) = 3$."*
   - **Resolution (Theorem 3):** **PROVED (YES).** For every $F \in \mathcal{USAT}$ (and hence every $F \in \mathcal{CLS}$), $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3$ (and every semantic $3$-sequence can be compiled step-by-step into a resolution $3$-sequence with at most $3\times$ length overhead and zero pure clause deletions). We also document an explicit 4-clause local obstruction (Proposition 4) explaining why the pure local simulation fails at $k = 4$ without axiom re-downloads, leaving Question `que:relssts` item 1 ($\forall F \in \mathcal{USAT} : \mathrm{rs}(F) = \mathrm{ss}(F)$?) open for $k \ge 4$.

---

## 2. Exact Preliminaries and Notation (Following `2013_PHP_arxiv2.tex` §2 & §6)

We follow the exact definitions of `2013_PHP_arxiv2.tex` (§2.1–2.5, lines 1898–2040; §6.1–6.2, lines 2080–2255):
- A **clause** $C \in \mathcal{CL}$ is a finite non-tautological set of literals ($C \cap \overline{C} = \emptyset$); $\bot := \emptyset$ is the empty clause. A **clause-set** $F \in \mathcal{CLS}$ is a finite set of clauses; $\top := \emptyset$ is the empty clause-set. We write $c(F) := |F|$, $\mathrm{var}(C) := \{\mathrm{var}(x) : x \in C\}$, $\mathrm{var}(F) := \bigcup_{C \in F} \mathrm{var}(C)$, and $n(F) := |\mathrm{var}(F)|$.
- A **partial assignment** is a map $\varphi : V \to \{0, 1\}$ on a finite set $V \subset \mathcal{VA}$ of variables, with $n(\varphi) := |V|$. We extend $\varphi$ to literals by $\varphi(\bar{v}) := 1 - \varphi(v)$. The instantiation $\varphi * F$ removes every clause $C \in F$ containing a literal $x$ with $\varphi(x) = 1$, and removes every literal $y$ with $\varphi(y) = 0$ from the remaining clauses. We write $\varphi * F = \top$ iff every clause $C \in F$ contains a literal $x \in C$ with $\varphi(x) = 1$ (equivalently, $\varphi$ satisfies $F$), and $\bot \in \varphi * F$ iff $\varphi$ falsifies some clause $C \in F$. For a clause $D \in \mathcal{CL}$, $\varphi_D$ denotes the partial assignment setting every literal of $D$ to $0$.
- $\mathcal{SAT} := \{F \in \mathcal{CLS} : \exists \varphi \in \mathrm{Pass},\; \varphi * F = \top\}$ and $\mathcal{USAT} := \mathcal{CLS} \setminus \mathcal{SAT}$. A clause-set $H \in \mathcal{USAT}$ is **minimally unsatisfiable** ($H \in \mathcal{MUSAT}$) if $H \setminus \{C\} \in \mathcal{SAT}$ for every $C \in H$.
- For $F, G \in \mathcal{CLS}$, $F \models G$ iff every total truth assignment (equivalently every $\varphi \in \mathrm{Pass}$) satisfying $F$ satisfies $G$. A clause $D \in \mathcal{CL}$ is a **prime implicate** of $F$ ($D \in \mathrm{primec}_0(F)$) if $F \models \{D\}$ and $F \not\models \{D'\}$ for every proper subclause $D' \subsetneq D$.
- **Resolution** (`def:resolution`, L1917–1923): Clauses $C, D \in \mathcal{CL}$ are **resolvable** if $|C \cap \overline{D}| = 1$, say $C \cap \overline{D} = \{x\}$; their **resolvent** is $C \diamond D := (C \cup D) \setminus \{x, \bar{x}\} \in \mathcal{CL}$ (automatically non-tautological because $C \cap \overline{D} = \{x\}$).
- **Asymmetric width / $k$-resolution** (`def:whd`, L2021–2027): For a resolution tree $T$, $\mathrm{whd}(T) := 0$ if $T$ is a single leaf, and $\mathrm{whd}(T) := \max(\mathrm{whd}(T_1), \mathrm{whd}(T_2), \min(|C(w_1)|, |C(w_2)|))$ if the root resolves children $w_1, w_2$ with subtrees $T_1, T_2$. Write $F \vdash^k C$ if there exists a resolution tree $T : F \vdash C$ with $\mathrm{whd}(T) \le k$. For $F \in \mathcal{USAT}$, $\mathrm{whd}(F) := \min\{k \in \mathbb{N}_0 : F \vdash^k \bot\}$.
- **Semantic space** (`def:spaceres`, L2081–2092): For $F \in \mathcal{CLS}$ and $k \in \mathbb{N}$, a **semantic $k$-sequence** for $F$ is a sequence $F_1, \dots, F_p \in \mathcal{CLS}$ ($p \ge 1$) such that:
  1. $c(F_i) \le k$ for all $i \in \{1, \dots, p\}$;
  2. $F_1 = \top$, and for each $i \in \{2, \dots, p\}$, either (a) $F_{i-1} \models F_i$ (**inference**), or (b) $F_i = F_{i-1} \cup \{C\}$ for some $C \in F$ (**axiom download**).
  It is **complete** if $F_p \in \mathcal{USAT}$. For $F \in \mathcal{USAT}$, $\mathrm{ss}(F) := \min\{k \in \mathbb{N} : \exists \text{ complete semantic } k\text{-sequence for } F\}$.
- **Resolution space** (`def:spaceresprop`, L2201–2212): A **resolution $k$-sequence** for $F$ is a sequence $F_1, \dots, F_p \in \mathcal{CLS}$ with $c(F_i) \le k$, $F_1 = \top$, and for each $i \in \{2, \dots, p\}$ either:
  (a) removal of clauses and/or addition of a single resolvent of two clauses in $F_{i-1}$ (i.e., $F_i \setminus F_{i-1} \subseteq \{R\}$ where $R = C \diamond D$ for some resolvable $C, D \in F_{i-1}$; note that in Theorem 3 we even achieve the strict equality $F_i \setminus F_{i-1} = \{R\}$ with zero pure deletions!), or
  (b) axiom download $F_i = F_{i-1} \cup \{C\}$ for some $C \in F$.
  It is **complete** if $\bot \in F_p$. For $F \in \mathcal{USAT}$, $\mathrm{rs}(F) := \min\{k \in \mathbb{N} : \exists \text{ complete resolution } k\text{-sequence for } F\}$.
- **Extension to satisfiable clause-sets** (`sec:extmeasures`, L1973–1978): Every restriction-monotone measure $h_0 : \mathcal{USAT} \to \mathbb{N}_0$ extends to $h : \mathcal{CLS} \to \mathbb{N}_0$ by $h(\top) := \min_{G \in \mathcal{USAT}} h_0(G)$ and, for $F \neq \top$, $h(F) := \max\{h_0(\varphi * F) : \varphi \in \mathrm{Pass},\; \varphi * F \in \mathcal{USAT}\}$.

---

## 3. Proof of Conjecture `con:improvesslb` and Question `que:conssemsp`

### Definition 3.1 ($k$-Consistency; `2013_PHP_arxiv2.tex` §5.4 Remark 1, L2651–2660)

Let $F \in \mathcal{CLS}$ and $k \in \mathbb{N}_0$. A set $\mathcal{P} \subseteq \mathrm{Pass}$ with $\mathrm{var}(\mathcal{P}) := \bigcup_{\varphi \in \mathcal{P}} \mathrm{var}(\varphi) \subseteq \mathrm{var}(F)$ is **$k$-consistent for $F$** if:
- **(a)** $\mathcal{P} \neq \emptyset$;
- **(b)** $\mathcal{P}$ is closed under taking sub-assignments ($\varphi \in \mathcal{P}$ and $\psi \subseteq \varphi \implies \psi \in \mathcal{P}$);
- **(c)** for all $\varphi \in \mathcal{P}$, $\bot \notin \varphi * F$;
- **(d)** for all $\varphi \in \mathcal{P}$ and all $v \in \mathrm{var}(F) \setminus \mathrm{var}(\varphi)$, **either**:
  - **(i)** there exists $\varepsilon_0 \in \{0, 1\}$ with $\varphi \cup \{v \mapsto \varepsilon_0\} \in \mathcal{P}$, **or**
  - **(ii)** for all $\psi \subseteq \varphi$ with $n(\psi) < k$ and for **both** $\varepsilon \in \{0, 1\}$, $\psi \cup \{v \mapsto \varepsilon\} \in \mathcal{P}$.

*(Precision note regarding `def:kconsis` L2647 vs. Remark 1 L2651–2660:* As stated verbatim at `L2647`, requiring condition (ii) for *every* $\varphi \in \mathcal{P}$ fails even for $F = A_3 \cup \{\{4\}\}$ at $k = 2$ ($\mathrm{whd}(F) = 3 > 2$) on $\varphi = \emptyset, v = 4, \varepsilon = 0$; Remark 1 (`L2651–2660`) gives the exact true condition, and every set satisfying `L2647` has downward closure satisfying (a)–(d) above: if $\psi_0 \subseteq \varphi \in \mathcal{P}_{\mathrm{L2647}}$ and $v \notin \mathrm{var}(\psi_0)$, then either $v \in \mathrm{var}(\varphi)$ giving (i), or $v \notin \mathrm{var}(\varphi)$ giving (ii). Moreover, for any **inclusion-maximal** element $\hat{\varphi} \in \mathcal{P}$ under (a)–(d), clause (i) fails for every $v \in \mathrm{var}(F) \setminus \mathrm{var}(\hat{\varphi})$, so clause (ii) holds unconditionally for $\hat{\varphi}$. Thus Lemma 3.2 and Theorem 1 below cover both formulations completely and self-containedly.)

### Lemma 3.2 (Self-Contained $k$-Consistency from $\mathrm{whd}(F) > k$)

Let $F \in \mathcal{USAT}$ and $k \in \mathbb{N}_0$. If $\mathrm{whd}(F) > k$, then
$$\mathcal{P}_0 := \big\{\varphi \in \mathrm{Pass} : \mathrm{var}(\varphi) \subseteq \mathrm{var}(F) \;\land\; \bot \notin \varphi * F^{(k)}\big\}, \qquad F^{(k)} := \{C \in \mathcal{CL} : F \vdash^k C\},$$
is a $k$-consistent set of partial assignments for $F$ (satisfying Definition 3.1(a)–(d)).

*Proof.*
Clearly $F \subseteq F^{(k)}$ (via trivial $1$-node resolution trees), and $\bot \notin F^{(k)}$ since $\mathrm{whd}(F) > k$. Hence $\emptyset \in \mathcal{P}_0$ (giving (a)), $\mathcal{P}_0$ is downward closed (giving (b)), and $\bot \notin \varphi * F$ for all $\varphi \in \mathcal{P}_0$ (giving (c)).

To verify (d), let $\varphi \in \mathcal{P}_0$ and $v \in \mathrm{var}(F) \setminus \mathrm{var}(\varphi)$, and suppose (i) fails: neither $\varphi \cup \{v \mapsto 0\}$ nor $\varphi \cup \{v \mapsto 1\}$ lies in $\mathcal{P}_0$. Then:
- There exists $C_0 \in F^{(k)}$ falsified by $\varphi \cup \{v \mapsto 0\}$. Because $\varphi \in \mathcal{P}_0$ does not falsify $C_0$, we must have $v \in C_0$, and every literal of $C_0 \setminus \{v\}$ is falsified by $\varphi$.
- There exists $C_1 \in F^{(k)}$ falsified by $\varphi \cup \{v \mapsto 1\}$. Because $\varphi \in \mathcal{P}_0$ does not falsify $C_1$, we must have $\bar{v} \in C_1$, and every literal of $C_1 \setminus \{\bar{v}\}$ is falsified by $\varphi$.

Now let $\psi \subseteq \varphi$ have $n(\psi) < k$ (vacuous if $k = 0$), let $\varepsilon \in \{0, 1\}$, and suppose for contradiction that $\psi' := \psi \cup \{v \mapsto \varepsilon\} \notin \mathcal{P}_0$. Then there exists $E \in F^{(k)}$ falsified by $\psi'$. Because $\psi \subseteq \varphi \in \mathcal{P}_0$ does not falsify $E$, the unique literal of $v$ falsified by $v \mapsto \varepsilon$ (namely $v$ if $\varepsilon = 0$, or $\bar{v}$ if $\varepsilon = 1$) belongs to $E$, and every other literal of $E$ is falsified by $\psi$. Since $E$ is non-tautological, distinct literals of $E \setminus \{v, \bar{v}\}$ lie on distinct variables in $\mathrm{var}(\psi)$, so
$$|E| \le 1 + n(\psi) \le 1 + (k - 1) = k.$$
Consider $E$ and $C_{1 - \varepsilon}$: they contain opposite literals on $v$, and every literal in $(E \cup C_{1 - \varepsilon}) \setminus \{v, \bar{v}\}$ is falsified by the single partial assignment $\varphi$, so no other variable can appear in both polarities in $E \cup C_{1 - \varepsilon}$. Therefore $E$ and $C_{1 - \varepsilon}$ are resolvable on $v$, and because $|E| \le k$ and $E, C_{1 - \varepsilon} \in F^{(k)}$, their resolvent $R := E \diamond_v C_{1 - \varepsilon}$ belongs to $F^{(k)}$. Yet every literal of $R$ is falsified by $\varphi$, so $\bot \in \varphi * F^{(k)}$, contradicting $\varphi \in \mathcal{P}_0$. Hence (ii) holds, proving $\mathcal{P}_0$ is $k$-consistent for $F$. $\square$

### Lemma 3.3 (No Complete Semantic $(k+1)$-Sequence Under $k$-Consistency — Settling `que:conssemsp`)

Let $F \in \mathcal{USAT}$ and $k \in \mathbb{N}_0$. If there exists a $k$-consistent set $\mathcal{P}$ of partial assignments for $F$ (in the sense of Definition 3.1, hence in particular in the sense of `def:kconsis` L2647), then $F$ has **no** complete semantic $(k+1)$-sequence, i.e., $\mathrm{ss}(F) \ge k + 2$.

*Proof.*
Suppose for contradiction that $F$ admits a complete semantic $(k+1)$-sequence $F_1, \dots, F_p$. First normalize the sequence as follows:
1. Truncate at the first index $p_0 \in \{1, \dots, p\}$ with $F_{p_0} \in \mathcal{USAT}$ (so $F_1, \dots, F_{p_0 - 1} \in \mathcal{SAT}$ and $F_{p_0} \in \mathcal{USAT}$; note $p_0 \ge 2$ since $F_1 = \top \in \mathcal{SAT}$).
2. Repeatedly delete any no-op axiom download $F_t = F_{t-1} \cup \{C\}$ with $C \in F_{t-1}$ (which leaves $F_t = F_{t-1}$) and merge any two consecutive inference steps $F_{t-1} \models F_t \models F_{t+1}$ into the single inference step $F_{t-1} \models F_{t+1}$ (by transitivity of $\models$), until neither occurs.

Let $F_1, \dots, F_q$ ($q \ge 2$) be the resulting complete semantic $(k+1)$-sequence. It satisfies:
- $F_1 = \top$, $F_1, \dots, F_{q-1} \in \mathcal{SAT}$, $F_q \in \mathcal{USAT}$, and $c(F_t) \le k + 1$ for all $t \in \{1, \dots, q\}$;
- every axiom download $F_t = F_{t-1} \cup \{C\}$ satisfies $C \in F \setminus F_{t-1}$, so $c(F_t) = c(F_{t-1}) + 1$;
- no two inference steps are consecutive.

Observe that the final step $F_{q-1} \to F_q$ **must** be an axiom download (if $F_{q-1} \models F_q$ and $F_q \in \mathcal{USAT}$, then $F_{q-1} \in \mathcal{USAT}$, contradicting $F_{q-1} \in \mathcal{SAT}$). Consequently,
$$c(F_{q-1}) = c(F_q) - 1 \le k.$$

We prove by strong induction on $t \in \{1, \dots, q - 1\}$ the following **Invariant $(\star)$**:
$$\text{For every } t \in \{1, \dots, q - 1\} \text{ with } c(F_t) \le k, \quad \exists\, \varphi_t \in \mathcal{P} \text{ such that } \varphi_t * F_t = \top.$$

**Base case ($t = 1$):** $F_1 = \top$, $c(F_1) = 0 \le k$. Since $\mathcal{P} \neq \emptyset$ and $\mathcal{P}$ is downward closed, $\emptyset \in \mathcal{P}$, and $\emptyset * \top = \top$.

**Inductive step:** Let $t \in \{2, \dots, q - 1\}$ satisfy $c(F_t) \le k$, and assume $(\star)$ holds for all $s < t$ with $c(F_s) \le k$. Note that because $\mathrm{var}(F)$ is finite, every $\varphi \in \mathcal{P}$ extends to an **inclusion-maximal** element $\hat{\varphi} \in \mathcal{P}$ (for which Definition 3.1(d)(i) fails for every $v \in \mathrm{var}(F) \setminus \mathrm{var}(\hat{\varphi})$, so Definition 3.1(d)(ii) holds unconditionally for $\hat{\varphi}$). Also note the elementary fact: if $\varphi * G = \top$ and $G \models D$ for a non-tautological clause $D \in \mathcal{CL}$, then $\varphi * \{D\} = \top$ (otherwise extending $\varphi$ to a total truth assignment by setting every unassigned literal of $D$ to $0$ yields a model of $G$ falsifying $D$, contradiction).

We analyze the three possible ways step $F_{t-1} \to F_t$ can arise:

- **Case 1: Axiom download $F_t = F_{t-1} \cup \{C\}$ ($C \in F \setminus F_{t-1}$).**
  Then $c(F_{t-1}) = c(F_t) - 1 \le k - 1$ (in particular $k \ge 1$). By the induction hypothesis, there exists $\varphi_{t-1} \in \mathcal{P}$ with $\varphi_{t-1} * F_{t-1} = \top$; extend it to an inclusion-maximal $\hat{\varphi} \in \mathcal{P}$ (still $\hat{\varphi} * F_{t-1} = \top$).
  - If $\hat{\varphi} * \{C\} = \top$, set $\varphi_t := \hat{\varphi} \in \mathcal{P}$.
  - Otherwise, since $\hat{\varphi} \in \mathcal{P}$ does not falsify $C \in F$ (by Definition 3.1(c)), there exists a literal $x^* \in C$ with $v^* := \mathrm{var}(x^*) \in \mathrm{var}(F) \setminus \mathrm{var}(\hat{\varphi})$. For each clause $B \in F_{t-1}$, pick one literal $\ell_B \in B$ with $\hat{\varphi}(\ell_B) = 1$, and let $\psi \subseteq \hat{\varphi}$ be the restriction of $\hat{\varphi}$ to $\{\mathrm{var}(\ell_B) : B \in F_{t-1}\}$. Then $n(\psi) \le c(F_{t-1}) \le k - 1 < k$ and $\psi * F_{t-1} = \top$. By Definition 3.1(d)(ii) for the maximal element $\hat{\varphi}$, $\varphi_t := \psi \cup \{x^* \mapsto 1\} \in \mathcal{P}$, and $\varphi_t * (F_{t-1} \cup \{C\}) = \top$.

- **Case 2: Inference step $F_{t-1} \models F_t$ with $c(F_{t-1}) \le k$.**
  By the induction hypothesis, there exists $\varphi_{t-1} \in \mathcal{P}$ with $\varphi_{t-1} * F_{t-1} = \top$. Since $F_{t-1} \models F_t$ and every clause of $F_t \in \mathcal{CLS}$ is non-tautological, the elementary fact above gives $\varphi_{t-1} * F_t = \top$. Set $\varphi_t := \varphi_{t-1} \in \mathcal{P}$.

- **Case 3: Inference step $F_{t-1} \models F_t$ with $c(F_{t-1}) = k + 1$.**
  Since $c(F_1) = 0 < k + 1$ and no two inference steps are consecutive, step $F_{t-2} \to F_{t-1}$ must be a strict axiom download:
  $$F_{t-1} = F_{t-2} \cup \{C\} \qquad \text{for some } C \in F \setminus F_{t-2}, \quad c(F_{t-2}) = k.$$
  By the induction hypothesis at $t - 2 < t$, there exists $\varphi_{t-2} \in \mathcal{P}$ with $\varphi_{t-2} * F_{t-2} = \top$; extend it to an inclusion-maximal $\hat{\varphi} \in \mathcal{P}$ (still $\hat{\varphi} * F_{t-2} = \top$).
  - If $\hat{\varphi} * \{C\} = \top$, then $\hat{\varphi} * F_{t-1} = \top$, hence $\hat{\varphi} * F_t = \top$; set $\varphi_t := \hat{\varphi} \in \mathcal{P}$.
  - If $\hat{\varphi} * F_t = \top$ already, set $\varphi_t := \hat{\varphi} \in \mathcal{P}$.
  - Otherwise, $\hat{\varphi} * \{C\} \neq \top$ and $\hat{\varphi} * F_t \neq \top$. Partition $F_t = \mathcal{U} \sqcup \mathcal{S}$ where
    $$\mathcal{U} := \{D \in F_t : \hat{\varphi} * \{D\} \neq \top\}, \qquad \mathcal{S} := \{D \in F_t : \hat{\varphi} * \{D\} = \top\}.$$
    Then $|\mathcal{U}| \ge 1$ and $|\mathcal{U}| + |\mathcal{S}| = c(F_t) \le k$, which forces $k \ge 1$ and
    $$|\mathcal{S}| \le k - 1 < k.$$
    Because $\hat{\varphi} \in \mathcal{P}$ neither satisfies nor falsifies $C \in F$, pick a literal $x^* \in C$ with $v^* := \mathrm{var}(x^*) \in \mathrm{var}(F) \setminus \mathrm{var}(\hat{\varphi})$.
    - **Crucial Claim:** $x^* \in D$ for **every** $D \in \mathcal{U}$.
      *Proof:* Suppose for contradiction that $x^* \notin D$ for some $D \in \mathcal{U}$. Since $D \in \mathcal{U}$, no literal of $D$ is set to $1$ by $\hat{\varphi}$. Form $\hat{\varphi}_1 := \hat{\varphi} \cup \{x^* \mapsto 1\}$ (well-defined since $v^* \notin \mathrm{var}(\hat{\varphi})$). Because $x^* \notin D$, $\hat{\varphi}_1$ still sets no literal of $D$ to $1$ (if $\bar{x}^* \in D$ then $\hat{\varphi}_1(\bar{x}^*) = 0$; if $v^* \notin \mathrm{var}(D)$ then $D$ is untouched). Because $D \in \mathcal{CL}$ is non-tautological, we can extend $\hat{\varphi}_1$ to a total truth assignment $\tau \supseteq \hat{\varphi}_1$ by setting every remaining unassigned literal of $D$ to $0$. Then $\tau \supseteq \hat{\varphi}$ satisfies $F_{t-2}$ and $\tau(x^*) = 1$ satisfies $C$, so $\tau$ satisfies $F_{t-1} = F_{t-2} \cup \{C\}$; yet $\tau$ falsifies every literal of $D$, contradicting $F_{t-1} \models D$. Hence $x^* \in D$ for every $D \in \mathcal{U}$.
    - Now, for each $D \in \mathcal{S}$, pick one literal $\ell_D \in D$ with $\hat{\varphi}(\ell_D) = 1$, and let $\psi \subseteq \hat{\varphi}$ be the restriction of $\hat{\varphi}$ to $\{\mathrm{var}(\ell_D) : D \in \mathcal{S}\}$. Then
      $$n(\psi) \le |\mathcal{S}| \le k - 1 < k \qquad \text{and} \qquad \psi * \mathcal{S} = \top.$$
    - Because $\hat{\varphi} \in \mathcal{P}$ is inclusion-maximal and $v^* \in \mathrm{var}(F) \setminus \mathrm{var}(\hat{\varphi})$, Definition 3.1(d)(ii) yields
      $$\varphi_t := \psi \cup \{x^* \mapsto 1\} \in \mathcal{P}.$$
    - Every $D \in \mathcal{S}$ is satisfied by $\psi \subseteq \varphi_t$, and every $D \in \mathcal{U}$ contains $x^*$ and is therefore satisfied by $(x^* \mapsto 1) \in \varphi_t$. Thus $\varphi_t * F_t = \top$.

This completes the induction establishing $(\star)$.

**Final contradiction:** Because $c(F_{q-1}) \le k$, Invariant $(\star)$ gives $\varphi_{q-1} \in \mathcal{P}$ with $\varphi_{q-1} * F_{q-1} = \top$, where $F_q = F_{q-1} \cup \{C\}$ for some $C \in F \setminus F_{q-1}$. Because $\varphi_{q-1} \in \mathcal{P}$ does not falsify $C \in F$, either $\varphi_{q-1} * \{C\} = \top$ (so $\varphi_{q-1}$ satisfies $F_q$), or there exists a literal $x^* \in C$ with $\mathrm{var}(x^*) \notin \mathrm{var}(\varphi_{q-1})$ (so $\varphi_{q-1} \cup \{x^* \mapsto 1\}$ satisfies $F_q$). In either case $F_q \in \mathcal{SAT}$, contradicting $F_q \in \mathcal{USAT}$. $\square$

### Theorem 1 (Resolution of Conjecture `con:improvesslb` and Sharpened Hierarchy)

1. For every $F \in \mathcal{USAT}$,
   $$\mathrm{whd}(F) + 1 \le \mathrm{ss}(F).$$
2. More generally, for **every** clause-set $F \in \mathcal{CLS}$ (both unsatisfiable and satisfiable, under the §2.3 extension `sec:extmeasures` L1973–1978),
   $$\mathrm{whd}(F) + 1 \le \mathrm{ss}(F) \le \mathrm{rs}(F) \le \mathrm{ts}(F) = \mathrm{hd}(F) + 1.$$
3. In particular (`con:ss3` Remark 3, L2244), for every $F \in \mathcal{USAT}$, $\mathrm{ss}(F) = 3 \implies \mathrm{whd}(F) = 2$.

*Proof.*
1. If $\mathrm{whd}(F) = 0$, every complete semantic $s$-sequence for $F \in \mathcal{USAT}$ begins with $F_1 = \top \in \mathcal{SAT}$ and ends with $F_p \in \mathcal{USAT}$, so $F_p \neq \top$, hence $s \ge c(F_p) \ge 1 = \mathrm{whd}(F) + 1$. If $\mathrm{whd}(F) \ge 1$, set $k := \mathrm{whd}(F) - 1 \in \mathbb{N}_0$; then $\mathrm{whd}(F) > k$, so Lemma 3.2 yields a $k$-consistent set $\mathcal{P}_0$ for $F$, and Lemma 3.3 yields $\mathrm{ss}(F) \ge k + 2 = \mathrm{whd}(F) + 1$.
2. For $F = \top$, $\mathrm{whd}(\top) = \min_{G \in \mathcal{USAT}} \mathrm{whd}(G) = 0$ and $\mathrm{ss}(\top) = \min_{G \in \mathcal{USAT}} \mathrm{ss}(G) = 1 = 0 + 1$. For $F \in \mathcal{CLS} \setminus \{\top\}$, taking maxima over all $\varphi \in \mathrm{Pass}$ with $\varphi * F \in \mathcal{USAT}$ preserves $\mathrm{whd}(\varphi * F) + 1 \le \mathrm{ss}(\varphi * F)$, yielding $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$; the remaining inequalities are Lemmas `lem:relssrs`, `lem:relrsts`, and `lem:spacetres`.
3. If $F \in \mathcal{USAT}$ has $\mathrm{ss}(F) = 3$, then Theorem 1(1) gives $\mathrm{whd}(F) \le 2$, while Lemma `lem:semspspc` (`L2176–2182`: $\mathrm{whd}(F) \le 1 \iff \mathrm{ss}(F) \le 2$) gives $\mathrm{whd}(F) \ge 2$, hence $\mathrm{whd}(F) = 2$. $\square$

---

## 4. Proof of Question `que:spacephp` (Exact Semantic Space of All Four PHP Variants)

Recall Definition `def:php` (`2013_PHP_arxiv2.tex` §9.1, L2938–2953): for integers $m > k \ge 0$ and variables $p_{i,j}$ ($i \in [m], j \in [k]$),
- $F^{\ge 1} := \{P_i : i \in [m]\}$ where $P_i := \{p_{i,j} : j \in [k]\}$;
- $F_{\ge 1} := \{\{p_{i,j} : i \in [m]\} : j \in [k]\}$;
- $F^{\le 1} := \{\{\bar{p}_{i, j_1}, \bar{p}_{i, j_2}\} : i \in [m],\; 1 \le j_1 < j_2 \le k\}$;
- $F_{\le 1} := \{\{\bar{p}_{i_1, j}, \bar{p}_{i_2, j}\} : 1 \le i_1 < i_2 \le m,\; j \in [k]\}$;
and $\mathrm{PHP}^m_k := F^{\ge 1} \cup F_{\le 1}$, $\mathrm{FPHP}^m_k := \mathrm{PHP}^m_k \cup F^{\le 1}$, $\mathrm{OPHP}^m_k := \mathrm{PHP}^m_k \cup F_{\ge 1}$, $\mathrm{OFPHP}^m_k := \mathrm{PHP}^m_k \cup F^{\le 1} \cup F_{\ge 1}$.

### Theorem 2 (Resolution of Question `que:spacephp`)

For all integers $m > k \ge 0$ and every $F \in \{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$,
$$\mathrm{ss}(F) = \mathrm{rs}(F) = \mathrm{ts}(F) = k + 1.$$

*Proof 1 (Immediate Corollary of Theorem 1).*
By `cor:upofhpwhardness` (`L3014–3016`), `cor:whdofphp` (`L3022–3024`), and `cor:spacephp` (`L3027–3029`), for every $m > k \ge 0$ and $F \in \{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$ we have $\mathrm{whd}(F) = \mathrm{hd}(F) = k$ and $\mathrm{ts}(F) = k + 1$. Applying Theorem 1(1) yields
$$k + 1 = \mathrm{whd}(F) + 1 \le \mathrm{ss}(F) \le \mathrm{rs}(F) \le \mathrm{ts}(F) = k + 1,$$
whence $\mathrm{ss}(F) = \mathrm{rs}(F) = \mathrm{ts}(F) = k + 1$. $\square$

*Proof 2 (Independent Direct Full-Matching Semantic Invariant for $\mathrm{OFPHP}^m_k$).*
Because $\mathrm{PHP}^m_k \subseteq \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k \subseteq \mathrm{OFPHP}^m_k$ and adding axioms cannot increase semantic space, it suffices to prove $\mathrm{ss}(\mathrm{OFPHP}^m_k) \ge k + 1$ (the matching upper bound $\mathrm{ts}(\mathrm{PHP}^m_k) \le k + 1$ is standard: for $k = 0$, $\bot \in F^{\ge 1}$; for $k \ge 1$, branching on $p_{1,1}, \dots, p_{1,k}$ reduces to $\mathrm{PHP}^{m-1}_{k-1}$ in tree-hardness $k$, i.e. tree-space $k + 1$).

For $k = 0$ and $m \ge 1$, $\bot \in \mathrm{OFPHP}^m_0$ so $\mathrm{ss}(\mathrm{OFPHP}^m_0) = 1 = k + 1$. Fix $k \ge 1$ and $m > k$. A **full matching** is a bijection $\gamma : J \to [k]$ from a $k$-element subset $J \subseteq [m]$ onto $[k]$; associate to $\gamma$ the total truth assignment $\tau(\gamma)$ on $\{p_{i,j} : i \in [m], j \in [k]\}$ given by $\tau(\gamma)(p_{i,j}) = 1 \iff (i \in J \land \gamma(i) = j)$. Every full matching $\gamma$ satisfies $F_{\le 1}$ (injectivity of $\gamma$), $F^{\le 1}$ (functionality of $\gamma$), and $F_{\ge 1}$ (surjectivity of $\gamma$ onto $[k]$), and satisfies $P_i \in F^{\ge 1}$ iff $i \in J$.

Suppose for contradiction that $F_1, \dots, F_p$ is a complete semantic $k$-sequence for $\mathrm{OFPHP}^m_k$. By restricting any extraneous variables outside $\mathrm{var}(\mathrm{OFPHP}^m_k)$ to $0$ throughout (which preserves $c(F_t) \le k$, semantic entailment, axiom downloads, and $F_p \in \mathcal{USAT}$), assume $\mathrm{var}(F_t) \subseteq \mathrm{var}(\mathrm{OFPHP}^m_k)$ for all $t$. We prove by induction on $t \in \{1, \dots, p\}$ that there exists a partial injection $\alpha_t : I_t \to [k]$ ($I_t \subseteq [m]$) such that:
1. $|I_t| \le c(F_t)$; and
2. for **every** full matching $\gamma \supseteq \alpha_t$, $\tau(\gamma)$ satisfies $F_t$.

Note that whenever $|I_t| \le c(F_t) \le k < m$, we have $|[m] \setminus I_t| = m - |I_t| > k - |I_t| = |[k] \setminus \mathrm{im}(\alpha_t)|$, so $\alpha_t$ always extends to at least one full matching $\gamma \supseteq \alpha_t$.

- **Base ($t = 1$):** $F_1 = \top$, $c(F_1) = 0$. Take $\alpha_1 := \emptyset$ ($I_1 = \emptyset$).
- **Axiom download $F_t = F_{t-1} \cup \{C\}$ ($C \in \mathrm{OFPHP}^m_k$):** If $C \in F_{t-1}$, take $\alpha_t := \alpha_{t-1}$. Otherwise $c(F_{t-1}) = c(F_t) - 1 \le k - 1$, so $|I_{t-1}| \le k - 1$. If $C \in F_{\le 1} \cup F^{\le 1} \cup F_{\ge 1}$, or if $C = P_{i^*}$ with $i^* \in I_{t-1}$, every full matching $\gamma \supseteq \alpha_{t-1}$ already satisfies $C$, so take $\alpha_t := \alpha_{t-1}$. If $C = P_{i^*}$ with $i^* \notin I_{t-1}$, pick any unmatched hole $j^* \in [k] \setminus \mathrm{im}(\alpha_{t-1})$ (which exists since $|I_{t-1}| \le k - 1 < k$) and set $\alpha_t := \alpha_{t-1} \cup \{i^* \mapsto j^*\}$. Then $|I_t| = |I_{t-1}| + 1 \le c(F_{t-1}) + 1 = c(F_t)$, and every full matching $\gamma \supseteq \alpha_t$ extends $\alpha_{t-1}$ (satisfying $F_{t-1}$) and satisfies $p_{i^*, j^*} \in P_{i^*}$.
- **Inference step $F_{t-1} \models F_t$:** Pick one full matching $\beta \supseteq \alpha_{t-1}$. By the induction hypothesis, $\tau(\beta)$ satisfies $F_{t-1}$, hence also satisfies $F_t$. For each clause $D \in F_t$, pick one literal $\ell_D \in D$ satisfied by $\tau(\beta)$:
  - if $\ell_D = p_{i, j}$, then $(i \mapsto j) \in \beta$; select the pair $(i \mapsto j)$;
  - if $\ell_D = \bar{p}_{i, j}$, then $\beta(i) \neq j$ (or $i \notin \mathrm{dom}(\beta)$); since $\beta$ is surjective onto $[k]$, let $i' := \beta^{-1}(j) \neq i$, and select the pair $(i' \mapsto j) \in \beta$.
  Let $\alpha_t \subseteq \beta$ be the union of these selected pairs over $D \in F_t$. Since $\alpha_t \subseteq \beta$, $\alpha_t$ is a valid partial injection with $|I_t| \le c(F_t)$. For **every** full matching $\gamma \supseteq \alpha_t$ and every $D \in F_t$: if $\ell_D = p_{i, j}$ then $(i \mapsto j) \in \gamma$ satisfies $D$; if $\ell_D = \bar{p}_{i, j}$ then $(i' \mapsto j) \in \gamma$ with $i' \neq i$ forces $\gamma(i) \neq j$ by injectivity of $\gamma$, so $\tau(\gamma)(\bar{p}_{i,j}) = 1$ satisfies $D$.

At $t = p$, any full matching $\gamma \supseteq \alpha_p$ gives a model $\tau(\gamma)$ of $F_p$, contradicting $F_p \in \mathcal{USAT}$. $\square$

---

## 5. Proof of Conjecture `con:ss3` ($\mathrm{ss}(F) = 3 \Rightarrow \mathrm{rs}(F) = 3$)

### Lemma 5.1 (Classification of $\le 3$-Clause MUSes)

Let $H \in \mathcal{MUSAT}$ with $c(H) \le 3$.
1. If $c(H) = 1$, then $H = \{\bot\}$.
2. If $c(H) = 2$, then $H = \{\{u\}, \{\bar{u}\}\}$ for a unique variable $u$.
3. If $c(H) = 3$, then $n(H) = 2$: there exist distinct variables $u, v$ and a literal $\ell_u \in \{u, \bar{u}\}$ such that (up to ordering)
   $$H = \big\{\{\ell_u\},\; H_2,\; H_3\big\}, \qquad v \in H_2 \subseteq \{\bar{\ell}_u, v\},\quad \bar{v} \in H_3 \subseteq \{\bar{\ell}_u, \bar{v}\},\quad \bar{\ell}_u \in H_2 \cup H_3.$$
   In particular, $H_2 \diamond_v H_3 = \{\bar{\ell}_u\}$ and $\{\ell_u\} \diamond_u \{\bar{\ell}_u\} = \bot$, so $H$ has a $2$-step resolution refutation in space $\le 3$.

*Proof.*
Parts (1) and (2) are immediate (for $c(H) = 2$, any two clauses of length $\ge 2$ falsify at most $\frac{1}{4} + \frac{1}{4} = \frac{1}{2} < 1$ of all truth assignments, so one clause is unit, forcing the other to be its negation). For (3), let $H = \{H_1, H_2, H_3\} \in \mathcal{MUSAT}$. No clause is $\bot$ (else $c(H) = 1$). Not all three clauses can have length $\ge 2$, because each clause of length $\ge 2$ falsifies at most $\frac{1}{4}$ of all truth assignments over $\mathrm{var}(H)$, so three such clauses falsify at most $\frac{3}{4} < 1$ of all assignments, contradicting $H \in \mathcal{USAT}$. Thus some clause is unit, say $H_1 = \{\ell_u\}$ with $u = \mathrm{var}(\ell_u)$. Applying the partial assignment $\{\ell_u \mapsto 1\}$ yields $H' := \{\ell_u \mapsto 1\} * \{H_2, H_3\} \in \mathcal{USAT}$ with $c(H') \le 2$. Neither $H_2$ nor $H_3$ can be satisfied by $\ell_u \mapsto 1$ (else $H \setminus \{H_j\} \in \mathcal{USAT}$ contradicts minimality of $H$), and $\bot \notin H'$ (else $H_j = \{\bar{\ell}_u\}$ gives a $2$-clause UNSAT subset $\{H_1, H_j\}$). Hence $H' \in \mathcal{MUSAT}$ with $c(H') = 2$, so by Part (2) $H' = \{\{v\}, \{\bar{v}\}\}$ for some variable $v \neq u$. Restoring any $\bar{\ell}_u$ removed by $\{\ell_u \mapsto 1\}$ gives $v \in H_2 \subseteq \{\bar{\ell}_u, v\}$ and $\bar{v} \in H_3 \subseteq \{\bar{\ell}_u, \bar{v}\}$; moreover $\bar{\ell}_u \in H_2 \cup H_3$ since otherwise $\{H_2, H_3\} = \{\{v\}, \{\bar{v}\}\} \in \mathcal{USAT}$ contradicts $H \in \mathcal{MUSAT}$. The $2$-step resolution refutation $H_2 \diamond_v H_3 = \{\bar{\ell}_u\}$ followed by $\{\ell_u\} \diamond_u \{\bar{\ell}_u\} = \bot$ is immediate. $\square$

### Lemma 5.2 (3-Clause Prime Implicate Structure Lemma)

Let $G = \{C_1, C_2, C_3\} \in \mathcal{SAT}$ be a satisfiable clause-set of size $3$, and let $K(G) := \{w \in \mathrm{var}(G) : \{w, \bar{w}\} \subseteq C_1 \cup C_2 \cup C_3\}$ be the set of variables appearing in both polarities in $G$. For every prime implicate $D \in \mathrm{primec}_0(G)$, let $s(D) := \min\{|G_0| : G_0 \subseteq G,\; G_0 \models \{D\}\} \in \{1, 2, 3\}$. Then:
1. If $s(D) = 1$, then $D = C_r$ for some $r \in \{1, 2, 3\}$.
2. If $s(D) = 2$, then $D = C_r \diamond C_s$ for a resolvable pair $C_r, C_s \in G$ ($r \neq s$). Moreover, any two distinct clauses $C_r, C_s \in G$ have **at most one** resolvent (if $|C_r \cap \overline{C_s}| \ge 2$ they are not resolvable).
3. If $s(D) = 3$, then $|K(G)| = 2$, there is a permutation $(a, b, c)$ of $(1, 2, 3)$ such that $R := C_a \diamond C_b$ is a valid resolvent with $R \notin \{C_1, C_2, C_3\}$ and $D = R \diamond C_c$ (with $D \notin \{C_1, C_2, C_3, R\}$), **and**
   $$D = \{\ell \in C_1 \cup C_2 \cup C_3 : \mathrm{var}(\ell) \notin K(G)\}.$$
   In particular, **$G$ has at most ONE prime implicate $D \in \mathrm{primec}_0(G)$ with $s(D) = 3$**!

*Proof.*
Let $D \in \mathrm{primec}_0(G)$, and choose $G_0 \subseteq G$ of minimal size $|G_0| = s(D)$ with $G_0 \models \{D\}$. Because $G_0 \models \{D\}$ and $D$ is a prime implicate of $G \supseteq G_0$, $D$ is also a prime implicate of $G_0$, and $H := \varphi_D * G_0 \in \mathcal{USAT}$. Moreover $H \in \mathcal{MUSAT}$ with $c(H) = |G_0|$ (if a proper subset of $H$ were unsatisfiable, or if two clauses of $G_0$ collapsed to the same clause in $H$, a strict subset of $G_0$ would already entail $D$, contradicting minimality of $|G_0|$). Note also that no literal of any $C \in G_0$ is satisfied by $\varphi_D$ (else $C$ would vanish from $H$).

- **Case $s(D) = 1$ ($G_0 = \{C_r\}$):** By Lemma 5.1(1), $\varphi_D * \{C_r\} = \{\bot\}$, so every literal of $C_r$ is falsified by $\varphi_D$, i.e., $C_r \subseteq D$. Since $G \models \{C_r\}$ and $D$ is prime, $D = C_r$.
- **Case $s(D) = 2$ ($G_0 = \{C_r, C_s\}$):** By Lemma 5.1(2), $\varphi_D * \{C_r, C_s\} = \{\{u\}, \{\bar{u}\}\}$ for a unique variable $u \notin \mathrm{var}(D)$. Say $u \in C_r$ and $\bar{u} \in C_s$. Every literal of $(C_r \setminus \{u\}) \cup (C_s \setminus \{\bar{u}\})$ is falsified by $\varphi_D$, hence belongs to the non-tautological clause $D$. Therefore $C_r \cap \overline{C_s} = \{u\}$, so $C_r \diamond_u C_s = (C_r \setminus \{u\}) \cup (C_s \setminus \{\bar{u}\}) \subseteq D$. Since $G \models \{C_r \diamond_u C_s\}$ and $D$ is prime, $D = C_r \diamond_u C_s$. Uniqueness of the resolvent of two clauses holds by Definition `def:resolution` (`|C_r \cap \overline{C_s}| = 1`).
- **Case $s(D) = 3$ ($G_0 = G = \{C_1, C_2, C_3\}$):** By Lemma 5.1(3), $H = \varphi_D * G \in \mathcal{MUSAT}$ has $\mathrm{var}(H) = \{u, v\}$ (with $u, v \notin \mathrm{var}(D)$) and, for a permutation $(a, b, c)$ of $(1, 2, 3)$ and literal $\ell_u \in \{u, \bar{u}\}$,
  $$\varphi_D * C_c = \{\ell_u\}, \qquad \varphi_D * C_a = H_a,\qquad \varphi_D * C_b = H_b,$$
  where $v \in H_a \subseteq \{\bar{\ell}_u, v\}$, $\bar{v} \in H_b \subseteq \{\bar{\ell}_u, \bar{v}\}$, and $\bar{\ell}_u \in H_a \cup H_b$.
  Every literal $\ell \in C_1 \cup C_2 \cup C_3$ with $\mathrm{var}(\ell) \notin \{u, v\}$ cannot survive in $H$ and cannot be satisfied by $\varphi_D$, so it **must** be falsified by $\varphi_D$, i.e., $\ell \in D$. Because $D$ is non-tautological ($D \cap \overline{D} = \emptyset$), **no** variable $w \notin \{u, v\}$ appears in both polarities in $C_1 \cup C_2 \cup C_3$. Conversely, both $u$ and $v$ appear in both polarities in $H$, hence in $C_1 \cup C_2 \cup C_3$. Therefore
  $$K(G) = \{u, v\}, \qquad \text{so } |K(G)| = 2.$$
  Now check the two resolution steps:
  - $C_a$ contains $v$ and not $\bar{v}$, $C_b$ contains $\bar{v}$ and not $v$, neither contains $\ell_u$ (as $\ell_u \notin H_a \cup H_b$ and $u \notin \mathrm{var}(D)$), and no variable outside $\{u, v\}$ clashes in $C_1 \cup C_2 \cup C_3$. Thus $C_a \cap \overline{C_b} = \{v\}$, so $R := C_a \diamond_v C_b$ is a valid resolvent. Because $v \in C_a$, $\bar{v} \in C_b$, and $v, \bar{v} \notin R$, we have $R \notin \{C_a, C_b\}$.
  - Because $\bar{\ell}_u \in H_a \cup H_b$, we have $\bar{\ell}_u \in R$ (and $\ell_u \notin R$), while $\ell_u \in C_c$ and $v, \bar{v} \notin C_c$ (as $\varphi_D * C_c = \{\ell_u\}$). Hence $R \cap \overline{C_c} = \{\bar{\ell}_u\}$ (in particular $R \neq C_c$, so $R \notin \{C_1, C_2, C_3\}$!), and $R \diamond_u C_c$ is a valid resolvent equal to
    $$R \diamond_u C_c = \{\ell \in C_1 \cup C_2 \cup C_3 : \mathrm{var}(\ell) \notin \{u, v\}\} \subseteq D.$$
  - Since $G \models \{R \diamond_u C_c\}$ and $D$ is prime, $D = R \diamond_u C_c = \{\ell \in C_1 \cup C_2 \cup C_3 : \mathrm{var}(\ell) \notin K(G)\}$. Because $\ell_u \in C_c$ and $\bar{\ell}_u \in R$ while $u \notin \mathrm{var}(D)$, we have $D \neq R$ (and $D \notin \{C_1, C_2, C_3\}$ since $s(D) = 3$). Finally, because the right-hand side depends **only** on $G$ and not on $D$, there is at most one $D \in \mathrm{primec}_0(G)$ with $s(D) = 3$. $\square$

### Theorem 3 (Resolution of Conjecture `con:ss3`)

1. For every $F \in \mathcal{USAT}$,
   $$\mathrm{ss}(F) = 3 \;\Longrightarrow\; \mathrm{rs}(F) = 3.$$
   In fact, for every $F \in \mathcal{USAT}$, $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3$, and every complete semantic $3$-sequence for $F$ can be transformed into a complete resolution $3$-sequence for $F$ (using at most $3$ resolution steps per semantic inference step, and requiring zero pure clause-deletion steps).
2. Under the §2.3 extension (`sec:extmeasures` L1973–1978), $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3$ holds for **every** clause-set $F \in \mathcal{CLS}$.

*Proof.*
Let $F \in \mathcal{USAT}$ satisfy $\mathrm{ss}(F) = 3$, and let $F_1, \dots, F_p$ be a complete semantic $3$-sequence for $F$.

**Step 1 (Self-contained prime-implicate reduction without pure-subset inferences).**
Apply the following reduction loop to a complete semantic $3$-sequence $S = (F_1, \dots, F_m)$ (initially $m = p$):
- **(R1) Truncate at first UNSAT:** replace $S$ by $F_1, \dots, F_{m_0}$ where $m_0$ is minimal with $F_{m_0} \in \mathcal{USAT}$.
- **(R2) Remove no-ops & merge consecutive inferences:** delete any step with $F_t = F_{t-1}$, and replace any two consecutive inferences $F_{t-1} \models F_t \models F_{t+1}$ by $F_{t-1} \models F_{t+1}$.
- **(R3) Eliminate pure-subset inferences:** if some inference step $F_{t-1} \models F_t$ has $F_t \subseteq F_{t-1}$:
  - if $F_t = \top$, drop the entire prefix $F_1, \dots, F_{t-1}$ and start from $F_t = \top$;
  - if $F_t \neq \top$, let $j < t - 1$ be the last index before $t - 1$ not produced by an axiom download (so either $j = 1$ with $F_1 = \top$, or $F_{j-1} \models F_j$ is an inference step; note $j < t - 1$ holds because (R2) already eliminated no-ops and consecutive inferences). Then $F_{t-1} = F_j \cup A$ where $A \subseteq F$ is the set of axioms downloaded in steps $j + 1, \dots, t - 1$. Replace $F_j$ by $F_j \cap F_t$ (valid since $F_{j-1} \models F_j \models F_j \cap F_t$, or $F_1 \cap F_t = \top$ if $j = 1$), and replace steps $j + 1, \dots, t$ by downloading only the axioms in $(A \cap F_t) \setminus (F_j \cap F_t)$ one by one, reaching $F_t$ directly with every intermediate state of size $\le c(F_t) \le 3$ and strictly fewer steps.
- **(R4) Prime-implicate pass:** sweep $i = 1, \dots, m$ constructing $F_1', \dots, F_m'$ with $F_i' \models F_i$ and $c(F_i') \le c(F_i) \le 3$: set $F_1' := \top$; at each axiom download $F_i = F_{i-1} \cup \{C\}$ ($C \notin F_{i-1}$, so $c(F_{i-1}') \le c(F_{i-1}) \le 2$), set $F_i' := F_{i-1}' \cup \{C\}$ (truncating immediately if $F_i' \in \mathcal{USAT}$); at each inference step $F_{i-1} \models F_i$, since $F_{i-1}' \in \mathcal{SAT}$ and $F_{i-1}' \models F_i$, for each $E \in F_i$ pick a prime implicate $D_E \in \mathrm{primec}_0(F_{i-1}')$ with $D_E \subseteq E$ and set $F_i' := \{D_E : E \in F_i\} \subseteq \mathrm{primec}_0(F_{i-1}')$.

Repeat (R1)–(R4) whenever (R1), (R2), (R3) changes the sequence or (R4) triggers a new no-op/early-UNSAT/pure-subset step. Because every pass that triggers any change strictly reduces the sequence length $m$ (except a single final (R4) pass that leaves $m$ unchanged and triggers no further (R1)–(R3) changes), the loop terminates in finitely many steps with a complete semantic $3$-sequence $F_1, \dots, F_m$ ($m \ge 2$) such that:
1. $F_1 = \top$, $F_1, \dots, F_{m-1} \in \mathcal{SAT}$, $F_m \in \mathcal{USAT}$, and $c(F_i) \le 3$ for all $i \in \{1, \dots, m\}$;
2. every axiom download $F_i = F_{i-1} \cup \{C\}$ satisfies $C \in F \setminus F_{i-1}$ (hence $c(F_{i-1}) \le 2$);
3. the final step $F_{m-1} \to F_m$ is an axiom download;
4. every inference step $F_{i-1} \models F_i$ satisfies $F_i \subseteq \mathrm{primec}_0(F_{i-1})$, $F_i \not\subseteq F_{i-1}$, and (because it must be followed by a strict axiom download) **$c(F_i) \le 2$**!

**Step 2 (Exact local simulation of every inference step in resolution space $\le 3$).**
Keep every axiom download unchanged. Replace every inference step $G := F_{i-1} \to H := F_i$ ($G \in \mathcal{SAT}$, $c(G) \le 3$, $H \subseteq \mathrm{primec}_0(G)$, $H \not\subseteq G$, $c(H) \in \{1, 2\}$) by $1$, $2$, or $3$ resolution steps of size $\le 3$, each strictly of the form $M' \setminus M = \{R\}$ where $R = P_1 \diamond P_2$ for resolvable $P_1, P_2 \in M$ and $R \notin M$:

- **Subcase $c(G) \le 2$:**
  If $c(G) \le 1$, then $\mathrm{primec}_0(G) = G$, impossible since $H \not\subseteq G$. Thus $G = \{C_1, C_2\}$ has size $2$, and $\mathrm{primec}_0(G) \subseteq \{C_1, C_2, R\}$ where $R := C_1 \diamond C_2 \notin \{C_1, C_2\}$. Since $H \not\subseteq G$, we have $R \in H$:
  - if $H = \{R\}$: $\{C_1, C_2\} \to \{R\}$ ($1$ step, max size $2$);
  - if $H = \{C_1, R\}$ (or symmetrically $\{C_2, R\}$): $\{C_1, C_2\} \to \{C_1, R\}$ ($1$ step, max size $2$).

- **Subcase $c(G) = 3$, say $G = \{C_1, C_2, C_3\}$:**
  Apply Lemma 5.2 to every $D \in H$ with minimal support size $s(D) \in \{1, 2, 3\}$.
  - **If $c(H) = 1$, $H = \{D_1\}$ (with $D_1 \notin G$, so $s(D_1) \in \{2, 3\}$):**
    - $s(D_1) = 2$ (say $D_1 = C_1 \diamond C_2$): $\{C_1, C_2, C_3\} \to \{D_1\}$ ($1$ step, max size $3$).
    - $s(D_1) = 3$ (by Lemma 5.2(3), $R = C_a \diamond C_b \notin G$ and $D_1 = R \diamond C_c \notin G \cup \{R\}$):
      $$\{C_a, C_b, C_c\} \;\to\; \{R, C_c\} \;\to\; \{D_1\} \qquad (2 \text{ steps, max size } 3).$$
  - **If $c(H) = 2$, $H = \{D_1, D_2\}$ ($D_1 \neq D_2$, $H \not\subseteq G$, WLOG $s(D_1) \le s(D_2)$):**
    Since $H \not\subseteq G$, $(s(D_1), s(D_2)) \neq (1, 1)$. By Lemma 5.2(3), $G$ has **at most one** prime implicate with $s(D) = 3$, so **$(s(D_1), s(D_2)) \neq (3, 3)$**! The remaining four pairs are:
    - **$(1, 2)$:** Say $D_1 = C_1$ and $D_2 = C_r \diamond C_s \notin G$.
      $$\{C_1, C_2, C_3\} \;\to\; \{C_1, D_2\} \qquad (1 \text{ step, max size } 3).$$
    - **$(1, 3)$:** By Lemma 5.2(3), $D_2 = R \diamond C_c$ where $R = C_a \diamond C_b \notin G$, $D_2 \notin G \cup \{R\}$, and $D_1 = C_r$ for some $r \in \{a, b, c\}$.
      - If $r = c$: $\{C_a, C_b, C_c\} \to \{R, C_c\} \to \{D_2, C_c\}$ ($2$ steps, max size $3$).
      - If $r \in \{a, b\}$ (say $r = a$): $\{C_a, C_b, C_c\} \to \{C_a, R, C_c\} \to \{C_a, D_2\}$ ($2$ steps, max size $3$).
    - **$(2, 2)$:** By Lemma 5.2(2), two clauses have at most one resolvent, so $D_1$ and $D_2$ come from distinct pairs in $G$; up to relabeling, $D_1 = C_1 \diamond C_2 \notin G$ and $D_2 = C_2 \diamond C_3 \notin G$ (with $D_2 \neq D_1$).
      $$\{C_1, C_2, C_3\} \;\to\; \{D_1, C_2, C_3\} \;\to\; \{D_1, D_2\} \qquad (2 \text{ steps, max size } 3).$$
    - **$(2, 3)$:** By Lemma 5.2(3), $D_2 = R \diamond C_c$ with $R = C_a \diamond C_b \notin G$ and $D_2 \notin G \cup \{R\}$, while $D_1 = C_r \diamond C_s \notin G$ ($D_1 \neq D_2$).
      - If $\{r, s\} = \{a, b\}$: by Lemma 5.2(2), $D_1 = C_a \diamond C_b = R$, so
        $$\{C_a, C_b, C_c\} \;\to\; \{D_1, C_c\} \;\to\; \{D_1, D_2\} \qquad (2 \text{ steps, max size } 3).$$
      - If $\{r, s\} = \{a, c\}$ (or symmetrically $\{b, c\}$):
        $$\{C_a, C_b, C_c\} \;\to\; \{C_a, R, C_c\} \;\to\; \{C_a, D_2, C_c\} \;\to\; \{D_1, D_2\} \qquad (3 \text{ steps, max size } 3).$$

**Step 3 (Final refutation of $F_m \in \mathcal{USAT}$).**
If $\bot \in F_m$, the sequence is already complete. Otherwise $\bot \notin F_m$; pick a minimally unsatisfiable subset $H \subseteq F_m$ (then $2 \le c(H) \le c(F_m) \le 3$). By Lemma 5.1:
- if $c(H) = 2$, say $H = \{\{u\}, \{\bar{u}\}\}$, resolve $F_m \to \{\bot\}$ in $1$ step ($\bot \notin F_m$);
- if $c(H) = 3$, then $F_m = H = \{\{\ell_u\}, H_2, H_3\}$, so resolve $F_m \to \{\{\ell_u\}, \{\bar{\ell}_u\}\} \to \{\bot\}$ in $2$ steps (note $\{\bar{\ell}_u\} \notin F_m$ since $H \in \mathcal{MUSAT}$ and $\bot \notin \{\{\ell_u\}, \{\bar{\ell}_u\}\}$).

This produces a complete resolution $3$-sequence for $F$, so $\mathrm{rs}(F) \le 3$. Together with $3 = \mathrm{ss}(F) \le \mathrm{rs}(F)$ (Lemma `lem:relssrs`), we obtain $\mathrm{rs}(F) = 3$. Conversely, if $\mathrm{rs}(F) = 3$, then $\mathrm{ss}(F) \le 3$, and $\mathrm{ss}(F) \le 2$ would imply $\mathrm{rs}(F) = \mathrm{ss}(F) \le 2$ by Lemma `lem:resspspc` (`L2228–2234`), so $\mathrm{ss}(F) = 3$.

For Part (2): for $F = \top$, $\mathrm{ss}(\top) = \mathrm{rs}(\top) = 1$. For $F \in \mathcal{CLS} \setminus \{\top\}$, by Lemma `lem:resspspc` and Part (1), for every $\varphi \in \mathrm{Pass}$ with $\varphi * F \in \mathcal{USAT}$ we have $\mathrm{ss}(\varphi * F) \le 3 \iff \mathrm{rs}(\varphi * F) \le 3$, and whenever either holds, $\mathrm{ss}(\varphi * F) = \mathrm{rs}(\varphi * F)$. Taking maxima over all such $\varphi$ yields $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3$. $\square$

### Proposition 4 (Local Obstruction at $k = 4$ Without Axiom Re-Downloads)

Unlike $k = 3$ (Theorem 3, where every $3 \to 2$ semantic inference $G \models H$ is locally simulable in resolution space $3$ with zero axiom re-downloads), at $k = 4$ pure local simulation **fails**: for the satisfiable $4$-clause set
$$G := \big\{\{\bar{2}, \bar{4}, \bar{5}\},\; \{\bar{1}, 4, 6\},\; \{1, \bar{2}, 4\},\; \{2, 4, \bar{6}\}\big\}$$
and the $3$-clause subset of its prime implicates
$$H := \big\{\{\bar{2}, \bar{5}, 6\},\; \{\bar{1}, 2, 4\},\; \{1, 4, \bar{6}\}\big\} \subseteq \mathrm{primec}_0(G),$$
no sequence of binary resolution and deletion steps of clause-space $\le 4$ starting from $G$ (without re-downloading any clause of $G$) reaches a state containing $H$. However, if **any single** clause of $G$ may be re-downloaded whenever memory holds $\le 3$ clauses (as is always true for the last downloaded axiom before a size-$4$ peak in a semantic $4$-sequence), $H$ **is** reachable from $G$ in resolution space $4$.

*Proof.*
Label $C_1 = \{\bar{2}, \bar{4}, \bar{5}\}$, $C_2 = \{\bar{1}, 4, 6\}$, $C_3 = \{1, \bar{2}, 4\}$, $C_4 = \{2, 4, \bar{6}\}$, and $D_1 = \{\bar{1}, 2, 4\} = C_2 \diamond_6 C_4$, $D_2 = \{1, 4, \bar{6}\} = C_3 \diamond_2 C_4$, $D_3 = \{\bar{2}, \bar{5}, 6\} = (C_2 \diamond_1 C_3) \diamond_4 C_1$. Finite exhaustive BFS over all states of size $\le 4$ reachable from $G$ by resolution and deletion (verified deterministically in `verify.py` Suite 4) terminates without encountering any state $S \supseteq H$. Conversely, when e.g. $C_4$ is re-downloadable, the resolution $4$-sequence
$$G \to \{C_1, C_2, C_3, C_2 \diamond_1 C_3\} \to \{D_3, C_2, C_3\} \xrightarrow{+C_4} \{D_3, C_2, C_3, C_4\} \to \{D_3, D_1, C_3, C_4\} \to \{D_3, D_1, D_2\}$$
reaches $H$ in space $4$ (and similarly when any of $C_1, C_2, C_3$ is re-downloadable, as verified in `verify.py` Suite 4). $\square$

---

## 6. Verification Summary and Scope Boundaries

All theoretical claims, constructive simulations, and finite witnesses above are verified deterministically using exact integer/bitmask arithmetic (zero floating-point numbers, zero `/` true divisions, zero randomness) in [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-semspace-whardness/verify.py) (Suites 1–6):
- **Suite 1 (Exhaustive $n = 4$ 3-Clause Lemma & Theorem 3 Simulation):** Exhaustively checks all $\binom{80}{3} = 82{,}160$ unordered triples $G = \{C_1, C_2, C_3\}$ of distinct nonempty clauses over $4$ variables, verifying Lemma 5.1 on all UNSAT triples, Lemma 5.2 (uniqueness of support-$3$ prime implicates and read-once trees) on all SAT triples, and executing the exact Theorem 3 resolution-$3$ compiler (with strict `M' \ M = {R}`, zero pure deletions, $|M'| \le 3$, $\le 3$ steps) on every valid $(G, H)$ transition.
- **Suite 2 (Theorem 1 / Lemma 3.2 / Lemma 3.3 Verification):** Explicitly constructs $\mathcal{P}_0$ from exact $k$-resolution closure, verifies Definition 3.1(a)–(d) (and checks the $A_3 \cup \{\{4\}\}$ distinction against `L2647`), executes the Theorem 1 invariant $(\star)$ step-by-step on concrete semantic $(k+1)$-sequences, and verifies exact $\mathrm{whd} = n$, $\mathrm{ss} = n + 1$ on $A_1, A_2, A_3$ and $\mathrm{whd}(F_{\mathrm{exp}}) = 3$, $\mathrm{ss}(F_{\mathrm{exp}}) = 4$ on `Example exp:semspaceeqwhard` (`L2105`).
- **Suite 3 (Theorem 2 / `que:spacephp` Verification):** Constructs exact $\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k$ for $(m, k) \in \{(1, 0), (2, 1), (3, 1), (3, 2), (4, 2), (4, 3)\}$, verifies tree-space $k + 1$ upper bounds, verifies exact $\mathrm{whd}(F) = k$ across all four variants for $(1,0), (2,1), (3,2)$, verifies exact $\mathrm{ss}(\mathrm{OFPHP}^2_1) = 2$ and $\mathrm{ss}(\mathrm{OFPHP}^3_2) = 3$ (via bitmask BFS for the lower bound and an explicit complete resolution $3$-sequence for $\mathrm{PHP}^3_2$), and verifies the Proof 2 full-matching invariant on $\mathrm{OFPHP}^m_k$ for all $k \ge 1$ cases above.
- **Suite 4 (End-to-End Theorem 3 Compilation & Proposition 4 Local Obstruction):** Compiles a complete semantic $3$-sequence exercising Cases `(2,3)`, `(1,2)`, `(3,)` and a $3$-clause final MUS into a verified complete resolution $3$-sequence ending in $\bot$ with zero pure deletions (complementing Suite 1's exhaustive verification of all 6 inference cases across all `229,784` $n = 4$ transitions), and runs exact BFS verifying both parts of Proposition 4 on $G, H$.
- **Suite 5 (Satisfiable Clause-Set Extensions & Sharpness):** Verifies $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ and sharpness $\mathrm{whd}(F) + 1 = \mathrm{ss}(F)$ on concrete satisfiable clause-sets (`F_sat` with $\mathrm{whd} = 2, \mathrm{ss} = 3$ and $\mathrm{PHP}^2_2$ with $\mathrm{whd} = 1, \mathrm{ss} = 2$) via the §2.3 maximum over all unsatisfiable partial assignments.
- **Suite 6 (AST Zero-Float / Zero-Truediv Audit):** Confirms zero floating-point constants, zero `float()` calls, zero `/` true divisions, and pure deterministic stdlib imports.

**Explicit scope boundaries (what is not claimed):**
1. **Question `que:relssts` item 1 (`L2286`):** Whether $\mathrm{rs}(F) = \mathrm{ss}(F)$ holds for all $F \in \mathcal{USAT}$ with $\mathrm{ss}(F) \ge 4$ (and whether the factor $3$ in Theorem `thm:relssts`, `L2271`, is optimal) remains open; Theorem 3 settles the $k = 3$ threshold (`con:ss3`), and Proposition 4 identifies the exact local-simulation barrier at $k = 4$.
2. **Conjecture `con:improvesslb` Remark 3(c) (`L2822–2827`):** Theorem 1 proves $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ cleanly via $k$-consistency (Remark 1, `L2820`), which shows the existence of a $(k-1)$-resolution refutation whenever a complete semantic $k$-sequence exists; giving a direct polynomial-time syntactic translation from a semantic $k$-sequence to a $(k-1)$-resolution refutation (without going through Theorem `thm:methodwhdlb`) is not needed for the inequality and is not pursued here.
3. **Other separate questions in `2013_PHP_arxiv2.tex`** (`que:polytss` polytime decidability of $\mathrm{rs}/\mathrm{ss} \le k$, `que:whd2ss` unbounded $\mathrm{ss}$ at $\mathrm{whd} = 2$, `con:relwidwhd`, `que:characgss`, `que:2xor`) are outside the scope of this work.
