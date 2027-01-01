# `prob:reachPrSup.1` Is Undecidable and `thm:supOneSp` Is False (`arXiv:1406.6146v2`)

**Source verified verbatim:** Shenggang Ying & Mingsheng Ying, *"Reachability Analysis of Quantum Markov Decision Processes"*, `arXiv:1406.6146v2` (`20140709.tex`, 2014-07-09; journal version *Information and Computation* **263**:31–51, 2018, `doi:10.1016/j.ic.2018.09.001` — see §4 for paywalled VoR residual).

**Verbatim target statements (`20140709.tex`):**
- **`prob:reachPrSup` (`L362–368`):**
  > Given a qMDP $\mathcal{M}$, an initial state $\rho_0$ and an invariant subspace $B$.
  > 1. Decide whether $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = 1$.
  > 2. Furthermore what is the exact value of $\Pr^{\sup}(\rho_0 \vDash \Diamond B)$?
- **`thm:supOneSp` (`L379–381`):**
  > Let $\mathcal{M}, \rho_0, B$ be as in Theorem `thm:exphard`. We assume: 1. for each $\alpha \in Act$, $\mathcal{E}_\alpha(\rho) = \sum_{i=1}^{n_\alpha} A_{\alpha i}\rho A_{\alpha i}^\dagger$ with all $A_{\alpha i}$ being of the form $a \cdot |\varphi\rangle\langle\psi|$; 2. for $M_\beta \in \mathbf{M}$, $M_\beta = \{M_{\beta 1}, \dots, M_{\beta k_\beta}\}$ with all $M_{\beta j}$ being also of form $a \cdot |\varphi\rangle\langle\psi|$. Let $N = \max(\{n_\alpha : \alpha \in Act\} \cup \{k_\beta : M_\beta \in \mathbf{M}\})$. Then whether $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = 1$ can be decided in time $O(\mathrm{poly}((|Act| + |\mathbf{M}|) 2^N))$.

**Results proved here:**
1. **Theorem 1:** Problem `prob:reachPrSup.1` is **undecidable**, even for qMDPs with no measurements ($\mathbf{M} = \emptyset$), trivial action-availability map $Q$, a $1$-dimensional invariant target subspace $B = \mathrm{span}\{|\mathrm{acc}\rangle\}$, a pure initial state $\rho_0 = |s_0\rangle\langle s_0|$, rank-1 Kraus operators of the form $a|\varphi\rangle\langle\psi|$, and purely rational super-operator matrix representations $\sum E_i \otimes E_i^*$.
2. **Theorem 2:** Theorem `thm:supOneSp` is **false** — directly refuted by `Example \ref{exam:diff1}` (`20140709.tex` `L169–180`) itself, and incompatible with Theorem 1 (which satisfies all hypotheses of `thm:supOneSp`).

*(Exact rational verifier: [verify.py](verify.py), pure `Fraction` arithmetic, zero floats, `RC=0`.)*

---

## 1. Theorem 1: Undecidability of `prob:reachPrSup.1`

### Preliminaries Checked Against `20140709.tex`

By `defi:qmdp` (`L112–120`), a qMDP is $\mathcal{M} = \langle \mathcal{H}, \mathrm{Act}, \mathbf{M}, Q \rangle$ with finite-dimensional $\mathcal{H} = \mathbb{C}^d$, finite $\mathrm{Act}$ (each $\alpha \in \mathrm{Act}$ assigned a trace-preserving super-operator $\mathcal{E}_\alpha(\rho) = \sum E_i \rho E_i^\dagger$ with $\sum E_i^\dagger E_i = I$, matrix representation $\sum E_i \otimes E_i^*$ per `L105`), finite measurement set $\mathbf{M}$, and availability map $Q$ (omitted when $Q(\alpha) = \mathrm{Act} \cup \mathbf{M}$ for all $\alpha$). Unlike `thm:exphard.1` (`L373`), `prob:reachPrSup.1` does **not** restrict actions to be unitary and does **not** require $\mathbf{M} \neq \emptyset$.

