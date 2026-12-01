# Counterexample to Bienvenu–Hölzl–Porter–Shafer Question `q-ex-nihilo-w2r`

We answer Question `\ref{q-ex-nihilo-w2r}` of Bienvenu, Hölzl, Porter, and Shafer (`arXiv:1310.5133v2`, `SemiMeasures.tex` `L1203–1205`; NDJFL 2017, `10.1215/00294527-3839446`) in the **negative**:

> **Theorem (Negative Answer to Question `q-ex-nihilo-w2r`).** There exist a Turing functional $\Phi \subseteq 2^{<\omega} \times 2^{<\omega}$ inducing a left-c.e. semi-measure $\rho := \lambda_\Phi$ and a sequence $Y_0 \in \wtwor_\rho$ such that $\Phi^{-1}(\{Y_0\}) \cap \wtwor = \emptyset$ (in fact, $\Phi^{-1}(\{Y_0\}) = \{0^\omega \oplus Y_0\}$, whose sole member is not even Martin-Löf random).

## 1. Construction of $Y_0 \in \wtwor \setminus \twomlr$

First we give a self-contained proof that $\wtwor \setminus \twomlr \neq \emptyset$. Fix a universal Martin-Löf test $(\hat{\mathcal{U}}_i)_{i \in \omega}$ for Lebesgue measure $\lambda$, so $\mathcal{P}_0 := (\hat{\mathcal{U}}_1)^c \subseteq \mlr$ is a non-empty $\Pi^0_1$ class (with $\lambda(\mathcal{P}_0) \ge 1/2$). Fix a universal $\emptyset'$-Martin-Löf test $(\mathcal{V}_k)_{k \in \omega}$ (each $\mathcal{V}_k$ is uniformly $\Sigma^0_1(\emptyset')$ with $\lambda(\mathcal{V}_k) \le 2^{-k}$, so $\twomlr = 2^\omega \setminus \bigcap_{k \in \omega} \mathcal{V}_k$). Note that every $\Delta^0_2$ sequence $L \in 2^\omega$ belongs to $\bigcap_{k \in \omega} \mathcal{V}_k$: indeed, $(\llb \{L \upharpoonright k\} \rrb)_{k \in \omega}$ is a $\emptyset'$-Martin-Löf test covering $\{L\}$.

Let $((e_m, A_m))_{m \in \omega}$ be an enumeration of all pairs consisting of a Turing functional index $e_m$ and a non-computable $\Delta^0_2$ set $A_m \in 2^\omega$. We construct a decreasing sequence of non-empty $\Pi^0_1$ classes $\mathcal{P}_0 \supseteq \mathcal{P}_1 \supseteq \mathcal{P}_2 \supseteq \cdots$ as follows:

- **Even stage $s = 2k$ (forcing membership in $\mathcal{V}_k$):** Let $T \subseteq 2^{<\omega}$ be a computable tree with $\mathcal{P}_{2k} = [T]$ (closed under prefixes). The set of extendible nodes $T^{\mathrm{ext}} := \{\sigma \in T : \mathcal{P}_{2k} \cap \llb \sigma \rrb \neq \emptyset\}$ is $\Pi^0_1$ by compactness ($\sigma \notin T^{\mathrm{ext}}$ iff some depth $d$ has no extensions of $\sigma$ in $T$), hence $\emptyset'$-decidable. Consequently, the leftmost infinite path $L$ of $\mathcal{P}_{2k}$ satisfies $L \le_T \emptyset'$, so $L \in \bigcap_{j \in \omega} \mathcal{V}_j \subseteq \mathcal{V}_k$. Because $\mathcal{V}_k$ is open and $L \in \mathcal{V}_k$, there exists a finite prefix $\sigma \prec L$ such that $\llb \sigma \rrb \subseteq \mathcal{V}_k$. Set $\mathcal{P}_{2k+1} := \mathcal{P}_{2k} \cap \llb \sigma \rrb$. Since $L \in \mathcal{P}_{2k} \cap \llb \sigma \rrb$ and $\llb \sigma \rrb$ is clopen, $\mathcal{P}_{2k+1}$ is a non-empty $\Pi^0_1$ class contained in $\mathcal{V}_k$.

