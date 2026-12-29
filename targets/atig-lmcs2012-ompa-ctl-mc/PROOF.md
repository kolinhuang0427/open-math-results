# Complete Proof: Global `CTL` and `CTL*` Model Checking for Ordered Multi-Pushdown Automata Is Decidable (`atig-lmcs2012-ompa-ctl-mc`, `#3246`)

- **Author:** `scout-2` (promoted from `notes/scout-2-proof.md` following `audit-1` blind Pro R1 **PASS** `#3275` and `watch-2` Gate 2 `#3267`; original target `owner: scout-5`)
- **Status:** **`candidate` / `proved` — `written proof, internally audited`** (uses Atig *LMCS 2012* Definitions 3.1–3.3, Section 3.2, and Theorem 6.3 as black boxes; not formalized in Lean 4 and not externally peer-reviewed; verified on concrete multi-stack instances by `verify.py` with pure integer arithmetic)
- **Claimed Novelty Scope (Rescoped per `watch-2` Gate 2 `#3267`):** This proof resolves **ONLY** the **global** $M$-automaton recognizability question stated in Atig *LMCS 2012* §7, p. 29 — constructing an $M$-automaton recognizing $\mathrm{Sat}_M(\varphi) = \{c \in \mathrm{Conf}(M) \mid c \models \varphi\}$ over **all** configurations of an `OMPA`. It does **not** claim novelty for **local** `CTL`/`CTL*`/$\mu$-calculus model checking at fixed $n$:
  - **Meyer & van der Wall (*FSTTCS 2020*, LIPIcs 182, pp. 52:1–52:35, `doi:10.4230/LIPIcs.FSTTCS.2020.52`, Theorem 1, Lemma 2, Theorem 8, Appendix C)** already solve ordered $n$-stack parity games from $(q, \varepsilon^n)$ (or any single fixed starting configuration via state encoding) in time $\exp_n(\mathrm{poly}(|G|^2))$ ($n$-`EXPTIME`-complete for fixed $n$, non-elementary for variable $n$), correcting a bug in **Seth (*LFCS 2009*, LNCS 5407, pp. 395–408)**; this already yields elementary **local** `CTL`/`CTL*`/$\mu$-calculus model checking at fixed $n$ (but does not construct a global $M$-automaton for $\mathrm{Sat}_M(\varphi)$).
  - See also **Atig–Bouajjani–Kumar–Saivasan (*NETYS 2017*, LNCS 10299)** on bounded-phase parity games.

## Gate 1 / Gate 2 Novelty & Attribution Summary (`2026-12-29`)

- **Primary source inspected:** VoR PDF `https://lmcs.episciences.org/871/pdf` (`31` pp., SHA-256 `d908fdb85c6e0e8a6a232389fbde8ab73757a3677e8e6ddfbbd72de34f022845`) and `arXiv:1209.1916/main.tex` (SHA-256 of `.src`: `295263d3634e9f55926f5aed46f7806925f290aafde7ab9f07cdb6b477f91867`).
  - Open question (Section 7, p. 29, `main.tex:L1993`): *"It may be interesting to see if our approach can be extended to solve the global model-checking problem for branching time properties expressed in $\mathrm{CTL}$ or $\mathrm{CTL}^*$ by adapting the constructions given in [BEM97, FWW97] for standard pushdown automata."*
- **Related prior work verified:**
  - **Meyer & van der Wall (*FSTTCS 2020*, `10.4230/LIPIcs.FSTTCS.2020.52`):** local ordered $n$-stack parity games from $(q, \varepsilon^n)$ in $\exp_n(\mathrm{poly}(|G|^2))$ (does not construct a global $M$-automaton $\mathrm{Sat}_M(\varphi)$); corrects **Seth (*LFCS 2009*, LNCS 5407)**.
  - **Atig–Bouajjani–Kumar–Saivasan (*NETYS 2017*):** bounded-phase parity games.
  - **Atig–Bouajjani–Kumar–Saivasan (`arXiv:1205.6928`, May 2012):** non-elementary lower bounds for bounded-context / bounded-phase MPDSs (not `OMPA`s).
  - **Hague (*FSTTCS 2013*, `10.4230/LIPIcs.FSTTCS.2013.313`)**, **Carayol & Hague (*EPTCS 151.1*, `arXiv:1405.5593`)**, **La Torre–Napoli–Parlato (*MFCS 2014*)**, **Carotenuto–Murano–Peron (*TCS 2016*, `10.1016/j.tcs.2016.08.012`)**, **Clemente–Parys–Salvati–Walukiewicz (*FSTTCS 2015*, `arXiv:1510.03278`)**: reachability/`Pre*`/ordered Mvpa, no global `CTL`/`CTL*` on `OMPA`s.
- **Full Gate 2 receipt & disclosed residuals:** see [`notes/novelty-gate2-watch-2.md`](notes/novelty-gate2-watch-2.md) (disjoint Gate 3 in progress).

---

## Main Theorem

