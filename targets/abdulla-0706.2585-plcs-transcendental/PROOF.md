# Proof: Exact Reachability Probability in PLCS Is Not Expressible in $(\mathbb{R}, +, *, \le)$

## 1. Statement (Scenario (3) for PLCS)

In *Decisive Markov Chains*, *LMCS* **3**(4:7):1–32, 2007 (`arXiv:0706.2585`, `quant_reach_exact.tex:393–413`), Abdulla, Ben Henda, and Mayr ask which of three scenarios holds for PVASS, PLCS, and PNTM regarding the exact quantitative reachability probability $\mathcal{P}^{\mathcal{M}}(s_0 \models \Diamond F)$ (where $F$ is a set of control-states):
- (1) effectively expressible in $(\mathbb{R}, +, *, \le)$ (non-uniformly),
- (2) expressible in $(\mathbb{R}, +, *, \le)$ (non-constructively),
- (3) not generally expressible in $(\mathbb{R}, +, *, \le)$, i.e., there is no corresponding formula at all.

**Theorem.** Scenario (3) holds unconditionally for **PLCS** (under the exact model of `lcs.tex:38–126`, alternating $\to_l (\to_d \to_l)^*$). More precisely, for **every** fixed rational loss rate $\lambda \in (0, 1)$, there exists a 4-state, 1-channel, 1-symbol PLCS $\mathcal{L}_\lambda$ with positive integer transition weights, initial state $(q_0, \varepsilon)$, and control-state target $F = \{q_{\mathrm{acc}}\}\text{-states}$ whose exact reachability probability
$$
p(\lambda) := \mathcal{P}^{\mathcal{M}_\lambda}\bigl((q_0, \varepsilon) \models \Diamond F\bigr) = \frac{1}{2} + \frac{1 - q - (q; q)_\infty}{2q^2}, \qquad q := 1 - \lambda,
$$
is **transcendental over $\mathbb{Q}$** (for $\lambda = \frac{1}{2}$, all transition weights equal $1$ and $p(\frac{1}{2}) = \frac{3}{2} - 2 \prod_{j=1}^{\infty}(1 - 2^{-j}) \approx 0.9224238098\ldots$). Consequently, no formula $\Phi(p)$ in $(\mathbb{R}, +, *, \le)$ defines $p(\lambda)$, and likewise no formula $\Phi(p, \lambda)$ in $(\mathbb{R}, +, *, \le)$ defines $\mathcal{P}^{\mathcal{M}_\lambda}((q_0, \varepsilon) \models \Diamond F)$ as a function of $\lambda$ (even for fixed $\mathcal{L}_\lambda$ with $\lambda$ treated as a parameter).

*(Scope note: This settles the PLCS case completely. The analogous questions for PVASS and PNTM remain open and are not claimed here.)*

## 2. Construction of $\mathcal{L}_\lambda$

Fix any rational $\lambda = \frac{a}{b} \in (0, 1)$ with integers $0 < a < b$, and set $q := 1 - \lambda = \frac{b - a}{b} \in (0, 1)$.

