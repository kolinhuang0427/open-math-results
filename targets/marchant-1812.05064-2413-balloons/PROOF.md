# Complete Proof of Marchant's Generalized 2413-Balloon Conjectures (Conjectures 17 and 18)

**Status:** Complete computer-free proof (pending independent blind audit & Gate 2/3 novelty checks)
**Target:** `targets/marchant-1812.05064-2413-balloons/`
**Primary source:** David Marchant, *"2413-Balloon Permutations and the Growth of the Möbius Function"*, *Electron. J. Combin.* **27**(1) (2020), #P1.7, Section 7.2, p. 17 (`DOI:10.37236/8554`; `arXiv:1812.05064v3`, `main.tex:2184–2220`).
**Standalone exact verifier:** [verify.py](verify.py) (pure Python stdlib, exact integer arithmetic, AST-verified zero floats; exit `0`, `ALL_CHECKS_PASSED`).

---

## Summary & Exact Status (Including Boundary Corrections & Prior-Art Disclosure)

1. **Both conjectures in Section 7.2 are completely settled** via a unified, self-contained, computer-free proof using a 3-line Rota closure identity for bottom-wedge balloons $\alpha \circledcirc_{i,0} \beta$ combined with Burstein–Jelínek–Jelínková–Steingrímsson (*JCTA* **118**(8):2346–2364, 2011; `arXiv:1102.1611v1`, Prop. 1 and Cor. 3).
2. **Conjecture 17 (`(i,j) ∈ {(0,1), (0,2), (1,1), (1,2)}`):**
   - **Proved verbatim** for **all** permutations $\beta$ of length $|\beta| \ge 2$ (with nonempty $\tau$), and for $\beta = 1$ at $(i,j) \in \{(0,1), (1,2)\}$ (where $\mu[23514] = 1 = \mu[1]$).
   - **Literal boundary omission at $\beta = 1$:** For $\beta = 1$ and $(i,j) \in \{(0,2), (1,1)\}$, one gets $2413 \circledcirc_{0,2} 1 = 2413 \circledcirc_{1,1} 1 = 32514$, which has $\mu[32514] = \mathbf{2}$ (not $1 = \mu[1]$ as literally emitted by the "Otherwise" branch). Theorem 2 below establishes the exact formula for all nonempty $\gamma$ in the strictly more general family $F(\gamma) = 2413[\gamma, 1, 1, 1]$, from which Conjecture 17 (with the two $\beta = 1$ values $\mu = 2$ explicitly recorded) follows immediately.
3. **Conjecture 18 (`(i,j) = (1,0)`):**
   - **Proved completely** for all nonempty permutations $\beta$, noting that in the branch $\beta = 2413 \circledcirc_{1,0} \gamma$, the empty permutation $\gamma = \varepsilon$ must be allowed (equivalently, adding the explicit case $-6 = 2\mu[2413]$ when $\beta = 2413 = 2413 \circledcirc_{1,0} \varepsilon$, matching Marchant's Theorem 16 and Remark at `main.tex:1251`).
4. **Prior-art transparency (`arXiv:2012.13795v1`):**
   - In Marchant's subsequent PhD thesis (*On the Möbius function of permutations under the pattern containment order*, The Open University, Dec. 2020, `arXiv:2012.13795v1`, `DOI:10.21954/ou.ro.00011477`), Chapter 6 (`balloon_workinprogress.tex`, marked work-in-progress) proves the general wedge reduction formula $\mu[\pi] = -\sum_{\lambda \in R_\pi} \mu[\lambda]$ (Lemma `lemma-wedge-is-sum-of-reductions`) and that $\mu[\pi] = c \cdot \mu[\beta]$ for some unspecified integer $c$, without computing $R_\pi$ or $c$ for generalized $2413$-balloons. In `balloon_paper.tex:2004–2013` and `conclusion.tex:78–79`, Conjectures 17 and 18 remain stated as conjectures; the author remarks only that the lemma can be applied to $(0,1), (0,2), (1,0)$ and writes *"For brevity, we do not provide proofs here"* (without supplying proofs, without analyzing $(1,1), (1,2)$ or Conjecture 18's explicit formula, and without noticing the $\beta = 1$ omission in Conjecture 17 or $\beta = 2413$ in Conjecture 18). Our proof below is completely self-contained, does not rely on `2012.13795v1`, and gives the complete, gap-free determination of both conjectures (and of $2413[\gamma, 1, 1, 1]$).

---

## 1. Notation and Preliminaries

Let $\mathcal{P}$ be the poset of all nonempty permutations under pattern containment, and write $\varepsilon$ for the empty permutation (so $|\varepsilon| = 0$ and $\varepsilon \le \sigma$ for all $\sigma \in \mathcal{P} \cup \{\varepsilon\}$). For a sequence $u$ of $k$ distinct integers, $\mathrm{std}(u)$ denotes its standardization in $\{1, \dots, k\}$. For $\pi \in \mathcal{P}$, write $\mu[\pi] := \mu_{\mathcal{P}}(1, \pi)$, with $\mu[1] = 1$ and $\sum_{\sigma \in [1, \pi]} \mu[\sigma] = 0$ for $|\pi| \ge 2$. Dihedral symmetries preserve $\mu[\cdot]$; in particular, $\mu[\pi^{-1}] = \mu[\pi]$ for all $\pi \in \mathcal{P}$.

We write $\alpha \oplus \beta$ and $\alpha \ominus \beta$ for direct sum and skew sum, and $\oplus^k \omega := \omega \oplus \dots \oplus \omega$ ($k$ copies) for $k \ge 1$ (with the convention $1 \oplus (\oplus^0 \omega) = 1$). Every nonempty permutation decomposes uniquely as a direct sum of sum-indecomposable permutations. Recall from Marchant (`main.tex:2125–2140`) that for $\alpha$ of length $a$, $\beta$ of length $b$, and $0 \le i, j \le a$, the generalized balloon $\alpha \circledcirc_{i,j} \beta$ inserts $\beta$ between columns $i, i+1$ and rows $j, j+1$ of $\alpha$. When $j = 0$ (a *bottom wedge*),
$$(\alpha \circledcirc_{i,0} \beta) = \bigl(\alpha_1 + b, \dots, \alpha_i + b,\ \beta_1, \dots, \beta_b,\ \alpha_{i+1} + b, \dots, \alpha_a + b\bigr),$$
with $\alpha \circledcirc_{i,0} \varepsilon = \alpha$.

### Lemma 1 (Rota's Closure Identity — Self-Contained Proof)
Let $(P, \le)$ be a finite poset and let $c : P \to P$ be a closure operator: for all $u, v \in P$, (i) $u \le c(u)$, (ii) $u \le v \implies c(u) \le c(v)$, and (iii) $c(c(u)) = c(u)$. If $x, y \in P$ satisfy $x \le y$, $x < c(x)$, and $c(y) = y$, then
$$\sum_{\substack{z \in [x, y] \\ c(z) = y}} \mu_P(x, z) = 0, \qquad\text{hence}\qquad \mu_P(x, y) = -\sum_{\substack{z \in [x, y) \\ c(z) = y}} \mu_P(x, z).$$

