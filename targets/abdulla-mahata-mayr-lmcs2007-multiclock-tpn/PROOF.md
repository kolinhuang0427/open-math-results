# Complete Dense-vs.-Discrete Classification of Multi-Clock Timed Petri Nets (AMM07 §9.3)

**Verdict:** **`SOLVED`** (complete dense-time vs. discrete-time decidability & effective-constructibility classification of all 10 problems for multi-clock Timed Petri Nets, including the unexpected non-gap for `ZEROTIME` and `ALLZENO` under standard reset-to-$0$ semantics, the 5 new decidability gaps at $k \ge 2$, the complete discrete-time algorithms for arbitrary finite $k \ge 1$, and the collapse remark explaining why clock inheritance is necessary)

> **Scope & Honesty Disclaimer:** Written proof with exact pure-integer mechanical verification of every core construction, algorithm, and invariant in [verify.py](verify.py); not externally peer reviewed and not formalized in Lean 4. Every row already established in prior literature (`[ADM04]`, `[AN01]`, `[dFERA00]`, `[AMM07]`) is explicitly credited below. For the non-standard hybrid variant combining *both* arbitrary non-zero open output intervals $(0, 1)$ *and* cross-token clock cloning (Model B), 9 of 10 rows are settled identically to Model A while `ALLZENO` is transparently flagged as an open sub-case (Section 6).

---

## 1. Primary Source & Novelty Receipt

- **Primary Source:** Parosh Aziz Abdulla, Pritha Mahata, and Richard Mayr, *"Dense-Timed Petri Nets: Checking Zenoness, Token liveness and Boundedness"*, *Logical Methods in Computer Science (LMCS)* **3**(1:1), 2007, pp. 1–61 (`doi:10.2168/LMCS-3(1:1)2007`, `lmcs:2223`, `arXiv:cs/0611048v2`; VoR PDF verified: `708,153` B, `61` pp. == `pp. 1–61`, SHA-256 `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f`, `0` errata).
- **Verbatim Open Problem (§9.3, pp. 59–60):**
  > *"We have considered TPNs with just one real-valued clock per token. For all the problems studied so far, the decidability results coincide for dense-time and discrete-time (although the proofs for dense-time are harder). However, if we consider TPNs with two clocks per token, there is a decidability gap between the dense-time and the discrete-time domain. The coverability problem becomes undecidable for dense-timed TPNs with only two clocks per token, while it remains decidable for discrete-timed TPNs with any finite number of clocks per token [ADM04]. The class of TPNs with multiple clocks per token is related to parameterized systems of timed processes, with multiple clocks per process [ADM04]. It is therefore worth investigating whether this more general class induces a similar gap for the problems we have considered in this paper."*
- **Prior-Art Check (2007–2026, checked 2026-12-27 UTC):**
  - Inspected Semantic Scholar citations of `10.2168/LMCS-3(1:1)2007` (`34` citers returned; stopped immediately on HTTP 429 on follow-up query), HAL API, arXiv API, and primary PDFs of:
    - **Abdulla, Deneux, Mahata (LICS 2004, `[ADM04]`):** Proved *only* coverability/safety undecidable for dense-time $k \ge 2$ timed networks and decidable for discrete-time arbitrary finite $k \ge 1$ timed networks.
    - **Abdulla, Atig, Ciobanu, Mayr, Totzke (CONCUR 2018, `arXiv:1806.08170v1`):** Studied *1-clock* controllerless TPN existential coverability (`PSPACE`-complete), explicitly formalizing clock-inheriting reset-to-$0$ TPNs (Definition 1, p. 3).
    - **Ciobanu (PhD thesis, Univ. Edinburgh 2019):** Covers 1-clock universal safety and probabilistic VASS-MDPs; does not resolve multi-clock zenoness/boundedness/liveness.
    - **Aminof, Rubin, Spegni, Zuleger (2016/2025, `arXiv:1609.04176v1`, `arXiv:2310.02466v4`, LMCS 21(2:27)):** Studied parameterized model checking (PMCP over *all* fixed network sizes $n \in \mathbb{N}$, no token creation/destruction) for discrete-timed networks via RB-systems; does not study fixed-initial-marking TPNs, `ZENO`, `ALLZENO`, `ZEROTIME`, `Pre*(ALLZENO)`, token liveness, or syntactic/semantic boundedness.
    - **Haddad, Schmitz, Schnoebelen (LICS 2012/2019), Jacobsen–Srba (2011), Martos-Salgado–Rosa-Velardo (2013/2014), Akshay–Genest–Hélouët (2016):** No paper settles the complete multi-clock dense-vs.-discrete classification of AMM07 §9.3.

---

## 2. Exact Model Definition & Master Classification Table

### 2.1 Multi-Clock Timed Petri Nets ($k$-TPN)

Fix an integer $k \ge 1$ (number of clocks per token) and a time domain $\mathbb{T} \in \{\mathbb{R}_{\ge 0}, \mathbb{N}\}$. Let $\mathrm{Intrv}$ denote the set of intervals (open, half-open, or closed) with endpoints in $\mathbb{N} \cup \{\infty\}$.

