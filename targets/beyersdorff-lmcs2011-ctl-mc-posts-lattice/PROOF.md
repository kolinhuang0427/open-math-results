# Complete Post's-Lattice Complexity Classification of $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$

Target: Olaf Beyersdorff, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, and Heribert Vollmer, *Model Checking CTL is Almost Always Inherently Sequential*, *Logical Methods in Computer Science* **7**(2:12), 2011, pp. 1–21 (`doi:10.2168/LMCS-7(2:12)2011`, `arXiv:1103.4990v3`, §5, p. 19).

**Scope of this proof.** Across all $2^{10} = 1{,}024$ subsets $T \subseteq \mathcal{O} := \{\mathrm{EX}, \mathrm{AX}, \mathrm{EF}, \mathrm{AF}, \mathrm{EG}, \mathrm{AG}, \mathrm{EU}, \mathrm{AU}, \mathrm{ER}, \mathrm{AR}\}$ and every Boolean clone $[B]$ in Post's lattice (which collapses to $7$ clones $[B \cup \{0, 1\}] \in \{I, N, E, V, L, M, BF\}$), we prove the **exact computational complexity of $7{,}165$ of the $7{,}168$ pairs $(T, [B \cup \{0,1\}])$**:

- All $7$ pairs with $T = \emptyset$ (propositional formula evaluation over $[B \cup \{0, 1\}]$);
- All $7{,}052$ $\mathrm{P}$-complete nonempty pairs;
- All $50$ $\mathrm{LOGCFL}$-complete nonempty pairs;
- All $56$ $\mathrm{NL}$-complete nonempty pairs.

The **only** remaining $3$ pairs are $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ with $[B \cup \{0, 1\}] = L$ (all $\leq_m^{\log}$-equivalent to $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, known to be $\mathrm{AC}^1$-hard and in $\mathrm{P}$; explicitly singled out as an open Cook-list candidate for natural $\mathrm{AC}^1$-completeness in Krebs–Meier–Mundhenk, `arXiv:1504.04708v2`, Conclusion).

We explicitly credit prior results where used:
- **BMMSTV11** = Beyersdorff et al., *LMCS* **7**(2:12), 2011 (`arXiv:1103.4990v3`), Theorems 3.1–3.2 (here cited as `thm1`, `thm2` from the `arXiv:1103.4990v3` source) for $BF$, $M$, and $T = \emptyset$;
- **KMM15** = Krebs, Meier, and Mundhenk, *The model checking fingerprints of CTL operators*, `arXiv:1504.04708v2` / *TIME 2015* / *Acta Informatica* **56**(6):487–519 (2019), for single-operator fingerprints ($\mathrm{EU}, \mathrm{ER}, \mathrm{EG}, \mathrm{EX}, \mathrm{EF}$ and duals);
- **KMM-ER** = our repo's `targets/krebs-1504.04708-ctlmc-er-and` (`status: reported`, Dec 2026) proving $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{ER}, \land\})$ and $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AU}, \lor\})$ are $\mathrm{LOGCFL}$-complete. (Theorem 4 below strictly subsumes $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{ER}, \land\}) \in \mathrm{LOGCFL}$ via the general 3-phase `SAC^1` theorem for $\{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}, \land, 0, 1\}$, while giving a self-contained proof.)

---

## 1. Preliminaries, Definitions, and Master Table

A finite total Kripke structure is $K = (W, R, \eta)$ with finite nonempty $W$, total transition relation $R \subseteq W \times W$ ($\forall w \in W\,\exists v \in W\, (w, v) \in R$), and valuation $\eta : \mathrm{AP} \to 2^W$. Write $\Pi(w)$ for the set of infinite paths $\pi = (\pi[0], \pi[1], \ldots)$ with $\pi[0] = w$ and $(\pi[i], \pi[i+1]) \in R$ for all $i \ge 0$, and $R^*(w) = \{v \in W : w \to^* v\}$ for reflexive-transitive reachability. Standard $\mathrm{CTL}$ semantics on total Kripke structures satisfy:

- $K, w \models \mathrm{EX}\varphi \iff \exists v \in R(w)\, (K, v \models \varphi)$; $\mathrm{AX}\varphi \equiv \neg \mathrm{EX}\neg\varphi$.
- $K, w \models \mathrm{EF}\varphi \iff \exists \pi \in \Pi(w)\,\exists i \ge 0\, (K, \pi[i] \models \varphi)$; $\mathrm{AG}\varphi \equiv \neg \mathrm{EF}\neg\varphi$.
- $K, w \models \mathrm{EG}\varphi \iff \exists \pi \in \Pi(w)\,\forall i \ge 0\, (K, \pi[i] \models \varphi)$; $\mathrm{AF}\varphi \equiv \neg \mathrm{EG}\neg\varphi$.
- $K, w \models \varphi\,\mathrm{EU}\,\psi \iff \exists \pi \in \Pi(w)\,\exists i \ge 0\,(K, \pi[i] \models \psi \land \forall j < i\, K, \pi[j] \models \varphi)$; $\varphi\,\mathrm{AR}\,\psi \equiv \neg(\neg\varphi\,\mathrm{EU}\,\neg\psi)$.
- $K, w \models \varphi\,\mathrm{ER}\,\psi \iff \exists \pi \in \Pi(w)\,\big[(\forall i \ge 0\, K, \pi[i] \models \psi) \lor \exists i \ge 0\,(K, \pi[i] \models \varphi \land \forall j \le i\, K, \pi[j] \models \psi)\big]$; $\varphi\,\mathrm{AU}\,\psi \equiv \neg(\neg\varphi\,\mathrm{ER}\,\neg\psi)$.

(Equivalently, $\mathrm{EF}\varphi = \mu X.\, \varphi \lor \mathrm{EX}X$, $\mathrm{AG}\varphi = \nu X.\, \varphi \land \mathrm{AX}X$, $\mathrm{AF}\varphi = \mu X.\, \varphi \lor \mathrm{AX}X$, $\mathrm{EG}\varphi = \nu X.\, \varphi \land \mathrm{EX}X$, $\varphi\,\mathrm{EU}\,\psi = \mu X.\, \psi \lor (\varphi \land \mathrm{EX}X)$, $\varphi\,\mathrm{ER}\,\psi = \nu X.\, \psi \land (\varphi \lor \mathrm{EX}X)$, $\varphi\,\mathrm{AU}\,\psi = \mu X.\, \psi \lor (\varphi \land \mathrm{AX}X)$, $\varphi\,\mathrm{AR}\,\psi = \nu X.\, \psi \land (\varphi \lor \mathrm{AX}X)$.)

For a finite set of Boolean connectives $B$ (generating clone $[B]$) and $T \subseteq \mathcal{O}$, $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ asks, given $(K, w_0, \varphi)$ with $\varphi$ using only atoms, connectives in $B$, and temporal operators in $T$ (parenthesized formula string/tree), whether $K, w_0 \models \varphi$. (As in BMMSTV11 and KMM15, every Post clone is finitely generated, and reductions are deterministic logspace many-one reductions $\le_m^{\log}$ for $T \neq \emptyset$.)

**Duality.** Define $\overline{\mathrm{EX}}=\mathrm{AX}$, $\overline{\mathrm{EF}}=\mathrm{AG}$, $\overline{\mathrm{EG}}=\mathrm{AF}$, $\overline{\mathrm{EU}}=\mathrm{AR}$, $\overline{\mathrm{ER}}=\mathrm{AU}$ (and symmetrically), and $\overline{T} = \{\overline{O} : O \in T\}$. For any Boolean function $f$, its dual is $\overline{f}(x_1, \dots, x_k) = \neg f(\neg x_1, \dots, \neg x_k)$, and $\overline{B} = \{\overline{f} : f \in B\}$ (so $\overline{I}=I$, $\overline{N}=N$, $\overline{L}=L$, $\overline{M}=M$, $\overline{BF}=BF$, $\overline{E}=V$, $\overline{V}=E$). Pushing $\neg$ through $\varphi$ and complementing $\eta$ yields:
$$\mathrm{CTL}\text{-}\mathrm{MC}(T, B) \;\equiv_m^{\log}\; \overline{\mathrm{CTL}\text{-}\mathrm{MC}(\overline{T}, \overline{B})}.$$
Because $\mathrm{NL} = \mathrm{coNL}$ (Immerman 1988; Szelepcsényi 1988), $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$ (Borodin–Cook–Dymond–Ruzzo–Tompa 1989), and $\mathrm{P} = \mathrm{coP}$, every completeness result holds identically for $(\overline{T}, \overline{B})$.

**Recall on $\mathrm{LOGCFL}$.** By Venkateswaran (1991, *J. Comput. Syst. Sci.* **43**:290–308), $\mathrm{LOGCFL} = \mathrm{NAuxPDA}(\log, \mathrm{poly}) = \mathrm{L}\text{-uniform}\ \mathrm{SAC}^1$ (polynomial-size, $O(\log N)$-depth circuits of unbounded-fan-in $\lor$, bounded-fan-in $\land$, and negations only at inputs). Also $\mathrm{NL} \subseteq \mathrm{LOGCFL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{P}$ and $\mathrm{coLOGCFL} = \mathrm{LOGCFL}$ (BCDRT 1989).

### Master Classification Table ($T \neq \emptyset$, $7{,}161$ pairs)

Let $C := [B \cup \{0, 1\}] \in \{I, N, E, V, L, M, BF\}$.

| Clone $C$ | $\mathrm{NL}$-complete | $\mathrm{LOGCFL}$-complete | $\mathrm{P}$-complete | Open ($\mathrm{AC}^1$-h, $\in \mathrm{P}$) | Total |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $BF$ | $0$ | $0$ | $1{,}023$ | $0$ | $1{,}023$ |
| $M$ | $0$ | $6$ | $1{,}017$ | $0$ | $1{,}023$ |
| $L$ | $0$ | $0$ | $1{,}020$ | $3$ | $1{,}023$ |
| $N$ | $15$ | $0$ | $1{,}008$ | $0$ | $1{,}023$ |
| $E$ | $9$ | $14$ | $1{,}000$ | $0$ | $1{,}023$ |
| $V$ | $9$ | $14$ | $1{,}000$ | $0$ | $1{,}023$ |
| $I$ | $23$ | $16$ | $984$ | $0$ | $1{,}023$ |
| **Total** | **$56$** | **$50$** | **$7{,}052$** | **$3$** | **$7{,}161$** |

Explicitly, for nonempty $T \subseteq \mathcal{O}$:
1. **$C = BF$:** $\mathrm{P}$-complete for all $T \neq \emptyset$ (BMMSTV11, `thm1`).
2. **$C = M$:** $\mathrm{LOGCFL}$-complete if $T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$ or $T \subseteq \{\mathrm{AX}, \mathrm{AG}\}$ ($6$ sets); $\mathrm{P}$-complete otherwise ($1{,}017$ sets) (BMMSTV11, `thm2`).
3. **$C = L$:** Open ($\mathrm{AC}^1$-hard, $\in \mathrm{P}$, all $\equiv_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$) if $T \subseteq \{\mathrm{EF}, \mathrm{AG}\}$ ($3$ sets); $\mathrm{P}$-complete otherwise ($1{,}020$ sets).
4. **$C = N$:** $\mathrm{NL}$-complete if $T \subseteq \{\mathrm{EF}, \mathrm{AG}, \mathrm{EG}, \mathrm{AF}\}$ ($15$ sets); $\mathrm{P}$-complete otherwise ($1{,}008$ sets).
5. **$C = E$:**
   - $\mathrm{NL}$-complete ($9$ sets): $T \subseteq \{\mathrm{AG}, \mathrm{EG}\}$ ($3$ sets), $T \in \{\{\mathrm{AX}\}, \{\mathrm{AG}, \mathrm{AX}\}\}$ ($2$ sets), or $T \in \{\{\mathrm{AF}\}, \{\mathrm{AF}, \mathrm{AG}\}, \{\mathrm{AF}, \mathrm{AX}\}, \{\mathrm{AF}, \mathrm{AG}, \mathrm{AX}\}\}$ ($4$ sets).
   - $\mathrm{LOGCFL}$-complete ($14$ sets): remaining $T$ with $T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$ ($\{\mathrm{EX}\}, \{\mathrm{EX}, \mathrm{EF}\}$, $2$ sets) or $T \subseteq \{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}\}$ (the $4$ sets containing $\mathrm{EF}$ without $\mathrm{ER}$ plus the $8$ sets containing $\mathrm{ER}$, $12$ sets).
   - $\mathrm{P}$-complete ($1{,}000$ sets): iff $T$ contains at least one of the $14$ minimal triggers
     $$\{\mathrm{EU}\},\ \{\mathrm{AR}\},\ \{\mathrm{AU}\},\ \{\mathrm{EX},\mathrm{AX}\},\ \{\mathrm{ER},\mathrm{AX}\},\ \{\mathrm{EF},\mathrm{AX}\},\ \{\mathrm{EG},\mathrm{EX}\},\ \{\mathrm{ER},\mathrm{EX}\},\ \{\mathrm{AG},\mathrm{EX}\},\ \{\mathrm{AF},\mathrm{EX}\},\ \{\mathrm{AF},\mathrm{ER}\},\ \{\mathrm{AF},\mathrm{EF}\},\ \{\mathrm{AF},\mathrm{EG}\},\ \{\mathrm{EG},\mathrm{AX}\}.$$
