# Counterexample to Branching Minor-Cost Probabilistic Bisimilarity Transitivity

**Source:** A. Turrini and H. Hermanns, *Cost Preserving Bisimulations for Probabilistic Automata*, *Logical Methods in Computer Science* **10**(4:11):1–58 (2014), `doi:10.2168/LMCS-10(4:11)2014`, `arXiv:1410.8314v1`.

## 1. Exact Statement Disproved

In **Section 8 (Discussion)**, VoR p. 34 (`1410.8314v1.tex:2112–2113`):

> "Another avenue that is worth exploring is to consider branching instead of weak bisimulation [28], not only because our notion of border states fits particularly well to that setting [12]. We conjecture that requiring the underlying weak bisimulations to be branching is enough to achieve the corresponding transitivity and compositional properties, as well as polynomial decision algorithms."

We show that **transitivity fails** for minor cost probabilistic bisimilarity (`Definition 6.6`, VoR p. 22) even when:
1. the underlying bisimulations $\mathcal{W}_{21}, \mathcal{W}_{32}$ are **branching** probabilistic bisimulations (every $\tau$-transition stays strictly within its own equivalence class with probability $1$, and every visible step matches directly after $\tau^*$-steps staying inside the source class, with no trailing $\tau$-steps leaving the target class);
2. the defending weak combined transitions $\Longrightarrow_C$ in Definition 6.6 are also restricted to be **branching** (all intermediate states before the visible action stay in the source class, and no $\tau$-step ever leaves any class);
3. all three CPAs are **finite, acyclic (divergence-free), fully reachable from their start states, share the same action alphabet $\Sigma = H \cup E$, have strictly positive integer costs ($\ge 1$), and use only Dirac distributions** (so they are simultaneously valid CPAs and labelled transition systems; moreover, relabeling the internal transitions with two hidden actions $H = \{\tau_1, \tau_2\}$ yields functional transition relations, hence valid MDPs under Definition 3.2 as well).

The same counterexample simultaneously refutes **Proposition 6.9 / Result A.11** (VoR pp. 23, 47–48) for Definition 6.6 as published, exposing the exact invalid step in Result A.11 (Section 6 below).

## 2. Relevant Definitions (VoR Verbatim Summary)

Let $\Sigma = H \cup E$ with internal actions $H = \{\tau\}$ and external actions $E = \{a, b\}$. Every transition $tr = (u, \alpha, \delta_v)$ carries a cost $c(tr) \in \mathbb{R}^{\ge 0}$ and leads to a Dirac distribution $\delta_v$.

- **PA reachability convention** (VoR p. 5 / `1410.8314v1.tex:465–466`): finite $S, D$, every state reachable from the start state $\bar{s}$.
- **Cost of a weak combined transition** (`Definition 4.5`, VoR p. 14): for a scheduler $\sigma$ inducing $s \stackrel{\alpha}{\Longrightarrow}_C \mu$, $c^\sigma(s \stackrel{\alpha}{\Longrightarrow}_C \mu) = \sum_{\varphi \in \mathrm{frags}^*(A)} c^\sigma(\varphi)\,\mu_{\sigma,s}(\varphi)$, where on a Dirac acyclic automaton each finite execution fragment $\varphi$ with $\mathrm{trace}(\varphi) = \mathrm{trace}(\alpha)$ has cost equal to the sum of costs of its transitions. (For $\alpha = \tau$, $\mathrm{trace}(\tau) = \varepsilon$, so the $0$-step fragment $s$ has cost $0$ and induces $s \stackrel{\tau}{\Longrightarrow}_C \delta_s$.)
- **Border states** (`Definition 6.5`, VoR p. 22): for an equivalence relation $W$ on $S$,
  $$\mathcal{B}(W) = \{ s \in S \mid \exists (s \xrightarrow{\alpha} \mu) \in D \text{ such that } \mu([s]_W) < 1 \text{ or } \alpha \in E \}.$$
