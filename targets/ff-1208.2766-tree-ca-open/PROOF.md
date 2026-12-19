# Proof: Right-Closing Cellular Automata on Trees of Any Radius Are Open

**Target:** Gabriele Fici and Francesca Fiorenzi, *"Topological properties of cellular automata on trees"*, `arXiv:1208.2766` [cs.FL] (Aug 2012), §6 pp. 264–265 & §7 p. 266 (*EPTCS* **90**:255–266, `doi:10.4204/EPTCS.90.20`).

---

## Definitions and Notation (Verbatim from `arXiv:1208.2766`)

Let $\Sigma := \{0, 1, \dots, k - 1\}$ ($k \ge 1$), let $A$ be a nonempty finite alphabet, and for every $n \ge 1$ let $\Delta_n := \bigcup_{i=0}^{n-1} \Sigma^i$ denote the set of all words of length $\le n - 1$. (By convention, $\Delta_0 := \emptyset$.) For $f \in A^{\Sigma^*}$ and $v \in \Sigma^*$, the shifted configuration $f^v \in A^{\Sigma^*}$ is defined by $f^v(u) := f(vu)$.

- **CA of radius $r \ge 1$ (Definition 5):** A map $\tau : A^{\Sigma^*} \to A^{\Sigma^*}$ given by a local rule $\mu : A^{\Delta_{r+1}} \to A$ via $\tau(f)(v) := \mu((f^v)|_{\Delta_{r+1}})$. Note that for any $m \ge 1$ and $v \in \Sigma^*$, the block $\tau(f)|_{v \Delta_m}$ depends **exclusively** on $f|_{v \Delta_{m+r}}$, because for every $u \in \Delta_m$ and $z \in \Delta_{r+1}$, we have $|uz| \le (m - 1) + r = (m + r) - 1$, so $uz \in \Delta_{m+r}$.
- **Compatibility notation:** For $p \in A^{\Delta_n}$ and $q \in A^{\Delta_m}$ ($n, m \ge 1$), write $p \xrightarrow{\mu} q$ if there exists $f \in A^{\Sigma^*}$ such that $f|_{\Delta_n} = p$ and $\tau(f)|_{\Delta_m} = q$.
- **Right-closingness (Definition 26):** $\tau$ is **right-closing** (with witness $N \ge 1$) if whenever $p \in A^{\Delta_r}$ and $q \in A^{\Delta_{rN}}$ satisfy $p \xrightarrow{\mu} q$, there exists a unique tuple $(p_1, \dots, p_{k^r}) \in (A^{\Delta_r})^{k^r}$ such that for every $f \in A^{\Sigma^*}$,
  $$f|_{\Delta_r} = p \;\land\; \tau(f)|_{\Delta_{rN}} = q \;\Longrightarrow\; \forall i \in \{1, \dots, k^r\},\; f|_{v_i \Delta_r} = p_i,$$
  where $v_1, \dots, v_{k^r}$ enumerate $\Sigma^r$. Since $\Delta_{2r} = \Delta_r \sqcup \bigsqcup_{i=1}^{k^r} v_i \Delta_r$, this states equivalently that for any two configurations $f, g \in A^{\Sigma^*}$:
  $$f|_{\Delta_r} = g|_{\Delta_r} \;\land\; \tau(f)|_{\Delta_{rN}} = \tau(g)|_{\Delta_{rN}} \;\Longrightarrow\; f|_{\Delta_{2r}} = g|_{\Delta_{2r}}. \tag{1}$$
  *(Note: if $N = 0$ were allowed in Definition 26, $N = 1$ would also witness it since $\Delta_r \supseteq \emptyset$. Thus we take $N \ge 1$ without loss of generality.)*
- **Surjectivity (Corollary 28):** Every right-closing CA on $A^{\Sigma^*}$ is surjective. *(In particular, for every $m \ge 1$ and every block $q \in A^{\Delta_m}$, there exists $f \in A^{\Sigma^*}$ with $\tau(f)|_{\Delta_m} = q$.)*
- **Openness (Definition 32 & Remark 33):** $\tau$ is **open** if for every cylinder $C(w)$ ($w \in A^{\Delta_m}$, $m \ge 1$), its image $\tau(C(w))$ is a union of cylinders (equivalently, for every $g \in \tau(C(w))$, there exists $s \ge 1$ such that $C(g|_{\Delta_s}) \subseteq \tau(C(w))$).