6. **$C = V$:** Exact dual of $C = E$ ($9$ $\mathrm{NL}$-c, $14$ $\mathrm{LOGCFL}$-c, $1{,}000$ $\mathrm{P}$-c).
7. **$C = I$:**
   - $\mathrm{NL}$-complete ($23$ sets): $T \subseteq \{\mathrm{EF}, \mathrm{AG}, \mathrm{EG}, \mathrm{AF}\}$ ($15$ sets), $T \in \{\{\mathrm{EX}\}, \{\mathrm{EX}, \mathrm{EF}\}, \{\mathrm{EX}, \mathrm{EG}\}, \{\mathrm{EX}, \mathrm{EF}, \mathrm{EG}\}\}$ ($4$ sets), or $T \in \{\{\mathrm{AX}\}, \{\mathrm{AX}, \mathrm{AG}\}, \{\mathrm{AX}, \mathrm{AF}\}, \{\mathrm{AX}, \mathrm{AG}, \mathrm{AF}\}\}$ ($4$ sets).
   - $\mathrm{LOGCFL}$-complete ($16$ sets): $T \subseteq \{\mathrm{ER}, \mathrm{EF}, \mathrm{AG}, \mathrm{EG}\}$ with $\mathrm{ER} \in T$ ($8$ sets), or $T \subseteq \{\mathrm{AU}, \mathrm{AG}, \mathrm{EF}, \mathrm{AF}\}$ with $\mathrm{AU} \in T$ ($8$ sets).
   - $\mathrm{P}$-complete ($984$ sets): iff $T$ contains at least one of the $14$ minimal triggers
     $$\{\mathrm{EU}\},\ \{\mathrm{AR}\},\ \{\mathrm{EX},\mathrm{AX}\},\ \{\mathrm{EF},\mathrm{AX}\},\ \{\mathrm{AG},\mathrm{EX}\},\ \{\mathrm{AF},\mathrm{EX}\},\ \{\mathrm{EG},\mathrm{AX}\},\ \{\mathrm{AF},\mathrm{ER}\},\ \{\mathrm{EG},\mathrm{AU}\},\ \{\mathrm{AU},\mathrm{ER}\},\ \{\mathrm{ER},\mathrm{EX}\},\ \{\mathrm{AU},\mathrm{AX}\},\ \{\mathrm{ER},\mathrm{AX}\},\ \{\mathrm{AU},\mathrm{EX}\}.$$

**Case $T = \emptyset$ ($7$ pairs).** $\mathrm{CTL}\text{-}\mathrm{MC}(\emptyset, B)$ is propositional formula evaluation at $\eta(w_0)$:
- $C \in \{BF, M\}$: $\mathrm{NC}^1$-complete (BMMSTV11 `thm1`, `thm2`; Buss 1987).
- $C \in \{L, N\}$: in $\mathrm{TC}^0 \subseteq \mathrm{L}$ ($\mathrm{AC}^0[2]$-complete under $\le_m^{\mathrm{AC}^0}$ reductions, by leaf parity / negation parity; for $B = N_2 = \{\neg\}$ in strict no-whitespace string encoding, $\mathrm{AC}^0[2]$-hardness holds under padded/tree encodings or bases with $\mathrm{id}$/constants).
- $C \in \{E, V\}$: in $\mathrm{AC}^0 \subseteq \mathrm{L}$ ($\mathrm{AC}^0$-complete under $\le_m^{\mathrm{AC}^0}$ reductions, scanning leaf values in conjunction/disjunction).
- $C = I$: evaluating a single atom or constant at $w_0$ (in $\mathrm{AC}^0 \subseteq \mathrm{L}$; $\mathrm{NC}^0$ if $B = I_2$ and atom index is directly addressed).

---

## 2. Theorem 1 — Collapse of Post's Lattice to $7$ Clones

**Theorem 1.** *For every $T \subseteq \mathcal{O}$ with $T \neq \emptyset$ and every finite Boolean basis $B$, the clone $C := [B \cup \{0, 1\}]$ belongs to $\{I, N, E, V, L, M, BF\}$, and*
$$\mathrm{CTL}\text{-}\mathrm{MC}(T, B) \;\equiv_m^{\log}\; \mathrm{CTL}\text{-}\mathrm{MC}(T, C).$$

*Proof.*
First, we show that every clone $C$ containing the constants $\{0, 1\}$ equals one of $\{I, N, E, V, L, M, BF\}$ and that its standard generators $\{\neg, \land, \lor, \oplus\}$ (as applicable) admit **read-once** expressions using functions from any fixed basis $B$ of $C'$ with $[B \cup \{0, 1\}] = C$, together with constants $0, 1$.

Recall the standard clones containing $\{0, 1\}$: $I = [\{0, 1\}]$, $N = [\{\neg, 0, 1\}]$, $E = [\{\land, 0, 1\}]$, $V = [\{\lor, 0, 1\}]$, $L = [\{\oplus, 0, 1\}]$ (all affine functions), $M = [\{\land, \lor, 0, 1\}]$ (all monotone functions), and $BF = [\{\neg, \land, \lor, 0, 1\}]$ (all Boolean functions). Let $C = [B \cup \{0, 1\}]$.

1. **Case $C \subseteq N$** (every $f \in B$ depends on at most one variable). If every $f \in B$ is monotone, then $C = I$. Otherwise some $f \in B$ is non-monotone and depends on a single variable $x$, so restricting all dummy variables to $0$ yields read-once $\neg x$, and $C = N$.
2. **Case $C \not\subseteq N$ and $C \subseteq L$.** Some $f \in B$ is affine and depends on at least two variables $x, y$. Setting all other variables to $0$ yields $x \oplus y \oplus c$ ($c \in \{0, 1\}$), giving read-once $x \oplus y$ (if $c = 0$) or $x \leftrightarrow y$ (if $c = 1$; note $x \oplus y = (x \leftrightarrow y) \leftrightarrow 0$ is read-once). Since $1 \oplus x = \neg x$ also lies in $C$, $C = L$.
3. **Case $C \not\subseteq N$ and $C \subseteq E$ (dually $C \subseteq V$).** Some $f \in B$ is a conjunction of at least two variables $x, y, \dots$; setting all other variables to $1$ yields read-once $x \land y$ (dually, setting other variables to $0$ yields read-once $x \lor y$). Thus $C = E$ (resp. $C = V$).
4. **Case $C \subseteq M$ and $C \not\subseteq E \cup V$.** Since $C \not\subseteq E$, some monotone $f \in B$ is not a conjunction of variables (nor constant), so $f$ has at least two distinct prime implicants. Choose distinct prime implicants $I_1, I_2$ of $f$ minimizing $|I_1 \cup I_2|$. Pick $x \in I_1 \setminus I_2$ and $y \in I_2 \setminus I_1$. Set every variable in $(I_1 \cup I_2) \setminus \{x, y\}$ to $1$ and every variable outside $I_1 \cup I_2$ to $0$. On $(x, y) \in \{(1,0), (0,1), (1,1)\}$, the assignment covers $I_1$ or $I_2$, so $f = 1$. On $(0, 0)$, if $f = 1$ then $f$ would have a prime implicant $I_3 \subseteq (I_1 \cup I_2) \setminus \{x, y\} \subsetneq I_1 \cup I_2$, contradicting minimality. Hence this restriction computes read-once $x \lor y$. Dually, choosing two distinct prime implicates $J_1, J_2$ of a non-disjunctive $g \in B$ minimizing $|J_1 \cup J_2|$ and setting $(J_1 \cup J_2) \setminus \{x, y\}$ to $0$ and outside variables to $1$ computes read-once $x \land y$. Thus $C = M$.
5. **Case $C \not\subseteq M$ and $C \not\subseteq L$.** Some $f \in B$ is non-monotone, so there exist $a, b \in \{0, 1\}^n$ differing in a single coordinate $x$ with $a_x = 0, b_x = 1, f(a) = 1, f(b) = 0$; fixing all other coordinates to $a$ gives read-once $\neg x$. Moreover, some $g \in B$ is non-affine, so its unique multilinear $\mathbb{F}_2$-polynomial (ANF) contains a monomial of degree $\ge 2$. Pick such a nonlinear monomial $m = x_{i_1}\cdots x_{i_d}$ ($d \ge 2$) of **minimum** degree among all nonlinear monomials of $g$. Fix $x_{i_1}, x_{i_2}$ free, set all variables in $m \setminus \{x_{i_1}, x_{i_2}\}$ to $1$, and set all variables outside $m$ to $0$. Every surviving monomial is contained in $m$; by minimality of $d$, no nonlinear monomial strictly smaller than $m$ survives, so the restricted $2$-variable polynomial has the form $h(x, y) = xy \oplus \alpha x \oplus \beta y \oplus \gamma$. Since $h$ has odd truth-table weight ($1$ or $3$ ones), $h(x, y)$ equals $(\ell_1(x) \land \ell_2(y))$ or $(\ell_1(x) \lor \ell_2(y))$ for literals $\ell_1(x) \in \{x, \neg x\}$ and $\ell_2(y) \in \{y, \neg y\}$. Composing with read-once $\neg$ (using De Morgan's law for the dual connective) yields read-once realizations of both $x \land y$ and $x \lor y$, and hence $C = BF$.

**Reduction $\mathrm{CTL}\text{-}\mathrm{MC}(T, B) \le_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(T, C)$:** Note that for $C \in \{I, N, E, V, L\}$, every function $f \in B$ admits a strictly read-once representation over the standard generators of $C$ (a projection/constant for $I$; a literal/constant for $N$; a conjunction of distinct variables or constant for $E$; a disjunction of distinct variables or constant for $V$; an affine sum $c \oplus x_{i_1} \oplus \dots \oplus x_{i_r}$ for $L$), so translating $\varphi$ to the standard basis of $C$ runs in deterministic logspace with linear size $O(|\varphi|)$. For $C = M$ and $T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$ (dually $\{\mathrm{AX}, \mathrm{AG}\}$), replacing a general monotone connective $f \in B$ by an $\{\land, \lor\}$-formula could duplicate subformulas; instead, the $\mathrm{NAuxPDA}(\log, \mathrm{poly})$ of BMMSTV11 Prop 3.3 evaluates any fixed finite monotone connective $f \in B$ directly by nondeterministically guessing a prime implicant $I$ of $f$ (from the fixed finite table of $B$) and checking each distinct argument in $I$ at most once (pushing the remaining arguments of $I$ onto the stack), keeping total recursive calls $\le |\varphi|$ and placing $\mathrm{CTL}\text{-}\mathrm{MC}(T, B) \in \mathrm{LOGCFL}$. For $C = BF$ and the $\mathrm{P}$-complete cases of $C = M$, standard bottom-up dynamic programming evaluates any fixed finite $f \in B$ directly on $W$ in polynomial time.

- **Lower bounds $\mathrm{CTL}\text{-}\mathrm{MC}(T, C) \le_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(T, B)$:** we add fresh atoms $p_0, p_1$ to $K$ with $\eta(p_0) = \emptyset$ and $\eta(p_1) = W$ to simulate constants $0, 1$, and replace every generator of $C$ by its **read-once** $B \cup \{p_0, p_1\}$-term from items 1–5 above. Since each argument occurs exactly once, a formula of size $|\varphi|$ expands to size at most $c_B \cdot |\varphi|$ in deterministic logspace.

Thus $\mathrm{CTL}\text{-}\mathrm{MC}(T, C) \le_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ holds for every $B$ with $[B \cup \{0, 1\}] = C$, and every upper bound proved for $C \in \{I, N, E, V, L, M, BF\}$ holds directly for every finite $B$ with $[B \cup \{0, 1\}] = C$. $\square$

*(Remark: This avoids any hidden exponential blowup from rewriting an arbitrary non-read-once $f \in B \subseteq M$ in terms of $\{\land, \lor\}$! For $I, N, E, V, L$ every $f \in B$ is literally read-once over the standard generators; for $M$ with $T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$ (dually $\{\mathrm{AX}, \mathrm{AG}\}$), the `NAuxPDA` evaluates any fixed monotone $f \in B$ directly by guessing a prime implicant of $f$ and verifying each variable in that implicant once, preserving $\mathrm{NAuxPDA}(\log, \mathrm{poly}) = \mathrm{LOGCFL}$! For $BF$ and the $\mathrm{P}$-complete cases of $M$, standard bottom-up dynamic programming evaluates any fixed $f \in B$ in $\mathrm{P}$.)*

---

## 3. Theorem 2 — Clones $BF$, $M$, and $L$

**Theorem 2.** *For every nonempty $T \subseteq \mathcal{O}$:*
1. *$C = BF$: $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is $\mathrm{P}$-complete (BMMSTV11, `thm1`).*
2. *$C = M$: $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is $\mathrm{LOGCFL}$-complete if $T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$ or $T \subseteq \{\mathrm{AX}, \mathrm{AG}\}$, and $\mathrm{P}$-complete otherwise (BMMSTV11, `thm2`; upper bound for arbitrary finite monotone $B$ via prime-implicant guessing in the `NAuxPDA`, as noted above).*
3. *$C = L$: $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is $\mathrm{P}$-complete whenever $T \cap \{\mathrm{EU}, \mathrm{AR}, \mathrm{ER}, \mathrm{AU}, \mathrm{EG}, \mathrm{AF}, \mathrm{EX}, \mathrm{AX}\} \neq \emptyset$. For the remaining $3$ sets $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$, all three are $\equiv_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, which is $\mathrm{AC}^1$-hard and in $\mathrm{P}$ (open).*

*Proof.*
Parts 1–2 follow from Theorem 1 and BMMSTV11 (`thm1`, `thm2`). For Part 3:
- Membership in $\mathrm{P}$ holds for all `CTL` (Clarke–Emerson–Sistla 1986).
- By KMM15, $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EU}\})$ is $\mathrm{P}$-complete (`thm:EU`), and $\mathrm{CTL}\text{-}\mathrm{MC}(\{O, \oplus\})$ is $\mathrm{P}$-complete for $O \in \{\mathrm{ER}, \mathrm{EG}, \mathrm{EX}\}$ (`ER-fingerprint`(1), `EG-fingerprint`(1), `EX-fingerprint`(1)). By duality (since $\overline{\oplus} = \oplus$ and $\overline{\mathrm{P}} = \mathrm{P}$), the same holds for $O \in \{\mathrm{AR}, \mathrm{AU}, \mathrm{AF}, \mathrm{AX}\}$. Together with Theorem 1, this settles all $1{,}023 - 3 = 1{,}020$ sets $T$ meeting $\{\mathrm{EU}, \mathrm{AR}, \mathrm{ER}, \mathrm{AU}, \mathrm{EG}, \mathrm{AF}, \mathrm{EX}, \mathrm{AX}\}$.
- For $T \subseteq \{\mathrm{EF}, \mathrm{AG}\}$, the identity $\mathrm{AG}\alpha \equiv 1 \oplus \mathrm{EF}(1 \oplus \alpha)$ (and its dual $\mathrm{EF}\alpha \equiv 1 \oplus \mathrm{AG}(1 \oplus \alpha)$) gives linear-size logspace reductions between $\{\mathrm{EF}, \mathrm{AG}\}$, $\{\mathrm{EF}\}$, and $\{\mathrm{AG}\}$ over $L = [\{\oplus, 0, 1\}]$. By KMM15 (`EF-fingerprint`(2)), $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ is $\mathrm{AC}^1$-hard. $\square$