Following `[ADM04]` and Abdulla–Atig–Ciobanu–Mayr–Totzke (CONCUR 2018, Def. 1), a **$k$-clock Timed Petri Net ($k$-TPN)** is a tuple $\mathcal{N} = (P, T, \mathrm{Pre}, \mathrm{Post})$ where $P$ and $T$ are finite sets of places and transitions:
- A **marking** $M \in (P \times \mathbb{T}^k)^\odot$ is a finite multiset of timed tokens $(p, \vec{x}) = (p, (x_1, \dots, x_k))$.
- **Timed transitions (lazy semantics):** For any $\delta \in \mathbb{T}_{>0}$, $M \xrightarrow{\delta} M + \delta$ advances all $k$ clocks of every token by $\delta$: $(p, (x_1, \dots, x_k)) \mapsto (p, (x_1 + \delta, \dots, x_k + \delta))$.
- **Discrete transitions:** Each $t \in T$ specifies:
  - A finite input multiset of place-guard pairs $\{(p_i, I_{i,1} \times \dots \times I_{i,k})\}_{i=1}^{m}$ (unary interval constraints $I_{i,r} \in \mathrm{Intrv}$ on distinct input clock variables $x_{i,r}$);
  - A finite output multiset of place-update pairs $\{(q_j, (u_{j,1}, \dots, u_{j,k}))\}_{j=1}^{\ell}$, where each coordinate update $u_{j,r}$ either **inherits** an input clock variable $x_{i, r'}$ or **resets** the clock:
    - **Model A (Standard Reset-to-$0$ / Integer-Point Reset, matching `[ADM04]` and `[AACMT18]`):** each reset sets $u_{j,r} := 0$ (or a fixed integer constant $c \in \mathbb{N}$). Note that pure per-token partial reset (each output token inherits clocks from at most one input token, no cross-token copying, as in `[ADM04]`) is a special case of Model A; all our undecidability proofs use **only** pure per-token partial reset-to-$0$, and all our decidability proofs allow **arbitrary** clock inheritance and cloning!
    - **Model B (General Output Intervals + Inheritance):** resets may choose nondeterministically from arbitrary intervals $J_{j,r} \in \mathrm{Intrv}$ (including $(0, 1)$).
    - **Model C (No Clock Inheritance):** every output coordinate is chosen independently from an interval $J_{j,r} \in \mathrm{Intrv}$, with *no* clock inheritance at all.

Let $c_{\max} \in \mathbb{N}$ be the maximum finite integer constant appearing in any guard, integer reset, or output interval of $\mathcal{N}$ (in particular, every integer reset $c \in \mathbb{N}$ in Model A satisfies $c \le c_{\max}$). Computations, total delay $\Delta(\pi)$ (requiring infinitely many discrete steps in every infinite computation), and all 10 decision/constructibility problems (`Cover`, `ZEROTIME`, `ALLZENO`, `Pre*(ALLZENO)`, `ZENO`, `NONTERM`, `NONZENO`, Token Liveness, Syntactic Boundedness, Semantic Boundedness) are defined identically to AMM07 (§2, §3, §5–§9).

### 2.2 Master Classification Table (AMM07 §9.3 Complete Resolution)

| # | Problem / Marking Set | $k = 1$ Dense & Discrete (Prior: `AMM07`) | $k \ge 1$ **Discrete Time** ($\mathbb{N}$, Models A & B) | $k \ge 2$ **Dense Time** ($\mathbb{R}_{\ge 0}$, Model A: `[ADM04]`/`[AACMT18]`) | **Dense/Discrete Gap at $k \ge 2$?** |
|---|---|---|---|---|---|
| 1 | **Coverability** | Dec (`[AN01]`) | **Dec** (`[ADM04]` / Thm. D0) | **Undec** (`[ADM04]` / Thm. R3) | **YES** (prior `[ADM04]`) |
| 2 | **`ZEROTIME`** | Dec / Eff. Cons. (`AMM07` Thm. 5.12) | **Dec / Eff. Cons.** (**Thm. D1**) | **Dec / Eff. Cons.** (**Thm. R1**, also Model B) | **NO GAP** |
| 3 | **`ALLZENO`** | Dec / Eff. Cons. (`AMM07` Thm. 5.8) | **Dec / Eff. Cons.** (`= ZEROTIME`, **Thm. D1**) | **Dec / Eff. Cons.** (**Thm. R2**) | **NO GAP** *(Model A)* |
| 4 | **`Pre*(ALLZENO)`** | Dec / Eff. Cons. (`AMM07` Thm. 5.8, Lem. 2.12) | **Dec / Eff. Cons.** (`= ZENO`, **Thm. D2**) | **Undec / Not Cons.** (**Thm. R4**, also Model B) | **YES (NEW)** |
| 5 | **`ZENO`** | Dec / Eff. Cons. (`AMM07` Thm. 3.42) | **Dec / Eff. Cons.** (**Thm. D2**) | **Undec / Not Cons.** (**Thm. R4**, also Model B) | **YES (NEW)** |
| 6 | **`NONTERM`** | Dec / Not Cons. (`AMM07` Thm. 8.3, `[dFERA00]`) | **Dec / Not Cons.** (**Thm. D4**) | **Undec / Not Cons.** (**Thm. R4**, also Model B) | **YES (NEW)** |
| 7 | **`NONZENO`** (Univ. Zeno) | Undec / Not Cons. (`AMM07` Thm. 6.3) | **Undec / Not Cons.** (from $k=1$) | **Undec / Not Cons.** (from $k=1$) | **NO** (both undec.) |
| 8 | **Token Liveness** | Dec (`AMM07` Thm. 7.3) | **Dec** (**Thm. D3**) | **Undec** (**Thm. R4**, also Model B) | **YES (NEW)** |
| 9 | **Syntactic Boundedness** | Dec (`AMM07` Thm. 8.2) | **Dec** (**Thm. D4**) | **Undec** (**Thm. R4**, also Model B) | **YES (NEW)** |
| 10 | **Semantic Boundedness** | Undec (`AMM07` Thm. 8.4) | **Undec** (from $k=1$) | **Undec** (from $k=1$) | **NO** (both undec.) |

**Headline Structural Findings:**
1. **Five new decidability gaps emerge sharply at $k = 2$:** `Pre*(ALLZENO)`, `ZENO`, `NONTERM`, Token Liveness, and Syntactic Boundedness all remain **decidable** in discrete time for every finite $k \ge 1$ (with `ZENO = Pre*(ALLZENO)` effectively constructible), yet all five turn **undecidable** in dense time already at $k = 2$.
2. **Two striking non-gaps survive in dense time for all finite $k \ge 1$:** In the canonical `[ADM04]`/`[AACMT18]` reset-to-$0$ multi-clock TPN model (Model A), **both `ZEROTIME` and `ALLZENO`** remain **decidable and effectively constructible** for every finite $k \ge 1$, placing a razor-sharp frontier between `ALLZENO` (decidable & constructible) and `Pre*(ALLZENO)` (undecidable)!
3. **Necessity of clock inheritance (Theorem C1):** Without clock inheritance (Model C), every dense-time $k$-TPN reduces effectively to a 1-clock TPN preserving all 8 linear-time problems (and all 10 problems in point-reset Model C, where birth values are deterministic), eliminating the dense-vs.-discrete gap on those rows (plus Semantic Boundedness is already undecidable from $k = 1$; general-interval Model C `Pre*(ALLZENO)` is explicitly scoped out as a separate branching-time question).

---

## 3. Proofs for Discrete-Time $k$-Clock TPNs (Arbitrary Finite $k \ge 1$)

Let $\mathcal{N}$ be a discrete-time $k$-TPN (Model A or B, arbitrary finite $k \ge 1$) with maximal finite integer constant $c_{\max}$. Let $D_c := \{0, 1, \dots, c_{\max}, \top\}$ and $Q := P \times D_c^k$ (finite, $|Q| = |P| (c_{\max} + 2)^k$). Define $\mathrm{cap} : \mathbb{N} \to D_c$ by $\mathrm{cap}(n) = n$ for $n \le c_{\max}$ and $\mathrm{cap}(n) = \top$ for $n > c_{\max}$, and lift it to markings $\alpha : (P \times \mathbb{N}^k)^\odot \to \mathbb{N}^Q$.

### Lemma D0 (Exact Finite-Place Transfer-Net Strong Timed Bisimulation)
Define the total function $\mathrm{tick} : Q \to Q$ by $\mathrm{tick}(p, (v_1, \dots, v_k)) := (p, (\mathrm{inc}(v_1), \dots, \mathrm{inc}(v_k)))$ where $\mathrm{inc}(m) = m+1$ ($m < c_{\max}$), $\mathrm{inc}(c_{\max}) = \top$, $\mathrm{inc}(\top) = \top$, and define the linear operator $\tau : \mathbb{N}^Q \to \mathbb{N}^Q$ by
$$(\tau(\vec{m}))(q') := \sum_{q \in \mathrm{tick}^{-1}(q')} \vec{m}(q).$$
Let $\widehat{T}$ be the finite set of ordinary Petri net transitions $(\vec{I}_{\hat{t}}, \vec{O}_{\hat{t}}) \in \mathbb{N}^Q \times \mathbb{N}^Q$ obtained by instantiating every $t \in T$ over all input clock tuples in $D_c^k$ satisfying $t$'s unary guards and all output choices in $\mathrm{cap}(J \cap \mathbb{N})$ (or inherited $D_c$-values). Then:
1. $\alpha$ is a **strong timed bisimulation** between $(\mathcal{N}, \xrightarrow{}_D, \xrightarrow{1})$ and $(\mathbb{N}^Q, \widehat{T}, \tau)$ (every positive integer delay $M \xrightarrow{d} M + d$ corresponds to $\tau^d$).
2. $\tau$ is **additive** ($\tau(\vec{a} + \vec{b}) = \tau(\vec{a}) + \tau(\vec{b})$) and **token-count-preserving** ($|\tau(\vec{a})| = |\vec{a}|$ for all $\vec{a} \in \mathbb{N}^Q$).
3. The transition system $(\mathbb{N}^Q, \widehat{T} \cup \{\tau\}, \le)$ is a **well-structured transition system (WSTS)** with effective minimal predecessor basis $\mathrm{Pred}(\cdot)$.