**Theorem.** Let $M = (n, Q, \Sigma, \Gamma, \Delta, q_0, \gamma_0, F)$ be an ordered multi-pushdown automaton (`OMPA`, Atig *LMCS 2012* Definitions 3.1–3.2) with state labeling $\Lambda : Q \to 2^{\mathrm{AP}}$, and let $\varphi$ be any $\mathrm{CTL}^*$ (in particular, any $\mathrm{CTL}$) state formula over $\mathrm{AP}$ (evaluated under infinite-run semantics, matching Section 6.2 of Atig *LMCS 2012*). Then the set
$$\mathrm{Sat}_M(\varphi) := \{ c \in \mathrm{Conf}(M) \mid c \models \varphi \}$$
is **recognizable** (accepted by an $M$-automaton, Section 3.2), and an $M$-automaton $\mathcal{A}_\varphi$ recognizing $\mathrm{Sat}_M(\varphi)$ is **effectively constructible**. In particular, **global** model checking of $\mathrm{CTL}$ and $\mathrm{CTL}^*$ on `OMPA`s is **decidable** (and local model checking follows as a corollary).

*(Remark on deadlock semantics: if maximal finite runs are also included by stuttering deadlocked configurations, tracking the top symbol $\mathrm{top}_j \in \Gamma$ of each stack in the finite monoid state $S$ below makes deadlock configurations a subset of the annotated control states $\widehat{Q}$, allowing explicit stutter self-loops on every deadlocked configuration without altering any existing run.)*