*Proof.* Set $\overline{P} := \{w \in [x, y] : c(w) = w\}$. For every $w \in \overline{P}$, monotonicity gives $x < c(x) \le c(w) = w$, so $x < w$ strictly. For each $w \in \overline{P}$, put $S(w) := \sum_{z \in [x, w] : c(z) = w} \mu_P(x, z)$. We show $S(w) = 0$ by strong induction on $|[x, w]|$. Fix $w \in \overline{P}$. Every $z \in [x, w]$ satisfies $x < c(x) \le c(z) \le c(w) = w$ and $c(c(z)) = c(z)$, so $c(z) \in \overline{P}$ with $c(z) \le w$. Moreover, for each $u \in \overline{P}$ with $u \le w$, we have $\{z \in [x, w] : c(z) = u\} = \{z \in [x, u] : c(z) = u\}$ (since $c(z) = u$ implies $z \le u$). Partitioning $[x, w]$ by $u = c(z)$ gives
$$0 = \sum_{z \in [x, w]} \mu_P(x, z) = \sum_{\substack{u \in \overline{P} \\ u < w}} S(u) + S(w) = S(w).$$
Taking $w = y \in \overline{P}$ and separating the term $z = y$ (which has $c(y) = y$) yields the second equality. $\square$

### Lemma 2 (Bottom-Wedge Reduction Formula)
Fix a permutation $\alpha$ of length $a \ge 2$ and an integer $0 \le i \le a$. Write $A := \{1, \dots, a\}$ and define $W(\beta) := \alpha \circledcirc_{i,0} \beta$ for $\beta \in \mathcal{P} \cup \{\varepsilon\}$. For any subset $S \subseteq A$ of size $t$, let $\ell_S := |S \cap \{1, \dots, i\}|$ and $\hat{\alpha}_S := \mathrm{std}((\alpha_s)_{s \in S})$, and define
$$W_S(\eta) := \hat{\alpha}_S \circledcirc_{\ell_S, 0} \eta \qquad (\eta \in \mathcal{P} \cup \{\varepsilon\}),$$
so $W_A(\eta) = W(\eta)$ and $W_\emptyset(\eta) = \eta$. For any $\sigma \in \mathcal{P}$ of length $r$ and $0 \le t \le r$, let $\sigma_{\le r-t} \in \mathcal{P} \cup \{\varepsilon\}$ be the subsequence of $\sigma$ consisting of the entries in $\{1, \dots, r-t\}$. Set
$$T_W(\sigma) := \bigl\{t \in \{0, \dots, \min(a, r)\} : \exists S \in \tbinom{A}{t} \text{ with } \sigma = W_S(\sigma_{\le r-t})\bigr\}, \qquad t_W^*(\sigma) := \max T_W(\sigma),$$
and $\mathrm{core}_W(\sigma) := \sigma_{\le r - t_W^*(\sigma)}$. Then for every $\beta \in \mathcal{P} \cup \{\varepsilon\}$,
$$\mu[W(\beta)] = -\sum_{\sigma \in R_W(\beta)} \mu[\sigma],$$
where $R_W(\beta)$ is the **set** (each distinct permutation counted once)
$$R_W(\beta) := \bigl\{W_S(\beta) : S \subsetneq A,\ |S| + |\beta| \ge 1,\ t_W^*(W_S(\beta)) = |S|\bigr\}.$$

*Proof.* Note $0 \in T_W(\sigma)$ (via $S = \emptyset$), so $t_W^*(\sigma)$ is well-defined.

*Claim 2a:* For all $\sigma \in \mathcal{P}$ (length $r$) and $\beta \in \mathcal{P} \cup \{\varepsilon\}$ (length $m$), $\sigma \le W(\beta)$ iff there exists $S \subseteq A$ with $t = |S| \le r$ such that $\sigma = W_S(\sigma_{\le r-t})$ and $\sigma_{\le r-t} \le \beta$.
Indeed, ($\Leftarrow$) follows by combining an embedding of $\sigma_{\le r-t}$ into the $\beta$-block (positions $\{i+1, \dots, i+m\}$, values $\{1, \dots, m\}$) with the $\alpha$-entries indexed by $S$ (values in $\{m+1, \dots, m+a\}$, with $\ell_S$ entries left of the $\beta$-block and $t - \ell_S$ right of it). For ($\Rightarrow$), given an embedding of $\sigma$ into $W(\beta)$, let $S \subseteq A$ be the indices of the $\alpha$-entries used and $t = |S| \le r$. Because every $\alpha$-entry of $W(\beta)$ is strictly larger than every $\beta$-entry, the $t$ entries mapped to $S$ are precisely the $t$ largest entries $\{r-t+1, \dots, r\}$ of $\sigma$, while the remaining $r - t$ entries $\{1, \dots, r-t\}$ map into the $\beta$-block. Restricting to $\{1, \dots, r-t\}$ gives $\sigma_{\le r-t} \le \beta$, and the positions and relative values of $\{r-t+1, \dots, r\}$ around the contiguous block $\{1, \dots, r-t\}$ force $\sigma = W_S(\sigma_{\le r-t})$.

*Claim 2b:* For all $\sigma \in \mathcal{P}$ and $\beta \in \mathcal{P} \cup \{\varepsilon\}$, $\sigma \le W(\beta) \iff \mathrm{core}_W(\sigma) \le \beta$.
($\Leftarrow$) Apply Claim 2a to a witness $S$ for $t_W^*(\sigma) \in T_W(\sigma)$. ($\Rightarrow$) By Claim 2a, some $t \in T_W(\sigma)$ satisfies $\sigma_{\le r-t} \le \beta$. Since $t \le t_W^*(\sigma)$, we have $r - t_W^*(\sigma) \le r - t$, so $\mathrm{core}_W(\sigma) = \sigma_{\le r - t_W^*(\sigma)}$ is a subsequence of $\sigma_{\le r-t}$, hence $\mathrm{core}_W(\sigma) \le \sigma_{\le r-t} \le \beta$.

*Claim 2c:* For all $\eta \in \mathcal{P} \cup \{\varepsilon\}$ (length $k$), $\mathrm{core}_W(W(\eta)) = \eta$.
Indeed, $W(\eta)$ has length $k + a \ge a \ge 1$, $W(\eta)_{\le k} = \eta$, and $W(\eta) = W_A(\eta)$, so $t_W^*(W(\eta)) = a$ and $\mathrm{core}_W(W(\eta)) = \eta$. In particular, $W$ is injective.

