# Counterexample: Trace-by-Trace Testing with Failure Probabilities Does Not Coincide with $\sim_{\mathrm{PF,dis}}$ or $\sim_{\mathrm{PF}}$

## Target Conjecture

In Marco Bernardo, Rocco De Nicola, and Michele Loreti, *Revisiting Trace and Testing Equivalences for Nondeterministic and Probabilistic Processes*, *LMCS* **10**(1:16)2014, pp. 1–42 (`doi:10.2168/LMCS-10(1:16)2014`, `arXiv:1402.5365`, Section 7, `lmcs.tex:3284–3288`):

> *"While in the fully nondeterministic case the two semantics coincide [DeN87], we have shown that $\sim_{\mathrm{PTe\text{-}tbt,dis}}$ is strictly finer than $\sim_{\mathrm{PF,dis}}$, while $\sim_{\mathrm{PTe\text{-}tbt}}$ is strictly coarser than $\sim_{\mathrm{PF}}$. We conjecture that the former two equivalences and the latter two equivalences respectively coincide if, in the trace-by-trace approach, we compare not only trace-based probabilities of reaching success, but also failure probabilities, i.e., the probabilities of performing maximal computations compatible with a certain trace that do not reach success."*

## Formalized Refined Equivalences

Given an NPLTS $\mathcal{L} = (S, A, \to)$, an NPT $\mathcal{T} = (O, A, \to_{\mathcal{T}})$ with initial state $o \in O$ and success state $\omega \in O$, a resolution $\mathcal{Z}$ of $(s, o)$ in the fully synchronous parallel composition $\mathcal{L} \parallel \mathcal{T}$ (Definition `def:par_comp`), and a trace $\alpha \in A^*$, partition the maximal $\alpha$-compatible computations $\mathcal{CC}_{\max}(z_{s,o}, \alpha)$ into:
- $\mathcal{SCC}(z_{s,o}, \alpha)$: maximal $\alpha$-compatible computations ending in a configuration $(s', \omega)$;
- $\mathcal{FCC}_{\mathrm{t}}(z_{s,o}, \alpha) := \mathcal{CC}_{\max}(z_{s,o}, \alpha) \setminus \mathcal{SCC}(z_{s,o}, \alpha)$: maximal $\alpha$-compatible computations that do not reach $\omega$.

Let $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}$ (resp. $\sim_{\mathrm{PTe\text{-}tbt+sf}}$) be obtained from Definition `def:ptetbtdis` (resp. Definition `def:ptetbt`) by requiring, alongside $\mathrm{prob}(\mathcal{SCC}(z_{s_1, o}, \alpha)) = \mathrm{prob}(\mathcal{SCC}(z_{s_2, o}, \alpha))$, also
$$\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z_{s_1, o}, \alpha)) = \mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z_{s_2, o}, \alpha)).$$
Superscript $\mathrm{ct}$ denotes the variants based on randomized schedulers (combined transitions).

---

## Structural Remark and Resolution Conventions

1. **Half 1 fails trivially from the paper itself:** Adding a constraint can only refine an equivalence, so
   $$\sim_{\mathrm{PTe\text{-}tbt,dis+sf}} \;\subseteq\; \sim_{\mathrm{PTe\text{-}tbt,dis}} \;\subsetneq\; \sim_{\mathrm{PF,dis}},$$
   where the strict inclusion is Theorem `thm:ptetbtdis_incl_pfdis` witnessed by Figure `fig:counterex_tefnd_testing`.
