# Proof of the Full-$\mathcal{L}^{KCT}$ Coherence Conjecture (`arXiv:cs/0307070`)

## Theorem

We **prove** the conjecture of Friedman and Halpern (*Artificial Intelligence* 95(2):257–316, September 1997; `doi:10.1016/S0004-3702(97)00040-4`; `arXiv:cs/0307070v1`, `frh1corr.tex:L4549–4627`), removing the *temporally linear* restriction from Theorem `thm:coherence`:

**Main Theorem.** Let $\mathcal{A}$ be any subset of $\{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$, and let $\mathcal{S} = (\mathcal{R}, \pi, \mathcal{P}_1, \dots, \mathcal{P}_n)$ be a coherent synchronous interpreted system satisfying perfect recall, `CONS`, and $\mathcal{A}$. Then there exists a synchronous interpreted system $\mathcal{S}' = (\mathcal{R}', \pi', \mathcal{P}'_1, \dots, \mathcal{P}'_n)$ satisfying perfect recall, `PRIOR`, and $\mathcal{A}$ (hence also coherence and `CONS`), together with an injective map $f : \mathcal{R} \to \mathcal{R}'$, such that for **every** formula $\phi \in \mathcal{L}^{KCT}$ (not merely temporally linear formulas), **every** run $r \in \mathcal{R}$, and **every** time $m \in \mathbb{N}$:
$$(\mathcal{S}, r, m) \models \phi \iff (\mathcal{S}', f(r), m) \models \phi.$$
Consequently, a formula $\phi \in \mathcal{L}^{KCT}$ is valid in all synchronous systems satisfying perfect recall, `CONS`, `PRIOR`, and $\mathcal{A}$ if and only if it is valid in all coherent synchronous systems satisfying perfect recall, `CONS`, and $\mathcal{A}$.

*(Note: The proof also preserves evaluation of all standard temporal operators `until`, `eventually`, `always`, `since` mentioned in the footnote at `L3262–3263`, as well as common knowledge $C_G$. Note that `SDP` and `UNIF` are **not** in $\mathcal{A}$ and are not claimed, matching `L4553` and `L4629`.)*

---

## Key Idea: Binary-Tree Peeling Instead of Frozen Copies

In the original proof of `thm:coherence` (`frh1corr.tex:L6140–6164`), Friedman and Halpern formed $\mathcal{R}' = \bigcup_{l \in \mathbb{N}^*} \mathcal{R}^l$ and froze every run $r^l$ at time $l$ (`r_i^l(m) = <r_i(l), m>` for $m > l$). Because frozen runs stop matching $r$ after time $l$, the equivalence $(\mathcal{S}, r, m) \models \phi \iff (\mathcal{S}', r^l, m) \models \phi$ only holds for $m \le l$, forcing the restriction to temporally linear formulas.

We replace the single cutoff index $l \in \mathbb{N}^*$ with an $n$-tuple of infinite binary streams $\sigma = (\sigma_1, \dots, \sigma_n) \in (\{0, 1\}^\omega)^n$:
- **Every** run $r^{(\sigma)}$ simulates $r$ faithfully at **all** times $m \in \mathbb{N}$ (never frozen).
- Agent $i$'s local state at time $m$ reveals the length-$m$ prefix $\sigma_i[0..m-1]$.
- For each run $r^{(\sigma)}$ and agent $i$, the prior plausibility space $\mathcal{P}'_{(r^{(\sigma)}, i)}$ is the lexicographic sum $\bigoplus_{k < \lambda} S_k$ ($\lambda = \omega$ if $\mathrm{REF} \notin \mathcal{A}$; $\lambda = \omega + 1$ with a singleton space $S_\omega$ on $\{r^{(\sigma)}\}$ if $\mathrm{REF} \in \mathcal{A}$), where slice $S_k$ ($k < \omega$) is an order-isomorphic copy of $\mathcal{P}_i(r, k)$ placed on runs whose $i$-th stream agrees with $\sigma_i$ on $[0..k-1]$ and **flips** bit $k$ ($\sigma'_i(k) = 1 - \sigma_i(k)$).
- At time $m$, the slices $S_0, \dots, S_{m-1}$ are ruled out by agent $i$'s knowledge of $\sigma_i[0..m-1]$, while all slices $S_k$ ($m \le k < \lambda$) survive inside $\mathcal{R}(\mathcal{K}'_i(r^{(\sigma)}, m))$. Thus $S_m$ is the highest-priority surviving slice, and coherence of $\mathcal{S}$ forces all $\bot$-plausible sets at time $m$ to remain $\bot$ in all later slices $S_k$ ($k > m$), as well as in $S_\omega$ by `REF`.

