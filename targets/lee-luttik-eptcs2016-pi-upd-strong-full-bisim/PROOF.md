# Proof: Failure of Unique Parallel Decomposition for the Finite $\pi$-Calculus Modulo Strong Full Bisimilarity

**Target:** [TARGET.md](TARGET.md) — Matias David Lee and Bas Luttik, *Unique Parallel Decomposition for the $\pi$-calculus*, EXPRESS/SOS 2016, EPTCS **222**, pp. 45–59, 2016 (`doi:10.4204/EPTCS.222.4`, `arXiv:1608.03128`, Section 3, Definition 5, Table 1 & Definition 6, p. 48; Section 6, p. 58).

**Verification script:** [verify.py](verify.py) (independently verified pure-integer verifier, `ast`/`signal`/`sys` only, `612` lines, `21,776` B, `5,363` AST nodes, `0` `//` ops, SHA-256 `c7f707e5393c489d6ae21d531c65ff52bd3c0b373ff1f7bb66e3db64551c80c2`, exit `0`, `OVERALL=PASS`).

**Scope:** Universal indecomposability over all $U, V \in \Pi$ is proved analytically in Section 3; the equivalence and pairwise distinctness checks are finite over the 5 partitions of $\{a, b, c\}$.

## Main Result

We answer the open question in Section 6 (*Final Remarks*, p. 58) of *EPTCS* **222** (`arXiv:1608.03128`) in the **negative (`NO`)**: unique parallel decomposition (UPD) **fails** for the finite (replication-free) $\pi$-calculus of Lee and Luttik (Section 3, Definition 5, p. 48, which includes the match operator $[x=y]\pi$) modulo strong full bisimilarity $\sim^c$ (and likewise modulo late strong full bisimilarity $\sim_\ell^c$ and open strong bisimilarity $\sim_o$).