Now fix $\beta \in \mathcal{P} \cup \{\varepsilon\}$ and define $c_W : [1, W(\beta)] \to [1, W(\beta)]$ by $c_W(\sigma) := W(\mathrm{core}_W(\sigma))$. By Claims 2b and 2c: (i) $\sigma \le W(\mathrm{core}_W(\sigma)) = c_W(\sigma)$; (ii) $\sigma \le \tau \le c_W(\tau) \implies \mathrm{core}_W(\sigma) \le \mathrm{core}_W(\tau) \implies c_W(\sigma) \le c_W(\tau)$; (iii) $c_W(c_W(\sigma)) = c_W(\sigma)$; and $\sigma \le W(\beta) \implies c_W(\sigma) \le c_W(W(\beta)) = W(\beta)$, so $c_W$ maps $[1, W(\beta)]$ into itself. Since $a \ge 2$, taking any singleton $S \subseteq A$ gives $W_S(\varepsilon) = 1$, so $t_W^*(1) = 1$, $\mathrm{core}_W(1) = \varepsilon$, and $c_W(1) = W(\varepsilon) = \alpha > 1$. Applying Lemma 1 to $P = [1, W(\beta)]$, $x = 1$, $y = W(\beta)$ gives $\mu[W(\beta)] = -\sum_{\sigma \in [1, W(\beta)) : c_W(\sigma) = W(\beta)} \mu[\sigma]$. By injectivity of $W$, $c_W(\sigma) = W(\beta) \iff \mathrm{core}_W(\sigma) = \beta$. If $\sigma = W_S(\beta) \in R_W(\beta)$, then $1 \le |\sigma| < |W(\beta)|$, $\sigma < W(\beta)$, and $\mathrm{core}_W(\sigma) = \sigma_{\le |\beta|} = \beta$; conversely, if $\sigma \in [1, W(\beta))$ has $\mathrm{core}_W(\sigma) = \beta$, then $\sigma = W_S(\beta)$ for some $S \in \binom{A}{t_W^*(\sigma)}$ with $S \subsetneq A$ (since $\sigma \ne W_A(\beta)$), $|S| + |\beta| = |\sigma| \ge 1$, and $t_W^*(W_S(\beta)) = |S|$. $\square$

### Lemma 3 (Direct-Sum Lemmas; from Burstein–Jelínek–Jelínková–Steingrímsson 2011)
We cite Proposition 1 (First Recurrence) and Corollary 3 (`coro-first-recurrence`) of Burstein, Jelínek, Jelínková, and Steingrímsson (*JCTA* **118**(8):2346–2364, 2011; `arXiv:1102.1611v1`, ll. 337–399), along with $\mu(\varepsilon, \pi) = 0$ for all $|\pi| \ge 2$:
1. **(Corner Lemma)** For every nonempty permutation $\tau$ of length $k \ge 1$:
   $$\mu[1 \oplus \tau] = \begin{cases} 0 & \text{if } k \ge 2 \text{ and } \tau_1 = 1, \\ -\mu[\tau] & \text{otherwise,} \end{cases} \qquad \mu[\tau \oplus 1] = \begin{cases} 0 & \text{if } k \ge 2 \text{ and } \tau_k = k, \\ -\mu[\tau] & \text{otherwise,} \end{cases}$$
   $$\mu[1 \ominus \tau] = \begin{cases} 0 & \text{if } k \ge 2 \text{ and } \tau_1 = k, \\ -\mu[\tau] & \text{otherwise,} \end{cases} \qquad \mu[\tau \ominus 1] = \begin{cases} 0 & \text{if } k \ge 2 \text{ and } \tau_k = 1, \\ -\mu[\tau] & \text{otherwise.} \end{cases}$$
2. **(Sum-Appending Lemma)** Let $\omega \in \mathcal{P}$ be sum-indecomposable with $|\omega| \ge 2$, and let $\eta \in \mathcal{P}$. Then
   $$\mu[\eta \oplus \omega] = \begin{cases} \mu[\omega] & \text{if } \eta = \oplus^k \omega \text{ for some } k \ge 1, \\ -\mu[\omega] & \text{if } \eta = 1 \oplus (\oplus^k \omega) \text{ for some } k \ge 0, \\ 0 & \text{otherwise.} \end{cases}$$
   In particular: if $\eta = \delta \oplus \omega$ for some $\delta \in \mathcal{P}$, then $\mu[\eta \oplus \omega] = \mu[\eta]$; if $\eta \notin \{1, \omega\}$ and $\eta$ is not of the form $\delta \oplus \omega$ ($\delta \in \mathcal{P}$), then $\mu[\eta \oplus \omega] = 0$.

*Proof.* (1) For $k = 1$, $\mu[12] = -1 = -\mu[1]$. For $k \ge 2$, apply BJJS Prop. 1 to $\sigma = 1$ ($\ell = 1$) and $\pi = 1 \oplus \tau$ with leading run of $k_0 \ge 1$ copies of $1$: if $\tau_1 \ne 1$, then $k_0 = 1$ ($k_0 - 1 = 0 < \ell$) gives $\mu(1, \pi) = \mu(\varepsilon, \tau) - \mu(1, \tau) = -\mu[\tau]$; if $\tau_1 = 1$, then $k_0 = 2$ (with $|\pi_{>2}| \ge 2$) gives $-\mu(\varepsilon, \pi_{>2}) = 0$, while $k_0 \ge 3$ gives $0$. The remaining three formulas follow by reverse-complement, reversal, and complement symmetry (note there is no restriction on the opposite end of $\tau$).
(2) Let $\pi = \eta \oplus \omega = \pi_1 \oplus \dots \oplus \pi_n$ ($n \ge 2$, $\pi_n = \omega$) be its sum-indecomposable decomposition. If $\eta = 1$, part (1) gives $\mu[1 \oplus \omega] = -\mu[\omega]$ since $\omega_1 \ne 1$. If $\eta = 1 \oplus \eta'$ with $\eta' \in \mathcal{P}$, part (1) gives $0$ when $\eta'_1 = 1$ and $-\mu[\eta' \oplus \omega]$ when $\eta'_1 \ne 1$, reducing to the case $\pi_1 \ne 1$. When $\pi_1 \ne 1$, BJJS Cor. 3 with $\sigma = 1$ (since $\pi_n = \omega \ne 1$, so $\pi \ne (\oplus^k \pi_1) \oplus 1$) gives $\mu[\pi] = \mu[\pi_1]$ if $\pi = \oplus^n \pi_1$ (forcing $\pi_1 = \omega$ and $\eta = \oplus^{n-1} \omega$) and $0$ otherwise. The "in particular" consequences follow by direct inspection. $\square$

From Lemma 3(1) alone we record the tiny base values $\mu[1] = 1$, $\mu[12] = \mu[21] = -1$, $\mu[123] = \mu[321] = 0$, and $\mu[132] = \mu[213] = \mu[231] = \mu[312] = 1$.