A subspace $B \subseteq \mathcal{H}$ is invariant (`L135`) if $\mathrm{supp}(\mathcal{E}_\alpha(\rho)) \subseteq B$ for all $\alpha \in \mathrm{Act}$ and all density matrices $\rho$ with $\mathrm{supp}(\rho) \subseteq B$ (and analogously for measurements in $\mathbf{M}$, vacuous when $\mathbf{M} = \emptyset$). When $\mathbf{M} = \emptyset$, the observation alphabet is $\Omega = \emptyset$, so a deterministic scheduler is $\mathfrak{S} : \mathrm{Act}^* \to \mathrm{Act}$, inducing a unique infinite word $u = u_1 u_2 \dots \in \mathrm{Act}^\omega$ ($u_1 = \mathfrak{S}(\epsilon)$, $u_{n+1} = \mathfrak{S}(u_1 \cdots u_n)$) and step-$n$ global state (`L131`, reading `L128` as extending $w$ by $\alpha = \mathfrak{S}(w)$):
$$\rho(0, \mathfrak{S}) = \rho_0, \qquad \rho(n, \mathfrak{S}) = \mathcal{E}_{u_n} \circ \cdots \circ \mathcal{E}_{u_1}(\rho_0) \quad (n \ge 1).$$
For invariant $B$, $\Pr(\rho(n, \mathfrak{S}) \vDash B) = \mathrm{Tr}(P_B \rho(n, \mathfrak{S}))$ is non-decreasing in $n$ (`thm:PrInvInc`), so $\Pr^{\mathfrak{S}}(\rho_0 \vDash \Diamond B) = \lim_{n \to \infty} \mathrm{Tr}(P_B \rho(n, \mathfrak{S}))$ exists (`lem:InvPrLim`), and $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = \sup_{\mathfrak{S}} \Pr^{\mathfrak{S}}(\rho_0 \vDash \Diamond B)$ (`L163`).

### Proof of Theorem 1

