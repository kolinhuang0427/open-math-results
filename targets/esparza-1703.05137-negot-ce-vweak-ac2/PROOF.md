# Counterexamples to Lemma 4.10 & Lemma 4.12, Repair for Very Weakly Non-Deterministic Negotiations, and $\mathrm{uAC}^2$ Upper Bound

## Summary of Results

Consider Esparza, Kuperberg, Muscholl, and Walukiewicz, *Soundness in negotiations*, `arXiv:1703.05137v4` (*LMCS* **14**(1:4), January 16, 2018, `doi:10.23638/LMCS-14(1:4)2018`; preliminary version *CONCUR 2016*, *LIPIcs* **59**:12:1–12:13, `doi:10.4230/LIPIcs.CONCUR.2016.12`). Throughout, lemma and theorem numbers follow the *LMCS 2018* Version of Record (`arXiv:1703.05137v4`), with *CONCUR 2016* equivalents noted where applicable.

1. **Part I (Counterexamples in `4-beyond-det-tract.tex`):**
   - **Theorem A (Refutation of Lemma 4.10, lines 366–380; *CONCUR 2016* Lemma 16):** There exists a 5-node, 3-process, 1-result-per-node acyclic weakly non-deterministic negotiation (`tiny`, with a single non-deterministic process $p_2$, unique topological order, and every node enabled by an initial run) such that $\mathcal{N}_D$ is sound and $\mathcal{N}$ is **unsound**, yet no $m \preccurlyeq_{\mathcal{N}} n$ satisfies the second condition of Lemma 4.10.
   - **Theorem B (Refutation of Lemma 4.12, lines 532–539; *CONCUR 2016* Lemma 17):** There exists a 5-node, 4-process, 1-result-per-node acyclic weakly non-deterministic negotiation (`vw_ce`, with two non-deterministic processes $p_2, p_3$, unique topological order, and every node enabled by an initial run) such that $\mathcal{N}_D$ and $\mathcal{N}^{p_2}$ are sound and $\mathcal{N}^{p_3}$ is **unsound**, yet $\mathcal{N}$ is **sound**.
   - **Remark C (Boundary omission $n = n_{\mathrm{fin}}$ in Lemma 4.10, lines 372 & 435):** A 3-node acyclic very weakly non-deterministic negotiation (`nfin_bdry`) is unsound with deterministic deadlock at $n = n_{\mathrm{fin}}$, where $\mathrm{out}(n_{\mathrm{fin}}) = \emptyset$ so no $b \in \mathrm{out}(n_{\mathrm{fin}})$ exists.
   - **Consequence:** Since the published proof of Theorem 4.13 (`4-beyond-det-tract.tex`, lines 586–598; *CONCUR 2016* Theorem 18) consists solely of applying Lemma 4.12 and Lemma 4.10, the claimed $\mathrm{PTIME}$ upper bound for general acyclic *weakly* non-deterministic negotiations is **not proved** by `arXiv:1703.05137v4`.

2. **Part II (Repair for *Very Weakly* Non-Deterministic Negotiations):**
   - **Theorem D:** Both Lemma 4.10 (repaired to include the $1$-omitting case $n = n_{\mathrm{fin}}$) and Lemma 4.12 hold rigorously for all acyclic **very weakly non-deterministic** negotiations (`2-preliminaries.tex`, lines 217–220).

3. **Part III ($\mathrm{uAC}^2$ Upper Bound):**
   - **Theorem E (General $0$-Omitting in $\mathrm{uAC}^2$):** Given a sound, acyclic, deterministic negotiation $\mathcal{N}_D$ and $B \subseteq N$, computing $W_E(x)$ for all $x \in N$ simultaneously lies in logspace-uniform $\mathrm{AC}^2$ ($\mathrm{uAC}^2$).
   - **Theorem F ($2$-Omitting and Acyclic Very Weakly Non-Deterministic Soundness in $\mathrm{uAC}^2$):** Both the $2$-omitting problem on sound, acyclic, deterministic negotiations and the soundness problem for acyclic *very weakly* non-deterministic negotiations belong to $\mathrm{uAC}^2 \subseteq \mathrm{uNC}^3 \subseteq \mathrm{DSPACE}(\log^3 S)$ (where $S$ is the input encoding bit-length). Hence the latter is **not** $\mathrm{PTIME}$-complete under logspace reductions unless $\mathrm{P} = \mathrm{uAC}^2 = \mathrm{uNC}^3$ (and $\mathrm{P} \subseteq \mathrm{DSPACE}(\log^3 S)$).

*(We do not claim to settle the complexity of general acyclic *weakly* non-deterministic negotiations once Lemma 4.10 and Lemma 4.12 fail.)*

---

## Part I. Counterexamples to Lemma 4.10 and Lemma 4.12

Recall from `2-preliminaries.tex` (lines 208–220):
- A process $p \in \mathcal{P}$ is *deterministic* if $|\delta(n, a, p)| = 1$ for all $n \in N, a \in \mathrm{out}(n)$ with $p \in \mathrm{dom}(n)$.
- $\mathcal{N}$ is *weakly non-deterministic* if every $n \in N$ has at least one deterministic process in $\mathrm{dom}(n)$.
- $\mathcal{N}$ is *very weakly non-deterministic* if for every $n \in N$, $a \in \mathrm{out}(n)$, and $p \in \mathrm{dom}(n)$, there exists a deterministic process $q \in \bigcap_{n' \in \delta(n, a, p)} \mathrm{dom}(n')$.
- For an acyclic negotiation, soundness is equivalent to absence of reachable deadlock configurations (`2-preliminaries.tex`, line 158), where $C$ is a deadlock if no $n \in N$ satisfies $n \in C(p)$ for all $p \in \mathrm{dom}(n)$.

### Theorem A (Counterexample `tiny` to Lemma 4.10)

Let $\mathcal{P} = \{p_0, p_1, p_2\}$, $N = \{n_0, n_1, n_2, n_3, n_4\}$ with $n_{\mathrm{init}} = n_0$, $n_{\mathrm{fin}} = n_4$, $R = \{a\}$, $\mathrm{out}(n_i) = \{a\}$ for $0 \le i \le 3$, and $\mathrm{out}(n_4) = \emptyset$:

| Node | $\mathrm{dom}(n_i)$ | $\delta(n_i, a, \cdot)$ |
|---|---|---|
| $n_0$ | $\{p_0, p_1, p_2\}$ | $p_0 \mapsto \{n_2\},\; p_1 \mapsto \{n_1\},\; p_2 \mapsto \{n_1, n_2\}$ |
| $n_1$ | $\{p_1, p_2\}$ | $p_1 \mapsto \{n_3\},\; p_2 \mapsto \{n_2, n_3\}$ |
| $n_2$ | $\{p_0, p_2\}$ | $p_0 \mapsto \{n_3\},\; p_2 \mapsto \{n_3\}$ |
| $n_3$ | $\{p_0, p_1, p_2\}$ | $p_0 \mapsto \{n_4\},\; p_1 \mapsto \{n_4\},\; p_2 \mapsto \{n_4\}$ |
| $n_4$ | $\{p_0, p_1, p_2\}$ | (no result) |

**Verification:**
1. **Acyclic with unique topological order:** The edges of $G(\mathcal{N})$ are $n_0 \to \{n_1, n_2\}$, $n_1 \to \{n_2, n_3\}$ (since $n_2 \in \delta(n_1, a, p_2)$), $n_2 \to n_3$, and $n_3 \to n_4$. Thus $\mathcal{N}$ is acyclic and its **unique** topological order is $n_0 <_N n_1 <_N n_2 <_N n_3 <_N n_4$.
2. **Weakly non-deterministic with one non-deterministic process:** $p_0$ and $p_1$ are deterministic; $p_2$ is non-deterministic ($|\delta(n_0, a, p_2)| = |\delta(n_1, a, p_2)| = 2$). Every node contains $p_0$ or $p_1$ in its domain. (Note $\mathcal{N}$ is *not* very weakly non-deterministic because $\mathrm{dom}(n_1) \cap \mathrm{dom}(n_2) = \{p_2\}$ contains no deterministic process.)
3. **Every node is enabled by an initial run (even under the stronger definition of Esparza & Desel [6]):**
   $$(\{n_0\},\{n_0\},\{n_0\}) \xrightarrow{(n_0,a)} (\{n_2\},\{n_1\},\{n_1,n_2\}) \xrightarrow{(n_1,a)} (\{n_2\},\{n_3\},\{n_2,n_3\}) \xrightarrow{(n_2,a)} (\{n_3\},\{n_3\},\{n_3\}) \xrightarrow{(n_3,a)} (\{n_4\},\{n_4\},\{n_4\}).$$