---

## 2. Theorem 1 and Theorem 2: Exact Formula for $2413[\gamma, 1, 1, 1]$ and Proof of Conjecture 17

Define the bottom-wedge $H(\eta) := 231 \circledcirc_{1,0} \eta = (m+2, \eta_1, \dots, \eta_m, m+3, m+1)$ for $\eta \in \mathcal{P} \cup \{\varepsilon\}$ ($m = |\eta|$), and define $F(\gamma) := 2413[\gamma, 1, 1, 1] = (\gamma_1 + 1, \dots, \gamma_m + 1, m+3, 1, m+2)$ for $\gamma \in \mathcal{P} \cup \{\varepsilon\}$. Note $H(\varepsilon) = 231$, $F(\varepsilon) = 312$, and $H(\eta)^{-1} = F(\eta^{-1})$ (in $H(\eta)$, value $v \in \{1, \dots, m\}$ sits at position $\eta^{-1}_v + 1$, while $m+1, m+2, m+3$ sit at positions $m+3, 1, m+2$ respectively).

### Theorem 1 (Formula for $H = 231 \circledcirc_{1,0} -$)
For every nonempty permutation $\eta \in \mathcal{P}$,
$$\mu[H(\eta)] = \begin{cases} -3 & \text{if } \eta = 1, \\ 2 & \text{if } \eta = 21, \\ 0 & \text{if } \eta = H(\delta) \text{ for some } \delta \in \mathcal{P} \cup \{\varepsilon\} \text{ (including } \eta = 231\text{)}, \\ -\mu[\eta] & \text{otherwise.} \end{cases}$$

*Proof.* Apply Lemma 2 with $\alpha = 231$, $a = 3$, $i = 1$, $A = \{1, 2, 3\}$. For $\eta$ of length $m \ge 1$, the $8$ subsets $S \subseteq A$ yield:
- $t = 3$: $H_{\{1,2,3\}}(\eta) = H(\eta) = (m+2, \eta, m+3, m+1)$.
- $t = 2$: $H_{\{1,2\}}(\eta) = (m+1, \eta, m+2) = (1 \ominus \eta) \oplus 1$; $H_{\{1,3\}}(\eta) = (m+2, \eta, m+1) = 1 \ominus (\eta \oplus 1)$; $H_{\{2,3\}}(\eta) = (\eta, m+2, m+1) = \eta \oplus 21$.
- $t = 1$: $H_{\{1\}}(\eta) = (m+1, \eta) = 1 \ominus \eta$; $H_{\{2\}}(\eta) = H_{\{3\}}(\eta) = (\eta, m+1) = \eta \oplus 1$.
- $t = 0$: $H_\emptyset(\eta) = \eta$.

Thus for any $\sigma \in \mathcal{P}$ of length $r \ge 1$, membership of $t$ in $T_H(\sigma)$ is:
- $3 \in T_H(\sigma) \iff r \ge 3,\ \sigma_1 = r-1,\ (\sigma_{r-1}, \sigma_r) = (r, r-2)$;
- $2 \in T_H(\sigma) \iff r \ge 2$ and $\bigl[(\sigma_1, \sigma_r) = (r-1, r) \text{ or } (\sigma_1, \sigma_r) = (r, r-1) \text{ or } (\sigma_{r-1}, \sigma_r) = (r, r-1)\bigr]$;
- $1 \in T_H(\sigma) \iff \sigma_1 = r \text{ or } \sigma_r = r$;
- $0 \in T_H(\sigma)$ always.

For $m \ge 1$, the $6$ distinct proper candidates $H_S(\eta)$ ($S \in \{\{1,2\}, \{1,3\}, \{2,3\}, \{1\}, \{2\}, \emptyset\}$) are pairwise distinct: the three of length $m+2 \ge 3$ have distinct triples $(\sigma_1 = m+2?,\ \sigma_{m+2}) \in \{(\text{no}, m+2), (\text{yes}, m+1), (\text{no}, m+1)\}$, and the two of length $m+1 \ge 2$ end in $\eta_m \le m$ vs. $m+1$. Their membership conditions $t_H^*(H_S(\eta)) = |S|$ in $R_H(\eta)$ are:
1. $H_{\{1,2\}}, H_{\{1,3\}}, H_{\{2,3\}}$ (length $r = m+2$): last entry is $r$ or $r-1$ (never $r-2$), so $3 \notin T_H$; **always** in $R_H(\eta)$.
2. $H_{\{1\}} = (m+1, \eta)$ ($r = m+1$): $\sigma_1 = r \ne r-1$, so $3 \notin T_H$ and $(\sigma_1, \sigma_r) \ne (r-1, r)$. It satisfies $(\sigma_1, \sigma_r) = (r, r-1)$ iff $\eta_m = m$, and $(\sigma_{r-1}, \sigma_r) = (r, r-1)$ only when $r = 2$ (i.e. $m = 1, \eta_1 = 1 = m$). Hence $H_{\{1\}} \in R_H(\eta) \iff \eta_m \ne m$.
3. $H_{\{2\}} = (\eta, m+1)$ ($r = m+1$): $\sigma_r = r$, so $2 \in T_H \iff (\sigma_1, \sigma_r) = (r-1, r) \iff \eta_1 = m$. Hence $H_{\{2\}} \in R_H(\eta) \iff \eta_1 \ne m$.
4. $H_\emptyset = \eta$: in $R_H(\eta) \iff t_H^*(\eta) = 0 \iff \eta_1 \ne m$, $\eta_m \ne m$, $(\eta_{m-1}, \eta_m) \ne (m, m-1)$ (i.e. $\eta \ne \delta \oplus 21$), and $\eta \ne H(\delta)$ for all $\delta \in \mathcal{P} \cup \{\varepsilon\}$.

