# Proof: Exponential Memory Lower Bound for Defender in Opacity Games

**Target:** `arXiv:1106.1233` (*GandALF 2011*, *EPTCS* 54:87–101, `doi:10.4204/EPTCS.54.7`, `CC-BY`), §6, p. 99. *(Player names in §1, p. 87: **Gerald** = Defender [perfect information], **Robert** = Intruder [imperfect information].)*

## Theorem

For every integer $n \ge 1$, there exists a game with opacity condition $A_n = (V_n, \Delta_n, \mathrm{obs}_n, \mathrm{act}_n, v_{\mathrm{start}}, S_n)$ with $|V_n| = 2n + 9$, $|\Sigma| = 3$, $|\Gamma| = 6$, and $|S_n| = 3$ such that:
1. Defender has a winning finite-state strategy (I/O automaton) of memory size $2^n$ for the opacity-guarantee problem on $A_n$.
2. Every winning finite-state strategy (I/O automaton) for Defender on $A_n$ has at least $2^n = 2^{(|V_n| - 9)/2}$ memory states.

Consequently, Defender's optimal memory in games with opacity condition is exponential ($2^{\Omega(|V|)}$), matching the $2^{O(|V|)}$ upper bound given by the powerset construction (§3.1 Theorem 4, p. 91; §6, p. 99) even over a fixed 3-letter action alphabet, 6 observations, and 3 secret positions.

---

## Construction of $A_n$

Fix $n \ge 1$. Define:
- **Actions:** $\Sigma = \{0, 1, \mathrm{test}\}$.
- **Observations:** $\Gamma = \{\gamma_{\mathrm{start}}, \gamma_0, \gamma_{\mathrm{in}}, \gamma_{\mathrm{out}}, \gamma_{\mathrm{safe}}, \gamma_{\mathrm{lose}}\}$.
- **Available actions $\mathrm{act} \colon \Gamma \to 2^\Sigma \setminus \emptyset$:**
  $$\mathrm{act}(\gamma_0) = \{0, 1, \mathrm{test}\}, \qquad \mathrm{act}(\gamma) = \{0\} \quad \text{for all } \gamma \in \Gamma \setminus \{\gamma_0\}.$$