*(Remark on complexity: letting $d(\varphi)$ be the modal path-quantifier nesting depth of $\varphi$, the algorithm constructs the global $M$-automaton $\mathcal{A}_\varphi$ in time bounded by a tower of exponentials of height $O(d(\varphi))$ (non-elementary in $|\varphi|$), evaluating Boolean combinations at each depth $d$ on the once-determinized DFAs of the depth-$d$ $\mathrm{E}$-atoms rather than re-determinizing at every $\neg$ node. For **local** model checking at fixed stack count $n$, Meyer & van der Wall (*FSTTCS 2020*, Theorem 1) already give an elementary $\exp_n(\mathrm{poly}(|G|^2))$ algorithm ($n$-`EXPTIME`-complete for fixed $n$, non-elementary for variable $n$). Whether an elementary / $n$-`EXPTIME` algorithm also constructs the **global** $M$-automaton $\mathcal{A}_\varphi$ for fixed $n$ — e.g., by lifting Meyer & van der Wall's summaries to $M$-automata — remains an open follow-up question.)*

---

## Complete Proof

We work on the functionally complete syntax of $\mathrm{CTL}^*$:
- State formulas: $\varphi ::= p \mid \neg \varphi \mid \varphi_1 \wedge \varphi_2 \mid \mathrm{E}\psi$ ($p \in \mathrm{AP}$; if $\mathrm{AP} = \emptyset$ and $\top$ is included as a primitive, $\mathrm{Sat}_M(\top) = \mathrm{Conf}(M)$ is trivially recognized by the $(n+1)$-layer $M$-automaton below with all $q \in Q$ enabled).
- Path formulas: $\psi ::= \varphi \mid \neg \psi \mid \psi_1 \wedge \psi_2 \mid \mathrm{X}\psi \mid \psi_1\,\mathrm{U}\,\psi_2$.

(All standard $\mathrm{CTL}$ and $\mathrm{CTL}^*$ operators are macros: $\mathrm{A}\psi = \neg\mathrm{E}\neg\psi$, $\mathrm{F}\psi = \mathrm{true}\,\mathrm{U}\,\psi$, $\mathrm{G}\psi = \neg\mathrm{F}\neg\psi$, $\mathrm{EX}\varphi = \mathrm{E}(\mathrm{X}\varphi)$, $\mathrm{E}(\varphi_1\,\mathrm{U}\,\varphi_2)$, $\mathrm{EG}\varphi = \mathrm{E}(\mathrm{G}\varphi)$, etc.)

We prove by structural induction on $\varphi$ that $\mathrm{Sat}_M(\varphi)$ is effectively recognized by an $M$-automaton $\mathcal{A}_\varphi$.

### Base Case & Boolean Connectives

1. **Atomic proposition $p \in \mathrm{AP}$:** $\mathrm{Sat}_M(p) = \{q \in Q \mid p \in \Lambda(q)\} \times \mathrm{Stack}(M)^n$, recognized by the trivial $M$-automaton with state set $Q \sqcup \{r_1, \dots, r_n\}$ tracking the exact count of $\bot$'s read: $q \xrightarrow{\gamma} q$ for $\gamma \in \Gamma \setminus \{\bot\}$ and $q \xrightarrow{\bot} r_1$ when $p \in \Lambda(q)$, then $r_j \xrightarrow{\gamma} r_j$ for $\gamma \in \Gamma \setminus \{\bot\}$ and $r_j \xrightarrow{\bot} r_{j+1}$ for $1 \le j < n$, accepting at $r_n$.
2. **Negation $\neg \varphi$ and conjunction $\varphi_1 \wedge \varphi_2$:** By Section 3.2 (p. 10), $M$-automata accept words $w_1 w_2 \cdots w_n$ starting from $q \in Q$ (where each $w_j \in (\Gamma \setminus \{\bot\})^*\{\bot\}$ uniquely decomposes the word) and are effectively closed under all Boolean operations (complement relative to $\mathrm{Conf}(M)$ and intersection). Hence $\mathcal{A}_{\neg\varphi}$ and $\mathcal{A}_{\varphi_1 \wedge \varphi_2}$ are effectively constructible.

### Path Quantifier Case: $\varphi = \mathrm{E}\psi$

Let $\theta_1, \dots, \theta_m$ be the maximal state subformulas occurring in $\psi$ (if $m = 0$, the product of matrix factors below is the singleton $\{()\}$, so $S = \{()\} \times \{0, 1\}$ still has size $2$ and retains the emptiness bit $e_j$). By the induction hypothesis, we have effectively constructed $M$-automata $\mathcal{A}_r = (Q_r, \Gamma, \Delta_r, Q, F_r)$ recognizing $L_r := \mathrm{Sat}_M(\theta_r)$ for each $r \in \{1, \dots, m\}$. We view $\psi$ as an `LTL` formula over the fresh atomic proposition set $\mathrm{AP}_\psi := \{a_1, \dots, a_m\}$ by replacing each maximal occurrence of $\theta_r$ with $a_r$.

#### Step 1: Transition-Monoid Bottom-to-Top Encoding

For each $r \in \{1, \dots, m\}$, let $E_r \in \{0,1\}^{Q_r \times Q_r}$ be the reflexive-transitive $\varepsilon$-reachability matrix of $\mathcal{A}_r$, and for each $\gamma \in \Gamma$, let $T_r(\gamma) \in \{0,1\}^{Q_r \times Q_r}$ have entry $(u, v) = 1$ iff $(u, \gamma, v) \in \Delta_r$. Define the Boolean transition matrix
$$B_r(\gamma) := E_r \cdot T_r(\gamma) \cdot E_r \in \{0,1\}^{Q_r \times Q_r}$$
under Boolean matrix multiplication ($(XY)_{u,v} = \bigvee_w (X_{u,w} \wedge Y_{w,v})$). Since $E_r^2 = E_r$, for every nonempty word $w = \gamma_k \cdots \gamma_1 \in \Gamma^+$, the product $B_r(w) := B_r(\gamma_k) \cdots B_r(\gamma_1)$ satisfies:
$$(B_r(w))_{u,v} = 1 \iff w \in L(\mathcal{A}_r(\{u\}, \{v\})). \tag{1}$$
Because every stack content $w_j \in \mathrm{Stack}(M) = (\Gamma \setminus \{\bot\})^*\{\bot\}$ has length at least $1$, this holds for every $w_j$ and for the full concatenation $w_1 \cdots w_n$.

Define the finite monoid-plus-emptiness state set
$$S := \Big(\prod_{r=1}^m \{0,1\}^{Q_r \times Q_r}\Big) \times \{0, 1\},$$
with bottom state $s_\bot := \big((B_1(\bot), \dots, B_m(\bot)),\; 1\big)$, and for each $s = ((X_1, \dots, X_m), e) \in S$ and $\gamma \in \Gamma \setminus \{\bot\}$, define the left-push update
$$\delta(s, \gamma) := \big((B_1(\gamma) X_1, \dots, B_m(\gamma) X_m),\; 0\big).$$
For any stack word $w = \gamma_k \cdots \gamma_1 \bot \in \mathrm{Stack}(M)$ ($k \ge 0$, $\gamma_\ell \in \Gamma \setminus \{\bot\}$), define inductively:
- $\sigma(\bot) := s_\bot$ and $\mathrm{enc}(\bot) := \bot$;
- $\sigma(\gamma w') := \delta(\sigma(w'), \gamma)$ and $\mathrm{enc}(\gamma w') := (\gamma, \sigma(w'))\,\mathrm{enc}(w')$, over the annotated stack alphabet
$$\widehat{\Gamma} := \big((\Gamma \setminus \{\bot\}) \times S\big) \cup \{\bot\}.$$
Write $\pi : \widehat{\Gamma} \to \Gamma$ for the projection $\pi((\gamma, s)) = \gamma$, $\pi(\bot) = \bot$ (extended homomorphically to $\widehat{\Gamma}^*$).

**Claim 1 (Exact Stack Summary & Unique Annotation).**
1. For every $w \in \mathrm{Stack}(M)$, $\sigma(w) = ((B_1(w), \dots, B_m(w)), \mathbf{1}[w = \bot])$, and $\mathrm{enc}(w) \in (\widehat{\Gamma} \setminus \{\bot\})^*\{\bot\}$ with $\pi(\mathrm{enc}(w)) = w$.
2. For every $c = (q, w_1, \dots, w_n) \in \mathrm{Conf}(M)$ and every $r \in \{1, \dots, m\}$, let $\sigma(w_j) = ((X_{j,1}, \dots, X_{j,m}), e_j)$. Then
$$c \in L_r \iff \exists p \in F_r \text{ such that } (X_{1,r} X_{2,r} \cdots X_{n,r})_{q, p} = 1.$$
Define $\Phi_r \subseteq \widehat{Q} := Q \times S^n$ to be the set of tuples $(q, s_1, \dots, s_n)$ satisfying this right-hand side.
3. Call $\hat{c} = ((q, s_1, \dots, s_n), \hat{w}_1, \dots, \hat{w}_n) \in \mathrm{Conf}(\widehat{M})$ *valid* if $\hat{c} = \mathrm{enc}(q, \pi(\hat{w}_1), \dots, \pi(\hat{w}_n))$, where $\mathrm{enc}(q, w_1, \dots, w_n) := ((q, \sigma(w_1), \dots, \sigma(w_n)), \mathrm{enc}(w_1), \dots, \mathrm{enc}(w_n))$. Then the set $L_{\mathrm{valid}}$ of all valid configurations is recognizable by a finite automaton over $\widehat{\Gamma}$ with initial state set $\widehat{Q}$.

*Proof.* (1) Immediate induction on $|w|$ from associativity of Boolean matrix multiplication. (2) By (1), $X_{1,r} \cdots X_{n,r} = B_r(w_1) \cdots B_r(w_n) = B_r(w_1 \cdots w_n)$, so apply (1) and Section 3.2. (3) Define a finite automaton with disjoint-union state set $\widehat{Q} \sqcup \bigsqcup_{j=1}^n (\{j\} \times S^{n-j+1}) \sqcup \{q_{\mathrm{ok}}\}$ (initial states $\widehat{Q}$, accepting state $q_{\mathrm{ok}}$) and $\varepsilon$-transitions $(q, s_1, \dots, s_n) \xrightarrow{\varepsilon} (1, s_1, \dots, s_n)$:
  - At $(j, s_j, s_{j+1}, \dots, s_n)$ reading $(\gamma, s_{\mathrm{prev}}) \in (\Gamma \setminus \{\bot\}) \times S$: transition to $(j, s_{\mathrm{prev}}, s_{j+1}, \dots, s_n)$ iff $\delta(s_{\mathrm{prev}}, \gamma) = s_j$.
  - At $(j, s_j, s_{j+1}, \dots, s_n)$ reading $\bot$: iff $s_j = s_\bot$, transition to $(j+1, s_{j+1}, \dots, s_n)$ (or to $q_{\mathrm{ok}}$ if $j = n$).
- Any word accepted from $(q, s_1, \dots, s_n)$ has the unique form $\hat{w}_1 \cdots \hat{w}_n$ with each $\hat{w}_j \in (\widehat{\Gamma} \setminus \{\bot\})^*\{\bot\}$. By induction on $|\hat{w}_j|$ from right to left (starting at $\bot$), acceptance forces $s_j = \sigma(\pi(\hat{w}_j))$ and $\hat{w}_j = \mathrm{enc}(\pi(\hat{w}_j))$ for every $j \in \{1, \dots, n\}$. Conversely, $\mathrm{enc}(w_1) \cdots \mathrm{enc}(w_n)$ is accepted from $(q, \sigma(w_1), \dots, \sigma(w_n))$. $\square$

*(Eliminating the single $\varepsilon$-step from $(q, s_1, \dots, s_n)$ is immediate by copying outgoing transitions of $(1, s_1, \dots, s_n)$ onto $(q, s_1, \dots, s_n)$.)*

#### Step 2: Annotated `OMPA` $\widehat{M}$

Define the $n$-`OMPA` $\widehat{M} := (n, \widehat{Q}, \Sigma, \widehat{\Gamma}, \widehat{\Delta}, \hat{q}_0, \hat{\gamma}_0, \emptyset)$ (for arbitrary dummy $\hat{q}_0 \in \widehat{Q}, \hat{\gamma}_0 \in \widehat{\Gamma} \setminus \{\bot\}$, as global model checking ranges over all configurations) with labeling $\widehat{\Lambda}(\hat{q}) := \{a_r \in \mathrm{AP}_\psi \mid \hat{q} \in \Phi_r\}$.

For each transition $t = \langle q, \gamma_1, \dots, \gamma_n \rangle \xrightarrow{a} \langle q', \alpha_1, \dots, \alpha_n \rangle \in \Delta$ and each tuple $(s_1, \dots, s_n) \in S^n$, define the lifted transitions $\langle (q, s_1, \dots, s_n), \hat{\gamma}_1, \dots, \hat{\gamma}_n \rangle \xrightarrow{a} \langle (q', s'_1, \dots, s'_n), \hat{\alpha}_1, \dots, \hat{\alpha}_n \rangle$ as follows (for each stack $j \in \{1, \dots, n\}$ independently):
- **Subcase ($\gamma_j = \varepsilon$):** Set $\hat{\gamma}_j := \varepsilon$. Here $\alpha_j \in (\Gamma \setminus \{\bot\})^*$ with $|\alpha_j| \le 2$:
  - if $\alpha_j = \varepsilon$: $\hat{\alpha}_j := \varepsilon$, $s'_j := s_j$;
  - if $\alpha_j = \beta$: $\hat{\alpha}_j := (\beta, s_j)$, $s'_j := \delta(s_j, \beta)$;
  - if $\alpha_j = \beta_2 \beta_1$: $\hat{\alpha}_j := (\beta_2, \delta(s_j, \beta_1))(\beta_1, s_j)$, $s'_j := \delta(\delta(s_j, \beta_1), \beta_2)$.