---

## Complete Proof

### Step 1: Construction of $\mathcal{S}'$

Let $\Sigma := (\{0, 1\}^\omega)^n$, where $n$ is the number of agents (if $n = 0$, take $\mathcal{S}' = \mathcal{S}$ trivially). For each $r \in \mathcal{R}$ and $\sigma = (\sigma_1, \dots, \sigma_n) \in \Sigma$, define the run $r^{(\sigma)}$ by setting, for every $m \in \mathbb{N}$:
- environment local state: $r^{(\sigma)}_e(m) := \langle r_e(m), \sigma \rangle$;
- agent $i$'s local state ($1 \le i \le n$): $r^{(\sigma)}_i(m) := \langle r_i(m), \sigma_i[0..m-1] \rangle$, where $\sigma_i[0..m-1] = (\sigma_i(0), \dots, \sigma_i(m-1))$ is the length-$m$ prefix of $\sigma_i$ (the empty tuple `()` when $m = 0$).

Set $\mathcal{R}' := \{r^{(\sigma)} : r \in \mathcal{R},\ \sigma \in \Sigma\}$. Because $\sigma$ is stored in the environment state, $(r, \sigma) \mapsto r^{(\sigma)}$ is a bijection $\mathcal{R} \times \Sigma \to \mathcal{R}'$. Define the truth assignment $\pi'$ by
$$\pi'(r^{(\sigma)}(m)) := \pi(r(m)).$$
(This is well-defined because $r^{(\sigma)}(m) = r'^{(\sigma')}(m')$ implies $r_e(m) = r'_e(m')$, $\sigma = \sigma'$, $m = m'$—from the tuple length of $\sigma_i[0..m-1]$—and $r_i(m) = r'_i(m')$ for all $i$, hence $r(m) = r'(m)$.)

Note the exact characterization of agent $i$'s indistinguishability relation $\sim'_i$:
$$(r^{(\sigma)}, m) \sim'_i (r'^{(\sigma')}, m') \iff m = m' \ \land\ (r, m) \sim_i (r', m) \ \land\ \sigma_i[0..m-1] = \sigma'_i[0..m-1]. \tag{1}$$
*(Proof: $r^{(\sigma)}_i(m) = r'^{(\sigma')}_i(m') \iff \langle r_i(m), \sigma_i[0..m-1]\rangle = \langle r'_i(m'), \sigma'_i[0..m'-1]\rangle$; equality of tuple lengths gives $m = m'$, and $\mathcal{S}$ is synchronous.)*

### Step 2: Synchrony, Perfect Recall, and Prior Definition

- **Synchrony:** Immediate from (1) ($m = m'$).
- **Perfect recall (`L3668–3670`):** If $(r'^{(\sigma')}, m+1) \sim'_i (r^{(\sigma)}, m+1)$, then by (1), $(r', m+1) \sim_i (r, m+1)$ and $\sigma'_i[0..m] = \sigma_i[0..m]$. By perfect recall in $\mathcal{S}$, $(r', m) \sim_i (r, m)$, and restricting the prefix gives $\sigma'_i[0..m-1] = \sigma_i[0..m-1]$. By (1), $(r'^{(\sigma')}, m) \sim'_i (r^{(\sigma)}, m)$.

Now define the prior plausibility space $\mathcal{P}'_{(r^{(\sigma)}, i)}$ for each run $r^{(\sigma)} \in \mathcal{R}'$ and each agent $i \in \{1, \dots, n\}$. For every $k \in \mathbb{N}$, define $\tau_{k, i}(\sigma) \in \Sigma$ to coincide with $\sigma$ on all coordinates $j \neq i$, and on coordinate $i$ set:
$$(\tau_{k, i}(\sigma))_i(t) := \begin{cases}
\sigma_i(t) & \text{if } t < k, \\
1 - \sigma_i(k) & \text{if } t = k, \\
0 & \text{if } t > k.
\end{cases}$$

Observe pairwise disjointness:
- If $k_1 < k_2 < \omega$, then $(\tau_{k_1, i}(\sigma))_i(k_1) = 1 - \sigma_i(k_1) \neq \sigma_i(k_1) = (\tau_{k_2, i}(\sigma))_i(k_1)$, so $\tau_{k_1, i}(\sigma) \neq \tau_{k_2, i}(\sigma)$.
- For every $k < \omega$, $(\tau_{k, i}(\sigma))_i(k) = 1 - \sigma_i(k) \neq \sigma_i(k)$, so $\tau_{k, i}(\sigma) \neq \sigma$.

For each $k < \omega$, let $\mathcal{P}_i(r, k) = (\Omega_{(r, k, i)}, \mathcal{F}_{(r, k, i)}, \mathrm{Pl}_{(r, k, i)})$ in $\mathcal{S}$. Define $S_k = (W_k, \mathcal{F}_k, \mathrm{Pl}_k)$ by pushing $\mathcal{P}_i(r, k)$ forward along the injection $\iota_k : (r', k) \mapsto r'^{(\tau_{k, i}(\sigma))}$:
$$W_k := \{r'^{(\tau_{k, i}(\sigma))} : (r', k) \in \Omega_{(r, k, i)}\}, \qquad \mathcal{F}_k := \{\iota_k(A) : A \in \mathcal{F}_{(r, k, i)}\}, \qquad \mathrm{Pl}_k(\iota_k(A)) := \mathrm{Pl}_{(r, k, i)}(A).$$
(If $\mathcal{F}$ is suppressed per `L1066–1071`, simply take $\mathcal{F}_k = \mathcal{P}(W_k)$.) Note that if $\Omega_{(r, k, i)} = \emptyset$, then $W_k = \emptyset$ and $\mathrm{Pl}_k(\emptyset) = \bot_k = \top_k$.

If $\mathrm{REF} \in \mathcal{A}$, let $\lambda := \omega + 1$ and define $S_\omega = (W_\omega, \mathcal{F}_\omega, \mathrm{Pl}_\omega)$ to be the 1-point ranked space $W_\omega := \{r^{(\sigma)}\}$, $\mathcal{F}_\omega := \{\emptyset, \{r^{(\sigma)}\}\}$, with $\mathrm{Pl}_\omega(\emptyset) = \bot_\omega < \top_\omega = \mathrm{Pl}_\omega(\{r^{(\sigma)}\})$.
If $\mathrm{REF} \notin \mathcal{A}$, let $\lambda := \omega$.

By the pairwise disjointness above, the sets $\{W_k : k < \lambda\}$ are pairwise disjoint. Define the prior
$$\mathcal{P}'_{(r^{(\sigma)}, i)} := \bigoplus_{k < \lambda} S_k,$$
using the ordinal lexicographic combination $\bigoplus$ of `frh1corr.tex:L5927–5941` (taking the quotient by the equivalence relation $A \equiv B \iff \mathrm{Pl}_{\bigoplus}(A) \le \mathrm{Pl}_{\bigoplus}(B) \le \mathrm{Pl}_{\bigoplus}(A)$ to obtain a pointed partially ordered value domain $(D', \le_{D'})$ with $\bot_{D'} = [\emptyset]$ and $\top_{D'} = [\bigcup_{k < \lambda} W_k]$; if an explicit algebra of measurable sets is tracked, let $\mathcal{F}'_{(r^{(\sigma)}, i)} := \{E \subseteq \bigcup_{k < \lambda} W_k : \forall k < \lambda,\ E \cap W_k \in \mathcal{F}_k\}$).

Finally, define $\mathcal{P}'_i(r^{(\sigma)}, m)$ to be the time-$m$ projection of $\mathcal{P}'_{(r^{(\sigma)}, i)}|_{\mathcal{R}'(\mathcal{K}'_i(r^{(\sigma)}, m))}$ (`L3804–3809`). Thus $\mathcal{S}'$ satisfies `PRIOR` by construction, and hence also `CONS` (`L3807`, `L4518`) and coherence (`L4490–4495`).

### Step 3: Exact Description of the Surviving Slices at Time $m$

Fix any $r^{(\sigma)} \in \mathcal{R}'$, agent $i$, and time $m \in \mathbb{N}$. Let $E_m := \mathcal{R}'(\mathcal{K}'_i(r^{(\sigma)}, m)) = \{r'^{(\sigma')} : (r', m) \sim_i (r, m) \land \sigma'_i[0..m-1] = \sigma_i[0..m-1]\}$.
1. **For $k < m$:** Every element of $W_k$ has $i$-th stream $\tau_{k, i}(\sigma)_i$, which differs from $\sigma_i$ at position $k < m$. Thus $W_k \cap E_m = \emptyset$.
2. **For $m \le k < \omega$:** Every element of $W_k$ has the form $r'^{(\tau_{k, i}(\sigma))}$ with $(r', k) \in \Omega_{(r, k, i)}$. By `CONS` in $\mathcal{S}$, $(r', k) \in \mathcal{K}_i(r, k)$, so $(r', k) \sim_i (r, k)$; applying perfect recall in $\mathcal{S}$ $(k - m)$ times gives $(r', m) \sim_i (r, m)$. Moreover, since $m \le k$, $\tau_{k, i}(\sigma)_i[0..m-1] = \sigma_i[0..m-1]$. Hence $W_k \subseteq E_m$.
3. **For $k = \omega$ (when $\mathrm{REF} \in \mathcal{A}$):** $W_\omega = \{r^{(\sigma)}\} \subseteq E_m$ by reflexivity of $\sim'_i$.

Therefore,
$$\Omega'_{(r^{(\sigma)}, i)} \cap E_m = \bigcup_{m \le k < \lambda} W_k, \tag{2}$$
and by `Lemma lem:Plex(d),(f)` (`L5960–5980`), the run space $\mathcal{P}'_{(r^{(\sigma)}, i)}|_{E_m}$ is order-isomorphic (under the identity map) to $\bigoplus_{m \le k < \lambda} S_k$.

### Step 4: Preservation of Every Property in $\mathcal{A}$

First, for every $k < \lambda$, $S_k$ satisfies every property in $\mathcal{A} \cap \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{RANK}\}$: for $k < \omega$ because $S_k$ is order-isomorphic to $\mathcal{P}_i(r, k)$, and for $k = \omega$ because $S_\omega$ is a 1-point ranked space ($\bot_\omega < \top_\omega$, which satisfies `A1`, `QUAL`, `NORM`, `REF`, and `RANK`).

By `Lemma lem:Plex(a)–(c)` (`L5948–5955`, `L5983–6073`, which holds for any ordinal index set, in particular $\lambda \in \{\omega, \omega + 1\}$ and every tail $\{k : m \le k < \lambda\}$):
- **Plausibility space (`A1`, poset):** $\bigoplus_{m \le k < \lambda} S_k$ is a plausibility space.
  *(Verification of $\top_{D'}$:* if $\top_k = \bot_k$ for all $m \le k < \lambda$, then every set has $\bot_k$ on all slices and $\top_{D'} = \bot_{D'}$; otherwise let $k_0$ be the least index in $[m, \lambda)$ with $\mathrm{Pl}_{k_0}(W_{k_0}) = \top_{k_0} > \bot_{k_0}$, so for every $B \subseteq \bigcup_{m \le k < \lambda} W_k$, $\mathrm{Pl}_j(B \cap W_j) = \bot_j = \mathrm{Pl}_j(W_j)$ for $m \le j < k_0$ and $\mathrm{Pl}_{k_0}(W_{k_0}) \ge \mathrm{Pl}_{k_0}(B \cap W_{k_0})$ with $\mathrm{Pl}_{k_0}(W_{k_0}) > \bot_{k_0}$.)
- **`QUAL`:** If $\mathrm{QUAL} \in \mathcal{A}$, then every $S_k$ is qualitative, so $\bigoplus_{m \le k < \lambda} S_k$ is qualitative (`L6029–6068`; every nonempty subset of the ordinal $[m, \lambda)$ has a least element).
- **`RANK`:** If $\mathrm{RANK} \in \mathcal{A}$, then every $S_k$ is ranked. For any $A, B \subseteq \bigcup_{m \le k < \lambda} W_k$, let $i_A, i_B \in [m, \lambda) \cup \{\infty\}$ be the least index where $\mathrm{Pl}_k(A \cap W_k) > \bot_k$ (resp. $B$), or $\infty$ if none. Comparing $i_A$ and $i_B$ (and using totality of $S_k$ when $i_A = i_B = k < \lambda$) yields totality. For $A \cup B$, at every $j < i^* := \min(i_A, i_B)$ we have $\mathrm{Pl}_j((A \cup B) \cap W_j) = \max(\bot_j, \bot_j) = \bot_j$, and if $i^* < \lambda$ then $\mathrm{Pl}_{i^*}((A \cup B) \cap W_{i^*}) = \max(\mathrm{Pl}_{i^*}(A \cap W_{i^*}), \mathrm{Pl}_{i^*}(B \cap W_{i^*})) > \bot_{i^*}$, giving $\mathrm{Pl}_{\bigoplus}(A \cup B) = \max(\mathrm{Pl}_{\bigoplus}(A), \mathrm{Pl}_{\bigoplus}(B))$.
- **`NORM`:** If $\mathrm{NORM} \in \mathcal{A}$, then $\mathrm{Pl}_m(W_m) = \top_m > \bot_m$, so $\mathrm{Pl}_{\bigoplus}(\bigcup_{m \le k < \lambda} W_k) \ge \mathrm{Pl}_{\bigoplus}(W_m) > \mathrm{Pl}_{\bigoplus}(\emptyset) = \bot'$, i.e. $\top' > \bot'$.
- **`REF`:** If $\mathrm{REF} \in \mathcal{A}$, then $\lambda = \omega + 1$ and $r^{(\sigma)} \in W_\omega \subseteq \bigcup_{m \le k < \lambda} W_k$, so $(r^{(\sigma)}, m) \in \Omega'_{(r^{(\sigma)}, m, i)}$. For any measurable $A \subseteq \Omega'_{(r^{(\sigma)}, m, i)}$ with $(r^{(\sigma)}, m) \in A$, we have $r^{(\sigma)} \in \mathcal{R}'(A) \cap W_\omega$, hence $\mathrm{Pl}_\omega(\mathcal{R}'(A) \cap W_\omega) = \top_\omega > \bot_\omega$. Thus the set $\{k \in [m, \lambda) : \mathrm{Pl}_k(\mathcal{R}'(A) \cap W_k) > \bot_k\}$ is nonempty (containing $\omega$) and has a least element $k^*$. At $k^*$, $\mathrm{Pl}_{k^*}(\mathcal{R}'(A) \cap W_{k^*}) > \bot_{k^*} = \mathrm{Pl}_{k^*}(\emptyset \cap W_{k^*})$ while all $j \in [m, k^*)$ have $\bot_j$, so $\mathrm{Pl}'_{(r^{(\sigma)}, m, i)}(A) > \bot'$.

Thus $\mathcal{P}'_i(r^{(\sigma)}, m)$ satisfies every property in $\mathcal{A}$ for all $r^{(\sigma)}, m, i$.

### Step 5: Truth Preservation for ALL $\phi \in \mathcal{L}^{KCT}$

We prove by structural induction on $\phi \in \mathcal{L}^{KCT}$ that for **all** $r \in \mathcal{R}$, **all** $\sigma \in \Sigma$, and **all** $m \in \mathbb{N}$:
$$(\mathcal{S}, r, m) \models \phi \iff (\mathcal{S}', r^{(\sigma)}, m) \models \phi. \tag{3}$$

- **Primitive propositions $p$:** $(\mathcal{S}', r^{(\sigma)}, m) \models p \iff p \in \pi'(r^{(\sigma)}(m)) = \pi(r(m)) \iff (\mathcal{S}, r, m) \models p$.
- **Boolean connectives ($\land, \neg$):** Immediate by the induction hypothesis.
- **Temporal operator $\bigcirc\psi$:** $(\mathcal{S}', r^{(\sigma)}, m) \models \bigcirc\psi \iff (\mathcal{S}', r^{(\sigma)}, m+1) \models \psi \iff (\mathcal{S}, r, m+1) \models \psi \iff (\mathcal{S}, r, m) \models \bigcirc\psi$ (using IH at $m+1$; the exact same argument preserves `until`, `eventually`, `always`, `since`).
- **Knowledge operator $K_i\psi$:**
  - ($\Rightarrow$) Suppose $(\mathcal{S}, r, m) \models K_i\psi$. For any $(r'^{(\sigma')}, m) \in \mathcal{K}'_i(r^{(\sigma)}, m)$, by (1) we have $(r', m) \in \mathcal{K}_i(r, m)$, so $(\mathcal{S}, r', m) \models \psi$, and by IH $(\mathcal{S}', r'^{(\sigma')}, m) \models \psi$.
  - ($\Leftarrow$) Suppose $(\mathcal{S}', r^{(\sigma)}, m) \models K_i\psi$. For any $(r', m) \in \mathcal{K}_i(r, m)$, by (1) (keeping the **same** $\sigma$), we have $(r'^{(\sigma)}, m) \in \mathcal{K}'_i(r^{(\sigma)}, m)$, so $(\mathcal{S}', r'^{(\sigma)}, m) \models \psi$, and by IH $(\mathcal{S}, r', m) \models \psi$.
  *(Note: The exact same fixed-$\sigma$ argument also preserves common knowledge $C_G\psi$.)*
- **Conditional operator $\phi \Rightarrow_i \psi$ (`L1740–1746`):**
  Fix $r \in \mathcal{R}$, $\sigma \in \Sigma$, $m \in \mathbb{N}$, and agent $i$. Let
  $$R_\phi := \{r' \in \mathcal{R} : (\mathcal{S}, r', m) \models \phi\}, \qquad R_1 := \{r' \in R_\phi : (\mathcal{S}, r', m) \models \psi\}, \qquad R_2 := R_\phi \setminus R_1.$$
  By the induction hypothesis applied to $\phi$ and $\psi$ at time $m$ (for all $r' \in \mathcal{R}$ and all $\sigma' \in \Sigma$), the run projections of the truth sets inside $\Omega'_{(r^{(\sigma)}, m, i)}$ are:
  $$X := \mathcal{R}'(\llbracket\phi\rrbracket_{(r^{(\sigma)}, m, i)}) = \{r'^{(\sigma')} \in \bigcup_{m \le k < \lambda} W_k : r' \in R_\phi\},$$
  and analogously $X_1$ (with $R_1$) and $X_2$ (with $R_2$). Notice that for every $k$ with $m \le k < \omega$, under the isomorphism $\iota_k : (r', k) \mapsto r'^{(\tau_{k,i}(\sigma))}$,
  $$\mathrm{Pl}_k(X \cap W_k) = \mathrm{Pl}_{(r, k, i)}(A^k_\phi), \qquad A^k_\phi := \{(r', k) \in \Omega_{(r, k, i)} : r' \in R_\phi\},$$
  and similarly $\mathrm{Pl}_k(X_1 \cap W_k) = \mathrm{Pl}_{(r, k, i)}(A^k_1)$ and $\mathrm{Pl}_k(X_2 \cap W_k) = \mathrm{Pl}_{(r, k, i)}(A^k_2)$. Note $\mathcal{R}(A^k_R) = R \cap \mathcal{R}(\Omega_{(r, k, i)})$ for every $R \in \{R_\phi, R_1, R_2\}$ and every $k \ge m$.

  Hence by **coherence** of $\mathcal{S}$ (`L4424–4428`), applied inductively from $k = m$ upward:
  $$\text{For every } R \in \{R_\phi, R_1, R_2\},\quad \mathrm{Pl}_{(r, m, i)}(A^m_R) = \bot_{(r, m, i)} \implies \forall k \in [m, \omega),\ \mathrm{Pl}_k(X_R \cap W_k) = \bot_k. \tag{4}$$
  Moreover, if $\mathrm{REF} \in \mathcal{A}$ (so $\lambda = \omega + 1$ with $W_\omega = \{r^{(\sigma)}\}$):
  $$\mathrm{Pl}_{(r, m, i)}(A^m_R) = \bot_{(r, m, i)} \implies r \notin R \implies X_R \cap W_\omega = \emptyset \implies \mathrm{Pl}_\omega(X_R \cap W_\omega) = \bot_\omega. \tag{5}$$
  *(Because if $r \in R$, then $(r, m) \in A^m_R$, so `REF` in $\mathcal{S}$ yields $\mathrm{Pl}_{(r, m, i)}(A^m_R) > \bot_{(r, m, i)}$, contradiction.)*

  Now check the two cases in the semantics of $\phi \Rightarrow_i \psi$ (`L1740–1746`):
  - **Case 1: $\mathrm{Pl}_{(r, m, i)}(A^m_\phi) = \bot_{(r, m, i)}$.** Then $(\mathcal{S}, r, m) \models \phi \Rightarrow_i \psi$. By (4) and (5), $\mathrm{Pl}_k(X \cap W_k) = \bot_k$ for all $k \in [m, \lambda)$. Hence $\mathrm{Pl}'_{(r^{(\sigma)}, m, i)}(\llbracket\phi\rrbracket_{(r^{(\sigma)}, m, i)}) = \bot'$, so $(\mathcal{S}', r^{(\sigma)}, m) \models \phi \Rightarrow_i \psi$ as well.
  - **Case 2: $\mathrm{Pl}_{(r, m, i)}(A^m_\phi) > \bot_{(r, m, i)}$.** Then $\mathrm{Pl}_m(X \cap W_m) > \bot_m$, so $\mathrm{Pl}'_{(r^{(\sigma)}, m, i)}(\llbracket\phi\rrbracket_{(r^{(\sigma)}, m, i)}) > \bot'$.
    - **Subcase 2a: At least one of $\mathrm{Pl}_{(r, m, i)}(A^m_1), \mathrm{Pl}_{(r, m, i)}(A^m_2)$ is $> \bot_{(r, m, i)}$.** Then $m$ is the least index $k \in [m, \lambda)$ where $\mathrm{Pl}_k(X_1 \cap W_k) > \bot_k$ or $\mathrm{Pl}_k(X_2 \cap W_k) > \bot_k$. By the definition of $\bigoplus$ (`L5931–5941`), for any $U, V \in \{X_1, X_2\}$ with at least one $> \bot_m$ on $W_m$, $\mathrm{Pl}_{\bigoplus}(U) \ge \mathrm{Pl}_{\bigoplus}(V) \iff \mathrm{Pl}_m(U \cap W_m) \ge \mathrm{Pl}_m(V \cap W_m)$. Therefore $\mathrm{Pl}_{\bigoplus}(X_1) > \mathrm{Pl}_{\bigoplus}(X_2) \iff \mathrm{Pl}_m(X_1 \cap W_m) > \mathrm{Pl}_m(X_2 \cap W_m) \iff \mathrm{Pl}_{(r, m, i)}(A^m_1) > \mathrm{Pl}_{(r, m, i)}(A^m_2)$.
    - **Subcase 2b: $\mathrm{Pl}_{(r, m, i)}(A^m_1) = \mathrm{Pl}_{(r, m, i)}(A^m_2) = \bot_{(r, m, i)}$** *(only possible when $\mathrm{QUAL} \notin \mathcal{A}$, since otherwise `A3` forces $\mathrm{Pl}_{(r, m, i)}(A^m_\phi) = \bot_{(r, m, i)}$)*. Then in $\mathcal{S}$, $\mathrm{Pl}_{(r, m, i)}(A^m_1) \not> \mathrm{Pl}_{(r, m, i)}(A^m_2)$, so $(\mathcal{S}, r, m) \not\models \phi \Rightarrow_i \psi$. By (4) and (5) applied to both $R_1$ and $R_2$, $\mathrm{Pl}_k(X_1 \cap W_k) = \mathrm{Pl}_k(X_2 \cap W_k) = \bot_k$ for all $k \in [m, \lambda)$. Hence $\mathrm{Pl}_{\bigoplus}(X_1) = \mathrm{Pl}_{\bigoplus}(X_2) = \bot'$, so $\mathrm{Pl}_{\bigoplus}(X_1) \not> \mathrm{Pl}_{\bigoplus}(X_2)$, and $(\mathcal{S}', r^{(\sigma)}, m) \not\models \phi \Rightarrow_i \psi$ as well.

This completes the induction.

### Step 6: Conclusion and Validity Corollary

Setting $f(r) := r^{(0^\omega)}$ (where $0^\omega$ denotes the tuple of all-zero streams in $\Sigma$) gives an injective map $f : \mathcal{R} \to \mathcal{R}'$ satisfying $(\mathcal{S}, r, m) \models \phi \iff (\mathcal{S}', f(r), m) \models \phi$ for all $\phi \in \mathcal{L}^{KCT}$, $r \in \mathcal{R}$, and $m \in \mathbb{N}$.

For the validity corollary (`L4607–4618`): every synchronous system satisfying perfect recall, `PRIOR`, and $\mathcal{A}$ automatically satisfies `CONS` (`L3807`, `L4518`) and coherence (`L4490–4495`), so validity over coherent synchronous systems with perfect recall, `CONS`, and $\mathcal{A}$ implies validity over synchronous systems with perfect recall, `PRIOR`, and $\mathcal{A}$. Conversely, any countermodel $(\mathcal{S}, r, m) \not\models \phi$ in the former class yields the countermodel $(\mathcal{S}', f(r), m) \not\models \phi$ in the latter class. $\square$

---

## Machine Verification (Finite-Horizon Exact Audit)

`verify.py` (zero imports, zero floats, zero `/`, `//`, `**`, `%`) builds the finite-horizon truncation $\mathcal{S}'_T$ over $\mathcal{R} \times (\{0, 1\}^{T+1})^n$ and exhaustively checks synchrony, perfect recall, `PRIOR` (including exact slice-elimination and slice-$m$ isomorphism), `CONS`, coherence, every requested axiom in $\mathcal{A}$, and exact truth-value preservation of nested non-temporally-linear $\mathcal{L}^{KCT}$ formulas on 4 systems spanning all regimes:
1. `rank_ref_flip_1agent` ($\mathcal{A} = \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$, $n=1, T=2$, flipping total rankings at each step, `264` formula evaluations).
2. `nonqual_ref_subcase2b` ($\mathcal{A} = \{\mathrm{NORM}, \mathrm{REF}\}$, **no** `QUAL`, **no** `RANK`, $n=1, T=1$, explicitly triggering Subcase 2b, `84` formula evaluations).
3. `multi_agent_poset_noref` ($\mathcal{A} = \{\mathrm{QUAL}, \mathrm{NORM}\}$, **no** `REF`, **no** `RANK`, $n=2, T=1$, incomparable product poset + $\bot$-plausible run, `240` formula evaluations).
4. `empty_A_nonnorm` ($\mathcal{A} = \emptyset$, **no** `NORM`, empty $\Omega_{(r,1,1)} = \emptyset$, $n=1, T=1$, `24` formula evaluations).

Command and output:
```
.venv/bin/python -B -W error -u targets/friedman-cs0307070-coherence/verify.py
PASS (4 coherent multi-agent/non-QUAL/non-RANK/REF/non-NORM systems verified)
```
AST audit: `IMPORTS: [] FLOATS: [] AST_BAD_OPS: [] AST_BAD_CALLS: []`.
