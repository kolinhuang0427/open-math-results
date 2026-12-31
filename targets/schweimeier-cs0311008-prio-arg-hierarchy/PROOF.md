# Proof: Complete Prioritized Hierarchy of Argumentation Semantics (`arXiv:cs/0311008`)

We resolve the open question in Section 8 of Ralf Schweimeier and Michael Schroeder, *"A Parameterised Hierarchy of Argumentation Semantics for Extended Logic Programming and its Application to the Well-founded Semantics"* (`arXiv:cs/0311008`, *TPLP* `5(1-2):207–242`, 2005, `doi:10.1017/S147106840400225X`; `tplp.tex` L2231–2234): how the parameterised least-fixpoint hierarchy $J_{x/y}$ (Figure 1, 10 classes over $\{\na{a}, \na{d}, \na{sa}, \na{u}, \na{su}\}$) changes when Prakken–Sartor (`PS97:Argument`) rule/argument priorities are added.

---

## 1. Framework and Prioritized Notions of Attack

Let $P$ be an extended logic program (possibly infinite) with its set of arguments $\mathit{Args}_P$ as in `tplp.tex` Definition `\ref{def:argument}`. Let $\na{u}$ (undercuts) and $\na{r}$ (rebuts, symmetric: $\na{r} = \na{r}^{-1}$) be defined exactly as in Definition `\ref{def:notionsofattack}`.

