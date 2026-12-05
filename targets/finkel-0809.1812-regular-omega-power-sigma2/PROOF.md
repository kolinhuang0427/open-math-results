# Complete Solution: Regular $\mathbf{\Sigma}^0_2$-Complete $\omega$-Powers and the Hausdorff–Kuratowski Hierarchy (`arXiv:0809.1812v1` & `hal-05335660v1`)

- **Target:** `targets/finkel-0809.1812-regular-omega-power-sigma2`
- **Primary Source:** Olivier Finkel and Dominique Lecomte, *"Topological Complexity of $\omega$-Powers : Extended Abstract"*, `arXiv:0809.1812v1` (`cs.LO`, `cs.FL`, 10 Sep 2008; Dagstuhl Seminar 08341), `omega-Powers-Dagstuhl-Proceedings.tex` §3 (line 446, following `Theorem 3.3` / `\label{th2}`):
  > *"The question is still open to know whether there exists a **regular** language $L$ such that $L^\omega$ is $\mathbf{\Sigma}^0_2$-complete."*
- **Follow-up Open Problem Settled Simultaneously:** Olivier Finkel, Johan Girardot, and Dominique Lecomte, *"Some Regular $\omega$-Powers in the Hausdorff-Kuratowski Hierarchy"*, `hal-05335660v1` (28 Oct 2025; *Theoretical Computer Science* 1072:115838, 2026), §4 (*Concluding remarks*, p. 14):
  > *"We have proved that, for each natural number $n$, there are finitary regular languages $U_n$ and $V_n$ such that $(U_n)^\omega$ is $D_{2n+1}(\mathbf{\Pi}^0_2)$-complete and $(V_n)^\omega$ is $D^-_{2n+2}(\mathbf{\Pi}^0_2)$-complete. It remains open whether there are some (regular) $\omega$-powers which are $D_{2n+2}(\mathbf{\Pi}^0_2)$-complete and $D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete."*
- **Answer:** **YES** to **both** open problems!
  1. **Theorem 1 (Elementary Binary Witness for `arXiv:0809.1812v1` L446):** Over $\Sigma = \{0, 1\}$, the finitary regular language
     $$L_0 \;:=\; \{00,\; 10\} \;\cup\; 1 \{0, 1\}^* 1$$
     has $\omega$-power $L_0^\omega$ which is **$\mathbf{\Sigma}^0_2$-complete** (equivalently deterministic co-Büchi recognizable and not deterministic Büchi recognizable, Wagner invariants $(m_+, m_-) = (2, 1)$). Its proof is completely self-contained and elementary: an exact closed-form characterization as a countable union of closed sets (and an explicit $9$-state deterministic co-Büchi automaton), paired with a $2$-letter continuous Wadge reduction from $\mathrm{Fin} = \{0, 1\}^* 0^\omega$.
  2. **Theorem 2 (Complete Resolution of the Hausdorff–Kuratowski Hierarchy of Regular $\omega$-Powers):** For every integer $n \ge 0$, there exist explicit finitary regular languages $W_{2n+1}, W_{2n+2} \subseteq \{0, 1, 2\}^+$ (and their $2$-bit fixed-length binary encodings $\widehat{W}_{2n+1}, \widehat{W}_{2n+2} \subseteq \{0, 1\}^+$) such that $W_{2n+1}^\omega$ and $\widehat{W}_{2n+1}^\omega$ are **$D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete**, and $W_{2n+2}^\omega$ and $\widehat{W}_{2n+2}^\omega$ are **$D_{2n+2}(\mathbf{\Pi}^0_2)$-complete**. Together with Finkel–Girardot–Lecomte (`hal-05335660v1`, Theorems 14 and 16), **every** finite level $D_m(\mathbf{\Pi}^0_2)$ and $D^-_m(\mathbf{\Pi}^0_2)$ ($m \ge 1$) of the Hausdorff–Kuratowski hierarchy of $\mathbf{\Delta}^0_3$ sets contains a complete regular $\omega$-power over $\{0, 1\}$.
- **Independent Verification:** [`verify.py`](verify.py) (pure Python stdlib, AST-audited zero float literals, zero `float()`, zero `ast.Div` `/`, `EXIT=0`).

---

## 1. Preliminaries & Conventions

