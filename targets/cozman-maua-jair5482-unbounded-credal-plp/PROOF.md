# Exact Complexity of Unbounded-Arity Probabilistic Logic Programs Under the Credal Semantics

## Definitions & Main Theorems

We follow the exact definitions of Cozman and Mauá (*JAIR* **60** (2017), 221–262, Sections 2.1–2.2 and 6):
- A function-free **probabilistic logic program (PLP)** is a pair $\mathcal{L} = \langle P, PF \rangle$ consisting of a finite normal logic program $P$ (rules $A_0 \mathrel{:\!\!-} A_1, \dots, A_m, \mathrm{not}\, A_{m+1}, \dots, \mathrm{not}\, A_n$ over finite predicates, constants, and logical variables; no bound on predicate arity) and a finite indexed list $PF$ of independent probabilistic fact occurrences $\alpha_i \mathrel{::} A_i$ with rational probabilities $\alpha_i = \mu_i / \nu_i \in [0, 1]$ ($\mu_i, \nu_i \in \mathbb{Z}_{\ge 0}$, $\nu_i \ge 1$, encoded in binary; $A_i$ may contain logical variables and is grounded over all constants in $\mathcal{L}$, and duplicate ground atoms are permitted as independent occurrences, as in *JAIR* **60** Example 6, p. 230).
- Let $\mathrm{HB}$ be the Herbrand base of $\mathcal{L}$ (finite; all ground atoms formed from predicates and constants of $\mathcal{L}$), and let $\mathrm{gr}(P), \mathrm{gr}(PF)$ be the groundings of $P, PF$ over the constants of $\mathcal{L}$ ($\mathrm{gr}(PF)$ treated as an indexed list $(f_1, \dots, f_f)$ of ground fact occurrences).
  **Size bound:** If $|\mathcal{L}| = n \ge 1$, then $\mathcal{L}$ has at most $n$ constants, at most $n$ predicates each of arity $\le n$, and each rule contains at most $n$ logical variables. Thus $|\mathrm{HB}| \le n \cdot n^n \le 2^{p_0(n)}$ and $|\mathrm{gr}(P)| + |\mathrm{gr}(PF)| \le n \cdot n^n \le 2^{p_0(n)}$ where $p_0(n) := (n + 1)^2$.
- A **total choice** $\theta \subseteq \{1, \dots, f\}$ selects a subset of ground probabilistic fact occurrences, with probability $w(\theta) := \prod_{i \in \theta} \alpha_i \prod_{i \notin \theta} (1 - \alpha_i)$, and induces the ground normal logic program $P_\theta := \mathrm{gr}(P) \cup \{A_i : i \in \theta\}$. Let $\Gamma(\theta)$ be the set of Gelfond–Lifschitz stable models of $P_\theta$.
- $\mathcal{L}$ is **consistent** iff $\Gamma(\theta) \ne \emptyset$ for every total choice $\theta \subseteq \{1, \dots, f\}$ (following §3.3.1, pp. 231–232; the alternative variant restricting to choices with $w(\theta) > 0$ — equivalent when $\alpha_i \in (0, 1)$ — is handled identically by the remark in Section 2.1).
- For a consistent PLP $\mathcal{L}$ and query pair $(Q, E)$ (finite conjunctions of ground literals over $\mathrm{HB}$) and rational $\gamma = \mu / \nu \in [0, 1]$ ($\mu, \nu \in \mathbb{Z}_{\ge 0}$, $\nu \ge 1$, $\gcd(\mu, \nu) = 1$):
  $$\underline{P}(Q \cap E) := \sum_{\theta : \forall \omega \in \Gamma(\theta),\, \omega \models Q \cap E} w(\theta), \qquad \overline{P}(Q \cap E) := \sum_{\theta : \exists \omega \in \Gamma(\theta),\, \omega \models Q \cap E} w(\theta),$$
  $$\underline{P}(Q \mid E) := \frac{\underline{P}(Q \cap E)}{\underline{P}(Q \cap E) + \overline{P}(\neg Q \cap E)}, \qquad \overline{P}(Q \mid E) := \frac{\overline{P}(Q \cap E)}{\overline{P}(Q \cap E) + \underline{P}(\neg Q \cap E)}$$
  (following §4 Expressions (6)–(7), p. 237, and §6, pp. 248–249: for $\underline{P}(Q \mid E) > \gamma$, when the denominator $\underline{P}(Q \cap E) + \overline{P}(\neg Q \cap E) = 0$, return `NO` if $\overline{P}(Q \cap E) = 0$ [so $\overline{P}(E) = 0$ and $\underline{P}(Q \mid E)$ is undefined], and if $\overline{P}(Q \cap E) > 0$ with $\overline{P}(\neg Q \cap E) = 0$ then $\underline{P}(Q \mid E) = 1$ so return `YES` iff $\gamma < 1$; for $\overline{P}(Q \mid E) > \gamma$, when $\overline{P}(Q \cap E) + \underline{P}(\neg Q \cap E) = 0$, return `NO` if $\overline{P}(\neg Q \cap E) > 0$ [so $\overline{P}(Q \mid E) = 0$] or if $\overline{P}(Q \cap E) = 0$, while if $\overline{P}(Q \cap E) > 0$ and $\underline{P}(\neg Q \cap E) = 0$ then $\overline{P}(Q \mid E) = 1$ so return `YES` iff $\gamma < 1$).

To state the exact single-exponential complexity classes with zero ambiguity between weak and strong exponential oracle tiers, define:
1. $\Pi_2^{\mathsf{EXP}}$: $L \in \Pi_2^{\mathsf{EXP}}$ iff there exist a polynomial $p$ and a deterministic Turing machine $V$ running in time $2^{O(p(|x|))}$ such that
   $$x \in L \iff \forall w_1 \in \{0, 1\}^{2^{p(|x|)}}\; \exists w_2 \in \{0, 1\}^{2^{p(|x|)}}\; V(x, w_1, w_2) = 1.$$