- **Positions ($|V_n| = 2n + 9$):**
  $$V_n = \{v_{\mathrm{start}}, v_0, v_0', w_{\mathrm{in}}, w_{\mathrm{out}}, y_{\mathrm{in}}, y_{\mathrm{out}}, \mathrm{safe}, \mathrm{lose\_trap}\} \cup \{x_1, \dots, x_n\} \cup \{z_1, \dots, z_n\}.$$
- **Observation map $\mathrm{obs}$:**
  - $\mathrm{obs}(v_{\mathrm{start}}) = \gamma_{\mathrm{start}}$;
  - $\mathrm{obs}(v_0) = \mathrm{obs}(v_0') = \mathrm{obs}(x_j) = \mathrm{obs}(z_j) = \gamma_0$ (for all $1 \le j \le n$);
  - $\mathrm{obs}(w_{\mathrm{in}}) = \mathrm{obs}(y_{\mathrm{in}}) = \gamma_{\mathrm{in}}$;
  - $\mathrm{obs}(w_{\mathrm{out}}) = \mathrm{obs}(y_{\mathrm{out}}) = \gamma_{\mathrm{out}}$;
  - $\mathrm{obs}(\mathrm{safe}) = \gamma_{\mathrm{safe}}$;
  - $\mathrm{obs}(\mathrm{lose\_trap}) = \gamma_{\mathrm{lose}}$.
- **Secret positions ($|S_n| = 3$):**
  $$S_n = \{w_{\mathrm{in}}, w_{\mathrm{out}}, \mathrm{lose\_trap}\}.$$
- **Transitions $\Delta_n(v, a)$ (for every $v \in V_n$ and $a \in \mathrm{act}(\mathrm{obs}(v))$):**
  - From $v_{\mathrm{start}}$ ($a = 0$): $\Delta(v_{\mathrm{start}}, 0) = \{v_0, v_0', z_1, \dots, z_n\}$.
  - From $v_0$: $\Delta(v_0, 0) = \{v_0\}$, $\Delta(v_0, 1) = \{v_0\}$, $\Delta(v_0, \mathrm{test}) = \{w_{\mathrm{in}}, w_{\mathrm{out}}\}$.
  - From $v_0'$: $\Delta(v_0', 0) = \{v_0', z_1\}$, $\Delta(v_0', 1) = \{v_0', x_1\}$, $\Delta(v_0', \mathrm{test}) = \{\mathrm{lose\_trap}\}$.
  - From $x_j$ ($1 \le j \le n - 1$): $\Delta(x_j, 0) = \Delta(x_j, 1) = \{x_{j+1}\}$, $\Delta(x_j, \mathrm{test}) = \{\mathrm{lose\_trap}\}$.
  - From $z_j$ ($1 \le j \le n - 1$): $\Delta(z_j, 0) = \Delta(z_j, 1) = \{z_{j+1}\}$, $\Delta(z_j, \mathrm{test}) = \{\mathrm{lose\_trap}\}$.
  - From $x_n$: $\Delta(x_n, 0) = \Delta(x_n, 1) = \{\mathrm{safe}\}$, $\Delta(x_n, \mathrm{test}) = \{y_{\mathrm{in}}\}$.
  - From $z_n$: $\Delta(z_n, 0) = \Delta(z_n, 1) = \{\mathrm{safe}\}$, $\Delta(z_n, \mathrm{test}) = \{y_{\mathrm{out}}\}$.
  - From $w_{\mathrm{in}}, w_{\mathrm{out}}$ ($a = 0$): $\Delta(w_{\mathrm{in}}, 0) = \Delta(w_{\mathrm{out}}, 0) = \{\mathrm{safe}\}$.
  - From $y_{\mathrm{in}}, y_{\mathrm{out}}$ ($a = 0$): $\Delta(y_{\mathrm{in}}, 0) = \Delta(y_{\mathrm{out}}, 0) = \{\mathrm{lose\_trap}\}$.
  - From $\mathrm{safe}$ ($a = 0$): $\Delta(\mathrm{safe}, 0) = \{\mathrm{safe}\}$.
  - From $\mathrm{lose\_trap}$ ($a = 0$): $\Delta(\mathrm{lose\_trap}, 0) = \{\mathrm{lose\_trap}\}$.

All sets $\Delta(v, a)$ are non-empty and well-defined on all $a \in \mathrm{act}(\mathrm{obs}(v))$. To make $\Delta_n : V_n \times \Sigma \to 2^{V_n} \setminus \emptyset$ strictly total as in §2, p. 89, set $\Delta_n(v, a) := \Delta_n(v, 0)$ for all unreachable pairs with $a \in \Sigma \setminus \mathrm{act}(\mathrm{obs}(v))$ (this does not affect any legal play, since Robert may choose only actions in $\mathrm{act}(\mathrm{obs}(v))$).

---

## Information-Set Invariant

For any word $b = b_1 b_2 \cdots b_n \in \{0, 1\}^n$, define the subset
$$I_b := \{v_0, v_0'\} \cup \{x_j : 1 \le j \le n,\; b_{n+1-j} = 1\} \cup \{z_j : 1 \le j \le n,\; b_{n+1-j} = 0\}.$$
For any $b = (b_1, \dots, b_n) \in \{0, 1\}^n$ and $a \in \{0, 1\}$, let $\mathrm{shift}(b, a) := (b_2, \dots, b_n, a)$.

**Claim 1.** Suppose a play prefix $\rho^k$ ($k \ge 1$) consists of $v_{\mathrm{start}} \cdot 0 \cdot v_0$ followed by $k - 1$ steps in $\{0, 1\}$ with Defender always moving to $v_0$. Then $I(\rho^k) = I_{b}$, where $b \in \{0, 1\}^n$ is the suffix of length $n$ of $0^n a_2 \cdots a_k$ (in particular, $b = 0^n$ at $k = 1$). Moreover, $I(\rho^k) \not\subseteq S_n$.

*Proof by induction on $k \ge 1$.*
- *Base ($k = 1$):* $I(\rho^1) = \Delta(\{v_{\mathrm{start}}\}, 0) \cap \mathrm{obs}^{-1}(\gamma_0) = \{v_0, v_0', z_1, \dots, z_n\} = I_{0^n}$.
- *Step ($k \to k + 1$, $a = a_{k+1} \in \{0, 1\}$):* Assume $I(\rho^k) = I_b$. Compute $\Delta(I_b, a)$:
  - $v_0 \mapsto \{v_0\}$;
  - $v_0' \mapsto \{v_0', x_1\}$ if $a = 1$, else $\{v_0', z_1\}$;
  - for $1 \le j \le n - 1$: $x_j \mapsto \{x_{j+1}\}$ (if $b_{n+1-j} = 1$) and $z_j \mapsto \{z_{j+1}\}$ (if $b_{n+1-j} = 0$), placing the old value of $b_{n+1-j} = \mathrm{shift}(b, a)_{n+1-(j+1)}$ into slot $j + 1$;
  - $x_n, z_n \mapsto \{\mathrm{safe}\}$.
  Intersecting with $\mathrm{obs}^{-1}(\gamma_0)$ discards $\mathrm{safe}$ (since $\mathrm{obs}(\mathrm{safe}) = \gamma_{\mathrm{safe}} \neq \gamma_0$) and retains every vertex in $\{v_0, v_0', x_1, \dots, x_n, z_1, \dots, z_n\}$. Hence $I(\rho^{k+1}) = I_{\mathrm{shift}(b, a)}$. Since $v_0 \in I_b \setminus S_n$, we always have $I(\rho^k) \not\subseteq S_n$. $\square$

**Claim 2.** Suppose $\rho^k$ ends at $v_0$ with $I(\rho^k) = I_b$ ($b = b_1 \cdots b_n$), and Intruder plays $a_{k+1} = \mathrm{test}$.
- If Defender moves to $w_{\mathrm{in}}$ (obs $\gamma_{\mathrm{in}}$), then $I(\rho^{k+1}) = \{w_{\mathrm{in}}, y_{\mathrm{in}}\} \not\subseteq S_n$ if $b_1 = 1$, and $I(\rho^{k+1}) = \{w_{\mathrm{in}}\} \subseteq S_n$ if $b_1 = 0$.
- If Defender moves to $w_{\mathrm{out}}$ (obs $\gamma_{\mathrm{out}}$), then $I(\rho^{k+1}) = \{w_{\mathrm{out}}, y_{\mathrm{out}}\} \not\subseteq S_n$ if $b_1 = 0$, and $I(\rho^{k+1}) = \{w_{\mathrm{out}}\} \subseteq S_n$ if $b_1 = 1$.
- Whenever $I(\rho^{k+1}) \in \{\{w_{\mathrm{in}}, y_{\mathrm{in}}\}, \{w_{\mathrm{out}}, y_{\mathrm{out}}\}\}$, the unique next action is $a_{k+2} = 0$. If Defender moves to $\mathrm{safe}$ (obs $\gamma_{\mathrm{safe}}$), then $I(\rho^{k+2}) = \{\mathrm{safe}\} \not\subseteq S_n$, and for all $m \ge k + 2$, $I(\rho^m) = \{\mathrm{safe}\} \not\subseteq S_n$.

*Proof.* Observe $\Delta(I_b, \mathrm{test}) = \{w_{\mathrm{in}}, w_{\mathrm{out}}, \mathrm{lose\_trap}\} \cup \{y_{\mathrm{in}}\}$ if $b_1 = 1$ (since $x_n \in I_b \iff b_1 = 1$), and $\{w_{\mathrm{in}}, w_{\mathrm{out}}, \mathrm{lose\_trap}\} \cup \{y_{\mathrm{out}}\}$ if $b_1 = 0$ (since $z_n \in I_b \iff b_1 = 0$). Intersecting with $\mathrm{obs}^{-1}(\gamma_{\mathrm{in}}) = \{w_{\mathrm{in}}, y_{\mathrm{in}}\}$ or $\mathrm{obs}^{-1}(\gamma_{\mathrm{out}}) = \{w_{\mathrm{out}}, y_{\mathrm{out}}\}$ gives the stated sets. For the continuation on $0$: $\Delta(\{w_{\mathrm{in}}, y_{\mathrm{in}}\}, 0) = \Delta(\{w_{\mathrm{out}}, y_{\mathrm{out}}\}, 0) = \{\mathrm{safe}, \mathrm{lose\_trap}\}$; intersecting with $\mathrm{obs}^{-1}(\gamma_{\mathrm{safe}}) = \{\mathrm{safe}\}$ yields $\{\mathrm{safe}\} \not\subseteq S_n$, which repeats forever. $\square$

---

## Proof of (1): Upper Bound $|M| \le 2^n$

Define Defender's finite-state strategy $\beta_n$ with memory $M = \{0, 1\}^n$ and initial memory $m_0 = 0^n$:
- Update: on $(v_{\mathrm{start}}, 0, v_0)$, keep $m := 0^n$; on $(v_0, a, v_0)$ with $a \in \{0, 1\}$, set $m := \mathrm{shift}(m, a)$; on all other transitions, keep $m$ unchanged.
- Move choice $\mathrm{nxt}(m, v, a)$:
  - at $(v_{\mathrm{start}}, 0)$: choose $v_0$;
  - at $(v_0, 0)$ or $(v_0, 1)$: choose $v_0$;
  - at $(v_0, \mathrm{test})$: choose $w_{\mathrm{in}}$ if $m_1 = 1$, and $w_{\mathrm{out}}$ if $m_1 = 0$;
  - at $(w_{\mathrm{in}}, 0)$, $(w_{\mathrm{out}}, 0)$, or $(\mathrm{safe}, 0)$: choose $\mathrm{safe}$;
  - at all other positions (unreachable under $\beta_n$): choose any element of $\Delta(v, a)$.

By Claim 1, at round $0$, $I(\rho^0) = \{v_{\mathrm{start}}\} \not\subseteq S_n$; while Defender remains at $v_0$ ($k \ge 1$), $m = b$ and $I(\rho^k) = I_b \not\subseteq S_n$. If Intruder never plays $\mathrm{test}$, the play is $S_n$-opaque forever. If Intruder plays $\mathrm{test}$ at some round $k + 1$, then $m_1 = b_1$, so by Claim 2 Defender reaches $\{w_{\mathrm{in}}, y_{\mathrm{in}}\}$ or $\{w_{\mathrm{out}}, y_{\mathrm{out}}\}$ (both $\not\subseteq S_n$), then $\{\mathrm{safe}\} \not\subseteq S_n$ forever. Hence $\beta_n$ wins against **every** strategy of Intruder (observation-based or even perfect-information) using $2^n$ memory states.

---

## Proof of (2): Lower Bound $|M| \ge 2^n$

Let $\beta$ be any winning finite-state strategy (I/O automaton, Dziembowski–Jurdzinski–Walukiewicz 1997) for Defender on $A_n$ with finite memory set $M$.

**Step 1 ($\beta$ must play $v_0$ at round 1).** Consider the observation-based Intruder strategy $\alpha_{\mathrm{chk}}$ that plays $a_1 = 0$, $a_2 = \mathrm{test}$, and $a_3 = 0$ (and $0$ thereafter). Suppose $v_1 = \beta(v_{\mathrm{start}} \cdot 0) \neq v_0$. Then $v_1 \in \{v_0', z_1, \dots, z_n\}$:
- If $v_1 \in \{v_0', z_1, \dots, z_{n-1}\}$, then $\Delta(v_1, \mathrm{test}) = \{\mathrm{lose\_trap}\}$, so $v_2 = \mathrm{lose\_trap}$ and $I(\rho^2) = \Delta(I(\rho^1), \mathrm{test}) \cap \mathrm{obs}^{-1}(\gamma_{\mathrm{lose}}) = \{\mathrm{lose\_trap}\} \subseteq S_n$ (Defender loses!).
- If $v_1 = z_n$, then $\Delta(z_n, \mathrm{test}) = \{y_{\mathrm{out}}\}$, so $v_2 = y_{\mathrm{out}}$; at round 3 ($a_3 = 0$), $\Delta(y_{\mathrm{out}}, 0) = \{\mathrm{lose\_trap}\}$, so $v_3 = \mathrm{lose\_trap}$ and $I(\rho^3) = \Delta(I(\rho^2), 0) \cap \mathrm{obs}^{-1}(\gamma_{\mathrm{lose}}) = \{\mathrm{lose\_trap}\} \subseteq S_n$ (Defender loses!).

Hence $\beta(v_{\mathrm{start}} \cdot 0) = v_0$.

**Step 2 (All $2^n$ prefixes induce distinct memory states).** For each $b = b_1 b_2 \cdots b_n \in \{0, 1\}^n$, let $\pi_b$ be the unique play prefix induced by $\beta$ on the action sequence $0 \cdot b_1 b_2 \cdots b_n$ (length $n + 1$). By Step 1 and the fact that $\Delta(v_0, 0) = \Delta(v_0, 1) = \{v_0\}$, $\pi_b$ visits $v_0$ at every round $1, 2, \dots, n + 1$, and by Claim 1 we have $I(\pi_b) = I_b$.

Let $m(b) \in M$ be the memory state of the I/O automaton realizing $\beta$ after processing $\pi_b$ (before reading the next action $a_{n+2}$). Suppose for contradiction that $m(b) = m(b')$ for two distinct strings $b \neq b' \in \{0, 1\}^n$. Pick an index $r \in \{1, \dots, n\}$ such that $b_r \neq b'_r$, and set $\ell := r - 1 \in \{0, \dots, n - 1\}$.

Consider the two observation-based Intruder strategies that play the next symbol of $b \cdot 0^\ell \cdot \mathrm{test} \cdot 0^\omega$ (resp. $b' \cdot 0^\ell \cdot \mathrm{test} \cdot 0^\omega$) whenever the current observation is $\gamma_0$ (and $0$ otherwise — in particular playing $0$ at $\gamma_{\mathrm{start}}$, ensuring legality against arbitrary $\beta$).
- After $0^\ell$ (all moves forced to $v_0$ since $\Delta(v_0, 0) = \{v_0\}$), both plays are at position $v_0$, have consumed the **exact same** input sequence $(0, v_0)^\ell$ starting from the **exact same** memory state $m(b) = m(b')$, and therefore stand in the **exact same** memory state $m'' \in M$.
- *(Note: this holds for every standard I/O-automaton / memory-structure convention, whether transitions read $a_k$, $v_k$, $(a_k, v_k)$, or $(v_{k-1}, a_k, v_k)$, and whether the memory updates before or after emitting $\mathrm{nxt}$.)*
- At the next round, both plays receive the same action $\mathrm{test}$ at position $v_0$ in memory state $m''$, so $\beta$ emits the **exact same** move $v^* \in \{w_{\mathrm{in}}, w_{\mathrm{out}}\}$.
- By Claim 1, the information sets immediately before $\mathrm{test}$ are $I_{\tilde{b}}$ and $I_{\tilde{b}'}$, where $\tilde{b}_1 = b_{\ell+1} = b_r$ and $\tilde{b}'_1 = b'_{\ell+1} = b'_r$.
- Since $b_r \neq b'_r$, exactly one of $\{\tilde{b}_1, \tilde{b}'_1\}$ is $1$ and the other is $0$. By Claim 2, moving to $v^* = w_{\mathrm{in}}$ produces information set $\{w_{\mathrm{in}}\} \subseteq S_n$ on the run with first bit $0$, while moving to $v^* = w_{\mathrm{out}}$ produces information set $\{w_{\mathrm{out}}\} \subseteq S_n$ on the run with first bit $1$.

In either case Defender loses on one of the two plays, contradicting that $\beta$ is winning. Therefore $b \mapsto m(b)$ is injective, so $|M| \ge |\{0, 1\}^n| = 2^n = 2^{(|V_n| - 9)/2}$. $\square$
