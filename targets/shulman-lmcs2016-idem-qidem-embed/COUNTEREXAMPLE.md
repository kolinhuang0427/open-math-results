# Disproof of `Idem(X) -> QIdem(X)` Being an Embedding (Shulman, LMCS 2016, Open Problem 10.2)

> **Disclaimer:** This disproof and accompanying computational check are **not externally peer-reviewed and not formalized in Lean 4 / Coq / Agda**.
>
> **Verification note:** `verify.py` performs **finite pure-integer algebraic sanity checks only** (group cancellation, loop-space shifts on finite $K(\mathbb{Z}/m\mathbb{Z}, k)$, and fiber non-equality). It is **not** a computer-verified proof in HoTT / Lean 4 / Coq / Agda. The proof is the synthetic HoTT argument below.

## 1. Problem Statement (Shulman, *LMCS* 12(3:9):1–24, 2016, §10, p. 23)

From Michael Shulman, *"Idempotents in intensional type theory"*, *Logical Methods in Computer Science* **12**(3:9):1–24, 2016 (`doi:10.2168/LMCS-12(3:9)2016`, final typeset journal PDF `arXiv:1507.03634v3`, 12 Sep 2016, `Published Sep. 13, 2016`, §10, p. 23):

> **Open Problem 10.2.** Is the section $\mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ an embedding? Equivalently, by Theorem 3.10, does the type $\mathsf{uli}(\mathsf{split}(f, I, J)) = (f, I, J)$ admit a weakly constant endofunction for every quasi-idempotent $(f, I, J)$? I expect the answer is no, but an explicit counterexample would be nice to have.

*(The earlier `arXiv:1507.03634v2` / `lmcs:2027/pdf` version, 16 Aug 2016, writes **"is the type $\mathsf{uli}(\mathsf{split}(f, I, J)) = (f, I, J)$ collapsible"** — the exact same mathematical property, since a type is collapsible iff it admits a weakly constant endofunction.)*

We recall the definitions from Shulman (2016), with path composition written in diagrammatic left-to-right order $p q : a = c$ for $p : a = b$ and $q : b = c$ (HoTT Book references are to `[Uni13]`):

- $\mathsf{PIdem}(X) :\equiv \sum_{f : X \to X} \prod_{x : X} (f(f(x)) = f(x))$.
- $\mathsf{QIdem}(X) :\equiv \sum_{(f, I) : \mathsf{PIdem}(X)} \prod_{x : X} (\mathsf{ap}_f(I(x)) = I(f(x)))$.
- $\mathsf{Retr}(X) :\equiv \sum_{A : \mathsf{Type}} \sum_{r : X \to A} \sum_{s : A \to X} \prod_{a : A} (r(s(a)) = a)$ (matching Shulman p. 14; `Definition 3.2` on p. 6 writes the same data in the swapped order $(A, s, r, H)$).
- $\pi : \mathsf{Retr}(X) \to \mathsf{PIdem}(X)$ sends $(A, r, s, H)$ to $(s \circ r,\, \lambda x.\,\mathsf{ap}_s(H(r(x))))$ (`Lemma 3.3`).
- $\mathsf{uli} : \mathsf{Retr}(X) \to \mathsf{QIdem}(X)$ lifts $\pi$ by adding the canonical witness $J$ from `Lemma 3.6`, so $\mathrm{pr}_1 \circ \mathsf{uli} \equiv \pi$.
- Assuming function extensionality, `Theorem 5.3` defines $\mathsf{split} : \mathsf{QIdem}(X) \to \mathsf{Retr}(X)$. Assuming univalence, `Theorem 6.2` proves $\mathsf{split} \circ \mathsf{uli} = \mathrm{id}_{\mathsf{Retr}(X)}$.
- `Definition 9.1` defines $\mathsf{Idem}(X) :\equiv \sum_{a : \mathbb{N} \to \mathsf{QIdem}(X)} \prod_{n : \mathbb{N}} (\mathsf{uli}(\mathsf{split}(a_{n+1})) = a_n)$ as the splitting (`Theorem 5.3`) of $\mathsf{uli} \circ \mathsf{split} : \mathsf{QIdem}(X) \to \mathsf{QIdem}(X)$, with section $s : \mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ given by $s(a, \alpha) :\equiv a_0$.
- A function $u : A \to B$ is an *embedding* if for all $b : B$, the homotopy fiber $\mathsf{fib}_u(b) :\equiv \sum_{a : A} (u(a) = b)$ is a mere proposition; equivalently (`[Uni13, Theorem 4.6.3]`), $\mathsf{ap}_u : (a_1 =_A a_2) \to (u(a_1) =_B u(a_2))$ is an equivalence for all $a_1, a_2 : A$.