2. **Two resolution conventions in `arXiv:1402.5365`:**
   Definition `def:resolution` (`lmcs.tex:387–439`) defines $\mathrm{Res}(s)$ as allowing arbitrary early halting at any state (including individual states inside a probabilistic support), whereas $\mathrm{Res}_{\max}(s)$ forbids extending a resolution further; in §3 (`thm:trace_compat`(1)–(2), `lmcs.tex:657–670`; `lemma:wtset_vs_res_prob`, `lmcs.tex:775–815`; `thm:ptr_char_wtset`, `lmcs.tex:832`) and §6 (`lmcs.tex:2938, 3058`), the paper treats $\mathrm{Res}$ in $\mathrm{PTr}/\mathrm{PF}$ as disallowing partial halting inside probabilistic supports (allowing only maximal resolutions, or halting at the root / at states unable to continue a trace).
   We prove the conjecture is **FALSE under both conventions**:
   - **Deterministic schedulers (both literal `Res` and maximal `Res_max`)** and **maximal / root-halting-only randomized schedulers (`Res_max^{ct}`)**: the fully nondeterministic pair $(s_1, s_2)$ with test $\mathcal{T}$ below satisfies $s_1 \sim_{\mathrm{PF,dis}} s_2$, $s_1 \sim_{\mathrm{PF}} s_2$, $s_1 \sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s_2$, and $s_1 \sim_{\mathrm{PF}}^{\mathrm{ct}} s_2$, yet fails all four refined testing equivalences at trace $\alpha = ab$. Thus $\sim_{\mathrm{PF}} \not\subseteq \sim_{\mathrm{PTe\text{-}tbt+sf}}$ (directly refuting $\sim_{\mathrm{PTe\text{-}tbt+sf}} = \sim_{\mathrm{PF}}$, without needing any reverse inclusion!).
   - **Literal partial-halting `Res^{ct}`**: the 2-state purely probabilistic bisimilar pair $(s'_1, s'_2)$ below satisfies $s'_1 \sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}} s'_2$ (and $s'_1 \sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} s'_2$), yet fails both $\sim_{\mathrm{PF,dis}}^{\mathrm{ct}}$ and $\sim_{\mathrm{PF}}^{\mathrm{ct}}$ at $(ab, \emptyset)$, directly refuting **both** `ct` halves (and showing that $\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} \subseteq \sim_{\mathrm{PF}}^{\mathrm{ct}}$ is in fact **false** under literal partial-halting `Res^{ct}`).