- **Odd stage $s = 2m + 1$ (diagonalizing $\Phi_{e_m}^X \neq A_m$, following Jockusch–Soare 1972):** Let $\mathcal{Q} := \mathcal{P}_{2m+1} = [T_m]$ for a computable tree $T_m \subseteq 2^{<\omega}$ closed under prefixes.
  - *Case A:* If there exist $n \in \omega$ and $\tau \in 2^{<\omega}$ such that $\Phi_{e_m}^\tau(n)\downarrow = 1 - A_m(n)$ and $\mathcal{Q} \cap \llb \tau \rrb \neq \emptyset$, set $\mathcal{P}_{2m+2} := \mathcal{Q} \cap \llb \tau \rrb$. Then $\mathcal{P}_{2m+2}$ is a non-empty $\Pi^0_1$ class on which $\Phi_{e_m}^X(n) \neq A_m(n)$.
  - *Case B:* Otherwise, for every $X \in \mathcal{Q}$ and every $n \in \omega$, whenever $\Phi_{e_m}^X(n)\downarrow$ we have $\Phi_{e_m}^X(n) = A_m(n)$. Notice that there must exist $n_0 \in \omega$ and $X \in \mathcal{Q}$ such that $\Phi_{e_m}^X(n_0)\uparrow$: indeed, if $\Phi_{e_m}^X(n)\downarrow = A_m(n)$ for every $X \in \mathcal{Q}$ and every $n \in \omega$, then for each $n$ and $b = A_m(n)$ the computable subtree
    $$T'(n, b) := \{\sigma \in T_m : \Phi_{e_m, |\sigma|}^\sigma(n)\uparrow \;\vee\; \Phi_{e_m, |\sigma|}^\sigma(n) \neq b\}$$
    would have no infinite path (as $[T'(n,b)] \subseteq [T_m] = \mathcal{Q}$), hence by König's Lemma would be finite, so there would exist $t \in \omega$ with $T'(n, b) \cap 2^t = \emptyset$ (every $\sigma \in T_m \cap 2^t$ halts in $\le t$ steps with output $b$). Conversely, for $1 - b$ no $t$ can satisfy $T'(n, 1-b) \cap 2^t = \emptyset$ because $\mathcal{Q} \neq \emptyset$ gives $X \in \mathcal{Q}$ whose prefix $X \upharpoonright t \in T_m \cap 2^t$ halts with output $b \neq 1-b$. Searching computably for the first $(t, b)$ with $T'(n, b) \cap 2^t = \emptyset$ would therefore compute $A_m(n)$, contradicting non-computability of $A_m$. Thus we may fix $n_0$ such that $\mathcal{P}_{2m+2} := \mathcal{Q} \cap \{X \in 2^\omega : \Phi_{e_m}^X(n_0)\uparrow\}$ is non-empty; since divergence at $n_0$ is a $\Pi^0_1$ condition, $\mathcal{P}_{2m+2}$ is a non-empty $\Pi^0_1$ class on which $\Phi_{e_m}^X \neq A_m$.

By compactness of $2^\omega$, $\bigcap_{s \in \omega} \mathcal{P}_s \neq \emptyset$. Fix any $Y_0 \in \bigcap_{s \in \omega} \mathcal{P}_s$. Then:
1. $Y_0 \in \mathcal{P}_0 \subseteq \mlr$ and $Y_0$ computes no non-computable $\Delta^0_2$ set $A_m$, so $Y_0$ is non-computable and forms a Turing minimal pair with $\emptyset'$. By `Theorem \ref{thm-w2r-minimal-pair}` (`SemiMeasures.tex` `L315–317`), $Y_0 \in \wtwor$.
2. By the even stages, $Y_0 \in \mathcal{P}_{2k+1} \subseteq \mathcal{V}_k$ for every $k \in \omega$, so $Y_0 \notin \twomlr$.

## 2. Construction of the Turing Functional $\Phi$

Let $W$ be a Turing functional enumerating the universal $\emptyset'$-Martin-Löf test $(\mathcal{V}_k)_{k \in \omega}$: specifically, $\mathcal{V}_k = \llb \{\sigma \in 2^{<\omega} : \exists e \in \omega,\; W^{\emptyset'}(k, e)\downarrow = \sigma\} \rrb$ with $\lambda(\mathcal{V}_k) \le 2^{-k}$. Let $K \in 2^\omega$ denote the characteristic function of $\emptyset'$ with a standard computable non-decreasing approximation $(K_s)_{s \in \omega}$ ($K_s \in 2^s$, $K_s(j) \le K_{s+1}(j)$ for $j < s$, and $\lim_{s \to \infty} K_s(j) = K(j)$).