For a finite alphabet $\Sigma$ ($|\Sigma| \ge 2$), $\Sigma^*$ denotes the set of finite words, $\Sigma^+ := \Sigma^* \setminus \{\varepsilon\}$, and $\Sigma^\omega$ denotes the Cantor space of infinite words equipped with the product topology (basic clopen cylinders $w \Sigma^\omega$ for $w \in \Sigma^*$). For a finitary language $L \subseteq \Sigma^+$, its $\omega$-power is
$$L^\omega \;:=\; \{ w_0 w_1 w_2 \cdots \in \Sigma^\omega \mid \forall i \in \omega,\; w_i \in L \}.$$
A subset of $\Sigma^\omega$ is closed ($\mathbf{\Pi}^0_1$) if its complement is open ($\mathbf{\Sigma}^0_1$); $\mathbf{\Sigma}^0_2$ is the class of countable unions of closed sets ($F_\sigma$ sets), and $\mathbf{\Pi}^0_2$ is the class of countable intersections of open sets ($G_\delta$ sets). The canonical $\mathbf{\Sigma}^0_2$-complete set in $\{0, 1\}^\omega$ is $\mathrm{Fin} := \{0, 1\}^* 0^\omega$ (infinite binary words with finitely many $1$'s). A set $\mathcal{L} \subseteq \Sigma^\omega$ is $\mathbf{\Sigma}^0_2$-complete if $\mathcal{L} \in \mathbf{\Sigma}^0_2$ and there is a continuous map $f : \{0, 1\}^\omega \to \Sigma^\omega$ with $f^{-1}(\mathcal{L}) = \mathrm{Fin}$.

For a complete deterministic Muller automaton $A = (Q, \Sigma, \delta, q_0, \mathcal{F})$, an *essential set* is any nonempty $E \subseteq Q$ such that $E = \mathrm{In}(\rho)$ for some infinite run $\rho$ of $A$ from $q_0$ (equivalently, $E$ is reachable from $q_0$ and strongly connected with at least one internal edge). An *alternating chain* $E_1 \subsetneq E_2 \subsetneq \cdots \subsetneq E_\ell$ of essential sets satisfies $E_i \in \mathcal{F} \iff E_{i+1} \notin \mathcal{F}$ for all $1 \le i < \ell$; it is *positive* if $E_1 \in \mathcal{F}$ and *negative* if $E_1 \notin \mathcal{F}$. Let $m_+(A)$ and $m_-(A)$ denote the maximum lengths of positive and negative alternating chains in $A$. By Wagner (1979) and Barua (1992) (recalled as Theorem 13 in `hal-05335660v1`):
- $L(A)$ is $D_{m-1}(\mathbf{\Pi}^0_2)$-complete iff $m_-(A) = m$ and $m_+(A) < m$ (for $m \ge 2$);
- $L(A)$ is $D^-_{m-1}(\mathbf{\Pi}^0_2)$-complete iff $m_+(A) = m$ and $m_-(A) < m$ (for $m \ge 2$).
In particular, $L(A)$ is $\mathbf{\Sigma}^0_2$-complete ($= D^-_1(\mathbf{\Pi}^0_2)$-complete) iff $(m_+(A), m_-(A)) = (2, 1)$.

---

## 2. Theorem 1: Elementary Binary Regular Language with $\mathbf{\Sigma}^0_2$-Complete $\omega$-Power

### Theorem 1
Let $\Sigma = \{0, 1\}$ and define the finitary regular language
$$L_0 \;:=\; \{00,\; 10\} \;\cup\; 1 \{0, 1\}^* 1 \;\subseteq\; \{0, 1\}^+.$$
Then:
1. **(Exact Closed-Form Characterization):**
   $$L_0^\omega \;=\; \{0^\omega\} \;\cup\; (00)^* \cdot \Bigl(\; \bigl(1 0 (00)^*\bigr)^\omega \;\cup\; 1 \{0, 1\}^* 0^\omega \;\cup\; 1 \{0, 1\}^* 1 (00)^* 1 \{0, 1\}^\omega \;\Bigr).$$
2. **(Deterministic Co-Büchi Automaton & $\mathbf{\Sigma}^0_2$-Membership):** $L_0^\omega \in \mathbf{\Sigma}^0_2$; it is both a countable union of closed sets and accepted by an explicit $9$-state complete deterministic co-Büchi automaton $D_{\mathrm{co}}$ with Wagner invariants $(m_+(D_{\mathrm{co}}), m_-(D_{\mathrm{co}})) = (2, 1)$.
3. **($\mathbf{\Sigma}^0_2$-Completeness):** The continuous map $f : \{0, 1\}^\omega \to \{0, 1\}^\omega$ defined by
   $$f(b_1 b_2 b_3 \cdots) \;:=\; 11 \cdot \phi(b_1) \phi(b_2) \phi(b_3) \cdots, \qquad \phi(0) := 00,\;\; \phi(1) := 01,$$
   satisfies $f^{-1}(L_0^\omega) = \mathrm{Fin} = \{0, 1\}^* 0^\omega$. Hence $L_0^\omega$ is $\mathbf{\Sigma}^0_2$-complete.

### Proof of Theorem 1

#### Step 1: Leading-$0$ Parity Lemma
Observe that the **only** word in $L_0 = \{00, 10\} \cup 1\{0, 1\}^* 1$ starting with $0$ is $00$; in particular, **no** word in $L_0$ starts with $01$. Consequently:
- $0^\omega = (00)^\omega \in L_0^\omega$.
- For any $k \ge 1$ and $\gamma \in \{0, 1\}^\omega$:
  - If $k = 2m + 1$ is **odd**, then $0^{2m+1} 1 \gamma \notin L_0^\omega$: any factorization $w_0 w_1 \cdots$ into $L_0$ is forced to take $w_0 = \cdots = w_{m-1} = 00$, leaving $w_m w_{m+1} \cdots = 01 \gamma$, which has no prefix in $L_0$.
  - If $k = 2m$ is **even**, then $0^{2m} 1 \gamma \in L_0^\omega \iff 1 \gamma \in L_0^\omega$ (the first $m$ factors are uniquely forced to be $00$).

#### Step 2: Proof of the Exact Closed-Form Identity (Part 1)
Let $\mathcal{R}$ denote the right-hand side of Part 1. By Step 1, it suffices to prove that for every infinite word $\alpha = 1 \gamma$ starting with $1$:
$$1 \gamma \in L_0^\omega \;\Longleftrightarrow\; 1 \gamma \in \bigl(1 0 (00)^*\bigr)^\omega \;\cup\; 1 \{0, 1\}^* 0^\omega \;\cup\; 1 \{0, 1\}^* 1 (00)^* 1 \{0, 1\}^\omega.$$

**Proof of ($\Leftarrow$):**
- If $1 \gamma \in (1 0 (00)^*)^\omega$, each block $1 0 (00)^m = (10)(00)^m \in L_0^+$, so $1 \gamma \in L_0^\omega$.
- If $1 \gamma \in 1 \{0, 1\}^* 0^\omega$: either $1 \gamma = 1 0^\omega = (10)(00)^\omega \in L_0^\omega$, or $1 \gamma$ has at least two $1$'s, in which case writing $1 \gamma = (1 u 1) 0^\omega$ (splitting right after the last $1$) gives $1 u 1 \in L_0$ and $0^\omega = (00)^\omega \in L_0^\omega$, so $1 \gamma \in L_0^\omega$.
- If $1 \gamma \in 1 \{0, 1\}^* 1 (00)^* 1 \{0, 1\}^\omega$, write $1 \gamma = 1 u 1 (00)^m 1 \beta$ ($u \in \{0, 1\}^*$, $m \ge 0$, $\beta \in \{0, 1\}^\omega$). We distinguish four exhaustive cases for $1 \beta$:
  1. *$1 \beta$ has finitely many $1$'s:* then $1 \gamma \in 1 \{0, 1\}^* 0^\omega$, already handled above.
  2. *$1 \beta$ has infinitely many $1$'s and every $0$-run between consecutive $1$'s in $1 \beta$ has odd length:* then $1 \beta \in (1 0 (00)^*)^\omega \subseteq L_0^\omega$, and $1 \gamma = (1 u 1)(00)^m \cdot (1 \beta) \in L_0^+ \cdot L_0^\omega = L_0^\omega$.
  3. *$1 \beta$ has infinitely many $1$'s and finitely many ($\ge 1$) even-length $0$-runs between consecutive $1$'s:* let $0^{2r}$ be the last even-length $0$-run in $1 \beta$, immediately preceded by some $1$ and followed by $1 \beta'$. Splitting $1 \gamma = w_0 \cdot (00)^r \cdot (1 \beta')$ right after that $1$ gives $w_0 \in 1 \{0, 1\}^* 1 \subseteq L_0$, $(00)^r \in L_0^*$, and $1 \beta' \in (1 0 (00)^*)^\omega \subseteq L_0^\omega$; hence $1 \gamma \in L_0^\omega$.
  4. *$1 \beta$ has infinitely many even-length $0$-runs between consecutive $1$'s:* index the $1$'s of $1 \gamma$ as $p_1 < p_2 < \cdots$, and let $2 \le j_1 < j_2 < j_3 < \cdots$ be the indices of all $1$'s (after the first $1$) immediately followed by an even-length $0$-run $0^{2 r_t} 1$ (note $j_1$ exists because the $1$ preceding $(00)^m 1$ already has index $\ge 2$). Construct an infinite $L_0$-factorization inductively: set $s_0 := 1$; given a starting $1$ at index $s_t$, pick the smallest $q$ with $j_q \ge s_t + 1$ (always possible since $\{j_q\}$ is infinite!). The substring from the $s_t$-th $1$ through the $j_q$-th $1$ contains at least two $1$'s, hence lies in $1 \{0, 1\}^* 1 \subseteq L_0$; follow it by $(00)^{r_q} \in L_0^*$, which lands immediately before the $(j_q + 1)$-st $1$, and set $s_{t+1} := j_q + 1$. This produces an infinite factorization $1 \gamma \in L_0^\omega$.