*(Remark on the reverse inclusion under finite-action `Res_max` + root-halting: for finite action sets $A$, one obtains $\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z_{s, o_0}, \alpha)) = \mathrm{prob}(\mathcal{FCC}(z'_s, (\alpha, F)))$ for $\alpha = a_1 \cdots a_n$ using the test $\mathcal{T}'_\varphi$ with $o_0 \xrightarrow{a_1} \cdots \xrightarrow{a_n} o_n$, $o_n \xrightarrow{f} \omega$ for $f \in F$, **and** off-trace blocking transitions $o_i \xrightarrow{d} \mathrm{dead}$ for all $d \in A \setminus \{a_{i+1}\}$ ($0 \le i < n$) so branches choosing $d \neq a_{i+1}$ are retained as failing maximal computations rather than pruned; the case $\alpha = \varepsilon$ requires $o_0 \xrightarrow{f} \omega$ for $f \in F$. We do **not** rely on this reverse inclusion to disprove Half 2, since $(s_1, s_2, \mathcal{T})$ already proves $\sim_{\mathrm{PF}} \not\subseteq \sim_{\mathrm{PTe\text{-}tbt+sf}}$.)*

---

## Exact Counterexample (Both Halves, Deterministic & Randomized Schedulers)

Let $A = \{a, b, c, d\}$, and consider the two finite, acyclic, fully nondeterministic NPLTS processes from Figure `fig:counterex_tefnd_testing` of the paper:

- **$s_1 = a.(b.c + b.d)$:**
  states $\{s_1, u, u_1, u_2, u_3, u_4\}$ with transitions
  $$s_1 \xrightarrow{a} \delta_u, \quad u \xrightarrow{b} \delta_{u_1}, \quad u \xrightarrow{b} \delta_{u_2}, \quad u_1 \xrightarrow{c} \delta_{u_3}, \quad u_2 \xrightarrow{d} \delta_{u_4}.$$
- **$s_2 = a.b.c + a.b.d$:**
  states $\{s_2, v_1, v_2, v_3, v_4, v_5, v_6\}$ with transitions
  $$s_2 \xrightarrow{a} \delta_{v_1}, \quad s_2 \xrightarrow{a} \delta_{v_2}, \quad v_1 \xrightarrow{b} \delta_{v_3}, \quad v_2 \xrightarrow{b} \delta_{v_4}, \quad v_3 \xrightarrow{c} \delta_{v_5}, \quad v_4 \xrightarrow{d} \delta_{v_6}.$$

And consider the NPT $\mathcal{T}$ from the same figure, parameterized by any $p_1, p_2 \in (0, 1)$ with $p_1 + p_2 = 1$ (canonically $p_1 = p_2 = \tfrac{1}{2}$):
- states $\{o, w_1, w_2, x_1, x_2, \omega\}$ with transitions
  $$o \xrightarrow{a} (p_1 \cdot \delta_{w_1} + p_2 \cdot \delta_{w_2}), \quad w_1 \xrightarrow{b} \delta_{x_1}, \quad w_2 \xrightarrow{b} \delta_{x_2}, \quad x_1 \xrightarrow{c} \delta_\omega, \quad x_2 \xrightarrow{d} \delta_\omega.$$

*(Note that $\mathcal{T}$ is finite, acyclic, and even free of internal nondeterminism — it is purely probabilistic!)*

### 1. Equivalence under $\sim_{\mathrm{PF,dis}}$, $\sim_{\mathrm{PF,dis}}^{\mathrm{ct}}$, $\sim_{\mathrm{PF}}$, and $\sim_{\mathrm{PF}}^{\mathrm{ct}}$

For every deterministic scheduler, the resolutions of $s_1$ and $s_2$ are in exact bijection preserving every failure pair $(\alpha, F) \in A^* \times 2^A$:
- stopping at the root ($\varepsilon$ only),
- executing $a$ and stopping at $u$ vs. $v_1$ (both enable $\{b\}$),
- executing $ab$ and stopping at $u_1$ vs. $v_3$ (both enable $\{c\}$), or $u_2$ vs. $v_4$ (both enable $\{d\}$),
- executing $abc$ and stopping at $u_3$ vs. $v_5$ (both enable $\emptyset$),
- executing $abd$ and stopping at $u_4$ vs. $v_6$ (both enable $\emptyset$).

For **maximal / root-halting-only randomized schedulers (`Res_max^{ct}`**, consistent with `thm:trace_compat`(1)–(2) and `lmcs.tex:3058`), the unique binary nondeterministic choice (at $u$ in $s_1$, or at $s_2$ in $s_2$) assigns weights $(1 - q, q)$ for $q \in [0, 1]$ to the two maximal branches, giving every failure pair $(\alpha, F)$ the exact same affine probability $(1 - q) v_1(\alpha, F) + q v_2(\alpha, F)$ in both $s_1$ and $s_2$ (and stopping at the root gives the same trivial distribution in both). Hence
$$s_1 \sim_{\mathrm{PF,dis}} s_2 \quad \text{and} \quad s_1 \sim_{\mathrm{PF}} s_2 \quad (\text{under both } \mathrm{Res} \text{ and } \mathrm{Res}_{\max}),$$
and
$$s_1 \sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s_2 \quad \text{and} \quad s_1 \sim_{\mathrm{PF}}^{\mathrm{ct}} s_2 \quad (\text{under } \mathrm{Res}_{\max}^{\mathrm{ct}} \text{ and root-halting } \mathrm{Res}^{\mathrm{ct}}).$$

*(Convention note: under literal `def:resolution` allowing arbitrary **partial halting inside probabilistic supports** for `Res^{ct}`, $s_2$ can play $s_2 \xrightarrow{a} (\frac{1}{2}\delta_{v_1} + \frac{1}{2}\delta_{v_2})$, halt at $v_1$, and step $v_2 \xrightarrow{b} \delta_{v_4}$, achieving $\mathrm{prob}(\mathcal{FCC}(z_{s_2}, (ab, \emptyset))) = \frac{1}{2}$, which $s_1$ cannot match since $s_1$ achieves only $\{0, 1\}$ at $(ab, \emptyset)$. Thus under literal partial-halting `Res^{ct}`, $s_1 \not\sim_{\mathrm{PF}}^{\mathrm{ct}} s_2$ — and the two `ct` halves are instead refuted directly by the 2-state purely probabilistic pair $(s'_1, s'_2)$ in Section 4 below.)*

*(Exhaustively verified over all $2^4 = 16$ failure sets $F \subseteq A$ and all reachable prefixes in `verify.py`.)*

### 2. Equivalence under $\sim_{\mathrm{PTe\text{-}tbt}}$ (Success Only) on $\mathcal{T}$

In the synchronous product $\mathcal{L} \parallel \mathcal{T}$:
- From $(s_1, o)$: the unique $a$-transition goes to $p_1 \cdot \delta_{(u, w_1)} + p_2 \cdot \delta_{(u, w_2)}$. Because $u$ is copied into two independent states $(u, w_1)$ and $(u, w_2)$, there are **$4$** maximal deterministic resolutions (independently choosing $u_1$ or $u_2$ at each copy):

| Resolution of $(s_1, o)$ | Choice at $(u, w_1)$ | Choice at $(u, w_2)$ | $\alpha = ab$: $(\mathrm{succ}, \mathrm{fail})$ | $\alpha = abc$: $(\mathrm{succ}, \mathrm{fail})$ | $\alpha = abd$: $(\mathrm{succ}, \mathrm{fail})$ |
| --- | --- | --- | --- | --- | --- |
| $Z_{1,1}$ | $b \to (u_1, x_1)$ | $b \to (u_1, x_2)$ | $(0,\ p_2)$ | $(p_1,\ 0)$ | — |
| $Z_{1,2}$ | $b \to (u_1, x_1)$ | $b \to (u_2, x_2)$ | — | $(p_1,\ 0)$ | $(p_2,\ 0)$ |
| **$Z_{1,3}$** | **$b \to (u_2, x_1)$** | **$b \to (u_1, x_2)$** | **$(0,\ 1)$** | — | — |
| $Z_{1,4}$ | $b \to (u_2, x_1)$ | $b \to (u_2, x_2)$ | $(0,\ p_1)$ | — | $(p_2,\ 0)$ |

- From $(s_2, o)$: the root $(s_2, o)$ has two $a$-transitions, giving **$2$** maximal deterministic resolutions:

| Resolution of $(s_2, o)$ | Choice at $(s_2, o)$ | $\alpha = ab$: $(\mathrm{succ}, \mathrm{fail})$ | $\alpha = abc$: $(\mathrm{succ}, \mathrm{fail})$ | $\alpha = abd$: $(\mathrm{succ}, \mathrm{fail})$ |
| --- | --- | --- | --- | --- |
| $Z_{2,1}$ | $a \to (v_1, \cdot)$ | $(0,\ p_2)$ | $(p_1,\ 0)$ | — |
| $Z_{2,2}$ | $a \to (v_2, \cdot)$ | $(0,\ p_1)$ | — | $(p_2,\ 0)$ |

*(A dash `—` indicates $\mathcal{CC}_{\max}(z, \alpha) = \emptyset$, so that resolution is not in $\mathrm{Res}_{\max, \alpha}$.)*

Notice why the authors verified $s_1 \sim_{\mathrm{PTe\text{-}tbt}} s_2$ on $\mathcal{T}$ (arXiv `lmcs.tex:1609–1623`): looking at success probabilities alone, $Z_{1,3}$ has $\mathrm{prob}(\mathcal{SCC}(z, ab)) = 0$, which matches both $Z_{2,1}$ and $Z_{2,2}$!

### 3. Failure under $\sim_{\mathrm{PTe\text{-}tbt+sf}}$, $\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}}$, $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}$, and $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}}$

Consider trace $\alpha = ab$ and resolution $Z_{1,3} \in \mathrm{Res}_{\max, ab}(s_1, o)$:
- At $(u_2, x_1)$, $u_2$ enables only $\{d\}$ and $x_1$ enables only $\{c\}$: deadlock (non-successful, probability $p_1$).
- At $(u_1, x_2)$, $u_1$ enables only $\{c\}$ and $x_2$ enables only $\{d\}$: deadlock (non-successful, probability $p_2$).
- Hence $\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z_{1,3}, ab)) = p_1 + p_2 = 1$ (and $\mathrm{prob}(\mathcal{SCC}(z_{1,3}, ab)) = 0$).