4. **$\mathcal{N}_D$ is sound:** Restricting to $\{p_0, p_1\}$, from $(\{n_0\},\{n_0\}) \xrightarrow{(n_0,a)} (\{n_2\},\{n_1\})$, whether $n_1$ or $n_2$ executes first, the other executes next, giving $(\{n_3\},\{n_3\}) \xrightarrow{(n_3,a)} (\{n_4\},\{n_4\})$.
5. **$\mathcal{N}$ is unsound:** From $(\{n_0\},\{n_0\},\{n_0\})$:
   $$(\{n_0\},\{n_0\},\{n_0\}) \xrightarrow{(n_0,a)} (\{n_2\},\{n_1\},\{n_1,n_2\}) \xrightarrow{(n_2,a)} (\{n_3\},\{n_1\},\{n_3\}).$$
   In $C = (\{n_3\},\{n_1\},\{n_3\})$, $n_0, n_2$ are absent; $n_1$ lacks $p_2$; $n_3$ lacks $p_1$; $n_4$ lacks all three. Thus $C$ is a reachable deadlock.
6. **Second bullet of Lemma 4.10 fails for every $m \preccurlyeq_{\mathcal{N}} n$:** The unique non-deterministic process is $p = p_2 \in \mathrm{dom}(n_i)$ for all $i$.
   - For $m = n$: $n \notin \delta(m, a, p_2)$ holds, yet no run of the acyclic $\mathcal{N}_D$ can execute $(m, a)$ and $(n, b)$ with $m = n$ and $a \ne b$, and even ignoring $a \ne b$, Lemma 4.10 seeks two distinct execution points. (Specifically, the proof requires $m \prec_{\mathcal{N}} n$, since $m$ is defined as the last action on $p$ with $m \preccurlyeq_{\mathcal{N}} n$ while $n$ has not executed yet.)
   - For $m = n_0$ ($\delta(n_0, a, p_2) = \{n_1, n_2\}$): $n \in \{n_1, n_2\}$ violates $n \notin \delta(m, a, p_2)$; $n = n_3$ gives $B = \{n_1, n_2\}$, and $n = n_4$ gives $B = \{n_1, n_2\}$ (since $n_3 \notin \delta(n_0, a, p_2)$), neither of which can be omitted because every successful run of $\mathcal{N}_D$ executes both $n_1$ and $n_2$.
   - For $m = n_1$ ($\delta(n_1, a, p_2) = \{n_2, n_3\}$): $n \in \{n_2, n_3\}$ violates $n \notin \delta(m, a, p_2)$; $n = n_4$ gives $B = \{n_2, n_3\}$, which every successful run of $\mathcal{N}_D$ executes.
   - For $m = n_2$ ($\delta(n_2, a, p_2) = \{n_3\}$): $n = n_3$ violates $n \notin \delta(m, a, p_2)$; $n = n_4$ gives $B = \{n_3\}$, which every successful run of $\mathcal{N}_D$ executes.
   - For $m = n_3$ ($\delta(n_3, a, p_2) = \{n_4\}$): $n = n_4 \in \delta(n_3, a, p_2)$.

Hence Lemma 4.10 is **false**. Its proof (`4-beyond-det-tract.tex`, lines 422–440; specifically line 440 asserting $n \notin S_p = \delta(m, a, p)$) breaks on the $\prec_{\mathcal{N}}$-sorted deadlock run $w = (n_0, a)(n_2, a)$ with $n = n_1$: splitting at $m = n_0$ (the last action on $p_2$ that is $\preccurlyeq_{\mathcal{N}} n_1$) gives $v = (n_2, a)$, and the authors wrongly conclude $C(p_2) = \delta(n_0, a, p_2) = \{n_1, n_2\}$, overlooking that the action $(n_2, a)$ with $n_2 \succ_{\mathcal{N}} n_1$ executes in $v$ and overwrites $C(p_2)$ to $\{n_3\}$, deleting $n_1$. $\square$

---

### Theorem B (Counterexample `vw_ce` to Lemma 4.12)

Let $\mathcal{P} = \{p_0, p_1, p_2, p_3\}$, $N = \{n_0, n_1, n_2, n_3, n_4\}$ with $n_{\mathrm{init}} = n_0$, $n_{\mathrm{fin}} = n_4$, $R = \{a\}$, $\mathrm{out}(n_i) = \{a\}$ for $0 \le i \le 3$, and $\mathrm{out}(n_4) = \emptyset$:

| Node | $\mathrm{dom}(n_i)$ | $\delta(n_i, a, \cdot)$ |
|---|---|---|
| $n_0$ | $\{p_0, p_1, p_2, p_3\}$ | $p_0 \mapsto \{n_2\},\; p_1 \mapsto \{n_1\},\; p_2 \mapsto \{n_1\},\; p_3 \mapsto \{n_1, n_2\}$ |
| $n_1$ | $\{p_1, p_2, p_3\}$ | $p_1 \mapsto \{n_3\},\; p_2 \mapsto \{n_2, n_3\},\; p_3 \mapsto \{n_2, n_3\}$ |
| $n_2$ | $\{p_0, p_2, p_3\}$ | $p_0 \mapsto \{n_3\},\; p_2 \mapsto \{n_3\},\; p_3 \mapsto \{n_3\}$ |
| $n_3$ | $\{p_0, p_1, p_2, p_3\}$ | $p_0 \mapsto \{n_4\},\; p_1 \mapsto \{n_4\},\; p_2 \mapsto \{n_4\},\; p_3 \mapsto \{n_4\}$ |
| $n_4$ | $\{p_0, p_1, p_2, p_3\}$ | (no result) |

**Verification:**
1. **Acyclic with unique topological order** $n_0 <_N n_1 <_N n_2 <_N n_3 <_N n_4$.
2. **Weakly non-deterministic:** $p_0, p_1$ are deterministic; $p_2$ is non-deterministic ($|\delta(n_1, a, p_2)| = 2$); $p_3$ is non-deterministic ($|\delta(n_0, a, p_3)| = |\delta(n_1, a, p_3)| = 2$). Every node contains $p_0$ or $p_1$.
3. **$\mathcal{N}$ is sound (and every node is enabled by an initial run):** The unique initial maximal run is
   $$(\{n_0\},\{n_0\},\{n_0\},\{n_0\}) \xrightarrow{(n_0,a)} (\{n_2\},\{n_1\},\{n_1\},\{n_1,n_2\}) \xrightarrow{(n_1,a)} (\{n_2\},\{n_3\},\{n_2,n_3\},\{n_2,n_3\}) \xrightarrow{(n_2,a)} (\{n_3\},\{n_3\},\{n_3\},\{n_3\}) \xrightarrow{(n_3,a)} (\{n_4\},\{n_4\},\{n_4\},\{n_4\}),$$
   because after $(n_0, a)$, $p_2$ sits at $\{n_1\}$ and prevents $n_2$ from firing before $n_1$.
4. **$\mathcal{N}^{p_3}$ is unsound:** Restricting to $\{p_0, p_1, p_3\}$ yields **exactly** the negotiation `tiny` of Theorem A! Hence $\mathcal{N}^{p_3}$ reaches the deadlock $(\{n_3\}, \{n_1\}, \{n_3\})$ after $(n_0, a)(n_2, a)$. (Meanwhile $\mathcal{N}_D$ and $\mathcal{N}^{p_2}$ are both sound.)