---

## 4. Theorem 3 — Complete Classification for Clone $N$ (All $1{,}023$ Nonempty $T$)

**Lemma 3.1 (Exact 25-Element Monoid of $\{\mathrm{EF}, \mathrm{AG}, \mathrm{AF}, \mathrm{EG}\}$).**
*Write $F = \mathrm{EF}$, $G = \mathrm{AG}$, $f = \mathrm{AF}$, $g = \mathrm{EG}$ as unary operators on subsets $S \subseteq W$ of arbitrary finite total Kripke structures $K = (W, R, \eta)$. The following $20$ length-decreasing rewrite rules ($10$ dual pairs under $F \leftrightarrow G$, $f \leftrightarrow g$) hold semantically on every finite total Kripke structure:*

| # | Rule | Dual Rule |
| :---: | :--- | :--- |
| 1 | $FF = F$ | $GG = G$ |
| 2 | $Ff = F$ | $Gg = G$ |
| 3 | $fF = F$ | $gG = G$ |
| 4 | $ff = f$ | $gg = g$ |
| 5 | $FgF = gF$ | $GfG = fG$ |
| 6 | $fGF = GF$ | $gFG = FG$ |
| 7 | $fGf = Gf$ | $gFg = Fg$ |
| 8 | $fgF = gF$ | $gfG = fG$ |
| 9 | $fgf = gf$ | $gfg = fg$ |
| 10 | $FGFG = FG$ | $GFGF = GF$ |

*Moreover, this string rewriting system is terminating and confluent, and reduces every word in $\{F, G, f, g\}^*$ to a unique normal form in the following $25$-element set (maximum length $5$):*
$$\mathcal{M}_{25} = \{\varepsilon, F, G, f, g, FG, Fg, GF, Gf, fG, fg, gF, gf, FGF, FGf, Fgf, GFG, GFg, Gfg, FGFg, FGfg, GFGf, GFgf, FGFgf, GFGfg\}.$$
*(All $25$ elements induce pairwise distinct operators on finite total Kripke structures, verified in `verify.py`.)*

*Proof.*
By duality ($\neg F(\neg S) = G(S)$, $\neg f(\neg S) = g(S)$), it suffices to prove the left-hand column of rules 1–10. Note the basic inclusions $G(S) \subseteq g(S) \subseteq S \subseteq f(S) \subseteq F(S)$ (using totality for $G \subseteq g$ and $f \subseteq F$) and monotonicity of all four operators.

1. $FF = F$: $R^*$ is reflexive and transitive.
2. $Ff = F$: $S \subseteq f(S)$ gives $F(S) \subseteq F(f(S))$; totality gives $f(S) \subseteq F(S)$, so $F(f(S)) \subseteq FF(S) = F(S)$.
3. $fF = F$: $F(S) \subseteq f(F(S))$; totality gives $f(F(S)) \subseteq FF(S) = F(S)$.
4. $ff = f$: $f(S) \subseteq ff(S)$; conversely, if every $\pi \in \Pi(w)$ hits some $u \in f(S)$, the suffix of $\pi$ from $u$ hits $S$, so $w \in f(S)$.
5. $FgF = gF$: $gF \subseteq FgF$. Conversely, if $w \in F(g(F(S)))$, take a finite path $w = v_0 \to \dots \to v_k = u$ with $u \in g(F(S))$, and append an infinite path $\rho \in \Pi(u)$ staying inside $F(S)$. Every $v_i$ ($i < k$) reaches $u \in F(S)$, hence $v_i \in F(S)$ by transitivity of $R^*$. Thus $v_0 \cdots v_{k-1} \rho$ witnesses $w \in g(F(S))$.
6. $fGF = GF$: $GF \subseteq fGF$. Conversely, let $w \in f(G(F(S)))$ and let $x \in R^*(w)$. By totality, extend a finite path $w \to^* x$ by any infinite path $\rho \in \Pi(x)$ to obtain $\pi \in \Pi(w)$. Since $w \in f(G(F(S)))$, $\pi$ hits some $u \in G(F(S))$. If $u$ lies on $w \to^* x$, then $x \in R^*(u) \subseteq F(S)$; if $u$ lies on $\rho$, then $x \to^* u \in F(S)$, so $x \in F(S)$. Hence $R^*(w) \subseteq F(S)$, i.e., $w \in G(F(S))$.
7. $fGf = Gf$: $Gf \subseteq fGf$. Conversely, let $w \in f(G(f(S)))$, let $x \in R^*(w)$, and let $\rho \in \Pi(x)$ be arbitrary. Form $\pi = (w \to^* x) \cdot \rho \in \Pi(w)$; it hits some $u \in G(f(S))$. If $u$ is on $w \to^* x$, then $x \in R^*(u) \subseteq f(S)$, so $\rho$ hits $S$; if $u$ is on $\rho$, then $u \in f(S)$, so the suffix of $\rho$ from $u$ hits $S$. Thus $x \in f(S)$ for all $x \in R^*(w)$, i.e., $w \in G(f(S))$.
8. $fgF = gF$: By Rules 5 and 3, $fgF = fFgF = FgF = gF$.
9. $fgf = gf$: $gf \subseteq fgf$. Conversely, suppose $w \in f(g(f(S)))$ and suppose for contradiction $w \notin g(f(S))$. Note $w \in f(S)$: otherwise some $\sigma \in \Pi(w)$ avoids $S$, so no vertex on $\sigma$ belongs to $f(S) \supseteq g(f(S))$, contradicting $w \in f(g(f(S)))$. By totality, pick any $\pi \in \Pi(w)$; since $w \in f(g(f(S))) \setminus g(f(S))$, let $k \ge 1$ be the least index with $\pi[k] \in g(f(S))$. The prefix $\pi[0..k-1]$ cannot lie wholly in $f(S)$ (else appending an infinite $f(S)$-path from $\pi[k]$ would witness $w \in g(f(S))$). Choose $i \in \{1, \dots, k-1\}$ with $\pi[i] \notin f(S)$ (note $i \neq 0$ since $w \in f(S)$). Then $\pi[i]$ has an infinite path $\sigma$ avoiding $S$, hence avoiding $f(S) \supseteq g(f(S))$. Concatenating $\pi[0..i-1]$ (which avoids $g(f(S))$ by minimality of $k$) with $\sigma$ gives an infinite path from $w$ avoiding $g(f(S))$, contradiction.
10. $FGFG = FG$: Since $G(X) \subseteq X \subseteq F(X)$, we have $FG = FGG \subseteq FGFG$ and $FGFG \subseteq FFFG = FG$.

Every rule strictly decreases word length, so the rewriting system is terminating. Local confluence (all critical pairs joinable) holds — verified exhaustively in `verify.py` — so by Newman's lemma the system is confluent. Closure of $\mathcal{M}_{25}$ under left and right multiplication by $\{F, G, f, g\}$ (also verified exhaustively in `verify.py`) guarantees every word reduces to a unique element of $\mathcal{M}_{25}$. $\square$

**Theorem 3.** *For $C = N$ and every nonempty $T \subseteq \mathcal{O}$:*
- *If $T \subseteq \{\mathrm{EF}, \mathrm{AG}, \mathrm{EG}, \mathrm{AF}\}$ ($15$ sets), $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is $\mathrm{NL}$-complete.*
- *Otherwise ($1{,}008$ sets), $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is $\mathrm{P}$-complete.*

*Proof.*
- If $T$ meets $\{\mathrm{EU}, \mathrm{AR}, \mathrm{ER}, \mathrm{AU}, \mathrm{EX}, \mathrm{AX}\}$, $\mathrm{P}$-hardness follows from KMM15 (`thm:EU`, `ER-fingerprint`(1), `EX-fingerprint`(1)) and duality (since $\overline{N} = N$ and $\mathrm{P} = \mathrm{coP}$); upper bound is $\mathrm{P}$.
- If $\emptyset \neq T \subseteq \{\mathrm{EF}, \mathrm{AG}, \mathrm{EG}, \mathrm{AF}\}$, $\mathrm{NL}$-hardness follows from KMM15 (`EF-fingerprint`(4), `EG-fingerprint`(2)) and duality. For membership in $\mathrm{NL}$: every formula $\varphi$ over $T \cup \{\neg, 0, 1\}$ is a unary prefix of temporal operators and $\neg$ applied to an atom $p$ or constant $0, 1$. Pushing all negations inward to the leaf in deterministic logspace (counting parity of $\neg$ and flipping each operator to its dual when parity is odd) yields an equivalent formula $O_1 \cdots O_r \ell$ with $O_i \in \{F, G, f, g\}$ and $\ell \in \{p, \neg p, 0, 1\}$. Feeding $O_1 \cdots O_r$ into the fixed $25$-state finite automaton of Lemma 3.1 reduces the prefix in deterministic logspace to a word $w \in \mathcal{M}_{25}$ of length $\le 5$. Since each of $F, G, f, g$ is computable in $\mathrm{NL}$ given an $\mathrm{NL}$ oracle for its argument (using $\mathrm{NL} = \mathrm{coNL}$ for $G, f$, Immerman 1988 / Szelepcsényi 1988), and $\mathrm{NL}^{\mathrm{NL}} = \mathrm{NL}$ with constant depth $\le 5$, evaluating $w(\ell)$ at $w_0$ lies in $\mathrm{NL}$. $\square$

---

## 5. Theorem 4 — Complete Classification for Clones $E$ and $V$ (All $1{,}023$ Nonempty $T$ Each)

By duality ($\overline{E} = V$), it suffices to classify $C = E = [\{\land, 0, 1\}]$.

### 5.1. $\mathrm{P}$-Complete Cases ($1{,}000$ sets)

**Proposition 4.1.** *$\mathrm{CTL}\text{-}\mathrm{MC}(T, E)$ is $\mathrm{P}$-complete whenever $T$ contains any of the $14$ minimal triggers:*
$$\{\mathrm{EU}\},\ \{\mathrm{AR}\},\ \{\mathrm{AU}\},\ \{\mathrm{EX},\mathrm{AX}\},\ \{\mathrm{ER},\mathrm{AX}\},\ \{\mathrm{EF},\mathrm{AX}\},\ \{\mathrm{EG},\mathrm{EX}\},\ \{\mathrm{ER},\mathrm{EX}\},\ \{\mathrm{AG},\mathrm{EX}\},\ \{\mathrm{AF},\mathrm{EX}\},\ \{\mathrm{AF},\mathrm{ER}\},\ \{\mathrm{AF},\mathrm{EF}\},\ \{\mathrm{AF},\mathrm{EG}\},\ \{\mathrm{EG},\mathrm{AX}\}.$$

