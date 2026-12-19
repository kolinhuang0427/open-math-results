# Disproof of Aaronson–Drucker (2011) Open Problem (3): Rational Bias Functions Unachievable by Finite-State QFAs

**Target:** `aaronson-drucker-1101.5355-qfa-rational` (Scott Aaronson and Andrew Drucker, *"Advice Coins for Classical and Quantum Computation"*, `arXiv:1101.5355v1`, 27 Jan 2011 / *ICALP 2011*, LNCS 6755:61–72, `ECCC TR11-008`; `qcoin13.tex` §`\ref{OPEN}`, Problem (3)).
**Verifier:** `verify.py` (100% exact SymPy + `fractions.Fraction` verification, zero floats).

---

## Model (`qcoin13.tex`, §§`\ref{qfasec}`–`\ref{coinsubsec}`)

A finite-state coin-flipping quantum finite automaton (QFA) $M$ of dimension $s \ge 1$ operates on a finite-dimensional Hilbert space $\mathcal{H} \cong \mathbb{C}^s$ containing a designated accepting basis state $|\mathrm{Acc}\rangle$. Write $\Gamma_{\mathrm{Acc}} := |\mathrm{Acc}\rangle\langle\mathrm{Acc}|$ and $\mathcal{H}_{\mathrm{work}} := \mathrm{span}\{|\mathrm{Acc}\rangle\}^\perp$ ($\dim \mathcal{H}_{\mathrm{work}} = s - 1$). The machine is specified by:
- an initial density operator $\rho_0 \succeq 0$ on $\mathcal{H}$ with $\mathrm{Tr}(\rho_0) = 1$;
- two CPTP superoperators $\mathcal{E}_0, \mathcal{E}_1$ on $\mathcal{L}(\mathcal{H})$ that each incorporate the projective measurement $\{\Gamma_{\mathrm{Acc}}, I - \Gamma_{\mathrm{Acc}}\}$ and halt upon observing $|\mathrm{Acc}\rangle$ (i.e., $\mathcal{E}_b(\Gamma_{\mathrm{Acc}}) = \Gamma_{\mathrm{Acc}}$ and $\mathcal{E}_b(\rho) = \mathcal{E}_b(\Gamma_{\mathrm{Acc}}\rho\Gamma_{\mathrm{Acc}}) + \mathcal{E}_b((I - \Gamma_{\mathrm{Acc}})\rho(I - \Gamma_{\mathrm{Acc}}))$ for $b \in \{0, 1\}$).

Equivalently, restricting to $\mathcal{H}_{\mathrm{work}}$, each $\mathcal{E}_b$ induces a trace-non-increasing CP map $\mathcal{F}_b : \mathcal{L}(\mathcal{H}_{\mathrm{work}}) \to \mathcal{L}(\mathcal{H}_{\mathrm{work}})$ given by
$$\mathcal{F}_b(\sigma) := (I - \Gamma_{\mathrm{Acc}})\,\mathcal{E}_b(\sigma)\,(I - \Gamma_{\mathrm{Acc}}),$$
satisfying $\mathcal{F}_b(\sigma) \succeq 0$ and $\mathrm{Tr}(\mathcal{F}_b(\sigma)) \le \mathrm{Tr}(\sigma)$ for all $\sigma \succeq 0$. For $p \in [0, 1]$, set $\mathcal{E}_p := p \mathcal{E}_1 + (1 - p) \mathcal{E}_0$ and $\mathcal{F}_p := p \mathcal{F}_1 + (1 - p) \mathcal{F}_0$. Writing $\sigma_0 := (I - \Gamma_{\mathrm{Acc}})\rho_0(I - \Gamma_{\mathrm{Acc}})$, the probability of having accepted by step $t \ge 0$ is
$$a_{M, t}(p) := \langle \mathrm{Acc} | \mathcal{E}_p^t(\rho_0) | \mathrm{Acc} \rangle = 1 - \mathrm{Tr}\bigl(\mathcal{F}_p^t(\sigma_0)\bigr),$$
which is nondecreasing in $t$ and bounded in $[0, 1]$, so $a_M(p) := \lim_{t \to \infty} a_{M, t}(p) \in [0, 1]$ exists for every $p \in [0, 1]$.