- **Minor cost weak probabilistic bisimulation** (`Definition 6.6`, VoR p. 22): $(A_1, c_1) \lessapprox_p (A_2, c_2)$ if there exist an equivalence relation $W$ on $S_1 \uplus S_2$ and a relation $C \subseteq W \cap (S_2 \times S_1)$ such that:
  - $\bar{s}_2 \mathrel{C} \bar{s}_1$, and for every $s_2 \in S_2$ there exists $s_1 \in S_1$ with $s_2 \mathrel{C} s_1$;
  - $W$ is a weak probabilistic bisimulation between $A_1$ and $A_2$ (here we require the **stronger** condition that $W$ is a **branching** probabilistic bisimulation [SL95, vGW96]);
  - for every $(s_2 \xrightarrow{\alpha} \mu_2) \in D_2$ and every $s_1 \in S_1$ with $s_2 \mathrel{C} s_1$:
    1. if there exists $\rho_2 \in \mathrm{Disc}(\mathcal{B}(W) \cap S_2)$ with $\mu_2 \stackrel{\tau}{\Longrightarrow}_C \rho_2$, then there exists $\rho_1 \in \mathrm{Disc}(\mathcal{B}(W) \cap S_1)$ such that (a) $s_1 \stackrel{\alpha}{\Longrightarrow}_C \rho_1$, (b) $\rho_2 \mathrel{\mathcal{L}(C)} \rho_1$, (c) $c_1(s_1 \stackrel{\alpha}{\Longrightarrow}_C \rho_1) \le c_2(s_2 \xrightarrow{\alpha} \mu_2 \stackrel{\tau}{\Longrightarrow}_C \rho_2)$, and (d) $\min\{ c_2(\mu_2 \stackrel{\tau}{\Longrightarrow}_C \rho) \mid \rho \in \mathrm{Disc}(\mathcal{B}(W) \cap S_2) \} = c_2(\mu_2 \stackrel{\tau}{\Longrightarrow}_C \rho_2)$; or
    2. if no such $\rho_2$ exists, then there exists $\mu_1 \in \mathrm{Disc}(S_1)$ with $s_1 \stackrel{\alpha}{\Longrightarrow}_C \mu_1$, $\mu_2 \mathrel{\mathcal{L}(C)} \mu_1$, and $c_1(s_1 \stackrel{\alpha}{\Longrightarrow}_C \mu_1) \le c_2(s_2 \xrightarrow{\alpha} \mu_2)$.

  (Note: for Dirac distributions $\delta_{u_2}$ and $\delta_{u_1}$, $\delta_{u_2} \mathrel{\mathcal{L}(C)} \delta_{u_1}$ holds iff $(u_2, u_1) \in C$.)

- **Branching probabilistic bisimulation** [vGW96, Seg95]: an equivalence relation $W$ on $S_1 \uplus S_2$ such that whenever $s \mathrel{W} t$ and $s \xrightarrow{\alpha} \mu$:
  - if $\alpha \in E$: $t$ executes a finite (combined) sequence of $\tau$-transitions staying strictly inside $[t]_W$ (i.e., every intermediate transition $u \xrightarrow{\tau} \theta$ has $u \in [t]_W$ and $\theta([t]_W) = 1$), followed by an $\alpha$-transition leading to $\mu'$ with $\mu \mathrel{\mathcal{L}(W)} \mu'$;
  - if $\alpha = \tau$: either $\mu \mathrel{\mathcal{L}(W)} \delta_t$ (stuttering inside $[t]_W$), or $t$ executes a finite (combined) sequence of $\tau$-transitions staying strictly inside $[t]_W$, followed by a $\tau$-transition leading to $\mu'$ with $\mu \mathrel{\mathcal{L}(W)} \mu'$.

  (Note: in our three CPAs every $\tau$-transition maps a state in $C_S$ to another state in $C_S$, so every weak combined transition is automatically a branching transition.)

## 3. The Three CPAs

All three CPAs have action alphabet $H = \{\tau\}$, $E = \{a, b\}$, and Dirac target distributions only (written $u \xrightarrow{\alpha, k} v$ for $(u, \alpha, \delta_v)$ with cost $k$).

### $(A_1, c_1)$ — 6 states, start $\bar{s}_1 = r_1$
$$
r_1 \xrightarrow{\tau, 1} s_1, \quad
r_1 \xrightarrow{\tau, 10} m_1, \quad
m_1 \xrightarrow{\tau, 1} s_1, \quad
m_1 \xrightarrow{\tau, 2} p_1, \quad
s_1 \xrightarrow{a, 10} x_1, \quad
p_1 \xrightarrow{a, 1} x_1, \quad
x_1 \xrightarrow{b, 1} y_1.
$$

### $(A_2, c_2)$ — 6 states, start $\bar{s}_2 = s_2$
$$
s_2 \xrightarrow{\tau, 1} t_2, \quad
t_2 \xrightarrow{\tau, 1} q_2, \quad
t_2 \xrightarrow{\tau, 2} b_2, \quad
q_2 \xrightarrow{a, 10} x_2, \quad
b_2 \xrightarrow{a, 1} x_2, \quad
x_2 \xrightarrow{b, 1} y_2.
$$

