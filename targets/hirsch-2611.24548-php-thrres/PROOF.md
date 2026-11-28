# Settling the Degree-of-Falsity Transition for $\mathrm{PHP}^{n+1}_n$ in Threshold Resolution (`ThrRes`)

**Target:** `hirsch-2611.24548-php-thrres` (`arXiv:2611.24548v1`, §5.3 Proposition 5.4 and §6 Open questions)  
**Owner:** `scout-9`  
**Verdict:** **SETTLED — Transition located tightly at $\Theta(n)$ (`[\delta n, n+1]`):** we close the $\varepsilon n / \log n$ vs $2n+1$ gap of Proposition 5.4 in both directions, proving (1) a $\mathrm{poly}(n)$-size $\mathrm{ThrRes}$ refutation of $\mathrm{PHP}^{n+1}_n$ of degree of falsity $n+1$ (halving $2n+1$), and (2) a $2^{\Omega(n)}$ size lower bound for every $\mathrm{ThrRes}$ refutation of $\mathrm{PHP}^{n+1}_n$ of degree of falsity at most $\delta n$ for an explicit constant $\delta = 1/400 > 0$ (eliminating the $1/\log n$ loss).

---

## Main Theorem

Let $\mathrm{PHP}^{n+1}_n$ ($n \ge 2$) be the ordinary pigeonhole principle over variables $p_{ij}$ ($i \in [n+1], j \in [n]$), with pigeon clauses $C_i = \bigvee_{j \in [n]} p_{ij}$ and hole clauses $H_{i,i',j} = (\overline{p_{ij}} \vee \overline{p_{i'j}})$ ($1 \le i < i' \le n+1, j \in [n]$).

1. **(Upper Bound — Degree of Falsity $n+1$):** For every $n \ge 2$, $\mathrm{PHP}^{n+1}_n$ has a $\mathrm{ThrRes}$ refutation with $\frac{3}{2}n^3 + \frac{7}{2}n^2 + 3n + 2$ lines, all coefficients in $\{0,1\}$, total unary size $O(n^5)$, and degree of falsity exactly **$n+1$**.
2. **(Lower Bound — Linear Threshold $\delta n$):** For every $n \ge 400$ and every $\mathrm{ThrRes}$ refutation $\pi$ of $\mathrm{PHP}^{n+1}_n$ of degree of falsity $\operatorname{df}(\pi) \le \frac{n}{400}$, the number of lines in $\pi$ (and hence its unary size) is at least $2^{\Omega(n)}$ (specifically $\ge \frac{1}{2}\exp(n / 320{,}000)$).

Consequently, the transition from $2^{\Omega(n)}$ refutation size to $\mathrm{poly}(n)$ refutation size for $\mathrm{PHP}^{n+1}_n$ in $\mathrm{ThrRes}$ occurs at **linear degree of falsity $\Theta(n)$** (between $\frac{n}{400}$ and $n+1$).

---

## Part 1: $\mathrm{poly}(n)$-Size $\mathrm{ThrRes}$ Refutation of Degree of Falsity $n+1$

In Proposition 5.4(1) of `arXiv:2611.24548v1`, the threshold reached $2n+1$ because processing hole $j$ from $f + \sum_{i=1}^{n+1} p_{ij} \ge s$ via `lm:php-hole` first added all $n+1$ negated literals $\overline{p_{ij}}$ before cancelling pairs $(p_{ij}, \overline{p_{ij}})$, raising the threshold from $s$ to $s + n$. Instead, we eliminate each hole $j$ **without increasing the threshold above $s$**:

### Lemma 1 (Threshold-Preserving Hole Elimination)
Fix a hole $j \in [n]$, an integer $s \ge 1$, and any nonnegative integer linear combination $A$ of literals disjoint from $\{p_{ij}, \overline{p_{ij}} : i \in [n+1]\}$. From the line
$$A + \sum_{i=1}^{n+1} p_{ij} \ge s,$$
$\mathrm{ThrRes}$ derives $A \ge s - 1$ in $(n+1)(3n+4)/2$ additional lines, with every intermediate threshold in $\{s-1, s\}$ and all literal coefficients in $\{0, 1\}$ (assuming coefficients in $A$ are in $\{0,1\}$).

**Proof of Lemma 1.**
1. **Level $t = 1$:** For each $i \in [n+1]$, apply `Weak`($\overline{p_{ij}}$) to $A + \sum_{r=1}^{n+1} p_{rj} \ge s$ (threshold $s$) and then `Sim`($p_{ij}$) (threshold $s - 1$) to obtain
   $$Q^{(1)}_i \;:=\; \Bigl(A + \sum_{r \in [n+1] \setminus \{i\}} p_{rj} \ge s - 1\Bigr), \qquad i \in [n+1].$$
   This uses $2(n+1)$ lines and max threshold $s$.
2. **Inductive step ($t = 1, \dots, n$):** Suppose for each $i \in \{t, \dots, n+1\}$ we have derived
   $$Q^{(t)}_i \;:=\; \Bigl(A + \sum_{r \in \{t, \dots, n+1\} \setminus \{i\}} p_{rj} \ge s - 1\Bigr).$$
   Take $Q^{(t)}_t = (A + \sum_{r > t} p_{rj} \ge s - 1)$. For every $i \in \{t+1, \dots, n+1\}$:
   - Apply `Cl` with the hole clause $\overline{p_{tj}} \vee \overline{p_{ij}}$ to $Q^{(t)}_t$, yielding
     $$A + \overline{p_{tj}} + \overline{p_{ij}} + p_{ij} + \sum_{r > t,\, r \ne i} p_{rj} \ge s \qquad (\text{threshold } = s).$$
   - Apply `Sim`($p_{ij}$) to cancel $p_{ij} + \overline{p_{ij}}$, yielding
     $$A + \overline{p_{tj}} + \sum_{r > t,\, r \ne i} p_{rj} \ge s - 1 \qquad (\text{threshold } = s - 1).$$
   - Apply `Res` on variable $p_{tj}$ against $Q^{(t)}_i = (A + p_{tj} + \sum_{r > t,\, r \ne i} p_{rj} \ge s - 1)$, yielding
     $$Q^{(t+1)}_i \;:=\; \Bigl(A + \sum_{r \in \{t+1, \dots, n+1\} \setminus \{i\}} p_{rj} \ge s - 1\Bigr).$$
   Each $t$ uses $3(n+1-t)$ lines, totaling $\sum_{t=1}^n 3(n+1-t) = \frac{3}{2}n(n+1)$ lines, with every threshold in $\{s-1, s\}$.
3. At $t = n + 1$, $Q^{(n+1)}_{n+1}$ is $(A \ge s - 1)$. $\square$

### Proof of Theorem Part 1
Start from the source $0 \ge 0$ (`1` line) and apply `Cl` successively with the $n+1$ pigeon clauses $C_1, \dots, C_{n+1}$ (`n+1` lines), obtaining
$$\sum_{i=1}^{n+1} \sum_{h=1}^n p_{ih} \ge n + 1 \qquad (\text{threshold } = n + 1).$$
Now iterate over holes $j = 1, \dots, n$: before hole $j$, the current line is
$$A_j + \sum_{i=1}^{n+1} p_{ij} \ge n + 2 - j, \qquad A_j := \sum_{i=1}^{n+1} \sum_{h=j+1}^n p_{ih}.$$
Applying Lemma 1 with $s = n + 2 - j$ produces $A_j \ge n + 1 - j$ while keeping every threshold at most $n + 2 - j \le n + 1$. After $j = n$, $A_n = 0$ and the final line is $0 \ge 1$.
Total lines: $1 + (n+1) + n\bigl(2(n+1) + \frac{3}{2}n(n+1)\bigr) = \frac{3}{2}n^3 + \frac{7}{2}n^2 + 3n + 2$. Each line has at most $n(n+1)+1$ literals (all coefficients $\le 1$) and threshold $\le n + 1$, so the unary size is $O(n^5)$. $\square$

---

## Part 2: Exponential Lower Bound $2^{\Omega(n)}$ up to Degree of Falsity $\delta n$

Let $\pi$ be any $\mathrm{ThrRes}$ refutation of $\mathrm{PHP}^{n+1}_n$ with $S$ lines and $\operatorname{df}(\pi) \le k \le \frac{n}{400}$ (assume $n \ge 400$). For any line $L = (f \ge s)$ (`1 \le s \le k`), write
$$f = \sum_{i=1}^{n+1}\sum_{j=1}^n a_{ij}\,p_{ij} + \sum_{i=1}^{n+1}\sum_{j=1}^n b_{ij}\,\overline{p_{ij}}, \qquad a_{ij}, b_{ij} \in \mathbb{Z}_{\ge 0},$$
and define two sets associated with $L$:
$$S^+(L) := \{(i,j) \in [n+1]\times[n] : a_{ij} \ge 1\}, \qquad H^-(L) := \{j \in [n] : \exists i \in [n+1],\; b_{ij} \ge 1\}.$$

Call a line $L$ in $\pi$ **heavy** if either $|H^-(L)| \ge \frac{n}{11}$ or $|S^+(L)| \ge \frac{n^2}{80}$.

### Lemma 2 (Restriction of $\mathrm{ThrRes}$ Proofs under Partial Matchings)
Let $\rho$ be a partial matching of size $t = \lfloor n/2 \rfloor$ between $[n+1]$ and $[n]$, inducing the total assignment on touched variables: $p_{ij} = 1$ for $(i,j) \in \rho$, and $p_{ij} = 0$ whenever $i \in \operatorname{dom}(\rho)$ or $j \in \operatorname{im}(\rho)$ with $(i,j) \notin \rho$. Let $P_\rho = [n+1] \setminus \operatorname{dom}(\rho)$ ($|P_\rho| = m + 1$) and $H_\rho = [n] \setminus \operatorname{im}(\rho)$ ($|H_\rho| = m := \lceil n/2 \rceil$).
For each line $L = (f \ge s)$ in $\pi$, write $f|_\rho$ for the residual sum over unset literals and $s_\rho(L) := s - \sum_{\ell: \rho(\ell)=1} a_\ell$ (where $a_\ell$ is the multiplicity of $\ell$ in $f$). Then there is a valid $\mathrm{ThrRes}$ refutation $\pi|_\rho$ of $\mathrm{PHP}^{m+1}_m$ (over $P_\rho \times H_\rho$) such that every line $L'$ of $\pi|_\rho$ is either:
- $0 \ge 0$,
- $(f|_\rho \ge s_\rho(L))$ for a line $L$ of $\pi$ with $s_\rho(L) \ge 1$, or
- an intermediate gadget line $L'$ with $|S^+(L')| \le |S^+(L)| + 1$ and $|H^-(L')| \le |H^-(L)| + 1$ for some line $L$ of $\pi$ with $s_\rho(L) \ge 1$.

**Proof of Lemma 2.** First note that for any line $g \ge u$ ($u \ge 1$) and any unset variable $z$, applying `Weak`($z$), `Weak`($\overline{z}$), and `Sim`($z$) yields $g \ge u - 1$ in $3$ steps, adding at most $1$ to $|S^+|$ and $|H^-|$. Process the lines of $\pi$ in topological order, maintaining $L|_\rho := (f|_\rho \ge s_\rho(L))$ whenever $s_\rho(L) \ge 1$ (if $s_\rho(L) \le 0$, skip it as satisfied by $0 \ge 0$):
- **`Weak`($\ell$):** $f \ge s \to f + \ell \ge s$. If $\rho(\ell) = 0$ or unset, `Weak`($\ell|_\rho$) gives the conclusion (if $s_\rho = 0$, $s_\rho \le 0$). If $\rho(\ell) = 1$, then $s_\rho(L_{\text{out}}) = s_\rho(L_{\text{in}}) - 1$; if $s_\rho(L_{\text{out}}) \ge 1$, apply the $3$-step threshold-drop gadget to $L_{\text{in}}|_\rho$.
- **`Intro`($x$):** If $x$ is set by $\rho$, $s_\rho$ is unchanged (`(x+\bar x)(\rho)=1`). If $x$ is unset and $s_\rho(L_{\text{out}}) \ge 1$: if $s_\rho(L_{\text{in}}) \ge 1$, apply `Intro`($x$); if $s_\rho(L_{\text{in}}) = 0$, start from $0 \ge 0$, apply `Intro`($x$) to get $x+\overline{x} \ge 1$, then `Weak` step-by-step to add literals of $f|_\rho$ (every intermediate `Weak` line has $S^+ \subseteq S^+(L_{\text{out}})$ and $H^- \subseteq H^-(L_{\text{out}})$).
- **`Sim`($x$):** If $x$ is set by $\rho$, $s_\rho$ is unchanged. If $x$ is unset and $s_\rho(L_{\text{out}}) \ge 1$, then $s_\rho(L_{\text{in}}) = s_\rho(L_{\text{out}}) + 1 \ge 2$, so `Sim`($x$) applies directly.
- **`Cl`($C$):** If $\rho$ sets no literal of $C$ to $1$, then $C|_\rho$ is an input clause of $\mathrm{PHP}^{m+1}_m$ and $s_\rho(L_{\text{out}}) = s_\rho(L_{\text{in}}) + 1$; if $s_\rho(L_{\text{in}}) \ge 1$ apply `Cl`($C|_\rho$), while if $s_\rho(L_{\text{in}}) = 0$ apply `Cl`($C|_\rho$) to $0 \ge 0$ followed by `Weak` step-by-step for $f|_\rho$. If $\rho$ sets $c \ge 1$ literals of $C$ to $1$, then $s_\rho(L_{\text{out}}) = s_\rho(L_{\text{in}}) + 1 - c \le s_\rho(L_{\text{in}})$; apply `Weak` for $C|_\rho$ and the $3$-step threshold-drop gadget $(c-1)$ times (at most $+1$ variable in $S^+, H^-$ at the intermediate step).
- **`Res`($x$):** If $x$ is set by $\rho$ (say $\rho(x) = 1, \rho(\overline{x}) = 0$), then $(f + \overline{x} \ge s)|_\rho = (f \ge s)|_\rho$, so the conclusion equals the second premise. If $x$ is unset, both premises have threshold $s_\rho(L_{\text{out}})$; if $s_\rho(L_{\text{out}}) \ge 1$, `Res`($x$) applies directly.

Finally, $0 \ge 1$ has $s_\rho = 1$, so $\pi|_\rho$ derives $0 \ge 1$ from $0 \ge 0$ in $\mathrm{PHP}^{m+1}_m$. $\square$

### Lemma 3 (Semantic Complexity and Medium-Complexity Structural Lemma)
For any line $L' = (f' \ge s')$ ($s' \ge 1$) in $\pi|_\rho$, define $\mu_\rho(L')$ as the minimum size $|I'|$ of a subset $I' \subseteq P_\rho$ such that
$$\mathrm{Holes}_\rho \wedge \bigwedge_{i \in I'} C_i|_\rho \;\models\; (f' \ge s'),$$
where $\mathrm{Holes}_\rho$ is the conjunction of all hole clauses $\overline{p_{ij}} \vee \overline{p_{i'j}}$ on $P_\rho \times H_\rho$ and $C_i|_\rho = \bigvee_{j \in H_\rho} p_{ij}$. Then:
1. $\mu_\rho(0 \ge 0) = 0$ and $\mu_\rho(0 \ge 1) = m + 1$.
2. Across every inference in $\pi|_\rho$: `Weak`, `Intro`, `Sim`, and `Cl`($H_{i,i',j}$) do not increase $\mu_\rho$; `Cl`($C_i|_\rho$) increases $\mu_\rho$ by at most $1$; and `Res` satisfies $\mu_\rho(L') \le \mu_\rho(L'_1) + \mu_\rho(L'_2)$.
3. Consequently, $\pi|_\rho$ contains at least one line $L^* = (f' \ge s')$ ($s' \ge 1$) with $\mu_\rho(L^*) \in \bigl[\frac{m}{5}, \frac{2m}{5}\bigr)$ (for $m \ge 10$).
4. Any line $L' = (f' \ge s')$ ($s' \ge 1$) with $\mu_\rho(L') \in \bigl[\frac{m}{5}, \frac{2m}{5}\bigr)$ and $|H^-(L')| < \frac{m}{5}$ satisfies
   $$|S^+(L')| \;\ge\; \frac{m}{5} \cdot \frac{2m}{5} \;=\; \frac{2m^2}{25} \;\ge\; \frac{n^2}{50}.$$

**Proof of Lemma 3.**
(1)–(3): Every set of at most $m$ pigeons in $P_\rho$ can be injectively matched into the $m$ holes $H_\rho$, so $\mu_\rho(0 \ge 1) = m + 1$. Every rule except `Cl`($C_i|_\rho$) and `Res` preserves satisfaction on every assignment satisfying $\mathrm{Holes}_\rho$; for `Cl`($C_i|_\rho$) adding $i$ to $I'$ suffices; for `Res` on $x$, if $I_1, I_2$ witness the two premises then $I_1 \cup I_2$ witnesses the conclusion because either $x=0$ or $\overline{x}=0$ on every assignment. Picking the first line in topological order with $\mu_\rho \ge m/5$ gives $\mu_\rho \in [m/5, 2m/5)$ (since $\mu_\rho$ either increments by $\le 1$ or sums two values $< m/5$).

(4): Let $I' \subseteq P_\rho$ be minimal with $\mathrm{Holes}_\rho \wedge \bigwedge_{i \in I'} C_i|_\rho \models (f' \ge s')$; thus $|I'| = \mu_\rho(L') \ge \frac{m}{5}$. Fix any $i_0 \in I'$. By minimality of $I'$, there is an assignment $\alpha \in \{0,1\}^{P_\rho \times H_\rho}$ satisfying $\mathrm{Holes}_\rho$ and $\bigwedge_{i \in I' \setminus \{i_0\}} C_i|_\rho$ such that $f'(\alpha) \le s' - 1$. Notice $p_{i_0 j}(\alpha) = 0$ for all $j \in H_\rho$ (otherwise $\alpha$ satisfies $C_{i_0}|_\rho$ as well, contradicting $f'(\alpha) \le s' - 1$).
Now reduce $\alpha$ to $\alpha^*$ without increasing $f'$:
- For every $i' \notin I'$ and $j \in H_\rho$ with $p_{i'j}(\alpha)=1$: if $j \notin H^-(L')$, then $b_{i'j}=0$, so flipping $p_{i'j} \leftarrow 0$ changes $f'$ by $-a_{i'j} \le 0$.
- For every $i \in I' \setminus \{i_0\}$: pick one hole $j_i \in H_\rho$ with $p_{i, j_i}(\alpha) = 1$, and for every other hole $j \ne j_i$ with $p_{ij}(\alpha)=1$ and $j \notin H^-(L')$, flip $p_{ij} \leftarrow 0$ (which leaves $C_i|_\rho$ satisfied and does not increase $f'$).
In the resulting assignment $\alpha^*$, we still have $\mathrm{Holes}_\rho(\alpha^*) = 1$, $\bigwedge_{i \in I'\setminus\{i_0\}} C_i|_\rho(\alpha^*) = 1$, $p_{i_0 j}(\alpha^*) = 0$ for all $j \in H_\rho$, and $f'(\alpha^*) \le f'(\alpha) \le s' - 1$. Every hole occupied in $\alpha^*$ lies in $\{j_i : i \in I' \setminus \{i_0\}\} \cup H^-(L')$, which has size strictly less than $\frac{2m}{5} + \frac{m}{5} = \frac{3m}{5}$.
Therefore at least $m - \lfloor 3m/5 \rfloor \ge \frac{2m}{5}$ holes $j \in H_\rho$ are completely empty in $\alpha^*$. For each such empty hole $j$, flipping $p_{i_0 j}$ from $0$ to $1$ yields an assignment $\alpha^*_j$ satisfying $\mathrm{Holes}_\rho \wedge \bigwedge_{i \in I'} C_i|_\rho$, so $f'(\alpha^*_j) \ge s'$. Hence $a_{i_0 j} - b_{i_0 j} = f'(\alpha^*_j) - f'(\alpha^*) \ge 1$, giving $a_{i_0 j} \ge 1$. Summing over all $i_0 \in I'$ ($|I'| \ge m/5$) gives $|S^+(L')| \ge \frac{m}{5} \cdot \frac{2m}{5} = \frac{2m^2}{25} \ge \frac{n^2}{50}$ (since $m = \lceil n/2 \rceil \ge n/2$). $\square$

### Lemma 4 (Concentration under Random Partial Matchings)
Sample $\rho = \{(\sigma(u), \tau(u)) : 1 \le u \le t\}$ by choosing independent uniform permutations $\sigma \in S_{n+1}$ and $\tau \in S_n$, where $t = \lfloor n/2 \rfloor$. For every heavy line $L = (f \ge s)$ with $1 \le s \le \frac{n}{400}$ and $n \ge 400$:
$$\Pr_\rho\bigl[s_\rho(L) \ge 1\bigr] \;\le\; 2 \exp\!\left(-\frac{n}{320{,}000}\right).$$

**Proof of Lemma 4.**
- **Case 1: $|H^-(L)| \ge \frac{n}{11}$.** Pick a subset $J \subseteq H^-(L)$ of size $q = \lceil n/11 \rceil$, and for each $j \in J$ pick one $i_j \in [n+1]$ with $b_{i_j, j} \ge 1$; put $W = \{(i_j, j) : j \in J\}$. Every hole $j \in \operatorname{im}(\rho) \cap J$ with $(i_j, j) \notin \rho$ satisfies $\rho(p_{i_j, j}) = 0$, i.e., $\rho(\overline{p_{i_j, j}}) = 1$. Thus the number of literals in $f$ set to $1$ by $\rho$ is at least $|\operatorname{im}(\rho) \cap J| - |\rho \cap W|$.
  - Let $U = |\operatorname{im}(\rho) \cap J|$. Then $\mathbb{E}[U] = \frac{t q}{n} \ge \frac{n-1}{2n}\cdot \frac{n}{11} \ge \frac{n}{23}$ ($n \ge 400$). Revealing $\tau(1), \dots, \tau(t)$ one by one defines a Doob martingale whose one-step conditional expectation range has width at most $1$ (swapping two choices in $\tau$ changes $|\{\tau(1),\dots,\tau(t)\}\cap J|$ by at most $1$). By Hoeffding's lemma on each step, $\Pr[U < \frac{n}{40}] \le \exp\bigl(-\frac{2 (n/23 - n/40)^2}{t}\bigr) \le \exp(-n/4000)$.
  - Let $r = \lceil n/100 \rceil$. For $|\rho \cap W| \ge r$, some $r$-edge matching $M_r \subseteq W$ is contained in $\rho$. Since $e \lceil n/11 \rceil / \lceil n/100 \rceil \le 26$ for all $n \ge 400$, there are at most $\binom{q}{r} \le (eq/r)^r \le 26^r$ such subsets, and each fixed $r$-matching satisfies $\Pr[M_r \subseteq \rho] = \prod_{u=0}^{r-1} \frac{t - u}{(n+1-u)(n-u)} \le \left(\frac{n/2}{(n-r)^2}\right)^r \le n^{-r}$ (since $n \ge 400$). Hence $\Pr[|\rho \cap W| \ge r] \le (26/n)^r \le (26/400)^{n/100} \le \exp(-n/40) \le \exp(-n/4000)$ for all $n \ge 400$ (since $e^5 < (200/13)^2$).
  - Together, with probability at least $1 - 2\exp(-n/4000)$, at least $\frac{n}{40} - \lceil \frac{n}{100} \rceil > \frac{n}{400} \ge s$ negated literals are set to $1$, forcing $s_\rho(L) \le 0$.

- **Case 2: $|S^+(L)| \ge \frac{n^2}{80}$.** Let $Y = |\rho \cap S^+(L)|$. Each edge $e \in S^+(L)$ lies in $\rho$ with probability $\frac{t}{n(n+1)}$, so
  $$\mathbb{E}[Y] \;=\; |S^+(L)| \cdot \frac{\lfloor n/2 \rfloor}{n(n+1)} \;\ge\; \frac{n^2}{80} \cdot \frac{n-1}{2n(n+1)} \;\ge\; \frac{n}{165} \qquad (n \ge 400).$$
  Reveal $\sigma(1), \dots, \sigma(t)$ and then $\tau(1), \dots, \tau(t)$ (a $2t$-step Doob martingale for $Y$). Swapping two values $a, b$ at step $u$ in $\sigma$ (or $\tau$) alters at most $2$ pairs $(\sigma(v), \tau(v))$ in $\rho$, so the range width of each step's conditional expectation is at most $2$. By Hoeffding–Azuma over $2t \le n$ steps with step range $\le 2$, for $\lambda = \mathbb{E}[Y] - \frac{n}{400} \ge \frac{n}{165} - \frac{n}{400} > \frac{n}{285}$:
  $$\Pr\bigl[Y \le \tfrac{n}{400}\bigr] \;\le\; \exp\!\left(-\frac{2 \lambda^2}{(2t) \cdot 2^2}\right) \;\le\; \exp\!\left(-\frac{\lambda^2}{2n}\right) \;\le\; \exp\!\left(-\frac{n}{165{,}000}\right) \;\le\; \exp\!\left(-\frac{n}{320{,}000}\right).$$
  Whenever $Y > \frac{n}{400} \ge s$, $s_\rho(L) \le s - Y \le 0$. $\square$

### Proof of Theorem Part 2
Suppose for contradiction that $\pi$ has $S < \frac{1}{2} \exp(n / 320{,}000)$ lines and $\operatorname{df}(\pi) \le \frac{n}{400}$ (for $n \ge 400$). By Lemma 4 and a union bound over all $\le S$ heavy lines in $\pi$, there exists a partial matching $\rho$ of size $t = \lfloor n/2 \rfloor$ such that $s_\rho(L) \le 0$ for **every** heavy line $L$ of $\pi$.

By Lemma 2 and Lemma 3(3), the restricted refutation $\pi|_\rho$ of $\mathrm{PHP}^{m+1}_m$ ($m = \lceil n/2 \rceil$) contains a line $L^*$ with $\mu_\rho(L^*) \in \bigl[\frac{m}{5}, \frac{2m}{5}\bigr)$. By Lemma 2, $L^*$ satisfies $|S^+(L^*)| \le |S^+(L)| + 1$ and $|H^-(L^*)| \le |H^-(L)| + 1$ for some line $L$ of $\pi$ with $s_\rho(L) \ge 1$. Since $s_\rho(L) \ge 1$, $L$ is **not heavy**, meaning $|H^-(L)| < \frac{n}{11}$ and $|S^+(L)| < \frac{n^2}{80}$. Hence
$$|H^-(L^*)| \;\le\; |H^-(L)| + 1 \;<\; \frac{n}{11} + 1 \;\le\; \frac{m}{5} \qquad (n \ge 400,\; m = \lceil n/2 \rceil).$$
By Lemma 3(4), this forces
$$|S^+(L^*)| \;\ge\; \frac{n^2}{50}, \qquad \text{so} \qquad |S^+(L)| \;\ge\; |S^+(L^*)| - 1 \;\ge\; \frac{n^2}{50} - 1 \;>\; \frac{n^2}{80},$$
contradicting that $L$ is not heavy. Hence $S \ge \frac{1}{2} \exp(n / 320{,}000) = 2^{\Omega(n)}$. $\square$