*(Note: Theorem 1 below also holds without any change for the alternative convention in which acceptance is measured once upon halting on a coin string $w \in \{0, 1\}^*$, or even for arbitrary countable-state quantum machines, as well as if the machine accepts only at $|\mathrm{Acc}\rangle$ after a separate coin-free initialization step!)*

---

## Main Theorems

### Theorem 1 (Zero-Set Obstruction — Disproof of Open Problem (3))

For **every** coin-flipping QFA $M = (\rho_0, \mathcal{E}_0, \mathcal{E}_1)$ (of *any* finite dimension $s \ge 1$, halting or non-halting), if $a_M(p_0) = 0$ for some $p_0 \in (0, 1)$, then
$$a_M(p) = 0 \qquad \text{for all } p \in [0, 1].$$

**Corollary 1.** The degree-$2$ polynomial
$$a(p) := (2p - 1)^2 = 1 - 4p + 4p^2$$
satisfies $0 \le a(p) \le 1$ for all $p \in [0, 1]$, yet **no** coin-flipping QFA $M$ of *any* finite state count $s$ (not merely $d = 2$ or $\operatorname{poly}(d)$) satisfies $a_M(p) = a(p)$ for all $p \in [0, 1]$. This refutes Open Problem (3) of Aaronson–Drucker (2011) in the negative.

#### Proof of Theorem 1

Since $0 \le a_{M, t}(p_0) \le a_M(p_0) = 0$ for every integer $t \ge 0$ (as $a_{M, t}(p_0)$ is nondecreasing in $t$), we have
$$a_{M, t}(p_0) = 0 \qquad \text{for all } t \ge 0.$$
Expand $\mathcal{E}_{p_0}^t(\rho_0)$ by multilinearity over all binary strings $w = w_1 \cdots w_t \in \{0, 1\}^t$:
$$0 = a_{M, t}(p_0) = \sum_{w \in \{0, 1\}^t} p_0^{|w|}(1 - p_0)^{t - |w|}\,\langle \mathrm{Acc} | \mathcal{E}_{w_t} \cdots \mathcal{E}_{w_1}(\rho_0) | \mathrm{Acc} \rangle,$$
where $|w| := \sum_{i=1}^t w_i$ (and for $t = 0$, the empty product gives $\langle \mathrm{Acc} | \rho_0 | \mathrm{Acc} \rangle = 0$).

Because $\rho_0 \succeq 0$ and $\mathcal{E}_0, \mathcal{E}_1$ are positive maps, $\mathcal{E}_{w_t} \cdots \mathcal{E}_{w_1}(\rho_0) \succeq 0$, so every term $\langle \mathrm{Acc} | \mathcal{E}_{w_t} \cdots \mathcal{E}_{w_1}(\rho_0) | \mathrm{Acc} \rangle$ is nonnegative. Moreover, since $p_0 \in (0, 1)$, every weight $p_0^{|w|}(1 - p_0)^{t - |w|}$ is strictly positive. Therefore,
$$\langle \mathrm{Acc} | \mathcal{E}_{w_t} \cdots \mathcal{E}_{w_1}(\rho_0) | \mathrm{Acc} \rangle = 0 \qquad \text{for all } t \ge 0 \text{ and all } w \in \{0, 1\}^t.$$

Now let $p \in [0, 1]$ be arbitrary (using the convention $0^0 = 1$). For every $t \ge 0$,
$$a_{M, t}(p) = \sum_{w \in \{0, 1\}^t} p^{|w|}(1 - p)^{t - |w|}\,\langle \mathrm{Acc} | \mathcal{E}_{w_t} \cdots \mathcal{E}_{w_1}(\rho_0) | \mathrm{Acc} \rangle = 0.$$
Taking $t \to \infty$ yields $a_M(p) = 0$ for all $p \in [0, 1]$. $\square$