**Proof of ($\Rightarrow$):**
Suppose $1 \gamma$ does **not** belong to $(1 0 (00)^*)^\omega \cup 1 \{0, 1\}^* 0^\omega \cup 1 \{0, 1\}^* 1 (00)^* 1 \{0, 1\}^\omega$. Because $1 \gamma \notin 1 \{0, 1\}^* 0^\omega$, $1 \gamma$ contains infinitely many $1$'s and decomposes uniquely as
$$1 \gamma \;=\; 1\, 0^{a_1}\, 1\, 0^{a_2}\, 1\, 0^{a_3}\, 1 \cdots \qquad (a_1, a_2, a_3, \dots \in \mathbb{N}).$$
Because $1 \gamma \notin (1 0 (00)^*)^\omega$, at least one $a_j$ is even. Because $1 \gamma \notin 1 \{0, 1\}^* 1 (00)^* 1 \{0, 1\}^\omega$, **no** $j \ge 2$ can have $a_j$ even (otherwise writing $u := 0^{a_1} 1 \cdots 0^{a_{j-1}}$ gives $1 \gamma = 1 u 1 (00)^{a_j / 2} 1 \cdots$). Therefore:
$$a_1 \text{ is even,} \qquad \text{and} \qquad \forall j \ge 2,\;\; a_j \text{ is odd.}$$
Suppose for contradiction that $1 \gamma = w_0 w_1 w_2 \cdots$ with all $w_i \in L_0 = \{00, 10\} \cup 1 \{0, 1\}^* 1$.
- $w_0 \ne 00$ because $1 \gamma$ begins with $1$.
- $w_0 \ne 10$: if $a_1 = 0$, $1 \gamma$ begins with $11$; if $a_1 = 2r \ge 2$, taking $w_0 = 10$ leaves $w_1 w_2 \cdots = 0^{2r - 1} 1 \cdots$, impossible by Step 1 because $2r - 1$ is odd.
- Therefore $w_0 \in 1 \{0, 1\}^* 1$, so $w_0$ ends immediately after the $k$-th $1$ of $1 \gamma$ for some $k \ge 2$. Then the remainder $w_1 w_2 \cdots \in L_0^\omega$ begins with $0^{a_k} 1 \cdots$, which is impossible by Step 1 because $a_k$ is odd.

Contradiction! Thus $1 \gamma \notin L_0^\omega$, establishing Part 1. $\checkmark$

#### Step 3: Proof of Part 2 ($L_0^\omega \in \mathbf{\Sigma}^0_2$ and Explicit $9$-State Co-Büchi Automaton $D_{\mathrm{co}}$)
**Direct topological proof of $L_0^\omega \in \mathbf{\Sigma}^0_2$:**
Observe that the closure of $(1 0 (00)^*)^\omega$ in $\{0, 1\}^\omega$ is
$$C \;:=\; \overline{\bigl(1 0 (00)^*\bigr)^\omega} \;=\; \bigl(1 0 (00)^*\bigr)^\omega \;\cup\; \bigl(1 0 (00)^*\bigr)^* 1 0^\omega,$$
which is closed ($\mathbf{\Pi}^0_1$) and satisfies $(1 0 (00)^*)^\omega \subseteq C \subseteq (1 0 (00)^*)^\omega \cup 1 \{0, 1\}^* 0^\omega$. Hence Part 1 rewrites identically as
$$L_0^\omega \;=\; \{0^\omega\} \;\cup\; \bigcup_{m \ge 0} (00)^m C \;\cup\; \bigcup_{\substack{m \ge 0 \\ w \in \{0, 1\}^*}} \{(00)^m 1 w 0^\omega\} \;\cup\; \bigcup_{\substack{m, r \ge 0 \\ u \in \{0, 1\}^*}} (00)^m 1 u 1 (00)^r 1 \{0, 1\}^\omega.$$
Every set in this countable union is closed (singletons $\{0^\omega\}$ and $\{(00)^m 1 w 0^\omega\}$, closed translates $(00)^m C$, and clopen cylinders $(00)^m 1 u 1 (00)^r 1 \{0, 1\}^\omega$). Therefore **$L_0^\omega \in \mathbf{\Sigma}^0_2$**.

**Explicit $9$-state deterministic co-Büchi automaton $D_{\mathrm{co}}$:**
From Part 1, an infinite word $\alpha \in \{0, 1\}^\omega$ belongs to $L_0^\omega$ iff $\alpha$ does not start with $0^{\text{odd}} 1$ and does not start with $0^{\text{even}} 1 0^{\text{even}} 1$ followed by infinitely many $1$'s separated exclusively by odd-length $0$-runs. This is recognized directly by the $9$-state complete deterministic co-Büchi automaton $D_{\mathrm{co}} = (\{0, \dots, 8\}, \{0, 1\}, \delta, 0, F_{\mathrm{co}})$ with rejecting set $Q \setminus F_{\mathrm{co}} = \{4, 6\}$:

| State $q$ | Meaning | $\delta(q, 0)$ | $\delta(q, 1)$ | Status |
|---:|---|---:|---:|---|
| $0$ | leading $0^{\text{even}}$ | $1$ | $2$ | Good |
| $1$ | leading $0^{\text{odd}}$ | $0$ | $6$ | Good |
| $2$ | after $0^{\text{even}} 1 0^{\text{even}}$ (testing $a_1$) | $3$ | $4$ | Good |
| $3$ | after $0^{\text{even}} 1 0^{\text{odd}}$ (if $1$ now, $a_1$ odd $\to$ accept all!) | $2$ | $5$ | Good |
| $4$ | after $a_1$ even, at $j$-th $1$ ($j \ge 2$) | $7$ | $5$ | **Bad** |
| $5$ | universal accepting sink | $5$ | $5$ | Good |
| $6$ | dead rejecting sink | $6$ | $6$ | **Bad** |
| $7$ | in $\{4,7,8\}$-SCC after $0^{\text{odd}}$ | $8$ | $4$ | Good |
| $8$ | in $\{4,7,8\}$-SCC after $0^{\text{even}}$ | $7$ | $5$ | Good |

Every essential set of $D_{\mathrm{co}}$ lies inside one of the five SCCs $\{0,1\}$ (good), $\{2,3\}$ (good), $\{5\}$ (good), $\{6\}$ (bad), or $\{4, 7, 8\}$ (whose essential sets are $\{7, 8\}$ [good] and $\{4, 7\}, \{4, 7, 8\}$ [bad], with unique maximal chain $\{7, 8\} \subsetneq \{4, 7, 8\}$). Hence $(m_+(D_{\mathrm{co}}), m_-(D_{\mathrm{co}})) = (2, 1)$.