We now evaluate $\mu[H(\eta)] = -\sum_{\sigma \in R_H(\eta)} \mu[\sigma]$ via Lemma 3 (using $\omega = 21$, $\mu[21] = -1$):
- **Case 1 ($m = 1$, $\eta = 1$):** $R_H(1) = \{213, 312, 132\}$, so $\mu[H(1)] = -(1 + 1 + 1) = -3$.
- **Case 2 ($m \ge 2$, $\eta_m = m$):** Here $\eta_1 \ne m$, so $R_H(\eta) = \{H_{\{1,2\}}, H_{\{1,3\}}, H_{\{2,3\}}, H_{\{2\}}\}$. By Lemma 3(1), $\mu[H_{\{1,2\}}] = -\mu[1 \ominus \eta] = +\mu[\eta]$, while $\mu[H_{\{2\}}] = \mu[\eta \oplus 1] = 0$ and $\mu[H_{\{1,3\}}] = -\mu[\eta \oplus 1] = 0$. Since $m \ge 2$ and $\eta_m = m$, $\eta$ ends in a block $1$, so Lemma 3(2) gives $\mu[H_{\{2,3\}}] = \mu[\eta \oplus 21] = 0$. Thus $\mu[H(\eta)] = -\mu[\eta]$.
- **Case 3 ($m \ge 2$, $\eta_1 = m$):** Here $\eta_m \ne m$, so $R_H(\eta) = \{H_{\{1,2\}}, H_{\{1,3\}}, H_{\{2,3\}}, H_{\{1\}}\}$. By Lemma 3(1), $\mu[H_{\{1\}}] = \mu[1 \ominus \eta] = 0$, $\mu[H_{\{1,2\}}] = -\mu[1 \ominus \eta] = 0$, and $\mu[H_{\{1,3\}}] = -\mu[\eta \oplus 1] = +\mu[\eta]$. Since $\eta_1 = m$, $\eta$ is sum-indecomposable of length $m \ge 2$. By Lemma 3(2), $\mu[\eta \oplus 21] = -1$ if $\eta = 21$ (giving $\mu[H(21)] = -((-1) + (-1)) = 2$) and $0$ if $m \ge 3$ (giving $\mu[H(\eta)] = -\mu[\eta]$).
- **Case 4 ($m \ge 3$, $\eta_1 \ne m$ and $\eta_m \ne m$):** Here $H_{\{1,2\}}, H_{\{1,3\}}, H_{\{1\}}, H_{\{2\}}$ all lie in $R_H(\eta)$ and contribute $\mu[\eta] + \mu[\eta] - \mu[\eta] - \mu[\eta] = 0$ by Lemma 3(1). Thus $\mu[H(\eta)] = -\bigl(\mu[\eta \oplus 21] + \mathbf{1}[\eta \in R_H(\eta)] \mu[\eta]\bigr)$. Note that $\eta = \delta \oplus 21$ ($\delta \in \mathcal{P}$, ending in $m-1$) and $\eta = H(\delta)$ ($\delta \in \mathcal{P} \cup \{\varepsilon\}$, ending in $m-2$) are disjoint, and $\eta \notin \{1, 21\}$:
  - If $\eta = \delta \oplus 21$ ($\delta \in \mathcal{P}$): $\eta \notin R_H(\eta)$ and $\mu[\eta \oplus 21] = \mu[\eta]$ by Lemma 3(2), so $\mu[H(\eta)] = -\mu[\eta]$.
  - If $\eta = H(\delta)$ ($\delta \in \mathcal{P} \cup \{\varepsilon\}$): $\eta \notin R_H(\eta)$ and $\mu[\eta \oplus 21] = 0$ by Lemma 3(2), so $\mu[H(\eta)] = 0$.
  - Otherwise: $\eta \in R_H(\eta)$ and $\mu[\eta \oplus 21] = 0$ by Lemma 3(2), so $\mu[H(\eta)] = -\mu[\eta]$. $\square$

### Theorem 2 (Formula for $F(\gamma) = 2413[\gamma, 1, 1, 1]$ and Resolution of Conjecture 17)
For every nonempty permutation $\gamma \in \mathcal{P}$,
$$\mu[F(\gamma)] = \begin{cases} -3 & \text{if } \gamma = 1, \\ 2 & \text{if } \gamma = 21, \\ 0 & \text{if } \gamma = F(\delta) \text{ for some } \delta \in \mathcal{P} \cup \{\varepsilon\} \text{ (including } \gamma = 312\text{)}, \\ -\mu[\gamma] & \text{otherwise.} \end{cases}$$
Consequently, for every nonempty permutation $\beta \in \mathcal{P}$ and every $(i, j) \in \{(0,1), (0,2), (1,1), (1,2)\}$, with $\pi = 2413 \circledcirc_{i,j} \beta$ and $\tau \in \mathcal{P}$ ranging over nonempty permutations:
$$\mu[\pi] = \begin{cases} 2 & \text{if } \beta = 1 \text{ and } (i, j) \in \{(0,2), (1,1)\}, \\ 0 & \text{if } (i, j) = (0,1) \text{ and } \beta = \tau \oplus 1, \\ 0 & \text{if } (i, j) = (0,2) \text{ and } \beta = \tau \ominus 1, \\ 0 & \text{if } (i, j) = (1,1) \text{ and } (\beta = 1 \ominus \tau \text{ or } \beta = 12), \\ 0 & \text{if } (i, j) = (1,2) \text{ and } \beta = 1 \oplus \tau, \\ \mu[\beta] & \text{otherwise.} \end{cases}$$

*Proof.* Since $F(\gamma) = H(\gamma^{-1})^{-1}$, inversion preserves $\mu$, $1^{-1} = 1$, $21^{-1} = 21$, and $\gamma^{-1} = H(\delta) \iff \gamma = F(\delta^{-1})$ (mapping $\delta = \varepsilon$ to $\gamma = 231^{-1} = 312$), the formula for $\mu[F(\gamma)]$ follows directly from Theorem 1.

Now let $\beta$ have length $m \ge 1$. Directly from Marchant's definition of $\circledcirc_{i,j}$ (`main.tex:2125–2140`), setting $\alpha = 2413$:
- $2413 \circledcirc_{0,1} \beta = (\beta_1+1, \dots, \beta_m+1, m+2, m+4, 1, m+3) = F(\beta \oplus 1)$;
- $2413 \circledcirc_{0,2} \beta = (\beta_1+2, \dots, \beta_m+2, 2, m+4, 1, m+3) = F(\beta \ominus 1)$;
- $2413 \circledcirc_{1,1} \beta = (m+2, \beta_1+1, \dots, \beta_m+1, m+4, 1, m+3) = F(1 \ominus \beta)$;
- $2413 \circledcirc_{1,2} \beta = (2, \beta_1+2, \dots, \beta_m+2, m+4, 1, m+3) = F(1 \oplus \beta)$.