---

## Lemma 1 (Arbitrary-Radius Block Extension Property)

Let $\tau : A^{\Sigma^*} \to A^{\Sigma^*}$ be a right-closing CA of radius $r \ge 1$ with witness $N \ge 1$. For every $p \in A^{\Delta_r}$, every $q \in A^{\Delta_{rN}}$ with $p \xrightarrow{\mu} q$, and every extension $q^+ \in A^{\Delta_{r(N+1)}}$ of $q$ (i.e., $q^+|_{\Delta_{rN}} = q$), we have
$$p \xrightarrow{\mu} q^+.$$

### Proof

Suppose for contradiction that there exist $p^{(0)} \in A^{\Delta_r}$, $q \in A^{\Delta_{rN}}$, and $q^+ \in A^{\Delta_{r(N+1)}}$ with $q^+|_{\Delta_{rN}} = q$ such that
$$p^{(0)} \xrightarrow{\mu} q \qquad \text{and} \qquad p^{(0)} \not\xrightarrow{\mu} q^+.$$
Fix once and for all a configuration $W_0 \in A^{\Sigma^*}$ witnessing $p^{(0)} \xrightarrow{\mu} q$, so $W_0|_{\Delta_r} = p^{(0)}$ and $\tau(W_0)|_{\Delta_{rN}} = q$.

We construct by induction on $t \ge 1$:
- pairwise distinct blocks $p^{(0)}, p^{(1)}, \dots, p^{(t)} \in A^{\Delta_r}$,
- an integer $H_t \ge rN$ that is a multiple of $r$, and
- a block $q^{(t)+} \in A^{\Delta_{H_t + r}}$,

satisfying:
1. **(I1)** $q^{(t)+}|_{\Delta_{r(N+1)}} = q^+$;
2. **(I2)** $p^{(i)} \not\xrightarrow{\mu} q^{(t)+}$ for every $i \in \{0, 1, \dots, t - 1\}$;
3. **(I3)** $p^{(t)} \xrightarrow{\mu} q^{(t)+}$.

**Base case ($t = 1$):** Set $H_1 := rN$ and $q^{(1)+} := q^+ \in A^{\Delta_{r(N+1)}}$. By Corollary 28 ($\tau$ is surjective), there exists a configuration $g \in A^{\Sigma^*}$ such that $\tau(g)|_{\Delta_{r(N+1)}} = q^+$. Set $p^{(1)} := g|_{\Delta_r} \in A^{\Delta_r}$. Then (I1) and (I3) hold immediately, (I2) holds by assumption ($p^{(0)} \not\xrightarrow{\mu} q^+$), and hence $p^{(1)} \ne p^{(0)}$.

**Inductive step ($t \to t + 1$):** Assume $p^{(0)}, \dots, p^{(t)}$, $H_t$, and $q^{(t)+}$ satisfy (I1)–(I3). By (I3), pick a configuration $W_t \in A^{\Sigma^*}$ such that $W_t|_{\Delta_r} = p^{(t)}$ and $\tau(W_t)|_{\Delta_{H_t + r}} = q^{(t)+}$. Set
$$D_t := H_t + 2r \qquad \text{and} \qquad H_{t+1} := D_t + rN = H_t + r(N + 2),$$
both integer multiples of $r$. Define a configuration $f_t \in A^{\Sigma^*}$ by grafting $W_0$ at every node of depth $D_t$:
$$f_t(w) := \begin{cases} W_t(w) & \text{if } |w| < D_t, \\ W_0(u) & \text{if } w = vu \text{ with } v \in \Sigma^{D_t},\; u \in \Sigma^*. \end{cases}$$
*(Since every $w \in \Sigma^*$ with $|w| \ge D_t$ decomposes uniquely as $w = vu$ with $v \in \Sigma^{D_t}$ and $u \in \Sigma^*$, $f_t$ is well-defined.)*