#### Step 4: Proof of Part 3 ($\mathbf{\Sigma}^0_2$-Completeness via Continuous Reduction)
Consider $f(b_1 b_2 \cdots) := 11 \cdot \phi(b_1) \phi(b_2) \cdots$ with $\phi(0) = 00$ and $\phi(1) = 01$. Clearly $f$ is continuous (reading $k$ bits of $b$ determines the first $2k + 2$ bits of $f(b)$).
- **If $b \in \mathrm{Fin} = \{0, 1\}^* 0^\omega$:** then $f(b) \in 11 \{00, 01\}^* (00)^\omega \subseteq 1 \{0, 1\}^* 0^\omega \subseteq L_0^\omega$ by Part 1.
- **If $b \notin \mathrm{Fin}$:** then $b$ has infinitely many $1$'s. In $f(b) = 11 \cdot \phi(b_1) \phi(b_2) \cdots$, the first $0$-run has length $a_1 = 0$ (even). Between any two consecutive $1$'s after the second $1$ (corresponding to $m \ge 0$ copies of $0$ in $b$ between consecutive $1$'s of $b$, or before the first $1$ of $b$), the intervening $0$-block is $\phi(0)^m \cdot 0 = 0^{2m+1}$, which has **odd** length $2m + 1$ for every $j \ge 2$. By Step 2, $f(b) \notin L_0^\omega$.

Thus $f^{-1}(L_0^\omega) = \mathrm{Fin}$. Since $L_0^\omega \in \mathbf{\Sigma}^0_2$ and $\mathrm{Fin}$ is $\mathbf{\Sigma}^0_2$-complete, $L_0^\omega$ is **$\mathbf{\Sigma}^0_2$-complete**. $\blacksquare$

---

## 3. Theorem 2: Closing the Entire Hausdorff–Kuratowski Hierarchy of Regular $\omega$-Powers

We now generalize the parity-triggered absorbing-sink mechanism of Theorem 1 to settle **all** remaining open classes $D^-_{2n+1}(\mathbf{\Pi}^0_2)$ and $D_{2n+2}(\mathbf{\Pi}^0_2)$ ($n \ge 0$) of Finkel–Girardot–Lecomte (`hal-05335660v1`, §4, p. 14).

### Construction of $W_k$ ($k \ge 1$)
Fix any integer $k \ge 1$. Recall the $k$-state deterministic automaton $A_k = (Q_k, \{0, 1\}, \delta_k, q_1, \mathcal{F}_k)$ of `hal-05335660v1` (§3):
- $Q_k := \{q_1, q_2, \dots, q_k\}$, with $F_j := \{q_1, \dots, q_j\}$ ($1 \le j \le k$).
- Transitions: $\delta_k(q_j, 0) = q_1$ for all $j \in [k]$; $\delta_k(q_j, 1) = q_{j+1}$ for $1 \le j < k$, and $\delta_k(q_k, 1) = q_1$.
- Acceptance family $\mathcal{F}_k \subseteq \{F_1, \dots, F_k\}$ chosen so that the top set $F_k$ is accepting and signs alternate:
  $$\mathcal{F}_k \;:=\; \bigl\{ F_j : 1 \le j \le k,\;\; j \equiv k \pmod 2 \bigr\}.$$
  *(That is, $\mathcal{F}_{2n+1} = \{F_1, F_3, \dots, F_{2n+1}\}$ and $\mathcal{F}_{2n+2} = \{F_2, F_4, \dots, F_{2n+2}\}$.)*

For any nonempty word $u \in \{0, 1\}^+$ with $\delta_k(q_1, u) = q_1$, define:
- $M(u) := \max \{j \in [k] : q_j \text{ is visited during the run of } A_k \text{ on } u \text{ from } q_1\}$,
- $r(u) := \#\{1 \le t \le |u| : \delta_k(q_1, u[1..t]) = q_1\} \ge 1$ (the number of returns to $q_1$ while reading $u$).

Set $V_k := \{u \in \{0, 1\}^+ : \delta_k(q_1, u) = q_1 \land F_{M(u)} \in \mathcal{F}_k\}$, $V_k^{\mathrm{even}} := \{u \in V_k : r(u) \text{ is even}\}$, and $V_k^{\mathrm{odd}} := \{u \in V_k : r(u) \text{ is odd}\}$. Clearly $V_k, V_k^{\mathrm{even}}, V_k^{\mathrm{odd}}$ are regular finitary languages over $\{0, 1\}$. Over the $3$-letter alphabet $\{0, 1, 2\}$, define the finitary regular language:
$$W_k \;:=\; V_k^{\mathrm{even}} \;\cup\; 2 \cdot V_k^{\mathrm{odd}} \;\cup\; 2 \cdot (V_k \cup \{2\})^* \cdot 2 \;\subseteq\; \{0, 1, 2\}^+.$$
Also define the $2$-bit fixed-length binary encoding $\theta : \{0, 1, 2\}^* \to \{0, 1\}^*$ by $\theta(0) = 00$, $\theta(1) = 01$, $\theta(2) = 10$, and set $\widehat{W}_k := \theta(W_k) \subseteq \{0, 1\}^+$.

### Theorem 2
For every integer $n \ge 0$:
1. $W_{2n+1}^\omega$ and $\widehat{W}_{2n+1}^\omega$ are **$D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete** (Wagner invariants $(m_+, m_-) = (2n + 2,\; 2n + 1)$).
2. $W_{2n+2}^\omega$ and $\widehat{W}_{2n+2}^\omega$ are **$D_{2n+2}(\mathbf{\Pi}^0_2)$-complete** (Wagner invariants $(m_+, m_-) = (2n + 2,\; 2n + 3)$).

In particular, combined with Theorems 14 and 16 of Finkel–Girardot–Lecomte (`hal-05335660v1`), every level $D_m(\mathbf{\Pi}^0_2)$ and $D^-_m(\mathbf{\Pi}^0_2)$ ($m \ge 1$) of the Hausdorff–Kuratowski hierarchy admits a complete regular $\omega$-power over $\{0, 1\}$.

### Proof of Theorem 2

#### Lemma 2.1 (Algebraic Closure and Pure $\{0, 1\}$-Tails)
For any $u, v \in \{0, 1\}^+$ with $\delta_k(q_1, u) = \delta_k(q_1, v) = q_1$, we have $M(u v) = \max(M(u), M(v))$ and $r(u v) = r(u) + r(v)$. Consequently:
1. $V_k^+ = V_k$, $(V_k^{\mathrm{even}})^+ = V_k^{\mathrm{even}}$, and $V_k^{\mathrm{odd}} \cdot (V_k^{\mathrm{even}})^* = V_k^{\mathrm{odd}}$.
2. For every infinite word $\beta \in \{0, 1\}^\omega$ with run $\rho$ in $A_k$ starting at $q_1$ (writing $\max(\rho) := \max\{j : q_j \text{ visited in } \rho\}$), the following are equivalent:
   $$\beta \in (V_k^{\mathrm{even}})^\omega \;\Longleftrightarrow\; \beta \in V_k^{\mathrm{odd}} \cdot (V_k^{\mathrm{even}})^\omega \;\Longleftrightarrow\; \beta \in V_k^\omega \;\Longleftrightarrow\; F_{\max(\rho)} \in \mathcal{F}_k \;\land\; \mathrm{In}(\rho) \in \mathcal{F}_k.$$

**Proof.**
(1) If $u, v \in V_k$, then $M(u v) = \max(M(u), M(v)) \in \{M(u), M(v)\}$, so $F_{M(u v)} \in \mathcal{F}_k$; additivity of $r$ preserves parity.
(2) Both $(V_k^{\mathrm{even}})^\omega$ and $V_k^{\mathrm{odd}} \cdot (V_k^{\mathrm{even}})^\omega$ are subsets of $V_k^\omega$, and $\beta \in V_k^\omega \implies F_{\max(\rho)} \in \mathcal{F}_k \land \mathrm{In}(\rho) \in \mathcal{F}_k$ follows directly (as in `hal-05335660v1` Lemmas 15 and 17): if $\beta = u_1 u_2 \cdots$ with $u_i \in V_k$, then $\max(\rho) = \max_i M(u_i) \in \{M(u_i)\}$ and $\mathrm{In}(\rho) = F_I$ where $I = \limsup_i M(u_i) \in \{M(u_i)\}$.

Conversely, assume $F_{\max(\rho)} \in \mathcal{F}_k$ and $\mathrm{In}(\rho) = F_I \in \mathcal{F}_k$. Since $q_1 \in F_I = \mathrm{In}(\rho)$, $\rho$ visits $q_1$ infinitely often at steps $t_1 < t_2 < t_3 < \cdots$; note that $r(\beta[1..t_m]) = m$ for every $m \ge 1$. Pick $m_0 \ge 1$ large enough that $\beta[1..t_{m_0}]$ has already visited $q_{\max(\rho)}$ and that after step $t_{m_0}$ the run $\rho$ visits only states in $F_I$.
- For $(V_k^{\mathrm{even}})^\omega$ (resp. $V_k^{\mathrm{odd}} \cdot (V_k^{\mathrm{even}})^\omega$), choose $m_1 \in \{m_0, m_0 + 1\}$ to be even (resp. odd), and set $u_1 := \beta[1..t_{m_1}]$. Then $\delta_k(q_1, u_1) = q_1$, $M(u_1) = \max(\rho)$ so $F_{M(u_1)} \in \mathcal{F}_k$, and $r(u_1) = m_1$ has the desired parity.
- Inductively, given $m_s$ ($s \ge 1$), since $q_I \in \mathrm{In}(\rho)$ is visited infinitely often after $t_{m_s}$, choose $m' > m_s$ so that $\beta[t_{m_s}+1 .. t_{m'}]$ visits $q_I$, and pick $m_{s+1} \in \{m', m' + 1\}$ with $m_{s+1} - m_s$ even. Then $u_{s+1} := \beta[t_{m_s}+1 .. t_{m_{s+1}}]$ satisfies $\delta_k(q_1, u_{s+1}) = q_1$, $M(u_{s+1}) = I$ (so $F_{M(u_{s+1})} \in \mathcal{F}_k$), and $r(u_{s+1}) = m_{s+1} - m_s$ is even, hence $u_{s+1} \in V_k^{\mathrm{even}}$. $\blacksquare$

#### Lemma 2.2 (Exact Characterization of $W_k^\omega$)
Let $\alpha \in \{0, 1, 2\}^\omega$.
1. **Zero $2$'s ($\alpha \in \{0, 1\}^\omega$):** $\alpha \in W_k^\omega \iff \alpha \in V_k^\omega$.
2. **Finitely many ($\ge 1$) $2$'s ($\alpha = u_0\, 2\, u_1\, 2 \cdots 2\, u_{t-1}\, 2\, \beta$, $t \ge 1$, $u_i \in \{0, 1\}^*$, $\beta \in \{0, 1\}^\omega$):**
   $$\alpha \in W_k^\omega \;\Longleftrightarrow\; u_0 \in \{\varepsilon\} \cup V_k^{\mathrm{even}} \;\;\land\;\; \bigl(\forall 1 \le i \le t - 1,\; u_i \in \{\varepsilon\} \cup V_k\bigr) \;\;\land\;\; \beta \in V_k^\omega.$$