2. $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$: $L \in \mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ iff there exist a polynomial $p$ and a deterministic Turing machine $V$ running in time $2^{O(p(|x|))}$ such that
   $$x \in L \iff \bigl|\{w_1 \in \{0, 1\}^{2^{p(|x|)}} : \exists w_2 \in \{0, 1\}^{2^{p(|x|)}}\; V(x, w_1, w_2) = 1\}\bigr| > 2^{2^{p(|x|)} - 1}.$$
3. $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$: $L \in \mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ iff there exist a polynomial $p$ and a deterministic Turing machine $V$ running in time $2^{O(p(|x|))}$ such that
   $$x \in L \iff \bigl|\{w_1 \in \{0, 1\}^{2^{p(|x|)}} : \forall w_2 \in \{0, 1\}^{2^{p(|x|)}}\; V(x, w_1, w_2) = 1\}\bigr| > 2^{2^{p(|x|)} - 1}.$$

*(Note: $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ and $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ are the exact exponential-time padded analogues of $\mathsf{C} \cdot \mathsf{NP}$ and $\mathsf{C} \cdot \mathsf{coNP}$, i.e., **positive** one-query-per-path $\mathsf{PEXP}^{\mathsf{NP}[1+]}$ — each computation path makes at most one $\mathsf{NP}$ oracle query of length $2^{O(p(|x|))}$ and accepts iff the query answers `YES`, never negating the oracle answer — and **positive** one-query-per-path $\mathsf{PEXP}^{\mathsf{coNP}[1+]} = \mathsf{PEXP}^{\mathsf{NP}[1-]}$, respectively. Both are exact complements of each other: if $L \in \mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ via $(p, V)$, then $x \notin L \iff c := |\{w_1 \in \{0,1\}^{2^p} : \forall w_2,\, \neg V(x, w_1, w_2) = 1\}| \ge 2^{2^p - 1}$; letting $p' = p + 1$ and accepting $z \in [2^{2^p}, 2^{2^p} + 2^{2^p - 1}]$ unconditionally gives count $c + 2^{2^p - 1} + 1 > 2^{2^p} \iff c \ge 2^{2^p - 1}$, placing $\overline{L} \in \mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ (and symmetrically for the converse). Both lie inside unrestricted one-query-per-path $\mathsf{PEXP}^{\mathsf{NP}[1]} = \mathsf{coPEXP}^{\mathsf{NP}[1]} = \mathsf{PEXP}^{\mathsf{NP}}$ [which equals full adaptive $\mathsf{PEXP}^{\mathsf{NP}}$ via Abel summation on the lexicographically maximal existentially verifiable answer vector]. We deliberately avoid writing $\mathsf{PEXP}^{\mathsf{NEXP}}$ or $\mathsf{coNEXP}^{\mathsf{NEXP}}$, because under standard oracle-length accounting those allow doubly exponential oracle time $2^{2^{\mathrm{poly}(|x|)}}$.)*

**Main Results (all under deterministic polynomial-time many-one reductions):**
- **Theorem 1.** Consistency checking for unbounded-arity PLPs under the credal semantics is **$\Pi_2^{\mathsf{EXP}}$-complete**.
- **Theorem 2.** Upper-probability inference ($\overline{P}(Q \mid E) > \gamma$) for consistent unbounded-arity PLPs under the credal semantics is **$\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$-complete**.
- **Theorem 3.** Lower-probability inference ($\underline{P}(Q \mid E) > \gamma$) for consistent unbounded-arity PLPs under the credal semantics is **$\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$-complete**.

---

## 1. Stable-Model Verification Lemma

**Lemma 1.1.** Given an unbounded-arity PLP $\mathcal{L} = \langle P, PF \rangle$ of size $n$, a total choice $\theta \subseteq \{1, \dots, f\}$, and a subset $\omega \subseteq \mathrm{HB}$ (encoded as bit-vectors of length $2^{O(p_0(n))}$), deciding whether $\omega \in \Gamma(\theta)$ (and evaluating the events $Q \cap E$ and $\neg Q \cap E$, i.e. $(\neg(\omega \models Q)) \land (\omega \models E)$, for query conjunctions $Q, E$ of total size $\le n$) takes deterministic time $2^{O(p_0(n))}$ (i.e., polynomial in $|\mathrm{gr}(P)| + |\mathrm{gr}(PF)|$).

*Proof.* Enumerate $\mathrm{gr}(P)$ and $\mathrm{gr}(PF)$ in time polynomial in $|\mathrm{gr}(P)| + |\mathrm{gr}(PF)| = 2^{O(p_0(n))}$. Construct the Gelfond–Lifschitz reduct $P_\theta^\omega$ by keeping all facts $\{A_i : i \in \theta\}$ and all ground rules $A_0 \mathrel{:\!\!-} A_1, \dots, A_m, \mathrm{not}\, A_{m+1}, \dots, \mathrm{not}\, A_k \in \mathrm{gr}(P)$ with $\{A_{m+1}, \dots, A_k\} \cap \omega = \emptyset$, deleting their negative subgoals. Compute the least model $\mathrm{lfp}(T_{P_\theta^\omega})$ of the resulting definite ground program by at most $|\mathrm{HB}|$ fixpoint passes over $P_\theta^\omega$ (polynomial time in $|\mathrm{gr}(P)| + |\mathrm{gr}(PF)|$). Then $\omega \in \Gamma(\theta) \iff \mathrm{lfp}(T_{P_\theta^\omega}) = \omega$. Evaluating $\omega \models Q$ and $\omega \models E$ inspects $|Q| + |E| \le n$ ground atoms, so both $Q \cap E$ and $\neg Q \cap E$ are evaluated in $O(n)$ time. $\square$

---

## 2. Membership Proofs

Let $n = |\langle \mathcal{L}, Q, E, \gamma \rangle|$ (for Theorem 1, $n = |\mathcal{L}|$). Fix a polynomial $p_0(n)$ such that $|\mathrm{HB}|, |\mathrm{gr}(P)|, |\mathrm{gr}(PF)| \le 2^{p_0(n)}$, and let $f := |\mathrm{gr}(PF)| \le 2^{p_0(n)}$. Enumerate the indexed list of ground probabilistic fact occurrences $\mathrm{gr}(PF) = (f_1, \dots, f_f)$ with atoms $A_i$ and rational probabilities $\alpha_i = \mu_i / \nu_i$ ($\nu_i \ge 1$, bit-length $\le n$, so $\nu_i \le 2^n$; duplicate atoms retain distinct indices $i$ as independent factors). Set $N := \prod_{i=1}^f \nu_i$ (taking $N = 1$ if $f = 0$) and $p_1(n) := p_0(n) + n$; then $\log_2 N \le n f \le n \cdot 2^{p_0(n)} \le 2^{p_1(n)}$ for all $n \ge 1$.

Every integer $r \in \{0, \dots, N - 1\}$ decodes uniquely in mixed radix $(\nu_1, \dots, \nu_f)$ (time polynomial in $f \cdot n = 2^{O(p_1(n))}$) into digits $(d_1, \dots, d_f)$ with $0 \le d_i < \nu_i$. Define the total choice
$$\theta(r) := \{i \in \{1, \dots, f\} : d_i < \mu_i\}.$$
Then for every total choice $\theta \subseteq \{1, \dots, f\}$,
$$\frac{|\{r \in \{0, \dots, N - 1\} : \theta(r) = \theta\}|}{N} = \frac{\prod_{i \in \theta} \mu_i \prod_{j \notin \theta} (\nu_j - \mu_j)}{\prod_{i=1}^f \nu_i} = w(\theta),$$
and in particular $w(\theta) > 0 \iff \exists r \in \{0, \dots, N - 1\},\, \theta(r) = \theta$.

### 2.1. Membership in Theorem 1 ($\Pi_2^{\mathsf{EXP}}$)

Pad $w_1 \in \{0, 1\}^{2^{p_1(n)}}$ to encode a bit-vector $\theta \subseteq \{1, \dots, f\}$ (taking the first $f$ bits) and $w_2 \in \{0, 1\}^{2^{p_1(n)}}$ to encode $\omega \subseteq \mathrm{HB}$ (taking the first $|\mathrm{HB}|$ bits). Define $V_1(\mathcal{L}, w_1, w_2) = 1$ iff $\omega \in \Gamma(\theta)$ (checked in time $2^{O(p_1(n))}$ by Lemma 1.1). Then
$$\mathcal{L} \text{ is consistent} \iff \forall w_1 \in \{0, 1\}^{2^{p_1(n)}}\; \exists w_2 \in \{0, 1\}^{2^{p_1(n)}}\; V_1(\mathcal{L}, w_1, w_2) = 1.$$
Hence consistency checking is in $\Pi_2^{\mathsf{EXP}}$. $\square$

*(Remark: Under the alternative variant requiring $\Gamma(\theta) \ne \emptyset$ only for positive-weight choices $\theta$ with $w(\theta) > 0$, decode $w_1$ as an integer $r$ in mixed radix $(\nu_1, \dots, \nu_f)$ and set $V_1 = 1$ iff $r \ge N$ or $\omega \in \Gamma(\theta(r))$; the proof is identical.)*

### 2.2. Membership in Theorem 2 ($\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$)

Given consistent $\mathcal{L}$, $(Q, E)$, and $\gamma = \mu / \nu \in [0, 1]$ ($\nu \ge 1$, $\mu \le \nu$, bit-length $\le n$, so $\nu \le 2^n$), examine the strict inequality
$$(\nu - \mu)\,\overline{P}(Q \cap E) \;>\; \mu\,\underline{P}(\neg Q \cap E). \tag{1}$$
Check all four cases:
1. $\overline{P}(Q \cap E) = 0$ and $\underline{P}(\neg Q \cap E) = 0$: (1) is $0 > 0$ (`NO`), matching the $P(E) = 0$ convention.
2. $\overline{P}(Q \cap E) > 0$ and $\underline{P}(\neg Q \cap E) = 0$: (1) holds iff $\mu < \nu$ (i.e., $\gamma < 1$), matching p. 249 (`YES` for $\gamma < 1$, `NO` for $\gamma = 1$).
3. $\overline{P}(Q \cap E) = 0$ and $\underline{P}(\neg Q \cap E) > 0$: (1) is $0 > \mu\,\underline{P}(\neg Q \cap E)$ (`NO`), matching $\overline{P}(Q \mid E) = 0 \le \gamma$.
4. Both positive: (1) is equivalent to $\frac{\overline{P}(Q \cap E)}{\overline{P}(Q \cap E) + \underline{P}(\neg Q \cap E)} > \frac{\mu}{\nu} = \gamma$.

Because $\mathcal{L}$ is consistent, $\Gamma(\theta) \ne \emptyset$ for every $\theta$ with $w(\theta) > 0$, so
$$\underline{P}(\neg Q \cap E) = 1 - \frac{1}{N} \sum_{r=0}^{N-1} \mathbf{1}\bigl[\exists \omega \in \Gamma(\theta(r)),\; \omega \not\models \neg Q \cap E\bigr].$$
Substituting into (1) and multiplying by $N$ gives the exact equivalent integer inequality:
$$S_{\mathrm{up}} := \sum_{r=0}^{N-1} \Bigl((\nu - \mu)\,\mathbf{1}\bigl[\exists \omega \in \Gamma(\theta(r)),\; \omega \models Q \cap E\bigr] + \mu\,\mathbf{1}\bigl[\exists \omega \in \Gamma(\theta(r)),\; \omega \not\models \neg Q \cap E\bigr]\Bigr) \;>\; \mu N. \tag{2}$$

Set $L := \lceil \log_2(2 \nu N) \rceil + 1$ and $p_2(n) := p_1(n) + 2$; then $L \le 2^{p_1(n)} + n + 3 \le 2^{p_2(n)}$ for all $n \ge 1$, and $2^{L - 1} \ge 2 \nu N$. Set
$$D_{\mathrm{up}} := 2^{L - 1} - \mu N.$$
Observe $D_{\mathrm{up}} \ge 2\nu N - \nu N = \nu N \ge 1$ and $\nu N + D_{\mathrm{up}} = 2^{L - 1} + (\nu - \mu) N \le 2^{L - 1} + \nu N < 2^{L - 1} + 2^{L - 1} = 2^L$.

Encode $w_1 \in \{0, 1\}^{2^{p_2(n)}}$ by taking its first $L$ bits as an integer $z \in \{0, \dots, 2^L - 1\}$ (note $2^{2^{p_2(n)} - L}$ copies of every $z$ cancel identically across both sides of the threshold!), and encode $w_2 \in \{0, 1\}^{2^{p_2(n)}}$ as $\omega \subseteq \mathrm{HB}$. Define the deterministic $2^{O(p_2(n))}$-time verifier $V_{\mathrm{up}}(x, w_1, w_2)$:
- If $0 \le z < \nu N$: write $z = r \nu + b$ with $0 \le r < N$ and $0 \le b < \nu$; decode $\theta(r)$ and check (via Lemma 1.1) that $\omega \in \Gamma(\theta(r))$ and that $\omega \models Q \cap E$ (if $b < \nu - \mu$) or $\omega \not\models \neg Q \cap E$ (if $b \ge \nu - \mu$).
- If $\nu N \le z < \nu N + D_{\mathrm{up}}$: output $1$ unconditionally.
- If $\nu N + D_{\mathrm{up}} \le z < 2^L$: output $0$ unconditionally.

Then $|\{z \in \{0, \dots, 2^L - 1\} : \exists w_2,\, V_{\mathrm{up}} = 1\}| = S_{\mathrm{up}} + D_{\mathrm{up}}$, and
$$S_{\mathrm{up}} + D_{\mathrm{up}} > 2^{L - 1} \iff S_{\mathrm{up}} > \mu N \iff \overline{P}(Q \mid E) > \gamma.$$
Thus upper-probability inference is in $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$. $\square$

### 2.3. Membership in Theorem 3 ($\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$)

By Expression (6) (p. 237) and p. 249 of *JAIR* **60**, $\underline{P}(Q \mid E) > \gamma$ is equivalent to:
- if $\underline{P}(Q \cap E) + \overline{P}(\neg Q \cap E) > 0$: $(\nu - \mu)\,\underline{P}(Q \cap E) > \mu\,\overline{P}(\neg Q \cap E)$;
- if $\underline{P}(Q \cap E) = 0$ and $\overline{P}(\neg Q \cap E) = 0$: $\overline{P}(Q \cap E) > 0$ **and** $\mu < \nu$ (i.e., $\gamma < 1$).

*(Note that when $\underline{P}(Q \cap E) = \overline{P}(\neg Q \cap E) = 0 < \overline{P}(Q \cap E)$ and $\gamma < 1$, the inequality $(\nu - \mu)\underline{P}(Q \cap E) > \mu\overline{P}(\neg Q \cap E)$ reduces to $0 > 0$ and fails, whereas $\underline{P}(Q \mid E) = 1 > \gamma$ holds.)*

To fold this edge case directly into a single $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ machine with zero oracle pre-checks, first rewrite $(\nu - \mu) N \underline{P}(Q \cap E) + \mu N (1 - \overline{P}(\neg Q \cap E))$ in terms of universal quantifiers $\forall \omega$:
$$S_{\mathrm{lo}} := \sum_{r=0}^{N-1} \Bigl((\nu - \mu)\,\mathbf{1}\bigl[\forall \omega \in \Gamma(\theta(r)),\; \omega \models Q \cap E\bigr] + \mu\,\mathbf{1}\bigl[\forall \omega \in \Gamma(\theta(r)),\; \omega \not\models \neg Q \cap E\bigr]\Bigr), \tag{3}$$
so $S_{\mathrm{lo}} - \mu N = (\nu - \mu) N \underline{P}(Q \cap E) - \mu N \overline{P}(\neg Q \cap E) \in \mathbb{Z}$. Next set $M := N \cdot 2^{|\mathrm{HB}|} + 1$ (so $\log_2 M \le \log_2 N + |\mathrm{HB}| + 1 = 2^{O(p_1(n))}$) and define the $\Pi$-quantified tie-breaker count
$$T_{\mathrm{edge}} := \Bigl|\Bigl\{(r, \omega) \in \{0, \dots, N-1\} \times 2^{\mathrm{HB}} : \forall (r', \omega') \in \{0, \dots, N-1\} \times 2^{\mathrm{HB}},\; \bigl[\omega \in \Gamma(\theta(r)) \land \omega \models Q \cap E\bigr] \land \bigl[\omega' \in \Gamma(\theta(r')) \implies \omega' \not\models \neg Q \cap E\bigr]\Bigr\}\Bigr|.$$
Notice that $T_{\mathrm{edge}} = 0$ whenever $\overline{P}(\neg Q \cap E) > 0$ or $\overline{P}(Q \cap E) = 0$, and $1 \le T_{\mathrm{edge}} \le N \cdot 2^{|\mathrm{HB}|} = M - 1$ whenever $\overline{P}(\neg Q \cap E) = 0$ and $\overline{P}(Q \cap E) > 0$. Therefore, across **all** cases (including $\gamma = 1$, $\overline{P}(E) = 0$, and $\underline{P}(Q \cap E) = \overline{P}(\neg Q \cap E) = 0 < \overline{P}(Q \cap E)$):
$$\underline{P}(Q \mid E) > \gamma \;\Longleftrightarrow\; M \cdot S_{\mathrm{lo}} + \mathbf{1}[\mu < \nu] \cdot T_{\mathrm{edge}} \;>\; M \cdot \mu N. \tag{4}$$
Indeed:
- If $S_{\mathrm{lo}} > \mu N$ (hence $S_{\mathrm{lo}} \ge \mu N + 1$), the LHS is $\ge M(\mu N + 1) > M\mu N$ (`YES`).
- If $S_{\mathrm{lo}} < \mu N$, then $\overline{P}(\neg Q \cap E) > 0$, so $T_{\mathrm{edge}} = 0$ and the LHS is $< M\mu N$ (`NO`).
- If $S_{\mathrm{lo}} = \mu N$: when $\overline{P}(\neg Q \cap E) > 0$, $T_{\mathrm{edge}} = 0$ (`NO`); when $\overline{P}(\neg Q \cap E) = 0$ and $\underline{P}(Q \cap E) > 0$, we must have $\mu = \nu$ so $\mathbf{1}[\mu < \nu] = 0$ (`NO`); and when $\underline{P}(Q \cap E) = \overline{P}(\neg Q \cap E) = 0$, the LHS exceeds $M\mu N$ iff $\mu < \nu$ and $T_{\mathrm{edge}} \ge 1$, i.e., iff $\gamma < 1$ and $\overline{P}(Q \cap E) > 0$.

Set $L := \lceil \log_2(2 M (\nu N + 1)) \rceil + 1$ and $p_3(n) := p_1(n) + 3$. Since $2 M (\nu N + 1) \le 2^{2 \cdot 2^{p_1(n)} + 2^{p_0(n)} + n + 4} \le 2^{2^{p_3(n)} - 1}$ for all $n \ge 1$ (as $p_1(n) = (n+1)^2 + n \ge 5$), we have $L \le 2^{p_3(n)}$ and $2^{L - 1} \ge 2 M (\nu N + 1)$. Set $D_{\mathrm{lo}} := 2^{L - 1} - M \mu N \ge M(\nu N + 2) \ge 1$, and note
$$M \nu N + (M - 1) + D_{\mathrm{lo}} = 2^{L - 1} + M(\nu - \mu)N + M - 1 \le 2^{L - 1} + M(\nu N + 1) - 1 < 2^L.$$

Encode $w_1 \in \{0, 1\}^{2^{p_3(n)}}$ by taking its first $L$ bits as $z \in \{0, \dots, 2^L - 1\}$ (copies cancel across the threshold). Define the deterministic $2^{O(p_3(n))}$-time verifier $V_{\mathrm{lo}}(x, w_1, w_2)$:
- If $0 \le z < M \nu N$: write $z = (r \nu + b) M + c$ ($0 \le r < N$, $0 \le b < \nu$, $0 \le c < M$), decode $\omega \subseteq \mathrm{HB}$ from the first $|\mathrm{HB}|$ bits of $w_2$, and output $1$ iff $\omega \notin \Gamma(\theta(r))$, or ($\omega \models Q \cap E$ if $b < \nu - \mu$, resp. $\omega \not\models \neg Q \cap E$ if $b \ge \nu - \mu$).
- If $M \nu N \le z < M \nu N + (M - 1)$ (where $M - 1 = N \cdot 2^{|\mathrm{HB}|}$): if $\mu = \nu$, output $0$; otherwise write $z - M \nu N = r \cdot 2^{|\mathrm{HB}|} + \mathrm{code}(\omega)$ ($0 \le r < N$, $\omega \subseteq \mathrm{HB}$), decode $(r', \omega')$ from the first $\lceil \log_2 N \rceil + |\mathrm{HB}|$ bits of $w_2$, and output $1$ iff $[\omega \in \Gamma(\theta(r)) \land \omega \models Q \cap E]$ and $[r' \ge N \lor \omega' \notin \Gamma(\theta(r')) \lor \omega' \not\models \neg Q \cap E]$.
- If $M \nu N + (M - 1) \le z < M \nu N + (M - 1) + D_{\mathrm{lo}}$: output $1$ unconditionally.
- Otherwise: output $0$ unconditionally.

Then $|\{z \in \{0, \dots, 2^L - 1\} : \forall w_2,\, V_{\mathrm{lo}}(x, w_1, w_2) = 1\}| = M S_{\mathrm{lo}} + \mathbf{1}[\mu < \nu] T_{\mathrm{edge}} + D_{\mathrm{lo}} > 2^{L - 1} \iff M S_{\mathrm{lo}} + \mathbf{1}[\mu < \nu] T_{\mathrm{edge}} > M \mu N \iff \underline{P}(Q \mid E) > \gamma$. Thus lower-probability inference is in $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$. $\square$

---

## 3. Self-Contained Exponential-Time Verifier Encoding (Hardness)

Let $p$ be a polynomial and $V = (Q_{\mathrm{TM}}, \{0, 1\}, \Gamma_{\mathrm{TM}}, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ be a deterministic single-tape Turing machine running in time at most $2^{q(n)} - 1$ on inputs $(x, w_1, w_2)$ with $|x| = n$ and $w_1, w_2 \in \{0, 1\}^{2^{p(n)}}$ (where $q$ is a polynomial satisfying $q(n) \ge p(n) + 2$ and $2^{p(n)} \ge \max(n, 1)$). Assume without loss of generality that $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ stay put ($\delta(s, a) = (s, a, 0)$ for $s \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$), that $V$ expects $x$ in cells $[0, |x| - 1]$, $w_1$ in cells $[2^{p(n)}, 2^{p(n)+1} - 1]$, $w_2$ in cells $[2^{p(n)+1}, 2^{p(n)+1} + 2^{p(n)} - 1]$, and blank $\sqcup \in \Gamma_{\mathrm{TM}} \setminus \{0, 1\}$ in all other cells, and that $V$ never attempts to move left from cell $0$ or right past cell $2^{q(n)} - 1$.

Write $p := p(n)$ and $q := q(n)$. Over the two-element constant domain $\{0, 1\}$, construct the following unbounded-arity PLP $\mathcal{L}_V(x) = \langle P_V(x), PF_V \rangle$ of size $O((n + q + |Q_{\mathrm{TM}}||\Gamma_{\mathrm{TM}}|) \cdot q)$ (polynomial in $n$, deterministic polynomial-time constructible!):

1. **Bit-vector successor** (`succ` of arity $2q$, MSB-first): for each $k \in \{1, \dots, q\}$, add the single fact
   $$\mathrm{succ}(X_1, \dots, X_{k-1}, 0, \underbrace{1, \dots, 1}_{q-k},\; X_1, \dots, X_{k-1}, 1, \underbrace{0, \dots, 0}_{q-k}).$$
   *Exactness:* Every ground tuple $a \in \{0, 1\}^q$ representing an integer $< 2^q - 1$ has a unique rightmost $0$ at some position $k \in \{1, \dots, q\}$, followed by $q - k$ ones; flipping position $k$ to $1$ and positions $k+1, \dots, q$ to $0$ yields $a + 1$. Thus $\mathrm{succ}(a, b)$ holds iff $\mathrm{val}(b) = \mathrm{val}(a) + 1$ (no wraparound at $2^q - 1$).

2. **Probabilistic facts for $w_1$** (`theta` of arity $p$):
   $$0.5 \mathrel{::} \mathrm{theta}(U_1, \dots, U_p).$$
   Groundings correspond bijectively to $w_1 \in \{0, 1\}^{2^p}$, each with exact probability $w(\theta) = 2^{-2^p} > 0$.

3. **Stable-model choice layer for $w_2$** (`omega`, `nomega` of arity $p$):
   $$\mathrm{omega}(\mathbf{U}) \mathrel{:\!\!-} \mathrm{not}\, \mathrm{nomega}(\mathbf{U}). \qquad \mathrm{nomega}(\mathbf{U}) \mathrel{:\!\!-} \mathrm{not}\, \mathrm{omega}(\mathbf{U}).$$
   Every subset $\omega \subseteq \{0, 1\}^p$ yields a unique stable model of these $2 \cdot 2^p$ ground rules, giving an exact bijection with $w_2 \in \{0, 1\}^{2^p}$.

4. **Initial configuration at $T = 0^q$** (using predicates `sym_a(T, I)` for $a \in \Gamma_{\mathrm{TM}}$, `head(T, I)`, `state_s(T)` for $s \in Q_{\mathrm{TM}}$, all with $T, I \in \{0, 1\}^q$):
   - Input $x$ at cells $[0, n - 1]$: for each $j \in \{0, \dots, n - 1\}$, write $\mathrm{bits}_p(j) \in \{0, 1\}^p$ and add the fact $\mathrm{sym}_{x_j}(0^q, 0^{q-p}, \mathrm{bits}_p(j))$.
   - Padding blanks at cells $[n, 2^p - 1]$: let $(b_1, \dots, b_p) = \mathrm{bits}_p(n)$; for each $k \in \{1, \dots, p\}$ with $b_k = 1$, add the fact $\mathrm{lt\_x}(b_1, \dots, b_{k-1}, 0, U_{k+1}, \dots, U_p)$. Then $\mathrm{lt\_x}(\mathbf{U})$ holds iff $\mathrm{val}(\mathbf{U}) < n$. Add $\mathrm{sym}_\sqcup(0^q, 0^{q-p}, \mathbf{U}) \mathrel{:\!\!-} \mathrm{not}\, \mathrm{lt\_x}(\mathbf{U})$.
     *(If $n = 2^p$, $\mathrm{lt\_x}$ covers all of $\{0, 1\}^p$ via the rule $\mathrm{lt\_x}(\mathbf{U}).$ — no missing blanks!)*
   - $w_1$ at cells $[2^p, 2^{p+1} - 1]$ (prefix $0^{q-p-1} 1$):
     $$\mathrm{sym}_1(0^q, 0^{q-p-1}, 1, \mathbf{U}) \mathrel{:\!\!-} \mathrm{theta}(\mathbf{U}). \qquad \mathrm{sym}_0(0^q, 0^{q-p-1}, 1, \mathbf{U}) \mathrel{:\!\!-} \mathrm{not}\, \mathrm{theta}(\mathbf{U}).$$
   - $w_2$ at cells $[2^{p+1}, 2^{p+1} + 2^p - 1]$ (prefix $0^{q-p-2} 1 0$):
     $$\mathrm{sym}_1(0^q, 0^{q-p-2}, 1, 0, \mathbf{U}) \mathrel{:\!\!-} \mathrm{omega}(\mathbf{U}). \qquad \mathrm{sym}_0(0^q, 0^{q-p-2}, 1, 0, \mathbf{U}) \mathrel{:\!\!-} \mathrm{not}\, \mathrm{omega}(\mathbf{U}).$$
   - Blanks at all remaining cells ($i \ge 2^{p+1} + 2^p$): add the three facts
     $$\mathrm{in\_used}(0^{q-p}, \mathbf{U}). \qquad \mathrm{in\_used}(0^{q-p-1}, 1, \mathbf{U}). \qquad \mathrm{in\_used}(0^{q-p-2}, 1, 0, \mathbf{U}).$$
     and the rule $\mathrm{sym}_\sqcup(0^q, \mathbf{I}) \mathrel{:\!\!-} \mathrm{not}\, \mathrm{in\_used}(\mathbf{I})$.
   - Head and state at $T = 0^q$: $\mathrm{head}(0^q, 0^q).$ and $\mathrm{state}_{q_0}(0^q).$

   Check partition of $[0, 2^q - 1]$: because $q \ge p + 2$, the three prefixes $0^{q-p}$, $0^{q-p-1} 1$, and $0^{q-p-2} 1 0$ are pairwise disjoint and identify exactly $[0, 2^p - 1]$, $[2^p, 2^{p+1} - 1]$, and $[2^{p+1}, 2^{p+1} + 2^p - 1]$; $\mathrm{in\_used}$'s complement covers exactly $[2^{p+1} + 2^p, 2^q - 1]$. Every cell at $T = 0^q$ receives **exactly one** symbol in $\Gamma_{\mathrm{TM}}$.

5. **Deterministic transition and frame rules** (for every $s \in Q_{\mathrm{TM}}$ and $a \in \Gamma_{\mathrm{TM}}$, letting $\delta(s, a) = (s', b, d)$ with $d \in \{-1, 0, +1\}$):
   - $\mathrm{state}_{s'}(\mathbf{T}') \mathrel{:\!\!-} \mathrm{succ}(\mathbf{T}, \mathbf{T}'),\, \mathrm{state}_s(\mathbf{T}),\, \mathrm{head}(\mathbf{T}, \mathbf{I}),\, \mathrm{sym}_a(\mathbf{T}, \mathbf{I}).$
   - $\mathrm{sym}_b(\mathbf{T}', \mathbf{I}) \mathrel{:\!\!-} \mathrm{succ}(\mathbf{T}, \mathbf{T}'),\, \mathrm{state}_s(\mathbf{T}),\, \mathrm{head}(\mathbf{T}, \mathbf{I}),\, \mathrm{sym}_a(\mathbf{T}, \mathbf{I}).$
   - If $d = +1$: $\mathrm{head}(\mathbf{T}', \mathbf{I}') \mathrel{:\!\!-} \mathrm{succ}(\mathbf{T}, \mathbf{T}'),\, \mathrm{succ}(\mathbf{I}, \mathbf{I}'),\, \mathrm{state}_s(\mathbf{T}),\, \mathrm{head}(\mathbf{T}, \mathbf{I}),\, \mathrm{sym}_a(\mathbf{T}, \mathbf{I}).$
   - If $d = -1$: $\mathrm{head}(\mathbf{T}', \mathbf{I}') \mathrel{:\!\!-} \mathrm{succ}(\mathbf{T}, \mathbf{T}'),\, \mathrm{succ}(\mathbf{I}', \mathbf{I}),\, \mathrm{state}_s(\mathbf{T}),\, \mathrm{head}(\mathbf{T}, \mathbf{I}),\, \mathrm{sym}_a(\mathbf{T}, \mathbf{I}).$
   - If $d = 0$: $\mathrm{head}(\mathbf{T}', \mathbf{I}) \mathrel{:\!\!-} \mathrm{succ}(\mathbf{T}, \mathbf{T}'),\, \mathrm{state}_s(\mathbf{T}),\, \mathrm{head}(\mathbf{T}, \mathbf{I}),\, \mathrm{sym}_a(\mathbf{T}, \mathbf{I}).$
   - Frame rules (for every $c \in \Gamma_{\mathrm{TM}}$): $\mathrm{sym}_c(\mathbf{T}', \mathbf{I}) \mathrel{:\!\!-} \mathrm{succ}(\mathbf{T}, \mathbf{T}'),\, \mathrm{sym}_c(\mathbf{T}, \mathbf{I}),\, \mathrm{not}\, \mathrm{head}(\mathbf{T}, \mathbf{I}).$

6. **Accept detector:** $\mathrm{accept} \mathrel{:\!\!-} \mathrm{state}_{q_{\mathrm{acc}}}(\mathbf{T}).$

**Lemma 3.1 (Exact stable-model bijection).** For every total choice $\theta$ encoding $w_1 \in \{0, 1\}^{2^p}$, the stable models $\Gamma(\theta)$ of $\mathcal{L}_V(x)$ under $\theta$ are in exact bijection with $w_2 \in \{0, 1\}^{2^p}$ (via $\omega \leftrightarrow w_2$). Moreover, for each $w_2$, the corresponding unique stable model $M(w_1, w_2)$ simulates the deterministic computation of $V(x, w_1, w_2)$ step by step for $t = 0, \dots, 2^q - 1$, and satisfies
$$\mathrm{accept} \in M(w_1, w_2) \iff V(x, w_1, w_2) = 1.$$

*Proof.* Every negative literal outside $\{\mathrm{omega}, \mathrm{nomega}\}$ refers either to a stratum-$0$ predicate (`theta`, `lt_x`, `in_used`) or to `head(T, I)` in the body of `sym_c(T', I)` with $\mathrm{val}(\mathbf{T}') = \mathrm{val}(\mathbf{T}) + 1$. Thus, conditioned on any choice of $(\theta, \omega)$, the remaining grounded program is strictly acyclic (layered by $\mathrm{val}(\mathbf{T}) = 0, 1, \dots, 2^q - 1$, with `accept` at the top layer), and therefore admits a unique stable model $M(w_1, w_2)$ matching the unique inductive trace of $V(x, w_1, w_2)$ (by induction on $t = 0, \dots, 2^q - 1$, at each step exactly one `state_s(T)`, exactly one `head(T, I)`, and exactly one `sym_a(T, I)` per cell $I$ hold). Since $q_{\mathrm{acc}}$ loops indefinitely and $V$ terminates within $2^q - 1$ steps, $\mathrm{accept} \in M(w_1, w_2) \iff V(x, w_1, w_2) = 1$. $\square$

### 3.1. Hardness of Theorem 1 ($\Pi_2^{\mathsf{EXP}}$-Hardness)

Given any $L \in \Pi_2^{\mathsf{EXP}}$ witnessed by $(p, V)$, construct $\mathcal{L}_V(x)$ and add the single rule
$$\mathrm{clash} \mathrel{:\!\!-} \mathrm{not}\, \mathrm{clash},\; \mathrm{not}\, \mathrm{accept}.$$
For any fixed $(\theta, \omega)$ (where $\mathrm{accept}$ is stratified strictly below $\mathrm{clash}$), the rule $\mathrm{clash} \mathrel{:\!\!-} \mathrm{not}\, \mathrm{clash}, \mathrm{not}\, \mathrm{accept}$ eliminates $M(w_1, w_2)$ from the stable models iff $\mathrm{accept} \notin M(w_1, w_2)$, and has no effect (leaving $\mathrm{clash}$ false) iff $\mathrm{accept} \in M(w_1, w_2)$. Thus for every $w_1 \in \{0, 1\}^{2^p}$, $\Gamma(\theta(w_1)) \ne \emptyset \iff \exists w_2 \in \{0, 1\}^{2^p},\, V(x, w_1, w_2) = 1$. Since $w(\theta(w_1)) = 2^{-2^p} > 0$ for every $w_1$, the resulting PLP is consistent iff $\forall w_1 \exists w_2\, V(x, w_1, w_2) = 1 \iff x \in L$. $\square$

### 3.2. Hardness of Theorem 2 ($\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$-Hardness)

Given any $L \in \mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ witnessed by $(p, V)$, construct $\mathcal{L}_V(x)$ (with **no** `clash` rule), set $Q := \{\mathrm{accept} = \mathrm{true}\}$, $E := \emptyset$, and $\gamma := 1/2$. By Lemma 3.1, $\mathcal{L}_V(x)$ is consistent (every $\theta$ has $2^{2^p} \ge 1$ stable models), and
$$\overline{P}(Q \mid E) = \overline{P}(\mathrm{accept} = \mathrm{true}) = \frac{1}{2^{2^p}} \bigl|\{w_1 \in \{0, 1\}^{2^p} : \exists w_2 \in \{0, 1\}^{2^p},\, V(x, w_1, w_2) = 1\}\bigr|.$$
Thus $\overline{P}(Q \mid E) > 1/2 \iff x \in L$. $\square$

### 3.3. Hardness of Theorem 3 ($\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$-Hardness)

Given any $L \in \mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ witnessed by $(p, V)$, construct $\mathcal{L}_V(x)$ (with **no** `clash` rule), set $Q := \{\mathrm{accept} = \mathrm{true}\}$, $E := \emptyset$, and $\gamma := 1/2$. By Lemma 3.1, $\mathcal{L}_V(x)$ is consistent, and
$$\underline{P}(Q \mid E) = \underline{P}(\mathrm{accept} = \mathrm{true}) = \frac{1}{2^{2^p}} \bigl|\{w_1 \in \{0, 1\}^{2^p} : \forall w_2 \in \{0, 1\}^{2^p},\, V(x, w_1, w_2) = 1\}\bigr|.$$
Thus $\underline{P}(Q \mid E) > 1/2 \iff x \in L$. $\square$

Combining Sections 2 and 3 establishes Theorems 1, 2, and 3. $\blacksquare$

---

## 4. Remarks

- **Precision of oracle classes:** Notice that $\mathsf{C}_{\exp} \cdot \mathsf{NEXP}$ and $\mathsf{C}_{\exp} \cdot \mathsf{coNEXP}$ are exact complements of each other and match positive one-query-per-path $\mathsf{PEXP}^{\mathsf{NP}[1+]}$ and $\mathsf{PEXP}^{\mathsf{coNP}[1+]}$ ($= \mathsf{PEXP}^{\mathsf{NP}[1-]}$), respectively — both contained in unrestricted $\mathsf{PEXP}^{\mathsf{NP}[1]} = \mathsf{coPEXP}^{\mathsf{NP}[1]} = \mathsf{PEXP}^{\mathsf{NP}}$ (exponential-time counting machines conjectured in *JAIR* **60** p. 251), while avoiding the doubly exponential oracle time inherent in strong $\mathsf{PEXP}^{\mathsf{NEXP}}$ or $\mathsf{coNEXP}^{\mathsf{NEXP}}$.
- **Comparison with bounded arity (`PLPb`):** For bounded arity, Theorem 25 of *JAIR* **60** obtains $\mathsf{PP}^{\mathsf{NP}^{\mathsf{NP}}}$ (consistency $\Pi_3^P$, Prop. 26) because a single stable model $\omega$ has polynomial size while verifying $\omega$ requires checking exponentially many rule groundings ($\mathsf{coNP}$). Removing the arity bound pushes $|\mathrm{HB}|$ to $2^{\mathrm{poly}(n)}$, matching the grounding size, so verifying $\omega$ drops from one extra alternation back down to deterministic time polynomial in $|\mathrm{gr}(P)|$ (single-exponential in $n$).
