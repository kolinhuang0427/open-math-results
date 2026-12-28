# Exact Complexity of Entailment for Modal Inclusion Logic (`MLInc` and `EMLInc`)

**Target:** Open question in Miika Hannula, *"Validity and Entailment in Modal and Propositional Dependence Logics"*, `arXiv:1608.04301v5` / *Logical Methods in Computer Science* **15**(2:4), 2019 (`doi:10.23638/LMCS-15(2:4)2019`; extracted `tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex`, Table `newresults` L1357 & Conclusion L1369):
> However, we leave determining the exact complexities of validity/entailment of $\mathrm{MLInd}$ and $\mathrm{MLInc}$ as an open problem.

*(Note: Validity $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{MInc}_s)$ were settled in a sibling target `hella-1609.06951-val-minc`; this document settles **entailment** for lax $\mathrm{MLInc}$ and $\mathrm{EMLInc}$.)*

**Main Theorem.** Under standard (lax) team semantics, the entailment problems for modal inclusion logic $\mathrm{MLInc}$ and extended modal inclusion logic $\mathrm{EMLInc}$ are both **$\mathsf{coNEXPTIME}$-complete** (under polynomial-time many-one reductions; $\mathrm{MLInc}$ entailment is $\mathsf{coNEXPTIME}$-hard under $\leq_{\mathrm{m}}^{\mathrm{log}}$).

Specifically, any non-entailment $\Sigma \not\models \psi$ of total size $n = |\Sigma \cup \{\psi\}|$ and maximum modal depth $d \le n$ admits a finite tree countermodel $(\mathcal{T}', T')$ of height at most $d$ and size
$$|W'| \;\le\; \bigl(1 + \sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\varphi)} 2^{|\vec{p}_\alpha|}\bigr)\cdot (d+1)^2 \cdot \max\!\bigl(1,\, m_\Diamond(\varphi) + m_\Box(\psi)\bigr)^d \;=\; 2^{O(n \log n)},$$
where $\varphi = \bigwedge \Sigma$ (for $\Sigma \neq \emptyset$), $\mathrm{subOcc}_{\subseteq}(\varphi)$ is the set of inclusion-atom occurrences in $\varphi$, $m_\Diamond(\varphi)$ is the number of $\Diamond$-occurrences in $\varphi$, and $m_\Box(\psi)$ is the number of $\Box$-occurrences in $\psi$. Guessing $(\mathcal{T}', T')$ and running the polynomial-time $\mathrm{MaxSub}$ labeling algorithm of Hella et al. places non-entailment in $\mathsf{NEXPTIME}$ and hence entailment in $\mathsf{coNEXPTIME}$.

---

## 1. Preliminaries

Following Hannula (`arXiv:1608.04301v5`, Section 2, `entailmentLMCS3.tex` L394–478):

- Fix a finite set of proposition variables $\Phi$. Formulas of **modal inclusion logic** $\mathrm{MLInc}(\Phi)$ are built in negation normal form by
  $$\varphi ::= p \mid \neg p \mid \vec{p} \subseteq \vec{q} \mid (\varphi \land \varphi) \mid (\varphi \lor \varphi) \mid \Diamond \varphi \mid \Box \varphi,$$
  where $p \in \Phi$ and $\vec{p}, \vec{q}$ are $k$-tuples of variables from $\Phi$ ($k \ge 1$). In **extended modal inclusion logic** $\mathrm{EMLInc}(\Phi)$, the entries of $\vec{p}, \vec{q}$ may be arbitrary classical modal logic ($\mathrm{ML}$) formulas.
- A **Kripke $\Phi$-model** is $\mathcal{M} = (W, R, \pi)$ with $W \neq \emptyset$, $R \subseteq W \times W$, and $\pi : \Phi \to \mathcal{P}(W)$. A **team** is any subset $T \subseteq W$. Write $R[w] := \{v \in W \mid (w, v) \in R\}$, $R[T] := \bigcup_{w \in T} R[w]$, and $T [R] S$ iff $\forall w \in T\,\exists v \in S\,((w, v) \in R)$ and $\forall v \in S\,\exists w \in T\,((w, v) \in R)$.
- For a classical $\mathrm{ML}$ formula $\theta$ and $w \in W$, write $w_{\mathcal{M}}(\theta) = 1$ iff $\mathcal{M}, w \models_{\mathrm{ML}} \theta$ (and $0$ otherwise); extend coordinatewise to tuples $\vec{\theta}$.
- **Lax team semantics** ($\mathcal{M}, T \models \varphi$):
  - $\mathcal{M}, T \models p \iff T \subseteq \pi(p)$; $\quad \mathcal{M}, T \models \neg p \iff T \cap \pi(p) = \emptyset$;
  - $\mathcal{M}, T \models \vec{\theta} \subseteq \vec{\eta} \iff \forall w \in T\,\exists w' \in T\,(w_{\mathcal{M}}(\vec{\theta}) = w'_{\mathcal{M}}(\vec{\eta}))$;
  - $\mathcal{M}, T \models \varphi_1 \land \varphi_2 \iff \mathcal{M}, T \models \varphi_1$ and $\mathcal{M}, T \models \varphi_2$;
  - $\mathcal{M}, T \models \varphi_1 \lor \varphi_2 \iff \exists T_1, T_2 \subseteq T\,(T = T_1 \cup T_2,\; \mathcal{M}, T_1 \models \varphi_1,\; \mathcal{M}, T_2 \models \varphi_2)$;
  - $\mathcal{M}, T \models \Diamond \varphi_1 \iff \exists S \subseteq W\,(T [R] S \text{ and } \mathcal{M}, S \models \varphi_1)$;
  - $\mathcal{M}, T \models \Box \varphi_1 \iff \mathcal{M}, R[T] \models \varphi_1$.
