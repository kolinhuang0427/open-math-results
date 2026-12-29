# Counterexample to Conjectures 3.17 and 3.30 (and Theorem 3.27) of arXiv:1011.1172v1

- **Source:** Julian Gutierrez, *Logics and Games for True Concurrency*, `arXiv:1011.1172v1` (LFCS Technical Report, University of Edinburgh, Nov 4, 2010).
- **Refuted statements:**
  1. **Conjecture 3.17:** ${\sim_{\mathcal{L}^{\otimes}_{\mu}}} \equiv {\sim_{hpb}}$ on free-choice systems without auto-concurrency.
  2. **Conjecture 3.30:** ${\sim_{\mathbb{L}_{\mu}}} \equiv {\sim_{hpb}}$ on free-choice systems without auto-concurrency.
  3. **Bonus (same pair):** **Lemma 3.25** (`ch3-localhpbtoglobalhpb`), **Corollary 3.26** (`ch3-clmutohpb`), and **Theorem 3.27** (`causalsim`): ${\sim_{\mathcal{L}^{c}_{\mu}}} \equiv {\sim_{hpb}}$ on $\Xi$-systems.

*(Notation from `arXiv:1011.1172v1`: $\mathbb{L}_\mu$ = Trace Fixpoint Logic `TFL`, $\mathcal{L}^\otimes_\mu$ = Trace Modal Mu-Calculus `TLMU`, $\mathcal{L}^c_\mu$ = Causal Modal Mu-Calculus `CLMU`.)*

## 1. The Counterexample Pair $(N_1, N_2)$

Both $N_1$ and $N_2$ are finite, ordinary, acyclic, 1-safe, **free-choice occurrence nets** over action alphabet $\Sigma = \{a, b, c, d\}$ with initial marking $M_0 = \{p_0, p_1\}$ and nonempty preset and postset for every transition.

### Net $N_1$ (11 places, 9 transitions)
- **Places:** $\{p_0, p_1, q_1, q_2, q_3, r_1, r_2, r_3, s_d, s_{c_1}, s_{c_2}\}$.
- **Transitions** (name: preset $\to$ postset, label):
  - $a_1: \{p_0\} \to \{q_1\}$ ($a$), $\quad a_2: \{p_0\} \to \{q_2\}$ ($a$), $\quad a_3: \{p_0\} \to \{q_3\}$ ($a$),
  - $b_1: \{p_1\} \to \{r_1\}$ ($b$), $\quad b_2: \{p_1\} \to \{r_2\}$ ($b$), $\quad b_3: \{p_1\} \to \{r_3\}$ ($b$),
  - $d: \{q_3, r_1\} \to \{s_d\}$ ($d$), $\quad c_1: \{q_1, r_3\} \to \{s_{c_1}\}$ ($c$), $\quad c_2: \{r_2\} \to \{s_{c_2}\}$ ($c$).

### Net $N_2$ (10 places, 8 transitions)
- **Places:** $\{p_0, p_1, q_1, q_2, r_1, r_2, r_3, s_d, s_{c_1}, s_{c_2}\}$.
- **Transitions:**
  - $a_1: \{p_0\} \to \{q_1\}$ ($a$), $\quad a_2: \{p_0\} \to \{q_2\}$ ($a$),
  - $b_1: \{p_1\} \to \{r_1\}$ ($b$), $\quad b_2: \{p_1\} \to \{r_2\}$ ($b$), $\quad b_3: \{p_1\} \to \{r_3\}$ ($b$),
  - $c_1: \{q_2, r_2\} \to \{s_{c_1}\}$ ($c$), $\quad d: \{q_1, r_3\} \to \{s_d\}$ ($d$), $\quad c_2: \{r_1\} \to \{s_{c_2}\}$ ($c$).

## 2. Structural Properties