In $(s_2, o)$, **every** maximal deterministic resolution has $\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z, ab)) \in \{p_1, p_2\}$ (for $p_1 = p_2 = \tfrac{1}{2}$, both equal $\tfrac{1}{2}$). Since $p_1, p_2 \in (0, 1)$, neither equals $1$.

For **randomized schedulers (`ct`)**, the only nondeterministic choice in $(s_2, o)$ is at the root $(s_2, o)$, choosing the $v_1$-transition with probability $q \in [0, 1]$ and the $v_2$-transition with probability $1 - q$. The resulting maximal resolution has
$$\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z_q, ab)) = q \cdot p_2 + (1 - q) \cdot p_1 \le \max(p_1, p_2) < 1$$
(and identically $\tfrac{1}{2}$ for all $q \in [0, 1]$ when $p_1 = p_2 = \tfrac{1}{2}$).

Therefore $Z_{1,3}$ cannot be matched by any resolution in $\mathrm{Res}_{\max}^{\mathrm{ct}}(s_2, o)$, refuting **all four** equivalences on $(s_1, s_2)$:
$$s_1 \not\sim_{\mathrm{PTe\text{-}tbt+sf}} s_2, \quad s_1 \not\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} s_2, \quad s_1 \not\sim_{\mathrm{PTe\text{-}tbt,dis+sf}} s_2, \quad s_1 \not\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}} s_2.$$