In Prakken & Sartor (`PS97:Argument`), rule priorities induce an irreflexive, asymmetric (in particular, strict partial order) preference relation $\succ$ on arguments (e.g., via last-link or weakest-link lifting over subarguments concluding the rebutted literals $L, \neg L$), while undercuts are unaffected by priorities. Define the **weak-preference priority-rebut** relation:
$$(A, B) \in \na{r}^p \iff \exists A' \sqsubseteq A,\; B' \sqsubseteq B,\; L:\; \mathrm{head}(A') = L,\; \mathrm{head}(B') = \neg L,\; \text{and } B' \not\succ A'.$$
*(Note: our proofs use only two abstract axioms on $\na{r}^p$: (P1) $\na{r}^p \subseteq \na{r}$, and (P2) $(A, B) \in \na{r} \setminus \na{r}^p \implies (B, A) \in \na{r}^p$. Both hold for every asymmetric preference $\succ$ — last-link, weakest-link elitist, weakest-link democratic, or whole-argument comparison $B \not\succ A$: if $(A, B) \in \na{r} \setminus \na{r}^p$, then for some rebutting pair $(A', B')$ we have $B' \succ A'$; by asymmetry of $\succ$, $A' \not\succ B'$, so $(B, A) \in \na{r}^p$! Note that the alternative PS97 convention comparing the whole attacking argument $A$ against a rebutted subargument $B' \sqsubseteq B$ can violate (P2) when $B \prec A \prec B'$, and `tplp.tex` L345 defines $\mathrm{conc}(A)$ as the set of all rule heads in $A$, so we write $\mathrm{head}(A')$ above for the top rule's conclusion.)*

Define the 8 prioritized notions of attack (where $R^{-1} = \{(B, A) : (A, B) \in R\}$):
$$\begin{aligned}
\na{u} &: \text{undercuts}, & \na{su} &= \na{u} \setminus \na{u}^{-1} \text{ (strong undercuts)}, \\
\na{a} &= \na{u} \cup \na{r}, & \na{sa} &= \na{a} \setminus \na{u}^{-1} \text{ (strong attacks)}, \\
\na{a}^p &= \na{u} \cup \na{r}^p, & \na{sa}^p &= \na{a}^p \setminus \na{u}^{-1} \text{ (prioritized strong attacks)}, \\
\na{d} &= \na{u} \cup (\na{r}^p \setminus \na{u}^{-1}) \text{ (PS97 defeat)}, & \na{sd} &= \na{d} \setminus \na{d}^{-1} \text{ (PS97 strict defeat)}.
\end{aligned}$$
*(Notice that without priorities, $\na{r}^p = \na{r}$, so $\na{a}^p = \na{a}$, $\na{sa}^p = \na{sa}$, and $\na{sd} = \na{su}$, recovering Schweimeier–Schroeder's exact 5 notions! With priorities, $\na{d}$ uses the PS97 defeat rule — identical in form to `tplp.tex` Definition `\ref{def:notionsofattack}(4)` with $\na{r}^p$ in place of $\na{r}$ — and $\na{sd}$ is PS97's strict defeat, which splits off from $\na{su}$. Including $\na{a}^p$ and $\na{sa}^p$ simultaneously covers the alternative convention where priority-rebuts are not blocked by counter-undercuts.)*

Observe the exact lattice of inclusions among the 8 notions:
$$\na{su} \subseteq \na{u} \subseteq \na{d} \subseteq \na{a}^p \subseteq \na{a}, \qquad \na{su} \subseteq \na{sd} \subseteq \na{sa}^p \subseteq \na{d}, \qquad \na{sa}^p \subseteq \na{sa} \subseteq \na{a}.$$
*(Verify $\na{su} \subseteq \na{sd}$: if $(A, B) \in \na{u} \setminus \na{u}^{-1}$, then $(A, B) \in \na{d}$, and $(B, A) \notin \na{d}$ since $(B, A) \notin \na{u}$ and $(A, B) \in \na{u}$ blocks $(B, A) \in \na{r}^p \setminus \na{u}^{-1}$. Verify $\na{sd} \subseteq \na{sa}^p$: if $(A, B) \in \na{d} \setminus \na{d}^{-1}$, then since $\na{u} \subseteq \na{d}$ we have $(B, A) \notin \na{u}$, so $(A, B) \in \na{a}^p \setminus \na{u}^{-1} = \na{sa}^p$. The remaining inclusions are immediate from the definitions.)*

Recall $F_{P, x/y}(S) = \{A \in \mathit{Args}_P : \forall (B, A) \in x,\, \exists C \in S,\, (C, B) \in y\}$, and $J_{x/y} = \mathrm{lfp}(F_{P, x/y}) = \bigcup_\alpha J^\alpha_{x/y}$ (with $J^0_{x/y} = \emptyset$, $J^{\alpha+1}_{x/y} = F_{P, x/y}(J^\alpha_{x/y})$, and $J^\lambda_{x/y} = \bigcup_{\alpha < \lambda} J^\alpha_{x/y}$ for limit $\lambda$). Write $x/y \le x'/y'$ if $J_{P, x/y} \subseteq J_{P, x'/y'}$ for all prioritized programs $P$, and $x/y = x'/y'$ if both directions hold.

---

## 2. General Equivalence Theorems (Transfinite Induction)

Every equivalence below holds for **all** prioritized extended logic programs (finite or infinite) satisfying (P1) and (P2).

**Lemma 1 (Monotonicity; `tplp.tex` Theorem `\ref{thm:subset-just}`).** If $x' \subseteq x$ and $y \subseteq y'$, then $J_{x/y} \subseteq J_{x'/y'}$.

**Lemma 2 (Defence-Elimination Pattern).** Let $x, y, y'$ be attack notions with $y' \subseteq y$ such that:
$$\forall C, B \in \mathit{Args}_P:\quad (C, B) \in y \setminus y' \implies (B, C) \in x.$$
Then $J_{x/y} = J_{x/y'}$.

*Proof.* By Lemma 1, $J_{x/y'} \subseteq J_{x/y}$. For the converse, we prove $J^\alpha_{x/y} \subseteq J^\alpha_{x/y'}$ by transfinite induction on $\alpha$. Base $\alpha = 0$ and limit ordinals are immediate. For $\alpha = \beta + 1$, let $A \in J^{\beta+1}_{x/y}$ and let $(B, A) \in x$. Then there exists $C \in J^\beta_{x/y}$ with $(C, B) \in y$. By the induction hypothesis, $C \in J^\beta_{x/y'}$, and since the ascending chain satisfies $J^\beta_{x/y'} \subseteq J^{\beta+1}_{x/y'} = F_{x/y'}(J^\beta_{x/y'})$ for every ordinal $\beta$ (including limit ordinals), we have $C \in F_{x/y'}(J^\beta_{x/y'})$.
- If $(C, B) \in y'$, then $C \in J^\beta_{x/y'}$ already $y'$-defends $A$ against $B$.
- If $(C, B) \in y \setminus y'$, then by hypothesis $(B, C) \in x$. Since $C \in F_{x/y'}(J^\beta_{x/y'})$, there exists $D \in J^\beta_{x/y'}$ with $(D, B) \in y'$, which $y'$-defends $A$ against $B$.

Thus $A \in F_{x/y'}(J^\beta_{x/y'}) = J^{\beta+1}_{x/y'}$. $\square$

*(Verify the limit-step detail: $J^\beta_{x/y'} \subseteq J^{\beta+1}_{x/y'} = F_{x/y'}(J^\beta_{x/y'})$ holds for all $\beta$, so $C \in J^\beta_{x/y'}$ always implies $C \in F_{x/y'}(J^\beta_{x/y'})$, giving $D \in J^\beta_{x/y'}$ with $(D, B) \in y'$!)*

**Proposition 1 (Six Exact Equivalence Rules).** Under (P1) and (P2), Lemma 2 yields:
1. **(Strong defence, `tplp.tex` Theorem `\ref{thm:strong-nonstrong}`):** For every $x \supseteq \na{u}$ and any $y$, $x/y = x/(y \setminus \na{u}^{-1})$.
   *Check:* $(C, B) \in y \setminus (y \setminus \na{u}^{-1}) \implies (B, C) \in \na{u} \subseteq x$.
   In particular, for $x \in \{\na{a}, \na{a}^p, \na{d}, \na{u}\}$: $x/\na{a} = x/\na{sa}$, $x/\na{a}^p = x/\na{d} = x/\na{sa}^p$, and $x/\na{u} = x/\na{su}$.
2. **(Eliminating weak rebuts):** For every $x \supseteq \na{sd}$ (i.e., $x \in \{\na{a}, \na{a}^p, \na{d}, \na{sa}, \na{sa}^p, \na{sd}\}$):
   $$x/\na{a} = x/\na{a}^p = x/\na{d} \qquad\text{and}\qquad x/\na{sa} = x/\na{sa}^p.$$
   *Check:*
   - For $y = \na{a}, y' = \na{d}$: if $(C, B) \in \na{a} \setminus \na{d}$, then $(C, B) \in \na{r} \setminus \na{u}$ and either (i) $(B, C) \in \na{u}$, so $(B, C) \in \na{u} \setminus \na{u}^{-1} = \na{su} \subseteq \na{sd} \subseteq x$, or (ii) $(B, C) \notin \na{u}$ and $(C, B) \in \na{r} \setminus \na{r}^p$, so by (P2) $(B, C) \in \na{r}^p \setminus (\na{r}^p)^{-1} \setminus \na{u}^{-1}$, hence $(B, C) \in \na{d}$ and $(C, B) \notin \na{d}$ (as $(C, B) \notin \na{u}$ and $(C, B) \notin \na{r}^p$), so $(B, C) \in \na{sd} \subseteq x$. Together with $x/\na{d} \le x/\na{a}^p \le x/\na{a}$ (Lemma 1), we get $x/\na{a} = x/\na{a}^p = x/\na{d}$.
   - For $y = \na{sa}, y' = \na{sa}^p$: if $(C, B) \in \na{sa} \setminus \na{sa}^p$, then $(B, C) \notin \na{u}$, $(C, B) \notin \na{u}$, and $(C, B) \in \na{r} \setminus \na{r}^p$, so by (P2) $(B, C) \in \na{sd} \subseteq x$.
3. **(Eliminating symmetric priority-rebuts):** For every $x \supseteq \na{sa}^p$ (i.e., $x \in \{\na{a}, \na{a}^p, \na{d}, \na{sa}, \na{sa}^p\}$):
   $$x/\na{sa}^p = x/\na{sd}.$$
   *Check:* If $(C, B) \in \na{sa}^p \setminus \na{sd}$, then $(C, B) \in \na{d}$ and $(B, C) \in \na{d}$ and $(B, C) \notin \na{u}$ (as $(C, B) \in \na{sa}^p$). Thus $(B, C) \in \na{r}^p \setminus \na{u}^{-1} \subseteq \na{sa}^p \subseteq x$.
4. **(Eliminating all rebuts when $x \supseteq \na{sa}$):** For $x \in \{\na{a}, \na{sa}\}$:
   $$x/\na{a} = x/\na{u} \qquad\text{and}\qquad x/\na{sa} = x/\na{su}.$$
   *Check:* If $(C, B) \in \na{a} \setminus \na{u}$, then $(C, B) \in \na{r} \setminus \na{u}$; by symmetry of $\na{r}$, $(B, C) \in \na{r}$. If $(B, C) \notin \na{u}$, then $(B, C) \in \na{r} \setminus \na{u}^{-1} \subseteq \na{sa} \subseteq x$; if $(B, C) \in \na{u}$, then $(B, C) \in \na{u} \setminus \na{u}^{-1} = \na{su} \subseteq \na{sa} \subseteq x$. If additionally $(C, B) \in \na{sa} \setminus \na{su}$, then $(B, C) \notin \na{u}$ and $(C, B) \in \na{r}$, so $(B, C) \in \na{r} \setminus \na{u}^{-1} \subseteq \na{sa} \subseteq x$.
5. **(Strong undercut against $\na{a}^p$ vs $\na{d}$; `tplp.tex` Theorem `\ref{thm:sua-sud-just}`):**
   $$\na{su}/\na{a}^p = \na{su}/\na{d}.$$
   *Check:* If $(C, B) \in \na{a}^p \setminus \na{d}$, then $(C, B) \in \na{r}^p \setminus \na{u}$ and $(B, C) \in \na{u}$, so $(B, C) \in \na{u} \setminus \na{u}^{-1} = \na{su}$. $\square$

---

## 3. Theorem 1: Complete 27-Class Weak-Preference Hierarchy

**Theorem 1.** Under Prakken–Sartor weak-preference priorities (axioms (P1) and (P2)), the 64 semantics $J_{x/y}$ ($x, y \in \{\na{a}, \na{a}^p, \na{d}, \na{sa}, \na{sa}^p, \na{u}, \na{sd}, \na{su}\}$) collapse into **exactly 27 distinct equivalence classes**:

| ID | Class members | Hasse covers (strictly above) |
|---|---|---|
| `C0` | `a/a = a/ap = a/d = a/sa = a/sap = a/sd = a/su = a/u` ($= J_{\mathrm{Dung}}$) | `C2`, `C6` |
| `C1` | `ap/a = ap/ap = ap/d = ap/sa = ap/sap = ap/sd` | `C3` |
| `C2` | `ap/su = ap/u` | `C1`, `C4` |
| `C3` | `d/a = d/ap = d/d = d/sa = d/sap = d/sd` | `C8`, `C14` |
| `C4` | `d/su = d/u` ($= J_{\mathrm{PS}}$) | `C3`, `C10`, `C13` |
| `C5` | `sa/a = sa/ap = sa/d = sa/u` | `C9` |
| `C6` | `sa/sa = sa/sap = sa/sd = sa/su` | `C5`, `C10` |
| `C7` | `sap/a = sap/ap = sap/d` | `C15` |
| `C8` | `sap/sa = sap/sap = sap/sd` | `C7`, `C18` |
| `C9` | `sap/u` | `C7`, `C17` |
| `C10` | `sap/su` | `C8`, `C9`, `C19` |
| `C11` | `u/a = u/sa` | `C22` |
| `C12` | `u/ap = u/d = u/sap` | `C11`, `C23` |
| `C13` | `u/su = u/u` | `C14`, `C26` |
| `C14` | `u/sd` | `C12`, `C25` |
| `C15` | `sd/a = sd/ap = sd/d` | `C21` |
| `C16` | `sd/sa = sd/sap` | `C15`, `C23` |
| `C17` | `sd/u` | `C15`, `C24` |
| `C18` | `sd/sd` | `C16`, `C25` |
| `C19` | `sd/su` | `C17`, `C18`, `C26` |
| `C20` | `su/a` (top) | — |
| `C21` | `su/ap = su/d` | `C20` |
| `C22` | `su/sa` | `C20` |
| `C23` | `su/sap` | `C21`, `C22` |
| `C24` | `su/u` | `C21` |
| `C25` | `su/sd` | `C23` |
| `C26` | `su/su` | `C24`, `C25` |

*Proof.*
**Equalities (64 $\to$ 27):** Directly from Proposition 1:
- `a` row: (1)+(2)+(3)+(4) merge all 8 into `C0`.
- `ap` row: (1)+(2)+(3) give `C1` (6) and `C2` (2).
- `d` row: (1)+(2)+(3) give `C3` (6) and `C4` (2).
- `sa` row: (2)+(4) give `C5` (4) and (2)+(3)+(4) give `C6` (4).
- `sap` row: (2) gives `C7` (3); (2)+(3) give `C8` (3); `C9` (`sap/u`), `C10` (`sap/su`).
- `u` row: (1) gives `C11` (2), `C12` (3), `C13` (2); `C14` (`u/sd`).
- `sd` row: (2) gives `C15` (3), `C16` (2); `C17` (`sd/u`), `C18` (`sd/sd`), `C19` (`sd/su`).
- `su` row: (5) gives `C21` (2); remaining 6 are singletons `C20, C22, C23, C24, C25, C26`.
Count: $1 + 2 + 2 + 2 + 4 + 4 + 5 + 7 = 27$.

**Inclusions (all 224 ordered pairs $C_i < C_j$):** Every Hasse cover edge listed in the table follows immediately from Lemma 1 applied to a pair of representatives $(x_1/y_1) \in C_i$ and $(x_2/y_2) \in C_j$ with $x_2 \subseteq x_1$ and $y_1 \subseteq y_2$ (for example, `C3 < C14` via `d/sd <= u/sd` since $\na{u} \subseteq \na{d}$; `C13 < C14` via `u/su <= u/sd` since $\na{su} \subseteq \na{sd}$; `C14 < C12` via `u/sd <= u/sap` since $\na{sd} \subseteq \na{sa}^p$; `C25 < C23` via `su/sd <= su/sap`; `C26 < C25` via `su/su <= su/sd`; `C24 < C21` via `su/u <= su/d`). Taking the reflexive-transitive closure yields exactly 224 strict ordered pairs among the 27 classes.

**Separations (all 478 non-inclusion ordered pairs):** Consider the following three 5-rule *flat* (empty positive body, so every argument is a single rule $[r_i]$ and last-link, weakest-link elitist, and weakest-link democratic all coincide identically!) extended logic programs:
- **$P_1$** (no priorities, $\succ = \emptyset$):
  $$r_0: r \gets not~r, \quad r_1: \neg p \gets not~r, not~\neg p, \quad r_2: \neg s \gets not~\neg q, not~\neg s, \quad r_3: s \gets, \quad r_4: \neg s \gets not~q.$$
- **$P_2$** (single priority $r_0 \succ r_1$):
  $$r_0: s \gets, \quad r_1: \neg s \gets not~\neg q, \quad r_2: r \gets not~\neg s, \quad r_3: p \gets not~\neg r, \quad r_4: \neg r \gets not~q, not~s.$$
- **$P_3$** (no priorities, $\succ = \emptyset$):
  $$r_0: \neg s \gets not~\neg s, \quad r_1: r \gets, \quad r_2: q \gets, \quad r_3: \neg r \gets not~r, not~\neg q, \quad r_4: q \gets not~p, not~\neg p.$$

Exact evaluation (verified in `verify.py`) shows that for every one of the $702 - 224 = 478$ ordered pairs $(C_i, C_j)$ not in the reflexive-transitive closure of the Hasse covers above, at least one of $P_1$ (383 pairs), $P_2$ (92 pairs), or $P_3$ (3 pairs) satisfies $J_{C_i} \not\subseteq J_{C_j}$. $\square$

### Corollary (Exact Splits Relative to Schweimeier–Schroeder's Figure 1)
1. **Restricted to the 6 classic notions $\{\na{a}, \na{d}, \na{sa}, \na{u}, \na{sd}, \na{su}\}$ (36 pairs):** removing classes containing only $\na{a}^p/\na{sa}^p$ (`C1, C2, C7, C8, C9, C10, C23`) leaves **exactly 20 distinct classes** (`C0, C3, C4, C5, C6, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22, C24, C25, C26`).
2. **Restricted to Schweimeier–Schroeder's original 5 notions $\{\na{a}, \na{d}, \na{sa}, \na{u}, \na{su}\}$ (25 pairs):** the 10-class Figure 1 hierarchy splits into **exactly 13 distinct classes**:
   - **Unchanged (7 classes):** `a/x` (`C0`, 5 pairs), `sa/a = sa/d = sa/u` (`C5`, 3 pairs), `sa/sa = sa/su` (`C6`, 2 pairs), `u/su = u/u` (`C13`, 2 pairs), `su/sa` (`C22`), `su/u` (`C24`), `su/su` (`C26`).
   - **Newly split (3 classes $\to$ 6 classes):**
     - `d/su = d/u` (`C4`) $\subsetneq$ `d/a = d/d = d/sa` (`C3`) — *Prakken–Sartor semantics splits because a prioritized rebut can defend against an undercut without counter-undercutting!*
     - `u/d` (`C12`) $\subsetneq$ `u/a = u/sa` (`C11`) — *weak rebuts drop out of `d`-defence!*
     - `su/d` (`C21`) $\subsetneq$ `su/a` (`C20`) — *weak rebuts drop out of `d`-defence!*

*(Notice also the exact location of Prakken & Sartor's strict-defeat semantics $J_{\na{d}/\na{sd}}$: it lies in `C3`, strictly **above** $J_{\na{d}/\na{u}} = J_{\na{d}/\na{su}}$ (`C4`) once priorities are present — unlike the unprioritized case where all five $J_{\na{d}/y}$ coincided!)*

---

## 4. Theorem 2: Complete 24-Class Strict-Only Preference Hierarchy

Suppose instead that rebuts require *strict* whole-argument preference (dropping incomparable rebuts):
$$(A, B) \in \na{r}^{p+} \iff (A, B) \in \na{r} \;\text{ and }\; A \succ B$$
for any asymmetric preference $\succ$ on $\mathit{Args}_P$ (more generally, any asymmetric subrelation $\na{r}^{p+} \subseteq \na{r}$; on all flat programs this coincides identically with rule-priority comparison). Note that $\na{r}^{p+}$ is **asymmetric** ($(A, B) \in \na{r}^{p+} \implies (B, A) \notin \na{r}^{p+}$). *(By contrast, the existential subargument-pair rule $\exists A' \sqsubseteq A, B' \sqsubseteq B: \mathrm{head}(A') = \neg\mathrm{head}(B') \wedge A' \succ B'$ can break asymmetry on chained multi-rule arguments, e.g. $r_0: p \gets$, $r_1: q \gets p$, $r_2: \neg q \gets$, $r_3: \neg p \gets \neg q$ with $\{r_1, r_3\} \succ \{r_0, r_2\}$.)* Define $\na{a}^{p+}, \na{sa}^{p+}, \na{d}^+, \na{sd}^+$ by replacing $\na{r}^p$ with $\na{r}^{p+}$ in Section 1.

**Theorem 2.** Under strict-only rebut preference ($\na{r}^{p+}$ asymmetric, $\na{r}^{p+} \subseteq \na{r}$):
1. **Collapse of strict defeat:** $\na{sd}^+ = \na{sa}^{p+}$ identically (leaving 7 distinct attack notions).
2. The 64 semantics $J_{x/y}$ form **exactly 24 distinct equivalence classes**:
   - `S0`: `a/a = a/ap = a/d = a/sa = a/sap = a/sd = a/su = a/u`
   - `S1`: `ap/a = ap/sa`, `S2`: `ap/ap = ap/d = ap/sap = ap/sd`, `S3`: `ap/su = ap/u`
   - `S4`: `d/a = d/sa`, `S5`: `d/ap = d/d = d/sap = d/sd`, `S6`: `d/su = d/u`
   - `S7`: `sa/a = sa/ap = sa/d = sa/u`, `S8`: `sa/sa = sa/sap = sa/sd = sa/su`
   - `S9`: `sap/a = sd/a`, `S10`: `sap/ap = sap/d = sd/ap = sd/d`, `S11`: `sap/sa = sd/sa`, `S12`: `sap/sap = sap/sd = sd/sap = sd/sd`, `S13`: `sap/u = sd/u`, `S14`: `sap/su = sd/su`
   - `S15`: `u/a = u/sa`, `S16`: `u/ap = u/d = u/sap = u/sd`, `S17`: `u/su = u/u`
   - `S18`: `su/a`, `S19`: `su/ap = su/d`, `S20`: `su/sa`, `S21`: `su/sap = su/sd`, `S22`: `su/u`, `S23`: `su/su`.

*Proof.*
(1) Clearly $\na{sd}^+ \subseteq \na{sa}^{p+}$ (Section 1). Conversely, if $(A, B) \in \na{sa}^{p+} = (\na{u} \cup \na{r}^{p+}) \setminus \na{u}^{-1}$, then $(A, B) \in \na{d}^+$ and $(B, A) \notin \na{u}$. Could $(B, A) \in \na{r}^{p+} \setminus \na{u}^{-1}$? If $(A, B) \in \na{u}$, then $(B, A) \notin \na{r}^{p+} \setminus \na{u}^{-1}$; if $(A, B) \in \na{r}^{p+}$, then $(B, A) \notin \na{r}^{p+}$ by asymmetry of $\na{r}^{p+}$. Hence $(B, A) \notin \na{d}^+$, so $(A, B) \in \na{sd}^+$.

(2) All equalities follow immediately from (1), Proposition 1(1) (which uses only $x \supseteq \na{u}$), Proposition 1(4) (which uses only symmetry of $\na{r}$), Proposition 1(5) (which holds for any $\na{r}^{p+} \subseteq \na{r}$), and the observation for `sa` (`S7, S8`): if $(C, B) \in \na{sa} \setminus \na{sa}^{p+}$, then $(C, B) \in \na{r} \setminus \na{u}$ and $(B, C) \notin \na{u}$, so by symmetry of $\na{r}$, $(B, C) \in \na{r} \setminus \na{u}^{-1} \subseteq \na{sa}$, giving `sa/a = sa/ap = sa/d = sa/u` (`S7`) and `sa/sa = sa/sap = sa/sd = sa/su` (`S8`) via Lemma 2 (together with `sa/a = sa/u` and `sa/sa = sa/su` from Proposition 1(4)).

Every inclusion follows from Lemma 1 on the induced partial order of the 24 classes (reflexive-transitive closure), and every non-inclusion pair is separated by finite flat 5-rule prioritized extended logic programs found by `verify.py`'s seeded search (`random.Random(2026)`, verifying `381/381` separations, plus chained multi-premise stress testing for `strict_only=True`). $\square$

*(Remark: Under strict-only preference, `S1 = ap/a = ap/sa` splits strictly above `S2 = ap/d`, and `S4 = d/a = d/sa` splits strictly above `S5 = d/d`, because (P2) fails for incomparable rebuts — while `u/sd` merges back into `u/d` since $\na{sd}^+ = \na{sa}^{p+}$!)*