1. **Free-choice nets (Def. 3.19, `ch3-fcnets`):** Every place with $|p^\bullet| > 1$ is either $p_0$ or $p_1$, and every transition in $p_0^\bullet \cup p_1^\bullet$ has preset of size $1$. Every other place has $|p^\bullet| \le 1$.
2. **Occurrence nets & 1-safeness:** Every place has $|{}^\bullet p| \le 1$ ($0$ for $p_0, p_1$, and $1$ for all other places), and the flow relation is strictly acyclic ($p_0, p_1 \prec q_i, r_j \prec s_d, s_{c_1}, s_{c_2}$). Thus every reachable marking contains at most one token per place, and each net is canonically isomorphic to its own event-structure unfolding (Def. 2.5):
   - In $N_1$: $|S_1| = 22$ reachable markings, $|T_1| = 33$ TSI transitions (all triples $(M, \ell, M')$ distinct).
   - In $N_2$: $|S_2| = 17$ reachable markings, $|T_2| = 24$ TSI transitions (all triples $(M, \ell, M')$ distinct).
3. **Independence $\parallel$ and no auto-concurrency:** Two transitions $t, t'$ satisfy $t \parallel t'$ iff $({}^\bullet t \cup t^\bullet) \cap ({}^\bullet t' \cup t'^\bullet) = \emptyset$ and some reachable marking enables both.
   - In $N_1$, the unordered independent pairs are $\{a_i, b_j\}$ ($i,j\in\{1,2,3\}$) and $\{a_i, c_2\}$ ($i\in\{1,2,3\}$).
   - In $N_2$, the unordered independent pairs are $\{a_i, b_j\}$ ($i\in\{1,2\}, j\in\{1,2,3\}$) and $\{a_i, c_2\}$ ($i\in\{1,2\}$).
   - Notice $c_1 \not\parallel c_2$ in both nets because $c_1$ consumes $r_3$ (in $N_1$) or $r_2$ (in $N_2$) while $c_2$ consumes $r_2$ (in $N_1$) or $r_1$ (in $N_2$), and no reachable marking puts tokens in two distinct $r_j$'s. All independent pairs carry distinct labels, so there is **no auto-concurrency** (at Petri-net, event-structure, or TSI level).
4. **TSI axioms A1–A4, Def. 3.16 (`fcsys`), and zero confusion (Def. 3.18):** Both derived TSIs satisfy A1–A4, the TSI free-choice condition (Def. 3.16), and have empty confusion relation ($\mathrm{cfs} = \emptyset$, both symmetric and asymmetric), so both are also $\Xi$-systems (Def. 3.20). (All verified exhaustively in `verify.py`.)

## 3. Proof that $N_1 \not\sim_{hpb} N_2$

Recall that a history-preserving bisimulation relates pairs of reachable configurations/histories $(C_1, C_2)$ together with a label-preserving poset isomorphism $f: (C_1, \preceq_1) \xrightarrow{\sim} (C_2, \preceq_2)$, preserved under single-event forward extensions on both sides. Suppose for contradiction that $N_1 \sim_{hpb} N_2$, so Duplicator has a winning strategy starting from $(\emptyset, \emptyset, \emptyset)$.

1. **Move 1:** Spoiler fires $a_2$ in $N_1$, yielding history $(a_2)$ with label $a$. The only enabled $a$-events from $M_0$ in $N_2$ are $a_1$ and $a_2$.
2. **Case 1 (Duplicator matches $a_2 \mapsto a_1$ in $N_2$):**
   - Spoiler fires $b_3$ in $N_2$ (marking $\{q_1, r_3\}$) and then fires $d$ in $N_2$ (preset $\{q_1, r_3\}$).
   - In $N_1$, once $a_2$ has fired, place $p_0$ is empty and $q_3$ can never become marked (since $a_3$ requires $p_0$), so $d$ (preset $\{q_3, r_1\}$) is never enabled in any continuation from $\{q_2, p_1\}$. Contradiction.
3. **Case 2 (Duplicator matches $a_2 \mapsto a_2$ in $N_2$):**
   - Spoiler fires $b_2$ in $N_2$ (marking $\{q_2, r_2\}$), and then fires $c_1$ in $N_2$ (preset $\{q_2, r_2\}$), yielding the 3-event history $(a_2, b_2, c_1)$ with **both** $a_2 \prec_2 c_1$ and $b_2 \prec_2 c_1$.
   - In $N_1$, from $\{q_2, p_1\}$ the only enabled $b$-events are $b_1, b_2, b_3$, leading to $\{q_2, r_1\}$, $\{q_2, r_2\}$, $\{q_2, r_3\}$ respectively:
     - From $\{q_2, r_1\}$: no $c$-event is enabled ($c_1$ needs $q_1, r_3$; $c_2$ needs $r_2$).
     - From $\{q_2, r_3\}$: no $c$-event is enabled ($c_1$ needs $q_1$; $c_2$ needs $r_2$).
     - From $\{q_2, r_2\}$: the unique enabled $c$-event is $c_2$ (preset $\{r_2\}$). Its causal past in $N_1$ is $\{b_2, c_2\}$ — in particular, $a_2 \not\preceq_1 c_2$ (indeed $a_2 \parallel c_2$).
   - Thus no $c$-extension in $N_1$ yields a poset isomorphic to $(\{a_2, b_2, c_1\}, \preceq_2)$ under the history bijection $a_2 \mapsto a_2, b_2 \mapsto b_2, c_1 \mapsto c_2$. Contradiction.

Hence $N_1 \not\sim_{hpb} N_2$.

*(Remark on Lemma 3.25:* The locally synchronous runs $\pi_1 = a_2 \cdot b_2$ in $N_1$ and $\pi_2 = a_2 \cdot b_2$ in $N_2$ are extended locally synchronously by $c_2$ in $N_1$ and $c_1$ in $N_2$ because the last transition $b_2$ causally precedes both $c_2$ and $c_1$, yet $a_2 \prec_2 c_1$ while $a_2 \parallel c_2$. The proof of Lemma 3.25 wrongly claims there must be a conflicting $v'$ in $N_2$ enabled after $b_2$ alone; instead $N_2$ provides $c_2$ on a different $b$-branch $b_1$, which is never in conflict or confusion with $c_1$.)*

## 4. Proof that $N_1 \sim_{\mathbb{L}_\mu} N_2$ (hence $N_1 \sim_{\mathcal{L}^\otimes_\mu} N_2$ and $N_1 \sim_{\mathcal{L}^c_\mu} N_2$)

By Def. 3.7 (`semtfl`), $\mathbb{L}_\mu$ (`TFL`) is interpreted over the stateless maximal process space $\mathfrak{S} = \mathcal{X} \times \mathfrak{A}$, where each reachable process $(R, t)$ has $R = \mathfrak{X}(M)$ (the maximal set of transitions enabled at $M$) or $R = M_{\mathrm{cf}} \sqsubseteq \mathfrak{X}(M)$ (a maximal conflict-free subset of $\mathfrak{X}(M)$), and $t \in T \cup \{t_\epsilon\}$ is the immediately preceding transition ($t_\epsilon \le r$ for all $r$ leaving $M_0$). The transition semantics of the three modalities are:
- $\langle a \rangle_c$: move from $(R, t)$ to $(\mathfrak{X}(M'), r)$ for any $r = (M, a, M') \in R$ with $t \not\parallel r$ (or $t = t_\epsilon$).
- $\langle a \rangle_{nc}$: move from $(R, t)$ to $(\mathfrak{X}(M'), r)$ for any $r = (M, a, M') \in R$ with $t \parallel r$.
- $\langle \otimes \rangle$: move from $(R, t)$ to $(M_{\mathrm{cf}}, t)$ for any maximal conflict-free subset $M_{\mathrm{cf}} \sqsubseteq R$ (when $R$ is already conflict-free, $M_{\mathrm{cf}} = R$, a self-loop).

The disjoint union $\mathfrak{S}_1 \sqcup \mathfrak{S}_2$ has $64 + 45 = 109$ reachable processes, partitioned into **22 equivalence classes $C_0, \dots, C_{21}$** shown below. Notation $(M; R; t)$ abbreviates $(\text{marking } M; \text{support } R; \text{last transition } t)$, where `X` denotes $\mathfrak{X}(M)$ and `eps` denotes $t_\epsilon$.

| Class | Outgoing `(modality, target)` transitions | $N_1$ members (64 total) | $N_2$ members (45 total) |
|---|---|---|---|
| $C_0$ | `c:a`→13,16; `c:b`→7,10,11; `ot`→1..6 | `(p0,p1;X;eps)` | `(p0,p1;X;eps)` |
| $C_1$ | `c:a`→13; `c:b`→7; `ot`→1 | `(p0,p1;{a1,b1};eps)`, `(p0,p1;{a2,b1};eps)` | `(p0,p1;{a2,b3};eps)` |
| $C_2$ | `c:a`→13; `c:b`→10; `ot`→2 | `(p0,p1;{a1,b2};eps)`, `(p0,p1;{a2,b2};eps)` | `(p0,p1;{a2,b1};eps)` |
| $C_3$ | `c:a`→13; `c:b`→11; `ot`→3 | `(p0,p1;{a1,b3};eps)`, `(p0,p1;{a2,b3};eps)` | `(p0,p1;{a2,b2};eps)` |
| $C_4$ | `c:a`→16; `c:b`→7; `ot`→4 | `(p0,p1;{a3,b1};eps)` | `(p0,p1;{a1,b3};eps)` |
| $C_5$ | `c:a`→16; `c:b`→10; `ot`→5 | `(p0,p1;{a3,b2};eps)` | `(p0,p1;{a1,b1};eps)` |
| $C_6$ | `c:a`→16; `c:b`→11; `ot`→6 | `(p0,p1;{a3,b3};eps)` | `(p0,p1;{a1,b2};eps)` |
| $C_7$ | `nc:a`→18,21; `ot`→8,9 | `(p0,r1;X;b1)` | `(p0,r3;X;b3)` |
| $C_8$ | `nc:a`→18; `ot`→8 | `(p0,r1;{a1};b1)`, `(p0,r1;{a2};b1)`, `(p0,r3;{a2};b3)`, `(p0,r3;{a3};b3)`, `(p0,s_c2;X;c2)`, `(p0,s_c2;{a1};c2)`, `(p0,s_c2;{a2};c2)`, `(p0,s_c2;{a3};c2)` | `(p0,r2;{a1};b2)`, `(p0,r3;{a2};b3)`, `(p0,s_c2;X;c2)`, `(p0,s_c2;{a1};c2)`, `(p0,s_c2;{a2};c2)` |
| $C_9$ | `nc:a`→21; `ot`→9 | `(p0,r1;{a3};b1)` | `(p0,r3;{a1};b3)` |
| $C_{10}$ | `c:c`→8; `nc:a`→20; `ot`→10 | `(p0,r2;X;b2)`, `(p0,r2;{a1,c2};b2)`, `(p0,r2;{a2,c2};b2)`, `(p0,r2;{a3,c2};b2)` | `(p0,r1;X;b1)`, `(p0,r1;{a1,c2};b1)`, `(p0,r1;{a2,c2};b1)` |
| $C_{11}$ | `nc:a`→18,19; `ot`→8,12 | `(p0,r3;X;b3)` | `(p0,r2;X;b2)` |
| $C_{12}$ | `nc:a`→19; `ot`→12 | `(p0,r3;{a1};b3)` | `(p0,r2;{a2};b2)` |
| $C_{13}$ | `nc:b`→18,19; `ot`→14,15 | `(p1,q1;X;a1)`, `(p1,q2;X;a2)` | `(p1,q2;X;a2)` |
| $C_{14}$ | `nc:b`→18; `ot`→14 | `(p1,q1;{b1};a1)`, `(p1,q2;{b1};a2)`, `(p1,q2;{b3};a2)`, `(p1,q3;{b3};a3)` | `(p1,q1;{b2};a1)`, `(p1,q2;{b3};a2)` |
| $C_{15}$ | `nc:b`→19; `ot`→15 | `(p1,q1;{b2};a1)`, `(p1,q1;{b3};a1)`, `(p1,q2;{b2};a2)`, `(p1,q3;{b2};a3)` | `(p1,q1;{b1};a1)`, `(p1,q2;{b1};a2)`, `(p1,q2;{b2};a2)` |
| $C_{16}$ | `nc:b`→18,19,21; `ot`→14,15,17 | `(p1,q3;X;a3)` | `(p1,q1;X;a1)` |
| $C_{17}$ | `nc:b`→21; `ot`→17 | `(p1,q3;{b1};a3)` | `(p1,q1;{b3};a1)` |
| $C_{18}$ | `ot`→18 | `(q1,r1;X;b1)`, `(q1,r1;X;a1)`, `(q1,s_c2;X;c2)`, `(q1,s_c2;X;a1)`, `(q2,r1;X;b1)`, `(q2,r1;X;a2)`, `(q2,r3;X;b3)`, `(q2,r3;X;a2)`, `(q2,s_c2;X;c2)`, `(q2,s_c2;X;a2)`, `(q3,r3;X;b3)`, `(q3,r3;X;a3)`, `(q3,s_c2;X;c2)`, `(q3,s_c2;X;a3)`, `(s_c1;X;c1)`, `(s_d;X;d)` | `(q1,r2;X;b2)`, `(q1,r2;X;a1)`, `(q1,s_c2;X;c2)`, `(q1,s_c2;X;a1)`, `(q2,r3;X;b3)`, `(q2,r3;X;a2)`, `(q2,s_c2;X;c2)`, `(q2,s_c2;X;a2)`, `(s_c1;X;c1)`, `(s_d;X;d)` |
| $C_{19}$ | `c:c`→18; `ot`→19 | `(q1,r2;X;b2)`, `(q1,r3;X;b3)`, `(q1,r3;X;a1)`, `(q2,r2;X;b2)`, `(q3,r2;X;b2)` | `(q1,r1;X;b1)`, `(q2,r1;X;b1)`, `(q2,r2;X;b2)`, `(q2,r2;X;a2)` |
| $C_{20}$ | `nc:c`→18; `ot`→20 | `(q1,r2;X;a1)`, `(q2,r2;X;a2)`, `(q3,r2;X;a3)` | `(q1,r1;X;a1)`, `(q2,r1;X;a2)` |
| $C_{21}$ | `c:d`→18; `ot`→21 | `(q3,r1;X;b1)`, `(q3,r1;X;a3)` | `(q1,r3;X;b3)`, `(q1,r3;X;a1)` |

**Bisimulation invariance for all $\mathbb{L}_\mu$ formulas (including fixpoints):**
Let $\equiv_Z$ be the equivalence relation on $\mathfrak{S}_1 \sqcup \mathfrak{S}_2$ with blocks $C_0, \dots, C_{21}$. Call a subset $Q \subseteq \mathfrak{S}_1 \sqcup \mathfrak{S}_2$ *$Z$-saturated* if it is a union of blocks $C_i$. By the table above (exhaustively checked by `verify.py`), for every block $C_i$ and every $u \in C_i$, the set of pairs $(\mathrm{op}, \mathrm{class}(v))$ over all $\mathrm{op}$-transitions $u \to v$ depends solely on $i$.

We show by structural induction on positive-normal-form $\mathbb{L}_\mu$ formulas $\varphi$ that whenever a valuation $\mathcal{V}$ maps every free variable of $\varphi$ to a $Z$-saturated set, $\llbracket \varphi \rrbracket_{\mathcal{V}}$ is $Z$-saturated:
- **Variables / Booleans:** $Z$-saturated sets contain $\emptyset, \mathfrak{S}_1 \sqcup \mathfrak{S}_2$ and are closed under $\cap, \cup$, and complement.
- **Modalities** $\langle a \rangle_c, \langle a \rangle_{nc}, \langle \otimes \rangle$ (and dual boxes): for any $Z$-saturated $Q$, the preimage $\{u : \exists v.\, u \xrightarrow{\mathrm{op}} v \land v \in Q\}$ is a union of blocks $C_i$ because the reachable target-block set of $u$ depends only on $\mathrm{class}(u)$.
- **Fixpoints** $\mu Y.\,\psi$ (and dual $\nu Y.\,\psi$): let $F(Q) = \llbracket \psi \rrbracket_{\mathcal{V}[Y:=Q]}$. By the induction hypothesis, $F$ maps $Z$-saturated sets to $Z$-saturated sets; since $F$ is monotone on the finite powerset lattice of size $109$, $\llbracket \mu Y.\,\psi \rrbracket_{\mathcal{V}} = \bigcup_{k=0}^{109} F^k(\emptyset)$ is a finite union of $Z$-saturated sets, hence $Z$-saturated (dually $\llbracket \nu Y.\,\psi \rrbracket_{\mathcal{V}} = \bigcap_{k=0}^{109} F^k(\mathfrak{S}_1 \sqcup \mathfrak{S}_2)$).

Since every closed sentence $\varphi \in \mathbb{L}_\mu$ is evaluated under the empty valuation (vacuously $Z$-saturated) and the two initial processes $(p_0, p_1; X; \text{eps})_1$ and $(p_0, p_1; X; \text{eps})_2$ both lie in $C_0$, we have $N_1 \models \varphi \iff N_2 \models \varphi$ for all $\varphi \in \mathbb{L}_\mu$. Thus $N_1 \sim_{\mathbb{L}_\mu} N_2$.

Because $\mathcal{L}^\otimes_\mu$ (with $\langle a \rangle \varphi \equiv \langle a \rangle_c \varphi \vee \langle a \rangle_{nc} \varphi$) and $\mathcal{L}^c_\mu$ are syntactic fragments of $\mathbb{L}_\mu$, it follows immediately that $N_1 \sim_{\mathcal{L}^\otimes_\mu} N_2$ and $N_1 \sim_{\mathcal{L}^c_\mu} N_2$ as well. Together with $N_1 \not\sim_{hpb} N_2$, this refutes Conjecture 3.17, Conjecture 3.30, and Theorem 3.27 (along with Corollary 3.26 and Lemma 3.25). $\square$

## 5. Independent Verification Receipt

`verify.py` (pure Python stdlib, zero floats, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST self-audited) checks:
- Net well-formedness, free-choice (Def. 3.19), occurrence-net structure, 1-safeness, acyclicity, independence $\parallel$, no auto-concurrency, TSI axioms A1–A4, Def. 3.16 (`fcsys`), zero confusion (Def. 3.18), and agreement with event-structure causality/conflict/concurrency;
- Coarsest bisimulation on $\mathfrak{S}_1 \sqcup \mathfrak{S}_2$ for `tfl` (64/45 processes, 22 classes), `clmu` (11 classes), and `tlmu` (21 classes), plus independent forward/backward closure check;
- Full memoized HPB game (39 states) confirming $N_1 \not\sim_{hpb} N_2$, plus independent verification of the 3-move Spoiler strategy and the exact Lemma 3.25 failure on $(a_2 \cdot b_2 \cdot c_2)$ vs $(a_2 \cdot b_2 \cdot c_1)$.