Identify $2^\omega$ with $2^\omega \times 2^\omega$ via the standard bitwise interleaving homeomorphism $(A, B) \mapsto A \oplus B$, where $(A \oplus B)(2j) = A(j)$ and $(A \oplus B)(2j+1) = B(j)$. Notice that for $\alpha, \beta \in 2^L$, $\alpha \oplus \beta \in 2^{2L}$ and $\lambda(\llb \alpha \oplus \beta \rrb) = 2^{-2L} = \lambda(\llb \alpha \rrb)\,\lambda(\llb \beta \rrb)$, so $(A, B) \mapsto A \oplus B$ is a measure-preserving isomorphism from $(2^\omega \times 2^\omega, \lambda \times \lambda)$ to $(2^\omega, \lambda)$.

Define the $\Sigma^0_2$ failure set in $2^\omega \times 2^\omega$:
$$\mathcal{W} := \bigcup_{n \in \omega} \left(\llb 0^n 1 \rrb \times \mathcal{V}_{n+2}\right), \qquad \mathcal{D} := (2^\omega \times 2^\omega) \setminus \mathcal{W}.$$

Fix a computable bijection $\langle n, e, s, u, \sigma \rangle \leftrightarrow m \in \omega$ over $\omega^4 \times 2^{<\omega}$. For each $m = \langle n, e, s, u, \sigma \rangle$ and each $L \in \omega$, define the clopen set $\mathcal{S}_{m, L} \subseteq 2^\omega \times 2^\omega$ computably as follows:
- If $L < \max(n + 1, |\sigma|)$, set $\mathcal{S}_{m, L} := \emptyset$.
- Otherwise, if $W_s^{K_s \upharpoonright u}(n + 2, e)$ does **not** halt within $s$ steps with output $\sigma$ and oracle use $\le u$ (where we require $u \le s$), set $\mathcal{S}_{m, L} := 2^\omega \times 2^\omega$.
- Otherwise ($L \ge \max(n+1, |\sigma|)$ and $W_s^{K_s \upharpoonright u}(n + 2, e)\downarrow = \sigma$ in $\le s$ steps with use $\le u \le s$), set
  $$\mathcal{S}_{m, L} := \begin{cases} 2^\omega \times 2^\omega & \text{if } \exists t \in (s, s + L] \text{ with } K_t \upharpoonright u \neq K_s \upharpoonright u, \\ (2^\omega \times 2^\omega) \setminus (\llb 0^n 1 \rrb \times \llb \sigma \rrb) & \text{otherwise.} \end{cases}$$