Hence Lemma 4.12 is **false** in the $(\Leftarrow)$ direction. Its proof (`4-beyond-det-tract.tex`, lines 555–561) breaks on the $\prec_{\mathcal{N}}$-sorted deadlock run $w = (n_0, a)(n_2, a)$ of $\mathcal{N}^{p_3}$: after $v = (n_0, a)$ yields $C_1 = (\{n_2\}, \{n_1\}, \{n_1\}, \{n_1, n_2\})$ in $\mathcal{N}$, action $(n_2, a)$ is blocked by $p_2$ in $C_1$, yet line 558 falsely asserts $n_2 \preccurlyeq_{\mathcal{N}} C_1(p')$ for all deterministic processes $p'$ (whereas $C_1(p_1) = \{n_1\}$ and $n_1 \prec_{\mathcal{N}} n_2$). $\square$

---

### Remark C (Boundary Defect $n = n_{\mathrm{fin}}$ in Lemma 4.10)

Even for *very weakly* non-deterministic negotiations, Lemma 4.10 (`4-beyond-det-tract.tex`, line 372) states the witness requires $b \in \mathrm{out}(n)$, whereas `2-preliminaries.tex` (line 16, line 85) sets $\mathrm{out}(n_{\mathrm{fin}}) = \emptyset$. Consider `nfin_bdry` with $\mathcal{P} = \{p_0, p_1, p_2\}$ ($p_0, p_1$ det, $p_2$ non-det), $N = \{n_0, n_1, n_2\}$, $n_{\mathrm{init}} = n_0$, $n_{\mathrm{fin}} = n_2$, $\mathrm{out}(n_0) = \{a, b\}$, $\mathrm{out}(n_1) = \{a\}$, $\mathrm{out}(n_2) = \emptyset$:
- $n_0$ ($\{p_0, p_1, p_2\}$): $a \mapsto (p_0: \{n_2\},\ p_1: \{n_2\},\ p_2: \{n_1\})$; $b \mapsto (p_0: \{n_2\},\ p_1: \{n_1\},\ p_2: \{n_1, n_2\})$.
- $n_1$ ($\{p_1, p_2\}$): $a \mapsto (p_1: \{n_2\},\ p_2: \{n_2\})$.
- $n_2$ ($\{p_0, p_1, p_2\}$): no result.

This is acyclic and very weakly non-deterministic ($p_1 \in \mathrm{dom}(n_1) \cap \mathrm{dom}(n_2)$), $\mathcal{N}_D$ is sound, and $\mathcal{N}$ is **unsound** because $(n_0, a)$ immediately hits the deadlock $(\{n_2\}, \{n_2\}, \{n_1\})$ at $n = n_2 = n_{\mathrm{fin}}$ (which has no result $b$).

---

## Part II. Repair of Lemma 4.10 and Lemma 4.12 for Acyclic Very Weakly Non-Deterministic Negotiations

Assume $\mathcal{N}$ is acyclic and **very weakly non-deterministic**, with fixed topological order $\le_N$ (strict part $<_N$, unique maximum $n_{\mathrm{fin}}$). As remarked in §2 (`2-preliminaries.tex`, lines 221–230), every node reachable from $n_{\mathrm{init}}$ in a very weakly non-deterministic negotiation contains a deterministic process in its domain (so restricting to reachable nodes, or evaluating Lemmas 4.6–4.9 on reachable configurations, guarantees weak non-determinism even if unreachable nodes lack deterministic processes). Note that Lemmas 4.6, 4.7, 4.8, and 4.9 of `arXiv:1703.05137v4` all hold without modification:
- **Lemma 4.6** (order preservation): if $i < j$ and $n_j \le_N n_i$ in a run, no process $p$ can lie in $\mathrm{dom}(n_i) \cap \mathrm{dom}(n_j)$ because executing $n_i$ moves $p$ into $\delta(n_i, a_i, p) \subseteq \{x : n_i <_N x\}$, and subsequent transitions on $p$ only increase node rank strictly.
- **Lemmas 4.7, 4.8, and 4.9** (smallest-node enabling, lifting $\mathcal{N}_D$ runs to $\mathcal{N}$, and soundness of $\mathcal{N}$ implying soundness of $\mathcal{N}_D$): follow verbatim from the paper's proofs.

### Theorem D (Exact Characterization for Very Weakly Non-Deterministic Acyclic Negotiations)
1. **(Repaired Lemma 4.10):** Let $\mathcal{N}$ be acyclic and very weakly non-deterministic with a single non-deterministic process $p$. Then $\mathcal{N}$ is unsound iff either $\mathcal{N}_D$ is unsound, or $\mathcal{N}_D$ is sound and there exist $m <_N n$ in $N$ (reachable from $n_{\mathrm{init}}$ in $G(\mathcal{N}_D)$) and $a \in \mathrm{out}(m)$ (plus $b \in \mathrm{out}(n)$ if $n \ne n_{\mathrm{fin}}$) with $p \in \mathrm{dom}(m) \cap \mathrm{dom}(n)$ and $n \notin \delta(m, a, p)$ such that $\mathcal{N}_D$ has a successful run omitting $B = \{n' \in \delta(m, a, p) : m <_N n' <_N n\}$ and containing $P = \{(m, a), (n, b)\}$ (when $n \ne n_{\mathrm{fin}}$) or $P = \{(m, a)\}$ (when $n = n_{\mathrm{fin}}$).
2. **(Valid Lemma 4.12):** Let $\mathcal{N}$ be acyclic and very weakly non-deterministic. Then $\mathcal{N}$ is unsound iff $\mathcal{N}_D$ is unsound or $\mathcal{N}^p$ is unsound for some non-deterministic process $p$.

**Proof.**
**(1, $\Leftarrow$)** If $\mathcal{N}_D$ is unsound, apply Lemma 4.9. Otherwise take a successful run $w$ of $\mathcal{N}_D$ (respecting $\le_N$ by Lemma 4.6) containing $P$ and omitting $B$, and assume for contradiction that $\mathcal{N}$ is sound. By Lemma 4.8, $w$ lifts to a run of $\mathcal{N}$ from $C_{\mathrm{init}}$ (say $C_{\mathrm{init}} \xrightarrow{w} C_{\mathrm{end}}$). Let $C_1$ be the configuration immediately after $(m, a)$, so $C_1(p) = \delta(m, a, p)$.
- *Case $n \ne n_{\mathrm{fin}}$:* Write $w = u (m, a) v_1 (n, b) v_2$. Since $w$ respects $\le_N$, every action $(x, c)$ occurring in $v_1$ satisfies $m <_N x <_N n$. We show by induction on the prefix of $v_1$ that $p$ never moves during $v_1$: if $(x, c)$ were the *first* action in $v_1$ with $p \in \mathrm{dom}(x)$, then right before $(x, c)$ process $p$ would still occupy $C_1(p) = \delta(m, a, p)$, so $x \in \delta(m, a, p)$ and $m <_N x <_N n$, placing $x \in B$ and contradicting that $w$ omits $B$. Hence right before $(n, b)$ executes, $C_{\mathrm{pre}}(p) = \delta(m, a, p) \not\ni n$, contradicting that $(n, b)$ is enabled in $C_{\mathrm{pre}}$.
- *Case $n = n_{\mathrm{fin}}$:* Write $w = u (m, a) v_1$, reaching $C_{\mathrm{end}}$ in $\mathcal{N}$. Every action $(x, c)$ in $v_1$ satisfies $m <_N x <_N n_{\mathrm{fin}}$ (since $n_{\mathrm{fin}}$ is the maximum and has $\mathrm{out}(n_{\mathrm{fin}}) = \emptyset$). By the same induction on the first action in $v_1$ involving $p$, process $p$ never moves during $v_1$, so $C_{\mathrm{end}}(p) = \delta(m, a, p) \not\ni n_{\mathrm{fin}}$, while $C_{\mathrm{end}}(d) = \{n_{\mathrm{fin}}\}$ for every deterministic process $d$ (as $w$ is a successful run of $\mathcal{N}_D$). Every node $x \ne n_{\mathrm{fin}}$ reachable from $n_{\mathrm{init}}$ contains some deterministic process $d \in \mathrm{dom}(x)$ (which is at $\{n_{\mathrm{fin}}\} \ne \{x\}$), and $n_{\mathrm{fin}}$ requires $p \in \mathrm{dom}(n_{\mathrm{fin}})$ (which does not contain $n_{\mathrm{fin}}$). Thus $C_{\mathrm{end}}$ is a reachable deadlock of $\mathcal{N}$, contradicting soundness.

**(1, $\Rightarrow$)** Assume $\mathcal{N}_D$ is sound and let $C_{\mathrm{init}} \xrightarrow{w} C$ be a deadlock run of $\mathcal{N}$, respecting $\le_N$ by Lemma 4.6. Let $n$ be the $\le_N$-smallest node with $C(d) = \{n\}$ for some deterministic $d$. Note $n \ne n_{\mathrm{init}}$ (since $C_{\mathrm{init}}$ enables $n_{\mathrm{init}}$). By Lemma 4.7(1) on $\mathcal{N}_D$, $n$ is deterministically enabled in $C^D$ (and hence in $C$); since $C$ is a deadlock, $p \in \mathrm{dom}(n)$ and $n \notin C(p)$. Split $w = u (m, a) v$ where $(m, a)$ is the last action in $w$ involving $p$ with $m \le_N n$ (exists since $n_{\mathrm{init}}$ involves $p$). Since $n$ does not execute in $w$, $m <_N n$.

We prove $n \notin \delta(m, a, p)$: assume for contradiction that $n \in \delta(m, a, p)$. Since $n \notin C(p)$, $v$ must execute some action involving $p$; let $(k, c)$ be the *first* such action. Then $k \in \delta(m, a, p)$ and (by choice of $m$) $k >_N n$. Because $\mathcal{N}$ is *very weakly* non-deterministic, some deterministic process $q$ belongs to $\mathrm{dom}(n')$ for all $n' \in \delta(m, a, p)$; in particular, $q \in \mathrm{dom}(n) \cap \mathrm{dom}(k)$. Since $n$ is deterministically enabled in $C$, $C(q) = \{n\}$. Yet $(k, c)$ executed during $v$ before $C$, moving $q$ to a node strictly $>_N k >_N n$, so $C(q) \ne \{n\}$—contradiction!

By choice of $m$, no action in $v$ executes any $n' \in B = \{n' \in \delta(m, a, p) : m <_N n' <_N n\}$; nor can $u$ (as $p$ is at $\delta(m, a, p)$ after $u(m, a)$ and $m <_N n'$). Project $w$ to $\mathcal{N}_D$ and extend $C^D \xrightarrow{w'} C_{\mathrm{fin}}^D$ by soundness of $\mathcal{N}_D$. By Lemma 4.7(2) on $\mathcal{N}_D$, every action in $w'$ is $\ge_N n$; since $n \notin B$, $w'$ also omits $B$. If $n \ne n_{\mathrm{fin}}$, then $n$ executes in $w'$ with some $b \in \mathrm{out}(n)$, so $w w'$ contains $\{(m, a), (n, b)\}$ and omits $B$; if $n = n_{\mathrm{fin}}$, then $w w'$ contains $\{(m, a)\}$ and omits $B$. (Note also that $m$ and $n$ are executed/reached in $w w'$ and hence are reachable from $n_{\mathrm{init}}$ in $G(\mathcal{N}_D)$.)

**(2, $\Rightarrow$)** Identical to `4-beyond-det-tract.tex`, lines 564–579 (does not use Lemma 4.6 or overtaking).

**(2, $\Leftarrow$)** If $\mathcal{N}_D$ is unsound, apply Lemma 4.9. Suppose $\mathcal{N}^p$ has a deadlock run $C_{\mathrm{init}}^p \xrightarrow{w} C^p$ (respecting $\le_N$ by Lemma 4.6). Execute $w$ in $\mathcal{N}$ as far as possible. If all of $w$ executes to $C$, then $C$ is a deadlock (any enabled node in $C$ is enabled in $C^p$). Otherwise write $w = v (n, a) v'$ with $C_{\mathrm{init}} \xrightarrow{v} C_1$ in $\mathcal{N}$ such that $(n, a)$ is enabled in $C_1^p$ but not in $C_1$. Assume for contradiction that $\mathcal{N}$ is sound. Let $m$ be the $\le_N$-smallest node with $C_1(d) = \{m\}$ for some deterministic $d$. By Lemma 4.7(1) on $\mathcal{N}$, $m$ is enabled in $C_1$ (and hence in $C_1^p$). Since $n$ is not enabled in $C_1$, $m \ne n$; since $n$ is enabled in $C_1^p$, we have $C_1(d_n) = C_1^p(d_n) = \{n\}$ for any deterministic $d_n \in \mathrm{dom}(n)$ (which exists by weak non-determinism of reachable nodes), so $m \le_N n$ by minimality of $m$, and hence $m <_N n$.

Because $w = v (n, a) v'$ respects $\le_N$ and $m <_N n$, no action in $(n, a) v'$ executes $m$. Thus every deterministic process $d' \in \mathrm{dom}(m)$ stays at $\{m\}$ throughout $(n, a) v'$, so $m$ remains deterministically enabled in $C^p$. Since $C^p$ is a deadlock of $\mathcal{N}^p$, we must have $p \in \mathrm{dom}(m)$ and $m \notin C^p(p)$. Yet $m$ is enabled in $C_1$, so $m \in C_1(p) = C_1^p(p)$. Hence $(n, a) v'$ must execute at least one action involving $p$; let $(r, c)$ be the *first* such action. Then $r \ge_N n >_N m$, and $\{m, r\} \subseteq C_1^p(p) = \delta(k, b, p)$ (where $(k, b)$ is the last action on $p$ in $v$, which exists since $p \in \mathrm{dom}(n_{\mathrm{init}})$; note $v \ne \epsilon$ since $|C_{\mathrm{init}}^p(p)| = 1$ cannot contain distinct $m \ne r$). Since $\mathcal{N}$ is *very weakly* non-deterministic, there exists a deterministic process $q \in \mathrm{dom}(m) \cap \mathrm{dom}(r)$. Since $q$ stayed at $\{m\}$ throughout $(n, a) v'$ up to $(r, c)$, and $r \ne m$, action $(r, c)$ cannot be enabled when it executes—contradiction! $\square$

---

## Part III. $\mathrm{uAC}^2$ Upper Bound for $0/1/2$-Omitting and Very Weakly Non-Deterministic Acyclic Negotiations

In this part, let $\mathcal{N}_D$ be a **sound, acyclic, deterministic** negotiation with all nodes reachable from $n_{\mathrm{init}}$ by local paths (by Remark 3.12 of `arXiv:1703.05137v4`, every node is enabled by some initial run), $n = |N|$, topological order $\le_N$ with unique maximum $n_{\mathrm{fin}}$ (since $\mathrm{out}(n_{\mathrm{fin}}) = \emptyset$). Write $\delta(e, a, p) \in N$ for the unique element of the singleton.

A *positional strategy* $\sigma : N \setminus \{n_{\mathrm{fin}}\} \to R$ satisfies $\sigma(e) \in \mathrm{out}(e)$. If a run $C \xrightarrow{w} C_{\mathrm{fin}}$ respects $\sigma$ and executes $(e, \sigma(e))$, then every node reachable from $e$ along a local path respecting $\sigma$ is also executed in $w$.

### Lemma 1 (Positional Strategy Extension)
For every reachable configuration $C$ of $\mathcal{N}_D$ and every positional strategy $\sigma$, there exists a finite run $C \xrightarrow{w} C_{\mathrm{fin}}$ respecting $\sigma$.

**Proof.** While $C \ne C_{\mathrm{fin}}$, let $m$ be the $\le_N$-smallest node with $C(p) = \{m\}$ for some $p \in \mathcal{P}$; then $m <_N n_{\mathrm{fin}}$. If some $q \in \mathrm{dom}(m)$ had $C(q) = \{n'\}$ with $n' \ne m$, then $m <_N n'$ by minimality, so $q$ could only advance to nodes $>_N n' >_N m$ and $p$ would remain stuck at $m$, contradicting soundness. Hence $m$ is enabled; fire $(m, \sigma(m))$. Acyclicity guarantees termination at $C_{\mathrm{fin}}$. $\square$

---

### Lemma 2 (Singleton Omitting Lemma)
For $e \in N \setminus \{n_{\mathrm{fin}}\}$ and $a \in \mathrm{out}(e)$, define
$$M(e, a) := \bigl\{\, y \in N \setminus \{n_{\mathrm{fin}}\} : e <_N y \;\land\; \exists p \in \mathrm{dom}(y) \cap \mathrm{dom}(e),\ \text{every $p$-path from $\delta(e, a, p)$ to $n_{\mathrm{fin}}$ visits $y$} \,\bigr\}.$$
For every $y \in N \setminus \{n_{\mathrm{fin}}\}$ with $e <_N y$ and $\mathrm{dom}(y) \cap \mathrm{dom}(e) \ne \emptyset$, the following are equivalent:
1. $y \in M(e, a)$.
2. For some (equivalently, every) initial run $C_{\mathrm{init}} \xrightarrow{u} C_e \xrightarrow{(e, a)} C_1$, every run $C_1 \xrightarrow{v} C_{\mathrm{fin}}$ executes $y$.

Moreover, if (1) holds then $u$ cannot execute $y$ (since $e <_N y$ and $p \in \mathrm{dom}(e) \cap \mathrm{dom}(y)$), and if (1) fails then some $v$ omits $y$ (so $u(e, a)v$ omits $y$).

**Proof.** $(1 \Rightarrow 2)$ Any run $C_1 \xrightarrow{v} C_{\mathrm{fin}}$ projects to a $p$-path from $C_1(p) = \{\delta(e, a, p)\}$ to $n_{\mathrm{fin}}$, which visits $y$. $(2 \Rightarrow 1)$ If $y \notin M(e, a)$, pick any $p \in \mathrm{dom}(y) \cap \mathrm{dom}(e)$ and a simple $p$-path $\pi$ from $\delta(e, a, p)$ to $n_{\mathrm{fin}}$ avoiding $y$. Set $\sigma$ to follow $\pi$ on its nodes and arbitrarily elsewhere. By Lemma 1, some run $C_1 \xrightarrow{v} C_{\mathrm{fin}}$ respects $\sigma$; process $p$ follows $\pi$ and avoids $y$, so $v$ omits $y$. $\square$

---

### Definitions
For $e \in N \setminus \{n_{\mathrm{fin}}\}$ and $a \in \mathrm{out}(e)$, set:
- $M(e) := \bigcap_{a \in \mathrm{out}(e)} M(e, a)$,
- $\mathrm{New}(e, a) := M(e, a) \setminus M(e)$,
- $\mathrm{Sub}(e)$: nodes $x \in N \setminus (M(e) \cup \{n_{\mathrm{fin}}\})$ reachable from $e$ in $G(\mathcal{N}_D)$ by a path $e = v_0 \to v_1 \to \dots \to v_k = x$ ($k \ge 1$) with $v_1, \dots, v_k \notin M(e) \cup \{n_{\mathrm{fin}}\}$,
- $\mathrm{size}(e) := |\mathrm{Sub}(e)| + 1 \in \{1, \dots, n - 1\}$,
- $M^+(e)$: strict transitive closure of $M$ from $e$.

---

### Lemma 3 (Domain Containment, No Re-Entry, and Tree Decomposition)
For every $e \in N \setminus \{n_{\mathrm{fin}}\}$:
- **(a)** For every $x \in \mathrm{Sub}(e)$, $\mathrm{dom}(x) \subseteq \mathrm{dom}(e)$.
- **(b)** For every $a \in \mathrm{out}(e)$ and $y \in \mathrm{New}(e, a)$, $y \in \mathrm{Sub}(e)$ (hence $\mathrm{dom}(y) \subseteq \mathrm{dom}(e)$), and any $p$-path witnessing $y \in M(e, a)$ truncated at its first visit to $y$ stays inside $\mathrm{Sub}(e)$ after $e$.
- **(c)** For every $a \in \mathrm{out}(e)$ and $y \in \mathrm{New}(e, a)$, $\mathrm{Sub}(y) \subseteq \mathrm{Sub}(e)$.
- **(d)** *(No re-entry)* For every $v \in M(e)$ and $w \in \mathrm{Sub}(e)$, there is no path from $v$ to $w$ in $G(\mathcal{N}_D)$.
- **(e)** For every $a \in \mathrm{out}(e)$ and distinct $y_1, y_2 \in \mathrm{New}(e, a)$, $(\{y_1\} \cup \mathrm{Sub}(y_1)) \cap (\{y_2\} \cup \mathrm{Sub}(y_2)) = \emptyset$.
- **(f)** For every $a \in \mathrm{out}(e)$, $\sum_{y \in \mathrm{New}(e, a)} \mathrm{size}(y) \le \mathrm{size}(e) - 1$.

**Proof.** Fix an initial run $C_{\mathrm{init}} \xrightarrow{u} C_e$ enabling $e$.

**(a)** Suppose $X_{\mathrm{bad}} = \{x \in \mathrm{Sub}(e) : \mathrm{dom}(x) \not\subseteq \mathrm{dom}(e)\} \ne \emptyset$, let $x$ be its $\le_N$-minimum, and pick $q \in \mathrm{dom}(x) \setminus \mathrm{dom}(e)$. Take a path $e = v_0 \xrightarrow{p_0, a_0} \dots \xrightarrow{p_{k-1}, a_{k-1}} v_k = x$ ($k \ge 1$) with $v_1, \dots, v_k \in \mathrm{Sub}(e)$. Minimality of $x$ gives $\mathrm{dom}(v_i) \subseteq \mathrm{dom}(e)$ for $0 \le i < k$, so $p_{k-1} \in \mathrm{dom}(e) \cap \mathrm{dom}(x)$ and $e <_N x$. Since $x \notin M(e)$, pick $a' \in \mathrm{out}(e)$ with $x \notin M(e, a')$. By Lemma 2, executing $C_e \xrightarrow{(e, a')} C_2$ admits a run $C_2 \xrightarrow{w_2} C_{\mathrm{fin}}$ omitting $x$. Let $\pi_q$ be $q$'s trajectory in $w_2$; since $q \notin \mathrm{dom}(e)$, $C_2(q) = C_e(q)$, so $\pi_q$ runs from $C_e(q)$ to $n_{\mathrm{fin}}$ avoiding $x$. Since $q \in \mathrm{dom}(z)$ for all $z \in V(\pi_q)$ and $q \notin \mathrm{dom}(v_i)$ for all $0 \le i < k$, $\{v_0, \dots, v_{k-1}\} \cap V(\pi_q) = \emptyset$. Define $\sigma$ to follow $v_0 \to \dots \to v_k$ and $\pi_q$ (arbitrarily elsewhere). By Lemma 1, some run $C_e \xrightarrow{w_1} C_{\mathrm{fin}}$ respects $\sigma$: it executes $v_0, \dots, v_k = x$, yet $q$ follows $\pi_q$ and avoids $x$—contradiction.

**(b)** Let $y \in \mathrm{New}(e, a)$ be witnessed by $p \in \mathrm{dom}(y) \cap \mathrm{dom}(e)$. Truncate any $p$-path from $\delta(e, a, p)$ to $n_{\mathrm{fin}}$ at its first visit to $y$: $e \xrightarrow{p, a} v_1 \to \dots \to v_k = y$. Pick $a' \in \mathrm{out}(e)$ with $y \notin M(e, a')$, and by Lemma 2 take a run $C_e \xrightarrow{(e, a')} C_2 \xrightarrow{w_2} C_{\mathrm{fin}}$ omitting $y$. If $v_i \in M(e)$ for some $1 \le i < k$, then $v_i \in M(e, a')$, so $w_2$ executes $v_i$; since $p \in \mathrm{dom}(v_i)$, $p$'s trajectory suffix in $w_2$ from $v_i$ to $n_{\mathrm{fin}}$ avoids $y$, and concatenating $v_1 \to \dots \to v_i$ with it contradicts that $p$ witnesses $y \in M(e, a)$. Hence $v_1, \dots, v_k \in \mathrm{Sub}(e)$.

**(c)** If $x \in \mathrm{Sub}(y) \setminus \mathrm{Sub}(e)$, take a path $y = u_0 \to \dots \to u_r = x$ in $\{y\} \cup \mathrm{Sub}(y)$ and let $j \ge 1$ be least with $u_j \notin \mathrm{Sub}(e)$. Since $u_{j-1} \in \{y\} \cup \mathrm{Sub}(e)$ (by (b)) and $u_j \ne n_{\mathrm{fin}}$, we have $u_j \in M(e)$. Let $p$ label the edge $u_{j-1} \to u_j$; by (a) for $y$, $p \in \mathrm{dom}(y) \cap \mathrm{dom}(u_j)$ and $y <_N u_j$. For any $b \in \mathrm{out}(y)$, take an initial run $C_{\mathrm{init}} \xrightarrow{u} C_e \xrightarrow{(e, a)} C_1 \xrightarrow{v} C_y \xrightarrow{(y, b)} C_2$ (exists since $y \in M(e, a)$). Because $u_j \in M(e) \subseteq M(e, a)$ and $y <_N u_j$ with $p \in \mathrm{dom}(y) \cap \mathrm{dom}(u_j)$, $u_j$ did not execute before $C_2$ and must execute in every run from $C_2$ to $C_{\mathrm{fin}}$. By Lemma 2, $u_j \in M(y, b)$ for all $b \in \mathrm{out}(y)$, so $u_j \in M(y)$, contradicting $u_j \in \mathrm{Sub}(y)$.

**(d)** Let $w \in \mathrm{Sub}(e)$ be $\le_N$-minimal reachable from some $v \in M(e)$, via $v = z_0 \xrightarrow{q_0, b_0} \dots \xrightarrow{q_{t-1}, b_{t-1}} z_t = w$ ($t \ge 1$), and let $j$ be the largest index with $z_j \in M(e)$. Take a path $e = u_0 \xrightarrow{p_0, d_0} \dots \xrightarrow{p_{s-1}, d_{s-1}} u_s = w$ with $u_1, \dots, u_{s-1} \in \mathrm{Sub}(e)$, and set $p := p_{s-1} \in \mathrm{dom}(e) \cap \mathrm{dom}(w)$ (by (a)). Pick $a' \in \mathrm{out}(e)$ with $w \notin M(e, a')$, giving a $p$-path $\pi_p$ from $\delta(e, a', p)$ to $n_{\mathrm{fin}}$ avoiding $w$.
- If $V(\pi_p) \cap \{z_j, \dots, z_{t-1}\} = \emptyset$: set $\sigma(e) := a'$, follow $\pi_p$, set $\sigma(z_k) := b_k$ ($j \le k < t$), arbitrary elsewhere. By Lemma 1, a run from $C_e$ respecting $\sigma$ executes $z_j \in M(e) \subseteq M(e, a')$ and hence $w$, while $p$ follows $\pi_p$ avoiding $w$—contradiction.
- Otherwise pick $z_m \in V(\pi_p)$ ($j \le m < t$), and let $\pi_p'$ be the suffix of $\pi_p$ from $z_m$ to $n_{\mathrm{fin}}$. Define $\sigma$ to set $\sigma(u_i) := d_i$ ($0 \le i < s$), $\sigma(z_k) := b_k$ ($j \le k < m$), follow $\pi_p'$, and arbitrarily elsewhere. These three sets are pairwise disjoint: $\{u_0, \dots, u_{s-1}\}$ misses both $\{z_j, \dots, z_{m-1}\}$ and $V(\pi_p')$ (every node of both is reachable from $z_j \in M(e)$, while $u_0 = e <_N z_j$ and $u_1, \dots, u_{s-1} \in \mathrm{Sub}(e)$ are $<_N w$, contradicting minimality of $w$); and $\{z_j, \dots, z_{m-1}\}$ misses $V(\pi_p')$ since $z_k <_N z_m$ while all nodes of $\pi_p'$ are $\ge_N z_m$. By Lemma 1, a run from $C_e$ respecting $\sigma$ executes $u_0, \dots, u_{s-1}, w$, and also executes $z_j \in M(e) \subseteq M(e, d_0)$, hence $z_m$, sending $p \in \mathrm{dom}(z_m)$ along $\pi_p'$ avoiding $w$ (and $p$ cannot visit $w$ before $z_m$ since $z_m <_N w$)—contradiction.

**(e)** Assume $y_1 <_N y_2$ in $\mathrm{New}(e, a)$ and pick $x \in (\{y_1\} \cup \mathrm{Sub}(y_1)) \cap (\{y_2\} \cup \mathrm{Sub}(y_2))$. Since $y_1 <_N y_2$, $x \in \mathrm{Sub}(y_1)$. By (a) (applied to $y_1$, and to $y_2$ if $x \in \mathrm{Sub}(y_2)$), there exists $p \in \mathrm{dom}(y_1) \cap \mathrm{dom}(y_2)$. For any $b \in \mathrm{out}(y_1)$, take an initial run $C_{\mathrm{init}} \xrightarrow{u} C_e \xrightarrow{(e, a)} C_1 \xrightarrow{v} C_{y_1} \xrightarrow{(y_1, b)} C_2$. Since $y_1 <_N y_2$ and $y_2 \in M(e, a)$, $y_2$ executes in every run from $C_2$ to $C_{\mathrm{fin}}$, so $y_2 \in M(y_1, b)$ by Lemma 2. Thus $y_2 \in M(y_1)$, contradicting $y_2 \in \mathrm{Sub}(y_1)$ (if $x = y_2$) or (d) applied to $y_1$ (if $x \in \mathrm{Sub}(y_1) \cap \mathrm{Sub}(y_2)$).

**(f)** Immediate from (b), (c), and (e): $\sum_{y \in \mathrm{New}(e, a)} (|\mathrm{Sub}(y)| + 1) \le |\mathrm{Sub}(e)| = \mathrm{size}(e) - 1$. $\square$

---

### Lemma 4 (Local Recurrence and Global Recovery for $0$-Omitting)
Fix $B \subseteq N$. For $e \in N \setminus \{n_{\mathrm{fin}}\}$, define $\mathrm{val}(e) = 1$ iff $e \notin B$ and there exists a positional strategy $\sigma$ such that every local path respecting $\sigma$ starting at $e$ and staying inside $\{e\} \cup \mathrm{Sub}(e)$ avoids $B$.
1. $\mathrm{val}(e) = 1 \iff e \notin B \land \exists a \in \mathrm{out}(e),\ \bigl(\mathrm{New}(e, a) \cap B = \emptyset \land \forall y \in \mathrm{New}(e, a),\ \mathrm{val}(y) = 1\bigr)$.
2. $W_E(x) = 1 \iff (n_{\mathrm{fin}} \notin B) \land (x \notin B) \land \mathrm{val}(x) = 1 \land \forall y \in M^+(x),\ (y \notin B \land \mathrm{val}(y) = 1)$.

**Proof.**
**(1, $\Rightarrow$)** Let $\sigma$ witness $\mathrm{val}(e) = 1$ and set $a := \sigma(e)$. For any $y \in \mathrm{New}(e, a)$ (witnessed by $p$), extending $C_e \xrightarrow{(e, a)} C_1$ via $\sigma$ (Lemma 1) executes $y$ (Lemma 2), giving a $p$-path respecting $\sigma$ from $e$ to $y$ whose nodes after $e$ lie in $\mathrm{Sub}(e)$ (Lemma 3(b)); hence $y \notin B$. By Lemma 3(c), $\mathrm{Sub}(y) \subseteq \mathrm{Sub}(e)$, so $\sigma$ witnesses $\mathrm{val}(y) = 1$.

**(1, $\Leftarrow$)** Let $a \in \mathrm{out}(e)$ and strategies $\sigma_y$ witness the RHS. By Lemma 3(e), the sets $\{y\} \cup \mathrm{Sub}(y)$ ($y \in \mathrm{New}(e, a)$) are pairwise disjoint and omit $e$, so we define $\sigma(e) := a$, $\sigma|_{\{y\} \cup \mathrm{Sub}(y)} := \sigma_y$, and arbitrarily elsewhere. For any local path $e = v_0 \xrightarrow{p_0, a_0} v_1 \to \dots \to v_k$ respecting $\sigma$ inside $\{e\} \cup \mathrm{Sub}(e)$ and any $i \in \{1, \dots, k\}$: any $v_i \in M(e, a)$ lies in $\mathrm{New}(e, a)$ (since $v_i \in \mathrm{Sub}(e)$ excludes $M(e)$), so $v_i \notin B$. Otherwise (as $v_1 = \delta(e, a, p_0) \in M(e, a)$) take the largest $j < i$ with $v_j \in M(e, a)$, setting $y := v_j \in \mathrm{New}(e, a)$. All $v_{j+1}, \dots, v_i$ lie in $\mathrm{Sub}(y)$: if a least $\ell \in \{j+1, \dots, i\}$ hit $M(y)$, then by Lemma 3(a) $p_{\ell-1} \in \mathrm{dom}(y) \cap \mathrm{dom}(v_\ell) \subseteq \mathrm{dom}(e) \cap \mathrm{dom}(v_\ell)$, and since $y \in M(e, a)$ and $v_\ell \in M(y)$, Lemma 2 would give $v_\ell \in M(e, a)$, contradicting maximality of $j$. Thus $\sigma_y$ forces $v_i \notin B$.

**(2, $\Rightarrow$)** A winning strategy $\sigma$ for Eve from $x$ visits every $y \in M^+(x)$ (by Lemma 1 and Lemma 2 along $M^+$), so $n_{\mathrm{fin}}, x, y \notin B$ and $\sigma$ witnesses $\mathrm{val}(x) = \mathrm{val}(y) = 1$.

**(2, $\Leftarrow$)** Set $S_x := \{x\} \cup M^+(x)$. For distinct $y_1, y_2 \in S_x$ with $y_1 <_N y_2$, $(\{y_1\} \cup \mathrm{Sub}(y_1)) \cap (\{y_2\} \cup \mathrm{Sub}(y_2)) = \emptyset$ by the exact proof of Lemma 3(e) (every run executing $x$ executes both $y_1$ and $y_2$, giving $y_2 \in M(y_1)$ whenever $\mathrm{dom}(y_1) \cap \mathrm{dom}(y_2) \ne \emptyset$, contradicting Lemma 3(d) or $y_2 \notin M(y_1)$). Paste $\sigma_y$ on $\{y\} \cup \mathrm{Sub}(y)$ for all $y \in S_x$ (arbitrarily elsewhere) into $\sigma$. Every local path from $x$ respecting $\sigma$ stays inside $\bigcup_{y \in S_x} (\{y\} \cup \mathrm{Sub}(y))$ until possibly hitting $n_{\mathrm{fin}} \notin B$ (when leaving $\{y\} \cup \mathrm{Sub}(y)$ into $M(y) \subseteq M^+(x)$, it restarts in $S_x$), so it never hits $B$. $\square$

---

### Theorem E (General $0$-Omitting in $\mathrm{uAC}^2$)
Given a sound, acyclic, deterministic negotiation $\mathcal{N}_D$ and $B \subseteq N$, computing $W_E(x)$ for all $x \in N$ simultaneously lies in logspace-uniform $\mathrm{AC}^2$.

**Proof.** Directed reachability on an $m$-vertex graph ($m = \mathrm{poly}(n)$) is in $\mathrm{uAC}^1$ via $\lceil \log_2 m \rceil$ Boolean matrix squarings (depth $2$ per squaring, size $O(m^3)$).

1. **Reachable restriction and topological order $\le_N$ ($\mathrm{uAC}^1$).** Restrict to nodes reachable from $n_{\mathrm{init}}$ ($\mathrm{uAC}^1$). Compute $\mathrm{rank}(x)$ (longest path length from $n_{\mathrm{init}}$ to $x$) via $\lceil \log_2 n \rceil$ matrix squarings over the $(\max, +)$ semiring on $\{-\infty, 0, \dots, n - 1\}$ ($O(\log n)$-bit entries; addition, comparison, and $n$-way $\max$ are in $\mathrm{uAC}^0$), set $\mathrm{rank}(n_{\mathrm{fin}}) := n$, and order by $(\mathrm{rank}(x), \mathrm{idx}(x))$ ($\mathrm{uAC}^0$).
2. **$M(e, a)$, $M(e)$, $M^+(e)$, $\mathrm{New}(e, a)$, $\mathrm{Sub}(e)$, $\mathrm{size}(e)$ ($\mathrm{uAC}^1$).** For all $(p, s, y)$ in parallel, negate reachability from $s$ to $n_{\mathrm{fin}}$ in $G_p(\mathcal{N}_D) \setminus \{y\}$ ($\mathrm{uAC}^1$) to get $\mathrm{must}(p, s, y)$. Compute $M(e, a)$, $M(e)$, $\mathrm{New}(e, a)$ in $\mathrm{uAC}^0$; $M^+(e)$ via Boolean matrix squaring ($\mathrm{uAC}^1$); $\mathrm{Sub}(e)$ via reachability in $G(\mathcal{N}_D) \setminus (M(e) \cup \{n_{\mathrm{fin}}\})$ ($\mathrm{uAC}^1$); and $\mathrm{size}(e) = 1 + \sum_{x \in N} \mathbf{1}[x \in \mathrm{Sub}(e)]$ in $\mathrm{uNC}^1 \subseteq \mathrm{uAC}^1$ via $\lceil \log_{3/2} n \rceil$ layers of $3$-to-$2$ carry-save compressors plus one $\mathrm{uAC}^0$ carry-lookahead addition.
3. **Heavy-light layered evaluation of $\mathrm{val}(e)$ ($\mathrm{uAC}^2$).** For $d = 0, \dots, L := \lceil \log_2 n \rceil$, put $\mathrm{lo}_0 = 0, \mathrm{hi}_0 = 1$, and $\mathrm{lo}_d = 2^{d-1}, \mathrm{hi}_d = 2^d$ for $d \ge 1$. Mask $\mathrm{inLayer}_d(e) := \mathbf{1}[\mathrm{lo}_d < \mathrm{size}(e) \le \mathrm{hi}_d]$ and $\mathrm{val}_{< d}(y) := \bigvee_{j < d} (\mathrm{inLayer}_j(y) \land \mathrm{val}_j(y))$. At stage $d$, form graph $H_d$ on $N \cup \{\mathrm{ACC}\}$: for each $e \in N \setminus \{n_{\mathrm{fin}}\}$ and $a \in \mathrm{out}(e)$, set
   $$\mathrm{ok}_d(e, a) := \mathrm{inLayer}_d(e) \land (e \notin B) \land (\mathrm{New}(e, a) \cap B = \emptyset) \land \bigwedge_{y \in \mathrm{New}(e, a)} \bigl(\mathrm{size}(y) > \mathrm{lo}_d \lor \mathrm{val}_{< d}(y) = 1\bigr).$$
   By Lemma 3(f), $\sum_{y \in \mathrm{New}(e, a)} \mathrm{size}(y) \le \mathrm{size}(e) - 1 < 2^d = 2\,\mathrm{lo}_d$ (for $d \ge 1$; empty for $d = 0$), so at most one $y^* \in \mathrm{New}(e, a)$ satisfies $\mathrm{size}(y^*) > \mathrm{lo}_d$, and such $y^*$ satisfies $e <_N y^*$ (Lemma 3(b)) and $\mathrm{inLayer}_d(y^*) = 1$. Add edge $(e, \mathrm{ACC})$ if $\mathrm{ok}_d(e, a)$ and no such $y^*$ exists, or $(e, y^*)$ if $\mathrm{ok}_d(e, a)$ and $y^*$ exists ($\mathrm{uAC}^0$). Compute $\mathrm{val}_d(e) := \mathbf{1}[e \text{ reaches } \mathrm{ACC} \text{ in } H_d]$ via Boolean matrix squaring ($\mathrm{uAC}^1$). Reverse induction along $\le_N$ using Lemma 4(1) proves $\mathrm{val}_d(e) = \mathrm{val}(e)$ whenever $\mathrm{inLayer}_d(e) = 1$. Total depth: $O(\log n) + (L + 1) \cdot O(\log n) = O(\log^2 n)$, polynomial size, logspace-uniform.
4. **Recovery of $W_E(x)$ ($\mathrm{uAC}^0$).** Apply Lemma 4(2) using $\mathrm{val}(x) = \bigvee_{d=0}^L (\mathrm{inLayer}_d(x) \land \mathrm{val}_d(x))$ for $x \ne n_{\mathrm{fin}}$, and $W_E(n_{\mathrm{fin}}) = \mathbf{1}[n_{\mathrm{fin}} \notin B]$. $\square$

---

### Theorem F ($2$-Omitting and Acyclic Very Weakly Non-Deterministic Soundness in $\mathrm{uAC}^2$)
1. Given a sound, acyclic, deterministic negotiation $\mathcal{N}_D$ (reachable nodes only, topological order $\le_N$), pairs $(m, a), (n, b)$ with $m <_N n$, and $B \subseteq N$, deciding $2$-omitting for $P = \{(m, a), (n, b)\}$ (and $1$-omitting for $P = \{(m, a)\}$) lies in $\mathrm{uAC}^2$.
2. Deciding soundness of acyclic *very weakly* non-deterministic negotiations lies in $\mathrm{uAC}^2 \subseteq \mathrm{uNC}^3 \subseteq \mathrm{DSPACE}(\log^3 S)$ (where $S$ is the input encoding bit-length).

**Proof.**
**(1)** Compute $W_E(x)$ for all $x \in N$ in $\mathrm{uAC}^2$ (Theorem E), then compute $\sigma_{\max}(x) = \{c \in \mathrm{out}(x) : x \notin B \land \bigwedge_{q \in \mathrm{dom}(x)} W_E(\delta(x, c, q))\}$ and the DAG $G(\sigma_{\max})$ in $\mathrm{uAC}^0$.
- For $1$-omitting ($P = \{(m, a)\}$): YES iff $a \in \sigma_{\max}(m)$ and $n_{\mathrm{init}} \rightsquigarrow m$ in $G(\sigma_{\max})$ ($\mathrm{uAC}^1$).
- For $2$-omitting ($P = \{(m, a), (n, b)\}$, $m <_N n$): by Theorem 4.4 (*CONCUR 2016* Theorem 11) of `arXiv:1703.05137v4`, YES iff $a \in \sigma_{\max}(m)$, $b \in \sigma_{\max}(n)$, and $G(\sigma_{\max})$ contains a rooted tree $H$ from $n_{\mathrm{init}}$ using at most one outcome per node and covering $(m, a)$ and $(n, b)$. Considering the lowest common ancestor $v$ of $m$ and $n$ in $H$, this holds iff either:
  - *(Case 1, linear)* $n_{\mathrm{init}} \rightsquigarrow m$ and $\exists q \in \mathrm{dom}(m)$ with $\delta(m, a, q) \rightsquigarrow n$ in $G(\sigma_{\max})$; or
  - *(Case 2, single branch)* $\exists v \in N,\ c \in \sigma_{\max}(v),\ q_1, q_2 \in \mathrm{dom}(v)$ with $x_1 = \delta(v, c, q_1) \ne \delta(v, c, q_2) = x_2$, $n_{\mathrm{init}} \rightsquigarrow v$, and there exist **vertex-disjoint** paths $x_1 \rightsquigarrow m$ and $x_2 \rightsquigarrow n$ in $G(\sigma_{\max})$.

  Vertex-disjoint paths in the DAG $G(\sigma_{\max})$ reduce to reachability on the $n^2$-vertex Shiloach–Perl pair graph (*J. ACM* **25**(1):1–9, 1978): vertices $(u_1, u_2)$ with $u_1 \ne u_2$; from $(u_1, u_2) \ne (m, n)$, if $u_2 = n$ or ($u_1 \ne m$ and $u_1 <_N u_2$) advance $u_1$ along $G(\sigma_{\max})$ avoiding $u_2$, else advance $u_2$ avoiding $u_1$. Correctness: any two vertex-disjoint paths traverse the pair graph avoiding collisions; conversely, on any pair-graph path from $(x_1, x_2)$ to $(m, n)$, if $u_1$ and $u_2$ both visited some $w$ at distinct times $t_1 < t_2$, then $u_1$ left $w$ at some $t_1' \ge t_1$ (since $u_1 = m$ would block $u_2$ forever), forcing either $u_2(t_1') = n$ (fixed forever) or $w <_N u_2(t_1') \le_N u_2(t_2)$—contradiction (and the symmetric case $t_2 < t_1$ is identical upon swapping $(u_1, m) \leftrightarrow (u_2, n)$). Boolean matrix squaring on $n^2$ vertices runs in $\mathrm{uAC}^1$ (depth $O(\log n)$, size $O(n^6 \log n)$).

**(2)** Given an acyclic very weakly non-deterministic negotiation $\mathcal{N}$: check acyclicity, check that $n_{\mathrm{init}} \rightsquigarrow n_{\mathrm{fin}}$ in $G(\mathcal{N})$ (else unsound), and restrict $\mathcal{N}$ to nodes reachable from $n_{\mathrm{init}}$ ($\mathrm{uAC}^1$, preserving very weak non-determinism and soundness); compute $\le_N$ via $(\max, +)$ rank squaring ($\mathrm{uAC}^1$); test soundness of $\mathcal{N}_D$ via Theorem 3.11 of `arXiv:1703.05137v4` ($\mathrm{NLOGSPACE} \subseteq \mathrm{uAC}^1$); and restrict $\mathcal{N}_D$ to the set $N_D^{\mathrm{reach}}$ of nodes reachable from $n_{\mathrm{init}}$ in $G(\mathcal{N}_D)$ ($\mathrm{uAC}^1$, preserving the restriction of $\le_N$ from $\mathcal{N}$, since a node of $\mathcal{N}$ may be reachable only via a non-deterministic edge and cannot be visited by any initial run of $\mathcal{N}_D$). In parallel over all non-deterministic $p \in \mathcal{P}$, all $m <_N n$ in $N_D^{\mathrm{reach}}$ with $p \in \mathrm{dom}(m) \cap \mathrm{dom}(n)$, and all $a \in \mathrm{out}(m)$ with $n \notin \delta(m, a, p)$, compute $B = \{n' \in \delta(m, a, p) : m <_N n' <_N n\} \cap N_D^{\mathrm{reach}}$ ($\mathrm{uAC}^0$) and run part (1) on the restriction of $\mathcal{N}_D$ to $N_D^{\mathrm{reach}}$ with $P = \{(m, a)\}$ (if $n = n_{\mathrm{fin}}$) or $P = \{(m, a), (n, b)\}$ for all $b \in \mathrm{out}(n)$ (if $n \ne n_{\mathrm{fin}}$). By Theorem D, $\mathcal{N}$ is sound iff $\mathcal{N}_D$ is sound and no tuple returns YES.

Total depth is $O(\log^2 n)$, size $\mathrm{poly}(S)$, logspace-uniform: $\mathrm{uAC}^2$. Replacing unbounded fan-in gates by balanced binary trees gives $\mathrm{uAC}^2 \subseteq \mathrm{uNC}^3$ (Ruzzo, *J. Comput. Syst. Sci.* **22**(3):365–383, 1981), and Borodin's theorem (*SIAM J. Comput.* **6**(4):733–744, 1977) gives $\mathrm{uNC}^3 \subseteq \mathrm{DSPACE}(\log^3 S)$. $\square$

---

## Verification

The exact zero-float stdlib script [`verify.py`](verify.py) checks:
- **`suite_0_ast_audit`**: zero banned floating-point, complex, division, exponentiation, modulo, or eval/exec AST nodes.
- **`suite_1_paper_and_gadgets`**:
  - Theorem A (`tiny`, 5 nodes, 3 procs, 1 non-det): verifies acyclic, weakly non-det, every node enabled by an initial run, $\mathcal{N}_D$ sound, $\mathcal{N}$ unsound (deadlock $(\{n_3\},\{n_1\},\{n_3\})$), and every $m \preccurlyeq_{\mathcal{N}} n$ fails Lemma 4.10.
  - Theorem B (`vw_ce`, 5 nodes, 4 procs, 2 non-det): verifies acyclic, weakly non-det, $\mathcal{N}_D$ and $\mathcal{N}^{p_2}$ sound, $\mathcal{N}^{p_3}$ unsound, and $\mathcal{N}$ sound (unique run).
  - Remark C (`nfin_bdry`, 3 nodes): verifies very weakly non-det, $\mathcal{N}_D$ sound, $\mathcal{N}$ unsound at $n = n_{\mathrm{fin}}$, caught by $1$-omitting.
  - `neg3` (11 nodes, sound) and `neg3_bad` (unsound): very weakly non-deterministic negotiations with nodes reachable in $G(\mathcal{N})$ only via a non-deterministic edge (unreachable in $G(\mathcal{N}_D)$), exercising the $N_D^{\mathrm{reach}}$ restriction of Theorem F(2).
  - Figure 1 (middle and right) of `arXiv:1703.05137v4` (sound and unsound variants), the unreachable dead-node restriction (Remark 3.12), the $w$-collision Case 2 gadget (Shiloach–Perl rejects `(1,2) -> (4,5)`), `M^+` transitivity with $\mathrm{dom}(z) \cap \mathrm{dom}(x) = \emptyset$, and $n_{\mathrm{fin}} \in B$.
- **`suite_2_structural_lemmas`**: Lemmas 1, 2, 3(a)–(f) on 400 rich sound acyclic deterministic negotiations ($P \in \{2,\dots,7\}$, 9,645 total nodes, `max_layers=7`, asserting `layers <= ceil_log + 1`).
- **`suite_3_uac2_0omit_2omit`**: Theorem E (layered Boolean-matrix-squaring $\mathrm{uAC}^2$ on all $x \in N$) on 900 `(neg, B)` pairs, and Theorem F(1) ($2$-omitting via Shiloach–Perl pair graph vs brute-force enumeration of all positional strategies) on 204 instances.
- **`suite_4_very_weak_soundness`**: Theorem F(2) (full $\mathrm{uAC}^2$ decision algorithm for acyclic *very weakly* non-deterministic negotiations) against exact BFS deadlock reachability across 400 random acyclic *very weakly* non-deterministic negotiations (both sound and unsound, 1 and 2 non-det processes, hyper-arcs, unreachable dead nodes, and nodes reachable in $G(\mathcal{N})$ only via non-deterministic edges).

---

## References

1. J. Esparza, D. Kuperberg, A. Muscholl, and I. Walukiewicz, *Soundness in negotiations*, *CONCUR 2016*, *LIPIcs* **59**:12:1–12:13, 2016, `doi:10.4230/LIPIcs.CONCUR.2016.12`; journal version: *Logical Methods in Computer Science* **14**(1:4), January 16, 2018, `doi:10.23638/LMCS-14(1:4)2018` (`arXiv:1703.05137v4`).
2. Y. Shiloach and Y. Perl, *Finding two disjoint paths between two pairs of vertices in a graph*, *J. ACM* **25**(1):1–9, 1978, `doi:10.1145/322047.322048`.
3. A. Borodin, *On relating time and space to size and depth*, *SIAM J. Comput.* **6**(4):733–744, 1977, `doi:10.1137/0206054`.
4. W. L. Ruzzo, *On uniform circuit complexity*, *J. Comput. Syst. Sci.* **22**(3):365–383, 1981, `doi:10.1016/0022-0000(81)90038-6`.
5. J. Esparza, A. Muscholl, and I. Walukiewicz, *Static analysis of deterministic negotiations*, *LICS 2017*, IEEE, 2017, `doi:10.1109/LICS.2017.8005144` (`arXiv:1704.04190v1`).
6. J. Esparza and J. Desel, *On negotiation as concurrency primitive*, *CONCUR 2013*, *LNCS* **8052**:440–454, Springer, 2013, `doi:10.1007/978-3-642-40184-8_31` (`arXiv:1307.2145v1`).
