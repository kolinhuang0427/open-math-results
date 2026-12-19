# Exact `(n + 1)`-Bit Lower Bound for `(ε, 0)`-Agreement (Proof of Aaronson `cs/0406061` §3 Conjecture / §5 Open Problem 2)

**Target:** `aaronson-cs0406061-eps0-agreement` (Scott Aaronson, *"The Complexity of Agreement"*, `arXiv:cs/0406061v1`, 30 Jun 2004 / `ECCC TR04-061` / *STOC 2005*, `doi:10.1145/1060590.1060686`; §3 conjecture and §5 Open Problem 2).
**Verifier:** `verify.py` (100% exact `fractions.Fraction` + `int` arithmetic, zero floats).

---

## Model (`agree.tex`, §§2–3)

Let $n \ge 1$ and $N := 2^n$. Alice receives $x \in X := \{0, 1, \dots, N - 1\}$ ($n$ bits) and Bob receives $y \in Y := \{0, 1, \dots, N - 1\}$ ($n$ bits), so the finite state space is $\Omega := X \times Y$ with $|X| = |Y| = 2^n$ and $|\Omega| = 2^{2n}$. Given a strictly positive common prior distribution $\mathcal{D}$ on $\Omega$ and a function $f : \Omega \to [0, 1]$, a deterministic two-party communication protocol $\Pi$ assigns to each state $\omega = (x, y) \in \Omega$ a binary transcript $m(\omega) \in \{0, 1\}^*$ from a finite prefix-free set $\mathcal{T} \subset \{0, 1\}^*$ (this captures fixed-length $t$-bit protocols, adaptive turn-taking, arbitrary message sizes, and per-state early stopping).

By the standard rectangle property of deterministic communication protocols, for every transcript $m \in \mathcal{T}$, the set of states generating transcript $m$ is a nonempty combinatorial rectangle $R_m = A_m \times B_m$ ($A_m \subseteq X$, $B_m \subseteq Y$), and the family $\{R_m : m \in \mathcal{T}\}$ partitions $\Omega$. Upon observing transcript $m$ (common knowledge), Alice's knowledge set is $\{x\} \times B_m$ and Bob's knowledge set is $A_m \times \{y\}$, so their posterior expectations are
$$E_A(x, m) := \mathbb{E}_{(x, y') \sim \mathcal{D} \mid \{x\} \times B_m}[f(x, y')], \qquad E_B(y, m) := \mathbb{E}_{(x', y) \sim \mathcal{D} \mid A_m \times \{y\}}[f(x', y)].$$
The protocol achieves **$(\varepsilon, 0)$-agreement** if for every transcript $m \in \mathcal{T}$ and every $(x, y) \in R_m$,
$$\bigl|E_A(x, m) - E_B(y, m)\bigr| \le \varepsilon.$$

*(Note: This also applies directly to fixed-step protocols where all agents stop after a common step $t$ with total communication $\le t$ bits, since the set of transcripts after $t$ bits has size at most $2^t$ and partitions $\Omega$ into combinatorial rectangles. It also applies to randomized protocols that achieve $(\varepsilon, 0)$-agreement with probability $1$ over both $\omega$ and the random coins, by fixing any coin string in the support.)*

---

## Construction

Fix any $\varepsilon \in (0, 1/2)$ and any integer $n \ge 1$ ($N := 2^n$). Choose the integer weight base
$$W := \left\lfloor \frac{2 - 2\varepsilon}{1 - 2\varepsilon} \right\rfloor + 1.$$
Since $\varepsilon \in (0, 1/2)$, we have $1 - 2\varepsilon > 0$ and $\frac{2 - 2\varepsilon}{1 - 2\varepsilon} = 1 + \frac{1}{1 - 2\varepsilon} > 2$, so $W \ge 3$ is an integer satisfying
$$W > \frac{2 - 2\varepsilon}{1 - 2\varepsilon} \iff W(1 - 2\varepsilon) > 2 - 2\varepsilon \iff W - 2 > 2\varepsilon(W - 1) \iff \frac{W - 2}{W - 1} > 2\varepsilon. \tag{1}$$
*(In particular, $W = 4$ suffices for every $\varepsilon \in (0, 1/3)$, giving exact dyadic weights $4^{x+y} = 2^{2(x+y)}$.)*