Note that $\Delta_{H_{t+1} + r} \setminus \Delta_{H_{t+1}}$ is the disjoint union $\bigsqcup_{v \in \Sigma^{D_t}} v \bigl(\Delta_{r(N+1)} \setminus \Delta_{rN}\bigr)$ (since $D_t + rN = H_{t+1}$ and $D_t + r(N+1) = H_{t+1} + r$). Define $q^{(t+1)+} \in A^{\Delta_{H_{t+1} + r}}$ by
$$q^{(t+1)+}(w) := \begin{cases} \tau(f_t)(w) & \text{if } |w| < H_{t+1}, \\ q^+(u) & \text{if } w = vu \text{ with } v \in \Sigma^{D_t},\; u \in \Delta_{r(N+1)} \setminus \Delta_{rN}. \end{cases}$$

We verify two key facts about $q^{(t+1)+}$:
- **Agreement with $q^{(t)+}$ on $\Delta_{H_t + r}$:** For every $w \in \Delta_{H_t + r}$, every node in $w \Delta_{r+1}$ has depth $\le (H_t + r - 1) + r = H_t + 2r - 1 = D_t - 1$, so $w \Delta_{r+1} \subseteq \Delta_{D_t}$, where $f_t$ agrees with $W_t$. Since $H_t + r < H_{t+1}$, we get $q^{(t+1)+}(w) = \tau(f_t)(w) = \tau(W_t)(w) = q^{(t)+}(w)$. Thus $q^{(t+1)+}|_{\Delta_{H_t + r}} = q^{(t)+}$.
- **Agreement with $q^+$ on $v \Delta_{r(N+1)}$ for every $v \in \Sigma^{D_t}$:** Take any $v \in \Sigma^{D_t}$ and $u \in \Delta_{r(N+1)}$. If $u \in \Delta_{rN}$, then $|vu| < D_t + rN = H_{t+1}$, and $(vu) \Delta_{r+1} \subseteq v \Sigma^*$, where $f_t^v = W_0$; hence $q^{(t+1)+}(vu) = \tau(f_t)(vu) = \tau(W_0)(u) = q(u) = q^+(u)$. If $u \in \Delta_{r(N+1)} \setminus \Delta_{rN}$, then $q^{(t+1)+}(vu) = q^+(u)$ by definition. Hence $q^{(t+1)+}|_{v \Delta_{r(N+1)}} = q^+$.

Now check (I1)–(I3) for $t + 1$:
- **(I1):** Since $r(N+1) \le H_t + r$, we have $q^{(t+1)+}|_{\Delta_{r(N+1)}} = q^{(t)+}|_{\Delta_{r(N+1)}} = q^+$.
- **(I2) for $0 \le i \le t - 1$:** Since $q^{(t+1)+}|_{\Delta_{H_t + r}} = q^{(t)+}$, any witness of $p^{(i)} \xrightarrow{\mu} q^{(t+1)+}$ also witnesses $p^{(i)} \xrightarrow{\mu} q^{(t)+}$, contradicting (I2) at step $t$.
- **(I2) for $i = t$:** Suppose for contradiction that some $g \in A^{\Sigma^*}$ satisfies $g|_{\Delta_r} = p^{(t)}$ and $\tau(g)|_{\Delta_{H_{t+1} + r}} = q^{(t+1)+}$. We prove by induction on $j = 0, 1, \dots, D_t / r$ that $g|_{\Delta_{(j+1) r}} = f_t|_{\Delta_{(j+1) r}}$:
  - *Base ($j = 0$):* $g|_{\Delta_r} = p^{(t)} = W_t|_{\Delta_r} = f_t|_{\Delta_r}$ (since $r < H_t + 2r = D_t$).
  - *Step ($j \to j + 1$, for $0 \le j \le D_t / r - 1$):* Take any $x \in \Sigma^{jr}$. By the induction hypothesis, $g^x|_{\Delta_r} = f_t^x|_{\Delta_r}$ (as $x \Delta_r \subseteq \Delta_{(j+1) r}$). Moreover, for every $u \in \Delta_{rN}$, we have $|xu| \le jr + rN - 1 \le (D_t - r) + rN - 1 < H_{t+1}$, so $x \Delta_{rN} \subseteq \Delta_{H_{t+1}}$, where $\tau(g) = q^{(t+1)+} = \tau(f_t)$; thus $\tau(g^x)|_{\Delta_{rN}} = \tau(f_t^x)|_{\Delta_{rN}}$. By right-closingness eq. (1) applied to $g^x$ and $f_t^x$, we obtain $g^x|_{\Delta_{2r}} = f_t^x|_{\Delta_{2r}}$, i.e., $g|_{x \Delta_{2r}} = f_t|_{x \Delta_{2r}}$. Taking the union over all $x \in \Sigma^{jr}$ (together with $g|_{\Delta_{(j+1) r}} = f_t|_{\Delta_{(j+1) r}}$) yields $g|_{\Delta_{(j+2) r}} = f_t|_{\Delta_{(j+2) r}}$.

  Setting $j = D_t / r$ gives $g|_{\Delta_{D_t + r}} = f_t|_{\Delta_{D_t + r}}$. Choosing any $v \in \Sigma^{D_t}$ (e.g., $v = 0^{D_t}$), the shifted configuration $g^v$ satisfies $g^v|_{\Delta_r} = f_t|_{v \Delta_r} = W_0|_{\Delta_r} = p^{(0)}$ and $\tau(g^v)|_{\Delta_{r(N+1)}} = \tau(g)|_{v \Delta_{r(N+1)}} = q^{(t+1)+}|_{v \Delta_{r(N+1)}} = q^+$, contradicting $p^{(0)} \not\xrightarrow{\mu} q^+$!