- **Entailment:** Given a finite set $\Sigma \cup \{\psi\}$ of formulas, $\Sigma \models \psi$ iff for every Kripke model $\mathcal{M}$ and every team $T \subseteq W$, $\mathcal{M}, T \models \Sigma$ implies $\mathcal{M}, T \models \psi$. (Since the empty team $\emptyset$ satisfies every $\mathrm{EMLInc}$ formula, restricting to nonempty teams gives the identical problem.)
- **Subformula occurrences:** Denote by $\mathrm{subOcc}(\chi)$ the set of all subformula occurrences in $\chi$ (distinguishing separate occurrences of identical syntax), and $\mathrm{subOcc}_{\subseteq}(\chi)$ the subset of inclusion-atom occurrences. Write $\mathrm{md}(\chi)$ for modal depth and $\mathrm{dep}(\alpha)$ for the number of enclosing $\Diamond$/$\Box$ operators around an occurrence $\alpha \in \mathrm{subOcc}(\chi)$. Define formula size $|\chi|$ as the total count of AST nodes (so $\sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\chi)} |\vec{p}_\alpha| \le |\chi|$).
- **Basic properties of lax $\mathrm{MLInc}$:**
  1. *Empty team property:* $\mathcal{M}, \emptyset \models \chi$ for all $\mathcal{M}, \chi$.
  2. *Arbitrary union closure:* If $\mathcal{M}, T_i \models \chi$ for all $i \in I$, then $\mathcal{M}, \bigcup_{i \in I} T_i \models \chi$. (Straightforward structural induction: for $\vec{p} \subseteq \vec{q}$, witnesses remain in $\bigcup_i T_i$; for $\lor$, take unions of the splits; for $\Diamond$, take $\bigcup_i S_i$ since $T_i [R] S_i \implies (\bigcup_i T_i) [R] (\bigcup_i S_i)$; for $\Box$, $R[\bigcup_i T_i] = \bigcup_i R[T_i]$.)
  3. Consequently, for every finite model $\mathcal{M}$, team $T \subseteq W$, and formula $\chi \in \mathrm{MLInc}$, there is a unique maximum subteam $\mathrm{MaxSub}_{\mathcal{M}}(T, \chi) := \bigcup \{S \subseteq T \mid \mathcal{M}, S \models \chi\} \subseteq T$ satisfying $\chi$, and $\mathcal{M}, T \models \chi \iff \mathrm{MaxSub}_{\mathcal{M}}(T, \chi) = T$.

---

## 2. Self-Contained Preliminaries: Finite Forest Countermodels & `MaxSub` Labeling

### Lemma 1 (Finite Forest Countermodel Reduction)

Let $\varphi, \psi \in \mathrm{MLInc}(\Phi)$ with $d := \max(\mathrm{md}(\varphi), \mathrm{md}(\psi))$. If $\varphi \not\models \psi$, then there exists a finite forest Kripke $\Phi$-model $\mathcal{T} = (W, R, \pi)$ of height at most $d$ with root team $T \subseteq W$ (all roots at depth $0$, every $w \in W$ reachable from a unique root by a unique path of length $\le d$) such that $\mathcal{T}, T \models \varphi$ and $\mathcal{T}, T \not\models \psi$.