*Proof.* Upper bound is $\mathrm{P}$. For $\mathrm{P}$-hardness (all by logspace reduction from the $\mathrm{P}$-complete monotone alternating circuit value problem $\mathrm{MCVP}$ on layered circuits with input layer $L_0$ and layers $L_1, \dots, L_d$ of fan-in-$2$ $\land$-gates and $\lor$-gates reading exclusively from $L_{k-1}$; output gate $g^* \in L_d$, gate value $\mathrm{val}(x) \in \{0, 1\}$):

- **Prior / $I$-subsumed ($11$ triggers):**
  - $\{\mathrm{EU}\}, \{\mathrm{AR}\}$: KMM15 `thm:EU` + duality.
  - $\{\mathrm{AU}\}$: dual of $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{ER}, \lor\})$ (KMM15 `ER-fingerprint`(1)).
  - $\{\mathrm{EX}, \mathrm{AX}\}, \{\mathrm{ER}, \mathrm{AX}\}, \{\mathrm{EF}, \mathrm{AX}\}, \{\mathrm{ER}, \mathrm{EX}\}, \{\mathrm{AG}, \mathrm{EX}\}, \{\mathrm{AF}, \mathrm{EX}\}, \{\mathrm{AF}, \mathrm{ER}\}, \{\mathrm{EG}, \mathrm{AX}\}$: all proved $\mathrm{P}$-hard already for $C = I$ in Proposition 5.1 below!

- **Trigger $\{\mathrm{EG}, \mathrm{EX}\}$ (uses only $\land$, no constants):**
  Add two color atoms $q_0, q_1$ and input atom $p$. For $v \in L_0$, add self-loop $(v, v)$, label $v$ with $q_0$, and with $p$ iff $\mathrm{val}(v) = 1$. For $k = 1, \dots, d$, let $c = k \bmod 2$ and label every node constructed at layer $k$ with $q_c$ (and not $q_{1-c}$):
  - For each $\land$-gate $u \in L_k$ with inputs $v_1, v_2 \in L_{k-1}$, create two nodes $u_1, u_2$ (identify $u := u_1$) with $R(u_1) = \{u_2, v_1\}$ and $R(u_2) = \{u_1, v_2\}$.
  - For each $\lor$-gate $w \in L_k$ with inputs $z_1, z_2 \in L_{k-1}$, set $R(w) = \{w, z_1, z_2\}$.
  Define $\varphi_0 = p$ and $\varphi_k = \mathrm{EG}(q_{k \bmod 2} \land \mathrm{EX}(q_{1 - (k \bmod 2)} \land \varphi_{k-1}))$.
  *Correctness (induction on $k$):* Base $k = 0$ is immediate. For $k \ge 1$ ($c = k \bmod 2$), no node at layer $k$ satisfies $q_{1-c}$ and no node at layer $k-1$ satisfies $q_c$. Thus for any $u_1, u_2$ of an $\land$-gate $u \in L_k$, $u_i \models \mathrm{EX}(q_{1-c} \land \varphi_{k-1}) \iff v_i \models \varphi_{k-1} \iff \mathrm{val}(v_i) = 1$, and the only infinite $q_c$-path from $u_1$ is $(u_1 u_2)^\omega$; hence $u_1 \models \varphi_k \iff \mathrm{val}(v_1) = \mathrm{val}(v_2) = 1$. For an $\lor$-gate $w \in L_k$, the only infinite $q_c$-path is $w^\omega$, and $w \models \mathrm{EX}(q_{1-c} \land \varphi_{k-1}) \iff \mathrm{val}(z_1) = 1 \lor \mathrm{val}(z_2) = 1$. Clearly $|K| = O(|C|)$, $|\varphi_d| = O(d)$, logspace-constructible.

- **Trigger $\{\mathrm{AF}, \mathrm{EF}\}$ (uses only $\land$, no constants):**
  Add a dead sink $d$ with $R(d) = \{d\}$ (carrying no atoms), atoms $p$, $a_1, \dots, a_d$, and $q_0, \dots, q_{d-1}$. For $v \in L_0$, set $R(v) = \{d\}$, label $v$ with $q_0$, and with $p$ iff $\mathrm{val}(v) = 1$. For $k = 1, \dots, d$:
  - For each $\land$-gate $u \in L_k$ with inputs $v_1, v_2 \in L_{k-1}$, create $u_1, u_2$ with $R(u) = \{u_1, u_2\}$, $R(u_1) = \{v_1, d\}$, $R(u_2) = \{v_2, d\}$; label $u_1, u_2$ with $a_k$ (not $u$) and label $u$ with $q_k$ (if $k < d$).
  - For each $\lor$-gate $w \in L_k$ with inputs $z_1, z_2 \in L_{k-1}$, set $R(w) = \{z_1, z_2, d\}$; label $w$ with $a_k$, and with $q_k$ (if $k < d$).
  Define $\varphi_0 = p$ and $\varphi_k = \mathrm{AF}(a_k \land \mathrm{EF}(q_{k-1} \land \varphi_{k-1}))$.
  *Correctness (induction on $k$):* Note $q_{k-1}$ labels *exclusively* gate-output nodes of $L_{k-1}$ (not $u_1, u_2$ of $L_{k-1}$, not any lower or higher layer, not $d$), and $a_k$ labels *exclusively* $\{u_1, u_2, w\}$ at layer $k$. Thus for any $u_1$ (resp. $w$) at $L_k$, the unique $q_{k-1}$-states reachable from $u_1$ (resp. $w$) are $\{v_1\}$ (resp. $\{z_1, z_2\}$). Moreover, since $d$ lacks $a_k$ and self-loops, for any state $x$ with $d \in R(x)$, $x \models \varphi_k \iff x \models a_k \land \mathrm{EF}(q_{k-1} \land \varphi_{k-1})$. Hence:
  - $u_i \models \varphi_k \iff v_i \models \varphi_{k-1} \iff \mathrm{val}(v_i) = 1$, and since $u \notin a_k$, $u \models \varphi_k \iff (u_1 \models \varphi_k \land u_2 \models \varphi_k) \iff \mathrm{val}(u) = 1$;
  - $w \models \varphi_k \iff (z_1 \models \varphi_{k-1} \lor z_2 \models \varphi_{k-1}) \iff \mathrm{val}(w) = 1$.

- **Trigger $\{\mathrm{AF}, \mathrm{EG}\}$ (by duality, we prove $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EG}, \mathrm{AF}\}, \{\lor\})$ is $\mathrm{P}$-hard, no constants):**
  Add atoms $p$ and $a_1, \dots, a_d$. For $v \in L_0$, set $R(v) = \{v\}$ and label $v$ with $p$ iff $\mathrm{val}(v) = 1$. For $k = 1, \dots, d$: for each $\land$-gate $u \in L_k$ (inputs $v_1, v_2 \in L_{k-1}$), set $R(u) = \{v_1, v_2\}$ (no $a_k$); for each $\lor$-gate $w \in L_k$ (inputs $z_1, z_2 \in L_{k-1}$), set $R(w) = \{z_1, z_2\}$ and label $w$ with $a_k$. Define $\varphi_0 = p$ and $\varphi_k = \mathrm{AF}(\mathrm{EG}(a_k \lor \varphi_{k-1}))$.
  *Correctness (induction on $m = 0, \dots, d$):* Claim: (i) for all $0 \le j \le m$ and $x \in L_j$, $\mathrm{val}(x) = 1 \implies x \models \mathrm{EG}(\varphi_m)$ (hence $x \models \varphi_m$); (ii) for all $j \ge 0$ and $x \in L_j$, $\mathrm{val}(x) = 0 \implies x \not\models \varphi_m$.
  - Base $m = 0$: immediate since every $x \in L_0$ self-loops and no $x \in L_j$ ($j \ge 1$) has $p$.
  - Step $m \to m + 1$:
    - *(i)* If $j \le m$ and $\mathrm{val}(x) = 1$, IH(i) gives $x \models \mathrm{EG}(\varphi_m)$, so $x \models \mathrm{EG}(a_{m+1} \lor \varphi_m) \subseteq \mathrm{EG}(\varphi_{m+1})$. If $j = m+1$ and $x$ is an $\lor$-gate ($x \in a_{m+1}$) with $\mathrm{val}(x) = 1$, some child $z \in L_m$ has $\mathrm{val}(z) = 1$, so $z \models \mathrm{EG}(\varphi_m)$; prepending $x$ gives $x \models \mathrm{EG}(a_{m+1} \lor \varphi_m) \subseteq \mathrm{EG}(\varphi_{m+1})$. If $j = m+1$ and $x$ is an $\land$-gate with $\mathrm{val}(x) = 1$, both children $v_1, v_2 \in L_m$ have $\mathrm{val} = 1$, so $v_1, v_2 \models \mathrm{EG}(\varphi_m) \subseteq \mathrm{EG}(a_{m+1} \lor \varphi_m) \subseteq \mathrm{EG}(\varphi_{m+1})$, yielding $x \models \mathrm{AF}(\mathrm{EG}(a_{m+1} \lor \varphi_m)) = \varphi_{m+1}$, and the edge $x \to v_1$ witnesses $x \models \mathrm{EG}(\varphi_{m+1})$.
    - *(ii)* First note that for *every* $x \in L_j$ ($j \ge 0$) with $\mathrm{val}(x) = 0$, we have $x \not\models \mathrm{EG}(a_{m+1} \lor \varphi_m)$: by IH(ii), $x \not\models \varphi_m$; if $x \notin a_{m+1}$ then $x \not\models a_{m+1} \lor \varphi_m$; if $x \in a_{m+1}$, then $x$ is an $\lor$-gate at $L_{m+1}$ with $\mathrm{val}(x) = 0$, so both children $z_1, z_2 \in L_m$ have $\mathrm{val}(z_i) = 0$ and lack $a_{m+1}$, hence $z_1, z_2 \not\models a_{m+1} \lor \varphi_m$ and $x \not\models \mathrm{EG}(a_{m+1} \lor \varphi_m)$. Now any $x \in L_j$ with $\mathrm{val}(x) = 0$ initiates an infinite path $x = y_j \to y_{j-1} \to \dots \to y_0 \to y_0 \to \cdots$ all of whose states satisfy $\mathrm{val}(y_t) = 0$, hence fail $\mathrm{EG}(a_{m+1} \lor \varphi_m)$. Thus $x \not\models \varphi_{m+1}$.

  Taking $m = d$ gives $g^* \models \varphi_d \iff \mathrm{val}(g^*) = 1$. $\square$

### 5.2. $\mathrm{NL}$-Complete Cases ($9$ sets)

**Proposition 4.2.** *$\mathrm{CTL}\text{-}\mathrm{MC}(T, E)$ is $\mathrm{NL}$-complete for:*
1. *$\emptyset \neq T \subseteq \{\mathrm{AG}, \mathrm{EG}\}$ ($3$ sets);*
2. *$T \in \{\{\mathrm{AX}\}, \{\mathrm{AG}, \mathrm{AX}\}\}$ ($2$ sets);*
3. *$T \in \{\{\mathrm{AF}\}, \{\mathrm{AF}, \mathrm{AG}\}, \{\mathrm{AF}, \mathrm{AX}\}, \{\mathrm{AF}, \mathrm{AG}, \mathrm{AX}\}\}$ ($4$ sets).*

*Proof.*
$\mathrm{NL}$-hardness follows in every case from KMM15 (`EF-fingerprint`(4), `EG-fingerprint`(2), `EX-fingerprint`(3)) and duality. We prove $\mathrm{NL}$ membership:

1. **$\emptyset \neq T \subseteq \{\mathrm{AG}, \mathrm{EG}\}$:** Use the exact equivalences $\mathrm{AG}(\alpha \land \beta) \equiv \mathrm{AG}\alpha \land \mathrm{AG}\beta$, $\mathrm{AG}\mathrm{AG}\alpha \equiv \mathrm{AG}\alpha$, $\mathrm{AG}\mathrm{EG}\alpha \equiv \mathrm{AG}\alpha$, $\mathrm{EG}(\alpha \land \mathrm{EG}\beta) \equiv \mathrm{EG}(\alpha \land \beta)$, and $\mathrm{EG}(\alpha \land \mathrm{AG}\beta) \equiv \mathrm{EG}\alpha \land \mathrm{AG}\beta$. (For the last: $\mathrm{EG}(\alpha \land \mathrm{AG}\beta) \subseteq \mathrm{EG}\alpha \land \mathrm{AG}\beta$ is immediate; conversely, along any infinite $\alpha$-path starting at $w \models \mathrm{AG}\beta$, every state lies in $R^*(w)$ and hence satisfies $\mathrm{AG}\beta$. For $\mathrm{AG}\mathrm{EG}\alpha \equiv \mathrm{AG}\alpha$: $\mathrm{AG}\mathrm{EG}\alpha \subseteq \mathrm{AG}\alpha$ since $\mathrm{EG}\alpha \subseteq \alpha$; conversely, $\mathrm{AG}\alpha = \mathrm{AG}\mathrm{AG}\alpha \subseteq \mathrm{AG}\mathrm{EG}\alpha$ by totality.) Thus every formula normalizes in deterministic logspace (by pointer traversal tracking whether an $\mathrm{AG}$ or $\mathrm{EG}$ lies above each leaf) to a conjunction of atoms/$0$/$1$, $\mathrm{AG}(p)$ ($\mathrm{coNL} = \mathrm{NL}$), and $\mathrm{EG}(\beta)$ for propositional conjunctions $\beta$ (guess a lasso of length $\le |W|$ inside $\beta$, in $\mathrm{NL}$). Checking the conjuncts sequentially lies in $\mathrm{NL}$.