We reduce from the **value-1 problem for probabilistic finite automata (PFAs)** over finite words (H. Gimbert & Y. Oualhadj, *"Probabilistic automata on finite words: decidable and undecidable problems"*, *ICALP 2010*, pp. 527–538, cited as `\cite{GO10}` in `20140709.tex` `L963`). A finite PFA is $\mathcal{A} = (S, \Sigma, \{M_\alpha\}_{\alpha \in \Sigma}, s_0, F)$, where $S$ is a finite state set, $\Sigma$ is a finite input alphabet, each $M_\alpha \in (\mathbb{Q} \cap [0, 1])^{S \times S}$ is a column-stochastic transition matrix ($(M_\alpha)_{s', s}$ is the probability of moving from $s$ to $s'$ on symbol $\alpha$; transpose of the row-stochastic convention), $s_0 \in S$ is the initial state, and $F \subseteq S$ is the accepting set. For a finite word $w = u_1 \cdots u_k \in \Sigma^*$, write $M_w := M_{u_k} \cdots M_{u_1}$ (with $M_\epsilon := I_S$) and
$$\Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F) := \sum_{s \in F} (M_w e_{s_0})_s, \qquad \mathrm{val}(\mathcal{A}) := \sup_{w \in \Sigma^*} \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F).$$
The value-1 problem asks whether $\mathrm{val}(\mathcal{A}) = 1$, which is undecidable by Gimbert–Oualhadj (2010). *(Note: we may assume w.l.o.g. $s_0 \notin F$: under $\Sigma^*$, $s_0 \in F$ is trivially decidable with $\mathrm{val}(\mathcal{A}) = 1$, and under $\Sigma^+$ one may prepend a fresh non-accepting initial state copying $s_0$'s outgoing transitions. For $s_0 \notin F$, $\Pr_{\mathcal{A}}(s_0 \xrightarrow{\epsilon} F) = 0$, so $\sup_{w \in \Sigma^*} = \sup_{w \in \Sigma^+}$ and the reduction holds identically under both conventions. In fact, the construction below yields $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = \mathrm{val}(\mathcal{A})$ even when $s_0 \in F$ under $\Sigma^*$.)*

Given $\mathcal{A}$, choose a fresh symbol $\mathtt{check} \notin \Sigma$ and construct the qMDP $\mathcal{M} = \langle \mathcal{H}, \mathrm{Act}, \emptyset \rangle$ (trivial $Q$) as follows:
- **Hilbert space:** $\mathcal{H} := \mathrm{span}(\{|s\rangle : s \in S\} \cup \{|\mathrm{acc}\rangle, |\mathrm{rej}\rangle\})$ with orthonormal basis ($\dim \mathcal{H} = |S| + 2$).
- **Initial state and target subspace:** $\rho_0 := |s_0\rangle\langle s_0|$ and $B := \mathrm{span}\{|\mathrm{acc}\rangle\}$ ($\dim B = 1$).
- **Actions ($\mathrm{Act} := \Sigma \cup \{\mathtt{check}\}$, $\mathbf{M} := \emptyset$):**
  1. For each $\alpha \in \Sigma$, define $\mathcal{E}_\alpha(\rho) := \sum_{K \in \mathcal{K}_\alpha} K \rho K^\dagger$, where $\mathcal{K}_\alpha$ consists of
     $$\sqrt{(M_\alpha)_{s', s}}\,|s'\rangle\langle s| \quad \text{for all } s, s' \in S \text{ with } (M_\alpha)_{s', s} > 0, \qquad |\mathrm{acc}\rangle\langle\mathrm{acc}|, \qquad |\mathrm{rej}\rangle\langle\mathrm{rej}|.$$
     Explicitly,
     $$\mathcal{E}_\alpha(\rho) = \sum_{s, s' \in S} (M_\alpha)_{s', s}\, \langle s|\rho|s\rangle\, |s'\rangle\langle s'| \;+\; \langle\mathrm{acc}|\rho|\mathrm{acc}\rangle\, |\mathrm{acc}\rangle\langle\mathrm{acc}| \;+\; \langle\mathrm{rej}|\rho|\mathrm{rej}\rangle\, |\mathrm{rej}\rangle\langle\mathrm{rej}|.$$
  2. For $\mathtt{check}$, define $\mathcal{E}_{\mathtt{check}}(\rho) := \sum_{L \in \mathcal{K}_{\mathtt{check}}} L \rho L^\dagger$, where $\mathcal{K}_{\mathtt{check}}$ consists of
     $$|\mathrm{acc}\rangle\langle s| \;\; (s \in F), \qquad |\mathrm{rej}\rangle\langle s| \;\; (s \in S \setminus F), \qquad |\mathrm{acc}\rangle\langle\mathrm{acc}|, \qquad |\mathrm{rej}\rangle\langle\mathrm{rej}|.$$
     Explicitly,
     $$\mathcal{E}_{\mathtt{check}}(\rho) = \Bigl(\sum_{s \in F} \langle s|\rho|s\rangle + \langle\mathrm{acc}|\rho|\mathrm{acc}\rangle\Bigr) |\mathrm{acc}\rangle\langle\mathrm{acc}| \;+\; \Bigl(\sum_{s \in S \setminus F} \langle s|\rho|s\rangle + \langle\mathrm{rej}|\rho|\mathrm{rej}\rangle\Bigr) |\mathrm{rej}\rangle\langle\mathrm{rej}|.$$

**Step 1 (Validity, CPTP, and $B$-invariance).**
Every Kraus operator in $\mathcal{K}_\alpha$ and $\mathcal{K}_{\mathtt{check}}$ is rank-1 of the form $a|\varphi\rangle\langle\psi|$ (with $N = \max_{\gamma \in \mathrm{Act}} |\mathcal{K}_\gamma| \le |S|^2 + 2$). For each $\alpha \in \Sigma$,
$$\sum_{K \in \mathcal{K}_\alpha} K^\dagger K = \sum_{s \in S} \Bigl(\sum_{s' \in S} (M_\alpha)_{s', s}\Bigr) |s\rangle\langle s| + |\mathrm{acc}\rangle\langle\mathrm{acc}| + |\mathrm{rej}\rangle\langle\mathrm{rej}| = I_{\mathcal{H}}$$
by column-stochasticity of $M_\alpha$. For $\mathtt{check}$,
$$\sum_{L \in \mathcal{K}_{\mathtt{check}}} L^\dagger L = \sum_{s \in F} |s\rangle\langle s| + \sum_{s \in S \setminus F} |s\rangle\langle s| + |\mathrm{acc}\rangle\langle\mathrm{acc}| + |\mathrm{rej}\rangle\langle\mathrm{rej}| = I_{\mathcal{H}}.$$
Thus every $\mathcal{E}_\gamma$ ($\gamma \in \mathrm{Act}$) is CPTP. Moreover, every $\mathcal{E}_\gamma$ fixes both $|\mathrm{acc}\rangle\langle\mathrm{acc}|$ and $|\mathrm{rej}\rangle\langle\mathrm{rej}|$. Since $|\mathrm{acc}\rangle\langle\mathrm{acc}|$ is the unique density matrix with support in $B = \mathrm{span}\{|\mathrm{acc}\rangle\}$ (and $\mathbf{M} = \emptyset$), $B$ is an invariant subspace of $\mathcal{M}$, and $|\mathrm{rej}\rangle\langle\mathrm{rej}|$ is absorbing.

**Step 2 (Exact encoding and polynomial size).**
The construction produces $|S| + 2$ dimensions and $|\Sigma| + 1$ actions in polynomial time. Every matrix representation $\sum K \otimes K^*$ (`20140709.tex` `L105`) has entries solely in $\{0, 1\} \cup \{(M_\alpha)_{s', s}\} \subseteq \mathbb{Q} \cap [0, 1]$ (purely rational), and individual Kraus amplitudes are square roots of rationals $\sqrt{(M_\alpha)_{s', s}}$, matching `20140709.tex`'s own convention (`exam:diff1` `L172` uses $1/\sqrt{2}$ and `L532` uses $\sqrt{I - M_i^\dagger M_i / r_i^2}$). Moreover, by Lagrange's four-square theorem, any rational entry $p = a/b = (ab)/b^2 \in \mathbb{Q} \cap (0, 1]$ decomposes computably as $\sum_{j=1}^4 (c_j/b)^2$ with $c_j \in \mathbb{Z}_{\ge 0}$; replacing $\sqrt{p}\,|s'\rangle\langle s|$ by the four rank-1 operators $(c_j/b)|s'\rangle\langle s|$ yields the exact same super-operator with purely rational Kraus amplitudes and $N \le 4|S|^2 + 2$, so even restricting inputs to $\mathbb{Q}$-valued rank-1 Kraus operators keeps `prob:reachPrSup.1` undecidable.

**Step 3 (Exact probability identity).**
First observe by induction on $|w|$ that for every finite word $w = u_1 \cdots u_k \in \Sigma^*$ ($k \ge 0$),
$$\mathcal{E}_{u_k} \circ \cdots \circ \mathcal{E}_{u_1}(|s_0\rangle\langle s_0|) = \sum_{s \in S} (M_w e_{s_0})_s\, |s\rangle\langle s|.$$
*(Base $k = 0$: $|s_0\rangle\langle s_0| = \sum_{s \in S} (I_S e_{s_0})_s |s\rangle\langle s|$. Inductive step: applying $\mathcal{E}_\alpha$ to $\sum_{s \in S} v_s |s\rangle\langle s|$ gives $\sum_{s' \in S} \bigl(\sum_{s \in S} (M_\alpha)_{s', s} v_s\bigr) |s'\rangle\langle s'| = \sum_{s' \in S} (M_\alpha v)_{s'} |s'\rangle\langle s'|$.)*

Now let $\mathfrak{S} : \mathrm{Act}^* \to \mathrm{Act}$ be any deterministic scheduler, generating the infinite word $u = u_1 u_2 \dots \in (\Sigma \cup \{\mathtt{check}\})^\omega$.
- **Case 1 ($u \in \Sigma^\omega$):** No $\mathtt{check}$ occurs. For every $n \ge 0$, $\rho(n, \mathfrak{S}) = \sum_{s \in S} (M_{u_1 \cdots u_n} e_{s_0})_s |s\rangle\langle s|$ is supported strictly in $B^\perp$, so $\mathrm{Tr}(P_B \rho(n, \mathfrak{S})) = 0$ for all $n \ge 0$ and hence $\Pr^{\mathfrak{S}}(\rho_0 \vDash \Diamond B) = 0$.
- **Case 2 ($u$ contains $\mathtt{check}$):** Let $t \ge 1$ be the smallest index with $u_t = \mathtt{check}$, and let $w := u_1 \cdots u_{t-1} \in \Sigma^*$ ($w = \epsilon$ if $t = 1$). Then $\rho(t - 1, \mathfrak{S}) = \sum_{s \in S} (M_w e_{s_0})_s |s\rangle\langle s|$, and applying $\mathcal{E}_{\mathtt{check}}$ yields
  $$\rho(t, \mathfrak{S}) = p_w |\mathrm{acc}\rangle\langle\mathrm{acc}| + (1 - p_w) |\mathrm{rej}\rangle\langle\mathrm{rej}|, \qquad p_w := \sum_{s \in F} (M_w e_{s_0})_s = \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F).$$
  Because every $\mathcal{E}_\gamma$ ($\gamma \in \Sigma \cup \{\mathtt{check}\}$) fixes both $|\mathrm{acc}\rangle\langle\mathrm{acc}|$ and $|\mathrm{rej}\rangle\langle\mathrm{rej}|$, induction gives $\rho(n, \mathfrak{S}) = \rho(t, \mathfrak{S})$ for all $n \ge t$. Therefore $\mathrm{Tr}(P_B \rho(n, \mathfrak{S})) = p_w$ for all $n \ge t$, and
  $$\Pr^{\mathfrak{S}}(\rho_0 \vDash \Diamond B) = \lim_{n \to \infty} \mathrm{Tr}(P_B \rho(n, \mathfrak{S})) = \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F).$$