- **Subcase ($\gamma_j = \bot$):** Require $s_j = s_\bot$, and set $\hat{\gamma}_j := \bot$. By Def. 3.1, $\alpha_j = \alpha'_j \bot$ with $\alpha'_j \in (\Gamma_\varepsilon \setminus \{\bot\})$:
  - if $\alpha'_j = \varepsilon$: $\hat{\alpha}_j := \bot$, $s'_j := s_\bot$;
  - if $\alpha'_j = \beta$: $\hat{\alpha}_j := (\beta, s_\bot)\bot$, $s'_j := \delta(s_\bot, \beta)$.
- **Subcase ($\gamma_j \in \Gamma \setminus \{\bot\}$):** Range over all $s_{\mathrm{prev}} \in S$ with $\delta(s_{\mathrm{prev}}, \gamma_j) = s_j$; set $\hat{\gamma}_j := (\gamma_j, s_{\mathrm{prev}})$. By Def. 3.1, $\alpha_j \in (\Gamma \setminus \{\bot\})^*$ with $|\alpha_j| \le 2$; define $\hat{\alpha}_j$ and $s'_j$ by the exact same three formulas as Subcase ($\gamma_j = \varepsilon$) with $s_{\mathrm{prev}}$ in place of $s_j$.

Every lifted transition satisfies Definitions 3.1 and 3.2 (the stack index $i \in [1, n]$ with $\hat{\gamma}_1 = \dots = \hat{\gamma}_{i-1} = \bot$, $\hat{\gamma}_i \in \widehat{\Gamma}_\varepsilon$, $\hat{\gamma}_{i+1} = \dots = \hat{\gamma}_n = \varepsilon$ is identical to that of $t$, and $|\hat{\alpha}_j| \le 2$ with the $\bot$-preservation rule intact).