2. **$T \subseteq \{\mathrm{AG}, \mathrm{AX}\}$:** Both $\mathrm{AG}$ and $\mathrm{AX}$ distribute over $\land$ ($\mathrm{AG}(\alpha \land \beta) \equiv \mathrm{AG}\alpha \land \mathrm{AG}\beta$, $\mathrm{AX}(\alpha \land \beta) \equiv \mathrm{AX}\alpha \land \mathrm{AX}\beta$). Moreover, $\mathrm{AG}\mathrm{AG} = \mathrm{AG}$ and $\mathrm{AG}\mathrm{AX}^k = \mathrm{AX}^k\mathrm{AG}$ for every $k \ge 0$ (both assert that every state reachable by a walk of length $\ge k$ satisfies the argument: if $u \to^* v \to^k w$ then rearranging the walk length $\ge k$ yields $u \to^k y \to^* w$). Thus every formula normalizes in deterministic logspace to a conjunction of atoms/$0$/$1$, $\mathrm{AX}^k(p)$, and $\mathrm{AX}^k\mathrm{AG}(p)$ ($k \le |\varphi|$). Each conjunct is in $\mathrm{coNL} = \mathrm{NL}$ (guess a walk of length $k$ [resp. $\ge k$] ending at a state failing $p$), so checking all conjuncts sequentially lies in $\mathrm{NL}$.

3. **$T \subseteq \{\mathrm{AF}, \mathrm{AG}, \mathrm{AX}\}$:** By duality ($\overline{E} = V$, $\mathrm{NL} = \mathrm{coNL}$), it suffices to prove $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EG}, \mathrm{EF}, \mathrm{EX}\}, \{\lor, 0, 1\}) \in \mathrm{NL}$.
   Using the exact equivalences $\mathrm{EF}(\alpha \lor \beta) \equiv \mathrm{EF}\alpha \lor \mathrm{EF}\beta$, $\mathrm{EX}(\alpha \lor \beta) \equiv \mathrm{EX}\alpha \lor \mathrm{EX}\beta$, $\mathrm{EF}\mathrm{EF}\alpha \equiv \mathrm{EF}\alpha$, $\mathrm{EX}\mathrm{EF}\alpha \equiv \mathrm{EF}\mathrm{EX}\alpha$, and $\mathrm{EF}\mathrm{EX}^k\mathrm{EF}\alpha \equiv \mathrm{EF}\mathrm{EX}^k\alpha$ (for any $k \ge 0$, both say there exists a walk of length $\ge k$ to $\alpha$), any $\{\mathrm{EG}, \mathrm{EF}, \mathrm{EX}, \lor, 0, 1\}$-formula $\psi$ is semantically a disjunction $\psi \equiv S \lor B \lor G_{\mathrm{atom}} \lor G_{\mathrm{EG}}$ where:
   - $S$ is a disjunction of leaves $\ell \in \mathrm{AP} \cup \{0, 1\}$ and $\mathrm{EX}^k(\ell)$ ($k \ge 1$);
   - $B$ is a disjunction of $\mathrm{EX}^k(\mathrm{EG}\beta)$ ($k \ge 0$);
   - $G_{\mathrm{atom}}$ is a disjunction of $\mathrm{EF}(\mathrm{EX}^k(\ell))$ ($k \ge 0$);
   - $G_{\mathrm{EG}}$ is a disjunction of $\mathrm{EF}(\mathrm{EX}^k(\mathrm{EG}\eta))$ ($k \ge 0$).

   Notice that every disjunct $\mathrm{EX}^k(\mathrm{EG}\beta)$ of $B$ is a **survival set** ($u \models \mathrm{EX}^k(\mathrm{EG}\beta) \implies \exists u' \in R(u)\, u' \models \mathrm{EX}^k(\mathrm{EG}\beta)$, because extending a $k$-step path $u = y_0 \to \dots \to y_k \in \mathrm{EG}\beta$ by one step $y_{k+1} \in R(y_k) \cap \mathrm{EG}\beta$ witnesses $y_1 \models \mathrm{EX}^k(\mathrm{EG}\beta)$), so $B \subseteq \mathrm{EG}(B)$. Consequently, every disjunct $\mathrm{EF}(\mathrm{EX}^k(\mathrm{EG}\eta))$ of $G_{\mathrm{EG}}$ satisfies $G_{\mathrm{EG}} = \mathrm{EF}(G_{\mathrm{EG}})$, and $G_{\mathrm{atom}}$ is downward-closed ($u \to v \land v \in G_{\mathrm{atom}} \implies u \in G_{\mathrm{atom}}$).

   **Claim 4.2a.** *Write $\mathrm{cyc}(v)$ iff $v \to^+ v$. For every $s \in W$, $K, s \models \mathrm{EG}(\psi)$ iff at least one of the following $6$ conditions holds:*
   1. $s \models \mathrm{EG}(S)$;
   2. $s \models S\,\mathrm{EU}\,B$;
   3. $s \models G_{\mathrm{EG}}$;
   4. $\exists v \in R^*(s): v \models G_{\mathrm{atom}} \land \mathrm{cyc}(v)$;
   5. $\exists v \in R^*(s)\,\exists u \in R(v): v \models G_{\mathrm{atom}} \land u \models \mathrm{EG}(S)$;
   6. $\exists v \in R^*(s)\,\exists u \in R(v): v \models G_{\mathrm{atom}} \land u \models S\,\mathrm{EU}\,B$.

   *Proof of Claim 4.2a.*
   *($\Leftarrow$)* (1) Immediate. (2) Take a finite $S$-path $s = v_0 \to \dots \to v_{m-1}$ to $v_m \models \mathrm{EX}^k(\mathrm{EG}\beta)$; since $\mathrm{EX}^k(\mathrm{EG}\beta)$ is a survival set, $v_m$ extends to an infinite path in $B \subseteq \psi$. (3) If $s \to^* w \to^k z \in \mathrm{EG}\eta$, extend from $z$ along an infinite path in $\mathrm{EG}\eta$; every state on $s \to^* w$ satisfies $\mathrm{EF}(\mathrm{EX}^k(\mathrm{EG}\eta)) \subseteq G_{\mathrm{EG}} \subseteq \psi$, and every state from $w$ onward satisfies $\mathrm{EX}^k(\mathrm{EG}\eta) \subseteq \mathrm{EF}(\mathrm{EX}^k(\mathrm{EG}\eta)) \subseteq \psi$. (4) Along $s \to^* v$ followed by repeating the cycle $v \to^+ v$, every state reaches $v \models G_{\mathrm{atom}}$ and hence satisfies $G_{\mathrm{atom}} \subseteq \psi$. (5)–(6) Every state on $s \to^* v$ reaches $v \models G_{\mathrm{atom}}$ and hence satisfies $G_{\mathrm{atom}} \subseteq \psi$, and the tail from $u$ satisfies $\mathrm{EG}(S)$ or $S\,\mathrm{EU}\,B \subseteq \mathrm{EG}(S \lor B) \subseteq \mathrm{EG}(\psi)$.

   *($\Rightarrow$)* Let $\pi \in \Pi(s)$ satisfy $\psi$ at every position. If some $\pi[j] \models G_{\mathrm{EG}}$, then since $G_{\mathrm{EG}}$ is downward-closed, $s = \pi[0] \models G_{\mathrm{EG}}$, giving (3). Otherwise $\pi$ stays in $S \lor B \lor G_{\mathrm{atom}}$. If $\pi$ visits $G_{\mathrm{atom}}$ infinitely often, finiteness of $W$ yields a repeated vertex $v \in G_{\mathrm{atom}}$ with $\mathrm{cyc}(v)$, giving (4). Otherwise let $j \ge -1$ be the last index with $\pi[j] \models G_{\mathrm{atom}}$ ($j = -1$ if none). Then the suffix $\pi[j+1..]$ stays in $S \lor B$ forever; either it stays in $S$ forever ($\mathrm{EG}(S)$) or hits a least index $m \ge j+1$ with $\pi[m] \models B$ ($S\,\mathrm{EU}\,B$). If $j = -1$ this yields (1) or (2); if $j \ge 0$, setting $v = \pi[j]$ and $u = \pi[j+1]$ yields (5) or (6).

   **$\mathrm{NL}$ algorithm.** A single branch of $\psi$ (walking downward from a formula pointer `ptr` through $\lor, \mathrm{EF}, \mathrm{EX}$ while maintaining a counter $k \le |\varphi|$ of $\mathrm{EX}$ operators seen and a $1$-bit flag `seen_EF`) is guessed in $O(\log |\varphi|)$ bits with zero recursion stack! Evaluating a single state $x$ against $S$ (resp. $G_{\mathrm{atom}}$) guesses a branch ending at a leaf $\ell$ with `seen_EF = 0` (resp. `1`) and guesses a walk of length $k$ (resp. a reachability path followed by a walk of length $k$) to a state satisfying $\ell$, using $O(\log(|W| + |\varphi|))$ space and no recursion. Checking `EG(S)` guesses a lasso of length $\le |W|$ checking $S$ at each vertex sequentially (reusing logspace). Checking `S EU B` guesses a path of length $\le |W|$ checking $S$ at each strict prefix vertex, then at the endpoint guesses a branch of $\psi$ with `seen_EF = 0` ending at some $\mathrm{EG}\beta$, guesses a $k$-step path to $u'$, and **tail-recurses** on $(u', \mathrm{EG}\beta)$. Cases (3)–(6) similarly perform at most one `G_atom`/`cyc`/`EG(S)` check (zero recursion, reusing logspace) followed by at most one **tail-recursive** call to $(u', \mathrm{EG}\beta)$ or $(u', \mathrm{EG}\eta)$! Thus the entire procedure executes in nondeterministic $O(\log(|W| + |\varphi|))$ space, placing $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EG}, \mathrm{EF}, \mathrm{EX}\}, \{\lor, 0, 1\})$ in $\mathrm{NL}$. $\square$

### 5.3. $\mathrm{LOGCFL}$-Complete Cases ($14$ sets)

**Proposition 4.3.** *$\mathrm{CTL}\text{-}\mathrm{MC}(T, E)$ is $\mathrm{LOGCFL}$-complete for the $14$ remaining sets:*
- *$T \in \{\{\mathrm{EX}\}, \{\mathrm{EX}, \mathrm{EF}\}\}$ ($2$ sets);*
- *$T \subseteq \{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}\}$ containing $\mathrm{EF}$ or $\mathrm{ER}$ ($12$ sets).*

*Proof.*
**Hardness:** $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EX}\}, E)$ and $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, E)$ are $\mathrm{LOGCFL}$-hard by BMMSTV11 `thm2` / KMM15 `EX-fingerprint`(2) & `EF-fingerprint`(3); $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{ER}\}, I)$ is $\mathrm{LOGCFL}$-hard by KMM15 `ER-fingerprint`(3).

**Membership:** For $T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$, membership follows from $E \subseteq M$ and BMMSTV11 `thm2`. Now let $T \subseteq \{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}\}$ and let $(K, w_0, \varphi)$ be an instance over $\{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}, \land, 0, 1\}$.