Conversely, for every $w \in \Sigma^*$, the deterministic scheduler $\mathfrak{S}_w$ executing the infinite word $w\,\mathtt{check}^\omega$ falls in Case 2 with prefix $w$ and achieves $\Pr^{\mathfrak{S}_w}(\rho_0 \vDash \Diamond B) = \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F)$. Combining both directions (and noting $\Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F) \ge 0$),
$$\Pr^{\sup}(\rho_0 \vDash \Diamond B) = \sup_{w \in \Sigma^*} \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F) = \mathrm{val}(\mathcal{A}).$$

**Remark (randomized schedulers):** The same identity holds if randomized history-dependent schedulers are permitted. Any randomized scheduler induces a probability measure $\mu$ on $\mathrm{Act}^\omega$ with $\rho(n, \mathfrak{S}) = \mathbb{E}_{u \sim \mu}[\mathcal{E}_{u_n} \cdots \mathcal{E}_{u_1}(\rho_0)]$. Since $f_n(u) := \mathrm{Tr}(P_B \mathcal{E}_{u_n} \cdots \mathcal{E}_{u_1}(\rho_0)) \in [0, 1]$ is non-decreasing in $n$ (by $B$-invariance) and converges pointwise to $\Pr^{u}(\rho_0 \vDash \Diamond B)$, the monotone convergence theorem gives
$$\Pr^{\mathfrak{S}}(\rho_0 \vDash \Diamond B) = \lim_{n \to \infty} \mathbb{E}_{u \sim \mu}[f_n(u)] = \mathbb{E}_{u \sim \mu}[\Pr^{u}(\rho_0 \vDash \Diamond B)] \le \sup_{u \in \mathrm{Act}^\omega} \Pr^{u}(\rho_0 \vDash \Diamond B) = \mathrm{val}(\mathcal{A}),$$
while every deterministic scheduler is a special case of a randomized scheduler.