*(Remark on alternative halting-measurement models: If acceptance is defined via a halting probability $h_{\mathrm{acc}}(w) \ge 0$ of halting in an accepting outcome upon reading string $w \in \{0, 1\}^t$, so that $a_M(p) = \sum_{t=0}^\infty \sum_{w \in \{0, 1\}^t} p^{|w|}(1 - p)^{t - |w|} h_{\mathrm{acc}}(w)$, the identical nonnegativity argument gives $a_M(p_0) = 0 \implies h_{\mathrm{acc}}(w) = 0\ \forall w \implies a_M(p) = 0\ \forall p \in [0, 1]$, even for countably infinite-dimensional machines!)*

---

### Theorem 2 (Interior $1$-Set Obstruction — Even for Non-Halting Finite-State QFAs)

For **every** finite-dimensional coin-flipping QFA $M = (\rho_0, \mathcal{E}_0, \mathcal{E}_1)$ (not required to halt with probability $1$), if $a_M(p_0) = 1$ for some $p_0 \in (0, 1)$, then
$$a_M(p) = 1 \qquad \text{for all } p \in (0, 1).$$

**Corollary 2.** The degree-$2$ polynomial
$$a(p) := 4p(1 - p)$$
satisfies $0 \le a(p) \le 1$ on $[0, 1]$ with $a(1/2) = 1$ and $a(1/4) = 3/4 < 1$, so **no** finite-state QFA $M$ of *any* dimension $s$ (even non-halting) achieves $a_M(p) = 4p(1 - p)$. *(Sharpness of the open interval $(0, 1)$: a 3-state non-halting classical PFA that flips one coin to record its value $b \in \{0, 1\}$ and then accepts upon seeing $1 - b$ while looping upon seeing $b$ satisfies $a_M(p) = 1$ for all $p \in (0, 1)$ and $a_M(0) = a_M(1) = 0$.)*

#### Proof of Theorem 2

For each integer $N \ge 0$, define the positive semidefinite operator $S_N := \sum_{t=0}^N \mathcal{F}_{p_0}^t(\sigma_0)$ on $\mathcal{H}_{\mathrm{work}}$ and its support subspace $W_N := \mathrm{supp}(S_N) \subseteq \mathcal{H}_{\mathrm{work}}$ (note $W_N = \mathrm{range}(S_N)$ since $S_N \succeq 0$). The chain $W_0 \subseteq W_1 \subseteq \cdots$ lies inside the finite-dimensional space $\mathcal{H}_{\mathrm{work}}$, so it stabilizes at some finite $N_0 \ge 0$: setting $S := S_{N_0}$ and $W := W_{N_0}$, we have $\mathrm{supp}(\mathcal{F}_{p_0}^t(\sigma_0)) \subseteq W$ for every $t \ge 0$.

Also, since $a_M(p_0) = 1$, we have $\lim_{t \to \infty} \mathrm{Tr}(\mathcal{F}_{p_0}^t(\sigma_0)) = 0$, and therefore
$$\lim_{t \to \infty} \mathrm{Tr}\bigl(\mathcal{F}_{p_0}^t(S)\bigr) = \sum_{j=0}^{N_0} \lim_{t \to \infty} \mathrm{Tr}\bigl(\mathcal{F}_{p_0}^{t+j}(\sigma_0)\bigr) = 0. \tag{1}$$
(If $S = 0$, then $\sigma_0 = 0$, so $\langle \mathrm{Acc} | \rho_0 | \mathrm{Acc} \rangle = 1$ and $a_M(p) = 1$ for all $p \in [0, 1]$ trivially; assume $S \ne 0$ henceforth, so $\lambda_{\min}^+(S) > 0$ exists.)

Now fix any $p \in (0, 1)$, and set
$$M_p := \max\!\left(\frac{p}{p_0},\, \frac{1 - p}{1 - p_0}\right) \ge 1.$$
For every operator $\tau \succeq 0$ on $\mathcal{H}_{\mathrm{work}}$, positivity of $\mathcal{F}_0, \mathcal{F}_1$ yields
$$0 \preceq \mathcal{F}_p(\tau) = \frac{p}{p_0}\, p_0 \mathcal{F}_1(\tau) + \frac{1 - p}{1 - p_0}\, (1 - p_0) \mathcal{F}_0(\tau) \preceq M_p\, \mathcal{F}_{p_0}(\tau). \tag{2}$$