## 2. Main Theorem (Negative Resolution of Open Problem 10.2)

**Theorem.** *In homotopy type theory — specifically intensional Martin-Löf type theory with function extensionality, univalence, propositional truncation, and the Eilenberg–MacLane space $X :\equiv K(\mathbb{Z}, 3)$ of Licata–Finster `[LF14]` (or $K(G, 3)$ for any nontrivial abelian group $G$, e.g., $\lVert S^3 \rVert_3$) — the canonical section $s : \mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ is **not** an embedding. Consequently:*
1. *For $i :\equiv (X, \mathrm{id}_X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x) : \mathsf{Retr}(X)$ and $q_0 :\equiv \mathsf{uli}(i) : \mathsf{QIdem}(X)$, we have $\Omega(\mathsf{Retr}(X), i) \simeq \mathbf{1}$ while $\Omega(\mathsf{QIdem}(X), q_0) \simeq \mathbb{Z}$, so $\mathsf{fib}_{\mathsf{uli}}(q_0)$ is not a mere proposition (containing two distinct elements $(i, \mathrm{refl}_{q_0}) \neq (i, \ell)$).*
2. *No splitting of $\mathsf{uli} \circ \mathsf{split}$ has an embedding as its section; hence by `Theorem 3.10`, it is **false** that $\mathsf{uli}(\mathsf{split}(q)) = q$ admits a weakly constant endofunction (is collapsible) for every $q : \mathsf{QIdem}(X)$ (i.e., $\neg \prod_{q : \mathsf{QIdem}(X)} \mathsf{Collapsible}(\mathsf{uli}(\mathsf{split}(q)) = q)$).*
3. *In particular, the positive statement of `Open Problem 10.2` is unprovable in MLTT with function extensionality, and also unprovable in MLTT with function extensionality, univalence, and propositional truncation (assuming consistency of `[KLV12]` / higher inductive types), since the counterexample $X = K(\mathbb{Z}, 3)$ holds in the classical simplicial-set / $\infty$-groupoid model `[KLV12]`.*

## 3. Proof

Fix any type $X$, let $p_0 :\equiv (\mathrm{id}_X, \lambda x.\,\mathrm{refl}_x) : \mathsf{PIdem}(X)$, let $i :\equiv (X, \mathrm{id}_X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x) : \mathsf{Retr}(X)$, and let $q_0 :\equiv \mathsf{uli}(i) : \mathsf{QIdem}(X)$. Notice $\pi(i) \equiv p_0$.

### Lemma 1 (Loop space of $\mathsf{PIdem}(X)$ at $p_0$)

*Assuming function extensionality, for **every** type $X$, the loop space $(p_0 =_{\mathsf{PIdem}(X)} p_0)$ is contractible (with center $\mathrm{refl}_{p_0}$).*

**Proof.** First observe that for any $f_1, f_2 : X \to X$, any $\alpha : f_1 = f_2$, and any $t : X$,
$$\mathsf{happly}(\mathsf{ap}_{f \mapsto f \circ f}(\alpha), t) = \mathsf{happly}(\alpha, f_1(t)) \, \mathsf{ap}_{f_2}(\mathsf{happly}(\alpha, t)).$$
Indeed, by path induction on $\alpha$, for $\alpha \equiv \mathrm{refl}_{f_1}$ both sides reduce to $\mathrm{refl}_{f_1(f_1(t))}$.