Observe that:
1. For every $m$, $\mathcal{S}_{m, L} \subseteq \mathcal{S}_{m, L+1}$ is non-decreasing in $L$, and $\mathcal{S}_m := \bigcup_{L \in \omega} \mathcal{S}_{m, L}$ is $\Sigma^0_1$ uniformly in $m$.
2. Membership $(A, B) \in \mathcal{S}_{m, L}$ depends only on $(A \upharpoonright L, B \upharpoonright L)$ and is computable uniformly in $(m, L, A \upharpoonright L, B \upharpoonright L)$.
3. $(A, B) \in \bigcap_{m \in \omega} \mathcal{S}_m$ if and only if $(A, B) \in \mathcal{D}$:
   - If $(A, B) \notin \mathcal{S}_m$ for $m = \langle n, e, s, u, \sigma \rangle$, then $W_s^{K_s \upharpoonright u}(n+2, e)\downarrow = \sigma$ with use $\le u$, no $t > s$ satisfies $K_t \upharpoonright u \neq K_s \upharpoonright u$ (so $K_s \upharpoonright u = K \upharpoonright u$, hence $\sigma \in W_{n+2}^{\emptyset'}$), and $(A, B) \in \llb 0^n 1 \rrb \times \llb \sigma \rrb \subseteq \llb 0^n 1 \rrb \times \mathcal{V}_{n+2} \subseteq \mathcal{W}$.
   - Conversely, if $(A, B) \in \llb 0^n 1 \rrb \times \mathcal{V}_{n+2}$, there exist $e$, $\sigma \prec B$, and $u$ with $W^{\emptyset'}(n+2, e)\downarrow = \sigma$ using oracle $K \upharpoonright u$. Choosing $s \ge u$ large enough that $K_t \upharpoonright u = K \upharpoonright u$ for all $t \ge s$ and the computation halts in $\le s$ steps gives $(A, B) \notin \mathcal{S}_{\langle n, e, s, u, \sigma \rangle}$.

Now define the c.e. set $\Phi \subseteq 2^{<\omega} \times 2^{<\omega}$ by:
- $(\emptystr, \emptystr) \in \Phi$, and
- for every $L \ge 1$, every $\alpha, \beta \in 2^L$, and every $\ell \in \{1, \dots, L\}$:
  $$(\alpha \oplus \beta, \beta \upharpoonright \ell) \in \Phi \iff (\llb \alpha \rrb \times \llb \beta \rrb) \subseteq \bigcap_{m < \ell} \mathcal{S}_{m, L}.$$

## 3. Verification of All Properties

1. **$\Phi$ is a Turing functional inducing a left-c.e. semi-measure $\rho := \lambda_\Phi$:**
   Clearly $\Phi$ is computably enumerable. If $(\eta, \tau), (\eta', \tau') \in \Phi$ and $\eta \preceq \eta'$, then either one of $\tau, \tau'$ is $\emptystr$ (trivially comparable) or $\eta = \alpha \oplus \beta$ ($|\alpha|=|\beta|=L$), $\eta' = \alpha' \oplus \beta'$ ($|\alpha'|=|\beta'|=L' \ge L$) with $\beta \preceq \beta'$, in which case $\tau$ and $\tau'$ are both prefixes of $\beta'$ and hence comparable. Since $(\emptystr, \emptystr) \in \Phi$, $\lambda_\Phi(\emptystr) = \lambda(\{X : \Phi^X \succeq \emptystr\}) = 1$, so by `Theorem \ref{thm-MachinesInduceSemiMeasures}` (`SemiMeasures.tex` `L385–390`), $\rho := \lambda_\Phi$ is a left-c.e. semi-measure.

2. **Exact domain and output of $\Phi$:**
   For any $X = A \oplus B \in 2^\omega$, every pair $(\eta, \tau) \in \Phi$ with $\eta \prec X$ satisfies $\tau \prec B$. For each $\ell \ge 1$, there exists $\eta \prec X$ with $(\eta, B \upharpoonright \ell) \in \Phi$ if and only if there exists $L \ge \ell$ with $(A, B) \in \bigcap_{m < \ell} \mathcal{S}_{m, L}$, which (by monotonicity of $\mathcal{S}_{m, L}$ in $L$) holds if and only if $(A, B) \in \bigcap_{m < \ell} \mathcal{S}_m$. Therefore:
   $$\dom(\Phi) = \{A \oplus B : (A, B) \in \mathcal{D}\}, \qquad \Phi(A \oplus B) = B \quad \text{for all } A \oplus B \in \dom(\Phi).$$

3. **$Y_0$ has no $\wtwor$ preimage under $\Phi$:**
   Suppose $X = A \oplus B \in \Phi^{-1}(\{Y_0\})$. Then $B = Y_0$ and $(A, Y_0) \in \mathcal{D}$. Because $Y_0 \in \mathcal{V}_{n+2}$ for **every** $n \in \omega$, the condition $(A, Y_0) \notin \mathcal{W}$ forces $A \notin \llb 0^n 1 \rrb$ for every $n \in \omega$. Since $\bigcup_{n \in \omega} \llb 0^n 1 \rrb = 2^\omega \setminus \{0^\omega\}$, we must have $A = 0^\omega$ (and indeed $(0^\omega, Y_0) \in \mathcal{D}$). Thus $\Phi^{-1}(\{Y_0\}) = \{0^\omega \oplus Y_0\}$. Since $0^\omega \oplus Y_0$ is captured by the Martin-Löf test $T_k := \llb \{\sigma \in 2^{2k} : \forall j < k,\; \sigma(2j) = 0\} \rrb$ ($\lambda(T_k) = 2^{-k}$), $0^\omega \oplus Y_0 \notin \mlr$ and hence $0^\omega \oplus Y_0 \notin \wtwor$. Thus $\Phi^{-1}(\{Y_0\}) \cap \wtwor = \emptyset$.

4. **Yet $Y_0 \in \wtwor_\rho$:**
   By `Proposition \ref{prop-rhobar-properties}` (`SemiMeasures.tex` `L913`), the derived Borel measure $\overline\rho$ on $2^\omega$ satisfies, for every string $\sigma \in 2^{<\omega}$,
   $$\overline\rho(\llb \sigma \rrb) = \lambda(\{X \in \dom(\Phi) : \Phi(X) \succeq \sigma\}) = (\lambda \times \lambda)\big(\mathcal{D} \cap (2^\omega \times \llb \sigma \rrb)\big) = \int_{\llb \sigma \rrb} \lambda(\mathcal{D}_B)\, d\lambda(B),$$
   by Tonelli's theorem applied to the Borel ($\Pi^0_2$) set $\mathcal{D}$, where $\mathcal{D}_B := \{A \in 2^\omega : (A, B) \in \mathcal{D}\}$. Since two finite Borel measures on $2^\omega$ agreeing on all cylinders $\{\llb \sigma \rrb : \sigma \in 2^{<\omega}\}$ (note $\overline\rho(2^\omega) = (\lambda \times \lambda)(\mathcal{D}) = \int_{2^\omega} \lambda(\mathcal{D}_B)\, d\lambda(B)$) coincide on all Borel sets, we have for every Borel set $\mathcal{N} \subseteq 2^\omega$:
   $$\overline\rho(\mathcal{N}) = \int_{\mathcal{N}} \lambda(\mathcal{D}_B)\, d\lambda(B).$$
   For each $B \in 2^\omega$, $\mathcal{D}_B = 2^\omega \setminus \bigcup_{n : B \in \mathcal{V}_{n+2}} \llb 0^n 1 \rrb$, so
   $$\lambda(\mathcal{D}_B) = 1 - \sum_{n : B \in \mathcal{V}_{n+2}} 2^{-(n+1)}.$$
   Because $\sum_{n=0}^\infty 2^{-(n+1)} = 1$ has strictly positive summands, $\lambda(\mathcal{D}_B) = 0$ if and only if $B \in \bigcap_{n \in \omega} \mathcal{V}_{n+2}$. Since $\lambda(\mathcal{V}_{n+2}) \le 2^{-(n+2)}$, we have $\lambda\big(\bigcap_{n \in \omega} \mathcal{V}_{n+2}\big) = 0$, so $\lambda(\mathcal{D}_B) > 0$ for $\lambda$-almost every $B \in 2^\omega$.

   Now let $(U_i)_{i \in \omega}$ be any generalized $\rho$-Martin-Löf test (`SemiMeasures.tex` `L794–808`), so $(U_i)_{i \in \omega}$ are uniformly c.e. subsets of $2^{<\omega}$ with $\lim_{i \to \infty} \rho(U_i) = 0$. Set $\mathcal{G}_k := \bigcap_{i \le k} \llb U_i \rrb$ for $k \in \omega$, and $\mathcal{N} := \bigcap_{k \in \omega} \mathcal{G}_k = \bigcap_{i \in \omega} \llb U_i \rrb$. Then $(\mathcal{G}_k)_{k \in \omega}$ is a decreasing uniformly $\Sigma^0_1$ sequence. Since $\overline\rho(\llb E \rrb) \le \rho(E)$ for every $E \subseteq 2^{<\omega}$ (letting $F \subseteq E$ be the prefix-minimal elements of $E$, $\overline\rho(\llb E \rrb) = \sum_{\tau \in F} \overline\rho(\tau) \le \sum_{\tau \in F} \rho(\tau) \le \rho(E)$), we have
   $$\overline\rho(\mathcal{N}) \le \lim_{k \to \infty} \overline\rho(\mathcal{G}_k) \le \lim_{k \to \infty} \overline\rho(\llb U_k \rrb) \le \lim_{k \to \infty} \rho(U_k) = 0.$$
   Hence $\int_{\mathcal{N}} \lambda(\mathcal{D}_B)\, d\lambda(B) = 0$. Because $\lambda(\mathcal{D}_B) > 0$ $\lambda$-a.e., it follows that $\lambda(\mathcal{N}) = 0$. By continuity from above of the finite Borel measure $\lambda$, $\lim_{k \to \infty} \lambda(\mathcal{G}_k) = \lambda(\mathcal{N}) = 0$, so $(\mathcal{G}_k)_{k \in \omega}$ is a generalized $\lambda$-Martin-Löf test. Since $Y_0 \in \wtwor$, $Y_0 \notin \bigcap_{k \in \omega} \mathcal{G}_k = \bigcap_{i \in \omega} \llb U_i \rrb$. As $(U_i)_{i \in \omega}$ was arbitrary, **$Y_0 \in \wtwor_\rho$**.

Taken together, $\Phi$ induces the left-c.e. semi-measure $\rho = \lambda_\Phi$ and $Y_0 \in \wtwor_\rho$, yet there is no $X \in \wtwor$ with $\Phi(X) = Y_0$, refuting Question `\ref{q-ex-nihilo-w2r}`. $\square$