We claim that $\mathrm{supp}(\mathcal{F}_p^t(\sigma_0)) \subseteq W$ for all $t \ge 0$. For $t = 0$, $\mathrm{supp}(\sigma_0) \subseteq W_0 \subseteq W$. Assuming $\mathrm{supp}(\tau) \subseteq W$ for $\tau := \mathcal{F}_p^t(\sigma_0) \succeq 0$, since $S \succeq 0$ ($S \ne 0$) has support $W$ in finite dimension, there exists $c \ge 0$ such that $\tau \preceq c S$ (take $c := \mathrm{Tr}(\tau) / \lambda_{\min}^+(S)$, where $\lambda_{\min}^+(S) > 0$ is the smallest positive eigenvalue of $S$; if $\tau = 0$ then $c = 0$ and $\mathcal{F}_p(0) = 0$ trivially has support $\{0\} \subseteq W$). By positivity and (2),
$$0 \preceq \mathcal{F}_p(\tau) \preceq M_p \mathcal{F}_{p_0}(\tau) \preceq c M_p \mathcal{F}_{p_0}(S) = c M_p \sum_{j=1}^{N_0 + 1} \mathcal{F}_{p_0}^j(\sigma_0),$$
and every term on the right has support in $W$, so $\mathrm{supp}(\mathcal{F}_p(\tau)) \subseteq W$!

Now suppose for contradiction that $a_M(p) < 1$, and put $r := 1 - a_M(p) = \lim_{t \to \infty} \mathrm{Tr}(\mathcal{F}_p^t(\sigma_0)) > 0$. Consider the Cesàro averages $\bar{\sigma}_T := \frac{1}{T} \sum_{t=0}^{T-1} \mathcal{F}_p^t(\sigma_0)$. Each $\bar{\sigma}_T$ is positive semidefinite, supported in $W$, and has trace in $[r, 1]$ (since $\mathrm{Tr}(\mathcal{F}_p^t(\sigma_0))$ decreases monotonically to $r$). By compactness, a subsequence $\bar{\sigma}_{T_k}$ converges to some $\sigma^* \succeq 0$ supported in $W$ with $\mathrm{Tr}(\sigma^*) = r > 0$. Moreover,
$$\mathcal{F}_p(\bar{\sigma}_{T_k}) - \bar{\sigma}_{T_k} = \frac{\mathcal{F}_p^{T_k}(\sigma_0) - \sigma_0}{T_k} \xrightarrow{k \to \infty} 0,$$
so $\mathcal{F}_p(\sigma^*) = \sigma^*$.

Write $V := \mathrm{supp}(\sigma^*) \subseteq W$. Because $\mathcal{F}_0, \mathcal{F}_1$ are trace-non-increasing and $p \in (0, 1)$,
$$r = \mathrm{Tr}(\sigma^*) = p\,\mathrm{Tr}(\mathcal{F}_1(\sigma^*)) + (1 - p)\,\mathrm{Tr}(\mathcal{F}_0(\sigma^*)) \le p r + (1 - p) r = r,$$
forcing $\mathrm{Tr}(\mathcal{F}_0(\sigma^*)) = \mathrm{Tr}(\mathcal{F}_1(\sigma^*)) = r = \mathrm{Tr}(\sigma^*)$. Furthermore, since $p \mathcal{F}_1(\sigma^*) \preceq \sigma^*$ and $(1 - p)\mathcal{F}_0(\sigma^*) \preceq \sigma^*$ with $p, 1 - p > 0$, both $\mathcal{F}_0(\sigma^*)$ and $\mathcal{F}_1(\sigma^*)$ have support contained in $V$.