Now characterize $(p_0 =_{\mathsf{PIdem}(X)} p_0)$ via `[Uni13, Theorems 2.7.2 and 2.11.3]` and function extensionality (`happly` is an equivalence):
$$\begin{aligned}
(p_0 =_{\mathsf{PIdem}(X)} p_0)
&\simeq \sum_{\alpha : \mathrm{id}_X = \mathrm{id}_X} \bigl(\mathsf{transport}^{f \mapsto (f \circ f \sim f)}(\alpha, \lambda t.\,\mathrm{refl}_t) = \lambda t.\,\mathrm{refl}_t\bigr) \\
&\simeq \sum_{\alpha : \mathrm{id}_X = \mathrm{id}_X} \bigl(\mathsf{ap}_{f \mapsto f \circ f}(\alpha)^{-1}\,\mathsf{ap}_{f \mapsto f}(\alpha) = \mathrm{refl}_{\mathrm{id}_X}\bigr) \\
&\simeq \sum_{\alpha : \mathrm{id}_X = \mathrm{id}_X} \bigl(\mathsf{ap}_{f \mapsto f}(\alpha) = \mathsf{ap}_{f \mapsto f \circ f}(\alpha)\bigr).
\end{aligned}$$
Writing $h :\equiv \mathsf{happly}(\alpha) : \prod_{t : X} (t =_X t)$, the identity above at $f_1 \equiv f_2 \equiv \mathrm{id}_X$ together with $\mathsf{ap}_{\mathrm{id}_X}(h(t)) = h(t)$ (`[Uni13, Lemma 2.2.2]`) gives $\mathsf{happly}(\mathsf{ap}_{f \mapsto f \circ f}(\alpha), t) = h(t)\,h(t)$, while $\mathsf{happly}(\mathsf{ap}_{f \mapsto f}(\alpha), t) = h(t)$. By function extensionality,
$$(p_0 =_{\mathsf{PIdem}(X)} p_0) \simeq \sum_{h : \prod_{t : X} (t =_X t)} \prod_{t : X} \bigl(h(t) = h(t)\,h(t)\bigr).$$
For any path $p : t =_X t$, left-concatenation by $p^{-1}$ yields an equivalence $(p = p\,p) \simeq (p^{-1}p = p^{-1}(pp)) \simeq (\mathrm{refl}_t = p)$. Applying `[Uni13, Theorem 2.15.7]` (distributivity of $\sum$ over $\prod$), we obtain
$$(p_0 =_{\mathsf{PIdem}(X)} p_0) \simeq \prod_{t : X} \sum_{p : t =_X t} (\mathrm{refl}_t = p) \simeq \prod_{t : X} \mathbf{1} \simeq \mathbf{1},$$
since each singleton $\sum_{p : t =_X t} (\mathrm{refl}_t = p)$ is contractible (`[Uni13, Lemma 3.11.8]`) and a product of contractible types is contractible under function extensionality (`[Uni13, Lemma 3.11.6]`). $\square$

### Lemma 2 (Loop space of $\mathsf{Retr}(X)$ at $i$)

*Assuming function extensionality and univalence, for **every** type $X$, the loop space $(i =_{\mathsf{Retr}(X)} i)$ is contractible (with center $\mathrm{refl}_i$).*

**Proof.** As noted in Shulman (§6, p. 16, before `Corollary 6.5`), the homotopy fiber $\mathsf{fib}_\pi(p_0) \equiv \sum_{(A, r, s, H) : \mathsf{Retr}(X)} (\pi(A, r, s, H) =_{\mathsf{PIdem}(X)} p_0)$ is equivalent to $\mathsf{Split}(X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x)$: writing $\alpha : s \circ r = \mathrm{id}_X$ with $K :\equiv \mathsf{happly}(\alpha) : \prod_{x : X} (s(r(x)) = x)$, the transport formula from Lemma 1 yields
$$\mathsf{happly}\bigl(\mathsf{transport}^{f \mapsto (f \circ f \sim f)}(\alpha, \lambda x.\,\mathsf{ap}_s(H(r(x)))),\, x\bigr) = \mathsf{ap}_{\mathrm{id}_X}(K(x))^{-1}\,K(s(r(x)))^{-1}\,\mathsf{ap}_s(H(r(x)))\,K(x),$$
matching Shulman's exact definition of $\mathsf{Split}(X, f, I)$ at $f \equiv \mathrm{id}_X$, $I \equiv \lambda x.\,\mathrm{refl}_x$.