3. **Infinitely many $2$'s ($\alpha = u_0\, 2\, u_1\, 2\, u_2\, 2 \cdots$, $u_i \in \{0, 1\}^*$):**
   Call $u_i \in \{\varepsilon\} \cup V_k$ *even* if $u_i \in \{\varepsilon\} \cup V_k^{\mathrm{even}}$ and *odd* if $u_i \in V_k^{\mathrm{odd}}$. Then $\alpha \in W_k^\omega$ iff:
   - $u_0 \in \{\varepsilon\} \cup V_k^{\mathrm{even}}$,
   - $\forall i \ge 1,\; u_i \in \{\varepsilon\} \cup V_k$, and
   - it is **not** the case that ($u_1$ is even **and** $u_j$ is odd for all $j \ge 2$).

**Proof.**
(1) Immediate from Lemma 2.1(2) since $W_k \cap \{0, 1\}^+ = V_k^{\mathrm{even}}$.
(2) Because $2 \notin \{0, 1\}$, in any $W_k$-factorization of $\alpha$, the prefix $u_0$ before the first $2$ must be factored inside $(V_k^{\mathrm{even}})^* = \{\varepsilon\} \cup V_k^{\mathrm{even}}$, every maximal $\{0, 1\}$-block $u_i$ ($1 \le i \le t - 1$) between two $2$'s must lie in $V_k^* = \{\varepsilon\} \cup V_k$ (by Lemma 2.1(1)), and the suffix $\beta$ after the last $2$ lies in $(V_k^{\mathrm{even}})^\omega \cup V_k^{\mathrm{odd}} \cdot (V_k^{\mathrm{even}})^\omega = V_k^\omega$ (by Lemma 2.1(2)). Conversely, if all three conditions hold: for $t = 1$, Lemma 2.1(2) factors $\beta \in V_k^{\mathrm{odd}} \cdot (V_k^{\mathrm{even}})^\omega$, giving $2 \beta \in (2 V_k^{\mathrm{odd}}) (V_k^{\mathrm{even}})^\omega \subseteq W_k^\omega$; for $t \ge 2$, the factor $2 u_1 2 \cdots 2 u_{t-1} 2$ lies in $2 (V_k \cup \{2\})^* 2 \subseteq W_k$ and $\beta \in (V_k^{\mathrm{even}})^\omega$ by Lemma 2.1(2).
(3) By the same block-boundary observation, $u_0 \in \{\varepsilon\} \cup V_k^{\mathrm{even}}$ and $u_i \in \{\varepsilon\} \cup V_k$ ($i \ge 1$) are necessary, and peeling $u_0$ reduces to $\alpha' = 2 u_1 2 u_2 2 \cdots$.
- *Failure when $u_1$ is even and all $u_j$ ($j \ge 2$) are odd:* Suppose $\alpha' = w_0 w_1 \cdots$ with $w_r \in W_k$.
  - If $w_0 = 2 v \in 2 V_k^{\mathrm{odd}}$: then $u_1 \ne \varepsilon$, so $u_1 \in V_k^{\mathrm{even}}$ and $v$ is a prefix of $u_1$. Since $v \in V_k^{\mathrm{odd}}$ and $u_1 \in V_k^{\mathrm{even}}$, $u_1 = v u'_1$ with $u'_1 \in \{0, 1\}^+$ satisfying $\delta_k(q_1, u'_1) = q_1$ and $r(u'_1) = r(u_1) - r(v)$ **odd**; yet the remainder $u'_1 2 u_2 2 \cdots$ requires $u'_1 \in (V_k^{\mathrm{even}})^+ = V_k^{\mathrm{even}}$ (even $r$), contradiction.
  - Otherwise $w_0 \in 2 (V_k \cup \{2\})^* 2$, so $w_0$ ends right after the $j$-th $2$ for some $j \ge 2$. The remainder begins with $u_j 2 \cdots$, requiring $u_j \in (V_k^{\mathrm{even}})^+ = V_k^{\mathrm{even}}$, contradicting $u_j \in V_k^{\mathrm{odd}}$.
- *Success otherwise:*
  - If all $u_j$ ($j \ge 1$) are odd: $\alpha' = (2 u_1)(2 u_2)(2 u_3) \cdots \in (2 V_k^{\mathrm{odd}})^\omega \subseteq W_k^\omega$.
  - If finitely many ($\ge 1$) $u_j$ ($j \ge 2$) are even, let $j^* \ge 2$ be the largest such index: factor $(2 u_1 2 \cdots 2 u_{j^*-1} 2) \cdot u_{j^*} \cdot (2 u_{j^*+1})(2 u_{j^*+2}) \cdots \in W_k^\omega$.
  - If infinitely many $u_j$ ($j \ge 2$) are even ($2 \le j_1 < j_2 < \cdots$): inductively from the $s_t$-th $2$ (with $s_0 = 1$), pick the least $q$ with $j_q \ge s_t + 1$, take the factor $2 u_{s_t} 2 \cdots 2 u_{j_q - 1} 2 \in 2 (V_k \cup \{2\})^* 2$, then $u_{j_q} \in \{\varepsilon\} \cup V_k^{\mathrm{even}}$, and set $s_{t+1} := j_q + 1$. $\blacksquare$