Therefore, for **every** $\tau \succeq 0$ with $\mathrm{supp}(\tau) \subseteq V$:
- picking $c_\tau > 0$ with $\tau \preceq c_\tau \sigma^*$, we have $\mathcal{F}_b(\tau) \preceq c_\tau \mathcal{F}_b(\sigma^*)$, so $\mathrm{supp}(\mathcal{F}_b(\tau)) \subseteq V$ for $b \in \{0, 1\}$;
- writing $H_b := I_{\mathcal{H}_{\mathrm{work}}} - \mathcal{F}_b^*(I_{\mathcal{H}_{\mathrm{work}}}) \succeq 0$ (the dual halting-loss operator, so $\mathrm{Tr}(\mathcal{F}_b(\rho)) = \mathrm{Tr}(\rho) - \mathrm{Tr}(H_b \rho)$), we have $0 \le \mathrm{Tr}(H_b \tau) \le c_\tau \mathrm{Tr}(H_b \sigma^*) = c_\tau (\mathrm{Tr}(\sigma^*) - \mathrm{Tr}(\mathcal{F}_b(\sigma^*))) = 0$, hence $\mathrm{Tr}(\mathcal{F}_b(\tau)) = \mathrm{Tr}(\tau)$ for $b \in \{0, 1\}$, and therefore $\mathrm{Tr}(\mathcal{F}_{p_0}(\tau)) = \mathrm{Tr}(\tau)$.

By induction on $t \ge 0$, $\mathrm{supp}(\mathcal{F}_{p_0}^t(\sigma^*)) \subseteq V$ and $\mathrm{Tr}(\mathcal{F}_{p_0}^t(\sigma^*)) = \mathrm{Tr}(\sigma^*) = r$ for all $t \ge 0$. Finally, since $V \subseteq W = \mathrm{supp}(S)$ in finite dimension, there exists $c > 0$ such that $\sigma^* \preceq c S$. By positivity of $\mathcal{F}_{p_0}^t$,
$$0 < r = \mathrm{Tr}\bigl(\mathcal{F}_{p_0}^t(\sigma^*)\bigr) \le c\,\mathrm{Tr}\bigl(\mathcal{F}_{p_0}^t(S)\bigr) \qquad \text{for all } t \ge 0,$$
contradicting (1)! Hence $a_M(p) = 1$ for all $p \in (0, 1)$. $\square$

---

## Scope, Prior Context, and Open Residual

- This unconditionally disproves the literal statement of Aaronson–Drucker (2011) Open Problem (3) (which requires $0 \le a(p) \le 1$ on $[0, 1]$), showing that even degree-$2$ polynomials $(2p - 1)^2$ and $4p(1 - p)$ are unrealizable by *any* finite-state QFA.
- **Relation to Keane & O'Brien (1994):** M. S. Keane and G. L. O'Brien (*"A Bernoulli factory"*, *ACM Trans. Model. Comput. Simul.* 4(2):213–219, 1994) characterized functions simulable by *almost-surely halting* classical-input Bernoulli factories, showing in particular that any non-constant such function satisfies $\min(f(p), 1 - f(p)) \ge c\, p^n (1 - p)^n$ for some $c > 0, n \in \mathbb{N}$ (hence ruling out $(2p - 1)^2$ and $4p(1 - p)$ for a.s.-halting machines). Aaronson–Drucker (`qcoin13.tex`) do not cite Keane & O'Brien, pose Open Problem (3) for $0 \le a(p) \le 1$ on $[0, 1]$, and explicitly permit *non-halting* machines. Theorem 1 covers both halting and non-halting (even countable-state) QFAs. In contrast, Theorem 2 requires finite dimension and fails for infinite-state non-halting machines: e.g., a 1D random walk starting at $+1$ that accepts upon hitting $0$ (and loops otherwise) has $a(1/2) = 1$ yet $a(p) = \frac{1-p}{p} < 1$ for every $p \in (1/2, 1]$ (and the 3-state non-halting PFA in Corollary 2 hits $a(p) = 1$ on $(0, 1)$ and $0$ at $\{0, 1\}$).
- *(Open residual, out of scope)*: Whether every degree-$d$ rational function satisfying the **strict** inequality $0 < a(p) < 1$ for all $p \in [0, 1]$ (or for all $p \in (0, 1)$) is realizable by a $\operatorname{poly}(d)$-state QFA remains open. *(Note: the classical analogue is false even for $d = 2$ and $a_\varepsilon(p) = \varepsilon + (1 - 2\varepsilon)(2p - 1)^2 \in (0, 1)$ by Hellman–Cover, which forces $s = \Omega(1/\varepsilon)$ states.)*