In all four cases, write $\gamma \in \{\beta \oplus 1, \beta \ominus 1, 1 \ominus \beta, 1 \oplus \beta\}$, of length $m + 1 \ge 2$:
- $\gamma \ne 1$ (since $|\gamma| \ge 2$).
- $\gamma$ has a corner ($\gamma_1 \in \{1, m+1\}$ or $\gamma_{m+1} \in \{1, m+1\}$). For $|\delta| = d \ge 1$, $F(\delta)$ has length $d+3$, first entry $\delta_1 + 1 \in \{2, \dots, d+1\}$, and last entry $d + 2$, so $F(\delta)$ has no corners. Hence $\gamma \ne F(\delta)$ for all $\delta \in \mathcal{P}$.
- $\gamma = 21$ occurs iff $\beta = 1$ and $\gamma \in \{\beta \ominus 1, 1 \ominus \beta\}$, i.e. $(i, j) \in \{(0,2), (1,1)\}$, giving $\mu[\pi] = 2$.
- $\gamma = F(\varepsilon) = 312$ has a unique corner $\gamma_1 = 3$, so $\gamma = 312$ occurs iff $\gamma = 1 \ominus \beta$ with $\beta = 12$, i.e. $(i, j) = (1,1)$ and $\beta = 12$, giving $\mu[\pi] = 0$.
- In all remaining cases, $\mu[\pi] = -\mu[\gamma]$, and applying Lemma 3(1) to $\gamma$ gives $0$ in the four long-corner cases ($\beta = \tau \oplus 1$ for $(0,1)$, $\tau \ominus 1$ for $(0,2)$, $1 \ominus \tau$ for $(1,1)$, $1 \oplus \tau$ for $(1,2)$, with $\tau \in \mathcal{P}$) and $-(-\mu[\beta]) = \mu[\beta]$ otherwise (including $\beta = 1$ at $(0,1)$ and $(1,2)$, where $\gamma = 12$ and $-\mu[12] = 1 = \mu[1]$). $\square$

---

## 3. Theorem 3: Proof of Conjecture 18 ($2413 \circledcirc_{1,0} \beta$)

Define $G(\beta) := 2413 \circledcirc_{1,0} \beta = (m+2, \beta_1, \dots, \beta_m, m+4, m+1, m+3)$ for $\beta \in \mathcal{P} \cup \{\varepsilon\}$ ($m = |\beta|$), so $G(\varepsilon) = 2413$.

### Theorem 3 (Resolution of Conjecture 18)
For every nonempty permutation $\beta \in \mathcal{P}$,
$$\mu[G(\beta)] = \begin{cases} 6 & \text{if } \beta = 1, \\ -2 & \text{if } \beta = 21, \\ 0 & \text{if } \beta = 312, \\ 2\mu[\beta] & \text{if } \beta = G(\delta) \text{ for some } \delta \in \mathcal{P} \cup \{\varepsilon\} \text{ (including } \beta = 2413, \text{ where } \mu = -6\text{)}, \\ \mu[\beta] & \text{otherwise.} \end{cases}$$

*Proof.* Apply Lemma 2 with $\alpha = 2413$, $a = 4$, $i = 1$, $A = \{1, 2, 3, 4\}$. For $\beta$ of length $m \ge 1$, the $16$ subsets $S \subseteq A$ yield $G_A(\beta) = G(\beta)$ and $15$ proper subsets collapsing to $11$ distinct canonical representatives (since $G_{\{1,4\}} = G_{\{1,2\}}$, $G_{\{2,4\}} = G_{\{2,3\}}$, and $G_{\{3\}} = G_{\{4\}} = G_{\{2\}}$):

| $t$ | Rep. $S$ | $G_S(\beta)$ (explicit) | Algebraic form |
| :-: | :-: | :--- | :--- |
| $3$ | $\{2,3,4\}$ | $(\beta, m+3, m+1, m+2)$ | $\beta \oplus 312$ |
| $3$ | $\{1,3,4\}$ | $(m+2, \beta, m+1, m+3)$ | $(1 \ominus (\beta \oplus 1)) \oplus 1 = G_{\{1,3\}}(\beta) \oplus 1$ |
| $3$ | $\{1,2,4\}$ | $(m+1, \beta, m+3, m+2)$ | $(1 \ominus \beta) \oplus 21$ |
| $3$ | $\{1,2,3\}$ | $(m+2, \beta, m+3, m+1)$ | $H(\beta)$ |
| $2$ | $\{1,2\}$ | $(m+1, \beta, m+2)$ | $(1 \ominus \beta) \oplus 1 = G_{\{1\}}(\beta) \oplus 1$ |
| $2$ | $\{1,3\}$ | $(m+2, \beta, m+1)$ | $1 \ominus (\beta \oplus 1)$ |
| $2$ | $\{2,3\}$ | $(\beta, m+2, m+1)$ | $\beta \oplus 21$ |
| $2$ | $\{3,4\}$ | $(\beta, m+1, m+2)$ | $\beta \oplus 1 \oplus 1$ |
| $1$ | $\{1\}$ | $(m+1, \beta)$ | $1 \ominus \beta$ |
| $1$ | $\{2\}$ | $(\beta, m+1)$ | $\beta \oplus 1$ |
| $0$ | $\emptyset$ | $\beta$ | $\beta$ |

*Pairwise distinctness ($m \ge 1$):* At $t = 3$ (length $r = m+3 \ge 4$), the four suffixes $(\sigma_{r-2}, \sigma_{r-1}, \sigma_r)$ and first entries give distinct values: $\sigma_r = r$ only for $\{1,3,4\}$; $\sigma_r = r-2$ only for $\{1,2,3\}$; among $\{2,3,4\}$ and $\{1,2,4\}$ (both $\sigma_r = r-1$), $\sigma_{r-1}$ is $r-2$ vs. $r$. At $t = 2$ (length $r = m+2 \ge 3$), $(\sigma_1, \sigma_{r-1}, \sigma_r)$ are pairwise distinct since every entry of $\beta$ is $\le r-2$. At $t = 1$ (length $r = m+1 \ge 2$), $\sigma_1 = r$ vs. $\sigma_r = r$. Hence all $11$ permutations are pairwise distinct for every $m \ge 1$.

*Characterization of $T_G(\sigma)$ (for $\sigma \in \mathcal{P}$ of length $r \ge 1$):*
- $4 \in T_G(\sigma) \iff r \ge 4,\ \sigma_1 = r-2,\ (\sigma_{r-2}, \sigma_{r-1}, \sigma_r) = (r, r-3, r-1)$ (i.e. $\sigma = G(\delta)$ for $\delta \in \mathcal{P} \cup \{\varepsilon\}$).
- $3 \in T_G(\sigma) \iff r \ge 3$ and one of: $(\sigma_{r-2}, \sigma_{r-1}, \sigma_r) = (r, r-2, r-1)$; $\sigma_1 = r-1$ and $(\sigma_{r-1}, \sigma_r) = (r-2, r)$; $\sigma_1 = r-2$ and $(\sigma_{r-1}, \sigma_r) = (r, r-1)$; $\sigma_1 = r-1$ and $(\sigma_{r-1}, \sigma_r) = (r, r-2)$.
- $2 \in T_G(\sigma) \iff r \ge 2$ and one of: $(\sigma_1, \sigma_r) \in \{(r-1, r), (r, r-1)\}$; $(\sigma_{r-1}, \sigma_r) \in \{(r, r-1), (r-1, r)\}$.
- $1 \in T_G(\sigma) \iff \sigma_1 = r \text{ or } \sigma_r = r$.