### 4. Direct `ct` Counterexample Under Literal Partial-Halting `Res^{ct}`

If `def:resolution` is read literally to allow **partial halting at individual support states** inside $\mathrm{Res}^{\mathrm{ct}}$ (for $\sim_{\mathrm{PF,dis}}^{\mathrm{ct}}$ and $\sim_{\mathrm{PF}}^{\mathrm{ct}}$), while $\sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}}$ and $\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}}$ still quantify over $\mathrm{Res}_{\max}$ of the parallel composition, consider the purely probabilistic, strongly bisimilar processes over $A = \{a, b\}$:
- **$s'_1$:** $s'_1 \xrightarrow{a} (\frac{1}{2}\delta_{u_1} + \frac{1}{2}\delta_{u_2})$, $u_1 \xrightarrow{b} \delta_{u_3}$, $u_2 \xrightarrow{b} \delta_{u_4}$.
- **$s'_2$:** $s'_2 \xrightarrow{a} \delta_{v_1}$, $v_1 \xrightarrow{b} \delta_{v_2}$.

1. **Testing equivalence ($s'_1 \sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}} s'_2$ and $s'_1 \sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} s'_2$):** Because `def:ptetbtdis` and `def:ptetbt` quantify over **maximal** resolutions $\mathrm{Res}_{\max}$ / $\mathrm{Res}_{\max, \alpha}$ of the parallel composition (disallowing partial halting at enabled states), every $Z \in \mathrm{Res}_{\max}^{\mathrm{ct}}(s'_1 \parallel \mathcal{T})$ corresponds to a resolution $Z' \in \mathrm{Res}_{\max}^{\mathrm{ct}}(s'_2 \parallel \mathcal{T})$ obtained by replacing each paired branch $(u_1, w), (u_2, w)$ (which occur with equal weight $\frac{1}{2} \cdot p_w$ in the tree unfolding and have identical enabled action $\{b\}$ leading to deadlocked states $u_3, u_4$) with the convex combination $\frac{1}{2} Z(u_1, w) + \frac{1}{2} Z(u_2, w)$ at $(v_1, w)$ (and mapping $(u_3, x), (u_4, x)$ to the equally deadlocked $(v_2, x)$). Conversely, any $Z' \in \mathrm{Res}_{\max}^{\mathrm{ct}}(s'_2 \parallel \mathcal{T})$ lifts to $Z \in \mathrm{Res}_{\max}^{\mathrm{ct}}(s'_1 \parallel \mathcal{T})$ by copying $Z'(v_1, w)$ to both $(u_1, w)$ and $(u_2, w)$. Both directions preserve $\mathrm{prob}(\mathcal{SCC}(z, \alpha))$ and $\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z, \alpha))$ (and hence membership in $\mathrm{Res}_{\max, \alpha}$) for every trace $\alpha \in A^*$ and every NPT $\mathcal{T}$. Thus $s'_1 \sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}} s'_2$ and $s'_1 \sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} s'_2$.
2. **Failure inequivalence ($s'_1 \not\sim_{\mathrm{PF}}^{\mathrm{ct}} s'_2$ and $s'_1 \not\sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s'_2$):** Under literal partial-halting $\mathrm{Res}^{\mathrm{ct}}$, $s'_1$ has the valid resolution $s'_1 \xrightarrow{a} (\frac{1}{2}\delta_{u_1} + \frac{1}{2}\delta_{u_2})$, halting at $u_1$, and taking $u_2 \xrightarrow{b} \delta_{u_4}$, which yields $\mathrm{prob}(\mathcal{FCC}(z_{s'_1}, (ab, \emptyset))) = \frac{1}{2}$. In contrast, $s'_2$ has no probabilistic split at $a$ and only a single transition $b$ from $v_1$ (and `def:resolution` combines equally labeled transitions, not halting with transitioning), so every $z \in \mathrm{Res}^{\mathrm{ct}}(s'_2)$ yields $\mathrm{prob}(\mathcal{FCC}(z_{s'_2}, (ab, \emptyset))) \in \{0, 1\}$. Since $\frac{1}{2} \notin \{0, 1\}$, we get $s'_1 \not\sim_{\mathrm{PF}}^{\mathrm{ct}} s'_2$ and $s'_1 \not\sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s'_2$.

---

## Robustness Under Alternative Readings

The witnesses above refute both halves across every reading of the conjecture:
1. Comparing pairs $(\mathrm{prob}(\mathcal{SCC}(z, \alpha)),\ \mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z, \alpha)))$ over $\mathrm{Res}_{\max, \alpha}$: refuted by $Z_{1,3}$ at $\alpha = ab$ ($(0, 1)$ vs. $(0, \tfrac{1}{2})$).
2. Replacing $\mathrm{Res}_{\max, \alpha}$ by $\mathrm{Res}_{\max}$: refuted (no resolution in $\mathrm{Res}_{\max}^{\mathrm{ct}}(s_2, o)$ achieves failure probability $1$ on $ab$).
3. Comparing **only** $\mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z, \alpha))$ (dropping success): refuted ($1 \neq \tfrac{1}{2}$).
4. Deterministic schedulers (both `Res` and `Res_max`) and maximal/root-halting `Res^{ct}`: refuted by $(s_1, s_2, \mathcal{T})$ ($1 > \max(p_1, p_2)$).
5. Literal partial-halting `Res^{ct}`: refuted directly by $(s'_1, s'_2)$ ($\frac{1}{2} \notin \{0, 1\}$ at $(ab, \emptyset)$).

*(Remark: The failure arises directly from the paper's own framework — quantifying over arbitrary NPTs $\mathcal{T}$ with unconstrained history-independent resolutions, which permits probabilistic copying of state $u$. Note also that for Figure `fig:counterex_ptrdis_ptr`, $\sim_{\mathrm{PTe\text{-}tbt+sf}}$ does separate the two models using a deterministic test offering $\{b_1, b_2\}$, matching the paper's intuition in that direction — but adding failure probabilities simultaneously exposes the probabilistic-copying deadlock in Figure `fig:counterex_tefnd_testing`, strictly overshooting $\sim_{\mathrm{PF}}$.)*