By Shulman's `Lemma 7.2` (using univalence), $\mathsf{Split}(X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x)$ is contractible, so $\mathsf{fib}_\pi(p_0)$ is contractible. Now compute the loop space of $\mathsf{fib}_\pi(p_0)$ at $(i, \mathrm{refl}_{p_0})$ using `[Uni13, Theorems 2.7.2 and 2.11.3]`:
$$\bigl((i, \mathrm{refl}_{p_0}) =_{\mathsf{fib}_\pi(p_0)} (i, \mathrm{refl}_{p_0})\bigr) \simeq \sum_{m : i =_{\mathsf{Retr}(X)} i} \bigl(\mathsf{ap}_\pi(m)^{-1} = \mathrm{refl}_{p_0}\bigr).$$
Because $(p_0 =_{\mathsf{PIdem}(X)} p_0)$ is contractible by Lemma 1, every identity type $(\mathsf{ap}_\pi(m)^{-1} = \mathrm{refl}_{p_0})$ is contractible (`[Uni13, Lemma 3.11.10]`). Thus the right-hand side is equivalent to $(i =_{\mathsf{Retr}(X)} i)$. Meanwhile, the left-hand side is a path type of the contractible type $\mathsf{fib}_\pi(p_0)$, hence contractible. Therefore $(i =_{\mathsf{Retr}(X)} i)$ is contractible. $\square$

### Lemma 3 (Loop space of $\mathsf{QIdem}(X)$ at $q_0$)

*Assuming function extensionality, for **every** type $X$,*
$$(q_0 =_{\mathsf{QIdem}(X)} q_0) \simeq \prod_{t : X} \Omega^3(X, t),$$
*where $\Omega^3(X, t) :\equiv (\mathrm{refl}_{\mathrm{refl}_t} =_{\mathrm{refl}_t = \mathrm{refl}_t} \mathrm{refl}_{\mathrm{refl}_t})$.*

**Proof.** Write $\mathsf{QIdem}(X) \equiv \sum_{p : \mathsf{PIdem}(X)} Q(p)$, where $Q(f, I) :\equiv \prod_{t : X} (\mathsf{ap}_f(I(t)) = I(f(t)))$. Since $\mathrm{pr}_1(\mathsf{uli}(i)) \equiv \pi(i) \equiv p_0$, we have $q_0 \equiv (p_0, J_0)$ for some $J_0 : Q(p_0) \equiv \prod_{t : X} (\mathrm{refl}_t = \mathrm{refl}_t)$ (since $\mathsf{ap}_{\mathrm{id}_X}(\mathrm{refl}_t) \equiv \mathrm{refl}_t$ judgmentally). By `[Uni13, Theorem 2.7.2]`,
$$(q_0 =_{\mathsf{QIdem}(X)} q_0) \simeq \sum_{\alpha : p_0 =_{\mathsf{PIdem}(X)} p_0} \bigl(\mathsf{transport}^Q(\alpha, J_0) =_{Q(p_0)} J_0\bigr).$$
By Lemma 1, $(p_0 =_{\mathsf{PIdem}(X)} p_0)$ is contractible with center $\mathrm{refl}_{p_0}$, so contracting this $\sum$-type yields
$$(q_0 =_{\mathsf{QIdem}(X)} q_0) \simeq \bigl(\mathsf{transport}^Q(\mathrm{refl}_{p_0}, J_0) =_{Q(p_0)} J_0\bigr) \equiv (J_0 =_{Q(p_0)} J_0).$$
By function extensionality, $(J_0 =_{Q(p_0)} J_0) \simeq \prod_{t : X} (J_0(t) =_{\mathrm{refl}_t = \mathrm{refl}_t} J_0(t))$. Finally, for each $t : X$, $J_0(t)$ is a path from $\mathrm{refl}_t$ to $\mathrm{refl}_t$, so left-concatenation by $J_0(t)^{-1}$ yields an equivalence $(J_0(t) = J_0(t)) \simeq (J_0(t)^{-1}J_0(t) = J_0(t)^{-1}J_0(t)) \simeq (\mathrm{refl}_{\mathrm{refl}_t} = \mathrm{refl}_{\mathrm{refl}_t}) \equiv \Omega^3(X, t)$. $\square$