*Exact membership $G_S(\beta) \in R_G(\beta)$ (i.e. $t_G^*(G_S(\beta)) = |S|$) for $m \ge 1$:*
1. $\{2,3,4\}$ ($r = m+3$): $\sigma_1 = \beta_1 \le m < r-2$, so $4 \notin T_G$. **Always** in $R_G(\beta)$.
2. $\{1,3,4\}$ ($r = m+3$): $\sigma_r = r \ne r-1$, so $4 \notin T_G$. **Always** in $R_G(\beta)$.
3. $\{1,2,4\}$ ($r = m+3$): $\sigma_{r-1} = r \ne r-3$, so $4 \notin T_G$. **Always** in $R_G(\beta)$.
4. $\{1,2,3\}$ ($r = m+3$): $\sigma_r = r-2 \ne r-1$, so $4 \notin T_G$. **Always** in $R_G(\beta)$.
5. $\{1,2\}$ ($r = m+2$): $\sigma_r = r$, so $4 \notin T_G$, and $3 \in T_G$ iff the $\{1,3,4\}$-pattern holds, i.e. $\sigma_{r-1} = r-2 = m \iff \beta_m = m$. Thus $\{1,2\} \in R_G(\beta) \iff \beta_m \ne m$.
6. $\{1,3\}$ ($r = m+2$): $\sigma_1 = r$, so $4 \notin T_G$ and none of $\{1,3,4\}, \{1,2,4\}, \{1,2,3\}$ holds; the $\{2,3,4\}$-pattern requires $\sigma_{r-2} = r = \sigma_1$, i.e. $r = 3$ ($m = 1$, where $\sigma = 312$). Thus $\{1,3\} \in R_G(\beta) \iff m \ge 2$.
7. $\{2,3\}$ ($r = m+2$): $(\sigma_{r-1}, \sigma_r) = (r, r-1)$, so $4 \notin T_G$ and among $t = 3$ only the $\{1,2,4\}$-pattern can hold, iff $\sigma_1 = r-2 = m \iff \beta_1 = m$. Thus $\{2,3\} \in R_G(\beta) \iff \beta_1 \ne m$.
8. $\{3,4\}$ ($r = m+2$): $\sigma_r = r$ and $\sigma_1 = \beta_1 \le m < r-1$, so $3, 4 \notin T_G$. **Always** in $R_G(\beta)$.
9. $\{1\}$ ($r = m+1$): $\sigma_1 = r$, so $4 \notin T_G$. For $3 \in T_G$, only $\{2,3,4\}$ can hold, forcing $r = 3$ ($m = 2$) and $\sigma = 312$ (i.e. $\beta = 12$, where $\beta_2 = 2 = m$). For $2 \in T_G$, $\{1,2\}$ fails ($\sigma_1 \ne r-1$); $\{2,3\}, \{3,4\}$ require $r \in \{\sigma_{r-1}, \sigma_r\}$, possible only if $r = 2$ ($m = 1$, $\beta = 1$, where $\beta_1 = 1 = m$); and $\{1,3\}$ holds iff $\sigma_r = r-1 = m \iff \beta_m = m$. Thus $\{1\} \in R_G(\beta) \iff \beta_m \ne m$.
10. $\{2\}$ ($r = m+1$): $\sigma_r = r$, so $4 \notin T_G$. The only $t \in \{2, 3\}$ patterns with $\sigma_r = r$ are $\{1,3,4\}$ (which implies $\sigma_1 = r-1$), $\{1,2\}$ ($\sigma_1 = r-1 \iff \beta_1 = m$), and $\{3,4\}$ ($\sigma_{r-1} = r-1 \iff \beta_m = m$). Thus $\{2\} \in R_G(\beta) \iff \beta_1 \ne m \text{ and } \beta_m \ne m$.
11. $\emptyset$ ($r = m$): $\beta \in R_G(\beta) \iff t_G^*(\beta) = 0$.

*Universal cancellations for all $m \ge 1$:*
- **$\{3,4\}$:** $\mu[\beta \oplus 1 \oplus 1] = 0$ by Lemma 3(1) (since $m \ge 1$, $\beta \oplus 1$ has length $m+1 \ge 2$ and ends in $m+1$).
- **$\{1,2\}$ and $\{1\}$:** Both belong to $R_G(\beta)$ iff $\beta_m \ne m$. Since $G_{\{1\}}(\beta) = (m+1, \beta)$ ends in $\beta_m \le m < m+1$, Lemma 3(1) gives $\mu[G_{\{1,2\}}(\beta)] = \mu[G_{\{1\}}(\beta) \oplus 1] = -\mu[G_{\{1\}}(\beta)]$. Hence their combined contribution to $\sum_{R_G(\beta)} \mu[\sigma]$ is **identically $0$** for all $m \ge 1$.
- **$\{1,3,4\}$ and $\{1,3\}$ (for $m \ge 2$):** Both belong to $R_G(\beta)$ for all $m \ge 2$. Since $G_{\{1,3\}}(\beta) = (m+2, \beta, m+1)$ ends in $m+1 < m+2$, Lemma 3(1) gives $\mu[G_{\{1,3,4\}}(\beta)] = \mu[G_{\{1,3\}}(\beta) \oplus 1] = -\mu[G_{\{1,3\}}(\beta)]$. Hence their combined contribution is **identically $0$** for all $m \ge 2$.
- **$\{1,2,4\}$ (for $m \ge 2$):** Here $1 \ominus \beta$ starts with its maximum $m+1 \ge 3$, so it is sum-indecomposable with $|1 \ominus \beta| \ge 3$. By Lemma 3(2) ($\omega = 21$), $\mu[(1 \ominus \beta) \oplus 21] = 0$ for all $m \ge 2$.

*Base cases $m \in \{1, 2, 3\}$:*
- **$m = 1$ ($\beta = 1$):** Here $R_G(1) = \{G_{\{2,3,4\}}(1), G_{\{1,3,4\}}(1), G_{\{1,2,4\}}(1), G_{\{1,2,3\}}(1), G_{\{3,4\}}(1)\} = \{1423, 3124, 2143, 3142, 123\}$. By Lemma 3(1), $\mu[1423] = \mu[1 \oplus 312] = -1$, $\mu[3124] = \mu[312 \oplus 1] = -1$, $\mu[123] = 0$; by Lemma 3(2), $\mu[2143] = \mu[21 \oplus 21] = -1$; by Theorem 1, $\mu[3142] = \mu[H(1)] = -3$. Hence $\mu[G(1)] = -(-1 - 1 - 1 - 3 + 0) = 6$.

For all $m \ge 2$, after the universal cancellations above, only at most five terms remain:
$$\mu[G(\beta)] = -\Bigl(\mu[\beta \oplus 312] + \mu[H(\beta)] + \mathbf{1}[\beta_1 \ne m]\mu[\beta \oplus 21] + \mathbf{1}[\beta_1 \ne m \land \beta_m \ne m]\mu[\beta \oplus 1] + \mathbf{1}[t_G^*(\beta) = 0]\mu[\beta]\Bigr). \tag{$\dagger$}$$
Note both $21$ and $312$ are sum-indecomposable with $\mu[21] = -1$ and $\mu[312] = 1$.