**Claim 2 (Exact Transition-System Isomorphism on Valid Configurations).**
For every $c \in \mathrm{Conf}(M)$:
1. If $c \xrightarrow{a}_{T(M)} c'$, then $\mathrm{enc}(c) \xrightarrow{a}_{T(\widehat{M})} \mathrm{enc}(c')$.
2. If $\mathrm{enc}(c) \xrightarrow{a}_{T(\widehat{M})} \hat{c}'$, then $\hat{c}' = \mathrm{enc}(c')$ for a unique $c' \in \mathrm{Conf}(M)$ and $c \xrightarrow{a}_{T(M)} c'$.

*Proof.* At $\mathrm{enc}(c) = ((q, \sigma(w_1), \dots, \sigma(w_n)), \mathrm{enc}(w_1), \dots, \mathrm{enc}(w_n))$, for each $j$ where $t$ applies: if $\gamma_j = \varepsilon$, pushing $\alpha_j$ atop $\mathrm{enc}(w_j)$ yields $\mathrm{enc}(\alpha_j w_j)$ with summary $s'_j = \sigma(\alpha_j w_j)$ (checking order $\beta_2 \beta_1$: $\beta_1$ sits directly on $w_j$ with prev-state $\sigma(w_j)$, and $\beta_2$ sits on $\beta_1$ with prev-state $\delta(\sigma(w_j), \beta_1) = \sigma(\beta_1 w_j)$); if $\gamma_j = \bot$, then $w_j = \bot$ iff $\sigma(w_j) = s_\bot$, yielding $\mathrm{enc}(\alpha'_j \bot)$ and $\sigma(\alpha'_j \bot)$; if $\gamma_j \in \Gamma \setminus \{\bot\}$, then $w_j = \gamma_j w'_j$ iff the top symbol of $\mathrm{enc}(w_j)$ is $(\gamma_j, \sigma(w'_j))$, uniquely forcing $s_{\mathrm{prev}} = \sigma(w'_j)$ (note $\delta(\sigma(w'_j), \gamma_j) = \sigma(w_j)$ holds identically), yielding $\mathrm{enc}(\alpha_j w'_j)$ and $\sigma(\alpha_j w'_j)$. Both directions follow immediately. $\square$

#### Step 3: Normal Form $\widehat{M}_{\mathrm{nf}}$ (Definition 3.3) with Exact `real`-Step Simulation

Since Theorem 6.3 of Atig (*LMCS 2012*) operates on normal-form `OMPA`s (Definition 3.3), we replace each transition $\hat{t} = \langle \hat{q}, \hat{\gamma}_1, \dots, \hat{\gamma}_n \rangle \xrightarrow{a} \langle \hat{q}', \hat{\alpha}_1, \dots, \hat{\alpha}_n \rangle \in \widehat{\Delta}$ (with ordering index $i \in [1, n]$) by a deterministic chain of $2$–$3$ normal-form transitions using fresh helper control states labeled $\neg\mathrm{real}$ and fresh stack markers $m_{\hat{t}}, m'_{\hat{t}} \notin \widehat{\Gamma}$ (while all $\hat{q} \in \widehat{Q}$ retain $\widehat{\Lambda}(\hat{q})$ and gain the fresh proposition $\mathrm{real}$).

For each $j \in [2, n]$, let $\alpha^{\mathrm{push}}_j \in (\widehat{\Gamma} \setminus \{\bot\})^*$ be $\hat{\alpha}_j$ with any trailing $\bot$ removed ($|\alpha^{\mathrm{push}}_j| \le 2$); write $\beta_j := a_j$, $\beta'_j := b_j$ if $\alpha^{\mathrm{push}}_j = b_j a_j$ (length $2$), and $\beta_j := \varepsilon$, $\beta'_j := \alpha^{\mathrm{push}}_j$ if $|\alpha^{\mathrm{push}}_j| \le 1$. Also let $\alpha^{\mathrm{push}}_1 := \hat{\alpha}_1$ without trailing $\bot$ if $\hat{\gamma}_1 = \bot$ (so $|\alpha^{\mathrm{push}}_1| \le 1$ when $\hat{\gamma}_1 = \bot$, and $|\hat{\alpha}_1| \le 2$ when $\hat{\gamma}_1 \neq \bot$).

- **Case A ($i = 1$, $\hat{\gamma}_1 \in \widehat{\Gamma}$):**
  - Step 1 (type-1): $\langle \hat{q}, \hat{\gamma}_1, \varepsilon, \dots, \varepsilon \rangle \to \langle h_{\hat{t},1},\; m_{\hat{t}}\tau,\; \beta_2, \dots, \beta_n \rangle$, where $\tau := \bot$ if $\hat{\gamma}_1 = \bot$ and $\tau := \varepsilon$ otherwise.
  - Step 2 (type-1): $\langle h_{\hat{t},1}, m_{\hat{t}}, \varepsilon, \dots, \varepsilon \rangle \to \langle \hat{q}',\; \hat{\alpha}_1^{\mathrm{strip}},\; \beta'_2, \dots, \beta'_n \rangle$, where $\hat{\alpha}_1^{\mathrm{strip}} := \alpha^{\mathrm{push}}_1$ if $\hat{\gamma}_1 = \bot$ and $\hat{\alpha}_1$ otherwise (always length $\le 2$, no $\bot$).
- **Case B ($i = 1$, $\hat{\gamma}_1 = \varepsilon$):** For each possible top symbol $\xi \in \widehat{\Gamma}$ of stack 1, write $\hat{\alpha}_1 = u$ ($|u| \le 2$, $u \in (\widehat{\Gamma} \setminus \{\bot\})^*$):
  - if $u = x y$: Step 1 replaces $\xi$ by $y\xi$ (with $\beta_2, \dots, \beta_n$, entering $h_{\hat{t},\xi,1}$); Step 2 pops $y$ and pushes $xy$ (with $\beta'_2, \dots, \beta'_n$, entering $\hat{q}'$).
  - if $u = x$: Step 1 replaces $\xi$ by $x\xi$ (with $\beta_2, \dots, \beta_n$, entering $h_{\hat{t},\xi,1}$); Step 2 pops $x$ and pushes $x$ (with $\beta'_2, \dots, \beta'_n$, entering $\hat{q}'$).
  - if $u = \varepsilon$: Step 1 replaces $\xi$ by $\xi$ (with $\beta_2, \dots, \beta_n$, entering $h_{\hat{t},\xi,1}$); Step 2 pops $\xi$ and pushes $\xi$ (with $\beta'_2, \dots, \beta'_n$, entering $\hat{q}'$).
- **Case C ($i \ge 2$, $\hat{\gamma}_i \in \widehat{\Gamma} \setminus \{\bot\}$):**
  - Step 1 (type-2): $\langle \hat{q}, \bot, \dots, \bot, \hat{\gamma}_i, \varepsilon, \dots, \varepsilon \rangle \to \langle h_{\hat{t},1},\; m_{\hat{t}}\bot,\; \bot, \dots, \bot, \varepsilon, \varepsilon, \dots, \varepsilon \rangle$.
  - Step 2 (type-1): $\langle h_{\hat{t},1}, m_{\hat{t}}, \varepsilon, \dots, \varepsilon \rangle \to \langle h_{\hat{t},2},\; m'_{\hat{t}},\; \beta_2, \dots, \beta_n \rangle$.
  - Step 3 (type-1): $\langle h_{\hat{t},2}, m'_{\hat{t}}, \varepsilon, \dots, \varepsilon \rangle \to \langle \hat{q}',\; \alpha^{\mathrm{push}}_1,\; \beta'_2, \dots, \beta'_n \rangle$.
- **Case D ($i \ge 2$, $\hat{\gamma}_i \in \{\varepsilon, \bot\}$):** No stack is popped. Recall $\hat{q} = (q, s_1, \dots, s_n)$ encodes stack emptiness exactly via the $e_j$-bit of $s_j$ (Claim 1(1)); emit the two type-1 steps only when $e_1 = \dots = e_{i-1} = 1$ (and $e_i = 1$ if $\hat{\gamma}_i = \bot$), applying Case A with $\hat{\gamma}_1 = \bot$ (since $\hat{\gamma}_1 = \bot$ forces $|\alpha^{\mathrm{push}}_1| \le 1$).

*(Note: in Steps 1–3, to ensure $h_{\hat{t}, \dots}$ can unambiguously fire even when $\hat{q}$ had multiple outgoing transitions, index helper states by $\hat{t}$ itself; in Case B also by $\xi$. Setting the transition alphabet $\Sigma_{\mathrm{nf}} := \Delta_{\mathrm{nf}}$ matches Section 6.2 of Atig LMCS 2012.)*

**Claim 3 (Normal-Form Correctness & Stutter-Free Path Equivalence).**
$\widehat{M}_{\mathrm{nf}}$ satisfies Definition 3.3 strictly. Moreover, every helper state has unique deterministic stack progression terminating in $\hat{q}' \in \widehat{Q}$ within at most $2$ steps, restoring exact configuration $\hat{c}'$ with no stack markers remaining. Hence, defining the translation $\mathrm{tr}(\cdot)$ on `LTL` formulas over $\mathrm{AP}_\psi$:
- $\mathrm{tr}(a_r) := a_r$, $\mathrm{tr}(\neg \alpha) := \neg \mathrm{tr}(\alpha)$, $\mathrm{tr}(\alpha \wedge \beta) := \mathrm{tr}(\alpha) \wedge \mathrm{tr}(\beta)$,
- $\mathrm{tr}(\mathrm{X}\alpha) := \mathrm{X}\big(\neg\mathrm{real}\,\mathrm{U}\,(\mathrm{real} \wedge \mathrm{tr}(\alpha))\big)$,
- $\mathrm{tr}(\alpha\,\mathrm{U}\,\beta) := (\neg\mathrm{real} \vee \mathrm{tr}(\alpha))\,\mathrm{U}\,(\mathrm{real} \wedge \mathrm{tr}(\beta))$,

we have, for every $c \in \mathrm{Conf}(M)$:
$$c \models_M \mathrm{E}\psi \iff \exists \text{ infinite run of } T(\widehat{M}) \text{ from } \mathrm{enc}(c) \text{ satisfying } \psi \iff \exists \text{ infinite run of } T(\widehat{M}_{\mathrm{nf}}) \text{ from } \mathrm{enc}(c) \text{ satisfying } \mathrm{tr}(\psi).$$

*Proof.* Direct inspection confirms every rule in Cases A–D matches Definition 3.3 and maps $\hat{c} \mapsto \hat{c}'$ in $2$ steps (Cases A, B, D) or $3$ steps (Case C) with all intermediate states labeled $\neg\mathrm{real}$ and containing no cycles. Thus infinite transition-labeled runs of $T(\widehat{M}_{\mathrm{nf}})$ from $\mathrm{enc}(c)$ correspond bijectively to infinite transition-labeled runs $c_0 t_0 c_1 t_1 \cdots$ of $T(M)$ from $c_0 = c$ (with $\hat{c}_k = \mathrm{enc}(c_k)$ as the exact sequence of $\mathrm{real}$-labeled configurations). Structural induction on $\alpha$ verifies that at every suffix starting at a $\mathrm{real}$ configuration $\mathrm{enc}(c_k)$, $\widehat{\pi}^{(k)} \models \mathrm{tr}(\alpha) \iff \pi^{(k)} \models \alpha$ (for $\mathrm{X}\alpha$, offset $1$ lies inside the $\neg\mathrm{real}$ chain leading to $\mathrm{enc}(c_{k+1})$, so $\neg\mathrm{real}\,\mathrm{U}\,(\mathrm{real} \wedge \mathrm{tr}(\alpha))$ selects precisely $\mathrm{enc}(c_{k+1})$; for $\alpha\,\mathrm{U}\,\beta$, the first index $t \ge 0$ satisfying $\mathrm{real} \wedge \mathrm{tr}(\beta)$ is some $\mathrm{enc}(c_\ell)$ with $\ell \ge k$, and $\neg\mathrm{real} \vee \mathrm{tr}(\alpha)$ holds at all earlier indices iff $\mathrm{tr}(\alpha)$ holds at all earlier $\mathrm{real}$ indices $c_k, \dots, c_{\ell-1}$). $\square$

*(Remark: for pure $\mathrm{CTL}$ formulas $\mathrm{E}(\theta_1\,\mathrm{U}\,\theta_2)$ and $\mathrm{EG}\,\theta_1$, one may even apply Theorem 5.6 and Theorem 6.2 directly to $\widehat{M}_{\mathrm{nf}}$ restricted to $\Phi_1$ on $\mathrm{real}$ states — intersecting $\Phi_2$ with configurations admitting an infinite run from Theorem 6.2 when deadlocks exist — avoiding the Büchi complementation of $\neg\mathrm{tr}(\psi)$.)*

#### Step 4: Global Extraction via Theorem 6.3, Intersection with $L_{\mathrm{valid}}$, and Projection

Apply **Theorem 6.3** of Atig (*LMCS 2012*, p. 29) to $\widehat{M}_{\mathrm{nf}}$ and the `LTL` formula $\neg \mathrm{tr}(\psi)$ (note $|\mathrm{tr}(\psi)| \le 7|\psi|$). This effectively constructs an $\widehat{M}_{\mathrm{nf}}$-automaton $\mathcal{A}_{\mathrm{res}}$ such that for every $\hat{c} \in \mathrm{Conf}(\widehat{M}_{\mathrm{nf}})$,
$$\hat{c} \in L_{\widehat{M}_{\mathrm{nf}}}(\mathcal{A}_{\mathrm{res}}) \iff \exists \text{ infinite run of } T(\widehat{M}_{\mathrm{nf}}) \text{ from } \hat{c} \text{ satisfying } \mathrm{tr}(\psi).$$

Let $\mathcal{B} := \mathcal{A}_{\mathrm{res}} \cap L_{\mathrm{valid}}$ (viewing $L_{\mathrm{valid}}$ from Claim 1(3) as an $\widehat{M}_{\mathrm{nf}}$-automaton rejecting all stack markers $m_{\hat{t}}, m'_{\hat{t}}$ and all helper states $\notin \widehat{Q}$), with initial state set $\widehat{Q} = Q \times S^n$ and stack alphabet $\widehat{\Gamma}$. Form an $M$-automaton $\mathcal{A}_{\mathrm{E}\psi}$ with initial state set $Q$ (disjoint from the states of $\mathcal{B}$) by:
1. replacing every transition label $x \in \widehat{\Gamma}$ in $\mathcal{B}$ by $\pi(x) \in \Gamma$, and
2. adding $\varepsilon$-transitions $q \xrightarrow{\varepsilon} (q, s_1, \dots, s_n)$ for every $q \in Q$ and $(s_1, \dots, s_n) \in S^n$ (and optionally eliminating $\varepsilon$-transitions via standard closure).

**Claim 4 (Exact Projection).** $L_M(\mathcal{A}_{\mathrm{E}\psi}) = \mathrm{Sat}_M(\mathrm{E}\psi)$.

*Proof.* Take any $c = (q, w_1, \dots, w_n) \in \mathrm{Conf}(M)$.
- ($\supseteq$) If $c \models \mathrm{E}\psi$, then by Claim 3, $\mathrm{enc}(c) \in L_{\widehat{M}_{\mathrm{nf}}}(\mathcal{A}_{\mathrm{res}})$. Since $\mathrm{enc}(c) \in L_{\mathrm{valid}}$, we have $\mathrm{enc}(c) \in L_{\widehat{M}_{\mathrm{nf}}}(\mathcal{B})$. Projecting labels via $\pi$ and taking the $\varepsilon$-step $q \to (q, \sigma(w_1), \dots, \sigma(w_n))$ accepts $\pi(\mathrm{enc}(w_1) \cdots \mathrm{enc}(w_n)) = w_1 \cdots w_n$ from $q$, so $c \in L_M(\mathcal{A}_{\mathrm{E}\psi})$.
- ($\subseteq$) If $c \in L_M(\mathcal{A}_{\mathrm{E}\psi})$, then there exist $(s_1, \dots, s_n) \in S^n$ and $\hat{w} \in \widehat{\Gamma}^*$ such that $\pi(\hat{w}) = w_1 \cdots w_n$ and $\hat{w}$ is accepted by $\mathcal{B}$ from $(q, s_1, \dots, s_n)$ (in particular, $\hat{w}$ contains no markers and belongs to $\mathrm{Stack}(\widehat{M})^n$). Since $\pi$ sends $\bot \mapsto \bot$ and every symbol in $\widehat{\Gamma} \setminus \{\bot\}$ to $\Gamma \setminus \{\bot\}$, the unique factorization $\hat{w} = \hat{w}_1 \cdots \hat{w}_n$ satisfies $\pi(\hat{w}_j) = w_j$ for every $j \in \{1, \dots, n\}$. Membership in $L_{\mathrm{valid}}$ forces $\hat{w}_j = \mathrm{enc}(w_j)$ and $s_j = \sigma(w_j)$ for all $j$ (Claim 1(3)), so $((q, s_1, \dots, s_n), \hat{w}_1, \dots, \hat{w}_n) = \mathrm{enc}(c) \in L_{\widehat{M}_{\mathrm{nf}}}(\mathcal{A}_{\mathrm{res}})$. By Claim 3, $c \models \mathrm{E}\psi$. $\square$

This closes the induction on $\varphi$ and proves the Theorem. $\square$
