# Proof: Closedness of $\pi\mathrm{CRWL}$ under $\mathrm{CSubst}_\perp^?$ (Rodríguez-Hortalá, *FSTTCS 2008*, §4 Conjecture)

- **Target:** Juan Rodríguez-Hortalá, *A Hierarchy of Semantics for Non-deterministic Term Rewriting Systems*, *FSTTCS 2008*, *LIPIcs* **2**:328–339, `doi:10.4230/LIPIcs.FSTTCS.2008.1764`, `CC-BY-NC-ND 3.0`, **Section 4, VoR p. 335 (PDF p. 8)**.
- **Statement:** *For every constructor-based TRS $P$ (left-linear, without extra variables), every $e \in \mathrm{Exp}_\perp$, $t \in \mathrm{CTerm}_\perp$, and $\theta \in \mathrm{CSubst}_\perp^?$,*
  $$P \vdash_{\pi\mathrm{CRWL}} e \to t \;\Longrightarrow\; \llbracket t\theta \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e\theta \rrbracket_P^{\mathrm{pl}}.$$
- **Verdict:** **TRUE** (completely self-contained proof; does **not** use the flawed bubbling Theorem 6 of *FSTTCS 2008*).

---

## 1. Exact Definitions (VoR pp. 331–333)

- A signature $\Sigma = \mathrm{CS} \uplus \mathrm{FS}$ splits into constructor and defined function symbols; $\mathrm{Exp}_\perp$ is built from variables $\mathcal{V}$, $\Sigma$, and a fresh nullary constructor $\bot$; $\mathrm{CTerm}_\perp \subseteq \mathrm{Exp}_\perp$ restricts symbols to $\mathrm{CS} \cup \{\bot\}$ (note: variables $X \in \mathcal{V}$ are allowed in $\mathrm{CTerm}_\perp$).
- The approximation order $\sqsubseteq$ on $\mathrm{Exp}_\perp$ is the least partial order with $\bot \sqsubseteq e$ and monotonicity under contexts.
- A program $P$ is a set of rules $f(p_1, \dots, p_n) \to r$ where $(p_1, \dots, p_n) \in \mathrm{CTerm}^n$ is linear (no repeated variable across $p_1, \dots, p_n$, no $\bot$), $\operatorname{var}(r) \subseteq \bigcup_{i=1}^n \operatorname{var}(p_i)$ (no extra variables), and the **only** rules for $? \in \mathrm{FS}^2$ and $\mathrm{if\ then} \in \mathrm{FS}^2$ are $X \mathbin{?} Y \to X$, $X \mathbin{?} Y \to Y$, and $\mathrm{if\ true\ then}\ X \to X$.
- $\mathrm{CSubst}_\perp^? = \{\theta \in \mathrm{Subst}_\perp \mid \forall X \in \operatorname{dom}(\theta),\; \theta(X) = t_1 \mathbin{?} \cdots \mathbin{?} t_n \text{ with } t_i \in \mathrm{CTerm}_\perp,\; n > 0\}$ (where binary $?$-disjunctions may be parenthesized arbitrarily).
- For a finite nonempty set $\Theta \subseteq \mathrm{CSubst}_\perp$, $(?\Theta)(X) = \rho_1(X) \mathbin{?} \cdots \mathbin{?} \rho_m(X)$ where $\rho_1, \dots, \rho_m$ lists those $\theta_j \in \Theta$ with $X \in \operatorname{dom}(\theta_j)$ (and $(?\Theta)(X) = X$ if no such $\theta_j$ exists). In *FSTTCS 2008* Figure 2 (p. 333), $\operatorname{dom}(\theta_{ij}) = \operatorname{var}(p_i)$ is the **declared domain** retaining identity bindings $Y \mapsto Y$ (so every $\theta_{ij}$ contributes $\theta_{ij}(Y)$ to $(?\Theta_i)(Y)$); equivalently, in *TPLP 2012* (`arXiv:1203.2431v1`, *TPLP* 2012, Section 3 p. 8 & Figure 2 p. 10), strict support $\operatorname{dom}(\theta_{ij}) \subseteq \operatorname{var}(p_i)$ is used together with the repaired definition placing $X$ into $(?\Theta)(X)$ whenever some $\theta_j \in \Theta$ has $X \notin \operatorname{dom}(\theta_j)$. Under **both** conventions, whenever every $\theta_j \in \Theta$ satisfies $\operatorname{dom}(\theta_j) \subseteq D$, for every $X \in D$ the set of terms appearing in the $?$-disjunction $(?\Theta)(X)$ is exactly $\{\theta_j(X) \mid \theta_j \in \Theta\}$. (See the remark after Theorem 1 on the literal p. 331 vs p. 332–333 strict-`dom` mismatch.)
- The $\pi\mathrm{CRWL}$ calculus derives $P \vdash_{\pi\mathrm{CRWL}} e \to t$ ($e \in \mathrm{Exp}_\perp, t \in \mathrm{CTerm}_\perp$) by:
  - **(B)** $e \to \bot$;
  - **(RR)** $X \to X$ ($X \in \mathcal{V}$);
  - **(DC)** $e_1 \to t_1, \dots, e_n \to t_n \;\Longrightarrow\; c(e_1, \dots, e_n) \to c(t_1, \dots, t_n)$ ($c \in \mathrm{CS}^n$);
  - **(POR)** $e_i \to p_i \theta_{ij}$ ($1 \le i \le n,\; 1 \le j \le m_i,\; m_i > 0$),\; $r\sigma \to t \;\Longrightarrow\; f(e_1, \dots, e_n) \to t$,
    where $(f(p_1, \dots, p_n) \to r) \in P$, each $\theta_{ij} \in \mathrm{CSubst}_\perp$ has declared domain $\operatorname{var}(p_i)$, and $\sigma = ?\{\theta_{11}, \dots, \theta_{1 m_1}\} \uplus \cdots \uplus ?\{\theta_{n1}, \dots, \theta_{n m_n}\}$.
  (Note: the **size** of a derivation is its total number of rule applications.)