- **$m \in \{2, 3\}$ (all $8$ permutations checked directly from $(\dagger)$, Lemma 3, and Theorem 1):**

| $\beta$ | $\mu[\beta]$ | $\mu[\beta \oplus 312]$ | $\mu[H(\beta)]$ | $\{2,3\}$-term | $\{2\}$-term | $\emptyset$-term | $\mu[G(\beta)]$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $12$ | $-1$ | $0$ | $+1$ | $0$ | — | — | $-1$ |
| $21$ | $-1$ | $0$ | $+2$ | — | — | — | $-2$ |
| $123$ | $0$ | $0$ | $0$ | $0$ | — | — | $0$ |
| $132$ | $1$ | $0$ | $-1$ | $+1$ | $-1$ | — | $1$ |
| $213$ | $1$ | $0$ | $-1$ | $0$ | — | — | $1$ |
| $231$ | $1$ | $0$ | $0$ | $0$ | $-1$ | — | $1$ |
| $312$ | $1$ | $+1$ | $-1$ | — | — | — | $0$ |
| $321$ | $0$ | $0$ | $0$ | — | — | — | $0$ |

(Here "—" marks an excluded indicator. In particular, $132 = 1 \oplus 21$ has $t_G^* = 2$, $231 = H(\varepsilon)$ has $t_G^* = 3$ and $\mu[H(231)] = 0$, $21$ has $\mu[H(21)] = 2$, and $312$ has $\beta_1 = 3$ and $\mu[312 \oplus 312] = 1$.)

- **General case $m \ge 4$:** Since $m \ge 4$, we have $\beta \notin \{1, 21, 231, 312\}$, so Theorem 1 gives $\mu[H(\beta)] = 0$ if $\beta = H(\delta)$ ($\delta \in \mathcal{P}$) and $\mu[H(\beta)] = -\mu[\beta]$ otherwise.
  - **Case 1 ($\beta_1 = m$ or $\beta_m = m$):** Both the $\{2\}$- and $\emptyset$-terms are excluded. Moreover $\beta$ cannot equal $H(\delta)$ (which has $\beta_1 = m-1$ and $\beta_m = m-2$), so $\mu[H(\beta)] = -\mu[\beta]$, and $\beta$ cannot equal $\delta \oplus 312$ for $\delta \in \mathcal{P}$ (which has $\beta_m = m-1$ and $\beta_1 \le m-3$), so $\mu[\beta \oplus 312] = 0$ by Lemma 3(2). For the $\{2,3\}$-term: if $\beta_1 = m$ it is excluded; if $\beta_m = m$, then $\beta$ ends in a block $1$, so $\mu[\beta \oplus 21] = 0$ by Lemma 3(2). Hence $(\dagger)$ yields $\mu[G(\beta)] = -(-\mu[\beta]) = \mu[\beta]$.
  - **Case 2 ($\beta_1 \ne m$ and $\beta_m \ne m$):** Both $\{2,3\}$ and $\{2\}$ are included, and Lemma 3(1) gives $\mu[\beta \oplus 1] = -\mu[\beta]$ (since $\beta_m \ne m$). Because $\beta_1 \ne m$ and $\beta_m \ne m$, the only ways $t_G^*(\beta) > 0$ can occur are the four forms below (checked against the characterization of $T_G(\beta)$):
    1. $\beta = \delta \oplus 21$ ($\delta \in \mathcal{P}$): $(\beta_{m-1}, \beta_m) = (m, m-1)$;
    2. $\beta = \delta \oplus 312$ ($\delta \in \mathcal{P}$): $(\beta_{m-2}, \beta_{m-1}, \beta_m) = (m, m-2, m-1)$;
    3. $\beta = H(\delta)$ ($\delta \in \mathcal{P}$): $\beta_1 = m-1,\ (\beta_{m-1}, \beta_m) = (m, m-2)$;
    4. $\beta = G(\delta)$ ($\delta \in \mathcal{P} \cup \{\varepsilon\}$, including $\beta = G(\varepsilon) = 2413$): $\beta_1 = m-2,\ (\beta_{m-2}, \beta_{m-1}, \beta_m) = (m, m-3, m-1)$.

    Inspecting $(\beta_{m-1}, \beta_m)$ shows these four subcases are pairwise disjoint:
    - **Subcase 2a ($\beta = \delta \oplus 21$):** $\emptyset$ excluded; by Lemma 3(2), $\mu[\beta \oplus 312] = 0$ and $\mu[\beta \oplus 21] = \mu[\beta]$; $\mu[H(\beta)] = -\mu[\beta]$. Thus $(\dagger) = -(0 - \mu[\beta] + \mu[\beta] - \mu[\beta] + 0) = \mu[\beta]$.
    - **Subcase 2b ($\beta = \delta \oplus 312$):** $\emptyset$ excluded; by Lemma 3(2), $\mu[\beta \oplus 312] = \mu[\beta]$ and $\mu[\beta \oplus 21] = 0$; $\mu[H(\beta)] = -\mu[\beta]$. Thus $(\dagger) = -(\mu[\beta] - \mu[\beta] + 0 - \mu[\beta] + 0) = \mu[\beta]$.
    - **Subcase 2c ($\beta = H(\delta)$):** $\emptyset$ excluded; by Lemma 3(2), $\mu[\beta \oplus 312] = \mu[\beta \oplus 21] = 0$; by Theorem 1, $\mu[H(\beta)] = 0$. Thus $(\dagger) = -(0 + 0 + 0 - \mu[\beta] + 0) = \mu[\beta]$.
    - **Subcase 2d ($\beta = G(\delta)$, $\delta \in \mathcal{P} \cup \{\varepsilon\}$):** $\emptyset$ excluded; by Lemma 3(2), $\mu[\beta \oplus 312] = \mu[\beta \oplus 21] = 0$; $\mu[H(\beta)] = -\mu[\beta]$. Thus $(\dagger) = -(0 - \mu[\beta] + 0 - \mu[\beta] + 0) = 2\mu[\beta]$. (For $\delta = \varepsilon$, $\beta = 2413 = F(1)$ has $\mu[2413] = -3$ by Theorem 2, giving $\mu[G(2413)] = -6$.)
    - **Subcase 2e (none of 2a–2d, so $t_G^*(\beta) = 0$):** $\emptyset$ included (contributes $+\mu[\beta]$); by Lemma 3(2), $\mu[\beta \oplus 312] = \mu[\beta \oplus 21] = 0$; $\mu[H(\beta)] = -\mu[\beta]$. Thus $(\dagger) = -(0 - \mu[\beta] + 0 - \mu[\beta] + \mu[\beta]) = \mu[\beta]$. $\square$