Define $\mathcal{L}_\lambda = (S, C, M, \Delta, \lambda, w)$ per `lcs.tex:38–52` by:
- **Control states:** $S = \{q_0, q_1, q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$.
- **Channel:** $C = \{c\}$ (single FIFO channel).
- **Message alphabet:** $M = \{\mathtt{m}\}$ (single symbol).
- **Transitions and weights** ($w : \Delta \to \mathbb{N}_{>0}$):
  1. $q_0 \xrightarrow{c!\mathtt{m}} q_0$, weight $b - a$ (for $\lambda = \frac{1}{2}$: $a=1, b=2$, weight $1$);
  2. $q_0 \xrightarrow{\mathrm{nop}} q_1$, weight $a$ (for $\lambda = \frac{1}{2}$: weight $1$);
  3. $q_1 \xrightarrow{c?\mathtt{m}} q_{\mathrm{rej}}$, weight $1$;
  4. $q_1 \xrightarrow{\mathrm{nop}} q_{\mathrm{acc}}$, weight $1$;
  5. $q_{\mathrm{acc}} \xrightarrow{\mathrm{nop}} q_{\mathrm{acc}}$, weight $1$;
  6. $q_{\mathrm{rej}} \xrightarrow{\mathrm{nop}} q_{\mathrm{rej}}$, weight $1$.
- **Initial state:** $s_0 = (q_0, \varepsilon)$.
- **Target set:** $F = \{(q_{\mathrm{acc}}, w) : w \in \{\mathtt{m}\}^*\}$ (a set of control-states, simultaneously upward- and downward-closed).

Check well-definedness: every control state has an always-enabled `nop` transition, so there are no deadlocks (`lcs.tex:87–98`). Since there is only one symbol $\mathtt{m}$, channel states are identified with their lengths $n \in \mathbb{N}$ ($\mathtt{m}^n$). Under $\to_l$ (`lcs.tex:115–120`), from length $n$ the probability of keeping $k$ messages ($0 \le k \le n$) is precisely $\binom{n}{k} \lambda^{n-k} q^k = \mathbb{P}(\mathrm{Bin}(n, q) = k)$.

## 3. Exact Reachability Probability

The induced Markov chain $\mathcal{M}_\lambda$ executes alternating steps $\to_l (\to_d \to_l)^*$ (`lcs.tex:122–125`). Let $K_s$ denote the channel length immediately after $s$ consecutive `q_0 -> q_0` discrete steps and the subsequent loss step (so $K_0 = 0$, since the initial loss step sends $\varepsilon \to \varepsilon$ with probability $1$).

**Lemma 1 (Exact distribution of $K_s$).** For every $s \ge 0$, $K_s$ has the distribution of a sum of $s$ independent Bernoulli random variables:
$$
K_s \stackrel{d}{=} \sum_{j=1}^{s} \mathrm{Bernoulli}(q^j).
$$
*Proof.* Induction on $s$. For $s = 0$, $K_0 = 0$ (empty sum). Suppose $K_s \stackrel{d}{=} \sum_{j=1}^{s} B_j$ with independent $B_j \sim \mathrm{Bernoulli}(q^j)$. The $(s+1)$-st transition $q_0 \xrightarrow{c!\mathtt{m}} q_0$ increments the channel length to $K_s + 1 = 1 + \sum_{j=1}^{s} B_j$, which represents $s + 1$ messages. The following loss step independently retains each message with probability $q$: the newly added message becomes $B'_1 \sim \mathrm{Bernoulli}(q)$, and each retained indicator $B_j$ becomes an independent $\mathrm{Bernoulli}(q \cdot q^j) = \mathrm{Bernoulli}(q^{j+1})$ (since the product of independent $\mathrm{Bernoulli}(q^j)$ and $\mathrm{Bernoulli}(q)$ variables is $\mathrm{Bernoulli}(q^{j+1})$). Hence $K_{s+1} \stackrel{d}{=} \sum_{j=1}^{s+1} \mathrm{Bernoulli}(q^j)$. $\square$

**Lemma 2 (Closed form for $p(\lambda)$).**
$$
p(\lambda) = \frac{1}{2} + \frac{1 - q - (q; q)_\infty}{2q^2},
$$
where $(q; q)_m := \prod_{j=1}^{m}(1 - q^j)$ and $(q; q)_\infty := \prod_{j=1}^{\infty}(1 - q^j) \in (0, 1)$.

*Proof.* At each discrete step in $q_0$, transition (1) is chosen with probability $\frac{b-a}{b} = q$ and transition (2) with probability $\frac{a}{b} = 1 - q$, independent of the channel length (both transitions are always enabled). Thus the number $S$ of times transition (1) is taken before transition (2) satisfies $\mathbb{P}(S = s) = q^s(1 - q)$ for all $s \ge 0$ (and $\mathbb{P}(S = \infty) = 0$).

Conditioned on $S = s$, right after taking transition (2) to $q_1$ (which leaves the channel unchanged) and applying the subsequent loss step, the channel length is $K'_s$, obtained by thinning each message of $K_s$ independently with probability $q$. By Lemma 1, $K'_s \stackrel{d}{=} \sum_{j=2}^{s+1} \mathrm{Bernoulli}(q^j)$ (empty sum $0$ for $s = 0$), so
$$
\mathbb{P}(K'_s = 0) = \prod_{j=2}^{s+1}(1 - q^j) = \frac{(q; q)_{s+1}}{1 - q}.
$$
At $(q_1, K'_s)$:
- If $K'_s = 0$, transition (3) ($c?\mathtt{m}$) is disabled, so transition (4) goes to $q_{\mathrm{acc}}$ with probability $1$.
- If $K'_s \ge 1$, transitions (3) and (4) are both enabled with weight $1$, so transition (4) goes to $q_{\mathrm{acc}}$ with probability $\frac{1}{2}$ and transition (3) goes to $q_{\mathrm{rej}}$ with probability $\frac{1}{2}$.

Both $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ are absorbing control-states. Therefore:
$$
\mathbb{P}(\Diamond F \mid S = s) = 1 \cdot \mathbb{P}(K'_s = 0) + \frac{1}{2}\bigl(1 - \mathbb{P}(K'_s = 0)\bigr) = \frac{1}{2} + \frac{1}{2}\,\frac{(q; q)_{s+1}}{1 - q}.
$$
Summing over $s \ge 0$ (with $m = s + 1 \ge 1$):
$$
p(\lambda) = \sum_{s=0}^{\infty} q^s(1 - q)\left(\frac{1}{2} + \frac{(q; q)_{s+1}}{2(1 - q)}\right)
= \frac{1}{2} + \frac{1}{2}\sum_{s=0}^{\infty} q^s (q; q)_{s+1}
= \frac{1}{2} + \frac{1}{2q^2}\sum_{m=1}^{\infty} q^{m+1}(q; q)_m.
$$
Now use the exact telescoping identity
$$
q^{m+1}(q; q)_m = \bigl(1 - (1 - q^{m+1})\bigr)(q; q)_m = (q; q)_m - (q; q)_{m+1}.
$$
Since $0 < q < 1$, the series $\sum_{j=1}^{\infty} q^j$ converges, so $(q; q)_m$ converges monotonically to $(q; q)_\infty \in (0, 1)$ as $m \to \infty$. Therefore:
$$
\sum_{m=1}^{\infty} q^{m+1}(q; q)_m = \lim_{M \to \infty}\bigl((q; q)_1 - (q; q)_{M+1}\bigr) = (1 - q) - (q; q)_\infty,
$$
yielding
$$
p(\lambda) = \frac{1}{2} + \frac{1 - q - (q; q)_\infty}{2q^2}.
$$
For $\lambda = q = \frac{1}{2}$, this simplifies to $p(\frac{1}{2}) = \frac{1}{2} + 2(\frac{1}{2} - (\frac{1}{2}; \frac{1}{2})_\infty) = \frac{3}{2} - 2(\frac{1}{2}; \frac{1}{2})_\infty$. $\square$

*(Remark: Note $p(\lambda) \in (\frac{1}{2}, 1)$ strictly for all $q \in (0, 1)$ since $0 < (q; q)_\infty < 1 - q$ and $q^2 > (1-q) - (q;q)_\infty$ follows from the interpretation as a probability, checked explicitly in `verify.py`.)*

## 4. Transcendence of $p(\lambda)$ and Undefinability in $(\mathbb{R}, +, *, \le)$

Recall the normalized Eisenstein series for $|q| < 1$:
$$
P(q) = 1 - 24\sum_{n=1}^{\infty}\sigma_1(n) q^n, \qquad
Q(q) = 1 + 240\sum_{n=1}^{\infty}\sigma_3(n) q^n, \qquad
R(q) = 1 - 504\sum_{n=1}^{\infty}\sigma_5(n) q^n,
$$
where $\sigma_k(n) = \sum_{d \mid n} d^k$.

**Theorem (Nesterenko, 1996, *Sb. Math.* 187(9):1319–1348; *Mat. Sb.* 187(9):65–96).** For every complex number $q$ with $0 < |q| < 1$, at least three of the four numbers $q, P(q), Q(q), R(q)$ are algebraically independent over $\mathbb{Q}$.

**Lemma 3 (Transcendence of $(q; q)_\infty$ and $p(\lambda)$).** For every algebraic $q \in (0, 1)$ (in particular, every rational $q = 1 - \lambda \in (0, 1)$), both $(q; q)_\infty$ and $p(\lambda)$ are transcendental over $\mathbb{Q}$.

*Proof.* Since $q$ is algebraic over $\mathbb{Q}$, $\mathrm{tr.deg}_{\mathbb{Q}}\,\mathbb{Q}(q, P(q), Q(q), R(q)) = \mathrm{tr.deg}_{\mathbb{Q}}\,\mathbb{Q}(P(q), Q(q), R(q))$. By Nesterenko's theorem, this transcendence degree is at least $3$; hence $P(q), Q(q), R(q)$ — and in particular $Q(q)$ and $R(q)$ — are algebraically independent over $\mathbb{Q}$.

By the classical modular discriminant identity (Jacobi / Ramanujan):
$$
q\,(q; q)_\infty^{24} = \Delta(q) = \frac{Q(q)^3 - R(q)^2}{1728}.
$$
If $\alpha := Q(q)^3 - R(q)^2$ were algebraic over $\mathbb{Q}$, there would exist a nonzero polynomial $g(t) \in \mathbb{Q}[t]$ with $g(\alpha) = 0$, giving a polynomial $h(x, y) := g(x^3 - y^2) \in \mathbb{Q}[x, y]$ satisfying $h(Q(q), R(q)) = 0$. Since $h(x, 0) = g(x^3) \not\equiv 0$, $h$ is nonzero, contradicting the algebraic independence of $Q(q)$ and $R(q)$. Thus $\alpha$, and hence $(q; q)_\infty^{24} = \frac{\alpha}{1728 q}$ (since $1728 q \in \overline{\mathbb{Q}}^\times$), is transcendental over $\mathbb{Q}$.

Because the algebraic numbers $\overline{\mathbb{Q}}$ form a field, $(q; q)_\infty \in \overline{\mathbb{Q}}$ would imply $(q; q)_\infty^{24} \in \overline{\mathbb{Q}}$, a contradiction. Therefore $(q; q)_\infty$ is transcendental over $\mathbb{Q}$. Finally, $p(\lambda) = \frac{1}{2} + \frac{1 - q}{2q^2} - \frac{1}{2q^2}(q; q)_\infty$ with $q \in \mathbb{Q} \cap (0, 1)$, so $p(\lambda)$ is a non-constant rational affine function of $(q; q)_\infty$ and is therefore transcendental over $\mathbb{Q}$. $\square$

**Proof of Scenario (3) for PLCS.** By Tarski's quantifier elimination for the first-order theory of real closed fields $(\mathbb{R}, +, *, \le)$ (cited in `0706.2585`, `quant_reach_exact.tex:125,253`), every formula $\varphi(x)$ with one free variable in the language $\{+, *, \le, 0, 1\}$ defines a finite union of points and open intervals with **real algebraic** endpoints. In particular, if $\varphi(x)$ holds for a unique real number $x_0$, then $x_0$ is real algebraic over $\mathbb{Q}$.

For any fixed rational $\lambda \in (0, 1)$, $p(\lambda) = \mathcal{P}^{\mathcal{M}_\lambda}((q_0, \varepsilon) \models \Diamond F)$ is transcendental over $\mathbb{Q}$ (Lemma 3), so **no** formula $\Phi(p)$ in $(\mathbb{R}, +, *, \le)$ defines $p(\lambda)$. Even if $\lambda$ is left as a free parameter, no formula $\Phi(p, \lambda)$ in $(\mathbb{R}, +, *, \le)$ can satisfy $\Phi(p, \lambda) \iff p = \mathcal{P}^{\mathcal{M}_\lambda}((q_0, \varepsilon) \models \Diamond F)$, since substituting any rational $\lambda = \frac{a}{b} \in (0, 1)$ (definable in $(\mathbb{R}, +, *, \le)$) would yield a unary formula uniquely defining the transcendental number $p(\lambda)$. Hence Scenario (3) holds for PLCS. $\square$

## 5. Computational Verification

Run `python3 -W error targets/abdulla-0706.2585-plcs-transcendental/verify.py` (pure integer and `fractions.Fraction` arithmetic; zero floats, zero `complex`, zero `ast.Div`, AST-audited):
1. Simulates the exact PLCS Markov chain $\to_l (\to_d \to_l)^*$ for $\lambda \in \{\frac{1}{2}, \frac{1}{3}, \frac{2}{3}, \frac{1}{4}, \frac{3}{5}\}$ over $12$ discrete steps using exact `Fraction` probabilities, confirming at every step:
   - total probability mass $= 1$,
   - exact distribution of $K_s$ matches the convolution $\sum_{j=1}^s \mathrm{Bernoulli}(q^j)$ (Lemma 1),
   - exact accumulated `q_acc` probability matches the partial sum $\sum_{s=0}^{t-2} q^s(1 - q)(\frac{1}{2} + \frac{1}{2}\prod_{j=2}^{s+1}(1 - q^j))$ identically as a `Fraction`.
2. Verifies the exact telescoping identity $\sum_{m=1}^{M} q^{m+1}(q; q)_m = (1 - q) - (q; q)_{M+1}$ and the exact rational enclosure of $p(\lambda)$:
   $$
   \frac{1}{2} + \frac{1 - q - (q; q)_{M+1}}{2q^2} < p(\lambda) < \frac{1}{2} + \frac{1 - q - (q; q)_{M+1} \cdot (1 - \sum_{j=M+2}^\infty q^j)}{2q^2}
   $$
   (using $\prod_{j > M+1}(1 - q^j) \ge 1 - \frac{q^{M+2}}{1 - q}$) for all $5$ values of $\lambda$ with $M = 40$, giving exact rational intervals (for $\lambda = \frac{1}{2}$, width $< 3 \times 10^{-13}$, pinning $p(\frac{1}{2}) \in (0.9224238098265, 0.9224238098268)$).
3. Verifies the modular discriminant identity $1728\,q\,(q; q)_\infty^{24} = Q(q)^3 - R(q)^2$ exactly in $\mathbb{Z}[q]$ modulo $q^{25}$ (every coefficient from $q^0$ through $q^{24}$ matches identically).