- **(I3):** By Corollary 28 ($\tau$ is surjective), there exists $g \in A^{\Sigma^*}$ with $\tau(g)|_{\Delta_{H_{t+1} + r}} = q^{(t+1)+}$. Set $p^{(t+1)} := g|_{\Delta_r} \in A^{\Delta_r}$. Then $p^{(t+1)} \xrightarrow{\mu} q^{(t+1)+}$, and by (I2), $p^{(t+1)} \notin \{p^{(0)}, \dots, p^{(t)}\}$.

Thus $p^{(0)}, p^{(1)}, p^{(2)}, \dots$ is an infinite sequence of pairwise distinct elements of the finite set $A^{\Delta_r}$, a contradiction. $\square$

---

## Theorem 1 (Right-Closing CA of Any Radius Are Open)

For every $k = |\Sigma| \ge 1$, every nonempty finite alphabet $A$, and every radius $r \ge 1$, every right-closing CA $\tau : A^{\Sigma^*} \to A^{\Sigma^*}$ is open.

### Proof

Let $N \ge 1$ be a right-closingness witness for $\tau$ (Definition 26). Any cylinder $C(w)$ with finite support $M \subset \Sigma^*$ can be written as a finite union of cylinders $C(p)$ with support $\Delta_{tr}$ for any integer $t \ge 1$ large enough that $M \subseteq \Delta_{tr}$. Since unions of open sets are open, it suffices to show that for every $t \ge 1$, every $p \in A^{\Delta_{tr}}$, and every $g \in \tau(C(p))$, setting $s := (t + N - 1) r \ge r$ and $q := g|_{\Delta_s}$, we have
$$C(q) \subseteq \tau(C(p)).$$

Fix $h \in C(q)$ (so $h|_{\Delta_s} = q = g|_{\Delta_s}$), and fix $F_0 \in C(p)$ with $\tau(F_0) = g$. We construct by induction on $j \ge 0$ a sequence of configurations $F_j \in A^{\Sigma^*}$ satisfying:
1. $F_j|_{\Delta_{tr}} = p$,
2. $\tau(F_j)|_{\Delta_{s + jr}} = h|_{\Delta_{s + jr}}$, and
3. for all $j \ge 0$, $F_{j+1}|_{\Delta_{(t + j) r}} = F_j|_{\Delta_{(t + j) r}}$.

**Base case ($j = 0$):** $F_0 \in C(p)$ satisfies (1) and $\tau(F_0)|_{\Delta_s} = g|_{\Delta_s} = q = h|_{\Delta_s}$, giving (2).