Define:
- **Prior distribution** (strictly positive product measure on $\Omega = \{0, \dots, N - 1\}^2$):
  $$\mathcal{D}(x, y) := \frac{W^{x + y}}{Z}, \qquad Z := \left(\sum_{k=0}^{N-1} W^k\right)^2 = \left(\frac{W^N - 1}{W - 1}\right)^2.$$
- **Boolean target function** (`Greater-Than`, $\mathrm{GT}_n$):
  $$f(x, y) := \mathbf{1}[x > y] \in \{0, 1\}.$$

Because $\mathcal{D}$ is a product distribution, on any nonempty rectangle $R = A \times B \subseteq \Omega$, Alice's and Bob's posterior expectations simplify to
$$E_A(x) = \frac{\sum_{y' \in B,\, y' < x} W^{y'}}{\sum_{y' \in B} W^{y'}}, \qquad E_B(y) = \frac{\sum_{x' \in A,\, x' > y} W^{x'}}{\sum_{x' \in A} W^{x'}}.$$

---

## Main Theorem

**Theorem 1.** Let $\varepsilon \in (0, 1/2)$ and $n \ge 1$, and let $(\Omega, \mathcal{D}, f)$ be as above.
1. Every deterministic communication protocol $\Pi$ that achieves $(\varepsilon, 0)$-agreement on $(\Omega, \mathcal{D}, f)$ generates at least $2N - 1 = 2^{n+1} - 1$ distinct transcripts. Consequently:
   - There exists a state $\omega^* \in \Omega$ on which Alice and Bob exchange at least $\lceil \log_2(2^{n+1} - 1) \rceil = n + 1$ bits.
   - If $\Pi$ communicates at most $n$ bits on every state, then there exists a state $\omega^* \in \Omega$ where $|E_A(\omega^*) - E_B(\omega^*)| > \varepsilon$; hence under the point-mass distribution $\mathcal{D}' := \delta_{\omega^*}$ (differing from $\mathcal{D}$), $\Pi$ fails $(\varepsilon, \delta)$-agreement for every $\delta < 1$.
   - There exists a distribution $\mathcal{D}'$ (uniform over one representative state per leaf of $\Pi$) under which the expected transcript length of $\Pi$ is strictly greater than $n$ bits.
2. *(Exact tightness)* Conversely, the protocol in which Alice sends $x$ ($n$ bits) and Bob replies with $\mathbf{1}[x > y]$ ($1$ bit) achieves exact $(0, 0)$-agreement on every state $\omega \in \Omega$ using exactly $n + 1$ bits.

*(The same lower bound holds for any randomized protocol, public- or private-coin, that achieves $(\varepsilon, 0)$-agreement with probability $1$ over its random coins, by fixing any realization of the coins in the support.)*

---

## Proof

### Lemma 1 (Monochromaticity of $(\varepsilon, 0)$-Agreeing Rectangles)

Let $R = A \times B \subseteq \{0, \dots, N - 1\}^2$ be any nonempty combinatorial rectangle such that $|E_A(x) - E_B(y)| \le \varepsilon$ for all $x \in A$ and $y \in B$. Then $f$ is constant on $R$ (either $f \equiv 1$ on $R$ or $f \equiv 0$ on $R$).

#### Proof of Lemma 1

First note that for every integer $t \ge 0$, since $W \ge 3$ (empty sum $= 0$ when $t = 0$),
$$\sum_{k=0}^{t-1} W^k = \frac{W^t - 1}{W - 1} < \frac{W^t}{W - 1}. \tag{2}$$

Let $x^* := \max A \in A$ and $y^* := \max B \in B$. We consider two cases.

