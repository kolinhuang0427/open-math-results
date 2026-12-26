# Disproof: The Cockayne–Favaron–Mynhardt Total Domination Conjecture for $K_r$-Covered Graphs

## Main Results

Recall that a finite simple graph $G = (V, E)$ is *$K_r$-covered* ($r \ge 2$) if every vertex lies in at least one clique $K_r$, *minimally $K_r$-covered* if removing any edge destroys $K_r$-coverage, and has *total domination number* $\gamma_t(G)$ equal to the minimum size of a subset $D \subseteq V$ such that every $v \in V$ has a neighbor in $D$.

Cockayne, Favaron, and Mynhardt (2004) conjectured that every $K_r$-covered graph $G$ of order $n$ with no $K_r$-component satisfies $\gamma_t(G) \le \frac{2n}{r+1}$ (proved for $r = 3, 4$ in 2004 and for $r = 5, 6$ by Favaron, Karami, and Sheikholeslami, *DMTCS* **10:1**, 2008).

**Theorem 1.** *For every integer $r \ge 1000$, there exists a finite, simple, connected, minimally $K_r$-covered graph $G_0$ (not isomorphic to $K_r$) such that*
$$\gamma_t(G_0) > \frac{2|V(G_0)|}{r + 1}.$$

**Corollary 2.** *For every integer $r \ge 10^8$, there exists a finite, simple, connected, minimally $K_r$-covered graph $G_0$ (not isomorphic to $K_r$) such that*
$$\gamma_t(G_0) > \frac{|V(G_0)| \ln r}{4r}.$$
*In particular, the ratio $\gamma_t(G_0) / \bigl(\frac{2|V(G_0)|}{r+1}\bigr)$ grows at least as $\Omega(\ln r)$ and is unbounded as $r \to \infty$.*

---

## Deterministic Reduction Lemma

**Lemma 1.** *Let $r \ge 3$ and $k := r - 1 \ge 2$. Let $V$ be a finite set of size $m$, and let $e_1, \dots, e_c$ be (not necessarily distinct) $k$-element subsets of $V$. Let $H := (V, \{e_1, \dots, e_c\})$, and let $\tau(H)$ be the minimum cardinality of a transversal $S \subseteq V$ satisfying $S \cap e_i \ne \emptyset$ for all $i \in \{1, \dots, c\}$.*

*Construct a finite simple graph $G_2$ as follows:*
1. *Let $Z := \{z_1, \dots, z_c\}$ be a set of $c$ distinct new vertices disjoint from $V$. Form the simple graph $G$ on vertex set $V \sqcup Z$ whose edge set is the union of all $\binom{r}{2}$ edges inside $e_i \cup \{z_i\}$ over $i = 1, \dots, c$ (merging any duplicate edges if two sets $e_i, e_j$ share a pair of vertices).*
2. *Form $G_1$ by deleting all isolated vertices of $G$ (namely $V \setminus \bigcup_{i=1}^c e_i$).*
3. *Let $s_0$ be the number of connected components of $G_1$ isomorphic to $K_r$. Form $G_2$ by deleting all such $K_r$-components.*

*Then:*
- *(a) $G_2$ is finite, simple, minimally $K_r$-covered, and has no $K_r$-component.*
- *(b) $|V(G_2)| \le m + c - r s_0 \le m + c$.*
- *(c) $\gamma_t(G_2) \ge \tau(H) - 2 s_0$.*
- *(d) Every $K_r$-component of $G_1$ contains a unique $z_i \in Z$, and its subset $e_i$ is disjoint from $e_j$ for all $j \ne i$.*

*Proof.*
- **(a)** Clearly $G$ (and hence every induced subgraph $G_1, G_2$) is finite and simple. Every $z_i$ lies in the clique $e_i \cup \{z_i\} \cong K_r$ in $G_1$, and every $v \in V \cap V(G_1)$ belongs to some $e_i$ and hence to $e_i \cup \{z_i\} \cong K_r$ in $G_1$. Deleting connected components of $G_1$ preserves membership in $K_r$-cliques for every surviving vertex and removes all $K_r$-components, so $G_2$ is $K_r$-covered with no $K_r$-component.
  For minimality, observe that for each $z_i \in V(G_2)$, its open neighborhood in $G_2$ is exactly $N_{G_2}(z_i) = e_i$ (since no edge was added between $z_i$ and any vertex outside $e_i$). Because $|e_i| = r - 1$, the *unique* $K_r$-clique in $G_2$ containing $z_i$ is $e_i \cup \{z_i\}$. Every edge $f \in E(G_2)$ belongs to $e_i \cup \{z_i\}$ for at least one $z_i \in V(G_2)$ (no other edges exist in $G$). Deleting $f$ destroys the clique $e_i \cup \{z_i\}$, leaving $z_i$ in no $K_r$-clique of $G_2 - f$. Hence $G_2$ is minimally $K_r$-covered.