Hence $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = 1 \iff \mathrm{val}(\mathcal{A}) = 1$. Since PFA value-1 is undecidable (Gimbert–Oualhadj 2010), Problem `prob:reachPrSup.1` is undecidable. $\square$

*(Context: In `20140709.tex` `L569–579`, `Proof of Theorem \ref{thm:UndecBnotInv}`, Ying & Ying already reduced `GO10` to a qMDP with non-invariant target $B = \mathrm{span}\{|s\rangle : s \in F\}$; adding the single absorbing action $\mathtt{check}$ turns the target into an invariant $1$-dimensional subspace while preserving $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = \mathrm{val}(\mathcal{A})$ identically.)*

---

## 2. Theorem 2: Refutation of `thm:supOneSp` (`20140709.tex` `L379–381`)

Theorem `thm:supOneSp` asserts that `prob:reachPrSup.1` is decidable in time $O(\mathrm{poly}((|Act| + |\mathbf{M}|) 2^N))$ whenever every Kraus operator of every action and every operator of every measurement has the rank-1 form $a|\varphi\rangle\langle\psi|$ (with $N$ the maximum operator count per action or measurement). **This theorem is false**, for two independent reasons:

1. **Direct counterexample from `Example \ref{exam:diff1}` (`20140709.tex` `L169–180`):**
   Let $\mathcal{H} = \mathrm{span}\{|1\rangle, |2\rangle, |3\rangle, |4\rangle\}$, $\mathbf{M} = \emptyset$, $\mathrm{Act} = \{\alpha, \beta\}$, $\rho_0 = |1\rangle\langle 1|$, and $B = \mathrm{span}\{|3\rangle\}$, with
   $$\mathcal{E}_\alpha(\rho) = \tfrac{1}{2}(|2\rangle\langle 1|\rho|1\rangle\langle 2| + |1\rangle\langle 1|\rho|1\rangle\langle 1|) + |2\rangle\langle 2|\rho|2\rangle\langle 2| + |3\rangle\langle 3|\rho|3\rangle\langle 3| + |4\rangle\langle 4|\rho|4\rangle\langle 4|,$$
   $$\mathcal{E}_\beta(\rho) = |4\rangle\langle 1|\rho|1\rangle\langle 4| + |3\rangle\langle 2|\rho|2\rangle\langle 3| + |3\rangle\langle 3|\rho|3\rangle\langle 3| + |4\rangle\langle 4|\rho|4\rangle\langle 4|.$$
   Every hypothesis of `thm:supOneSp` holds with zero extra restrictions: $\mathbf{M} = \emptyset$ makes condition 2 vacuous; $\mathcal{E}_\alpha$ has $n_\alpha = 5$ rank-1 Kraus operators ($\frac{1}{\sqrt{2}}|2\rangle\langle 1|, \frac{1}{\sqrt{2}}|1\rangle\langle 1|, |2\rangle\langle 2|, |3\rangle\langle 3|, |4\rangle\langle 4|$) and $\mathcal{E}_\beta$ has $n_\beta = 4$ rank-1 Kraus operators ($|4\rangle\langle 1|, |3\rangle\langle 2|, |3\rangle\langle 3|, |4\rangle\langle 4|$), so $N = 5$; both are CPTP and leave $B = \mathrm{span}\{|3\rangle\}$ invariant.

   In the proof `sec:proofThmSupOneSp` (`20140709.tex` `L662–679`), $Y$ collects supports $Y(\gamma, \rho) = \mathrm{supp}(\mathcal{E}_\gamma(\rho))$ over **all** states $\rho \in \mathcal{D}(\mathcal{H})$ and sets $B' := \{s_y : y \subseteq B \wedge y \in Y\}$. Because $\mathcal{E}_\beta(|2\rangle\langle 2|) = |3\rangle\langle 3|$, the target set $B'$ is **non-empty** (it contains $s_{\mathrm{span}\{|3\rangle\}}$; note $s_{\mathrm{span}\{|1\rangle\}} \notin Y$ enters $S$ via $\cup \{s_0\}$ at `L670`). However, starting from $s_0 = s_{\mathrm{span}\{|1\rangle\}}$, the transitions of the constructed classical MDP $\mathcal{M}'$ are:
   $$s_{\{|1\rangle\}} \xrightarrow{\alpha} s_{\{|1\rangle, |2\rangle\}}, \quad s_{\{|1\rangle\}} \xrightarrow{\beta} s_{\{|4\rangle\}}, \quad s_{\{|1\rangle, |2\rangle\}} \xrightarrow{\alpha} s_{\{|1\rangle, |2\rangle\}}, \quad s_{\{|1\rangle, |2\rangle\}} \xrightarrow{\beta} s_{\{|3\rangle, |4\rangle\}},$$
   with both $s_{\{|3\rangle, |4\rangle\}}$ and $s_{\{|4\rangle\}}$ self-looping under $\alpha$ and $\beta$. Thus the reachable subset from $s_0$ is exactly $\{s_{\{|1\rangle\}}, s_{\{|1\rangle, |2\rangle\}}, s_{\{|3\rangle, |4\rangle\}}, s_{\{|4\rangle\}}\}$, which is **disjoint from $B'$**: **$B'$ is unreachable from $s_0$**, so $\mathcal{M}'$ gives $P_{\max} = 0$. Yet in `Example \ref{exam:diff1}`, for every $k \ge 1$, the scheduler $\alpha^{k-1}\beta^\omega$ yields $\Pr^{\alpha^{k-1}\beta^\omega}(\rho_0 \vDash \Diamond B) = 1 - 2^{-(k-1)} \to 1$, so $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = 1$.

   The exact flaw in `L679` is claiming that $\Pr^{\sup}(\rho_0 \vDash \Diamond B) = 1$ yields schedulers $\sigma_\epsilon$ with $\Pr^{\sigma_\epsilon}(s_0 \vDash \Diamond B') > 1 - \epsilon$: having $\mathrm{Tr}(P_B \rho(n, \sigma_\epsilon)) > 1 - \epsilon$ leaves small residual probability on $B^\perp$, so $\mathrm{supp}(\rho(n, \sigma_\epsilon)) \not\subseteq B$ and the support-MDP never enters $B'$. *(Even replacing $\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}$ by the purely rational amplitudes $\frac{3}{5}, \frac{4}{5}$ leaves the support graph identical and gives $\Pr^{\alpha^{k-1}\beta^\omega} = 1 - (16/25)^{k-1} \to 1$.)*