*(Note: Lemma 3 does not depend on the specific choice of cancellation path defining $J_0$ in `Lemma 3.6`.)*

### Lemma 4 (Evaluation equivalence for families of sets over a $1$-connected type)

*Let $X$ be a $1$-connected type with basepoint $x_0 : X$ (i.e., $\lVert X \rVert_0$ is contractible, and for all $x, y : X$ the $0$-truncation $\lVert x =_X y \rVert_0$ is contractible), and let $P : X \to \mathsf{Set}$ be a family of sets ($0$-types). Then evaluation $\mathsf{ev} : (\prod_{t : X} P(t)) \to P(x_0)$, $\mathsf{ev}(f) :\equiv f(x_0)$, is an equivalence.*

**Proof.** This is a special case of `[Uni13, Lemma 7.5.7]` applied to the $0$-connected map $(\lambda \_.\,x_0) : \mathbf{1} \to X$ (whose fiber over $t : X$ is $x_0 =_X t$, which is $0$-connected). Explicitly, given $e : P(x_0)$ and $t : X$, consider $g(p) :\equiv \mathsf{transport}^P(p, e) : (x_0 =_X t) \to P(t)$. Since $\lVert x_0 =_X t \rVert_0$ is contractible, for any $p, q : x_0 =_X t$ we have $\lVert p = q \rVert_{-1}$; as $P(t)$ is a set, $g(p) = g(q)$ is a mere proposition, so propositional-truncation elimination yields $g(p) = g(q)$. Thus $g$ is weakly constant into a set, so by `[KECA14]` (used identically in Shulman's `Lemma 8.2`), $g$ factors through $\lVert x_0 =_X t \rVert_{-1}$. Evaluating at the unique inhabitant of $\lVert x_0 =_X t \rVert_{-1}$ defines $\mathsf{ext}(e, t) : P(t)$ satisfying $\mathsf{ext}(e, t) = \mathsf{transport}^P(p, e)$ for every $p : x_0 =_X t$. Then $\mathsf{ev}(\mathsf{ext}(e)) = \mathsf{transport}^P(\mathrm{refl}_{x_0}, e) = e$, and for any $f : \prod_{t : X} P(t)$ and $t : X$, the goal $\mathsf{ext}(f(x_0), t) = f(t)$ is a mere proposition (as $P(t)$ is a set), so by $\lVert x_0 =_X t \rVert_{-1}$ we may assume $p : x_0 =_X t$ and conclude $\mathsf{ext}(f(x_0), t) = \mathsf{transport}^P(p, f(x_0)) = f(t)$ by $\mathsf{apd}_f(p)$. $\square$

### Completion of the Proof

Let $X :\equiv K(\mathbb{Z}, 3)$ be the third Eilenberg–MacLane space of $\mathbb{Z}$ constructed in Licata–Finster `[LF14]` (or $K(G, 3)$ for any nontrivial abelian group $G$; equivalently $\lVert S^3 \rVert_3$). Then $X$ is a $3$-type (so $\Omega^3(X, t)$ is a set for every $t : X$), $X$ is $2$-connected (hence $1$-connected), and $\Omega^3(X, x_0) \simeq \mathbb{Z}$ for its basepoint $x_0 : X$.

1. **$\mathsf{uli} : \mathsf{Retr}(X) \to \mathsf{QIdem}(X)$ is not an embedding.**
   Combining Lemmas 3 and 4, we obtain an equivalence
   $$(q_0 =_{\mathsf{QIdem}(X)} q_0) \simeq \prod_{t : X} \Omega^3(X, t) \simeq \Omega^3(X, x_0) \simeq \mathbb{Z}.$$
   Since $0 \neq 1$ in $\mathbb{Z}$ (by coproduct disjointness for $\mathbb{Z} = \mathbb{N} + \mathbf{1} + \mathbb{N}$, `[Uni13, §2.12]`), there is a loop $\ell : q_0 =_{\mathsf{QIdem}(X)} q_0$ with $\ell \neq \mathrm{refl}_{q_0}$. Meanwhile, by Lemma 2, $(i =_{\mathsf{Retr}(X)} i)$ is contractible. Thus $\mathsf{ap}_{\mathsf{uli}} : (i =_{\mathsf{Retr}(X)} i) \to (q_0 =_{\mathsf{QIdem}(X)} q_0)$ cannot be an equivalence (if it had a section $g$, then $\mathrm{refl}_{q_0} = \mathsf{ap}_{\mathsf{uli}}(g(\mathrm{refl}_{q_0})) = \mathsf{ap}_{\mathsf{uli}}(g(\ell)) = \ell$, contradicting $\ell \neq \mathrm{refl}_{q_0}$). Equivalently, in $\mathsf{fib}_{\mathsf{uli}}(q_0)$, the elements $(i, \mathrm{refl}_{q_0})$ and $(i, \ell)$ are unequal (any equality would give $m : i =_{\mathsf{Retr}(X)} i$ with $\mathsf{ap}_{\mathsf{uli}}(m)^{-1} = \ell$, forcing $\ell = \mathrm{refl}_{q_0}$ by Lemma 2). Therefore $\mathsf{uli}$ is not an embedding.

2. **No splitting of $\mathsf{uli} \circ \mathsf{split}$ — in particular $s : \mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ — has an embedding as its section.**
   Let $(A, r', s', H', K')$ be any splitting of $f :\equiv \mathsf{uli} \circ \mathsf{split} : \mathsf{QIdem}(X) \to \mathsf{QIdem}(X)$, so $r' : \mathsf{QIdem}(X) \to A$, $s' : A \to \mathsf{QIdem}(X)$, $H' : r' \circ s' \sim \mathrm{id}_A$, and $K' : s' \circ r' \sim \mathsf{uli} \circ \mathsf{split}$. By `Theorem 6.2`, $(\mathsf{Retr}(X), \mathsf{split}, \mathsf{uli}, \eta, \lambda q.\,\mathrm{refl}_{\mathsf{uli}(\mathsf{split}(q))})$ is also a splitting of $f$ (where $\eta : \mathsf{split} \circ \mathsf{uli} \sim \mathrm{id}_{\mathsf{Retr}(X)}$). By `Lemma 3.4`, $e :\equiv r' \circ \mathsf{uli} : \mathsf{Retr}(X) \to A$ is an equivalence (with inverse $\mathsf{split} \circ s'$), and for every $x : \mathsf{Retr}(X)$ we have
   $$s'(e(x)) \equiv s'(r'(\mathsf{uli}(x))) \xrightarrow{\;K'(\mathsf{uli}(x))\;} \mathsf{uli}(\mathsf{split}(\mathsf{uli}(x))) \xrightarrow{\;\mathsf{ap}_{\mathsf{uli}}(\eta(x))\;} \mathsf{uli}(x).$$
   Thus $s' \circ e \sim \mathsf{uli}$. If $s'$ were an embedding, then since the equivalence $e$ is also an embedding (`[Uni13, Theorems 2.11.1 and 4.6.3]`), the composite $s' \circ e$ is an embedding (as $\mathsf{ap}_{s' \circ e} \sim \mathsf{ap}_{s'} \circ \mathsf{ap}_e$ is a composite of equivalences), and hence its homotopic map $\mathsf{uli}$ would be an embedding, contradicting (1).

3. **Both parts of `Open Problem 10.2` are refuted.**
   Taking $(A, r', s', H', K')$ to be the splitting $\mathsf{Idem}(X)$ from `Definition 9.1` shows that the section $s : \mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ is **not** an embedding. Since $f :\equiv \mathsf{uli} \circ \mathsf{split}$ is pre-idempotent (by `Lemma 3.3` applied to `Theorem 6.2`), applying `Theorem 3.10` to $f$ shows that $\prod_{q : \mathsf{QIdem}(X)} \mathsf{Collapsible}(\mathsf{uli}(\mathsf{split}(q)) = q)$ is **false** (otherwise $f$ would admit a splitting whose section is an embedding, contradicting (2)). $\square$

## 4. Scope, Non-Claims, and Relation to Other Open Problems

- **Assumptions used:** The counterexample uses intensional MLTT with function extensionality, univalence, propositional truncation, and the Eilenberg–MacLane space $K(\mathbb{Z}, 3)$ of `[LF14]` (explicitly cited by Shulman in `Remark 7.3`; equivalently $\lVert S^3 \rVert_3$). It also holds semantically in the classical simplicial-set / $\infty$-groupoid model `[KLV12]`.
- **Non-claims:**
  1. We do **not** construct a HIT-free counterexample using only univalence and propositional truncation (e.g., $\mathsf{BAut}(\mathsf{BAut}(\mathsf{BAut}(\mathbf{2})))$, analogous to Shulman's §8 construction of $K(\mathbb{Z}/2, 2)$).
  2. We do **not** address `Open Problem 10.3` ($\mathsf{Idem}(X) \to \mathsf{PIdem}(X)$): indeed, Lemma 1 and Lemma 2 show that on the identity component of $X = K(\mathbb{Z}, 3)$, $\Omega(\mathsf{Retr}(X), i) \simeq \mathbf{1} \simeq \Omega(\mathsf{PIdem}(X), p_0)$, so this counterexample does not refute `Open Problem 10.3`.
  3. We do **not** address `Open Problems 10.1, 10.4, 10.5`, nor do we provide a Lean 4 / Coq / Agda formalization.
- **Note on $K(G, 2)$ vs $K(G, 3)$:** For $K(G, 2)$ (Shulman's `Theorem 7.4`), $\pi_0(\mathsf{QIdem}(X, \mathrm{id}_X, \mathrm{refl})) \cong G$ while $\pi_1(\mathsf{QIdem}(X), q_0) = 0$ (the connecting map $\delta_2 : \pi_2(X \to X, \mathrm{id}_X) \to \pi_1(\mathsf{QIdem}(X, \mathrm{id}_X, \mathrm{refl}))$ kills the $I$-component), so the identity component inclusion behaves like $\mathbf{1} \hookrightarrow G$ (still an embedding). Shifting up one homotopy level to $K(G, 3)$ moves the nontrivial $G$ into $\pi_1(\mathsf{QIdem}(X), q_0)$, making the identity component inclusion behave like $\mathbf{1} \hookrightarrow BG$, whose homotopy fiber over the basepoint is $G \not\simeq \text{Prop}$.

## 5. Finite Algebraic Sanity Verification (`verify.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/shulman-lmcs2016-idem-qidem-embed/verify.py` (exit `0`; `169` lines, `6,273` B, SHA-256 `f2fd16a78151f83f06719e9c2537b0e96a20463e1fa9cd02ce52ea194f8bca38`):

```text
AST_SELF_AUDIT=PASS imports=['__future__', 'ast', 'itertools', 'pathlib'] binops=['Add', 'Mod', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=1659
GROUP_CANCEL_AND_RETR_OK groups=['Q8', 'S3', 'Z2', 'Z3', 'Z4', 'Z5', 'Z6', 'Z7', 'Z8']
K_ZM_K_SHIFT_VERIFIED m=2..12 (k=1:1, k=2:1, k=3:m_nonprop)
NO_EQUIV_1_TO_2_VERIFIED ALL_CHECKS_PASSED
real 0.02
user 0.01
sys 0.00
```