- **(b)** $|V(G_1)| \le |V| + |Z| = m + c$, and Step 3 deletes $s_0$ disjoint components of size $r$ each.
- **(c)** Let $D_2$ be a minimum total dominating set of $G_2$ (with $D_2 = \emptyset$ if $V(G_2) = \emptyset$). Since $r \ge 3$, every $K_r$-component has total domination number $2$, so adding two arbitrary vertices from each of the $s_0$ $K_r$-components of $G_1$ yields a total dominating set $D_1$ of $G_1$ with $|D_1| = \gamma_t(G_2) + 2 s_0$.
  Now eliminate vertices of $Z$ from $D_1$ one at a time. Suppose $z_i \in D_1$. Because $D_1$ is a total dominating set of $G_1$ and $N_{G_1}(z_i) = e_i$, there exists some $u_i \in e_i \cap D_1$. Since $|e_i| = k = r - 1 \ge 2$, choose any vertex $w_i \in e_i \setminus \{u_i\}$, and set $D_1' := (D_1 \setminus \{z_i\}) \cup \{w_i\}$. Clearly $|D_1'| \le |D_1|$ and $|D_1' \cap Z| = |D_1 \cap Z| - 1$. Moreover, $D_1'$ is still a total dominating set of $G_1$:
  - $z_i$ is adjacent to $u_i \in D_1'$;
  - $w_i$ is adjacent to $u_i \in D_1'$ (since $u_i, w_i$ are distinct vertices of the clique $e_i$);
  - any other vertex $x \in N_{G_1}(z_i) = e_i$ is adjacent to $u_i \in D_1'$ (if $x \ne u_i$) or to $w_i \in D_1'$ (if $x = u_i$);
  - every vertex previously adjacent to some member of $D_1 \setminus \{z_i\}$ remains adjacent to that same member.
  Repeating until no vertex of $Z$ remains gives a total dominating set $D^* \subseteq V \cap V(G_1)$ of $G_1$ with $|D^*| \le |D_1| = \gamma_t(G_2) + 2 s_0$. For every $i \in \{1, \dots, c\}$, the vertex $z_i \in V(G_1)$ must have a neighbor in $D^*$; since $N_{G_1}(z_i) = e_i$, we have $D^* \cap e_i \ne \emptyset$. Thus $D^*$ is a transversal of $H$, so $\tau(H) \le |D^*| \le \gamma_t(G_2) + 2 s_0$.
- **(d)** Let $C$ be a $K_r$-component of $G_1$. Every vertex of $V \cap V(G_1)$ belongs to some $e_i$ and thus shares a component with $z_i$, so $C$ contains at least one $z_i \in Z$. It cannot contain two distinct $z_i, z_j \in Z$, because $z_i$ and $z_j$ are non-adjacent in $G_1$ whereas $C$ is a clique. Since $e_i \cup \{z_i\}$ is a clique of order $r = |V(C)|$, we have $V(C) = e_i \cup \{z_i\}$. If some $j \ne i$ satisfied $e_j \cap e_i \ne \emptyset$, then $z_j$ would have a path of length $2$ to $z_i$ via any $v \in e_j \cap e_i$, forcing $z_j \in V(C)$, a contradiction. $\blacksquare$

---

## Elementary Analytical Inequalities

We record three standard inequalities with 1-line proofs:
1. For all $t \ge 1$ and $m \ge t$, $\binom{m}{t} \le \frac{m^t}{t!} \le \left(\frac{em}{t}\right)^t$, since $e^t = \sum_{j=0}^\infty \frac{t^j}{j!} > \frac{t^t}{t!}$.
2. For all $x \in \mathbb{R}$, $1 - x \le e^{-x}$.
3. For all $x \in [0, 1/2]$, $1 - x \ge e^{-x - x^2}$, since $-\ln(1 - x) = \sum_{j=1}^\infty \frac{x^j}{j} \le x + \frac{x^2}{2}\sum_{j=0}^\infty x^j = x + \frac{x^2}{2(1-x)} \le x + x^2$.

---

## Proof of Theorem 1 ($r \ge 1000$)