**Inductive step ($j \to j + 1$):** Set $m_j := (t + j - 1) r \ge 0$ (since $t \ge 1, j \ge 0$). Note that $m_j + rN = (t + j - 1 + N) r = s + jr$, and $m_j + r(N + 1) = s + (j + 1) r$. For each word $v \in \Sigma^{m_j}$:
- The shifted configuration $F_j^v$ satisfies $F_j^v|_{\Delta_r} \xrightarrow{\mu} \tau(F_j^v)|_{\Delta_{rN}} = \tau(F_j)|_{v \Delta_{rN}} = h|_{v \Delta_{rN}}$ (by (2), since $v \Delta_{rN} \subseteq \Delta_{m_j + rN} = \Delta_{s + jr}$).
- Because $h|_{v \Delta_{r(N+1)}}$ extends $h|_{v \Delta_{rN}}$, **Lemma 1** yields a configuration $f_v \in A^{\Sigma^*}$ such that
  $$f_v|_{\Delta_r} = F_j^v|_{\Delta_r} = F_j|_{v \Delta_r} \qquad \text{and} \qquad \tau(f_v)|_{\Delta_{r(N+1)}} = h|_{v \Delta_{r(N+1)}}.$$

Define $F_{j+1} \in A^{\Sigma^*}$ by
$$F_{j+1}(w) := \begin{cases} F_j(w) & \text{if } |w| < m_j, \\ f_v(u) & \text{if } w = vu \text{ with } v \in \Sigma^{m_j},\; u \in \Sigma^*. \end{cases}$$
*(When $m_j = 0$, i.e., $t = 1$ and $j = 0$, this simply sets $F_1 := f_\varepsilon$.)*

We verify (3), (1), and (2) for $j + 1$:
- **(3):** Since $\Delta_{(t + j) r} = \Delta_{m_j + r} = \Delta_{m_j} \sqcup \bigsqcup_{v \in \Sigma^{m_j}} v \Delta_r$ and $f_v|_{\Delta_r} = F_j|_{v \Delta_r}$ for every $v \in \Sigma^{m_j}$, we have $F_{j+1}|_{\Delta_{(t + j) r}} = F_j|_{\Delta_{(t + j) r}}$.
- **(1):** Since $tr \le (t + j) r$, (3) and (1) for $j$ give $F_{j+1}|_{\Delta_{tr}} = F_j|_{\Delta_{tr}} = p$.
- **(2):** Take any $w \in \Delta_{s + (j + 1) r}$.
  - If $|w| < m_j$: every node in $w \Delta_{r+1}$ has depth $\le (m_j - 1) + r = m_j + r - 1 = (t + j) r - 1$, so $w \Delta_{r+1} \subseteq \Delta_{(t + j) r}$, where $F_{j+1} = F_j$ by (3). Hence $\tau(F_{j+1})(w) = \tau(F_j)(w) = h(w)$ (since $m_j < s + jr$).
  - If $m_j \le |w| < s + (j + 1) r = m_j + r(N + 1)$: write $w = vu$ uniquely with $v \in \Sigma^{m_j}$ and $u \in \Delta_{r(N+1)}$. Since $F_{j+1}^v = f_v$, we have $\tau(F_{j+1})(w) = \tau(f_v)(u) = h(vu) = h(w)$.

**Passing to the limit:** By (3), for every $w \in \Sigma^*$, the value $F_j(w)$ is constant for all $j$ with $(t + j) r > |w|$; define $\tilde{f}(w)$ to be this stabilized value. By (1), $\tilde{f}|_{\Delta_{tr}} = F_0|_{\Delta_{tr}} = p$, so $\tilde{f} \in C(p)$. For every $w \in \Sigma^*$, choose $j$ large enough that $(t + j) r > |w| + r$ (note this also implies $s + jr = (t + j + N - 1) r > |w|$ since $N \ge 1$). Then $\tilde{f}|_{w \Delta_{r+1}} = F_j|_{w \Delta_{r+1}}$ (every node of $w \Delta_{r+1}$ has depth $\le |w| + r < (t + j) r$), so by (2), $\tau(\tilde{f})(w) = \tau(F_j)(w) = h(w)$.

Hence $\tau(\tilde{f}) = h \in \tau(C(p))$. Since $h \in C(q)$ was arbitrary, $C(q) \subseteq \tau(C(p))$, proving $\tau$ is open. $\square$