- $\llbracket e \rrbracket_P^{\mathrm{pl}} \triangleq \{t \in \mathrm{CTerm}_\perp \mid P \vdash_{\pi\mathrm{CRWL}} e \to t\}$.

---

## 2. Four Short Self-Contained Lemmas

**Lemma 1 (Base values & $?$-trees).**
1. *For every $u \in \mathrm{CTerm}_\perp$, $\llbracket u \rrbracket_P^{\mathrm{pl}} = \{s \in \mathrm{CTerm}_\perp \mid s \sqsubseteq u\}$ (finite and nonempty, containing $\bot$ and $u$).*
2. *For every binary $?$-tree $e$ with leaves $e_1, \dots, e_m \in \mathrm{Exp}_\perp$ ($m \ge 1$) and every $s \in \mathrm{CTerm}_\perp$,*
   $$P \vdash_{\pi\mathrm{CRWL}} e \to s \;\Longleftrightarrow\; \exists j \in \{1, \dots, m\}:\; P \vdash_{\pi\mathrm{CRWL}} e_j \to s.$$
   *In particular, $\llbracket e_1 \mathbin{?} \cdots \mathbin{?} e_m \rrbracket_P^{\mathrm{pl}} = \bigcup_{j=1}^m \llbracket e_j \rrbracket_P^{\mathrm{pl}}$.*

*Proof.*
(1) Since $u$ contains no defined function symbols, rule `(POR)` never applies; induction on the structure of $u$ using `(B)`, `(RR)`, `(DC)` gives $P \vdash u \to s \iff s \sqsubseteq u$. Since $u$ is finite, $\{s \in \mathrm{CTerm}_\perp \mid s \sqsubseteq u\}$ is finite and contains $\bot$ and $u$.

(2) *($\Leftarrow$)* By induction on the number of $?$-nodes in $e$. If $e = e_1$ ($m = 1$), trivial. If $e = A \mathbin{?} B$ with $e_j$ in $A$ (symmetric for $B$): by IH, $P \vdash A \to s$. Using rule $X \mathbin{?} Y \to X$, premise $P \vdash A \to s$ ($m_1 = 1$, $\theta_{11} = [X \mapsto s]$), premise $P \vdash B \to \bot$ by `(B)` ($m_2 = 1$, $\theta_{21} = [Y \mapsto \bot]$), and $P \vdash s \to s$ by (1), rule `(POR)` derives $P \vdash A \mathbin{?} B \to s$.

*($\Rightarrow$)* Strong induction on the proof size $K$ of $P \vdash e \to s$. If $e = e_1$, trivial. If $e = A \mathbin{?} B$:
- If the root rule is `(B)`, then $s = \bot$, so $P \vdash e_1 \to \bot$ by `(B)`.
- If the root rule is `(POR)`, since $X \mathbin{?} Y \to X$ and $X \mathbin{?} Y \to Y$ are the only rules for $?$, assume WLOG the rule is $X \mathbin{?} Y \to X$ (symmetric for $Y$). Then its premises include $P \vdash A \to s_1, \dots, P \vdash A \to s_q$ ($q \ge 1$, each $s_\ell \in \mathrm{CTerm}_\perp$ with proof size $< K$) and $P \vdash (s_1 \mathbin{?} \cdots \mathbin{?} s_q) \to s$ with proof size $< K$. By the strong IH applied to the $?$-tree $s_1 \mathbin{?} \cdots \mathbin{?} s_q$, there exists $\ell$ with $P \vdash s_\ell \to s$, i.e., $s \sqsubseteq s_\ell$ by (1). By Lemma 2 below applied to $P \vdash A \to s_\ell$ (size $< K$), we obtain $P \vdash A \to s$ with proof size $< K$. Applying the strong IH to $A$ yields a leaf $e_j$ of $A$ with $P \vdash e_j \to s$. $\square$