Fix any integer $r \ge 1000$, and set
$$k := r - 1, \qquad \ell := 3, \qquad c := 10^6 r^2, \qquad m := \ell c = 3c, \qquad \varepsilon := \frac{1}{100 r}, \qquad t := \left\lfloor \frac{8 c}{r + 1} + 2\varepsilon c \right\rfloor.$$
Let $V := \{1, \dots, m\}$, and sample $e_1, \dots, e_c$ independently and uniformly at random from the $\binom{m}{k}$ subsets of $V$ of size $k$. Apply Lemma 1 to obtain $G_1$, $G_2$, and $s_0$.

### Step 1: Bounding $\mathbb{P}(s_0 \ge \varepsilon c)$

For any fixed $i \in \{1, \dots, c\}$, by Lemma 1(d) and independence, conditioning on $e_i$ (any $k$-subset of $V$) gives
$$\mathbb{P}(z_i \text{ lies in a } K_r\text{-component}) \le \mathbb{P}(\forall j \ne i,\; e_j \cap e_i = \emptyset) = \left(\frac{\binom{m - k}{k}}{\binom{m}{k}}\right)^{c - 1}.$$
Now
$$\frac{\binom{m - k}{k}}{\binom{m}{k}} = \prod_{a=0}^{k-1} \frac{m - k - a}{m - a} = \prod_{a=0}^{k-1} \left(1 - \frac{k}{m - a}\right) \le \left(1 - \frac{k}{m}\right)^k \le e^{-k^2 / m},$$
where we used $m - a \le m$ and inequality (2). (Note $m = 3 \cdot 10^6 r^2 > 2r > 2k$.) Since $c \ge 2$, we have $c - 1 \ge \frac{c}{2}$, so $\frac{k^2(c - 1)}{m} = \frac{k^2(c - 1)}{3c} \ge \frac{k^2}{6}$. By linearity of expectation,
$$\mathbb{E}[s_0] \le c \, e^{-k^2 / 6}.$$
For all $r \ge 1000$, $k^2 = (r - 1)^2 = r^2 - 2r + 1 > 6r$ (as $r^2 - 8r + 1 > 0$), so $\frac{k^2}{6} > r$. Using $e^r > \frac{r^2}{2}$, we get $e^{k^2/6} > e^r > \frac{r^2}{2} \ge 500 r$. By Markov's inequality,
$$\mathbb{P}(s_0 \ge \varepsilon c) \le \frac{\mathbb{E}[s_0]}{\varepsilon c} \le 100 r \, e^{-k^2 / 6} < \frac{100 r}{500 r} = \frac{1}{5}.$$

### Step 2: Bounding $\mathbb{P}(\tau(H) \le t)$

Notice $t \ge \frac{8c}{r+1} - 1 \ge 1$ and
$$t \le \left(\frac{8}{r + 1} + \frac{2}{100 r}\right) c < \left(\frac{8}{r} + \frac{1}{50 r}\right) c = \frac{401}{50 r} c.$$
Set $\beta := \frac{t}{m} = \frac{t}{3c}$ and $\beta' := \frac{t}{m - k}$. Then:
- $\beta < \frac{401}{150 r} \le \frac{401}{150000} < \frac{27}{10000}$ (since $401 \cdot 10000 = 4010000 < 4050000 = 27 \cdot 150000$).
- Since $k = r - 1 < r \le \frac{c}{10^6 r} < \frac{c}{100}$, we have $m - k > \frac{299}{100} c$ and $m > t + k$. Thus
  $$\beta' = \frac{t}{m - k} < \frac{401}{50 r} \cdot \frac{100}{299} = \frac{802}{299 r} < \frac{269}{100 r}$$
  (since $802 \cdot 100 = 80200 < 80431 = 299 \cdot 269$). In particular, $\beta' < \frac{269}{100000} < \frac{1}{2}$.

