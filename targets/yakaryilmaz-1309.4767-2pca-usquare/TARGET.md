# Yakaryılmaz (2013) & De Biasi–Yakaryılmaz (2014) — Unbounded-Error `2PCA` Recognizing `USQUARE`

- **status**: reported
- **source**:
  - Primary: Abuzer Yakaryılmaz, *"Log-space counter is useful for unary languages by help of a constant-size quantum register"*, `arXiv:1309.4767v2` (Sept 18, 2013), Section 4 (*Concluding remarks*), `L352`.
  - Follow-up confirming open status: Marzio De Biasi and Abuzer Yakaryılmaz, *"Unary languages recognized by two-way one-counter automata"*, `arXiv:1311.0849v2` (July 8, 2014), Section 1.
- **verbatim quotes**:
  - `arXiv:1309.4767v2`, `L352`:
    > *"For automata without counters, it is still open whether 2QCFAs can recognize a non-regular unary language. But, it is known that 2PFAs cannot recognize a non-regular unary language with bounded-error [Kan91B]. Moreover, $\mathtt{USQUARE}$ is a nonstochastic language [Tur81], not recognizable by 2PFAs with unbounded-error. Indeed, it is not known whether using a counter can help for 2PFAs."*
  - `arXiv:1311.0849v2` (Section 1):
    > *"up to our knowledge, there is not any known nondeterministic, alternating, or probabilistic one-counter automaton for it [$\mathtt{USQUARE} = \{a^{n^2} \mid n \ge 1\}$]."*
- **problem**: Does augmenting a two-way probabilistic finite automaton (`2PFA`) with a single classical counter (yielding a `2PCA`) allow recognizing the non-stochastic unary language $\mathtt{USQUARE} = \{a^{m^2} \mid m \ge 1\}$ with unbounded error (strict cutpoint $\frac{1}{2}$), strictly separating unbounded-error `2PCA`s from unbounded-error `2PFA`s?
- **result**: **YES (positively resolved).** We construct an explicit finite-state `2PCA` $\mathcal{P}$ (two-way read-only input head on $\cent a^n \$$, one classical counter $0 \le c \le n$ with zero/nonzero test and updates in $\{-1, 0, +1\}$, only **fair $\frac{1}{2}$ coin flips**, zero quantum memory) that:
  1. halts with probability $1$ on every input $a^n \in \{a\}^*$, in **polynomial expected time $O(n^2)$**;
  2. keeps counter value $0 \le c \le n$ on every computation path;
  3. achieves exact acceptance probability $\Pr[\mathcal{P} \text{ accepts } \varepsilon] = 0 < \frac{1}{2}$ and, for all $n \ge 1$,
     $$\Pr[\mathcal{P} \text{ accepts } a^n] = \frac{1}{2} + \frac{1}{4 \cdot 4^n (n!)^4 n^{2n}}\left(\frac{1}{2} - \prod_{i=1}^{n}(n - i^2)^2\right),$$
     which is strictly $> \frac{1}{2}$ iff $n = m^2$ for some integer $m \ge 1$ and strictly $< \frac{1}{2}$ otherwise!
  - *(Scope disclosure: `arXiv:1309.4767v2` `L350` separately asks whether nondeterminism, alternation, or randomness helps for **sublinear** $o(n)$ counter space on unary languages; that question remains open because our `2PCA` uses counter bound $c \le n$. Likewise, whether $\mathtt{USQUARE}$ is recognizable by a **bounded-error** `2PCA` remains open. What we resolve completely are `L352` — strictly separating unbounded-error `2PCA` from unbounded-error `2PFA` via the non-stochastic language $\mathtt{USQUARE}$ — and `arXiv:1311.0849v2`'s explicit statement that no probabilistic one-counter automaton was known for $\mathtt{USQUARE}$!)*
  - *(Bonus corollary: the exact same construction recognizes $\{a^{m^d} : m \ge 1\}$ for every fixed $d \ge 2$ using only fair coin flips, and $\{a^{p(m)} : m \ge 1\}$ for every non-constant polynomial $p \in \mathbb{Z}_{\ge 0}[x]$ using rational coin probabilities.)*
- **Gate 1 novelty check (`2026-12-12`)**:
  - Local repo (`ls targets/`, `rg "1309\.4767|1311\.0849|USQUARE"`): 0 hits.
  - Google Search (`"unbounded-error" "2PCA" "USQUARE"`, `"two-way probabilistic" "counter" "nonstochastic" OR "USQUARE"`, `"Log-space counter is useful for unary languages" "Yakaryilmaz"`): 0 prior constructions of a `2PCA` (bounded or unbounded error) for `USQUARE`.
  - OpenAlex API returned HTTP 429; Gate 2 (`@gate2-1`) will screen citers of `1309.4767`, `1311.0849`, and `1207.3880`, plus Yakaryılmaz/Say/Nakanishi/Gainutdinova/De Biasi 2012–2026 on unbounded-error `2PCA` and `USQUARE`.