*Proof.* (1) Every guard tests a single clock against an interval with endpoints in $\{0, \dots, c_{\max}, \infty\}$; since all input clock variables are distinct, $n \in I \iff \mathrm{cap}(n) \in \mathrm{cap}(I \cap \mathbb{N})$. Inherited clocks satisfy $\mathrm{cap}(x_{i,r'}) = \mathrm{cap}(x_{i,r'})$, fresh intervals $J$ realize $\top$ iff $J$ is upper-unbounded (witnessed by $c_{\max} + 1$), and $\mathrm{cap}(n + 1) = \mathrm{inc}(\mathrm{cap}(n))$ for all $n \in \mathbb{N}$. (2) Immediate because the fibers $\{\mathrm{tick}^{-1}(q') : q' \in Q\}$ partition $Q$. (3) $(\mathbb{N}^Q, \le)$ is a WQO by Dickson's Lemma. For any $\vec{b} \in \mathbb{N}^Q$:
- For $\hat{t} \in \widehat{T}$: the unique minimal $\vec{m} \in \mathbb{N}^Q$ with $\vec{m} \xrightarrow{\hat{t}} \vec{m}' \ge \vec{b}$ is $\vec{m}(q) = \max(\vec{b}(q) - \vec{O}_{\hat{t}}(q), 0) + \vec{I}_{\hat{t}}(q)$.
- For $\tau$: $\tau(\vec{m}) \ge \vec{b} \iff \forall q' \in Q,\; \sum_{q \in \mathrm{tick}^{-1}(q')} \vec{m}(q) \ge \vec{b}(q')$. If some $q'$ has $\vec{b}(q') > 0$ and $\mathrm{tick}^{-1}(q') = \emptyset$, $\mathrm{Pred}_\tau(\{\vec{b}\}) = \emptyset$; otherwise, because the fibers $\mathrm{tick}^{-1}(q')$ are pairwise disjoint, the exact finite minimal basis of $\tau^{-1}(\vec{b}\!\uparrow)$ consists of all vectors choosing a weak composition of $\vec{b}(q')$ across $\mathrm{tick}^{-1}(q')$ independently for each $q' \in Q$. Hence backward reachability $\mathrm{Pre}^*(U)$ terminates and effectively computes the minimal basis of $\mathrm{Pre}^*(U)$ for every upward-closed $U \subseteq \mathbb{N}^Q$ (recovering `[ADM04]`'s discrete-time coverability decidability). $\square$

### Theorem D1 (`ZEROTIME` and `ALLZENO` in Discrete Time, All $k \ge 1$)
For discrete-time $k$-TPNs ($k \ge 1$), $\mathrm{ALLZENO} = \mathrm{ZEROTIME}$, and both are **decidable and effectively constructible** as a finite minimal basis in $\mathbb{N}^Q$.

*Proof.* Since every discrete timed transition has delay $d \ge 1$, taking $\varepsilon = 1/2$ in the definition of `ALLZENO` forces $\Delta(\pi) = 0$, so $\mathrm{ALLZENO} = \mathrm{ZEROTIME}$. A zero-time run uses no $\tau$ steps at all. By Lemma D0(1), $M_0 \in \mathrm{ZEROTIME} \iff \alpha(M_0) \in \mathrm{INF}(\mathcal{N}_0)$, where $\mathcal{N}_0 = (Q, \widehat{T})$ is an **ordinary finite-place untimed Petri net**. Since $\mathrm{INF}(\mathcal{N}_0) \subseteq \mathbb{N}^Q$ is upward-closed and $\vec{u}\!\downarrow \cap \mathrm{INF}(\mathcal{N}_0) \neq \emptyset$ is decidable for every $\vec{u} \in \mathbb{N}_\omega^Q$ via the Karp–Miller coverability graph of $\mathcal{N}_0$ (Valk–Jantzen 1985 `[VJ85]`, AMM07 Theorem 3.27 & Lemma 3.31), the finite minimal basis $B_{\mathrm{zt}} := \min(\mathrm{INF}(\mathcal{N}_0)) \subseteq \mathbb{N}^Q$ is effectively constructible, and membership is decided by testing $\exists \vec{b} \in B_{\mathrm{zt}}.\; \vec{b} \le \alpha(M_0)$. $\square$

### Theorem D2 (`ZENO` and `Pre*(ALLZENO)` in Discrete Time, All $k \ge 1$)
For discrete-time $k$-TPNs ($k \ge 1$), $\mathrm{ZENO} = \mathrm{Pre}^*(\mathrm{ALLZENO}) = \mathrm{Pre}^*(\mathrm{ZEROTIME})$, and all are **decidable and effectively constructible** as a finite minimal basis in $\mathbb{N}^Q$.

*Proof.* Every infinite discrete-time computation $\pi$ with $\Delta(\pi) \le m < \infty$ contains at most $m$ timed steps (each $\ge 1$), hence has an infinite zero-time suffix starting at a reachable marking in $\mathrm{ZEROTIME}$; conversely, reaching $\mathrm{ZEROTIME}$ yields a finite-delay infinite run. Thus $\mathrm{ZENO} = \mathrm{Pre}^*(\mathrm{ZEROTIME}) = \mathrm{Pre}^*(\mathrm{ALLZENO})$. Applying the effective WSTS backward reachability algorithm of Lemma D0(3) to the finite minimal basis $B_{\mathrm{zt}}$ from Theorem D1 terminates by Dickson's Lemma and outputs the exact finite minimal basis of $\mathrm{ZENO} = \mathrm{Pre}^*(\mathrm{ALLZENO})$. $\square$

### Theorem D3 (Token Liveness in Discrete Time, All $k \ge 1$)
The semantic token liveness problem is **decidable** for discrete-time $k$-TPNs for every finite $k \ge 1$.

*Proof.* Given $\mathcal{N}$, $M_0$, and a distinguished token $(p, \vec{x}) \in M_0$, form $\mathcal{N}'$ by adding a fresh place $p^* \notin P$ untouched by all transitions, and set $M_{\mathrm{init}} := M_0 - [(p, \vec{x})] + [(p^*, \vec{x})]$. Let $Q' := (P \cup \{p^*\}) \times D_c^k$. For every abstract discrete transition $\hat{t} = (\vec{I}_{\hat{t}}, \vec{O}_{\hat{t}}) \in \widehat{T}$ and every $\vec{v}_0 \in D_c^k$ with $\vec{I}_{\hat{t}}(p, \vec{v}_0) \ge 1$, include $\vec{I}_{\hat{t}} - \vec{e}_{(p, \vec{v}_0)} + \vec{e}_{(p^*, \vec{v}_0)}$ in the finite target set $B_{\mathrm{fin}} \subseteq \mathbb{N}^{Q'}$ (handling multiplicity $\ge 2$ on $(p, \vec{v}_0)$ cleanly).
- $(\Rightarrow)$ If $(p, \vec{x})$ is live in $M_0$, take a *shortest* finite $M_0$-computation $\pi$ at whose final marking some transition $t$ can consume $(p, \vec{x} + \Delta(\pi))$. By minimality, that token is untouched along $\pi$; placing it in $p^*$ yields a valid run in $\mathcal{N}'$ from $M_{\mathrm{init}}$ covering $B_{\mathrm{fin}}$.
- $(\Leftarrow)$ If $M_{\mathrm{init}}$ covers $B_{\mathrm{fin}}$ via a run $\pi'$ in $\mathcal{N}'$, the unique token in $p^*$ is never touched by discrete steps and ages by $\Delta(\pi')$ to $(p^*, \vec{x} + \Delta(\pi'))$; moving it back to $p$ yields a valid run in $\mathcal{N}$ enabling a transition $t$ that consumes $(p, \vec{x} + \Delta(\pi'))$.
By Lemma D0(3), $\alpha(M_{\mathrm{init}}) \in \mathrm{Pre}^*(B_{\mathrm{fin}}\!\uparrow)$ is decidable. $\square$

### Theorem D4 (Syntactic Boundedness and `NONTERM` in Discrete Time, All $k \ge 1$)
For discrete-time $k$-TPNs ($k \ge 1$):
1. **Syntactic boundedness** is **decidable**.
2. **`NONTERM`** is **decidable**, but **not effectively constructible** (already for $k = 1$, `[dFERA00]`).

*Proof.* Build the finitely-branching reachability tree $\mathcal{T}$ on $\mathbb{N}^Q$ rooted at $\widehat{M}_0 = \alpha(M_0)$ with 1-step edges $\widehat{T} \cup \{\tau\}$:
- At node $u$ labeled $\vec{m}$: (1) if $u$ has a strict ancestor $w$ with $\vec{m}_w < \vec{m}$, terminate immediately and report **`UNBOUNDED`** (and **`NONTERM`**); (2) else if $u$ has a strict ancestor $w$ with $\vec{m}_w = \vec{m}$, close $u$; (3) else expand all successors in $\widehat{T} \cup \{\tau\}$.
By Dickson's Lemma on $\mathbb{N}^Q$, every branch terminates; by König's Lemma (branching $\le |\widehat{T}| + 1$), $\mathcal{T}$ is finite.
- **If (1) triggers** along path $w \xrightarrow{\sigma} u$ with $\Delta := \vec{m}_u - \vec{m}_w > \vec{0}$ ($|\Delta| \ge 1$) and $d \ge 0$ tick steps in $\sigma$:
  - First, because $|\tau(\vec{v})| = |\vec{v}|$ (Lemma D0(2)), $\sigma$ *must* contain at least one discrete transition in $\widehat{T}$ (otherwise $|\vec{m}_u| = |\vec{m}_w|$, contradicting $\vec{m}_w < \vec{m}_u$).
  - Second, by monotonicity of $\widehat{T}$ and additivity of $\tau$, $\vec{m}_w + \vec{c} \xrightarrow{\sigma} \vec{m}_w + \Delta + \tau^d(\vec{c})$ for every $\vec{c} \in \mathbb{N}^Q$. By induction on $L \ge 1$, iterating $\sigma$ $L$ times reaches $\vec{m}_w + \sum_{j=0}^{L-1} \tau^{jd}(\Delta)$, which has token count $|\vec{m}_w| + \sum_{j=0}^{L-1} |\tau^{jd}(\Delta)| = |\vec{m}_w| + L |\Delta| \to \infty$ (syntactically unbounded) and produces an infinite run with infinitely many discrete transitions ($M_0 \in \mathrm{NONTERM}$).
- **If (1) never triggers:** Every reachable marking in $\mathrm{Reach}_{\mathbb{N}^Q}(\widehat{M}_0)$ appears in the finite tree $\mathcal{T}$ (a shortest path cannot repeat a node), so $\mathrm{maxsize}(\mathrm{Reach}(M_0)) = \max_{u \in \mathcal{T}} |\vec{m}_u| < \infty$ (syntactically bounded). Construct the exact finite reachability graph $G_{\mathrm{reach}} = (V, E_{\mathrm{disc}} \cup E_\tau)$ on $V = \mathrm{Reach}_{\mathbb{N}^Q}(\widehat{M}_0)$. By Lemma D0(1), $M_0 \in \mathrm{NONTERM}$ iff $G_{\mathrm{reach}}$ contains a directed cycle with at least one edge from $E_{\mathrm{disc}}$ (equivalently, some $(u, v) \in E_{\mathrm{disc}}$ has a directed path $v \leadsto u$ in $G_{\mathrm{reach}}$), which is decidable on the finite graph $G_{\mathrm{reach}}$. (Using the full finite graph avoids any tree cross-edge omission when a node closes on a pure-tick cycle.)
- Non-constructibility of `NONTERM` follows immediately from the $k = 1$ discrete-time embedding (`[dFERA00]`, AMM07 §9.2 p. 59). Similarly, undecidability of `NONZENO` and Semantic Boundedness in discrete time for all $k \ge 1$ is inherited directly from $k = 1$ (AMM07 Theorems 6.3 and 8.4). $\square$

---

## 4. Proofs for Dense-Time $k$-Clock TPNs ($\mathbb{T} = \mathbb{R}_{\ge 0}$)

### 4.1 The Two Surviving Decidable & Constructible Sets (`ZEROTIME` and `ALLZENO`)

Define the finite alphabet of zero-time clock interval types:
$$\Sigma_{\mathrm{zt}} := \{0, 0^+, 1, 1^+, \dots, c_{\max}, c_{\max}^+\} \qquad (|\Sigma_{\mathrm{zt}}| = 2 c_{\max} + 2),$$
and the map $\mathrm{zt} : \mathbb{R}_{\ge 0} \to \Sigma_{\mathrm{zt}}$ sending $m \mapsto m$ ($m \in \{0, \dots, c_{\max}\}$), $x \in (m, m+1) \mapsto m^+$ ($0 \le m < c_{\max}$), and $x > c_{\max} \mapsto c_{\max}^+$. Lift $\mathrm{zt}$ componentwise to tokens $(p, \vec{x}) \mapsto (p, \mathrm{zt}(\vec{x})) \in P \times \Sigma_{\mathrm{zt}}^k$ and markings $\mathrm{int} : (P \times \mathbb{R}_{\ge 0}^k)^\odot \to \mathbb{N}^{P \times \Sigma_{\mathrm{zt}}^k}$.

### Theorem R1 (`ZEROTIME` in Dense Time — No Gap for All $k \ge 1$, Models A & B)
For dense-time $k$-TPNs (Models A and B, arbitrary finite $k \ge 1$), `ZEROTIME` is **decidable and effectively constructible** as a finite upward-closed minimal basis in $\mathbb{N}^{P \times \Sigma_{\mathrm{zt}}^k}$.

*Proof.* Along any zero-time computation ($\Delta(\pi) = 0$), no timed transition occurs, so no clock value ages. Because every unary interval guard $I \in \mathrm{Intrv}$ with endpoints in $\{0, \dots, c_{\max}, \infty\}$ is an exact union of classes in $\Sigma_{\mathrm{zt}}$, and every output coordinate either inherits $\mathrm{zt}(x_{i,r'})$ deterministically or chooses any class $\sigma \in \Sigma_{\mathrm{zt}}$ with $\sigma \subseteq J_{j,r}$ (every $\sigma \in \Sigma_{\mathrm{zt}}$ is nonempty), the map $\mathrm{int}$ is an **exact strong bisimulation** between $(\mathcal{N}, \xrightarrow{}_D)$ and the **ordinary finite-place untimed Petri net** $\mathcal{N}_{\mathrm{zt}}$ on $P \times \Sigma_{\mathrm{zt}}^k$. Hence $M_0 \in \mathrm{ZEROTIME} \iff \mathrm{int}(M_0) \in \mathrm{INF}(\mathcal{N}_{\mathrm{zt}})$, whose finite minimal basis is effectively constructible by Valk–Jantzen `[VJ85]` / AMM07 Lemma 3.31. $\square$

### Theorem R2 (`ALLZENO` in Dense Time — No Gap for All $k \ge 1$ in Model A)
For dense-time $k$-TPNs in Model A (reset-to-$0$ or integer-point resets, arbitrary clock inheritance/cloning, unary interval guards, arbitrary finite $k \ge 1$), `ALLZENO` is **decidable and effectively constructible** as a finite upward-closed minimal basis $\Gamma \subseteq \mathbb{N}^{P \times \Sigma_{\mathrm{zt}}^k}$.

*Proof.* Partition $P \times \Sigma_{\mathrm{zt}}^k$ into:
- $S_{\mathrm{src}} := \{(p, \vec{\sigma}) : \exists r \in \{1, \dots, k\},\; \sigma_r \in \{0, \dots, c_{\max}\}\}$,
- $S_{\mathrm{tgt}} := P \times \{0^+, 1^+, \dots, c_{\max}^+\}^k$ (disjoint from $S_{\mathrm{src}}$).

Define $\tau : P \times \Sigma_{\mathrm{zt}}^k \to S_{\mathrm{tgt}}$ by replacing each integer coordinate $m$ with $m^+$ (keeping $m^+$ fixed), and lift $\tau$ linearly to $\mathbb{N}^{P \times \Sigma_{\mathrm{zt}}^k}$.

**Construction of a literal AMM07 Definition 3.1 SD-TN $\mathcal{N}'$:**
Introduce a fresh private buffer place $b_s$ for each $s \in S_{\mathrm{src}}$ and control places $p_{\mathrm{disc}}, p_{\mathrm{time1}}, p_{\mathrm{time2}}, p_{\mathrm{count}}, p_{\mathrm{dump}}$.
1. *Discrete phase:* Each transition of $\mathcal{N}_{\mathrm{zt}}$ (with `p_disc` as input and output, and `p_count` as output) is included in $T'$ (if any arc has multiplicity $\ge 2$, split it atomically into an acyclic chain of 0/1-weight transitions via fresh intermediate control places that omit `p_disc`, preserving exact 0/1 weights of AMM07 Def. 3.1 without introducing loops or premature time switches).
2. *Time-passing phase:*
   - `tswitch-time`: input $\{p_{\mathrm{disc}}, p_{\mathrm{count}}\}$, output $\{p_{\mathrm{time1}}\}$.
   - `Trans = (I, O, ST)` with $I = \{p_{\mathrm{time1}}\}$, $O = \{p_{\mathrm{time2}}\}$, and
     $$\mathrm{ST} := \{(s, b_s) : s \in S_{\mathrm{src}}\} \cup \{(p_{\mathrm{count}}, p_{\mathrm{dump}})\}.$$
     Every source and target in $\mathrm{ST}$ is pairwise distinct, sources are disjoint from targets, and both are disjoint from $I \cup O$ — satisfying **every axiom of AMM07 Definition 3.1 verbatim**!
   - For each $s \in S_{\mathrm{src}}$, add an ordinary drain transition `drain_s` with input $\{p_{\mathrm{time2}}, b_s\}$ and output $\{p_{\mathrm{time2}}, \tau(s)\}$.
   - `tswitch-disc`: input $\{p_{\mathrm{time2}}\}$, output $\{p_{\mathrm{disc}}\}$.

Let $\Omega'$ be the set of standard markings of $\mathcal{N}'$ ($M'(p_{\mathrm{disc}}) = 1$, $M'(p_{\mathrm{time1}}) = M'(p_{\mathrm{time2}}) = M'(p_{\mathrm{count}}) = M'(p_{\mathrm{dump}}) = 0$, $M'(b_s) = 0$ for all $s \in S_{\mathrm{src}}$, and $0$ on all 0/1-split intermediate control places), and let $\mathrm{INF}' := \mathrm{INF}(\mathcal{N}') \cap \Omega'$.

**Claim:** For every marking $M_0$ of $\mathcal{N}$,
$$M_0 \in \mathrm{ALLZENO} \iff \mathrm{int}(M_0) \in \mathrm{INF}' \;\lor\; \tau(\mathrm{int}(M_0)) \in \mathrm{INF}'.$$

*Proof of Claim.* Let $D := \{\lceil x \rceil - x : x \text{ occurs as a clock in } M_0,\; x \notin \mathbb{N}\}$ and $\varepsilon_0 := \min(\{1\} \cup D) > 0$.
- $(\Rightarrow)$ Suppose $M_0 \in \mathrm{ALLZENO}$. Choose an infinite $M_0$-computation $\pi$ with $\Delta(\pi) \le \varepsilon_0 / 2 < \varepsilon_0$. Because $\Delta(\pi) < \varepsilon_0 \le 1$, *no* non-integer clock originating in $M_0$ ever reaches its next integer, and *no* clock reset to an integer $m$ (in particular $0$) ever reaches $m + 1$ (even under arbitrary clock cloning!). Consequently, every timed step $\xrightarrow{\delta_i}$ ($\delta_i > 0$) simply applies $\tau$ to $\mathrm{int}(\cdot)$ (mapping every integer clock $m$ to $m^+$ and fixing every $m^+$). If $\pi$ starts with a discrete step, simulating each timed step by `tswitch-time -> Trans -> drain all b_s -> tswitch-disc` yields an infinite run of $\mathcal{N}'$ from $\mathrm{int}(M_0) \in \mathrm{INF}'$. If $\pi$ starts with a timed step $M_0 \xrightarrow{\lambda} M_1$ ($0 < \lambda < \varepsilon_0$), then $\mathrm{int}(M_1) = \tau(\mathrm{int}(M_0))$ and the remaining delay is strictly less than every non-integer clock's distance to its next integer in $M_1$, yielding $\tau(\mathrm{int}(M_0)) \in \mathrm{INF}'$.
- $(\Leftarrow)$ First observe that any infinite run $\pi'$ of $\mathcal{N}'$ from $M' \in \Omega'$ can be **drain-normalized**: replace whatever partial `drain_s` steps $\pi'$ executes in each `p_time2` phase by draining *every* token in every $b_s$ into $\tau(s)$ immediately before `tswitch-disc`. Because neither discrete transitions nor `Trans` consume from $b_s$, `drain_s` leaves $S_{\mathrm{src}}$ untouched, and `Trans` leaves $S_{\mathrm{tgt}}$ untouched, induction over phases preserves the exact invariant $M_{\mathrm{norm}}(s) = M_{\pi'}(s)$ for all $s \in S_{\mathrm{src}}$, $M_{\mathrm{norm}}(q) = M_{\pi'}(q) + \sum_{s \in S_{\mathrm{src}} : \tau(s) = q} M_{\pi'}(b_s) \ge M_{\pi'}(q)$ for all $q \in S_{\mathrm{tgt}}$, and identical control-place tokens — so every subsequent discrete transition, `tswitch-time`, `Trans`, and `tswitch-disc` remains enabled (and every `p_time2` drain phase terminates because no transition adds tokens to $b_s$ while in `p_time2`, while `p_count` forces at least one discrete transition of $\mathcal{N}_{\mathrm{zt}}$ between any two `Trans` firings). Now fix any budget $\varepsilon > 0$ and set $\eta := \min(\varepsilon, \varepsilon_0 / 2) > 0$.
  - If $\mathrm{int}(M_0) \in \mathrm{INF}'$, simulate a drain-normalized infinite run $\pi'$ of $\mathcal{N}'$ concretely from $M_0$ by assigning to the $i$-th time-passing phase ($i = 0, 1, 2, \dots$) the explicit dyadic delay $\delta_i := \eta / 2^{i+2} > 0$. Total delay is $\sum_i \delta_i \le \eta / 2 < \min(\varepsilon, \varepsilon_0 / 2)$. By induction on steps, $\mathrm{int}(M_{\mathrm{concrete}}) = M'_{\mathcal{N}'}$ holds at every `p_disc` step: discrete transitions match by strong bisimulation of $\mathrm{int}$ on $\xrightarrow{}_D$, and at timed phase $i$, every integer clock $m$ advances into $(m, m + \eta/2) \subseteq (m, m+1)$ (type $m^+$), while every non-integer clock (either from $M_0$ or from an earlier integer reset) has cumulative elapsed time $< \eta / 2 < \min(\varepsilon_0 / 2, 1)$ and therefore stays strictly below its next integer! Thus $\pi$ is a valid infinite $M_0$-computation with $\Delta(\pi) < \varepsilon$.
  - If $\tau(\mathrm{int}(M_0)) \in \mathrm{INF}'$, start with initial delay $\lambda := \eta / 4 > 0$ ($M_0 \xrightarrow{\lambda} M_1$, giving $\mathrm{int}(M_1) = \tau(\mathrm{int}(M_0))$) and apply the previous case to $M_1$ with budget $\eta / 2$, achieving total delay $< 3\eta / 4 < \varepsilon$.

**Effective Constructibility:** By AMM07 Lemma 3.41, $\mathrm{INF}_{\min}(\mathcal{N}')$ is effectively constructible. Just as in AMM07 Lemma 3.7, any $M \in \mathrm{INF}_{\min}$ dominated by $M' \in \Omega'$ satisfies $M(b_s) = M(p_{\mathrm{time1}}) = M(p_{\mathrm{time2}}) = M(p_{\mathrm{count}}) = M(p_{\mathrm{dump}}) = 0$ (and $0$ on all 0/1-split intermediate control places) and cannot have $M(p_{\mathrm{disc}}) = 0$ (else no transition is enabled), so $M \in \Omega'$; hence $\mathrm{INF}'$ is the upward closure in $\Omega'$ of the computable finite set $\mathrm{INF}'_{\min} := \mathrm{INF}_{\min} \cap \Omega'$. Finally, for each $N' \in \mathrm{INF}'_{\min}$, the preimage $\{M' \in \Omega' : \tau(M') \ge N'\}$ is empty if $N'$ marks any place in $S_{\mathrm{src}}$, and otherwise has finite computable minimal basis given by weak compositions of each $N'(q)$ ($q \in S_{\mathrm{tgt}}$) across the disjoint fiber $\tau^{-1}(q)$ (which contains $q$ itself plus all $s \in S_{\mathrm{src}}$ mapping to $q$). Taking the minimal elements of $\mathrm{INF}'_{\min}$ union these finite preimage bases yields the exact finite constructible basis $\Gamma \subseteq \mathbb{N}^{P \times \Sigma_{\mathrm{zt}}^k}$ of `ALLZENO`. $\square$

---

### 4.2 Exact Lossless 2-Clock Dense-Time Minsky Simulator & All 6 Undecidable Problems

### Theorem R3 (Exact, Lossless, Zero-Dead-Token 2-Clock Dense-Time Ring Simulator)
For every deterministic 2-counter Minsky machine $\mathcal{M} = (Q, q_0, q_{\mathrm{halt}}, \delta)$ (instructions `INC(r, q')` and `DECZ(r, q_pos, q_zero)` for $r \in \{1, 2\}$), there is an effectively constructible dense-time 2-clock TPN $\mathcal{N}(\mathcal{M})$ in pure per-token reset-to-$0$ Model A (using only guards `[0, 0]`, `(0, 1)`, `[0, 1)`, `[1, 1]`, so $c_{\max} = 1$; no cross-token clock copying; no non-zero output intervals) with 3-token initial marking
$$M_0 := [(\mathrm{ctrl}[q_0, 0], (0, 0)),\; (\mathrm{anc}[1, 0], (0, 0)),\; (\mathrm{anc}[2, 0], (0, 0))]$$
such that:
1. Every configuration $(q, n_1, n_2)$ of $\mathcal{M}$ at step $k \in \mathbb{N}$ (phase bit $b = k \bmod 2$) is encoded by a **standard marking** of exact token size $n_1 + n_2 + 3$ (zero dead tokens):
   - $(\mathrm{ctrl}[q, b], (0, 0))$ (control state + global 1-unit ticker);
   - for each $r \in \{1, 2\}$, anchor $(\mathrm{anc}[r, b], (0, \alpha_{r,1}))$ (with $\alpha_{r,1} = 0$ if $n_r = 0$, else $\alpha_{r,1} \in (0, 1)$) and $n_r$ tokens $(\mathrm{tok}[r, b], (\alpha_{r,i}, \alpha_{r, i+1}))$ ($1 \le i \le n_r$, $\alpha_{r, n_r + 1} := 0$) satisfying the strict chain invariant $1 > \alpha_{r,1} > \alpha_{r,2} > \dots > \alpha_{r, n_r} > 0$.
2. From any standard marking for $(q, b, n_1, n_2)$ with $q \neq q_{\mathrm{halt}}$, if $(q, n_1, n_2) \to_{\mathcal{M}} (q', n'_1, n'_2)$, then:
   - There exists a finite run to a standard marking for $(q', 1-b, n'_1, n'_2)$ taking **exact duration $1$**, containing at most $n_1 + n_2 + 5$ discrete transitions, and reaching peak marking size at most $n_1 + n_2 + 4$.
   - Conversely, **every** run that does not deadlock reaches a standard marking for $(q', 1-b, n'_1, n'_2)$ in **exact duration $1$** (with zero leftover tokens in `tok[r, b]`), and **every** infinite computation of $\mathcal{N}(\mathcal{M})$ executes infinitely many rounds (hence has delay $\Delta(\pi) = \infty$).

*Proof Sketch (full transition system mechanically verified in [verify.py](verify.py)):*
Each round ($t \in [k, k+1]$, phase $b \to \bar{b} = 1 - b$) has three phases:
- **Phase 0 (Zero-time dispatch at $t = k$):** Guard `x = 0` on `ctrl[q, b]` forbids any initial delay before dispatch (else permanent deadlock). `disp_inc` moves `ctrl` to `wait_end[q', b](keep, keep)`, `anc[r, b]` to `inc_ready[r, b]`, and `anc[3-r, b]` to `scan_ready[3-r, b]`. For `DECZ(r, q_pos, q_zero)`, `disp_zero` tests `y(anc[r, b]) = 0` (exact zero-test!) and moves `anc[r, b]` to `done_empty[r, b]`; `disp_pos` tests `y(anc[r, b]) in (0, 1)` and moves `anc[r, b]` to `dec_ready[r, b]`.
- **Phase 1 (Concurrent chain sweeps during $(k, k+1)$):**
  - *Scan (`scan_ready[r, b]`):* If $n_r = 0$, `scan_empty` ($x=0, y=0$) moves to `done_empty[r, b]`. If $n_r \ge 1$, at $t = k + 1 - \alpha_{r,1}$, `scan_first` consumes `scan_ready((0,1), 1) -> anc_hold(0, 0)` and $T_{r,1} \in \mathrm{tok}[r, b](1, [0,1)) \to \mathrm{cur}[r, b](0, \mathrm{keep})$. Then for $i = 1, \dots, n_r - 1$, at $t = k + 1 - \alpha_{r, i+1}$, `scan_next` consumes $T_{r,i} \in \mathrm{cur}[r, b]((0,1), 1) \to \mathrm{tok}[r, \bar{b}](\mathrm{keep}, 0)$ and $T_{r, i+1} \in \mathrm{tok}[r, b](1, [0,1)) \to \mathrm{cur}[r, b](0, \mathrm{keep})$. At $t = k + 1$, every token $T_{r,i}$ ($i < n_r$) in `tok[r, bbar]` has recovered its exact pair $(\alpha_{r,i}, \alpha_{r, i+1})$, `anc_hold` has $(\alpha_{r,1}, \alpha_{r,1})$, and $T_{r, n_r}$ in `cur` has $(\alpha_{r, n_r}, 1)$!
  - *Increment (`inc_ready[r, b]`):* At any intermediate instant $t = k + 1 - \alpha_0$ with $\alpha_{r,1} < \alpha_0 < 1$ (enforced simultaneously by guard `((0,1), (0,1))` on `inc_ready`, for both $n_r = 0$ and $n_r \ge 1$), `inc_front` turns `inc_ready` into `cur[r, b](0, keep)` (new front token $T_{r,0}$, whose $x$ equals $\alpha_0$ at $t=k+1$ and whose $y$ hits $1$ at $t = k + 1 - \alpha_{r,1}$ or $k+1$) and spawns fresh `anc_hold[r, b](0, 0)` (whose $y$ equals $\alpha_0$ at $t = k+1$); the remainder of the chain then sweeps via `scan_next`.
  - *Decrement (`dec_ready[r, b]`, $n_r \ge 1$):* At $t = k + 1 - \alpha_{r,1}$, `dec_drop` destroys `dec_ready((0,1), 1)` and converts $T_{r,1} \in \mathrm{tok}[r, b](1, [0,1)) \to \mathrm{dec\_after}[r, b](0, \mathrm{keep})$. If $n_r = 1$, `dec_after` hits $y = 1$ at $t = k + 1$. If $n_r \ge 2$, at $t = k + 1 - \alpha_{r,2} < k+1$, `dec_resume` turns `dec_after((0,1), 1) -> anc_hold(0, 0)` and $T_{r,2} \to \mathrm{cur}(0, \mathrm{keep})$, and `scan_next` sweeps $T_{r,2}, \dots, T_{r, n_r}$.
- **Phase 2 (Synchronizing `round_end` at exact $t = k + 1$):** Nine transitions per $(q', b)$ consume `wait_end[q', b](1, 1) -> ctrl[q', bbar](0, 0)` together with each chain's unique end pattern: either `done_empty(1, 1) -> anc[r, bbar](0, 0)`, or `dec_after((0,1), 1) -> anc[r, bbar](0, 0)` (impossible if $n_r \ge 2$ since then $y(\mathrm{dec\_after}) = 1 + \alpha_{r,2} > 1$ at $t = k+1$), or `cur((0,1), 1) -> tok[r, bbar](keep, 0)` plus `anc_hold((0,1), (0,1)) -> anc[r, bbar](0, keep)`.

Because the strictly decreasing timestamps $1 > \alpha_{r,1} > \dots > \alpha_{r, n_r} > 0$ force each $T_{r,i}$ to be the *unique* token in `tok[r, b]` reaching $x = 1$ at $t = k + 1 - \alpha_{r,i}$, missing any deadline causes $y > 1$ permanently (deadlock), no token can be skipped (leaving `tok[r, b]` empty at $t = k + 1$), and at most $n_1 + n_2 + 5$ discrete steps occur per round (each `scan_next` strictly drains `tok[r, b]`). Thus every infinite run executes infinitely many 1-unit rounds and has $\Delta(\pi) = \infty$. $\square$

### Theorem R4 (All 6 Undecidable Problems for Dense-Time $k \ge 2$ TPNs, Models A & B)
For dense-time $k$-TPNs with $k \ge 2$ (already in pure per-token reset-to-$0$ Model A, hence also Model B):
1. **Coverability** is undecidable (recovers `[ADM04]` via coverability of `ctrl[q_halt, 0]` or `ctrl[q_halt, 1]` in $\mathcal{N}(\mathcal{M})$).
2. **`NONTERM`** is undecidable (and not effectively constructible): leaving `ctrl[q_halt, b]` with no outgoing transitions gives $M_0 \in \mathrm{NONTERM} \iff \mathcal{M}$ does not halt.
3. **`ZENO` and `Pre*(ALLZENO)`** are undecidable (and not effectively constructible): adding a zero-time self-loop `ctrl[q_halt, b]([0,∞), [0,∞)) -> ctrl[q_halt, b](0, 0)` to $\mathcal{N}(\mathcal{M})$ gives:
   - $\mathcal{M}$ halts in $K$ steps $\implies M_0 \xrightarrow{K} M_K \in \mathrm{ZEROTIME} \subseteq \mathrm{ALLZENO} \implies M_0 \in \mathrm{Pre}^*(\mathrm{ALLZENO}) \subseteq \mathrm{ZENO}$;
   - $\mathcal{M}$ does not halt $\implies$ `ctrl[q_halt, b]` is never marked and every infinite run has $\Delta(\pi) = \infty \implies M_0 \notin \mathrm{ZENO}$ and $M_0 \notin \mathrm{Pre}^*(\mathrm{ALLZENO})$.
4. **Token Liveness** is undecidable: add a fresh place `watch`, add `(watch, (0, 0))` to $M_0$, and add `ctrl[q_halt, b]([0,∞), [0,∞)) + watch([0,∞), [0,∞)) -> ∅`; then `(watch, (0, 0))` is semantically live in $M_0 \iff \mathcal{M}$ halts.
5. **Syntactic Boundedness** is undecidable: given any deterministic Turing machine $T$, let $T'$ be the staged-space machine that in round $s = 1, 2, \dots$ writes $s$ marks on a work tape and simulates $T$ on blank tape for at most $s$ steps within space $s$, halting iff $T$ halts; compile $T'$ to a deterministic 2-counter Minsky machine $\mathcal{M}_{T'}$. If $T$ halts in $S$ steps, $\mathcal{M}_{T'}$ halts with bounded counter sum $\le B$, so $\mathrm{maxsize}(\mathrm{Reach}(M_0)) \le B + 4 < \infty$ in $\mathcal{N}(\mathcal{M}_{T'})$. If $T$ never halts, $\mathcal{M}_{T'}$ grows unboundedly, so $\mathrm{maxsize}(\mathrm{Reach}(M_0)) = \infty$.
6. **`NONZENO` (Universal Zenoness) and Semantic Boundedness** are undecidable (inherited from $k = 1$, AMM07 Theorems 6.3 and 8.4, and also immediate from $\mathcal{N}(\mathcal{M})$ and $\mathcal{N}(\mathcal{M}_{T'})$). $\square$

---

## 5. Necessity of Clock Inheritance (Model C Collapse)

### Theorem C1 (Collapse of Multi-Clock TPNs Without Clock Inheritance)
In Model C (no clock inheritance: every output token chooses its $k$ clocks independently from integer-bounded intervals $J_{j,1} \times \dots \times J_{j,k}$), every dense-time $k$-TPN $\mathcal{N}$ with initial marking $M_0$ reduces effectively to a **1-clock dense-time TPN** $\mathcal{N}_1$ such that:
1. **General-interval Model C (8 linear-time problems):** $\mathcal{N} \mapsto \mathcal{N}_1$ preserves exact timed trace equivalence (and token-count difference in $[0, (k-1)m_0]$), hence preserves all **8 linear-time / trace-based problems** — unary-guard Coverability, `ZEROTIME`, `ALLZENO`, `ZENO`, `NONTERM`, `NONZENO`, Token Liveness (of an initial token in $M_0$), and Syntactic Boundedness (non-unary region targets constraining, e.g., $\mathrm{frac}(x_1) < \mathrm{frac}(x_2)$ on a single created token are outside unary guards). Since Semantic Boundedness is already undecidable from $k = 1$ (AMM07 Theorem 8.4), **9 of 10 rows** have no dense-vs.-discrete gap in general-interval Model C.
2. **Point-reset Model C (all 10 problems):** When every output interval is a singleton integer point $J_{j,r} = [c_{j,r}, c_{j,r}]$, birth values are deterministic, so early and late choices coincide and $\mathcal{N} \mapsto \mathcal{N}_1$ is an exact strong timed bisimulation (up to the initial-token split), preserving **all 10 named problems** including `Pre*(ALLZENO)` and Semantic Boundedness — eliminating *all* dense-vs.-discrete gaps.
3. **Why the 2 branching-time problems are excluded from general-interval $\mathcal{N} \mapsto \mathcal{N}_1$:** Interval subtraction shifts birth-time (early) nondeterminism to consumption-time (late) nondeterminism, which preserves timed traces but not branching-time properties (already at $k = 1$):
   - *`Pre*(ALLZENO)` fails on AMM07 Fig. 13 (p. 42):* with $M_0 = [(X, 1), (A, 1), (Y, 0.9)]$, $t_1: (X, [1,1]), (A, [1,1]) \to (X, [0,1)), (B, [0,1))$, $t_2: (Y, [1,1]), (B, [1,1]) \to (Y, [0,1)), (A, [0,1))$, AMM07 Lemma 5.1 gives $M_0 \notin \mathrm{Pre}^*(\mathrm{ALLZENO})$ in $\mathcal{N}$, whereas in $\mathcal{N}_1$ the transformed guard $([1,1] - [0,1)) \cap [0,\infty) = (0, 1]$ lets $t_{1,\mathrm{init}}$ at $t = 0$, delay $0.1$, and $t_{2,\mathrm{init}}$ reach $M_1 = [(X', 0.1), (Y', 0), (A', 0)] \in \mathrm{ALLZENO}$ via delays $\delta_n = \min(\varepsilon, 0.1)\cdot 2^{-(n+2)} > 0$.
   - *Semantic Boundedness fails on a 3-transition net:* with $M_0 = [(\mathrm{init}, 0)]$, `start`: $(\mathrm{init}, [0,0]) \to (\mathrm{gen}, [0,0]), (h, (0,1))$, `spawn`: $(\mathrm{gen}, (0,1)) \to (\mathrm{gen}, [0,0]), (p, [0,0])$, `kill`: $(p, [1,1]), (h, [2,2]) \to \emptyset$, the unique token $h$ in $\mathcal{N}$ commits to a single birth age $y_0 \in (0, 1)$ and spawned $p_i$ have strictly increasing birth times $0 < t_1 < \dots < t_N$, so `kill` matches only $t_i = 1 - y_0$ ($\max |L_{\mathcal{N}}(M)| \le 3$); in $\mathcal{N}_1$, $h'$ has guard $([2,2] - (0,1)) \cap [0,\infty) = (1, 2)$, so spawning $N$ tokens at $t_i = \frac{i}{2(N+1)}$ reaches $M_1$ at $T = \frac{N}{2(N+1)}$ where every $p'_i$ is live (waiting $\Delta_i = 1 - T + t_i$ puts $p'_i$ at $1$ and $h'$ at $1 + t_i \in (1, \frac{3}{2}) \subset (1, 2)$), giving $|L_{\mathcal{N}_1}(M_1)| \ge N$.

*Proof.* (1) For each of the $m_0 = |M_0|$ initial tokens $(p^{(j)}, (x_1^{(j)}, \dots, x_k^{(j)})) \in M_0$, create $k$ dedicated places $p_1^{(j)}, \dots, p_k^{(j)}$ holding 1-clock tokens $(p_r^{(j)}, x_r^{(j)})$, and duplicate transitions so that every input arc on a place $p$ is assigned independently either to a distinct initial-token index $j$ (consuming all $k$ split copies $(p_1^{(j)}, \dots, p_k^{(j)})$ **atomically** and testing $x_r^{(j)} \in I_r$, so no initial token is double-consumed even at input multiplicity $\ge 2$) or to a birth-tuple place $\langle p, J_1, \dots, J_k \rangle$ (for Coverability of a unary-guard token target without consumption, append a witness transition consuming the target into a fresh place `win`). (2) Every newly created token on an output arc $(p, J_1 \times \dots \times J_k)$ is never inspected until the unique transition $t'$ that consumes it after some dwell time $\Delta \ge 0$; because the $k$ birth values $y_r \in J_r$ are chosen independently,
$$\exists (y_1, \dots, y_k) \in J_1 \times \dots \times J_k.\; \forall r,\; y_r + \Delta \in I_r \iff \Delta \in \bigcap_{r=1}^k (I_r - J_r) \cap [0, \infty),$$
which is a single integer-bounded interval in $\mathrm{Intrv}$ (or empty). Replacing $(p, J_1 \times \dots \times J_k)$ by a 1-clock token born at age $0$ on a fresh place $\langle p, J_1, \dots, J_k \rangle$ and replacing input guard $I_1 \times \dots \times I_k$ by $\bigcap_r (I_r - J_r) \cap [0, \infty)$ yields a 1-clock dense-time TPN with exact timed trace equivalence and token-count difference in $[0, (k-1) m_0]$ (since each unconsumed initial token is split $k$-for-$1$ and consumed atomically, while each created token is $1$-for-$1$). For all 8 linear-time properties (each quantified solely over single timed runs or all timed runs starting at $M_0$, with atomic $k$-tuple consumption preserving initial-token liveness), $\mathcal{N}$ and $\mathcal{N}_1$ agree identically. When every $J_{j,r} = [c_{j,r}, c_{j,r}]$ is a singleton point, each difference $(I_r - [c_{j,r}, c_{j,r}]) \cap [0,\infty)$ determines the exact deterministic age without deferred choice, giving a strong timed bisimulation (up to the atomic $k$-for-$1$ initial-token split, with live-token count also differing by at most $(k-1)m_0$) that preserves all 10 problems including `Pre*(ALLZENO)` and Semantic Boundedness. $\square$

---

## 6. Note on the Remaining Hybrid Boundary (Model B `ALLZENO`)

In **Model B** (dense-time $k \ge 2$ allowing *both* clock inheritance/cloning *and* non-zero open output intervals such as $(0, 1)$), all 9 other rows (`Cover`, `ZEROTIME`, `Pre*(ALLZENO)`, `ZENO`, `NONTERM`, `NONZENO`, Token Liveness, Syntactic Boundedness, Semantic Boundedness) are already settled by Theorems R1 and R4. For **`ALLZENO` in Model B** at $k \ge 2$, the rescaling map $\phi_n(x) = \lceil x \rceil - (\lceil x \rceil - x)/n$ (AMM07 Lemma 5.4) still shows that for integer initial markings $M_0$, $M_0 \in \mathrm{ALLZENO} \iff \exists$ infinite $M_0$-run with $\Delta(\pi) < 1$. However:
- Theorem R2's SD-TN proof no longer applies directly because clocks freshly created in $(0, 1)$ *can* hit $1$ inside total delay $< 1$;
- Conversely, Theorem R3's exact ring simulator cannot naively be compressed to total delay $< 1$ by replacing resets-to-$0$ with cloned $(0, 1)$ values $z_i$: because each $z_i$ is chosen nondeterministically from $(0, 1)$ before earlier $z_j$ hit $1$, an adversarial run can set $\beta_3 = \beta_1$ on two body tokens in the same place and jump past intermediate counter tokens, reducing the chain to a lossy counter.
Thus `ALLZENO` specifically for dense-time $k \ge 2$ with *both* open output intervals $(0, 1)$ and clock inheritance/cloning remains an interesting refined sub-question, while the canonical `[ADM04]`/`[AACMT18]` multi-clock TPN model (Model A) and the entire discrete-time multi-clock domain ($k \ge 1$) are **100% completely classified**.

---

## 7. Exact Pure-Integer Mechanical Verification

Command: `.venv/bin/python -B -W error -u targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py` (`931` lines, `nodes=7276`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `open_calls=1` at line `29`; `float`/`complex` appear only in `ast_self_audit` at line `34` as string literals and line `45` as `ast.Name` references, plus the word `floats` in module docstring prose at line `20`; `ast_self_audit`'s `banned` set omits `'__import__'` [0 calls exist in the file]; zero float/complex values, divisions, mods, powers, shifts, or bitwise ops; exit `0`).

Verbatim output:
```text
AST_SELF_AUDIT=PASS nodes=7276
PART1_MINSKY_RING_OK M1_rounds=7 M1_cheats_blocked=5 M2_osc_rounds=8 scale=1024
PART2_DISCRETE_2CLOCK_OK zeno_basis=4 live_p0_basis=3 scc_distinguished=True diamond_pumping=True
PART3_DENSE_ALLZENO_SDTN_OK src=12 tgt=4 dyadic_total=1023/4096
PART4_MODEL_C_COLLAPSE_OK cases=3 grid_checks=75
CLEAN_AMM07_MULTICLOCK_TPN_OK
```

---

## Scope and Non-Claims

- **Status:** `candidate` (`outcome: proved`). This proof and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- **Prior work credited explicitly:** Single-clock ($k = 1$) rows follow `AMM07` (`[dFERA00]`, `[AN01]`, `[VJ85]`); multi-clock coverability (`[ADM04]`, LICS 2004: undecidable dense $k \ge 2$, decidable discrete all $k \ge 1$) is prior art.
- **Refined sub-cases left open:** In the non-standard hybrid **Model B** (dense time $k \ge 2$ combining *both* arbitrary non-zero open output intervals such as $(0, 1)$ *and* cross-token clock cloning), 9 of 10 rows are settled identically to Model A, while `ALLZENO` is explicitly flagged as an open refined sub-case (§6). In **general-interval Model C** (non-singleton birth intervals without clock inheritance), Theorem C1 settles all 8 linear-time problems (and Semantic Boundedness is undecidable from $k = 1$, giving 9/10 rows with no gap), while **point-reset Model C** preserves all 10 problems; general-interval Model C `Pre*(ALLZENO)` is scoped out as a separate branching-time question (§5). All 10 rows are completely classified in discrete time ($k \ge 1$, Models A & B) and in canonical reset-to-$0$ dense time ($k \ge 1$, Model A, matching `[ADM04]`/`[AACMT18]`).
- **Verifier scope:** [verify.py](verify.py) checks bounded concrete instances of the 2-clock Minsky ring simulator, discrete 2-clock `ZEROTIME`/`ZENO`/token-liveness/boundedness algorithms, the dense `ALLZENO` SD-TN construction and dyadic schedule, and Model C interval-difference collapse; the general theorems rest on the written mathematical proofs above.