**Step 1 (Eliminating $\mathrm{AG}$ except $\mathrm{AG}(p)$ and $\mathrm{AG}\mathrm{EF}(\delta)$).**
Define the normalized formula $\mathrm{norm}(\varphi)$ by pushing $\mathrm{AG}$ downward using the exact equivalences:
$$\mathrm{AG}(0) \equiv 0,\quad \mathrm{AG}(1) \equiv 1,\quad \mathrm{AG}(\alpha \land \beta) \equiv \mathrm{AG}\alpha \land \mathrm{AG}\beta,\quad \mathrm{AG}\mathrm{AG}\alpha \equiv \mathrm{AG}\alpha,\quad \mathrm{AG}\mathrm{EG}\alpha \equiv \mathrm{AG}\alpha,\quad \mathrm{AG}(\alpha\,\mathrm{ER}\,\beta) \equiv \mathrm{AG}\beta.$$
(Proof of $\mathrm{AG}(\alpha\,\mathrm{ER}\,\beta) \equiv \mathrm{AG}\beta$: $\alpha\,\mathrm{ER}\,\beta \subseteq \beta$ gives $\mathrm{AG}(\alpha\,\mathrm{ER}\,\beta) \subseteq \mathrm{AG}\beta$; conversely, by totality, $\mathrm{AG}\beta \subseteq \mathrm{EG}\beta \subseteq \alpha\,\mathrm{ER}\,\beta$, so $\mathrm{AG}\beta = \mathrm{AG}\mathrm{AG}\beta \subseteq \mathrm{AG}(\alpha\,\mathrm{ER}\,\beta)$. Same for $\mathrm{AG}\mathrm{EG}\alpha \equiv \mathrm{AG}\alpha$ since $\mathrm{EG}\alpha = 0\,\mathrm{ER}\,\alpha$.) Thus in $\mathrm{norm}(\varphi)$ (linear size $|\mathrm{norm}(\varphi)| \le 2|\varphi|$, since structural induction gives $|\mathrm{norm}(\psi)| \le 2|\psi|$ and $|\mathrm{norm}(\mathrm{AG}\psi)| \le 2|\psi|$ for every subformula $\psi$, and computable in deterministic logspace by tracking a $1$-bit flag `in_AG` that resets inside $\mathrm{EF}$ and drops the left operand of $\mathrm{ER}$), every $\mathrm{AG}$-subformula has the form $\mathrm{AG}(p)$ ($p \in \mathrm{AP}$) or $\mathrm{AG}\mathrm{EF}(\delta)$.

**Step 2 (Phase 2 — Evaluation inside a single sink SCC $S$).**
A *sink SCC* of $K$ is a strongly connected component $S \subseteq W$ with no outgoing edge to $W \setminus S$. For any $s_0 \in W$, testing whether $s_0$ lies in a sink SCC is $\forall t \in W\,(s_0 \to^* t \implies t \to^* s_0) \in \mathrm{coNL} = \mathrm{NL}$. Crucially, for any sink SCC $S$ and any $u, v \in S$:
- $K, u \models \mathrm{AG}(p) \iff \forall w \in R^*(s_0)\, (K, w \models p)$ (constant on $S$, in $\mathrm{coNL} = \mathrm{NL}$);
- $K, u \models \mathrm{AG}\mathrm{EF}(\delta) \iff \exists u' \in R^*(s_0)\, (K, u' \models \delta)$ (constant on $S$!).

For any normalized $\theta$, define its purely propositional step-$1$ formula $\mathrm{at}_S(\theta)$ by:
$$\mathrm{at}_S(\ell) = \ell\ (\ell \in \mathrm{AP}\cup\{0,1\}),\quad \mathrm{at}_S(\mathrm{AG}(p)) = \mathrm{at}_S(\mathrm{AG}\mathrm{EF}(\delta)) = \mathrm{at}_S(\mathrm{EF}\alpha) = 1,$$
$$\mathrm{at}_S(\alpha \land \beta) = \mathrm{at}_S(\alpha) \land \mathrm{at}_S(\beta),\quad \mathrm{at}_S(\mathrm{EG}\alpha) = \mathrm{at}_S(\alpha),\quad \mathrm{at}_S(\alpha\,\mathrm{ER}\,\beta) = \mathrm{at}_S(\beta).$$

**Claim 4.3a (Finite-prefix closure inside a sink SCC).** *For any sink SCC $S$, any finite path $v_0 \to v_1 \to \dots \to v_k$ in $S$, and any normalized $\theta$: if $K, v_k \models \theta$ and $K, v_i \models \mathrm{at}_S(\theta)$ for all $0 \le i < k$, then $K, v_i \models \theta$ for all $0 \le i \le k$.*

*Proof.* By structural induction on $\theta$. Cases $\ell \in \mathrm{AP}\cup\{0,1\}$ and $\alpha \land \beta$ are immediate. For $\mathrm{AG}(p)$ and $\mathrm{AG}\mathrm{EF}(\delta)$, truth is constant on $S$, so $v_k \models \theta \implies v_i \models \theta$. For $\mathrm{EF}\alpha$, $v_i \to^* v_k \models \mathrm{EF}\alpha \implies v_i \models \mathrm{EF}\alpha$. For $\mathrm{EG}\alpha$ (resp. $\alpha\,\mathrm{ER}\,\beta$), $\mathrm{at}_S(\theta) = \mathrm{at}_S(\alpha)$ (resp. $\mathrm{at}_S(\beta)$) and $v_k \models \theta \implies v_k \models \alpha$ (resp. $v_k \models \beta$); by IH, $v_i \models \alpha$ (resp. $v_i \models \beta$) for all $i \le k$, so prepending $v_i \to \dots \to v_k$ to the witness path from $v_k$ yields $v_i \models \theta$. $\square$

Therefore, for $s_0$ in a sink SCC $S$, we define a recursive $\mathrm{NAuxPDA}(\log, \mathrm{poly})$ procedure $\mathrm{check}_S(s_0, u, \theta)$ (assuming $u \in S$):
- $\ell \in \mathrm{AP}\cup\{0,1\}$: accept iff $K, u \models \ell$.
- $\mathrm{AG}(p)$: run the $\mathrm{coNL} = \mathrm{NL}$ check $\forall w \in R^*(s_0)\,(K, w \models p)$ inline (zero stack, $O(\log |W|)$ space).
- $\mathrm{AG}\mathrm{EF}(\delta)$: guess $u' \in R^*(s_0)$ (so $u' \in S$) and call $\mathrm{check}_S(s_0, u', \delta)$.
- $\alpha \land \beta$: push $(s_0, u, \beta)$, call $\mathrm{check}_S(s_0, u, \alpha)$, pop and call $\mathrm{check}_S(s_0, u, \beta)$.
- $\mathrm{EF}\alpha$: guess $u' \in R^*(u)$ and call $\mathrm{check}_S(s_0, u', \alpha)$.
- $\mathrm{EG}\beta$: guess a lasso $u = v_0 \to \dots \to v_r \to \dots \to v_s = v_r$ ($0 \le r < s \le |W|$), verify $v_i \models \mathrm{at}_S(\beta)$ for all $0 \le i \le s$ (purely propositional, $O(\log(|W| + |\varphi|))$ space), and call $\mathrm{check}_S(s_0, v_s, \beta)$. (Correctness: $\Leftarrow$ by Claim 4.3a applied to $v_0..v_s$ and looping $(v_r..v_{s-1})^\omega$; $\Rightarrow$ by taking a shortest lasso in any infinite $\beta$-path from $u$.)
- $\alpha\,\mathrm{ER}\,\beta$: guess a path $u = v_0 \to \dots \to v_k$ ($0 \le k \le |W|$), verify $v_i \models \mathrm{at}_S(\beta)$ for all $0 \le i \le k$, and nondeterministically either (Case 1, loop) verify $v_k = v_r$ for some $r < k$ and call $\mathrm{check}_S(s_0, v_k, \beta)$, or (Case 2, release) call both $\mathrm{check}_S(s_0, v_k, \alpha)$ and $\mathrm{check}_S(s_0, v_k, \beta)$. (Correctness: same via Claim 4.3a.)

Notice that every subformula occurrence of $\psi$ is called **at most once** in any accepting computation tree (total calls $\le |\psi|$, stack frame size $O(\log(|W| + |\varphi|))$, path length $\le |W| + 1$ per call). Thus for every $(s_0, \psi) \in W \times \mathrm{sub}(\mathrm{norm}(\varphi))$, the predicate
$$\mathrm{SCC}(s_0, \psi) := [s_0 \text{ lies in a sink SCC } S \text{ and } \exists u \in S\,(K, u \models \psi)]$$
is decided in $\mathrm{NAuxPDA}(\log, \mathrm{poly}) = \mathrm{LOGCFL} = \mathrm{L}\text{-uniform}\ \mathrm{SAC}^1$ (Venkateswaran 1991).

**Step 3 (Phase 1.5 — Evaluating $\mathrm{AG}\mathrm{EF}(\delta)$ at arbitrary states $v \in W$).**
Since every infinite path in a finite Kripke structure eventually enters a sink SCC,
$$K, v \models \mathrm{AG}\mathrm{EF}(\delta) \iff \forall s_0 \in W:\ \big((v \to^* s_0 \land \mathrm{sink}(s_0)) \implies \mathrm{SCC}(s_0, \delta)\big).$$
Equivalently, $K, v \not\models \mathrm{AG}\mathrm{EF}(\delta) \iff \exists s_0 \in W: (v \to^* s_0 \land \mathrm{sink}(s_0) \land \neg\mathrm{SCC}(s_0, \delta))$. Because $\mathrm{NL} = \mathrm{coNL}$ and $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$ (BCDRT 1989), each disjunct lies in $\mathrm{LOGCFL}$, so the disjunction over $s_0 \in W$ lies in $\mathrm{LOGCFL}$, and complementing once yields an $\mathrm{L}$-uniform $\mathrm{SAC}^1$ circuit $E_{v, \delta}$ of polynomial size and depth $O(\log N)$ ($N = |K| + |\varphi|$) computing $[K, v \models \mathrm{AG}\mathrm{EF}(\delta)]$ for every $(v, \mathrm{AG}\mathrm{EF}(\delta)) \in W \times \mathrm{sub}(\mathrm{norm}(\varphi))$.

**Step 4 (Phase 1 — Arbitrary states via `pull`/`rest` and positive `SAC^1` substitution).**
For any normalized formula $\theta$, define $\mathrm{pull}(\theta)$ and $\mathrm{rest}(\theta)$ recursively:
- $\ell \in \mathrm{AP}\cup\{0,1\}$ or $\mathrm{EF}\alpha$: $\mathrm{pull}(\theta) = 1$, $\mathrm{rest}(\theta) = \theta$;
- $\mathrm{AG}(p)$ or $\mathrm{AG}\mathrm{EF}(\delta)$: $\mathrm{pull}(\theta) = \theta$, $\mathrm{rest}(\theta) = 1$;
- $\alpha \land \beta$: $\mathrm{pull}(\alpha \land \beta) = \mathrm{pull}(\alpha) \land \mathrm{pull}(\beta)$, $\mathrm{rest}(\alpha \land \beta) = \mathrm{rest}(\alpha) \land \mathrm{rest}(\beta)$;
- $\mathrm{EG}\alpha$: $\mathrm{pull}(\mathrm{EG}\alpha) = \mathrm{pull}(\alpha)$, $\mathrm{rest}(\mathrm{EG}\alpha) = \mathrm{EG}(\mathrm{rest}(\alpha))$;
- $\alpha\,\mathrm{ER}\,\beta$: $\mathrm{pull}(\alpha\,\mathrm{ER}\,\beta) = \mathrm{pull}(\beta)$, $\mathrm{rest}(\alpha\,\mathrm{ER}\,\beta) = \alpha\,\mathrm{ER}\,\mathrm{rest}(\beta)$.

Note that $\mathrm{pull}(\theta)$ is always a conjunction of upward-closed formulas ($\mathrm{AG}(p)$ and $\mathrm{AG}\mathrm{EF}(\delta)$). By structural induction on $\theta$, we have $\theta \equiv \mathrm{pull}(\theta) \land \mathrm{rest}(\theta)$: the only nontrivial cases are $\mathrm{EG}\alpha$ and $\alpha\,\mathrm{ER}\,\beta$, where any witness path $\pi$ starting at $v \models \mathrm{pull}(\beta)$ satisfies $\mathrm{pull}(\beta)$ at every state $\pi[i]$ by upward closure, hence satisfies $\beta = \mathrm{pull}(\beta) \land \mathrm{rest}(\beta)$ at every step of $\pi$ iff it satisfies $\mathrm{rest}(\beta)$ at every step of $\pi$!

Moreover, no $\mathrm{AG}(p)$ or $\mathrm{AG}\mathrm{EF}(\delta)$ occurs outside $\mathrm{EF}(\cdot)$ or the left operand of $\mathrm{ER}$ inside $\mathrm{rest}(\theta)$, so the purely propositional formula $\mathrm{at}_0(\mathrm{rest}(\theta))$ (setting $\mathrm{at}_0(\mathrm{EF}\alpha) = 1$, $\mathrm{at}_0(\mathrm{EG}\alpha) = \mathrm{at}_0(\alpha)$, $\mathrm{at}_0(\alpha\,\mathrm{ER}\,\beta) = \mathrm{at}_0(\beta)$, $\mathrm{at}_0(\alpha \land \beta) = \mathrm{at}_0(\alpha) \land \mathrm{at}_0(\beta)$, and $\mathrm{at}_0(\ell) = \ell$) satisfies the exact same finite-prefix closure claim on *arbitrary* finite paths $v_0 \to \dots \to v_k$ in $K$: if $v_k \models \mathrm{rest}(\theta)$ and $v_i \models \mathrm{at}_0(\mathrm{rest}(\theta))$ for all $i < k$, then $v_i \models \mathrm{rest}(\theta)$ for all $i \le k$.