For any fixed subset $S \subseteq V$ of size $t$, each $e_i$ misses $S$ with probability
$$\mathbb{P}(e_i \cap S = \emptyset) = \frac{\binom{m - t}{k}}{\binom{m}{k}} = \prod_{a=0}^{k-1} \left(1 - \frac{t}{m - a}\right) \ge \left(1 - \frac{t}{m - k}\right)^k = (1 - \beta')^k,$$
since $m - a \ge m - k > 0$ for all $0 \le a \le k - 1$. By inequality (3) and $k < r$,
$$k\bigl(\beta' + (\beta')^2\bigr) < r \cdot \frac{269}{100 r}\left(1 + \frac{269}{100000}\right) = \frac{269 \cdot 100269}{10000000} = \frac{26972361}{10000000} < \frac{27}{10}.$$
Hence $(1 - \beta')^k > e^{-27/10} > \frac{1}{15}$ (verified in exact integer arithmetic via $e^{27} < 15^{10}$ in `verify.py`; numerically $e^{2.7} \approx 14.8797 < 15$).

By independence of $e_1, \dots, e_c$ and inequality (2),
$$\mathbb{P}(S \text{ hits all } e_i) = \bigl(1 - \mathbb{P}(e_1 \cap S = \emptyset)\bigr)^c \le \bigl(1 - (1 - \beta')^k\bigr)^c < \left(1 - \frac{1}{15}\right)^c \le \exp\!\left(-\frac{c}{15}\right).$$
On the other hand, by inequality (1), $\binom{m}{t} \le \left(\frac{em}{t}\right)^t = \exp\!\bigl(3c \cdot \beta \ln(e/\beta)\bigr)$. The function $f(x) := x \ln(e/x)$ satisfies $f'(x) = \ln(1/x) > 0$ on $(0, 1)$, so $f$ is strictly increasing on $(0, 1)$. Since $0 < \beta < \frac{27}{10000} < 1$ and $\frac{10000}{27} < 400 < e^6$ (verified via $e^6 > 400$ in `verify.py`; numerically $e^6 \approx 403.4288$), we obtain
$$3 \beta \ln\frac{e}{\beta} < 3 \cdot \frac{27}{10000} \left(1 + \ln\frac{10000}{27}\right) < \frac{81}{10000} \cdot 7 = \frac{567}{10000}.$$
Since $\frac{1}{15} - \frac{567}{10000} = \frac{1495}{150000} > \frac{9}{1000}$, the union bound over all $\binom{m}{t}$ subsets $S \subseteq V$ of size $t$ gives
$$\mathbb{P}(\tau(H) \le t) \le \binom{m}{t} \exp\!\left(-\frac{c}{15}\right) < \exp\!\left(-\frac{9 c}{1000}\right) \le e^{-9000} < 2^{-9000} < \frac{1}{2}$$
(using $c = 10^6 r^2 \ge 10^6$ and $e > 2$).

### Step 3: Existence and Passing to a Connected Component

By Steps 1 and 2,
$$\mathbb{P}(\tau(H) \le t \;\text{ or }\; s_0 \ge \varepsilon c) < \frac{1}{2} + \frac{1}{5} = \frac{7}{10} < 1.$$
Hence there exists a realization of $e_1, \dots, e_c$ with $\tau(H) \ge t + 1$ and $s_0 < \varepsilon c$. For this realization, Lemma 1(b)–(c) and the definition of $t = \lfloor \frac{8c}{r+1} + 2\varepsilon c \rfloor$ give
$$\gamma_t(G_2) \ge \tau(H) - 2 s_0 > (t + 1) - 2\varepsilon c > \left(\frac{8c}{r+1} + 2\varepsilon c\right) - 2\varepsilon c = \frac{8c}{r+1} = \frac{2(m + c)}{r + 1} \ge \frac{2|V(G_2)|}{r + 1}.$$
(In particular $\gamma_t(G_2) > 0$, so $V(G_2) \ne \emptyset$.)

Let $C_1, \dots, C_q$ ($q \ge 1$) be the connected components of $G_2$. Since total domination is additive over connected components,
$$\sum_{j=1}^q \gamma_t(C_j) = \gamma_t(G_2) > \frac{2}{r+1} \sum_{j=1}^q |V(C_j)|.$$
Therefore at least one component $G_0 := C_j$ satisfies $\gamma_t(G_0) > \frac{2|V(G_0)|}{r+1}$. By Lemma 1(a), $G_0$ is finite, simple, connected, minimally $K_r$-covered (deleting an edge inside a component destroys $K_r$-coverage in that component), and not isomorphic to $K_r$. This proves Theorem 1. $\blacksquare$

---

## Proof of Corollary 2 ($r \ge 10^8$)

Fix any integer $r \ge 10^8$, and set $k := r - 1$, $\ell := 1$, $c := 10^6 r^2$, $m := c$, $\varepsilon := \frac{1}{100 r}$, and $t := \left\lfloor \frac{\ln r}{2r} c + 2\varepsilon c \right\rfloor$.

1. **Bound on $s_0$:** As in Step 1 of Theorem 1, $\mathbb{E}[s_0] \le c \, e^{-k^2 / (2\ell)} = c \, e^{-(r-1)^2/2}$. Since $(r - 1)^2/2 > r$ and $e^r > \frac{r^2}{2} > 500 r$ for $r \ge 10^8$, Markov's inequality gives $\mathbb{P}(s_0 \ge \varepsilon c) < \frac{1}{5}$.
2. **Bound on $\tau(H)$:** For $r \ge 10^8$, we have $\ln r > 18$ (since $e^{18} < 10^8$, verified in `verify.py`). Thus $\frac{2}{100 r} = \frac{0.02}{r} < \frac{0.01 \ln r}{r}$, so
   $$\beta := \frac{t}{c} \le \frac{51 \ln r}{100 r}.$$
   Since $k = r - 1 < \frac{c}{10^6 r} < \frac{c}{1000}$, we have $m - k > \frac{999}{1000} c$ and hence
   $$\beta' := \frac{t}{m - k} \le \frac{51 \ln r}{100 r} \cdot \frac{1000}{999} < \frac{52 \ln r}{100 r}$$
   (since $51000 < 51948 = 52 \cdot 999$). Moreover, since $\frac{\ln r}{r}$ is strictly decreasing for $r \ge e$ and at $r = 10^8$ we have $\ln(10^8) < 19$ (since $e^{19} > 10^8$), we have $\beta' < \frac{52 \cdot 19}{100 \cdot 10^8} < \frac{1}{1000} < \frac{1}{2}$. Therefore
   $$k\bigl(\beta' + (\beta')^2\bigr) < r \cdot \frac{52 \ln r}{100 r}\left(1 + \frac{1}{1000}\right) = \frac{52052}{100000} \ln r < \frac{53}{100} \ln r,$$
   so by inequality (3), $(1 - \beta')^k > r^{-53/100}$.
   On the other hand, setting $\beta_0 := \frac{51 \ln r}{100 r} \in (0, 1)$, we have $\beta \le \beta_0$ and $\frac{e}{0.51 \ln r} < \frac{3}{9} < 1$ (as $\ln r > 18$ and $e < 3$), so $\ln(e/\beta_0) < \ln r$. Since $x \mapsto x \ln(e/x)$ is strictly increasing on $(0, 1)$,
   $$\beta \ln\frac{e}{\beta} \le \beta_0 \ln\frac{e}{\beta_0} < \frac{51 (\ln r)^2}{100 r}.$$
   To compare $\frac{51 (\ln r)^2}{100 r}$ with $\frac{1}{2} r^{-53/100}$, write $u := \frac{47}{100} \ln r > 0$. By the Taylor series of $e^u$,
   $$r^{47/100} = e^u > \frac{u^6}{6!} = \frac{47^6 (\ln r)^6}{720 \cdot 10^{12}}.$$
   Since $\ln r > 18$, we have
   $$\frac{47^6 (\ln r)^4}{720 \cdot 10^{12}} > \frac{47^6 \cdot 18^4}{720 \cdot 10^{12}} = \frac{10779215329 \cdot 104976}{720000000000000} > \frac{15}{10} > \frac{102}{100} = 2 \cdot \frac{51}{100}$$
   (exact integer inequality verified in `verify.py`). Dividing by $2 r$ gives $\frac{51 (\ln r)^2}{100 r} < \frac{1}{2} r^{-53/100}$. Hence
   $$\mathbb{P}(\tau(H) \le t) \le \exp\!\left(c\left(\beta \ln\frac{e}{\beta} - (1 - \beta')^k\right)\right) < \exp\!\left(-\frac{c}{2} r^{-53/100}\right) = \exp\!\left(-500000 \, r^{147/100}\right) < \frac{1}{2}.$$
3. **Conclusion:** By the union bound ($\frac{1}{2} + \frac{1}{5} < 1$), there exists a realization with $\tau(H) \ge t + 1$ and $s_0 < \varepsilon c$. Then
   $$\gamma_t(G_2) \ge \tau(H) - 2 s_0 > (t + 1) - 2\varepsilon c > \frac{c \ln r}{2r} = \frac{(2c) \ln r}{4r} \ge \frac{|V(G_2)| \ln r}{4r}.$$
   Averaging over the connected components of $G_2$ yields a finite, simple, connected, minimally $K_r$-covered graph $G_0$ (not isomorphic to $K_r$) with $\gamma_t(G_0) > \frac{|V(G_0)| \ln r}{4r}$. $\blacksquare$