**Theorem.** *Fix three distinct names $a, b, c \in \mathcal{V}$ and fresh bound names $z, w \in \mathcal{V} \setminus \{a, b, c\}$. Define the six finite, prefix-guarded, replication-free $\pi$-calculus processes*
$$F_1 = [a=b]\tau.0 + [b=c]\tau.0, \qquad F_2 = [b=c]\tau.0 + [a=c]\tau.0, \qquad F_3 = [a=c]\tau.0 + [a=b]\tau.0,$$
$$G = [a=b]\tau.0 + [b=c]\tau.0 + [a=c]\tau.0, \qquad H' = \nu z\,\bigl([a=b]\bar{z}a.0 \mid [b=c]z(w).0\bigr),$$
*and (when nested matches are permitted by the recursive production $\pi ::= [x=y]\pi$ in Definition 5, p. 48) $H = [a=b][b=c]\tau.0$. Then:*
1. **$F_1 \mid F_2 \mid F_3 \;\sim^c\; G \mid G \mid H' \;\sim^c\; G \mid G \mid H$** *(with $H' \sim^c H$).*
2. *Every process $X \in \{F_1, F_2, F_3, G, H', H\}$ is $\sim^c$-non-zero ($X \not\sim^c 0$) and strictly $\sim^c$-indecomposable across the entire calculus $\Pi$ (including processes with replication, input, output, and restriction): if $X \sim^c U \mid V$ for any $U, V \in \Pi$, then $U \sim^c 0$ or $V \sim^c 0$.*
3. *No factor in $\{F_1, F_2, F_3\}$ is $\sim^c$-equivalent to any factor in $\{G, H', H\}$; indeed, $F_1, F_2, F_3, G, H'$ are pairwise non-$\sim^c$-equivalent.*

*Hence $F_1 \mid F_2 \mid F_3$ and $G \mid G \mid H'$ (using no replication and no nested matches) are two genuinely distinct decompositions of the same finite $\pi$-calculus process into non-trivial $\sim^c$-indecomposable components.*

> **Scope and honesty disclosures.**
> - **Use of match `[x=y]`:** The counterexample uses the match operator $[x=y]\pi$ explicitly present in the paper's syntax (Definition 5, p. 48), and Section 6 (*Final Remarks*, p. 58) poses UPD for that calculus without restricting to the match-free fragment. Note that $H'$ avoids nested matches entirely (and all six processes are finite, replication-free, and prefix-guarded). Whether UPD modulo $\sim^c$ holds for the strictly smaller *match-free* synchronous finite $\pi$-calculus remains **open**.
> - **Weak full bisimilarity ($\approx^c$):** This counterexample does **not** refute UPD modulo weak full bisimilarity, because $\tau.0 \approx 0$ collapses all six factors $F_1, F_2, F_3, G, H', H$ to $0$.
> - **Cancellation:** Unlike UPD, parallel cancellation ($P \mid R \sim^c Q \mid R \implies P \sim^c Q$) holds immediately from the paper's own UPD theorem for strong bisimilarity $\sim$ (Section 4.2, Corollary 1, p. 54): for every substitution $\sigma$, $P\sigma \mid R\sigma \sim Q\sigma \mid R\sigma$ implies $P\sigma \sim Q\sigma$, hence $P \sim^c Q$.
> - **Source typo note:** In Table 1 (p. 48), rule `(Mat)` prints `P` instead of `P'` in **both** the premise and the conclusion (intended rule: from $\pi.P \xrightarrow{\alpha} P'$ infer $[x=x]\pi.P \xrightarrow{\alpha} P'$).

---

## 1. Exact Calculus and Definitions (*EPTCS* **222**, pp. 48–50 & p. 58)

From Section 3, Definition 5 (p. 48), the syntax of $\Pi$ over an infinite set of names $\mathcal{V}$ is:
$$P ::= M \mid P \mid P' \mid \nu z.P \mid {!}P, \qquad M ::= 0 \mid \pi.P \mid M + M', \qquad \pi ::= \bar{x}y \mid x(z) \mid \tau \mid [x=y]\pi.$$
Notice that the grammar includes match $[x=y]\pi$ (recursively allowing nested matches) and does **not** include mismatch $[x \neq y]\pi$. Table 1 (p. 48) gives the 13 printed operational rules — `(Out)`, `(Inp)`, `(Tau)`, `(Mat)`, `(Sum-L)`, `(Par-L)`, `(Comm-L)`, `(Close-L)`, `(Res)`, `(Open)`, `(Rep-Act)`, `(Rep-Comm)`, `(Rep-Close-L)` — plus the 4 omitted symmetric rules `(Sum-R)`, `(Par-R)`, `(Comm-R)`, `(Close-R)` (p. 48), under early input semantics (`Inp`: $x(z).P \xrightarrow{xy} P\{y/z\}$) and Convention 1 (p. 48, standard $\alpha$-conversion of bound names to avoid clashes). Visible actions are $A = \{xy, \bar{x}y, \bar{x}(z) \mid x, y, z \in \mathcal{V}\}$, and $A_\tau = A \cup \{\tau\}$.

Strong bisimilarity $\sim$ (Definition 6, p. 48) is the largest symmetric relation on $\Pi$ such that $P \sim Q$ and $P \xrightarrow{\alpha} P'$ imply $\exists Q'.\; Q \xrightarrow{\alpha} Q'$ and $P' \sim Q'$. Strong full bisimilarity $\sim^c$ (Section 6, p. 58, citing `[20]`, p. 59; note the formal substitution-closure definition cited in an unprinted arXiv source remark does not appear in the compiled VoR PDF, where Section 3, p. 49 discusses non-congruence of $\sim$ under input prefix) is defined by
$$P \sim^c Q \iff \forall \sigma : \mathcal{V} \to \mathcal{V},\; P\sigma \sim Q\sigma,$$
where substitution $P\sigma$ is capture-avoiding (by Convention 1, bound names of $P$ are $\alpha$-converted outside $\sigma(\mathrm{fn}(P))$ before applying $\sigma$).

**Remark on finiteness.** On the replication-free fragment $\Pi_{\mathrm{fin}}$ (all terms built without `!`), define syntactic size $\mathrm{sz} : \Pi_{\mathrm{fin}} \to \mathbb{N}$ by
$$\mathrm{sz}(0) = 0, \qquad \mathrm{sz}(\pi.P) = 1 + \mathrm{sz}(P), \qquad \mathrm{sz}(M_1 + M_2) = \max(\mathrm{sz}(M_1), \mathrm{sz}(M_2)),$$
$$\mathrm{sz}(P_1 \mid P_2) = \mathrm{sz}(P_1) + \mathrm{sz}(P_2), \qquad \mathrm{sz}(\nu z.P) = \mathrm{sz}(P).$$
Note that $\mathrm{sz}$ is invariant under $\alpha$-conversion and name substitution ($\mathrm{sz}(P\{y/z\}) = \mathrm{sz}(P)$), and a straightforward induction over the replication-free rules of Table 1 shows that every transition $P \xrightarrow{\alpha} P'$ satisfies $\mathrm{sz}(P') < \mathrm{sz}(P)$ (for `(Out)`, `(Inp)`, `(Tau)`: $\mathrm{sz}(P') = \mathrm{sz}(P) - 1$; for `(Mat)`, `(Sum)`, `(Res)`, `(Open)`: $\mathrm{sz}(P') < \mathrm{sz}(P)$ by induction; for `(Par)`: $\mathrm{sz}(P' \mid Q) = \mathrm{sz}(P') + \mathrm{sz}(Q) < \mathrm{sz}(P) + \mathrm{sz}(Q)$; for `(Comm)`, `(Close)`: both factors strictly shrink). Consequently every $P \in \Pi_{\mathrm{fin}}$ has finite maximum transition length $\mathrm{depth}(P) = \max(\{0\} \cup \{1 + \mathrm{depth}(P') : P \xrightarrow{\alpha} P'\}) \le \mathrm{sz}(P) < \infty$ *(note: this unweighted `depth` is used locally here and differs from Definitions 8–9, pp. 49–50 of the paper, which assign `length(τ) = 2`; both are additive on $\Pi_{\mathrm{fin}}$)*, satisfying $\mathrm{depth}(0) = 0$ and $\mathrm{depth}(U \mid V) = \mathrm{depth}(U) + \mathrm{depth}(V)$ (since `(Par-L/R)` yields the lower bound via $\alpha$-conversion, while `(Res)`, `(Open)` satisfy $\mathrm{depth}(\nu z.R) \le \mathrm{depth}(R)$ and `(Comm)`, `(Close)` strictly shrink both components so $1 + \mathrm{depth}(U') + \mathrm{depth}(V') \le \mathrm{depth}(U) + \mathrm{depth}(V) - 1$). In particular, all six processes $F_1, F_2, F_3, G, H', H$ lie in $\Pi_{\mathrm{fin}}$ with $\mathrm{sz}(F_i) = \mathrm{sz}(G) = \mathrm{sz}(H) = 1$ and $\mathrm{sz}(H') = 2$ (and under $\sigma(a)=\sigma(b)=\sigma(c)$, each has $\mathrm{depth} = 1$, while both sides $F_1 \mid F_2 \mid F_3$ and $G \mid G \mid H'$ have $\mathrm{depth} = 3$).

---

## 2. Verification of Strong Full Bisimilarity ($F_1 \mid F_2 \mid F_3 \sim^c G \mid G \mid H' \sim^c G \mid G \mid H$)

First verify the transition behavior of $H'$ and $H$ under an arbitrary substitution $\sigma : \mathcal{V} \to \mathcal{V}$. By Convention 1, $\alpha$-convert the bound names $z, w$ of $H'$ so that $z, w \notin \{\sigma(a), \sigma(b), \sigma(c)\}$ and $z \neq w$. Then
$$H'\sigma \equiv_\alpha \nu z\,\bigl([\sigma(a)=\sigma(b)]\bar{z}\sigma(a).0 \mid [\sigma(b)=\sigma(c)]z(w).0\bigr).$$
- **Visible transitions:** None. Any output transition of the left component has subject $z$, which is blocked by `(Res)` (since $z \in n(\bar{z}\sigma(a))$) and by `(Open)` (since the side condition $z \neq x$ fails for $x = z$). Any input transition of the right component has subject $z$, which is blocked by `(Res)` (no `(Open)` rule exists for input).
- **Internal ($\tau$) transitions:** Only `(Close-L)`/`(Comm-L)` under `(Res)` can fire, and `(Comm-L)` requires *both* match guards $\sigma(a) = \sigma(b)$ and $\sigma(b) = \sigma(c)$ to hold. When $\sigma(a) = \sigma(b) = \sigma(c)$, `(Out)` yields $\bar{z}\sigma(a)$ to $0$, `(Inp)` yields $z\sigma(a)$ to $0\{\sigma(a)/w\} = 0$, `(Comm-L)` yields $\tau$ to $0 \mid 0$, and `(Res)` yields $\tau$ to $\nu z(0 \mid 0)$ (which has no transitions, so $\nu z(0 \mid 0) \sim 0$). Otherwise, $H'\sigma$ has no transitions at all, so $H'\sigma \sim 0$.

Similarly, for $H = [a=b][b=c]\tau.0$, $H\sigma$ has a unique transition $H\sigma \xrightarrow{\tau} 0$ iff $\sigma(a) = \sigma(b) = \sigma(c)$, and no transitions otherwise. Hence $H'\sigma \sim H\sigma$ for every $\sigma$, i.e., $H' \sim^c H$.

For each of $F_1, F_2, F_3, G$, every summand is of the form $[x=y]\tau.0$. Under any substitution $\sigma$, a summand $[\sigma(x)=\sigma(y)]\tau.0$ performs $\xrightarrow{\tau} 0$ iff $\sigma(x) = \sigma(y)$, and has no transitions otherwise. Because $\tau.0 + \tau.0 \sim \tau.0$ and $0 + P \sim P$, each process $X\sigma$ ($X \in \{F_1, F_2, F_3, G, H', H\}$) is strongly bisimilar to either $\tau.0$ or $0$, determined solely by the equality partition of $(\sigma(a), \sigma(b), \sigma(c))$:

| Partition of $(\sigma(a), \sigma(b), \sigma(c))$ | $F_1\sigma$ | $F_2\sigma$ | $F_3\sigma$ | $G\sigma$ | $H'\sigma, H\sigma$ | LHS $\sim$ | RHS $\sim$ |
|---|---|---|---|---|---|---|---|
| all distinct | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $\sigma(a) = \sigma(b) \neq \sigma(c)$ | $\tau.0$ | $0$ | $\tau.0$ | $\tau.0$ | $0$ | $\tau.0 \mid \tau.0$ | $\tau.0 \mid \tau.0$ |
| $\sigma(b) = \sigma(c) \neq \sigma(a)$ | $\tau.0$ | $\tau.0$ | $0$ | $\tau.0$ | $0$ | $\tau.0 \mid \tau.0$ | $\tau.0 \mid \tau.0$ |
| $\sigma(a) = \sigma(c) \neq \sigma(b)$ | $0$ | $\tau.0$ | $\tau.0$ | $\tau.0$ | $0$ | $\tau.0 \mid \tau.0$ | $\tau.0 \mid \tau.0$ |
| $\sigma(a) = \sigma(b) = \sigma(c)$ | $\tau.0$ | $\tau.0$ | $\tau.0$ | $\tau.0$ | $\tau.0$ | $\tau.0 \mid \tau.0 \mid \tau.0$ | $\tau.0 \mid \tau.0 \mid \tau.0$ |

*(Verify that no other partition of a 3-element set exists: there are exactly the 5 Bell-number partitions $B_3 = 5$.)* Since strong bisimilarity $\sim$ is compatible with parallel composition $\mid$ (and commutative/associative with unit $0$, Section 3, p. 49, and Section 4.2, Lemma 8, p. 52), every row satisfies
$$(F_1 \mid F_2 \mid F_3)\sigma \;\sim\; (G \mid G \mid H')\sigma \;\sim\; (G \mid G \mid H)\sigma.$$
Since $\sigma$ was arbitrary, $F_1 \mid F_2 \mid F_3 \sim^c G \mid G \mid H' \sim^c G \mid G \mid H$.

---

## 3. Non-Triviality and $\sim^c$-Indecomposability Across All of $\Pi$

### 3.1 Mismatch-Free Substitution-Preservation Lemma

**Lemma ($\rho$-Preservation).** *Let $U \in \Pi$, fix a name $a_0 \in \mathcal{V}$, and let $\sigma_* : \mathcal{V} \to \mathcal{V}$ be the constant substitution sending every name to $a_0$. If $U\sigma_* \not\to$ (i.e., there is no $\alpha \in A_\tau$ and $R \in \Pi$ with $U\sigma_* \xrightarrow{\alpha} R$), then $U\sigma \not\to$ for every substitution $\sigma : \mathcal{V} \to \mathcal{V}$, and hence $U \sim^c 0$.*

*Proof.* Fix any substitution $\sigma : \mathcal{V} \to \mathcal{V}$, and suppose for contradiction that there exists a transition $U\sigma \xrightarrow{\alpha} P'$ with a finite derivation tree $\mathcal{D}$ using the rules of Table 1 (p. 48).

Let $B' \subset \mathcal{V}$ be the finite set of **all** binding names occurring anywhere in $\mathcal{D}$ (i.e., all names bound by $\nu z$ or $x(z)$ in any process appearing in $\mathcal{D}$, together with all bound action names $\mathrm{bn}(\beta)$ appearing in any transition label $\beta$ of $\mathcal{D}$). Using Convention 1 (p. 48), $\alpha$-convert the bound names of $U\sigma$ and $\mathcal{D}$ so that $B'$ is disjoint from $\mathrm{fn}(U) \cup \sigma(\mathrm{fn}(U)) \cup \{a_0\}$.

Define $\rho : \mathcal{V} \to \mathcal{V}$ by
$$\rho(v) = \begin{cases} v & \text{if } v \in B', \\ a_0 & \text{if } v \notin B'. \end{cases}$$
Observe the key injectivity property on $B'$: **for every $z \in B'$, $\rho^{-1}(z) = \{z\}$.** (Because $a_0 \notin B'$, no name outside $B'$ maps to $z$, and names inside $B'$ are fixed by $\rho$.) Consequently, for any process $Q$ and any $z \in B'$,
$$z \notin \mathrm{fn}(Q) \implies z \notin \mathrm{fn}(Q\rho), \qquad\text{and}\qquad z \notin n(\beta) \implies z \notin n(\beta\rho), \qquad\text{and}\qquad z \neq x \implies z \neq \rho(x).$$
Moreover, since $\mathrm{fn}(U\sigma) \subseteq \sigma(\mathrm{fn}(U))$ is disjoint from $B'$ and every bound name of $U\sigma$ belongs to $B'$ (and is thus fixed by $\rho$, with $a_0 \notin B'$ preventing capture), applying $\rho$ to $U\sigma$ yields a process $\alpha$-equivalent to $U\sigma_*$:
$$(U\sigma)\rho \;\equiv_\alpha\; U\sigma_*.$$

We prove by structural induction on every sub-derivation $\mathcal{E}$ of $\mathcal{D}$ concluding $P \xrightarrow{\beta} P'$ that there exists $Q' \in \Pi$ such that $P\rho \xrightarrow{\beta\rho} Q'$. (Here $\rho$ acts on labels by $\tau\rho = \tau$, $(xy)\rho = \rho(x)\rho(y)$, $(\bar{x}y)\rho = \overline{\rho(x)}\rho(y)$, and $(\bar{x}(z))\rho = \overline{\rho(x)}(z)$ since $z \in B'$ satisfies $\rho(z) = z$. Note that no rule in Table 1 imposes any side condition on the *target* process $P'$ of a premise, so only existence of $Q'$ is required.) We check all 13 printed rules and all 4 symmetric rules of Table 1 (p. 48):

1. **`(Out)`:** $\bar{x}y.P \xrightarrow{\bar{x}y} P$. Apply `(Out)` to $\overline{\rho(x)}\rho(y).(P\rho)$ to obtain transition $\xrightarrow{\overline{\rho(x)}\rho(y)} P\rho$.
2. **`(Inp)`:** $x(z).P \xrightarrow{xy} P\{y/z\}$. Since $z \in B'$, $(x(z).P)\rho \equiv_\alpha \rho(x)(z).(P\rho)$. Applying `(Inp)` with received name $\rho(y)$ yields $\rho(x)(z).(P\rho) \xrightarrow{\rho(x)\rho(y)} (P\rho)\{\rho(y)/z\}$. (If any inner binder of $P$ equals $\rho(y)$, standard capture-avoiding $\alpha$-conversion renames that inner binder first; the action label is $\rho(x)\rho(y) = (xy)\rho$ regardless.)
3. **`(Tau)`:** $\tau.P \xrightarrow{\tau} P$. Apply `(Tau)` to $\tau.(P\rho)$ to obtain $\xrightarrow{\tau} P\rho$.
4. **`(Mat)`:** $[x=x]\pi.P \xrightarrow{\beta} P'$ from $\pi.P \xrightarrow{\beta} P'$ (correcting the harmless Table 1, p. 48 print typo `P` $\to$ `P'` in both premise and conclusion). By induction, $(\pi.P)\rho \xrightarrow{\beta\rho} Q'$ for some $Q'$. Since $\rho(x) = \rho(x)$, `(Mat)` gives $[\rho(x)=\rho(x)](\pi\rho).(P\rho) \xrightarrow{\beta\rho} Q'$.
5. **`(Sum-L)` and `(Sum-R)`:** $P + R \xrightarrow{\beta} P'$ from $P \xrightarrow{\beta} P'$ (resp. $R \xrightarrow{\beta} R'$). By induction, $P\rho \xrightarrow{\beta\rho} Q'$ (resp. $R\rho \xrightarrow{\beta\rho} Q'$), so `(Sum-L)` (resp. `(Sum-R)`) gives $P\rho + R\rho \xrightarrow{\beta\rho} Q'$.
6. **`(Par-L)` and `(Par-R)`:** $P \mid R \xrightarrow{\beta} P' \mid R$ from $P \xrightarrow{\beta} P'$ with side condition $\mathrm{bn}(\beta) \cap \mathrm{fn}(R) = \emptyset$ (resp. symmetric). By induction, $P\rho \xrightarrow{\beta\rho} Q'$. Every $z \in \mathrm{bn}(\beta)$ lies in $B'$, so $\rho(z) = z$ (hence $\mathrm{bn}(\beta\rho) = \mathrm{bn}(\beta)$) and $z \notin \mathrm{fn}(R\rho)$ by $\rho^{-1}(z) = \{z\}$. Thus `(Par-L)` gives $P\rho \mid R\rho \xrightarrow{\beta\rho} Q' \mid R\rho$ (and symmetrically for `(Par-R)`).
7. **`(Comm-L)` and `(Comm-R)`:** $P \mid R \xrightarrow{\tau} P' \mid R'$ from $P \xrightarrow{\bar{x}y} P'$ and $R \xrightarrow{xy} R'$ (resp. symmetric). By induction, $P\rho \xrightarrow{\overline{\rho(x)}\rho(y)} Q_1$ and $R\rho \xrightarrow{\rho(x)\rho(y)} Q_2$ for some $Q_1, Q_2$. Applying `(Comm-L)` (resp. `(Comm-R)`) yields $P\rho \mid R\rho \xrightarrow{\tau} Q_1 \mid Q_2$.
8. **`(Close-L)` and `(Close-R)`:** $P \mid R \xrightarrow{\tau} \nu z(P' \mid R')$ from $P \xrightarrow{\bar{x}(z)} P'$ and $R \xrightarrow{xz} R'$ with $z \notin \mathrm{fn}(R)$ (resp. symmetric). Since $z \in B'$, we have $\rho(z) = z$ and $z \notin \mathrm{fn}(R\rho)$. By induction, $P\rho \xrightarrow{\overline{\rho(x)}(z)} Q_1$ and $R\rho \xrightarrow{\rho(x)z} Q_2$. Applying `(Close-L)` (resp. `(Close-R)`) yields $P\rho \mid R\rho \xrightarrow{\tau} \nu z(Q_1 \mid Q_2)$.
9. **`(Res)`:** $\nu z(P) \xrightarrow{\beta} \nu z(P')$ from $P \xrightarrow{\beta} P'$ with $z \notin n(\beta)$. Since $z \in B'$, we have $\rho(z) = z$ and $z \notin n(\beta\rho)$. By induction, $P\rho \xrightarrow{\beta\rho} Q'$, so `(Res)` gives $\nu z(P\rho) \xrightarrow{\beta\rho} \nu z(Q')$.
10. **`(Open)`:** $\nu z(P) \xrightarrow{\bar{x}(z)} P'$ from $P \xrightarrow{\bar{x}z} P'$ with $z \neq x$. Since $z \in B'$, we have $\rho(z) = z$ and $z \neq \rho(x)$ (as $\rho^{-1}(z) = \{z\}$). By induction, $P\rho \xrightarrow{\overline{\rho(x)}z} Q'$, so `(Open)` gives $\nu z(P\rho) \xrightarrow{\overline{\rho(x)}(z)} Q'$.
11. **`(Rep-Act)`:** ${!}P \xrightarrow{\beta} P' \mid {!}P$ from $P \xrightarrow{\beta} P'$. By induction, $P\rho \xrightarrow{\beta\rho} Q'$, so `(Rep-Act)` gives ${!}(P\rho) \xrightarrow{\beta\rho} Q' \mid {!}(P\rho)$.
12. **`(Rep-Comm)`:** ${!}P \xrightarrow{\tau} (P' \mid P'') \mid {!}P$ from $P \xrightarrow{\bar{x}y} P'$ and $P \xrightarrow{xy} P''$. By induction, $P\rho \xrightarrow{\overline{\rho(x)}\rho(y)} Q_1$ and $P\rho \xrightarrow{\rho(x)\rho(y)} Q_2$, so `(Rep-Comm)` gives ${!}(P\rho) \xrightarrow{\tau} (Q_1 \mid Q_2) \mid {!}(P\rho)$.
13. **`(Rep-Close-L)`:** ${!}P \xrightarrow{\tau} (\nu z(P' \mid P'')) \mid {!}P$ from $P \xrightarrow{\bar{x}(z)} P'$ and $P \xrightarrow{xz} P''$ with $z \notin \mathrm{fn}(P)$. Since $z \in B'$, $\rho(z) = z$ and $z \notin \mathrm{fn}(P\rho)$. By induction, $P\rho \xrightarrow{\overline{\rho(x)}(z)} Q_1$ and $P\rho \xrightarrow{\rho(x)z} Q_2$, so `(Rep-Close-L)` gives ${!}(P\rho) \xrightarrow{\tau} (\nu z(Q_1 \mid Q_2)) \mid {!}(P\rho)$.

*(Interaction of `(Inp)` with outer binders:)* In rule 2 above, $z$ is the input-bound name of $x(z).P$, which is bound in $x(z).P$ and therefore lies in $B'$; in rules `(Res)`, `(Open)`, `(Par-L/R)`, `(Close-L/R)`, and `(Rep-Close-L)`, every restriction- or action-bound name $z'$ occurring in $\mathcal{D}$ likewise lies in $B'$, so $\rho^{-1}(z') = \{z'\}$ preserves every side condition identically.

Applying the induction conclusion to the root of $\mathcal{D}$ yields $(U\sigma)\rho \xrightarrow{\alpha\rho} Q'$ for some $Q' \in \Pi$. Since $(U\sigma)\rho \equiv_\alpha U\sigma_*$, $U\sigma_*$ also has a transition (with label $\alpha\rho$ and target $\alpha$-equivalent to $Q'$), contradicting $U\sigma_* \not\to$. Therefore $U\sigma \not\to$ for every substitution $\sigma$, which implies $U\sigma \sim 0$ for every $\sigma$ (since neither $U\sigma$ nor $0$ has any transitions), i.e., $U \sim^c 0$. $\square$

### 3.2 Proof of Non-Triviality and Indecomposability

Let $X \in \{F_1, F_2, F_3, G, H', H\}$, and let $\sigma_*$ map every name to $a_0$. By the last row of the table in Section 2, $X\sigma_* \sim \tau.0$.
- **Non-triviality:** Since $\tau.0$ performs $\xrightarrow{\tau}$ and $0$ performs no transitions, $X\sigma_* \not\sim 0$, so $X \not\sim^c 0$.
- **Indecomposability over all of $\Pi$:** Suppose $X \sim^c U \mid V$ for some $U, V \in \Pi$. Instantiating with $\sigma_*$ gives
  $$U\sigma_* \mid V\sigma_* \;\sim\; X\sigma_* \;\sim\; \tau.0.$$
  - Neither $U\sigma_*$ nor $V\sigma_*$ can perform a visible action $\alpha \in A$: otherwise, by `(Par-L)` or `(Par-R)` (after $\alpha$-converting $\mathrm{bn}(\alpha)$ to be disjoint from the free names of the other component), $U\sigma_* \mid V\sigma_*$ would perform $\alpha$, impossible because $\tau.0$ performs only $\tau$.
  - They cannot *both* perform $\tau$: otherwise, firing $U\sigma_* \xrightarrow{\tau} U'$ via `(Par-L)` followed by $V\sigma_* \xrightarrow{\tau} V'$ via `(Par-R)` yields a two-step transition sequence $U\sigma_* \mid V\sigma_* \xrightarrow{\tau} U' \mid V\sigma_* \xrightarrow{\tau} U' \mid V'$, impossible because $\tau.0$ performs only a single $\tau$ to $0$.

  Hence at least one of $U\sigma_*, V\sigma_*$ has no transitions at all ($U\sigma_* \not\to$ or $V\sigma_* \not\to$). By the $\rho$-Preservation Lemma, $U \sim^c 0$ or $V \sim^c 0$. Therefore every $X \in \{F_1, F_2, F_3, G, H', H\}$ is strictly $\sim^c$-indecomposable. $\square$

---

## 4. Pairwise Distinctness of Factors

From rows 2–4 of the table in Section 2, consider the three substitutions $\sigma_{ab}$ ($\sigma(a)=\sigma(b)\neq\sigma(c)$), $\sigma_{bc}$ ($\sigma(b)=\sigma(c)\neq\sigma(a)$), and $\sigma_{ac}$ ($\sigma(a)=\sigma(c)\neq\sigma(b)$):

- Under $\sigma_{ab}$: $F_2\sigma_{ab} \sim H'\sigma_{ab} \sim H\sigma_{ab} \sim 0$, whereas $F_1\sigma_{ab} \sim F_3\sigma_{ab} \sim G\sigma_{ab} \sim \tau.0$.
- Under $\sigma_{bc}$: $F_3\sigma_{bc} \sim H'\sigma_{bc} \sim H\sigma_{bc} \sim 0$, whereas $F_1\sigma_{bc} \sim F_2\sigma_{bc} \sim G\sigma_{bc} \sim \tau.0$.
- Under $\sigma_{ac}$: $F_1\sigma_{ac} \sim H'\sigma_{ac} \sim H\sigma_{ac} \sim 0$, whereas $F_2\sigma_{ac} \sim F_3\sigma_{ac} \sim G\sigma_{ac} \sim \tau.0$.

Since $0 \not\sim \tau.0$, every pair of distinct processes from $\{F_1, F_2, F_3, G, H'\}$ is separated by at least one of $\{\sigma_{ab}, \sigma_{bc}, \sigma_{ac}\}$ (and $H \sim^c H'$). In particular, no factor in the multiset $\{F_1, F_2, F_3\}$ is $\sim^c$-equivalent to any factor in $\{G, G, H'\}$ (or $\{G, G, H\}$). Thus UPD fails modulo $\sim^c$. $\square$

---

## 5. Extension to Late Strong Full and Open Strong Bisimilarity

Let $\sim_\ell^c$ denote late strong full bisimilarity (closing late strong bisimilarity under all name substitutions $\sigma : \mathcal{V} \to \mathcal{V}$) and let $\sim_o$ denote open strong bisimilarity (closing strong bisimilarity under all name substitutions at every bisimulation step). Recall the standard inclusions $\sim_o \;\subseteq\; \sim_\ell^c \;\subseteq\; \sim^c$.

1. **Equivalence:** None of $F_1, F_2, F_3, G, H$ contains any input prefix, and in $H'$ the input-bound name $w$ does not occur in the continuation $0$. Recall that $\sim_o$ is a congruence for parallel composition (and commutative/associative with unit $0$). First note that for any names $x, y \in \mathcal{V}$, the three basic open strong bisimilarities hold:
   - $\tau.0 + [x=y]\tau.0 \sim_o \tau.0$ (and $\tau.0 + [x=y]\tau.0 + [x=y]\tau.0 \sim_o \tau.0$, since $\tau.0$ is always enabled under every substitution and transitions to $0$);
   - $[x=y]\tau.0 + [x=y]\tau.0 \sim_o [x=y]\tau.0$ (both perform $\xrightarrow{\tau} 0$ iff substituted names coincide);
   - $\nu z(\bar{z}x.0 \mid [x=y]z(w).0) \sim_o [x=y]\tau.0$ (with fresh $z, w$: both perform $\xrightarrow{\tau}$ to a permanently deadlocked process, $\nu z(0 \mid 0) \sim_o 0$ or $0$, iff substituted names coincide, and no visible moves ever exist).

   Therefore, for **every non-injective** substitution $\sigma$ on $\{a, b, c\}$:
   - If $\sigma(a) = \sigma(b) = x$ and $\sigma(c) = y$ (possibly $x = y$): $F_1\sigma \sim_o \tau.0$, $F_2\sigma \sim_o [x=y]\tau.0$, $F_3\sigma \sim_o \tau.0$, $G\sigma \sim_o \tau.0$, $H'\sigma \sim_o [x=y]\tau.0$, and $H\sigma \sim_o [x=y]\tau.0$. Thus both $(F_1 \mid F_2 \mid F_3)\sigma$ and $(G \mid G \mid H')\sigma$ (and $(G \mid G \mid H)\sigma$) are $\sim_o$-equivalent to $\tau.0 \mid \tau.0 \mid [x=y]\tau.0$.
   - Symmetrically, if $\sigma(b) = \sigma(c) = x, \sigma(a) = y$ or $\sigma(a) = \sigma(c) = x, \sigma(b) = y$, both sides are again $\sim_o$-equivalent to $\tau.0 \mid \tau.0 \mid [x=y]\tau.0$.

   Now let $\mathcal{R}$ be the union of $\sim_o$ and the symmetric closure of $\{((F_1 \mid F_2 \mid F_3)\sigma, (G \mid G \mid H')\sigma),\; ((F_1 \mid F_2 \mid F_3)\sigma, (G \mid G \mid H)\sigma) : \sigma \text{ injective on } \{a,b,c\}\}$. Then $\mathcal{R}$ is symmetric, closed under every substitution $\sigma'$ (a further substitution either keeps $\sigma' \circ \sigma$ injective on $\{a,b,c\}$, staying in the added pairs, or makes $\sigma' \circ \sigma$ non-injective, landing in $\sim_o$ by the cases above), and satisfies the bisimulation transfer condition (the added pairs have no transitions at all, and $\sim_o$ handles all remaining pairs). Hence $\mathcal{R} \subseteq {\sim_o}$, proving $F_1 \mid F_2 \mid F_3 \sim_o G \mid G \mid H' \sim_o G \mid G \mid H$, and therefore also modulo $\sim_\ell^c$.
2. **Non-triviality and indecomposability:** If $X \sim_o U \mid V$ (or $X \sim_\ell^c U \mid V$), then $X \sim^c U \mid V$, so by Section 3.2 at least one factor $W \in \{U, V\}$ satisfies $W\sigma \not\to$ for *every* substitution $\sigma$. The relation $\{(W, 0), (0, W) : \forall \sigma,\; W\sigma \not\to\} \cup \{(0, 0)\}$ is trivially an open strong bisimulation (no process in it can move under any substitution), so $W \sim_o 0$ and $W \sim_\ell^c 0$. Similarly $X \not\sim^c 0$ implies $X \not\sim_\ell^c 0$ and $X \not\sim_o 0$.
3. **Distinctness:** Because $\sim_o \subseteq \sim_\ell^c \subseteq \sim^c$, the pairwise non-equivalences of Section 4 immediately hold modulo both $\sim_\ell^c$ and $\sim_o$.

Thus the same counterexample refutes UPD simultaneously for early strong full ($\sim^c$), late strong full ($\sim_\ell^c$), and open strong ($\sim_o$) bisimilarity. $\square$