Hence define a Phase-1 $\mathrm{NAuxPDA}(\log, \mathrm{poly})$ with **positive** oracle queries to $E_{v, \delta}$ (and inline $\mathrm{coNL} = \mathrm{NL}$ checks for $\mathrm{AG}(p)$), consisting of two mutually recursive modes $c_1(v, \theta)$ (deciding $K, v \models \theta$) and $c_r(v, \theta)$ (deciding $K, v \models \mathrm{rest}(\theta)$):
- $c_1(v, \ell)$ / $c_r(v, \ell)$: check $K, v \models \ell$.
- $c_1(v, \mathrm{AG}(p))$: inline $\mathrm{coNL} = \mathrm{NL}$ check; $c_r(v, \mathrm{AG}(p))$: accept.
- $c_1(v, \mathrm{AG}\mathrm{EF}(\delta))$: **positive** oracle query $E_{v, \delta} = 1$; $c_r(v, \mathrm{AG}\mathrm{EF}(\delta))$: accept.
- $c_1(v, \alpha \land \beta)$ (resp. $c_r$): check both via $c_1$ (resp. $c_r$) using the pushdown stack.
- $c_1(v, \mathrm{EF}\alpha)$ and $c_r(v, \mathrm{EF}\alpha)$: guess $v' \in R^*(v)$ and call $c_1(v', \alpha)$.
- $c_1(v, \mathrm{EG}\beta)$: check $\mathrm{pull}(\beta)$ at $v$ via $c_1$, then guess a lasso $v = v_0 \to \dots \to v_r \to \dots \to v_s = v_r$ ($s \le |W|$) satisfying $\mathrm{at}_0(\mathrm{rest}(\beta))$ at all $v_i$, and call $c_r(v_s, \beta)$. ($c_r(v, \mathrm{EG}\beta)$ omits the $\mathrm{pull}(\beta)$ check!)
- $c_1(v, \alpha\,\mathrm{ER}\,\beta)$: check $\mathrm{pull}(\beta)$ at $v$ via $c_1$, then guess a path $v = v_0 \to \dots \to v_k$ ($k \le |W|$) satisfying $\mathrm{at}_0(\mathrm{rest}(\beta))$ at all $v_i$; either (Case 1) verify $v_k = v_r$ ($r < k$) and call $c_r(v_k, \beta)$, or (Case 2) call both $c_1(v_k, \alpha)$ and $c_r(v_k, \beta)$. ($c_r(v, \alpha\,\mathrm{ER}\,\beta)$ omits the $\mathrm{pull}(\beta)$ check!)

Every subformula occurrence of $\mathrm{norm}(\varphi)$ is evaluated at most once in any accepting computation tree (because `pull` checks only the `AG(p)`/`AG EF(δ)` leaves that `rest` replaces with $1$, and `at_0` is purely propositional), so total calls $\le 2|\varphi|$, space is $O(\log N)$, and time is polynomial. (Checking $\mathrm{pull}(\beta)$ at $v$ — and similarly evaluating $\mathrm{at}_0(\mathrm{rest}(\beta))$ at $v_i$ — is a stack-free deterministic logspace tree walk descending into $\land$, $\mathrm{EG}$, and the right operand of $\mathrm{ER}$, querying $E_{v,\delta}$ positively on each reached $\mathrm{AG}\mathrm{EF}(\delta)$ and running inline $\mathrm{coNL} = \mathrm{NL}$ on each $\mathrm{AG}(p)$.) Converting this $\mathrm{NAuxPDA}(\log, \mathrm{poly})$ to an $\mathrm{L}$-uniform $\mathrm{SAC}^1$ circuit $C_1$ (Venkateswaran 1991) produces a polynomial-size, $O(\log N)$-depth $\mathrm{SAC}^1$ circuit whose input leaves include only **positive** references to the bits $E_{v, \delta}$ (since the machine accepts iff each queried oracle bit equals $1$). Substituting each $\mathrm{L}$-uniform $\mathrm{SAC}^1$ circuit $E_{v, \delta}$ directly at its positive leaf yields a single $\mathrm{L}$-uniform $\mathrm{SAC}^1$ circuit of polynomial size and depth $O(\log N) + O(\log N) = O(\log N)$. Therefore $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}\}, \{\land, 0, 1\}) \in \mathrm{LOGCFL}$. $\square$

*(Completeness check for $C = E$: $1{,}000 + 9 + 14 = 1{,}023$ — verified exhaustively in `verify.py`! By duality, $C = V$ is completely classified as well.)*

---

## 6. Theorem 5 — Complete Classification for Clone $I$ (All $1{,}023$ Nonempty $T$)

**Proposition 5.1.** *$\mathrm{CTL}\text{-}\mathrm{MC}(T, I)$ is $\mathrm{P}$-complete whenever $T$ contains any of the $14$ minimal triggers:*
$$\{\mathrm{EU}\},\ \{\mathrm{AR}\},\ \{\mathrm{EX},\mathrm{AX}\},\ \{\mathrm{EF},\mathrm{AX}\},\ \{\mathrm{AG},\mathrm{EX}\},\ \{\mathrm{AF},\mathrm{EX}\},\ \{\mathrm{EG},\mathrm{AX}\},\ \{\mathrm{AF},\mathrm{ER}\},\ \{\mathrm{EG},\mathrm{AU}\},\ \{\mathrm{AU},\mathrm{ER}\},\ \{\mathrm{ER},\mathrm{EX}\},\ \{\mathrm{AU},\mathrm{AX}\},\ \{\mathrm{ER},\mathrm{AX}\},\ \{\mathrm{AU},\mathrm{EX}\}.$$

*Proof.* Upper bound is $\mathrm{P}$. Notice that in $I = [\{0, 1\}]$ (and in $I_2 = \emptyset$ by adding fresh constant atoms $p_0$ with $\eta(p_0) = \emptyset$ and $p_1$ with $\eta(p_1) = W$), we have $\mathrm{EG}\beta \equiv p_0\,\mathrm{ER}\,\beta$ and $\mathrm{AF}\beta \equiv p_1\,\mathrm{AU}\,\beta$. Thus:
- $\{\mathrm{EU}\}, \{\mathrm{AR}\}$: KMM15 `thm:EU` + duality.
- $\{\mathrm{EX}, \mathrm{AX}\}$: layered $\mathrm{MCVP}$ (or $\mathrm{ASAGAP}$ on $G^\sharp$): $\varphi_0 = p$, $\varphi_{2i+1} = \mathrm{EX}\varphi_{2i}$, $\varphi_{2i} = \mathrm{AX}\varphi_{2i-1}$ (zero connectives, single atom $p$).
- $\{\mathrm{ER}, \mathrm{AX}\}$ reduces from $\{\mathrm{EG}, \mathrm{AX}\}$; $\{\mathrm{AU}, \mathrm{EX}\}$ reduces from $\{\mathrm{AF}, \mathrm{EX}\}$; $\{\mathrm{AU}, \mathrm{ER}\}$ reduces from $\{\mathrm{AF}, \mathrm{ER}\}$.
- By duality ($\overline{I} = I$, $\overline{\mathrm{P}} = \mathrm{P}$), it remains only to prove $\mathrm{P}$-hardness of $4$ triggers from layered $\mathrm{MCVP}$ ($L_0, L_1, \dots, L_d$, fan-in-$2$ $\land$- and $\lor$-gates reading from $L_{k-1}$, output $g^* \in L_d$):

1. **Trigger $\{\mathrm{EF}, \mathrm{AX}\}$ (and dual $\{\mathrm{AG}, \mathrm{EX}\}$; zero connectives, single atom $p$):**
   Add dead sink $d_0$ with $R(d_0) = \{d_0\}$ (no $p$). For $v \in L_0$, set $R(v) = \{d_0\}$ and label $v$ with $p$ iff $\mathrm{val}(v) = 1$. For each layer $k = 1, \dots, d$, build an $\land$-sublayer (from $L_{k-1}$) followed by an $\lor$-sublayer (from the $\land$-sublayer; equivalently assume each $L_k$ consists of $\land$-gates $y$ reading from $L_{k-1}$ and $\lor$-gates $w$ reading from the $\land$-gates of $L_k$):
   - For each $\land$-gate $y$ (inputs $v_1, v_2$): $R(y) = \{v_1, v_2\}$ (no $p$).
   - For each $\lor$-gate $w$ (inputs $y_1, y_2$): $R(w) = \{y_1, y_2, d_0\}$ (no $p$).
   Define $W_0 = \mathrm{EF}(p)$ and $W_k = \mathrm{EF}(\mathrm{AX}(W_{k-1}))$. Notice $W_0 \supseteq W_1 \supseteq \cdots$: since $\mathrm{AX}(X) \subseteq X$ fails in general, instead check $W_1 = \mathrm{EF}(\mathrm{AX}(\mathrm{EF}(p))) \subseteq \mathrm{EF}(\mathrm{EF}(p)) = W_0$ (by totality, $\mathrm{AX}(X) \subseteq \mathrm{EX}(X) \subseteq \mathrm{EF}(X)$), and monotonicity of $\mathrm{EF} \circ \mathrm{AX}$ yields $W_{k+1} \subseteq W_k$ for all $k \ge 0$ by induction.
   *Correctness (induction on $k = 0, \dots, d$):* Claim: for every gate $x$ at layer $k$ (both $\land$-gates and $\lor$-gates), (a) $x \models W_k \iff \mathrm{val}(x) = 1$, and (b) $x \not\models W_{k+1}$. Also $d_0 \not\models W_k$ for all $k \ge 0$.
   - Base $k = 0$: $d_0 \not\models W_0$ clearly. For $x \in L_0$, $R(x) = \{d_0\}$ and $d_0 \not\models W_0$, so $x \models W_0 \iff x \models p \iff \mathrm{val}(x) = 1$, and $x \not\models \mathrm{AX}(W_0)$, hence $x \not\models W_1$.
   - Step $k - 1 \to k$ ($k \ge 1$): For any $\land$-gate $y$ at layer $k$ with inputs $v_1, v_2 \in L_{k-1}$: by IH(b), $v_1, v_2 \not\models W_k$ (and hence no proper descendant of $y$ belongs to $W_k \supseteq W_{k+1}$). Thus $y \models W_k \iff y \models \mathrm{AX}(W_{k-1}) \iff (v_1 \models W_{k-1} \land v_2 \models W_{k-1}) \iff \mathrm{val}(y) = 1$. Moreover, $v_1, v_2 \not\models W_k$ implies $y \not\models \mathrm{AX}(W_k)$, and no proper descendant of $y$ lies in $W_{k+1}$, so $y \not\models W_{k+1}$. Next, for any $\lor$-gate $w$ at layer $k$ with $\land$-gate inputs $y_1, y_2$ at layer $k$: since $d_0 \in R(w)$ and $d_0 \not\models W_{k-1} \supseteq W_k$, we have $w \not\models \mathrm{AX}(W_{k-1})$ and $w \not\models \mathrm{AX}(W_k)$. Hence $w \models W_k \iff (y_1 \models W_k \lor y_2 \models W_k) \iff \mathrm{val}(w) = 1$, and since $y_1, y_2, d_0 \not\models W_{k+1}$, $w \not\models W_{k+1}$.
   Thus $g^* \models W_d \iff \mathrm{val}(g^*) = 1$. (And by duality, $(\mathrm{AG}\mathrm{EX})^d(\mathrm{AG}p)$ proves $\{\mathrm{AG}, \mathrm{EX}\}$ $\mathrm{P}$-hard.)

2. **Trigger $\{\mathrm{AF}, \mathrm{EX}\}$ (and dual $\{\mathrm{EG}, \mathrm{AX}\}$; zero connectives, single atom $p$):**
   Add dead sink $d$ with $R(d) = \{d\}$ (no $p$). For $v \in L_0$, set $R(v) = \{d\}$ and label $v$ with $p$ iff $\mathrm{val}(v) = 1$. For $k = 1, \dots, d$:
   - $\land$-gate $u \in L_k$ (inputs $v_1, v_2 \in L_{k-1}$): create $u_1, u_2$ with $R(u) = \{u_1, u_2\}$, $R(u_1) = \{v_1, d\}$, $R(u_2) = \{v_2, d\}$.
   - $\lor$-gate $w \in L_k$ (inputs $z_1, z_2 \in L_{k-1}$): set $R(w) = \{z_1, z_2, d\}$.
   Define $\varphi_0 = p$ and $\varphi_k = \mathrm{AF}(\mathrm{EX}(\varphi_{k-1}))$.
   *Correctness (induction on $j = 0, \dots, d$):* Claim: (a) for all $x \in L_j$, $x \models \varphi_j \iff \mathrm{val}(x) = 1$; (b) for $x = d$ and every node $x$ created at any layer $r > j$ (including $u_1, u_2$), $x \not\models \varphi_j$.
   - Base $j = 0$: immediate.
   - Step $j - 1 \to j$ ($j \ge 1$): For (b): $d \not\models \varphi_j$ since $R(d) = \{d\}$ and $d \not\models \varphi_{j-1}$. Any node $x$ at layer $r > j$ has all its children in $\{d\}$ or layers $\ge r - 1 \ge j$, which all fail $\varphi_{j-1}$ by IH(b), so $x \not\models \mathrm{EX}(\varphi_{j-1})$; moreover $x$ reaches $d$ in at most $2$ steps staying strictly within layers $> j$ and $\{d\}$, yielding an infinite path avoiding $\mathrm{EX}(\varphi_{j-1})$, so $x \not\models \varphi_j$. For (a): for any $x$ with $d \in R(x)$, $d \not\models \varphi_j$ implies $x \models \varphi_j \iff x \models \mathrm{EX}(\varphi_{j-1})$. Thus for an $\lor$-gate $w \in L_j$, $w \models \varphi_j \iff (z_1 \models \varphi_{j-1} \lor z_2 \models \varphi_{j-1}) \iff \mathrm{val}(w) = 1$. For an $\land$-gate $u \in L_j$, $u_i \models \varphi_j \iff v_i \models \varphi_{j-1} \iff \mathrm{val}(v_i) = 1$, and by IH(b) $u_1, u_2 \not\models \varphi_{j-1}$ so $u \not\models \mathrm{EX}(\varphi_{j-1})$; hence $u \models \varphi_j \iff (u_1 \models \varphi_j \land u_2 \models \varphi_j) \iff \mathrm{val}(u) = 1$.