### $(A_3, c_3)$ — 3 states, start $\bar{s}_3 = s_3$
$$
s_3 \xrightarrow{a, 4} x_3, \quad
x_3 \xrightarrow{b, 1} y_3.
$$

All three are finite DAGs (no cycles, no divergence), every state is reachable from its start state, and every transition cost is a positive integer.

## 4. Verification of $(A_1, c_1) \lessapprox_p (A_2, c_2)$ and $(A_2, c_2) \lessapprox_p (A_3, c_3)$

### 4.1 Proof that $(A_1, c_1) \lessapprox_p (A_2, c_2)$ (with branching $W_{21}$)

Partition $S_1 \uplus S_2$ into three equivalence classes defining $W_{21}$:
$$
K_S = \{r_1, s_1, m_1, p_1, s_2, t_2, q_2, b_2\}, \qquad
K_X = \{x_1, x_2\}, \qquad
K_Y = \{y_1, y_2\}.
$$
Set
$$
C_{21} = \{(s_2, r_1),\ (t_2, m_1),\ (q_2, s_1),\ (b_2, p_1),\ (x_2, x_1),\ (y_2, y_1)\} \subseteq W_{21} \cap (S_2 \times S_1).
$$

- **Start states and left-totality:** $s_2 \mathrel{C_{21}} r_1$, and all six states of $S_2$ appear as first coordinates in $C_{21}$.
- **$W_{21}$ is a branching probabilistic bisimulation:**
  - Every $\tau$-transition in $A_1 \uplus A_2$ goes from a state in $K_S$ to a state in $K_S$. Hence for any $u \mathrel{W_{21}} v$ and any $\tau$-transition $u \xrightarrow{\tau} \delta_{u'}$, $u' \in K_S = [v]_{W_{21}}$, so $\delta_{u'} \mathrel{\mathcal{L}(W_{21})} \delta_v$ (matched by stuttering $0$ steps inside $[v]_{W_{21}}$).
  - Every state in $K_S$ enables a branching $a$-transition staying inside $K_S$ and landing in $K_X$: directly from $s_1, p_1, q_2, b_2$; via $\tau$ from $r_1 \to s_1$, $m_1 \to s_1$, $t_2 \to q_2$; and via $\tau\tau$ from $s_2 \to t_2 \to q_2$. None enables $b$.
  - Every state in $K_X = \{x_1, x_2\}$ enables only $b$ to $K_Y$, and every state in $K_Y = \{y_1, y_2\}$ enables no transitions.
- **Border states (`Definition 6.5`):** Since every $\tau$-transition stays inside $K_S$, a state belongs to $\mathcal{B}(W_{21})$ iff it enables an external action ($a$ or $b$). Hence
  $$
  \mathcal{B}(W_{21}) \cap S_1 = \{s_1, p_1, x_1\}, \qquad
  \mathcal{B}(W_{21}) \cap S_2 = \{q_2, b_2, x_2\}.
  $$
- **Step conditions (`Definition 6.6`) for all $(u_2, u_1) \in C_{21}$ and all transitions of $u_2$:**
  1. $(s_2, r_1)$, $s_2 \xrightarrow{\tau, 1} \delta_{t_2}$: $t_2 \notin \mathcal{B}(W_{21})$. Any scheduler inducing $\delta_{t_2} \stackrel{\tau}{\Longrightarrow}_C \rho$ with $\rho \in \mathrm{Disc}(\{q_2, b_2, x_2\})$ must place probability $\lambda \in [0, 1]$ on $t_2 \xrightarrow{\tau, 1} q_2$ and $1 - \lambda$ on $t_2 \xrightarrow{\tau, 2} b_2$, and then stop (neither $q_2$ nor $b_2$ enables $\tau$). Its cost is $\lambda \cdot 1 + (1 - \lambda) \cdot 2 = 2 - \lambda$, uniquely minimized at $\lambda = 1$, i.e. $\rho_2 = \delta_{q_2}$ with cost $1$. Thus clause (1) applies with total challenger cost $c_2(s_2 \xrightarrow{\tau, 1} \delta_{t_2} \stackrel{\tau}{\Longrightarrow}_C \delta_{q_2}) = 1 + 1 = 2$. Defender $r_1$ plays $r_1 \xrightarrow{\tau, 1} \delta_{s_1}$: $s_1 \in \mathcal{B}(W_{21}) \cap S_1$, $(q_2, s_1) \in C_{21}$ (so $\delta_{q_2} \mathrel{\mathcal{L}(C_{21})} \delta_{s_1}$), cost $1 \le 2$, and the transition stays in $K_S$ (branching).
  2. $(t_2, m_1)$, $t_2 \xrightarrow{\tau, 1} \delta_{q_2}$: $q_2 \in \mathcal{B}(W_{21}) \cap S_2$ has no $\tau$-transitions, so $\rho_2 = \delta_{q_2}$ is uniquely reachable at cost $0$ (minimum), total cost $1$. Defender $m_1$ plays $m_1 \xrightarrow{\tau, 1} \delta_{s_1}$: $s_1 \in \mathcal{B}(W_{21}) \cap S_1$, $(q_2, s_1) \in C_{21}$, cost $1 \le 1$ (branching).
  3. $(t_2, m_1)$, $t_2 \xrightarrow{\tau, 2} \delta_{b_2}$: $b_2 \in \mathcal{B}(W_{21}) \cap S_2$ has no $\tau$-transitions, so $\rho_2 = \delta_{b_2}$ is uniquely reachable at cost $0$ (minimum), total cost $2$. Defender $m_1$ plays $m_1 \xrightarrow{\tau, 2} \delta_{p_1}$: $p_1 \in \mathcal{B}(W_{21}) \cap S_1$, $(b_2, p_1) \in C_{21}$, cost $2 \le 2$ (branching).
  4. $(q_2, s_1)$, $q_2 \xrightarrow{a, 10} \delta_{x_2}$: $x_2 \in \mathcal{B}(W_{21}) \cap S_2$ has no $\tau$-transitions, so $\rho_2 = \delta_{x_2}$ is uniquely reachable at cost $0$ (minimum), total cost $10$. Defender $s_1$ plays $s_1 \xrightarrow{a, 10} \delta_{x_1}$: $x_1 \in \mathcal{B}(W_{21}) \cap S_1$, $(x_2, x_1) \in C_{21}$, cost $10 \le 10$ (branching).
  5. $(b_2, p_1)$, $b_2 \xrightarrow{a, 1} \delta_{x_2}$: similarly $\rho_2 = \delta_{x_2}$, total cost $1$. Defender $p_1$ plays $p_1 \xrightarrow{a, 1} \delta_{x_1}$: $x_1 \in \mathcal{B}(W_{21}) \cap S_1$, $(x_2, x_1) \in C_{21}$, cost $1 \le 1$ (branching).
  6. $(x_2, x_1)$, $x_2 \xrightarrow{b, 1} \delta_{y_2}$: $y_2 \notin \mathcal{B}(W_{21})$ and has no outgoing transitions, so clause (2) applies. Defender $x_1$ plays $x_1 \xrightarrow{b, 1} \delta_{y_1}$: $(y_2, y_1) \in C_{21}$, cost $1 \le 1$ (branching).
  7. $(y_2, y_1)$: $y_2$ enables no transitions (vacuous).

(Note: if a variant of branching minor-cost bisimulation uses **non-zero** cost checking with exact cost $\ge 1$, every single step above still passes with strictly positive costs; moreover, the single-step stuttering rule is also satisfied because $W_{21}$ relates all states of $K_S$.)

### 4.2 Proof that $(A_2, c_2) \lessapprox_p (A_3, c_3)$ (with branching $W_{32}$)

Partition $S_2 \uplus S_3$ into
$$
L_S = \{s_2, t_2, q_2, b_2, s_3\}, \qquad
L_X = \{x_2, x_3\}, \qquad
L_Y = \{y_2, y_3\},
$$
defining $W_{32}$, and set
$$
C_{32} = \{(s_3, s_2),\ (x_3, x_2),\ (y_3, y_2)\} \subseteq W_{32} \cap (S_3 \times S_2).
$$

- **Start states and left-totality:** $s_3 \mathrel{C_{32}} s_2$, and all three states of $S_3$ are covered.
- **$W_{32}$ is a branching probabilistic bisimulation:** same check as above (all $\tau$-transitions stay in $L_S$, all states in $L_S$ reach $L_X$ via branching $a$-transitions, $L_X$ does $b$ to $L_Y$, $L_Y$ deadlocks).
- **Border states:** $\mathcal{B}(W_{32}) \cap S_2 = \{q_2, b_2, x_2\}$ and $\mathcal{B}(W_{32}) \cap S_3 = \{s_3, x_3\}$.
- **Step conditions for all $(u_3, u_2) \in C_{32}$:**
  1. $(s_3, s_2)$, $s_3 \xrightarrow{a, 4} \delta_{x_3}$: $x_3 \in \mathcal{B}(W_{32}) \cap S_3$ has no $\tau$-transitions, so $\rho_3 = \delta_{x_3}$ uniquely achieves minimum cost $0$, total cost $4$. Defender $s_2$ plays the deterministic branching transition $s_2 \xrightarrow{\tau, 1} t_2 \xrightarrow{\tau, 2} b_2 \xrightarrow{a, 1} \delta_{x_2}$: every intermediate state $s_2, t_2, b_2$ lies in $L_S = [s_2]_{W_{32}}$, $x_2 \in \mathcal{B}(W_{32}) \cap S_2$, $(x_3, x_2) \in C_{32}$, and total cost is $1 + 2 + 1 = 4 \le 4$.
  2. $(x_3, x_2)$, $x_3 \xrightarrow{b, 1} \delta_{y_3}$: $y_3 \notin \mathcal{B}(W_{32})$ has no transitions, so clause (2) applies. Defender $x_2$ plays $x_2 \xrightarrow{b, 1} \delta_{y_2}$: $(y_3, y_2) \in C_{32}$, cost $1 \le 1$.
  3. $(y_3, y_2)$: $y_3$ enables no transitions (vacuous).

## 5. Proof that $(A_1, c_1) \not\lessapprox_p (A_3, c_3)$

Suppose for contradiction that $(W, C)$ is any minor cost weak (or branching) probabilistic bisimulation from $(A_1, c_1)$ to $(A_3, c_3)$ with $s_3 \mathrel{C} r_1$.

1. Since $x_3 \xrightarrow{b, 1} \delta_{y_3}$ and $b \in E$, we have $x_3 \in \mathcal{B}(W) \cap S_3$. Because $x_3$ has no $\tau$-transitions, $\rho_3 = \delta_{x_3}$ is the unique distribution in $\mathrm{Disc}(\mathcal{B}(W) \cap S_3)$ such that $\delta_{x_3} \stackrel{\tau}{\Longrightarrow}_C \rho_3$, giving cost $0$ (hence minimum) and total challenger cost $c_3(s_3 \xrightarrow{a, 4} \delta_{x_3} \stackrel{\tau}{\Longrightarrow}_C \delta_{x_3}) = 4$.
2. By Definition 6.6(1), there exists $\rho_1 \in \mathrm{Disc}(\mathcal{B}(W) \cap S_1)$ and a scheduler $\sigma$ inducing $r_1 \stackrel{a}{\Longrightarrow}_C \rho_1$ such that $\delta_{x_3} \mathrel{\mathcal{L}(C)} \rho_1$ and $c_1^\sigma(r_1 \stackrel{a}{\Longrightarrow}_C \rho_1) \le 4$.
3. Because $C \subseteq W$ and $\delta_{x_3} \mathrel{\mathcal{L}(C)} \rho_1$, every state $u \in \mathrm{Supp}(\rho_1)$ satisfies $x_3 \mathrel{W} u$. Since $x_3$ enables the external action $b$ and enables no weak $a$-transition (as $y_3$ deadlocks), and $W$ is a weak probabilistic bisimulation, $u$ must enable a weak $b$-transition. In $A_1$, the states $r_1, s_1, m_1, p_1$ cannot perform $b$ without first performing $a$, and $y_1$ deadlocks; thus $x_1$ is the unique state in $S_1$ enabling a weak $b$-transition. Therefore $\mathrm{Supp}(\rho_1) = \{x_1\}$, i.e. $\rho_1 = \delta_{x_1}$.
4. In the acyclic automaton $A_1$, the set of all finite execution fragments $\varphi$ starting at $r_1$ with $\mathrm{trace}(\varphi) = a$ and $\mathrm{last}(\varphi) = x_1$ consists of exactly three fragments:
   - $\varphi_1 = r_1\,\tau\,s_1\,a\,x_1$, cost $1 + 10 = 11$;
   - $\varphi_2 = r_1\,\tau\,m_1\,\tau\,p_1\,a\,x_1$, cost $10 + 2 + 1 = 13$;
   - $\varphi_3 = r_1\,\tau\,m_1\,\tau\,s_1\,a\,x_1$, cost $10 + 1 + 10 = 21$.
5. Because $\sigma$ induces $r_1 \stackrel{a}{\Longrightarrow}_C \delta_{x_1}$, the distribution $\mu_{\sigma, r_1}$ puts total mass $1$ on $\{\varphi_1, \varphi_2, \varphi_3\}$ (and since all transitions in $A_1$ are Dirac and acyclic, $c_1^\sigma(\varphi_i)$ equals the path cost above). Hence
   $$
   c_1^\sigma(r_1 \stackrel{a}{\Longrightarrow}_C \delta_{x_1})
   = \sum_{i=1}^{3} c_1^\sigma(\varphi_i)\,\mu_{\sigma, r_1}(\varphi_i)
   \ge 11 \cdot \sum_{i=1}^{3} \mu_{\sigma, r_1}(\varphi_i)
   = 11 > 4,
   $$
   contradicting (2).

Thus $(A_1, c_1) \not\lessapprox_p (A_3, c_3)$ under both weak and branching definitions, refuting transitivity of branching minor-cost probabilistic bisimilarity (Section 8 conjecture, VoR p. 34) as well as Proposition 6.9 / Result A.11 (VoR pp. 23, 47–48).

## 6. Exact Invalid Step in Result A.11 (VoR p. 48)

In Result A.11 (VoR p. 48 / `1410.8314v1.tex:2735–2737`), given $s_3 \xrightarrow{a} \mu_3 \stackrel{\tau}{\Longrightarrow}_C \rho_3$ matched in $A_2$ by $s_2 \stackrel{a}{\Longrightarrow}_C \rho_2$, the proof splits $s_2 \stackrel{a}{\Longrightarrow}_C \rho_2$ as $s_2 \stackrel{\tau}{\Longrightarrow}_C \gamma_2 \xrightarrow{a}_C \rho_2$ and claims:

> "Note that $\mathrm{Supp}(\gamma_2) \subseteq \mathcal{B}(W_{32}) \cap S_2$. This implies that there exists $\gamma_1 \in \mathrm{Disc}(\mathcal{B}(W_{21}) \cap S_1)$ such that $s_1 \stackrel{\tau}{\Longrightarrow}_C \gamma_1$, $\gamma_2 \mathrel{\mathcal{L}(C_{21})} \gamma_1$, and $c_1(s_1 \stackrel{\tau}{\Longrightarrow}_C \gamma_1) \le c_2(s_2 \stackrel{\tau}{\Longrightarrow}_C \gamma_2)$."

On our counterexample, $s_2 \stackrel{\tau}{\Longrightarrow}_C \gamma_2$ is $s_2 \xrightarrow{\tau, 1} t_2 \xrightarrow{\tau, 2} b_2$, so $\gamma_2 = \delta_{b_2}$ with cost $c_2 = 1 + 2 = 3$. Because $t_2$ has a **strictly cheaper** internal transition $t_2 \xrightarrow{\tau, 1} q_2$ to another border state $q_2 \in \mathcal{B}(W_{21}) \cap S_2$, condition (1)(d) of Definition 6.6 does **not** force $A_1 \lessapprox_p A_2$ to match $s_2 \xrightarrow{\tau, 1} t_2$ via $b_2$ (cost $3$); instead it matches via $q_2$ (cost $2$). The unique $C_{21}$-partner of $b_2$ in $A_1$ is $p_1$, and the unique $\tau$-fragment from $r_1$ to $p_1$ is $r_1 \xrightarrow{\tau, 10} m_1 \xrightarrow{\tau, 2} p_1$, which has cost **$12 > 3$**. Thus no such $\gamma_1$ exists.

*(Remark: Result A.11 also contains a minor secondary typo on VoR p. 48 claiming $t'_3 \mathrel{W_{31}} t_3 \Rightarrow t'_3 \mathrel{W_{32}} t_3$ when asserting $\mathcal{B}(W_{31}) \cap S_3 = \mathcal{B}(W_{32}) \cap S_3$; our counterexample does not rely on that typo — here $W_{31} = \{K_S \cup \{s_3\}, K_X \cup \{x_3\}, K_Y \cup \{y_3\}\}$ satisfies $\mathcal{B}(W_{31}) \cap S_3 = \mathcal{B}(W_{32}) \cap S_3 = \{s_3, x_3\}$ and $\mathcal{B}(W_{21}) \cap S_2 = \mathcal{B}(W_{32}) \cap S_2 = \{q_2, b_2, x_2\}$ identically.)*