- **Case 1: $x^* > y^*$.**
  For every $y' \in B$, we have $y' \le y^* < x^*$, so $f(x^*, y') = 1$ and therefore $E_A(x^*) = 1$.
  Suppose for contradiction that $f$ is not constant on $R$. Then there exists $(x, y) \in A \times B$ with $f(x, y) = 0$, i.e., $x \le y \le y^*$.
  Every $y' \in B$ satisfying $y' < x$ also satisfies $y' \le y^* - 1$, while $y^* \in B$ contributes $W^{y^*}$ to the denominator. Since all weights $W^{y'}$ are positive, (2) gives
  $$E_A(x) = \frac{\sum_{y' \in B,\, y' < x} W^{y'}}{\sum_{y' \in B} W^{y'}} \le \frac{\sum_{k=0}^{y^* - 1} W^k}{W^{y^*}} < \frac{1}{W - 1}.$$
  Because $x, x^* \in A$ and $y^* \in B$, the $(\varepsilon, 0)$-agreement hypothesis yields $|E_A(x^*) - E_B(y^*)| \le \varepsilon$ and $|E_A(x) - E_B(y^*)| \le \varepsilon$. By the triangle inequality and (1),
  $$2\varepsilon \ge |E_A(x^*) - E_B(y^*)| + |E_B(y^*) - E_A(x)| \ge E_A(x^*) - E_A(x) > 1 - \frac{1}{W - 1} = \frac{W - 2}{W - 1} > 2\varepsilon,$$
  a contradiction. Hence $f \equiv 1$ on $R$.

- **Case 2: $x^* \le y^*$.**
  For every $x' \in A$, we have $x' \le x^* \le y^*$, so $f(x', y^*) = 0$ and therefore $E_B(y^*) = 0$.
  Suppose for contradiction that $f$ is not constant on $R$. Then there exists $(x, y) \in A \times B$ with $f(x, y) = 1$, i.e., $y < x \le x^*$ (in particular $x^* \ge 1$).
  Every $x' \in A$ satisfying $x' \le y$ also satisfies $x' \le x^* - 1$, while $x^* \in A$ contributes $W^{x^*}$ to the denominator. By (2),
  $$1 - E_B(y) = \frac{\sum_{x' \in A,\, x' \le y} W^{x'}}{\sum_{x' \in A} W^{x'}} \le \frac{\sum_{k=0}^{x^* - 1} W^k}{W^{x^*}} < \frac{1}{W - 1},$$
  so $E_B(y) > 1 - \frac{1}{W - 1} = \frac{W - 2}{W - 1}$.
  Because $x^* \in A$ and $y, y^* \in B$, $(\varepsilon, 0)$-agreement yields $|E_B(y) - E_A(x^*)| \le \varepsilon$ and $|E_A(x^*) - E_B(y^*)| \le \varepsilon$. By the triangle inequality and (1),
  $$2\varepsilon \ge E_B(y) - E_B(y^*) > \frac{W - 2}{W - 1} > 2\varepsilon,$$
  a contradiction. Hence $f \equiv 0$ on $R$. $\square$

### Proof of Theorem 1

Let $\Pi$ be any deterministic protocol generating a finite prefix-free transcript set $\mathcal{T}$ that partitions $\Omega$ into nonempty rectangles $\{R_m = A_m \times B_m : m \in \mathcal{T}\}$.

Define the two sets of states
$$F_0 := \{(k, k) : 0 \le k \le N - 1\}, \qquad F_1 := \{(k + 1, k) : 0 \le k \le N - 2\},$$
of sizes $|F_0| = N$ and $|F_1| = N - 1$, respectively. Note that $f \equiv 0$ on $F_0$ and $f \equiv 1$ on $F_1$.

We claim that the $2N - 1$ states in $F_0 \cup F_1$ lie in **pairwise distinct** monochromatic rectangles:
- If $(i, i) \in F_0$ and $(j, j) \in F_0$ with $i < j$ both lay in a rectangle $R = A \times B$, then $(j, i) \in A \times B = R$, yet $f(j, i) = 1 \ne 0 = f(i, i)$, so $R$ is not monochromatic.
- If $(i + 1, i) \in F_1$ and $(j + 1, j) \in F_1$ with $i < j$ both lay in a rectangle $R = A \times B$, then $(i + 1, j) \in A \times B = R$, yet $i + 1 \le j$, so $f(i + 1, j) = 0 \ne 1 = f(i + 1, i)$, so $R$ is not monochromatic.
- No state of $F_0$ and state of $F_1$ can share a monochromatic rectangle since $f$ takes values $0$ and $1$ respectively.

**(1)** If $\Pi$ achieves $(\varepsilon, 0)$-agreement, then by Lemma 1 every rectangle $R_m$ ($m \in \mathcal{T}$) is monochromatic, so $|\mathcal{T}| \ge |F_0| + |F_1| = 2N - 1 = 2^{n+1} - 1$.
- Since $\mathcal{T}$ is prefix-free, Kraft's inequality gives $\sum_{m \in \mathcal{T}} 2^{-|m|} \le 1$, so $|\mathcal{T}| \cdot 2^{-\max_{m \in \mathcal{T}} |m|} \le 1$, whence $\max_{m \in \mathcal{T}} |m| \ge \lceil \log_2(2^{n+1} - 1) \rceil = n + 1$ (since $2^n < 2^{n+1} - 1 \le 2^{n+1}$ for all $n \ge 1$). Choosing any $\omega^* \in R_{m^*}$ for a longest transcript $m^*$ gives $|m(\omega^*)| \ge n + 1$.
- If every transcript has length at most $n$, then $|\mathcal{T}| \le 2^n < 2N - 1$, so by the pigeonhole principle some leaf $R_m$ contains two distinct points of $F_0 \cup F_1$ and is therefore **not** monochromatic. By Lemma 1, there exists $\omega^* \in R_m$ with $|E_A(\omega^*) - E_B(\omega^*)| > \varepsilon$. Under the distribution $\mathcal{D}' := \delta_{\omega^*}$, $\Pr_{\omega \sim \mathcal{D}'}[|E_A(\omega) - E_B(\omega)| > \varepsilon] = 1 > \delta$ for every $\delta < 1$.
- Picking one representative $\omega_m \in R_m$ per leaf $m \in \mathcal{T}$ and setting $\mathcal{D}'$ uniform over $\{\omega_m : m \in \mathcal{T}\}$, Gibbs' inequality together with Kraft's inequality $\sum_m 2^{-|m|} \le 1$ yields $\mathbb{E}_{\omega \sim \mathcal{D}'}[|m(\omega)|] = \frac{1}{|\mathcal{T}|} \sum_{m \in \mathcal{T}} |m| \ge \log_2 |\mathcal{T}| \ge \log_2(2^{n+1} - 1) > n$.

**(2)** Conversely, let Alice send the $n$-bit binary representation of $x$, and let Bob reply with the single bit $b := \mathbf{1}[x > y]$. Every leaf rectangle is either $\{x\} \times \{y : y < x\}$ (where $f \equiv 1$, $E_A = E_B = 1$) or $\{x\} \times \{y : y \ge x\}$ (where $f \equiv 0$, $E_A = E_B = 0$). Thus $|E_A - E_B| = 0$ on all of $\Omega$ using exactly $n + 1$ bits.

Finally, if a randomized protocol (with public or private coins) achieves $(\varepsilon, 0)$-agreement with probability $1$ over its coin tosses and every $\omega \in \Omega$, then conditioning on any coin outcome in the support yields a deterministic $(\varepsilon, 0)$-agreement protocol, which by (1) exchanges at least $n + 1$ bits on some state $\omega^*$. $\square$

---

## Scope Notes and Consistency with Aaronson's Theorem 5

- **Consistency with Theorem 5 (`agree.tex`):** Under the true prior $\mathcal{D}(x, y) \propto W^{x+y}$, almost all probability mass sits near $(N - 1, N - 1)$ (e.g., for $W = 4$, $\mathcal{D}(N - 1, N - 1) = (3/(4 - 4^{1-N}))^2 > 9/16$), so $(\varepsilon, \delta)$-agreement under $\mathcal{D}$ takes only $O(1/\delta)$ bits (Alice and Bob announce whether their inputs exceed $N - O(\log 1/\delta)$). The $\Omega(n)$ barrier arises precisely on the low-probability diagonal states $(k, k)$ required for $(\varepsilon, 0)$-agreement (and for worst-case true distributions $\mathcal{D}' \ne \mathcal{D}$).
- **Out of scope / disclaimed:**
  - The uniform-prior special case ($\mathcal{D} = U_{\{0,1\}^{2n}}$) and priors with $\mathrm{poly}(n)$-bit descriptions (note $\mathcal{D}(x, y) \propto W^{x+y}$ has unnormalized weights of $\Theta(2^n)$ bits, which is permitted by Aaronson's model where $\mathcal{D}$ is an arbitrary strictly positive distribution on $\Omega$).
  - Bounded-error-over-randomness protocols (where $\Pr_r[|E_A(\omega, r) - E_B(\omega, r)| > \varepsilon] \le 1/3$ for every $\omega$, rather than $= 0$).
  - Open Problem 1 of `agree.tex` §5 ($\Omega(1/\varepsilon)$ or $\Omega(1/\varepsilon^2)$ vs $\Omega(\log 1/\varepsilon)$ for $(\varepsilon, 1/2)$-agreement).