3. **Trigger $\{\mathrm{AF}, \mathrm{ER}\}$ (and dual $\{\mathrm{EG}, \mathrm{AU}\}$, plus $\{\mathrm{AU}, \mathrm{ER}\}$ via $p_1\,\mathrm{AU}\,\beta \equiv \mathrm{AF}\beta$; zero connectives):**
   Add dead sink $d$ with $R(d) = \{d\}$ (no atoms), atoms $p$ and $a_1, \dots, a_d$. For $v \in L_0$, set $R(v) = \{d\}$ and label $v$ with $p$ iff $\mathrm{val}(v) = 1$. For $k = 1, \dots, d$: for each $\land$-gate $u \in L_k$ (inputs $v_1, v_2 \in L_{k-1}$), set $R(u) = \{v_1, v_2\}$ (no $a_k$); for each $\lor$-gate $w \in L_k$ (inputs $z_1, z_2 \in L_{k-1}$), set $R(w) = \{z_1, z_2\}$ and label $w$ with $a_k$. Also label every node in $L_{k-1}$ with $a_k$ (and no other nodes receive $a_k$). Define $\varphi_0 = p$ and $\varphi_k = \mathrm{AF}(\varphi_{k-1}\,\mathrm{ER}\,a_k)$.
   *Correctness (induction on $k = 0, \dots, d$):* Notice that for every $k \ge 1$, $a_k$ holds exclusively on $(\lor\text{-gates of } L_k) \cup L_{k-1}$. Therefore:
   - Every node $v \in L_{k-1}$ satisfies $v \models a_k$, while all children of $v$ lie in $L_{k-2} \cup \{d\}$ and hence fail $a_k$ (thus fail $\varphi_{k-1}\,\mathrm{ER}\,a_k$). Consequently, for every $v \in L_{k-1}$, $v \models \varphi_{k-1}\,\mathrm{ER}\,a_k \iff v \models \varphi_{k-1}$, and moreover $v \models \varphi_k \iff v \models \varphi_{k-1}$ (since every node in $L_{k-2} \cup \{d\}$ fails $a_k$ and reaches $d$ staying outside $a_k$, hence fails $\varphi_k$!).
   - Every $\lor$-gate $w \in L_k$ satisfies $w \models a_k$ and has $R(w) = \{z_1, z_2\} \subseteq L_{k-1}$. We prove by induction on $j = 0, \dots, d$ that for all $x \in L_j$, $x \models \varphi_j \iff \mathrm{val}(x) = 1$.
     - Base $j = 0$: immediate since $\varphi_0 = p$.
     - Step $j - 1 \to j$ ($j \ge 1$): For an $\land$-gate $u \in L_j$ (inputs $v_1, v_2 \in L_{j-1}$), $u \notin a_j$ gives $u \not\models \varphi_{j-1}\,\mathrm{ER}\,a_j$, so $u \models \varphi_j \iff (v_1 \models \varphi_j \land v_2 \models \varphi_j) \iff (v_1 \models \varphi_{j-1} \land v_2 \models \varphi_{j-1}) \iff \mathrm{val}(u) = 1$. For an $\lor$-gate $w \in L_j$ (inputs $z_1, z_2 \in L_{j-1}$): if $\mathrm{val}(w) = 1$, some $z_i \in L_{j-1}$ has $\mathrm{val}(z_i) = 1$, so by IH $z_i \models \varphi_{j-1}$; since $w, z_i \in a_j$, the step $w \to z_i$ witnesses $w \models \varphi_{j-1}\,\mathrm{ER}\,a_j$ and hence $w \models \varphi_j$. If $\mathrm{val}(w) = 0$, both $z_1, z_2 \in L_{j-1}$ have $\mathrm{val}(z_i) = 0$, so by IH $z_1, z_2 \not\models \varphi_{j-1}$ (and hence $z_1, z_2 \not\models \varphi_j$). Moreover, $w \not\models \varphi_{j-1}$: for $j = 1$, $w \notin p$; for $j \ge 2$, $w \notin a_{j-1}$ (since $a_{j-1} \subseteq L_{j-1} \cup L_{j-2}$), so $w \not\models \varphi_{j-2}\,\mathrm{ER}\,a_{j-1}$, and prepending $w$ to any path from $z_1$ avoiding $\varphi_{j-2}\,\mathrm{ER}\,a_{j-1}$ (which exists since $z_1 \not\models \varphi_{j-1}$) shows $w \not\models \varphi_{j-1}$. Since $w, z_1, z_2 \not\models \varphi_{j-1}$ and every successor of $z_1, z_2$ lies in $L_{j-2} \cup \{d\}$ (disjoint from $a_j$), we have $z_1, z_2 \not\models \varphi_{j-1}\,\mathrm{ER}\,a_j$ and thus $w \not\models \varphi_{j-1}\,\mathrm{ER}\,a_j$; combined with $z_1, z_2 \not\models \varphi_j$, this yields $w \not\models \varphi_j$.
   - *(Also verified on $15$ deterministic layered circuits of depth $1\text{--}5$ in `verify.py`.)*

4. **Trigger $\{\mathrm{ER}, \mathrm{EX}\}$ (and dual $\{\mathrm{AU}, \mathrm{AX}\}$; zero connectives, using only $4$ atoms $p, q_0, q_1, z$ where $\eta(z) = \emptyset$):**
   Add dead sink $d$ with $R(d) = \{d\}$ (no atoms). For $v \in L_0$, set $R(v) = \{d\}$, label $v$ with $q_0$, and with $p$ iff $\mathrm{val}(v) = 1$. For $k = 1, \dots, d$, for each gate $g \in L_k$ create a pair of nodes $g_1, g_2$ with $g_1 \leftrightarrow g_2$:
   - If $g$ is $\land(v_1, v_2)$ ($v_1, v_2$ primary outputs of $L_{k-1}$): $R(g_1) = \{g_2, v_1\}$, $R(g_2) = \{g_1, v_2\}$.
   - If $g$ is $\lor(z_1, z_2)$: $R(g_1) = \{g_2, z_1, z_2\}$, $R(g_2) = \{g_1, z_1, z_2\}$.
   Identify $g := g_1$ (primary output), and label $g_1$ with $q_{k \bmod 2}$ (never label $g_2$ or $d$ with $q_0$ or $q_1$). Define $\psi_0 = p$ and $\psi_k = z\,\mathrm{ER}\,\mathrm{EX}(\psi_{k-1}\,\mathrm{ER}\,q_{(k-1) \bmod 2})$.
   *Correctness:* For any formula $\theta$ and $b \in \{0, 1\}$, let $S = \theta\,\mathrm{ER}\,q_b$. Every $x \in q_b$ is a primary output $g_1$ of some layer $j \equiv b \pmod 2$, whose successors are $g_2 \notin q_b$ and nodes in $L_{j-1}$ (labeled $q_{1-b}$, not $q_b$; or $d \notin q_b$). Thus NO successor of any $x \in q_b$ lies in $q_b$, hence fails $S$. Therefore $S = q_b \cap \theta$ exactly! Consequently, for $g_1, g_2$ of layer $k$ ($b = (k-1) \bmod 2$), neither $g_1$ nor $g_2$ lies in $q_b$, and every $v \in L_{k-1}$ has no successor in $q_b$ (its successors are its twin $v_2 \notin q_b$ and nodes in $L_{k-2} \cup \{d\}$ outside $q_b$) and thus fails $\mathrm{EX}(q_b \cap \theta)$; hence any infinite path from $g_1$ staying in $\mathrm{EX}(q_b \cap \theta)$ cannot step into $L_{k-1}$ and must be $(g_1 g_2)^\omega$. Therefore:
   $$g_1 \models \psi_k \iff \big(g_1 \models \mathrm{EX}(q_b \cap \psi_{k-1}) \land g_2 \models \mathrm{EX}(q_b \cap \psi_{k-1})\big) \iff \mathrm{val}(g) = 1$$
   by induction on $k$. $\square$

**Theorem 5.** *For $C = I$ and every nonempty $T \subseteq \mathcal{O}$:*
- *$\mathrm{P}$-complete ($984$ sets): iff $T$ contains one of the $14$ triggers of Proposition 5.1.*
- *$\mathrm{LOGCFL}$-complete ($16$ sets): $T \subseteq \{\mathrm{ER}, \mathrm{EF}, \mathrm{AG}, \mathrm{EG}\}$ with $\mathrm{ER} \in T$ ($8$ sets), or $T \subseteq \{\mathrm{AU}, \mathrm{AG}, \mathrm{EF}, \mathrm{AF}\}$ with $\mathrm{AU} \in T$ ($8$ sets). Hardness follows from KMM15 `ER-fingerprint`(3) and duality; membership follows from Proposition 4.3 ($I \subseteq E$, $I \subseteq V$) and duality.*
- *$\mathrm{NL}$-complete ($23$ sets): $T \subseteq \{\mathrm{EF}, \mathrm{AG}, \mathrm{EG}, \mathrm{AF}\}$ ($15$ sets, via Theorem 3 since $I \subseteq N$), $T \subseteq \{\mathrm{EX}, \mathrm{EF}, \mathrm{EG}\}$ with $\mathrm{EX} \in T$ ($4$ sets, via Proposition 4.2(3) dual since $I \subseteq V$), or $T \subseteq \{\mathrm{AX}, \mathrm{AG}, \mathrm{AF}\}$ with $\mathrm{AX} \in T$ ($4$ sets, via Proposition 4.2(3) since $I \subseteq E$). Hardness follows from KMM15 (`EF`, `EG`, `EX` and duals).*

*(Check: $984 + 16 + 23 = 1{,}023$. Every single nonempty subset $T \subseteq \mathcal{O}$ is classified!)* $\square$

---

## 7. Non-Claims and Verification Scope

- The $3$ pairs $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ over clone $C = L$ (all $\equiv_m^{\log} \mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, known $\mathrm{AC}^1$-hard and in $\mathrm{P}$) remain open, matching KMM15 (`arXiv:1504.04708v2`, Conclusion).
- Extensions to $\mathrm{ECTL}$, $\mathrm{CTL}^+$, $\mathrm{ECTL}^+$, and $\mathrm{CTL}^\star$ mentioned as further generalizations in BMMSTV11 §5 are outside the scope of this proof.
- This proof is an internal mathematical result: it has not undergone external peer review and is not formalized in Lean 4.
- [verify.py](verify.py) (pure stdlib `ast, sys`, exact integer/set arithmetic, zero floats/division/modulo/shifts/bitops) checks: (1) Post's-lattice collapse and read-once realizations across $32$ canonical clone bases; (2) the $25$-element monoid of $\{\mathrm{EF}, \mathrm{AG}, \mathrm{AF}, \mathrm{EG}\}$ (all $20$ rules, termination, $116$ critical pairs all joinable, closure, and $25$ pairwise-distinct operator signatures); (3) all $7{,}168$ entries, counts, monotonicity, and duality; (4) all $\mathrm{NL}$ and $\mathrm{LOGCFL}$ algebraic identities, the $6$-case $\{\mathrm{EG}, \mathrm{EF}, \mathrm{EX}, \lor, 0, 1\}$ characterization, and the full `norm`/`pull`/`rest`/`at_0`/Phase-1/Phase-2 lasso evaluators for $\{\mathrm{AG}, \mathrm{ER}, \mathrm{EG}, \mathrm{EF}, \land, 0, 1\}$; and (5) all $8$ explicit $\mathrm{P}$-hardness gadget families across $15$ deterministic layered circuits up to depth $5$ (plus the explicit $\{\mathrm{EX}, \mathrm{AX}\}$ check).