#### Lemma 2.3 (Explicit Complete Deterministic Muller Automaton $D_k$ and Exact Wagner Invariants)
Define the complete deterministic Muller automaton $D_k$ over $\{0, 1, 2\}$ with states `DEAD` (phase $4$) together with tuples $(\mathrm{ph}, \mathrm{st}, j, M, p)$ where $\mathrm{ph} \in \{0, 1, 2, 3\}$ (`BEFORE_2`, `IN_U1`, `BAD_LOOP`, `GOOD_LOOP`), $\mathrm{st} \in \{0, 1\}$ (whether the current $\{0, 1\}$-block is nonempty), $j, M \in \{1, \dots, k\}$, and $p \in \{0, 1\}$.
- Initial state: $(0, 0, 1, 1, 0)$.
- On $a \in \{0, 1\}$ from $(\mathrm{ph}, \mathrm{st}, j, M, p)$: let $j' := \delta_k(q_j, a)$; if $\mathrm{st} = 0$, set $M' := \max(1, j')$ and $p' := \mathbf{1}[j' = 1]$; if $\mathrm{st} = 1$, set $M' := \max(M, j')$ and $p' := p \oplus \mathbf{1}[j' = 1]$; transition to $(\mathrm{ph}, 1, j', M', p')$.
- On $a = 2$ from $(\mathrm{ph}, \mathrm{st}, j, M, p)$:
  - If $\mathrm{st} = 0$ ($u_i = \varepsilon$, valid and even): transition to $(\mathrm{ph}', 0, 1, 1, 0)$ where $\mathrm{ph}' = 1$ (if $\mathrm{ph} = 0$), $2$ (if $\mathrm{ph} = 1$), $3$ (if $\mathrm{ph} \in \{2, 3\}$).
  - If $\mathrm{st} = 1$: if $j \ne 1$ or $F_M \notin \mathcal{F}_k$, transition to `DEAD`; otherwise transition to $(\mathrm{ph}', 0, 1, 1, 0)$ where:
    - $\mathrm{ph} = 0$: `DEAD` if $p = 1$, else $\mathrm{ph}' = 1$;
    - $\mathrm{ph} = 1$: $\mathrm{ph}' = 2$ if $p = 0$, else $\mathrm{ph}' = 3$;
    - $\mathrm{ph} = 2$: $\mathrm{ph}' = 2$ if $p = 1$, else $\mathrm{ph}' = 3$;
    - $\mathrm{ph} = 3$: $\mathrm{ph}' = 3$.
- `DEAD` loops to `DEAD` on all inputs.
- **Muller acceptance on an essential set $E$:** Because $\mathrm{ph}$ is non-decreasing along all transitions, $\mathrm{ph}$ is constant on every essential set $E$.
  - If $\mathrm{ph}(E) = 4$: $E$ is rejecting.
  - If $E$ contains a state with $\mathrm{st} = 0$ (equivalently, $2$ is read infinitely often): $E$ is accepting iff $\mathrm{ph}(E) = 3$.
  - If every state in $E$ has $\mathrm{st} = 1$ (equivalently, $2$ is read finitely often): then $M$ is non-decreasing along $\{0, 1\}$-edges, hence constant on $E$ ($M(E) = M_0$); $E$ is accepting iff $F_{M_0} \in \mathcal{F}_k$ and $F_{\max_E j} \in \mathcal{F}_k$.

By Lemma 2.2, $L(D_k) = W_k^\omega$ identically. We compute exact $(m_+(D_k), m_-(D_k))$:
1. **Upper bound:** Every alternating chain $E_1 \subsetneq \cdots \subsetneq E_\ell$ lies in a single phase $\mathrm{ph} \in \{0, 1, 2, 3, 4\}$.
   - If $\mathrm{ph} = 4$: $\ell \le 1$ (negative).
   - Within the $\mathrm{st} = 1$ subgraph of any phase $\mathrm{ph} \in \{0, 1, 2, 3\}$, $M$ is constant along any chain $E_1 \subsetneq \cdots \subsetneq E_s$ (since $E_s$ is strongly connected with $\mathrm{st} = 1$). If $F_M \notin \mathcal{F}_k$, all sets in the chain are rejecting ($\ell \le 1$). If $F_M \in \mathcal{F}_k$, the integers $I_r := \max_{E_r} j$ satisfy $1 \le I_1 < I_2 < \cdots < I_s \le M \le k$ with alternating parities, and $F_k \in \mathcal{F}_k$ is positive. Thus any $\mathrm{st} = 1$ chain has length at most $k$; more precisely, for $k = 2n + 1$ odd, positive chains have length $\le 2n + 1$ and negative chains $\le 2n$; for $k = 2n + 2$ even, positive chains have length $\le 2n + 1$ and negative chains $\le 2n + 2$.
   - In phases $0$ and $1$, no essential set has $\mathrm{st} = 0$ (every $2$-edge increases $\mathrm{ph}$).
   - In phase $3$ (`GOOD_LOOP`), every essential set containing a $\mathrm{st} = 0$ state is **positive**, so a chain can enter $\mathrm{st} = 0$ at most once, as its final element $E_\ell$ (positive), preceded by a $\mathrm{st} = 1$ chain $E_1 \subsetneq \cdots \subsetneq E_{\ell-1}$ with constant $M = M_0$ ending in a **negative** set. Either $F_{M_0} \notin \mathcal{F}_k$ — in which case every $\mathrm{st} = 1$ set with $M = M_0$ is negative, so $\ell - 1 = 1$ and the chain is negative of length $\ell = 2$ (vacuous at $k = 1$ since $F_1 \in \mathcal{F}_1$, and satisfying $2 \le 2n$ for odd $k = 2n + 1 \ge 3$ and $2 \le 2n + 2$ for even $k = 2n + 2 \ge 2$) — or $F_{M_0} \in \mathcal{F}_k$ with $I_{\ell-1} \le k - 1$. In both cases, $\ell \le 2n + 1$ (positive) and $\le 2n$ (negative) for $k = 2n + 1$; $\ell \le 2n + 1$ (positive) and $\le 2n + 2$ (negative) for $k = 2n + 2$.
   - In phase $2$ (`BAD_LOOP`), every essential set containing a $\mathrm{st} = 0$ state is **negative**, so a chain can enter $\mathrm{st} = 0$ at most once, as its final element $E_\ell$ (negative), adding at most $+1$ to the $\mathrm{st} = 1$ bounds:
     - For $k = 2n + 1$ odd: $m_+(D_{2n+1}) \le 2n + 2$, $m_-(D_{2n+1}) \le 2n + 1$.
     - For $k = 2n + 2$ even: $m_+(D_{2n+2}) \le 2n + 2$, $m_-(D_{2n+2}) \le 2n + 3$.
2. **Matching lower bound (explicit chain of length $k + 1$ in phase $2$):**
   The word $2 \cdot 2 \cdot 1^{k-1} 0$ drives $D_k$ from $(0, 0, 1, 1, 0)$ to $(2, 1, 1, k, 1)$ (since $2$ enters phase $1$, the second $2$ enters phase $2$ at $(2, 0, 1, 1, 0)$, and $1^{k-1} 0$ visits $q_1, \dots, q_k$ returning once to $q_1$). For each $1 \le r \le k$, set
   $$E_r \;:=\; \bigl\{ (2, 1, i, k, p) : 1 \le i \le r,\; p \in \{0, 1\} \bigr\}.$$
   Each $E_r$ is strongly connected (from $(2, 1, i, k, p)$, reading $0$ moves to $(2, 1, 1, k, p \oplus 1)$, an optional $0$ adjusts $p$, and $1^{i'-1}$ moves to $(2, 1, i', k, p')$) and accepting iff $F_r \in \mathcal{F}_k$. Finally, from $(2, 1, 1, k, 1) \in E_k$, reading $2 \cdot 1^{k-1} 0$ transitions $(2, 1, 1, k, 1) \xrightarrow{2} (2, 0, 1, 1, 0) \xrightarrow{1^{k-1} 0} (2, 1, 1, k, 1)$ (valid since $j = 1, F_k \in \mathcal{F}_k, p = 1$). Let $E_{k+1}$ be $E_k$ union the states on this cycle; then $E_k \subsetneq E_{k+1}$, $E_{k+1}$ is strongly connected, and $E_{k+1}$ is **rejecting** because $(2, 0, 1, 1, 0) \in E_{k+1}$. Thus $E_1 \subsetneq E_2 \subsetneq \cdots \subsetneq E_k \subsetneq E_{k+1}$ is an alternating chain of length $k + 1$ ending in a rejecting set:
   - For $k = 2n + 1$: $E_1 \in \mathcal{F}$, so $m_+(D_{2n+1}) = 2n + 2$ and $m_-(D_{2n+1}) = 2n + 1$. By Wagner–Barua (`hal-05335660v1`, Theorem 13), $W_{2n+1}^\omega \in D^1_{2n+2}$ is **$D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete**.
   - For $k = 2n + 2$: $E_1 \notin \mathcal{F}$, so $m_-(D_{2n+2}) = 2n + 3$ and $m_+(D_{2n+2}) = 2n + 2$. By Wagner–Barua, $W_{2n+2}^\omega \in C^1_{2n+3}$ is **$D_{2n+2}(\mathbf{\Pi}^0_2)$-complete**.

#### Step 3: Binary Alphabet Reduction ($\widehat{W}_k = \theta(W_k) \subseteq \{0, 1\}^+$)
Under the fixed-length $2$-bit code $\theta(0) = 00$, $\theta(1) = 01$, $\theta(2) = 10$, every word in $\widehat{W}_k$ has even length and lies in $\{00, 01, 10\}^+$, so $\widehat{W}_k^\omega = \theta(W_k^\omega) \subseteq \{00, 01, 10\}^\omega$ (no unaligned decoding is possible). Construct a complete deterministic Muller automaton $\widehat{D}_k$ over $\{0, 1\}$ accepting $\widehat{W}_k^\omega$ from $D_k$ by keeping `DEAD` as a $1$-state rejecting sink (looping to `DEAD` on both $0$ and $1$) and expanding each non-`DEAD` state $q \in Q(D_k)$ into $\{q, q^{(0)}, q^{(1)}\}$: from $q$, bit $b \in \{0, 1\}$ moves to $q^{(b)}$; from $q^{(0)}$, bits $0, 1$ move to $\delta_{D_k}(q, 0), \delta_{D_k}(q, 1)$; from $q^{(1)}$, bit $0$ moves to $\delta_{D_k}(q, 2)$ and bit $1$ moves to `DEAD`. Define the Muller acceptance family $\widehat{\mathcal{F}}_k$ by
$$\widehat{E} \in \widehat{\mathcal{F}}_k \;\Longleftrightarrow\; \pi(\widehat{E}) \in \mathcal{F}_{D_k}, \qquad \text{where } \pi(\widehat{E}) \;:=\; \widehat{E} \cap Q(D_k).$$
Clearly $L(\widehat{D}_k) = \theta(L(D_k)) = \widehat{W}_k^\omega$. We prove $(m_+(\widehat{D}_k), m_-(\widehat{D}_k)) = (m_+(D_k), m_-(D_k))$:
- **Upper bound ($m_\pm(\widehat{D}_k) \le m_\pm(D_k)$):** Every infinite run $\widehat{\rho}$ of $\widehat{D}_k$ either enters `DEAD` forever (giving $\pi(\{\mathrm{DEAD}\}) = \{\mathrm{DEAD}\}$) or stays outside `DEAD`, alternating between $Q(D_k)$ and intermediate states $q^{(b)}$ along $\theta(\alpha)$ for a run $\rho$ of $D_k$ on $\alpha \in \{0, 1, 2\}^\omega$ with $\pi(\mathrm{In}(\widehat{\rho})) = \mathrm{In}(\rho)$. Thus $\pi$ maps every reachable essential set $\widehat{E}$ of $\widehat{D}_k$ to a reachable essential set $\pi(\widehat{E})$ of $D_k$ with identical acceptance, and $\pi$ preserves inclusion ($\widehat{E} \subseteq \widehat{E}' \implies \pi(\widehat{E}) \subseteq \pi(\widehat{E}')$). Along any alternating chain $\widehat{E}_1 \subsetneq \cdots \subsetneq \widehat{E}_\ell$ of $\widehat{D}_k$, consecutive sets have opposite acceptance, forcing $\pi(\widehat{E}_i) \ne \pi(\widehat{E}_{i+1})$ and hence a strict alternating chain $\pi(\widehat{E}_1) \subsetneq \cdots \subsetneq \pi(\widehat{E}_\ell)$ of the same length and sign in $D_k$.
- **Lower bound ($m_\pm(\widehat{D}_k) \ge m_\pm(D_k)$):** Define a right-inverse section on reachable essential sets of $D_k$ by setting $\{\mathrm{DEAD}\} \mapsto \{\mathrm{DEAD}\}$ and, for $E \ne \{\mathrm{DEAD}\}$,
  $$\widehat{E}_{\max} \;:=\; E \;\cup\; \bigl\{ q^{(b)} : q \in E,\;\; \exists\, a \in \{0, 1, 2\} \text{ with } \theta(a)_1 = b \text{ and } \delta_{D_k}(q, a) \in E \bigr\}.$$
  Every internal edge $q \xrightarrow{a} q'$ of $E$ lifts to the $2$-step path $q \xrightarrow{\theta(a)_1} q^{(\theta(a)_1)} \xrightarrow{\theta(a)_2} q'$ inside $\widehat{E}_{\max}$, and every $q^{(b)} \in \widehat{E}_{\max}$ lies on such a lifted internal edge, so $\widehat{E}_{\max}$ is a reachable essential set of $\widehat{D}_k$ satisfying $\pi(\widehat{E}_{\max}) = E$ (hence preserving acceptance and strict inclusion $E_1 \subsetneq E_2 \implies \widehat{E}_{1,\max} \subsetneq \widehat{E}_{2,\max}$).

Hence $(m_+(\widehat{D}_k), m_-(\widehat{D}_k)) = (m_+(D_k), m_-(D_k))$, proving $\widehat{W}_{2n+1}^\omega$ is $D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete and $\widehat{W}_{2n+2}^\omega$ is $D_{2n+2}(\mathbf{\Pi}^0_2)$-complete over $\{0, 1\}$ for every $n \ge 0$. $\blacksquare$