2. **Undecidability incompatibility:** The construction in Theorem 1 itself uses exclusively rank-1 Kraus operators of the form $a|\varphi\rangle\langle\psi|$ (with $\mathbf{M} = \emptyset$ and $N \le |S|^2 + 2$). Consequently, not only does the proof of `thm:supOneSp` fail, **no** computable decision procedure (of any time bound, not just $O(\mathrm{poly}((|Act| + |\mathbf{M}|) 2^N))$) exists under the hypotheses of `thm:supOneSp`. $\square$

---

## 3. Exact Rational Verification Summary

[verify.py](verify.py) (pure `Fraction` arithmetic, AST-audited with zero floats and zero `/`, `//`, `%`, `signal.alarm(30)`) verifies:
- `CHECK_1_THM_SUPONESP_REFUTED`: verifies CPTP, $B$-invariance, $|4\rangle$-absorption, exact off-diagonal annihilation on all $|i\rangle\langle j|$ ($i \ne j$), computes the full support set $Y$ confirming $s_{\{|1\rangle\}} \notin Y$ and $B' = \{\{|3\rangle\}\}$ is non-empty yet disjoint from the 4 reachable supports from $s_0 = \{|1\rangle\}$, checks $\Pr^{\alpha^k \beta^m} = 1 - 2^{-k}$ for $k = 0 \dots 12$, $m = 1 \dots 4$, and checks the rational-amplitude $(3/5, 4/5)$ variant for $k = 0 \dots 6$.
- `CHECK_2_PFA_REDUCTION`: tests two non-trivial PFAs (`value1_unattained_3st` with $s_0 \notin F$ and unattained value $1$; `thirds_q0_in_F_4st` with $s_0 \in F$ and rational thirds), verifying CPTP, $B$-invariance, $|\mathrm{rej}\rangle$-absorption, off-diagonal annihilation, zero acceptance probability for all check-free words of length $0 \dots 5$, exact equality $\Pr^{w\,\mathtt{check}} = \Pr_{\mathcal{A}}(s_0 \xrightarrow{w} F)$ (including $w = \epsilon$), and exact stability under all post-$\mathtt{check}$ suffixes of length $3$.
- `CHECK_3_FOUR_SQUARE_PURE_Q_KRAUS`: verifies Lagrange four-square pure-$\mathbb{Q}$ rank-1 Kraus equivalence via explicit full matrix multiplication $K \rho K^T$ on $p \in \{1/2, 1/3, 2/3\}$ (including off-diagonal coherence annihilation).