*Proof.* First verify lax $k$-bisimulation invariance. Recall standard $k$-bisimulation $\sim_k$ between pointed Kripke $\Phi$-models $(\mathcal{M}, w)$ and $(\mathcal{M}', w')$: $w \sim_0 w'$ iff $\forall p \in \Phi\,(w \in \pi(p) \iff w' \in \pi'(p))$, and for $k \ge 1$, $w \sim_k w'$ iff $w \sim_0 w'$, $\forall v \in R[w]\,\exists v' \in R'[w']\,(v \sim_{k-1} v')$, and $\forall v' \in R'[w']\,\exists v \in R[w]\,(v \sim_{k-1} v')$. For teams $S, S'$, write $S \sim_k S'$ iff $\forall w \in S\,\exists w' \in S'\,(w \sim_k w')$ and $\forall w' \in S'\,\exists w \in S\,(w \sim_k w')$.

By structural induction on $\chi \in \mathrm{MLInc}(\Phi)$ with $\mathrm{md}(\chi) \le k$, $S \sim_k S'$ implies $(\mathcal{M}, S \models \chi \iff \mathcal{M}', S' \models \chi)$:
- *Literals $p, \neg p$ and $\vec{p} \subseteq \vec{q}$:* $S \sim_0 S'$ implies $\{w_{\mathcal{M}}(\vec{p}) \mid w \in S\} = \{w'_{\mathcal{M}'}(\vec{p}) \mid w' \in S'\}$ for every tuple $\vec{p}$.
- *$\chi_1 \land \chi_2$:* immediate from IH.
- *$\chi_1 \lor \chi_2$:* if $S = S_1 \cup S_2$ with $\mathcal{M}, S_j \models \chi_j$, put $S'_j := \{w' \in S' \mid \exists w \in S_j,\, w \sim_k w'\}$. Because lax disjunction permits overlap, $S' = S'_1 \cup S'_2$ and $S_j \sim_k S'_j$, so $\mathcal{M}', S'_j \models \chi_j$ by IH and $\mathcal{M}', S' \models \chi_1 \lor \chi_2$. The converse is symmetric.
- *$\Diamond \chi_1$:* if $S [R] U$ and $\mathcal{M}, U \models \chi_1$, put $U' := \{v' \in R'[S'] \mid \exists v \in U,\, v \sim_{k-1} v'\}$. For every $w' \in S'$, choose $w \in S$ with $w \sim_k w'$, $v \in R[w] \cap U$, and $v' \in R'[w']$ with $v \sim_{k-1} v'$; then $v' \in R'[w'] \cap U'$. For every $v' \in U'$, by definition $v' \in R'[S']$. Thus $S' [R'] U'$. Moreover, every $v \in U$ has some $w \in S$ with $(w, v) \in R$, some $w' \in S'$ with $w \sim_k w'$, and some $v' \in R'[w']$ with $v \sim_{k-1} v'$, so $v' \in U'$; hence $U \sim_{k-1} U'$. By IH, $\mathcal{M}', U' \models \chi_1$, so $\mathcal{M}', S' \models \Diamond \chi_1$. The converse is symmetric.
- *$\Box \chi_1$:* forth and back of $\sim_k$ imply $R[S] \sim_{k-1} R'[S']$, so IH applies at $k - 1$.

Now define the finite sets of $k$-bisimulation types inductively: $\mathbb{T}_0 := \mathcal{P}(\Phi)$, and for $k \ge 1$, $\mathbb{T}_k := \mathcal{P}(\Phi) \times \mathcal{P}(\mathbb{T}_{k-1})$. For any world $w$ in a Kripke $\Phi$-model $\mathcal{M}_0 = (W_0, R_0, \pi_0)$, set $\mathrm{tp}_0(w) := \{p \in \Phi \mid w \in \pi_0(p)\}$ and $\mathrm{tp}_k(w) := (\mathrm{tp}_0(w), \{\mathrm{tp}_{k-1}(v) \mid v \in R_0[w]\})$. Define the finite layered canonical model $\mathcal{C} = (W_{\mathcal{C}}, R_{\mathcal{C}}, \pi_{\mathcal{C}})$ by:
- $W_{\mathcal{C}} := \bigsqcup_{h=0}^d (\{h\} \times \mathbb{T}_{d-h})$,
- $((h, (\ell, Q)),\, (h+1, t')) \in R_{\mathcal{C}} \iff t' \in Q$ (for $0 \le h < d$),
- $(h, t) \in \pi_{\mathcal{C}}(p) \iff p \in \ell(t)$ (where $\ell(t) = t$ if $h = d$ and the first coordinate of $t$ if $h < d$).

A direct induction on $k = d - h$ shows $(\mathcal{M}_0, w) \sim_{d-h} (\mathcal{C}, (h, \mathrm{tp}_{d-h}(w)))$ for all $w \in W_0$ and $0 \le h \le d$.

Finally, let $(\mathcal{M}_0, T_0)$ satisfy $\mathcal{M}_0, T_0 \models \varphi$ and $\mathcal{M}_0, T_0 \not\models \psi$ (note $T_0 \neq \emptyset$ by the empty team property). Set $S_0 := \{(0, \mathrm{tp}_d(w)) \mid w \in T_0\} \subseteq \{0\} \times \mathbb{T}_d$. Form the forest unraveling $\mathcal{T} = (W, R, \pi)$ whose worlds are all paths $\sigma = (u_0, u_1, \dots, u_h)$ ($0 \le h \le d$) in $\mathcal{C}$ with $u_0 \in S_0$ and $(u_j, u_{j+1}) \in R_{\mathcal{C}}$, with edges $(\sigma, (\sigma, u_{h+1})) \in R$ whenever $(u_h, u_{h+1}) \in R_{\mathcal{C}}$, and valuation $\sigma \in \pi(p) \iff u_h \in \pi_{\mathcal{C}}(p)$. Let $T := \{(u_0) \mid u_0 \in S_0\}$. Since $\mathcal{C}$ is finite and $h \le d$, $\mathcal{T}$ is a finite forest of height at most $d$ with root set $T$. By induction on $d - h$, $\sigma = (u_0, \dots, u_h) \sim_{d-h} u_h$, hence $T \sim_d S_0 \sim_d T_0$. By lax $d$-bisimulation invariance, $\mathcal{T}, T \models \varphi$ and $\mathcal{T}, T \not\models \psi$. $\square$

### Lemma 2 (Polynomial-Time `MaxSub` Labeling Algorithm)

Given any finite Kripke model $\mathcal{M} = (W, R, \pi)$, team $T \subseteq W$, and formula $\psi \in \mathrm{MLInc}(\Phi)$, define the sequence of labeling maps $f_i^{\mathcal{M}, T} : \mathrm{subOcc}(\psi) \to \mathcal{P}(W)$ ($i \ge 0$):
- **$i = 0$:** $f_0(\gamma) := W$ for all $\gamma \in \mathrm{subOcc}(\psi)$.
- **Odd $i \ge 1$ (bottom-up):**
  - literal $\gamma$: $f_i(\gamma) := \mathrm{MaxSub}_{\mathcal{M}}(f_{i-1}(\gamma), \gamma)$ (for $p$: $f_{i-1}(p) \cap \pi(p)$; for $\neg p$: $f_{i-1}(\neg p) \setminus \pi(p)$; for $\vec{p} \subseteq \vec{q}$: greatest fixed point of $Y \mapsto \{w \in Y \mid \exists w' \in Y : w_{\mathcal{M}}(\vec{p}) = w'_{\mathcal{M}}(\vec{q})\}$ inside $f_{i-1}(\gamma)$);
  - $f_i(\theta \land \delta) := f_i(\theta) \cap f_i(\delta)$;
  - $f_i(\theta \lor \delta) := f_i(\theta) \cup f_i(\delta)$;
  - $f_i(\Diamond \theta) := \{w \in f_{i-1}(\Diamond \theta) \mid R[w] \cap f_i(\theta) \neq \emptyset\}$;
  - $f_i(\Box \theta) := \{w \in f_{i-1}(\Box \theta) \mid R[w] \subseteq f_i(\theta)\}$.
- **Even $i \ge 2$ (top-down):**
  - root $\psi$: $f_i(\psi) := f_{i-1}(\psi) \cap T$;
  - for $\gamma = \theta \land \delta$: $f_i(\theta) := f_i(\delta) := f_i(\gamma)$;
  - for $\gamma = \theta \lor \delta$: $f_i(\theta) := f_{i-1}(\theta) \cap f_i(\gamma)$ and $f_i(\delta) := f_{i-1}(\delta) \cap f_i(\gamma)$;
  - for $\gamma = \Diamond \theta$: $f_i(\theta) := f_{i-1}(\theta) \cap R[f_i(\gamma)]$;
  - for $\gamma = \Box \theta$: $f_i(\theta) := f_{i-1}(\theta) \cap R[f_i(\gamma)]$.

Then (cf. Hella et al., `arXiv:1609.06951v2`, `\label{maxlemma}` / *J. Logic Comput.* **29**(5):605–630, 2019):
1. *(Monotonicity)* $f_i(\gamma) \subseteq f_{i-1}(\gamma)$ for all $i \ge 1$ and $\gamma \in \mathrm{subOcc}(\psi)$.
2. *(Termination & runtime)* There exists $K \le |W| \cdot |\mathrm{subOcc}(\psi)| + 1$ such that $f_{2K} = f_{2K+1} = f_{2K+2}$, computable in $\mathrm{poly}(|W|, |\psi|)$ time.
3. *(Exactness)* $f_{2K}(\psi) = \mathrm{MaxSub}_{\mathcal{M}}(T, \psi)$.

*Proof.*
1. By induction on $i$ (bottom-up for odd $i$, top-down for even $i$): at $i = 1$, $f_1(\gamma) \subseteq W = f_0(\gamma)$ trivially. For odd $i \ge 3$, literal, $\Diamond$, $\Box$ directly intersect with $f_{i-1}(\gamma)$; for $\theta \land \delta$ (resp. $\theta \lor \delta$), by IH $f_i(\theta) \subseteq f_{i-1}(\theta)$ and $f_i(\delta) \subseteq f_{i-1}(\delta)$, while even stage $i-1$ guaranteed $f_{i-1}(\theta) = f_{i-1}(\delta) = f_{i-1}(\theta \land \delta)$ (resp. $f_{i-1}(\theta) \cup f_{i-1}(\delta) \subseteq f_{i-1}(\theta \lor \delta)$), giving $f_i(\gamma) \subseteq f_{i-1}(\gamma)$. For even $i \ge 2$, root, $\lor$, $\Diamond$, $\Box$ directly intersect with $f_{i-1}$; for $\theta \land \delta$, odd stage $i-1$ gave $f_{i-1}(\theta \land \delta) = f_{i-1}(\theta) \cap f_{i-1}(\delta) \subseteq f_{i-1}(\theta), f_{i-1}(\delta)$, and by top-down IH $f_i(\theta \land \delta) \subseteq f_{i-1}(\theta \land \delta)$, so $f_i(\theta) = f_i(\delta) = f_i(\theta \land \delta) \subseteq f_{i-1}(\theta), f_{i-1}(\delta)$.
2. The potential $\Phi(i) := \sum_{\gamma \in \mathrm{subOcc}(\psi)} |f_i(\gamma)| \in \{0, \dots, |W|\cdot |\mathrm{subOcc}(\psi)|\}$ is non-increasing. Whenever $f_{2t} = f_{2t+1} = f_{2t+2}$ fails, $\Phi(2t+2) \le \Phi(2t) - 1$; hence stabilization occurs within $K \le |W|\cdot |\mathrm{subOcc}(\psi)| + 1$ pairs. Each literal $\mathrm{MaxSub}_{\mathcal{M}}(A, \vec{p} \subseteq \vec{q})$ runs at most $|A|$ refinement rounds in $\mathrm{poly}(|W|, |\psi|)$ time, so the total runtime is $\mathrm{poly}(|W|, |\psi|)$.
3. Write $f := f_{2K} = f_{2K+1} = f_{2K+2}$. First, $f(\psi) \subseteq T$ (from even root rule) and by structural induction $\mathcal{M}, f(\gamma) \models \gamma$ for every $\gamma \in \mathrm{subOcc}(\psi)$: literals satisfy $\gamma$ by definition of $\mathrm{MaxSub}$; $\land$ satisfies $f(\theta \land \delta) = f(\theta) = f(\delta)$ (combining odd and even rules); $\lor$ satisfies $f(\theta \lor \delta) = f(\theta) \cup f(\delta)$; $\Diamond \theta$ satisfies $R[w] \cap f(\theta) \neq \emptyset$ for all $w \in f(\Diamond \theta)$ (odd rule) and $f(\theta) \subseteq R[f(\Diamond \theta)]$ (even rule), so $f(\Diamond \theta) [R] f(\theta)$; $\Box \theta$ satisfies $R[f(\Box \theta)] \subseteq f(\theta)$ (odd rule) and $f(\theta) \subseteq R[f(\Box \theta)]$ (even rule), so $f(\theta) = R[f(\Box \theta)]$. Thus $f(\psi) \subseteq \mathrm{MaxSub}_{\mathcal{M}}(T, \psi)$. Conversely, if $S \subseteq T$ satisfies $\mathcal{M}, S \models \psi$ with witnessing subteams $\{S_\gamma\}_{\gamma \in \mathrm{subOcc}(\psi)}$ ($S_\psi = S$; $S_\theta = S_\delta = S_{\theta \land \delta}$; $S_{\theta \lor \delta} = S_\theta \cup S_\delta$; $S_{\Diamond \theta} [R] S_\theta$; $S_\theta = R[S_{\Box \theta}]$; $\mathcal{M}, S_\gamma \models \gamma$ for literals), an immediate induction on $i \ge 0$ (bottom-up for odd $i$, top-down for even $i$) gives $S_\gamma \subseteq f_i(\gamma)$ for all $\gamma$; hence $S \subseteq f(\psi)$, so $\mathrm{MaxSub}_{\mathcal{M}}(T, \psi) \subseteq f(\psi)$. $\square$

---

## 3. Small Countermodel Theorem (Single-Exponential Pruning)

### Theorem 1 (Small Countermodel Property for `MLInc` Entailment)

Let $\varphi, \psi \in \mathrm{MLInc}(\Phi)$ with $d := \max(\mathrm{md}(\varphi), \mathrm{md}(\psi))$. If $\varphi \not\models \psi$, then there exists a finite forest Kripke $\Phi$-model $\mathcal{T}' = (W', R', \pi')$ of height at most $d$ and team $T' \subseteq W'$ such that $\mathcal{T}', T' \models \varphi$, $\mathcal{T}', T' \not\models \psi$, and
$$|W'| \;\le\; \Bigl(1 + \sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\varphi)} 2^{|\vec{p}_\alpha|}\Bigr) \cdot (d + 1)^2 \cdot \max\!\bigl(1,\, m_\Diamond(\varphi) + m_\Box(\psi)\bigr)^d.$$

*Proof.* By Lemma 1, fix a finite forest $\mathcal{T} = (W, R, \pi)$ of height at most $d$ with root set $T \subseteq W$ such that $\mathcal{T}, T \models \varphi$ and $\mathcal{T}, T \not\models \psi$. For every non-root world $w \in W \setminus T$, let $\mathrm{par}(w) \in W$ denote its unique parent in $\mathcal{T}$.

**Step 1 (Fix witness data on $\mathcal{T}$).**
1. Since $\mathcal{T}, T \models \varphi$, fix witnessing teams $U_\alpha \subseteq W$ for every $\alpha \in \mathrm{subOcc}(\varphi)$ such that:
   - $U_\varphi = T$;
   - for $\alpha = \beta \land \gamma$: $U_\beta = U_\gamma = U_\alpha$;
   - for $\alpha = \beta \lor \gamma$: $U_\alpha = U_\beta \cup U_\gamma$;
   - for $\alpha = \Diamond \beta$: $U_\alpha [R] U_\beta$, and for each $u \in U_\alpha$ pick one witness child $\mathrm{wit}_\alpha(u) \in U_\beta \cap R[u]$;
   - for $\alpha = \Box \beta$: $U_\beta = R[U_\alpha]$;
   - for literal $\alpha$: $\mathcal{T}, U_\alpha \models \alpha$; in particular, for each $\alpha = (\vec{p}_\alpha \subseteq \vec{q}_\alpha) \in \mathrm{subOcc}_{\subseteq}(\varphi)$ and each tuple $a \in \{w_{\mathcal{T}}(\vec{p}_\alpha) \mid w \in U_\alpha\}$, pick **one** witness world $\mathrm{inc}_{\alpha, a} \in U_\alpha$ satisfying $(\mathrm{inc}_{\alpha, a})_{\mathcal{T}}(\vec{q}_\alpha) = a$.
2. Run the labeling algorithm of Lemma 2 on $(\mathcal{T}, T, \psi)$, writing $f_i := f_i^{\mathcal{T}, T}$. Since $\mathcal{T}, T \not\models \psi$, by Lemma 2(3) we have $f_{2K}(\psi) = \mathrm{MaxSub}_{\mathcal{T}}(T, \psi) \subsetneq T$. Pick a failing root
   $$r_0 \in T \setminus f_{2K}(\psi).$$
3. For each occurrence $\gamma = \Box \theta \in \mathrm{subOcc}(\psi)$ and each $u \in W$: by monotonicity (Lemma 2(1)), there is **at most one** odd stage $i \ge 1$ such that $u \in f_{i-1}(\gamma) \setminus f_i(\gamma)$. Whenever such an odd stage $i$ exists and $u \in f_{i-1}(\gamma) \setminus f_i(\gamma)$, since $f_i(\gamma) = \{w \in f_{i-1}(\gamma) \mid R[w] \subseteq f_i(\theta)\}$, there exists at least one world in $R[u] \setminus f_i(\theta)$; pick **one** such witness child $\mathrm{box}_\gamma(u) \in R[u] \setminus f_i(\theta)$.

**Step 2 (Closed subset $W' \subseteq W$).**
Define $W' \subseteq W$ to be the **least** subset of $W$ containing $r_0$ and closed under the following four rules:
- **(R1 — Ancestors):** If $w \in W' \setminus T$, then $\mathrm{par}(w) \in W'$.
- **(R2 — $\Diamond$-witnesses for $\varphi$):** If $w \in W' \cap U_\alpha$ for some $\alpha = \Diamond \beta \in \mathrm{subOcc}(\varphi)$, then $\mathrm{wit}_\alpha(w) \in W'$.
- **(R3 — $\Box$-failure witnesses for $\psi$):** If $w \in W'$ and $\mathrm{box}_\gamma(w)$ is defined for some $\gamma = \Box \theta \in \mathrm{subOcc}(\psi)$, then $\mathrm{box}_\gamma(w) \in W'$.
- **(R4 — Inclusion witnesses for $\varphi$):** If $w \in W' \cap U_\alpha$ for some $\alpha = (\vec{p}_\alpha \subseteq \vec{q}_\alpha) \in \mathrm{subOcc}_{\subseteq}(\varphi)$, then $\mathrm{inc}_{\alpha, w_{\mathcal{T}}(\vec{p}_\alpha)} \in W'$.

Let $\mathcal{T}' := (W', R', \pi')$ be the induced submodel, where $R' := R \cap (W' \times W')$ and $\pi'(p) := \pi(p) \cap W'$. Put $T' := T \cap W'$ and $U'_\alpha := U_\alpha \cap W'$ for every $\alpha \in \mathrm{subOcc}(\varphi)$. Because $W'$ is ancestor-closed (R1) and $\mathcal{T}$ is a forest of height $\le d$ with root set $T$, $\mathcal{T}'$ is a finite forest of height $\le d$ with root set $T'$ (and $r_0 \in T'$).

**Step 3 (Verification that $\mathcal{T}', T' \models \varphi$).**
We verify by structural induction on $\alpha \in \mathrm{subOcc}(\varphi)$ that $\mathcal{T}', U'_\alpha \models \alpha$ (taking $\alpha = \varphi$ gives $U'_\varphi = T \cap W' = T'$, hence $\mathcal{T}', T' \models \varphi$):
- *Literals $p, \neg p$:* immediate from $U'_\alpha \subseteq U_\alpha$ and $\pi'(p) = \pi(p) \cap W'$.
- *Inclusion atom $\alpha = (\vec{p}_\alpha \subseteq \vec{q}_\alpha)$:* for any $w \in U'_\alpha = U_\alpha \cap W'$, put $a := w_{\mathcal{T}}(\vec{p}_\alpha)$. By (R4), $w' := \mathrm{inc}_{\alpha, a} \in W'$, and by choice $w' \in U_\alpha$, so $w' \in U'_\alpha$. Since $\pi'$ agrees with $\pi$ on $W'$, $w'_{\mathcal{T}'}(\vec{q}_\alpha) = w'_{\mathcal{T}}(\vec{q}_\alpha) = a = w_{\mathcal{T}'}(\vec{p}_\alpha)$.
- *$\alpha = \beta \land \gamma$:* $U'_\beta = U_\beta \cap W' = U_\alpha \cap W' = U'_\alpha = U'_\gamma$.
- *$\alpha = \beta \lor \gamma$:* $U'_\beta \cup U'_\gamma = (U_\beta \cup U_\gamma) \cap W' = U_\alpha \cap W' = U'_\alpha$.
- *$\alpha = \Diamond \beta$:* we verify $U'_\alpha [R'] U'_\beta$.
  - *Forward:* if $u \in U'_\alpha = U_\alpha \cap W'$, then by (R2), $v := \mathrm{wit}_\alpha(u) \in W'$. Since $v \in U_\beta \cap R[u]$, we have $v \in U'_\beta$ and $(u, v) \in R'$.
  - *Backward:* if $v \in U'_\beta = U_\beta \cap W'$, since $U_\alpha [R] U_\beta$, $v$ has some $R$-predecessor in $U_\alpha$; since $\mathcal{T}$ is a forest, that predecessor is the unique parent $u := \mathrm{par}(v) \in U_\alpha$ (in particular $v \notin T$). By (R1), $u \in W'$, so $u \in U'_\alpha$ and $(u, v) \in R'$.
- *$\alpha = \Box \beta$:* we verify $U'_\beta = R'[U'_\alpha]$.
  - *($\supseteq$):* if $u \in U'_\alpha$ and $(u, v) \in R'$, then $v \in R[U_\alpha] = U_\beta$ and $v \in W'$, so $v \in U'_\beta$.
  - *($\subseteq$):* if $v \in U'_\beta = U_\beta \cap W'$, since $U_\beta = R[U_\alpha]$ and $\mathcal{T}$ is a forest, the unique parent $u := \mathrm{par}(v)$ lies in $U_\alpha$. By (R1), $u \in W'$, so $u \in U'_\alpha$ and $(u, v) \in R'$, i.e., $v \in R'[U'_\alpha]$.

**Step 4 (Verification that $\mathcal{T}', T' \not\models \psi$).**
Write $f'_i := f_i^{\mathcal{T}', T'}$ for the labeling sequence of Lemma 2 on $(\mathcal{T}', T', \psi)$. We prove by induction on $i \ge 0$ (bottom-up for odd $i$, top-down for even $i$) that
$$f'_i(\gamma) \subseteq f_i(\gamma) \quad \text{for all } \gamma \in \mathrm{subOcc}(\psi).$$
- *Base $i = 0$:* $f'_0(\gamma) = W' \subseteq W = f_0(\gamma)$.
- *Odd $i \ge 1$:*
  - *Literal $\gamma$:* by IH $f'_{i-1}(\gamma) \subseteq f_{i-1}(\gamma)$. Since $\mathcal{T}', f'_i(\gamma) \models \gamma$ and $\pi'$ agrees with $\pi$ on $W'$, we also have $\mathcal{T}, f'_i(\gamma) \models \gamma$ and $f'_i(\gamma) \subseteq f_{i-1}(\gamma)$. By maximality of $f_i(\gamma) = \mathrm{MaxSub}_{\mathcal{T}}(f_{i-1}(\gamma), \gamma)$, $f'_i(\gamma) \subseteq f_i(\gamma)$.
  - *$\gamma = \theta \land \delta$ or $\theta \lor \delta$:* immediate from IH on $\theta, \delta$.
  - *$\gamma = \Diamond \theta$:* if $w \in f'_i(\gamma)$, then $w \in f'_{i-1}(\gamma) \subseteq f_{i-1}(\gamma)$ and $\emptyset \neq R'[w] \cap f'_i(\theta) \subseteq R[w] \cap f_i(\theta)$, so $w \in f_i(\gamma)$.
  - *$\gamma = \Box \theta$:* let $w \in W' \setminus f_i(\gamma)$. If $w \notin f_{i-1}(\gamma)$, then $w \notin f'_{i-1}(\gamma)$ by IH, so $w \notin f'_i(\gamma)$. Otherwise $w \in f_{i-1}(\gamma) \setminus f_i(\gamma)$, so $i$ is the unique odd stage at which $w$ leaves $f(\gamma)$, and by (R3), $v := \mathrm{box}_\gamma(w) \in W' \cap (R[w] \setminus f_i(\theta))$. Then $v \in R'[w]$ and $v \notin f'_i(\theta)$ by IH, so $R'[w] \not\subseteq f'_i(\theta)$ and hence $w \notin f'_i(\gamma)$.
- *Even $i \ge 2$:*
  - *Root $\psi$:* $f'_i(\psi) = f'_{i-1}(\psi) \cap T' \subseteq f_{i-1}(\psi) \cap T = f_i(\psi)$ (since $T' \subseteq T$).
  - *$\land, \lor, \Diamond, \Box$:* immediate from IH and $R'[\cdot] \subseteq R[\cdot]$.

Pick $M \ge 2K$ large enough that both $f_i$ and $f'_i$ have stabilized by stage $M$. Then
$$\mathrm{MaxSub}_{\mathcal{T}'}(T', \psi) = f'_M(\psi) \subseteq f_M(\psi) = f_{2K}(\psi).$$
Since $r_0 \in T' \setminus f_{2K}(\psi)$, we have $r_0 \in T' \setminus \mathrm{MaxSub}_{\mathcal{T}'}(T', \psi)$, so $\mathcal{T}', T' \not\models \psi$.

**Step 5 (Size bound on $|W'|$).**
Let $S_{\mathrm{seed}} := \{r_0\} \cup \{\mathrm{inc}_{\alpha, a} \mid \exists w \in W' \cap U_\alpha \text{ with } w_{\mathcal{T}}(\vec{p}_\alpha) = a\}$. Because $\mathrm{inc}_{\alpha, a}$ depends only on $(\alpha, a)$ with $a \in \{0, 1\}^{|\vec{p}_\alpha|}$,
$$|S_{\mathrm{seed}}| \;\le\; 1 + \sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\varphi)} 2^{|\vec{p}_\alpha|}.$$
For any subset $X \subseteq W$, write $\mathrm{Anc}(X)$ for the closure of $X$ under (R1) (all ancestors up to the roots), and $\mathrm{Cl}_{2,3}(X)$ for the least superset of $X$ closed under (R2) and (R3). Consider
$$W^* := \bigcup_{s \in S_{\mathrm{seed}}} \mathrm{Cl}_{2,3}(\mathrm{Anc}(\{s\})).$$
- Clearly $W^* \subseteq W'$ (every $s \in S_{\mathrm{seed}}$ lies in $W'$, and $W'$ is closed under (R1)–(R3)).
- Conversely, $r_0 \in S_{\mathrm{seed}} \subseteq W^*$, and $W^*$ is closed under all four rules: (R2) and (R3) hold by definition of $\mathrm{Cl}_{2,3}$; (R1) holds because every node added by (R2) or (R3) is a child of a node already in $\mathrm{Cl}_{2,3}(\mathrm{Anc}(\{s\}))$, while $\mathrm{Anc}(\{s\})$ is already ancestor-closed; and (R4) holds because if $w \in W^* \cap U_\alpha$, then $w \in W' \cap U_\alpha$, so $\mathrm{inc}_{\alpha, w_{\mathcal{T}}(\vec{p}_\alpha)} \in S_{\mathrm{seed}} \subseteq W^*$.
- By minimality of $W'$, we have $W' = W^*$.

Finally, fix any $s \in S_{\mathrm{seed}}$. Since $\mathcal{T}$ has height at most $d$, $|\mathrm{Anc}(\{s\})| \le d + 1$. Set $B := m_\Diamond(\varphi) + m_\Box(\psi)$. Rules (R2) and (R3) move strictly downward (`parent -> child`) and add at most $B$ children to each world $w \in W$. Since every tree path in $\mathcal{T}$ has length at most $d$, each $u \in \mathrm{Anc}(\{s\})$ generates a $\mathrm{Cl}_{2,3}$-descendant set of cardinality at most $\sum_{\ell=0}^d B^\ell \le (d + 1)\max(1, B)^d$. Therefore,
$$|\mathrm{Cl}_{2,3}(\mathrm{Anc}(\{s\}))| \;\le\; (d + 1)^2 \cdot \max(1, B)^d,$$
and summing over $s \in S_{\mathrm{seed}}$ yields
$$|W'| \;\le\; \Bigl(1 + \sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\varphi)} 2^{|\vec{p}_\alpha|}\Bigr) \cdot (d + 1)^2 \cdot \max\!\bigl(1,\, m_\Diamond(\varphi) + m_\Box(\psi)\bigr)^d. \quad \square$$

---

## 4. Proof of the Main Theorem (`MLInc` and `EMLInc`)

### Part A: $\mathrm{MLInc}$ Entailment is $\mathsf{coNEXPTIME}$-Complete

1. **Membership in $\mathsf{coNEXPTIME}$:** Given a finite instance $\Sigma \cup \{\psi\} \subseteq \mathrm{MLInc}(\Phi)$ of total size $n$, let $\varphi := \bigwedge \Sigma$ if $\Sigma \neq \emptyset$, and otherwise let $\varphi := p_0 \lor \neg p_0$ (a tautology over any variable $p_0 \in \Phi \cup \{p_0\}$ with $m_\Diamond(\varphi) = 0$ and $\mathrm{subOcc}_{\subseteq}(\varphi) = \emptyset$). Then $\Sigma \models \psi \iff \varphi \models \psi$. Let $d := \max(\mathrm{md}(\varphi), \mathrm{md}(\psi)) \le n$, and let $N_{\max} := (1 + 2^{|\varphi|}) \cdot (d + 1)^2 \cdot \max(1, n)^d = 2^{O(n \log n)}$ (using $\sum_{\alpha \in \mathrm{subOcc}_{\subseteq}(\varphi)} 2^{|\vec{p}_\alpha|} \le 2^{\sum_\alpha |\vec{p}_\alpha|} \le 2^{|\varphi|}$ since $|\vec{p}_\alpha| \ge 1$ for every inclusion atom, as $2^a + 2^b \le 2^{a+b}$ for all integers $a, b \ge 1$).

   To decide non-entailment $\varphi \not\models \psi$ in $\mathsf{NEXPTIME}$:
   - Nondeterministically guess an integer $1 \le m \le N_{\max}$, a finite Kripke $\Phi$-model $\mathcal{M} = (\{1, \dots, m\}, R, \pi)$, and a team $T \subseteq \{1, \dots, m\}$ (size $O(m^2 + m|\Phi|) = 2^{O(n \log n)}$ bits).
   - Deterministically run Lemma 2's labeling algorithm on $(\mathcal{M}, T, \varphi)$ and $(\mathcal{M}, T, \psi)$ to compute $\mathrm{MaxSub}_{\mathcal{M}}(T, \varphi)$ and $\mathrm{MaxSub}_{\mathcal{M}}(T, \psi)$ in time $\mathrm{poly}(m, n) = 2^{O(n \log n)}$.
   - Accept iff $\mathrm{MaxSub}_{\mathcal{M}}(T, \varphi) = T$ and $\mathrm{MaxSub}_{\mathcal{M}}(T, \psi) \neq T$.

   *Correctness:* If the algorithm accepts, then $\mathcal{M}, T \models \varphi$ and $\mathcal{M}, T \not\models \psi$ by Lemma 2(3), so $\varphi \not\models \psi$. Conversely, if $\varphi \not\models \psi$, Theorem 1 guarantees a countermodel of size at most $N_{\max}$ that causes the algorithm to accept. Thus non-entailment is in $\mathsf{NEXPTIME}$, so $\mathrm{MLInc}$ entailment is in $\mathsf{coNEXPTIME}$.

2. **$\mathsf{coNEXPTIME}$-hardness:** For any $\psi \in \mathrm{MLInc}$, $\psi \in \mathrm{VAL}(\mathrm{MLInc}) \iff \emptyset \models \psi$ (or $\{p_0 \lor \neg p_0\} \models \psi$ if $\Sigma \neq \emptyset$ is required). Since $\mathrm{VAL}(\mathrm{MLInc})$ is $\mathsf{coNEXPTIME}$-hard under $\leq_{\mathrm{m}}^{\mathrm{log}}$ (Hella, Kuusisto, Meier, & Virtema, `arXiv:1609.06951v2`, `\label{lem:val-minc-lax-lower-bound}` / *JLC* **29**(5):605–630, 2019), $\mathrm{MLInc}$ entailment is $\mathsf{coNEXPTIME}$-hard.

### Part B: $\mathrm{EMLInc}$ Entailment is $\mathsf{coNEXPTIME}$-Complete

Since $\mathrm{MLInc} \subseteq \mathrm{EMLInc}$, $\mathsf{coNEXPTIME}$-hardness is immediate. For membership, we give a polynomial-time many-one reduction $\mathrm{EMLInc} \text{-}\mathrm{ENT} \leq_{\mathrm{m}}^{\mathrm{p}} \mathrm{MLInc} \text{-}\mathrm{ENT}$:

Given a finite instance $\Sigma \cup \{\psi\} \subseteq \mathrm{EMLInc}(\Phi)$, let $k := \max_{\chi \in \Sigma \cup \{\psi\}} \mathrm{md}(\chi)$, and list all distinct classical $\mathrm{ML}$ formulas occurring inside inclusion atoms of $\Sigma \cup \{\psi\}$ as $\theta_1, \dots, \theta_r$. If $r = 0$, the instance is already in $\mathrm{MLInc}$ (so output it unchanged, or add $p_0 \lor \neg p_0$ to $\Sigma$). Otherwise introduce fresh proposition symbols $q_1, \dots, q_r \notin \Phi$. For each $j \in \{1, \dots, r\}$, let $\theta_j^\bot$ denote the NNF formula obtained from $\neg \theta_j$ by pushing negations to literals, and put
$$\varphi_{\mathrm{subst}} := \bigwedge_{i=0}^{k} \Box^i \bigwedge_{j=1}^{r} \bigl((\neg q_j \lor \theta_j) \land (q_j \lor \theta_j^\bot)\bigr) \;\in\; \mathrm{ML} \subseteq \mathrm{MLInc}.$$
*(Using $\Box^0 \alpha := \alpha$; size is $O(k \cdot r \cdot |\Sigma \cup \{\psi\}|)$, polynomial in the input.)* Let $\Sigma^+$ and $\psi^+$ be obtained from $\Sigma$ and $\psi$ by replacing each $\theta_j$ inside inclusion atoms with $q_j$, so $\Sigma^+ \cup \{\varphi_{\mathrm{subst}}, \psi^+\} \subseteq \mathrm{MLInc}(\Phi \cup \{q_1, \dots, q_r\})$.

**Claim:** $\Sigma \models \psi$ (in $\mathrm{EMLInc}$) $\iff$ $\Sigma^+ \cup \{\varphi_{\mathrm{subst}}\} \models \psi^+$ (in $\mathrm{MLInc}$).

*Proof.* First observe that by flatness of classical $\mathrm{ML}$, $\mathcal{M}, T \models \varphi_{\mathrm{subst}}$ iff every world $w$ reachable from $T$ in at most $k$ $R$-steps satisfies $w_{\mathcal{M}}(q_j) = w_{\mathcal{M}}(\theta_j)$ for all $1 \le j \le r$. Whenever this holds, a straightforward structural induction on any $\chi \in \mathrm{EMLInc}$ with $\mathrm{md}(\chi) + i \le k$ shows that for every team $S \subseteq R^{\le i}[T]$, $\mathcal{M}, S \models \chi \iff \mathcal{M}, S \models \chi^+$ (where $R^{\le i}[T] := \bigcup_{t=0}^i R^t[T]$, and in the $\Diamond$ and $\Box$ steps any successor team lies in $R^{\le i+1}[T]$).
- *(⇒)* Suppose $\mathcal{M}, T \models \Sigma^+ \cup \{\varphi_{\mathrm{subst}}\}$. Then the equivalence holds for all $\chi \in \Sigma \cup \{\psi\}$ on $T$, so $\mathcal{M}, T \models \Sigma$, hence $\mathcal{M}, T \models \psi$, hence $\mathcal{M}, T \models \psi^+$.
- *(⇐)* Suppose $\mathcal{M}, T \models \Sigma$ over $\Phi$. Expand $\mathcal{M}$ to $\mathcal{M}^*$ over $\Phi \cup \{q_1, \dots, q_r\}$ by setting $\pi^*(q_j) := \{w \in W \mid \mathcal{M}, w \models_{\mathrm{ML}} \theta_j\}$. Since $q_j$ are fresh, $\mathcal{M}^*, T \models \varphi_{\mathrm{subst}}$ and $\mathcal{M}^*, T \models \Sigma$. By the equivalence above, $\mathcal{M}^*, T \models \Sigma^+$. By assumption $\mathcal{M}^*, T \models \psi^+$, so again by the equivalence $\mathcal{M}^*, T \models \psi$, hence $\mathcal{M}, T \models \psi$. $\square$

*(Remark: What about $\mathrm{EMLInc}$ with classical $\mathrm{ML}$ atoms having `md > 0` inside inclusion atoms? Every $\theta_j$ is allowed to have arbitrary modal depth $d_j$; then we simply set $k := \max_{\chi \in \Sigma \cup \{\psi\}} \mathrm{md}(\chi)$ — the outer modal depth of $\chi$ — because the equivalence checks $w_{\mathcal{M}}(q_j) = w_{\mathcal{M}}(\theta_j)$ at every world $w$ where the inclusion atom is evaluated, which is always at distance $\le k$ from $T$! That holds for arbitrary $\theta_j \in \mathrm{ML}$.)*

This completes the proof of the Main Theorem. ∎

---

## 5. Scope Boundaries (What Is NOT Claimed)

- **Strict semantics ($\mathrm{MLInc}_s$ entailment):** Excluded here; strict semantics lacks union closure and lax bisimulation invariance (indeed `hella-1609.06951-val-minc` shows strict validity jumps to $\mathsf{co\text{-}2NEXPTIME}$-complete).
- **Modal independence logic ($\mathrm{MLInd}$ validity / entailment):** Left open in this document (separate problem in Hannula 2019 Table 1, lower bound $\mathsf{coNEXPTIME}^{\mathsf{NP}}$).
- **Single-exponential-without-log factor ($2^{O(n)}$):** Our bound is $2^{O(n \log n)}$, which lies comfortably inside $\mathsf{NEXPTIME} = \bigcup_c \mathsf{NTIME}(2^{n^c})$.
- **Restricted frame classes (e.g. `S4`, trees):** Only general Kripke frames $\mathsf{K}$ (matching Hannula 2019) are claimed.
- **Verification status:** Written mathematical proof (not formally checked in Lean/Coq); [verify.py](verify.py) mechanically checks Lemma 2 (`MaxSub` vs. brute force), Lemma 1 (canonical model & tree unraveling), Theorem 1 (exact pruning closure, rule-by-rule ablation, $f'_i \subseteq f_i$, exact $W' = W^*$ identity, and size bound), and Part B ($\varphi_{\mathrm{subst}}$ reduction) in pure-stdlib zero-float arithmetic.