*(No circularity: Lemma 2's proof below does not use Lemma 1.)*

**Lemma 2 (Monotonicity, *FSTTCS 2008* Lemma 4 — reproved).** *If $e \sqsubseteq e'$, $t' \sqsubseteq t$, and $P \vdash_{\pi\mathrm{CRWL}} e \to t$ with proof size $K$, then $P \vdash_{\pi\mathrm{CRWL}} e' \to t'$ with proof size $K' \le K$.*

*Proof.* Induction on $K$. If $t' = \bot$, rule `(B)` gives $e' \to \bot$ with size $1 \le K$. Otherwise $t' \ne \bot$, so the root rule cannot be `(B)` and $e \ne \bot$.
- `(RR)`: $e = t = X$, so $e' = X$ (since $X$ is $\sqsubseteq$-maximal) and $t' = X$ (since $t' \ne \bot$); same rule, size $1$.
- `(DC)`: $e = c(e_1, \dots, e_n)$, $t = c(t_1, \dots, t_n)$, so $e' = c(e'_1, \dots, e'_n)$ with $e_i \sqsubseteq e'_i$ and $t' = c(t'_1, \dots, t'_n)$ with $t'_i \sqsubseteq t_i$. Apply IH to each premise and apply `(DC)`.
- `(POR)`: $e = f(e_1, \dots, e_n)$, so $e' = f(e'_1, \dots, e'_n)$ with $e_i \sqsubseteq e'_i$. Apply IH to each $e_i \to p_i \theta_{ij}$ (with $t' = t = p_i \theta_{ij}$) and to $r\sigma \to t$ (with $e' = e = r\sigma$ and $t' \sqsubseteq t$), then apply `(POR)`. $\square$

**Lemma 3 (Monotonicity of $\mathrm{Subst}_\perp$, *FSTTCS 2008* Lemma 7(3) — reproved).** *Let $\rho, \rho' \in \mathrm{Subst}_\perp$. If $\llbracket \rho(X) \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket \rho'(X) \rrbracket_P^{\mathrm{pl}}$ for every $X \in \operatorname{var}(e)$, then $\llbracket e\rho \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e\rho' \rrbracket_P^{\mathrm{pl}}$.*

*Proof.* Show by induction on the proof size $K$ of $P \vdash e\rho \to t$ that $P \vdash e\rho' \to t$.
- If the root rule is `(B)`, then $t = \bot$, so $P \vdash e\rho' \to \bot$ by `(B)`.
- If $e = X \in \mathcal{V}$, then $t \in \llbracket \rho(X) \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket \rho'(X) \rrbracket_P^{\mathrm{pl}} = \llbracket e\rho' \rrbracket_P^{\mathrm{pl}}$.
- If $e = c(e_1, \dots, e_n)$ with root rule `(DC)`, apply IH to each $e_i \rho \to t_i$ and apply `(DC)`.
- If $e = f(e_1, \dots, e_n)$ with root rule `(POR)` (rule $f(p_1, \dots, p_n) \to r$), apply IH to each premise $e_i \rho \to p_i \theta_{ij}$ to obtain $e_i \rho' \to p_i \theta_{ij}$, and reuse the exact same $\sigma$ and premise $r\sigma \to t$ in `(POR)`. $\square$

**Lemma 4 (Evaluation of $u\theta$ for $u \in \mathrm{CTerm}_\perp$, $\theta \in \mathrm{CSubst}_\perp^?$).** *For every $u \in \mathrm{CTerm}_\perp$ and every $\theta \in \mathrm{CSubst}_\perp^?$, the set $\llbracket u\theta \rrbracket_P^{\mathrm{pl}}$ is finite, nonempty (contains $\bot$), and downward-closed under $\sqsubseteq$. Moreover, if $S = \{v_1, \dots, v_q\} \subseteq \mathrm{CTerm}_\perp$ is finite, nonempty, and downward-closed, then $\llbracket v_1 \mathbin{?} \cdots \mathbin{?} v_q \rrbracket_P^{\mathrm{pl}} = S$.*

*Proof.* Structural induction on $u$:
- $u = \bot$: $\llbracket \bot \rrbracket_P^{\mathrm{pl}} = \{\bot\}$.
- $u = X \in \mathcal{V}$: if $X \notin \operatorname{dom}(\theta)$, $\llbracket X \rrbracket_P^{\mathrm{pl}} = \{\bot, X\}$ (Lemma 1(1)); if $\theta(X) = t_1 \mathbin{?} \cdots \mathbin{?} t_n$ ($t_\ell \in \mathrm{CTerm}_\perp, n > 0$), then by Lemma 1(2) and 1(1), $\llbracket \theta(X) \rrbracket_P^{\mathrm{pl}} = \bigcup_{\ell=1}^n \{s \in \mathrm{CTerm}_\perp \mid s \sqsubseteq t_\ell\}$, which is finite, nonempty (contains $\bot$), and downward-closed.
- $u = c(u_1, \dots, u_k)$: by `(B)` and `(DC)`, $\llbracket c(u_1\theta, \dots, u_k\theta) \rrbracket_P^{\mathrm{pl}} = \{\bot\} \cup \{c(s_1, \dots, s_k) \mid \forall \ell,\; s_\ell \in \llbracket u_\ell \theta \rrbracket_P^{\mathrm{pl}}\}$, which by IH is finite, nonempty, and downward-closed.

Finally, by Lemmas 1(2) and 1(1), $\llbracket v_1 \mathbin{?} \cdots \mathbin{?} v_q \rrbracket_P^{\mathrm{pl}} = \bigcup_{\ell=1}^q \{s \in \mathrm{CTerm}_\perp \mid s \sqsubseteq v_\ell\} = S$ since $S$ is downward-closed. $\square$

*(Remark: notice `Lemma 4` also implies that for any linear $p \in \mathrm{CTerm}$, any $\mu \in \mathrm{CSubst}_\perp$ with $\operatorname{dom}(\mu) = \operatorname{var}(p)$, and any $w \in \mathrm{CSubst}_\perp$ with $\operatorname{dom}(w) = \operatorname{var}(p)$ satisfying $w(Y) \in \llbracket \mu(Y)\theta \rrbracket_P^{\mathrm{pl}}$ for all $Y \in \operatorname{var}(p)$, we have $pw \in \llbracket p\mu\theta \rrbracket_P^{\mathrm{pl}}$. Proof by induction on $p$: for $p = Y \in \mathcal{V}$, $Yw = w(Y) \in \llbracket \mu(Y)\theta \rrbracket_P^{\mathrm{pl}} = \llbracket p\mu\theta \rrbracket_P^{\mathrm{pl}}$; for $p = c(q_1, \dots, q_k)$, apply `(DC)` to the IH on each $q_\ell$.)*

---

## 3. Proof of the Main Theorem (§4 Conjecture, VoR p. 335)

**Theorem 1.** *For every CS $P$, $e \in \mathrm{Exp}_\perp$, $t \in \mathrm{CTerm}_\perp$, and $\theta \in \mathrm{CSubst}_\perp^?$,*
$$P \vdash_{\pi\mathrm{CRWL}} e \to t \;\Longrightarrow\; \llbracket t\theta \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e\theta \rrbracket_P^{\mathrm{pl}}.$$

*Proof.* By induction on the proof size $K$ of $P \vdash_{\pi\mathrm{CRWL}} e \to t$:

1. **Rule `(B)` ($t = \bot$):** $t\theta = \bot$, so $\llbracket t\theta \rrbracket_P^{\mathrm{pl}} = \{\bot\} \subseteq \llbracket e\theta \rrbracket_P^{\mathrm{pl}}$ by `(B)`.
2. **Rule `(RR)` ($e = t = X \in \mathcal{V}$):** $t\theta = e\theta$, so $\llbracket t\theta \rrbracket_P^{\mathrm{pl}} = \llbracket e\theta \rrbracket_P^{\mathrm{pl}}$.
3. **Rule `(DC)` ($e = c(e_1, \dots, e_n)$, $t = c(t_1, \dots, t_n)$):** Let $s \in \llbracket c(t_1\theta, \dots, t_n\theta) \rrbracket_P^{\mathrm{pl}}$. If $s = \bot$, then $s \in \llbracket e\theta \rrbracket_P^{\mathrm{pl}}$ by `(B)`. Otherwise $s = c(s_1, \dots, s_n)$ with $P \vdash t_i \theta \to s_i$ for each $i$. By IH applied to each premise $e_i \to t_i$, we have $s_i \in \llbracket t_i \theta \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e_i \theta \rrbracket_P^{\mathrm{pl}}$ for every $i$. Applying `(DC)` gives $P \vdash c(e_1\theta, \dots, e_n\theta) \to c(s_1, \dots, s_n) = s$, so $s \in \llbracket e\theta \rrbracket_P^{\mathrm{pl}}$.
4. **Rule `(POR)` ($e = f(e_1, \dots, e_n)$, rule $(f(p_1, \dots, p_n) \to r) \in P$):** The premises are
   $$P \vdash e_i \to p_i \theta_{ij} \;\;(1 \le i \le n,\; 1 \le j \le m_i,\; m_i > 0), \qquad P \vdash r\sigma \to t,$$
   where each $\theta_{ij} \in \mathrm{CSubst}_\perp$ has declared domain $\operatorname{var}(p_i)$ and $\sigma = ?\{\theta_{11}, \dots, \theta_{1 m_1}\} \uplus \cdots \uplus ?\{\theta_{n1}, \dots, \theta_{n m_n}\}$. (Since $p_1, \dots, p_n$ are pairwise variable-disjoint, the disjoint union is well-defined and has declared domain $D = \bigcup_{i=1}^n \operatorname{var}(p_i) \supseteq \operatorname{var}(r)$.)

   Let $s \in \llbracket t\theta \rrbracket_P^{\mathrm{pl}}$. By IH applied to the premise $r\sigma \to t$, we have
   $$s \in \llbracket t\theta \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket (r\sigma)\theta \rrbracket_P^{\mathrm{pl}} = \llbracket r(\sigma\theta) \rrbracket_P^{\mathrm{pl}}.$$
   For each $i \in \{1, \dots, n\}$ and each $Y \in \operatorname{var}(p_i)$, define
   $$S_Y \triangleq \bigcup_{j=1}^{m_i} \llbracket \theta_{ij}(Y)\,\theta \rrbracket_P^{\mathrm{pl}} \subseteq \mathrm{CTerm}_\perp.$$
   By Lemma 4 and $m_i > 0$, each $S_Y$ is **finite**, **nonempty** (contains $\bot$), and **downward-closed** under $\sqsubseteq$. Moreover, for each $j \in \{1, \dots, m_i\}$, define
   $$W_{ij} \triangleq \bigl\{ w \in \mathrm{CSubst}_\perp \text{ with declared domain } \operatorname{var}(p_i) \;\big|\; \forall Y \in \operatorname{var}(p_i),\; w(Y) \in \llbracket \theta_{ij}(Y)\,\theta \rrbracket_P^{\mathrm{pl}} \bigr\}.$$
   Each $W_{ij}$ is finite and nonempty (it contains the constant-$\bot$ substitution on $\operatorname{var}(p_i)$, and if $\operatorname{var}(p_i) = \emptyset$ then $W_{ij} = \{\epsilon\}$). For every $w \in W_{ij}$, the remark after Lemma 4 gives $p_i w \in \llbracket (p_i \theta_{ij})\theta \rrbracket_P^{\mathrm{pl}}$, and the IH applied to the premise $e_i \to p_i \theta_{ij}$ gives $\llbracket (p_i \theta_{ij})\theta \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e_i \theta \rrbracket_P^{\mathrm{pl}}$; hence
   $$P \vdash_{\pi\mathrm{CRWL}} e_i \theta \to p_i w \qquad \text{for all } 1 \le i \le n \text{ and all } w \in \Theta'_i \triangleq \bigcup_{j=1}^{m_i} W_{ij}.$$
   Since each $W_{ij}$ is finite and nonempty and $m_i > 0$, each $\Theta'_i$ is a finite nonempty subset of $\mathrm{CSubst}_\perp$ with (declared) domain $\operatorname{var}(p_i)$ (or strict support $\subseteq \operatorname{var}(p_i)$ under *TPLP 2012*'s repaired $?\Theta$). Form
   $$\sigma' \triangleq ?\Theta'_1 \uplus \cdots \uplus ?\Theta'_n \in \mathrm{CSubst}_\perp^?.$$
   For every $Y \in \operatorname{var}(r) \subseteq D$, let $i$ be the unique index with $Y \in \operatorname{var}(p_i)$. Under either domain convention from Section 1, the set of terms appearing in the $?$-disjunction $\sigma'(Y)$ is precisely $\{w(Y) \mid w \in \Theta'_i\}$. Every $w \in \Theta'_i$ satisfies $w(Y) \in S_Y$, and conversely every $v \in S_Y$ lies in $\llbracket \theta_{ij}(Y)\,\theta \rrbracket_P^{\mathrm{pl}}$ for some $j$ and hence equals $w(Y)$ for the substitution $w \in W_{ij} \subseteq \Theta'_i$ mapping $Y \mapsto v$ and all other $Y' \in \operatorname{var}(p_i)$ to $\bot$. Thus the set of terms appearing in $\sigma'(Y)$ is precisely $S_Y$! By Lemma 4 (since $S_Y$ is finite, nonempty, and downward-closed) and Lemma 1(2) (since $(\sigma\theta)(Y) = \theta_{i1}(Y)\theta \mathbin{?} \cdots \mathbin{?} \theta_{i m_i}(Y)\theta$), we obtain:
   $$\llbracket (\sigma\theta)(Y) \rrbracket_P^{\mathrm{pl}} = \bigcup_{j=1}^{m_i} \llbracket \theta_{ij}(Y)\,\theta \rrbracket_P^{\mathrm{pl}} = S_Y = \llbracket \sigma'(Y) \rrbracket_P^{\mathrm{pl}} \qquad \forall Y \in \operatorname{var}(r).$$
   By Lemma 3 (applied to $r$, $\sigma\theta$, and $\sigma'$),
   $$s \in \llbracket r(\sigma\theta) \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket r\sigma' \rrbracket_P^{\mathrm{pl}},$$
   so $P \vdash_{\pi\mathrm{CRWL}} r\sigma' \to s$. Applying rule `(POR)` with the premises $e_i \theta \to p_i w$ ($1 \le i \le n$, $w \in \Theta'_i$) and $r\sigma' \to s$ yields $P \vdash_{\pi\mathrm{CRWL}} f(e_1\theta, \dots, e_n\theta) \to s$, i.e., $s \in \llbracket e\theta \rrbracket_P^{\mathrm{pl}}$. $\square$

*(Remark on the literal `dom` typo on pp. 331–333: Page 331 defines $\operatorname{dom}(\theta) = \{X \in \mathcal{V} \mid X\theta \ne X\}$, whereas p. 332 defines $(?\Theta)(X)$ by keeping only $\theta_j$ with $X \in \operatorname{dom}(\theta_j)$ and Figure 2 p. 333 writes $\operatorname{dom}(\theta_{ij}) = \operatorname{var}(p_i)$. If $\operatorname{dom}$ on pp. 332–333 strictly excluded identity bindings $X \mapsto X$, then for $P = \{f(c(X)) \to d(X, X)\}$, $e = f(c(Y))$ ($Y \ne X$), $t = d(Y, Y)$ (derivable via $\theta_{11} = [X \mapsto Y]$), and $\theta = [Y \mapsto X \mathbin{?} 0]$, we have $d(X, 0) \in \llbracket d(X \mathbin{?} 0, X \mathbin{?} 0) \rrbracket_P^{\mathrm{pl}} = \llbracket t\theta \rrbracket_P^{\mathrm{pl}}$, yet $d(X, 0) \notin \llbracket f(c(X \mathbin{?} 0)) \rrbracket_P^{\mathrm{pl}}$ under both strict-`dom` readings: enforcing $\operatorname{dom}(\theta_{1j}) = \{X\}$ forbids $X \mapsto X$, while allowing $\operatorname{dom}(\theta_{1j}) \subseteq \{X\}$ drops $X \mapsto X$ from $?\{[X \mapsto X], [X \mapsto 0]\}$ and maps $X$ to $0$. Retaining $Y \mapsto Y$ via declared domains $\operatorname{var}(p_i)$ — or using *TPLP 2012*'s repaired $?\Theta$ — resolves this cleanly.)*

---

## 4. Bonus Corollary: Determinism for `?`-Free Programs (Context on §6 p. 338)

*(Note: we do not assert the exact wording of "deterministic" in paywalled `[12]` [PPDP 2007]; we record the exact self-contained theorem for `?`-free user rules and the counterexample when `?` appears in user rule RHSs.)*

**Corollary 2.** *Let $P$ be a CS whose user rules (all rules other than $X \mathbin{?} Y \to X, Y$) do not contain $?$. Call $P$ $\mathrm{CRWL}$-deterministic (resp. $\pi\mathrm{CRWL}$-deterministic) if for every $?$-free $e \in \mathrm{Exp}_\perp$, $\llbracket e \rrbracket_P^{\mathrm{sg}}$ (resp. $\llbracket e \rrbracket_P^{\mathrm{pl}}$) is directed under $\sqsubseteq$ (every two elements have a common upper bound in the set). Then:*
1. *If $P$ is $\mathrm{CRWL}$-deterministic, then $\llbracket e \rrbracket_P^{\mathrm{sg}} = \llbracket e \rrbracket_P^{\mathrm{pl}}$ for every $?$-free $e \in \mathrm{Exp}_\perp$, hence $P$ is $\pi\mathrm{CRWL}$-deterministic and $\llbracket e \rrbracket_P^{\mathrm{sg}} = \llbracket e \rrbracket_P^{\mathrm{rw}} = \llbracket e \rrbracket_P^{\mathrm{pl}}$ for every $?$-free $e \in \mathrm{Exp}$.*
2. *The converse fails in general, even for $?$-free (and $\bot$-free) CSs: the 5-rule program $P_{\mathrm{rec}}$ below is $\pi\mathrm{CRWL}$-deterministic on all $?$-free expressions yet not $\mathrm{CRWL}$-deterministic.*

*Proof of (1).* By Theorems 9–11 of *FSTTCS 2008*, $\llbracket e \rrbracket_P^{\mathrm{sg}} \subseteq \llbracket e \rrbracket_P^{\mathrm{rw}} \subseteq \llbracket e \rrbracket_P^{\mathrm{pl}}$ for every $e \in \mathrm{Exp}$ (and $\llbracket e \rrbracket_P^{\mathrm{sg}} \subseteq \llbracket e \rrbracket_P^{\mathrm{pl}}$ for every $e \in \mathrm{Exp}_\perp$). Thus it suffices to show $\llbracket e \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e \rrbracket_P^{\mathrm{sg}}$ for every $?$-free $e \in \mathrm{Exp}_\perp$.

First note a self-contained proof-size substitution bound (a special case of *FSTTCS 2008* Lemma 7(1)): let $e' \in \mathrm{Exp}_\perp$, $\rho \in \mathrm{CSubst}_\perp^?$, and $\tau \in \mathrm{CSubst}_\perp$ satisfy $s \sqsubseteq \tau(Y)$ for all $Y \in \operatorname{var}(e')$ and all $s \in \llbracket \rho(Y) \rrbracket_P^{\mathrm{pl}}$. If $P \vdash_{\pi\mathrm{CRWL}} e'\rho \to t$ has proof size $L$, then $P \vdash_{\pi\mathrm{CRWL}} e'\tau \to t$ has proof size $L' \le L$. Indeed, induct on $L$:
- Root `(B)`: $t = \bot$, so `(B)` gives $e'\tau \to \bot$ with size $1 \le L$.
- $e' = Y \in \mathcal{V}$: then $t \in \llbracket \rho(Y) \rrbracket_P^{\mathrm{pl}}$, so $t \sqsubseteq \tau(Y)$. By the proof of Lemma 1(2) together with Lemma 2, $P \vdash_{\pi\mathrm{CRWL}} \rho(Y) \to t$ implies $P \vdash_{\pi\mathrm{CRWL}} t_j \to t$ with proof size $\le L$ for some leaf $t_j \in \mathrm{CTerm}_\perp$ of $\rho(Y)$; since $t_j \in \mathrm{CTerm}_\perp$ uses only `(B)`, `(RR)`, and `(DC)`, the proof size of $t_j \to t$ equals the total node count $|t|$ of $t$. Since $t \sqsubseteq \tau(Y) \in \mathrm{CTerm}_\perp$, Lemma 1(1) derives $\tau(Y) \to t$ using only `(B)`, `(RR)`, and `(DC)` with proof size $|t| \le L$.
- $e' = c(e'_1, \dots, e'_k)$ with root `(DC)`, or $e' = g(e'_1, \dots, e'_k)$ with root `(POR)`: apply IH to each argument premise (keeping the same $\mu$ and $r'\mu \to t$ in `(POR)`), yielding total size $L' \le L$.

Now prove by induction on proof size $K$ of $P \vdash_{\pi\mathrm{CRWL}} e \to t$ (for $?$-free $e \in \mathrm{Exp}_\perp$) that $P \vdash_{\mathrm{CRWL}} e \to t$:
- `(B)`, `(RR)`, `(DC)`: immediate from IH (each subexpression of a $?$-free expression is $?$-free).
- `(POR)`: $e = f(e_1, \dots, e_n)$ with $f \ne ?$ (as $e$ is $?$-free), rule $f(p_1, \dots, p_n) \to r$ ($r$ is $?$-free since all user rules are $?$-free), premises $e_i \to p_i \theta_{ij}$ ($1 \le i \le n$, $1 \le j \le m_i$, $m_i > 0$, size $< K$) and $r\sigma \to t$ (size $L < K$).
  By IH, all $p_i \theta_{ij} \in \llbracket e_i \rrbracket_P^{\mathrm{sg}}$. Since $e_i$ is $?$-free and $\llbracket e_i \rrbracket_P^{\mathrm{sg}}$ is directed, finite induction on $m_i \ge 1$ yields $u_i \in \llbracket e_i \rrbracket_P^{\mathrm{sg}}$ with $p_i \theta_{ij} \sqsubseteq u_i$ for all $j = 1, \dots, m_i$. Because $p_i \in \mathrm{CTerm}$ is linear and $\bot$-free and $p_i \theta_{i1} \sqsubseteq u_i$, we have $u_i = p_i \theta_i$ for a unique $\theta_i \in \mathrm{CSubst}_\perp$ (declared domain $\operatorname{var}(p_i)$) satisfying $\theta_{ij}(Y) \sqsubseteq \theta_i(Y)$ for all $j$ and all $Y \in \operatorname{var}(p_i)$.
  Set $\theta^* \triangleq \theta_1 \uplus \cdots \uplus \theta_n \in \mathrm{CSubst}_\perp$ (domain $\bigcup_{i=1}^n \operatorname{var}(p_i) \supseteq \operatorname{var}(r)$). For every $Y \in \operatorname{var}(r)$, let $i$ be the unique index with $Y \in \operatorname{var}(p_i)$; for any $s \in \llbracket \sigma(Y) \rrbracket_P^{\mathrm{pl}}$, Lemmas 1(2) and 1(1) give $s \sqsubseteq \theta_{ij}(Y) \sqsubseteq \theta_i(Y) = \theta^*(Y)$ for some $j$. By the substitution bound above applied to $r, \sigma, \theta^*$, we obtain $P \vdash_{\pi\mathrm{CRWL}} r\theta^* \to t$ with proof size $L' \le L < K$. Since $r$ and $\theta^*$ are $?$-free, $r\theta^*$ is $?$-free, so IH yields $P \vdash_{\mathrm{CRWL}} r\theta^* \to t$. Applying `CRWL` rule `(OR)` with premises $P \vdash_{\mathrm{CRWL}} e_i \to p_i \theta_i$ ($1 \le i \le n$) and $P \vdash_{\mathrm{CRWL}} r\theta^* \to t$ gives $P \vdash_{\mathrm{CRWL}} e \to t$. $\square$

*Proof of (2) (Counterexample to converse).* Consider the 5-rule, $?$-free, $\bot$-free CS
$$P_{\mathrm{rec}} = \{\mathrm{loop} \to \mathrm{loop},\; a \to g(a),\; a \to d(0, \mathrm{loop}),\; a \to d(\mathrm{loop}, 1),\; g(d(X, Y)) \to d(X, Y)\}$$
(plus the standard $?$ and $\mathrm{if\ then}$ rules).
- In $\mathrm{CRWL}$, $\llbracket \mathrm{loop} \rrbracket_{P_{\mathrm{rec}}}^{\mathrm{sg}} = \{\bot\}$, and induction on proof size gives $\llbracket a \rrbracket_{P_{\mathrm{rec}}}^{\mathrm{sg}} = \{\bot, d(\bot, \bot), d(0, \bot), d(\bot, 1)\}$ (applying $a \to g(a)$ passes only a single partial value $d(u, v)$ to $g$), which is **not** directed since $d(0, \bot)$ and $d(\bot, 1)$ have no common upper bound in $\llbracket a \rrbracket_{P_{\mathrm{rec}}}^{\mathrm{sg}}$.
- In $\pi\mathrm{CRWL}$, rule `(POR)` on $g(a)$ combines $a \to d(0, \bot)$ and $a \to d(\bot, 1)$ into $\sigma = [X \mapsto 0 \mathbin{?} \bot, Y \mapsto \bot \mathbin{?} 1]$, deriving $a \to g(a) \to d(0, 1)$. Define $M : \mathrm{Exp}_\perp \to \mathrm{CTerm}_\perp$ on $?$-free expressions by $M(\bot) = \bot$, $M(X) = X$, $M(c(\bar e)) = c(M(\bar e))$, $M(\mathrm{loop}) = \bot$, $M(a) = d(0, 1)$, $M(g(e)) = d(u, v)$ if $M(e) = d(u, v)$ else $\bot$, and $M(\mathrm{if}\ e_1\ \mathrm{then}\ e_2) = M(e_2)$ if $M(e_1) = \mathrm{true}$ else $\bot$. Easy structural induction gives $M(e) \in \llbracket e \rrbracket_{P_{\mathrm{rec}}}^{\mathrm{pl}}$ (and induction on proof size gives $t \sqsubseteq M(e)$ for all $t \in \llbracket e \rrbracket_{P_{\mathrm{rec}}}^{\mathrm{pl}}$), so $\llbracket e \rrbracket_{P_{\mathrm{rec}}}^{\mathrm{pl}} = \{t \in \mathrm{CTerm}_\perp \mid t \sqsubseteq M(e)\}$ has a unique maximum $M(e)$ and is therefore directed for every $?$-free $e \in \mathrm{Exp}_\perp$. $\square$

*Counterexample when `?` is allowed in user rule RHSs:*
$$P_{\mathrm{rhs}} = \{f(X) \to h(c(X) \mathbin{?} c(0)),\; h(c(Y)) \to g(Y, Y),\; g(0, 0) \to a,\; g(1, 1) \to a,\; g(0, 1) \to b,\; g(1, 0) \to b\}$$
(plus the standard `?` and `if then` rules). Every `?`-free expression has a directed $\mathrm{CRWL}$-denotation (since single-value rule `h(c(Y)) -> g(Y, Y)` never derives `b`, giving $\llbracket f(e) \rrbracket_{P_{\mathrm{rhs}}}^{\mathrm{sg}} = \{\bot, a\}$ for every $e$, and directedness is preserved inductively by `h`, `g`, `if`, and constructors; in particular $\llbracket f(1) \rrbracket_{P_{\mathrm{rhs}}}^{\mathrm{sg}} = \llbracket f(1) \rrbracket_{P_{\mathrm{rhs}}}^{\mathrm{rw}} = \{\bot, a\}$), yet $f(1) \to h(c(1) \mathbin{?} c(0)) \to g(1 \mathbin{?} 0, 1 \mathbin{?} 0) \to g(0, 1) \to b$ in $\pi\mathrm{CRWL}$, giving $\llbracket f(1) \rrbracket_{P_{\mathrm{rhs}}}^{\mathrm{pl}} = \{\bot, a, b\}$ (non-directed!).