*(Verifier scope disclosure: `verify_prsup1.py` certifies finite-instance algebraic identities and exact rational density-matrix evolution; the undecidability reduction rests on `GO10` and the inductive proof of Theorem 1.)*

---

## 4. Scope & Disclosed Residuals

1. **Open parts NOT claimed here:** Problem 2 (`prob:reachPrAnyRhoAnySch` with $\mathbf{M} \neq \emptyset$, `20140709.tex` `L459–461`) and the **all-unitary restriction** of `prob:reachPrSup.1` (matching `thm:exphard.1`) remain open and are **not** resolved by Theorems 1–2.
2. **Paywalled journal VoR residual:** All verbatim quotes, labels, and line numbers above were verified directly against `arXiv:1406.6146v2` (`20140709.tex`, 2014-07-09). The paywalled journal version *Information and Computation* **263**:31–51 (2018, `doi:10.1016/j.ic.2018.09.001`) could not be inspected directly; CrossRef lists `update-to = None` / `relation = {}`, OpenAlex marks `is_retracted = False`, all inspected 1-hop and 2-hop OpenAlex citers show no prior resolution or refutation, and `arXiv:2402.15827v1` (*ACM TOSEM* **33**(8), 2024, `TPNQP.tex:L3113–3115`) still leaves weak termination open. Claims should therefore remain explicitly qualified against `arXiv:1406.6146v2` unless the 2018 VoR is inspected.
3. **`GO10` primary PDF residual:** The HAL PDF of `GO10` (`hal-00456538v3`) returned an anti-bot HTML challenge and was not bypassed; `GO10`'s value-1 undecidability theorem was cross-checked via HAL metadata and N. Fijalkow's survey `arXiv:1410.3770` (`defs.tex:L25–55`, `buchi.tex:L1–21`). No $\Sigma^0_2$-completeness claim is made here.
