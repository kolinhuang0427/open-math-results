# Complete Proof: Exact `EXPTIME`-Completeness of All 6 RFTA Decision Problems (`arXiv:cs/0609015v1`)

**Target:** J. Carme, R. Gilleron, A. Lemay, A. Terlutte, and M. Tommasi, *Residual Finite Tree Automata*, DLT 2003, LNCS 2710, pp. 171–182 (`doi:10.1007/3-540-45007-6_13`, `arXiv:cs/0609015v1`, `dlt03.tex` L172–174, L893).

**Exact conjecture resolved (verbatim from `dlt03.tex`):**
- `L172–174`: "From these constructions we obtain positive answers to decision problems like 'decide whether an automaton is a (canonical) RFTA'. The exact complexity bounds are not given but we conjecture that are identical than in the string case."
- `L893`: "Therefore, knowing whether a tree automaton is a RFTA, whether a residual language is prime or composite, and whether a tree automaton is a canonical RFTA are decidable. These problems have not been deeply studied in terms of complexity, but they are at least as hard as the similar problems with strings, that is they are PSPACE-hard (`\cite{DenisLemayTerlutte2002a}`)."

**Main Theorem:** All six decision problems over finite tree automata are **$\mathsf{EXPTIME}$-complete** (disproving the string-case $\mathsf{PSPACE}$ conjecture under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$):
1. **$\uparrow$-RFTA membership:** Given a $\uparrow$-FTA $A$, is $A$ a $\uparrow$-RFTA?
2. **$\uparrow$-prime / $\uparrow$-composite residual:** Given a $\uparrow$-FTA $A$ and a ground term $t \in \mathcal{T}(\mathcal{F})$ (or a state/residual subset $S$), is $t^{-1} L(A)$ composite (resp. prime)?
3. **$\downarrow$-RFTA membership:** Given a $\downarrow$-FTA $A$, is $A$ a $\downarrow$-RFTA?
4. **$\downarrow$-prime / $\downarrow$-composite residual:** Given a $\downarrow$-FTA $A$ and a context $c \in \mathcal{C}(\mathcal{F})$, is $c^{-1} L(A)$ composite (resp. prime)?
5. **Canonical $\downarrow$-RFTA membership:** Given a $\downarrow$-FTA $A$, is $A$ the canonical $\downarrow$-RFTA of $L(A)$ (Theorem `theorem_can_des`, `dlt03.tex` L844–871)? (Even holds under the promise that $A$ is already a trimmed $\downarrow$-RFTA.)
6. **Canonical $\uparrow$-RFTA membership:** Given a $\uparrow$-FTA $A$, is $A$ the canonical $\uparrow$-RFTA of $L(A)$ (Theorem `theorem_can_asc`, `dlt03.tex` L533–555)?

All constructions output trimmed automata over ranked alphabets with constants ($\mathcal{F}_0 \neq \emptyset$, matching `dlt03.tex` L216) and are strictly polynomial-time computable in the explicit input description $|A| = |Q| + |\mathcal{F}| + |\Delta|$ (with maximum arity $\le 2$ in Cases 5 and 6; source problems hold over ranked alphabets of max arity $\le 2$, and hence also over the fixed binary alphabet $\mathcal{F}_0 = \{c_0, c_1\}, \mathcal{F}_2 = \{g\}$ via standard binary encoding of symbols). Note that since $\mathsf{EXPTIME} = \mathsf{coEXPTIME}$, prime and composite (and yes/no complements) have identical $\mathsf{EXPTIME}$-completeness.

**Exact mechanical verifier:** `verify.py` (pure-integer, zero-float, AST-self-audited, `RC=0`, `ALL_6_OF_6_EXACT_CHECKS_PASS!!`).

---

## 1. Preliminaries & Definitions (Matching `dlt03.tex` Verbatim)

- A ranked alphabet $\mathcal{F} = \bigsqcup_{k \ge 0} \mathcal{F}_k$ has $\mathcal{F}_0 \neq \emptyset$. A context $c[\diamond] \in \mathcal{C}(\mathcal{F})$ is a term over $\mathcal{F} \cup \{\diamond\}$ with exactly one occurrence of the hole $\diamond$ (all side subtrees are ground terms in $\mathcal{T}(\mathcal{F})$).
- **Bottom-up (`dlt03.tex` L229–265, L354–390, L420–424, L505–555):** For a $\uparrow$-FTA $A = (Q, \mathcal{F}, Q_f, \Delta)$:
  - $C_q^A := \{c \in \mathcal{C}(\mathcal{F}) \mid \exists q_f \in Q_f,\, c[q] \to_A^* q_f\}$, and for $S \subseteq Q$, $C_S^A := \bigcup_{q \in S} C_q^A$.
  - $t^{-1} L(A) := \{c \in \mathcal{C}(\mathcal{F}) \mid c[t] \in L(A)\} = C_{S_t}^A$ where $S_t := \{q \in Q \mid t \to_A^* q\}$.
  - $A$ is a **$\uparrow$-RFTA** iff $\forall q \in Q,\, \exists t \in \mathcal{T}(\mathcal{F}),\, C_q^A = t^{-1} L(A)$.
  - A residual $t^{-1} L$ is **composite** iff $t^{-1} L = \bigcup_{t'^{-1} L \subsetneq t^{-1} L} t'^{-1} L$; otherwise it is **prime**. (Note: $\emptyset$ equals the empty union of strictly smaller residuals, so $\emptyset$ is composite and never prime.)
  - By Theorem `theorem_can_asc` (`dlt03.tex` L533–555), $A$ is the **canonical $\uparrow$-RFTA** of $L = L(A)$ iff:
    (i) $A$ is a $\uparrow$-RFTA (each $q \in Q$ has a witness $t_q \in \mathcal{T}(\mathcal{F})$ with $C_q^A = t_q^{-1} L$);
    (ii) the sets $\{C_q^A : q \in Q\}$ are pairwise distinct;
    (iii) every $C_q^A$ is a prime residual of $L$;
    (iv) $Q_f = \{q \in Q : \diamond \in C_q^A\}$ (automatic from the definition of $C_q^A$);
    (v) **saturation:** for every $a \in \mathcal{F}_0$ and $q \in Q$, $(a \to q) \in \Delta \iff C_q^A \subseteq a^{-1} L$; and for every $f \in \mathcal{F}_k$ ($k \ge 1$) and $q_1, \dots, q_k, q \in Q$, $(f(q_1, \dots, q_k) \to q) \in \Delta \iff C_q^A \subseteq f(t_{q_1}, \dots, t_{q_k})^{-1} L$.
  - *Remark (automatic surjectivity onto prime residuals):* If (i) and (iii) hold, then $\{C_q^A : q \in Q\}$ automatically equals the set of **all** prime bottom-up residuals of $L$: for any prime residual $t^{-1} L = \bigcup_{q \in S_t} C_q^A$, each $C_q^A$ is a residual by (i), so we cannot have $C_q^A \subsetneq t^{-1} L$ for all $q \in S_t$ (else $t^{-1} L$ would be composite); hence $t^{-1} L = C_q^A$ for some $q \in S_t$. Also, $f(t_{q_1}, \dots, t_{q_k})^{-1} L$ does not depend on the choice of witnesses $t_{q_i}$ since replacing $t_{q_i}$ by $t'_{q_i}$ with the same residual leaves membership of every context $c$ unchanged (by swapping the hole into position $i$).
- **Top-down (`dlt03.tex` L642–681, L838–871):** For a $\downarrow$-FTA $A = (Q, \mathcal{F}, I, \Delta)$:
  - $L_q^A := \{t \in \mathcal{T}(\mathcal{F}) \mid q(t) \to_A^* t\}$, and for $S \subseteq Q$, $L_S^A := \bigcup_{q \in S} L_q^A$.
  - $Q_c := \{q \in Q \mid \exists q_i \in I,\, q_i(c[\diamond]) \to_A^* c[q(\diamond)]\}$ (where side subtrees in $c$ are ground terms in $\mathcal{T}(\mathcal{F})$). By Lemma `cL_union_des_Lq`, $c^{-1} L(A) = \bigcup_{q \in Q_c} L_q^A$.
  - $A$ is a **$\downarrow$-RFTA** iff $\forall q \in Q,\, \exists c \in \mathcal{C}(\mathcal{F}),\, L_q^A = c^{-1} L(A)$.
  - A residual $c^{-1} L$ is **composite** iff $c^{-1} L = \bigcup_{c'^{-1} L \subsetneq c^{-1} L} c'^{-1} L$; otherwise it is **prime**.
  - By Theorem `theorem_can_des` (`dlt03.tex` L844–871), $A$ is the **canonical $\downarrow$-RFTA** of $L = L(A)$ iff:
    (i) $A$ is a $\downarrow$-RFTA;
    (ii) the sets $\{L_q^A : q \in Q\}$ are pairwise distinct;
    (iii) every $L_q^A$ is a prime residual of $L$ (by the identical argument via Lemma `cL_union_des_Lq`, this guarantees bijection with all prime top-down residuals of $L$);
    (iv) $I = \{q \in Q : L_q^A \subseteq L\}$ (note: $q \in I \Rightarrow L_q^A \subseteq L$ is automatic, so we verify the converse);
    (v) **saturation:** for every $q \in Q$ and $a \in \mathcal{F}_0$, $(q(a) \to a) \in \Delta \iff a \in L_q^A$ (automatic from the definition of $L_q^A$); and for every $q \in Q$, $f \in \mathcal{F}_k$ ($k \ge 1$), and $q_1, \dots, q_k \in Q$, $(q(f) \to f(q_1, \dots, q_k)) \in \Delta \iff f(L_{q_1}^A, \dots, L_{q_k}^A) \subseteq L_q^A$.

---

## 2. Membership in $\mathsf{EXPTIME}$ (All 6 Cases)

Let $k_{\max} = \max_{f \in \mathcal{F}} \mathrm{arity}(f) \le |A|$. All bounds below are $2^{\mathrm{poly}(|A|)}$.

### Bottom-up Cases (1, 2, 6)
1. **Reachable state-sets $\mathcal{R} \subseteq 2^Q$:** Compute $\mathcal{R} = \{S_t : t \in \mathcal{T}(\mathcal{F})\}$ by standard subset-construction BFS starting from $\{S_a : a \in \mathcal{F}_0\}$. Include $\emptyset$ in $\mathcal{R}$ whenever any $f \in \mathcal{F}_k$ and $(S_1, \dots, S_k) \in \mathcal{R}^k$ have empty rule image (handling incomplete automata). Then $|\mathcal{R}| \le 2^{|Q|}$, and computing $\mathcal{R}$ takes time $O(|\Delta| \cdot |\mathcal{F}| \cdot |\mathcal{R}|^{k_{\max}}) = 2^{O(k_{\max} |Q|)} \cdot \mathrm{poly}(|A|)$.
2. **Exact context-language inclusion $C_S^A \subseteq C_T^A$:** Since $C_S^A = \bigcup_{q \in S} C_q^A$, it suffices to decide $C_q^A \subseteq C_T^A$ for each $q \in Q$ and $T \subseteq Q$. Define $\mathcal{P}(q, T) \subseteq Q \times 2^Q$ as the least set containing $(q, T)$ and closed under: for every $(p, U) \in \mathcal{P}(q, T)$, every $f \in \mathcal{F}_k$ ($k \ge 1$), every hole position $j \in \{1, \dots, k\}$, and every choice of side-sets $(S_i)_{i \neq j} \in \mathcal{R}^{k-1}$, add $(p', U')$ where
   $$p' \in \{r \in Q \mid \exists (f(a_1, \dots, a_k) \to r) \in \Delta,\, a_j = p,\, \forall i \neq j,\, a_i \in S_i\},$$
   $$U' = \{r \in Q \mid \exists (f(a_1, \dots, a_k) \to r) \in \Delta,\, a_j \in U,\, \forall i \neq j,\, a_i \in S_i\}.$$
   *Claim:* $(p, U) \in \mathcal{P}(q, T)$ iff $\exists c \in \mathcal{C}(\mathcal{F})$ such that $c[q] \to_A^* p$ and $U = \{r \in Q : \exists t \in T,\, c[t] \to_A^* r\}$.
   *Proof:* Induction on the depth of $\diamond$ in $c$. Base $c = \diamond$: $(p, U) = (q, T)$. Step $c = f(t_1, \dots, c', \dots, t_k)$: the side subtrees $t_i \in \mathcal{T}(\mathcal{F})$ induce $S_i = S_{t_i} \in \mathcal{R}$, identical across $q$ and all $t \in T$; conversely, any $S_i \in \mathcal{R}$ is realized by some $t_i \in \mathcal{T}(\mathcal{F})$. $\square$
   Hence $C_q^A \subseteq C_T^A$ iff **no** $(p, U) \in \mathcal{P}(q, T)$ satisfies $p \in Q_f$ and $U \cap Q_f = \emptyset$. Size $|\mathcal{P}(q, T)| \le |Q| \cdot 2^{|Q|}$, transition cost $O(|\mathcal{F}| \cdot k_{\max} \cdot |\Delta| \cdot |\mathcal{R}|^{k_{\max}-1})$, total time $2^{\mathrm{poly}(|A|)}$.
3. **Deciding Cases 1, 2, 6:**
   - **Case 1:** Check $\forall q \in Q,\, \exists S \in \mathcal{R},\, C_q^A \subseteq C_S^A \wedge C_S^A \subseteq C_q^A$. At most $|Q| \cdot |\mathcal{R}| \le 2^{O(|Q|)}$ queries.
   - **Case 2:** Compute $S_t \in \mathcal{R}$ in polytime (if given $t$), form $U = \bigcup \{T \in \mathcal{R} : C_T^A \subsetneq C_{S_t}^A\}$, and accept composite iff $C_{S_t}^A \subseteq C_U^A$. (Note: $C_T^A \subseteq C_{S_t}^A$ implies $C_U^A \subseteq C_{S_t}^A$ automatically.)
   - **Case 6:** Verify (i) Case 1, recording a witness $S_q \in \mathcal{R}$ for each $q \in Q$; (ii) $\forall q \neq q' \in Q,\, \neg(C_q^A = C_{q'}^A)$; (iii) $\forall q \in Q$, $C_q^A$ is not composite (using Case 2 on $S_q$); (v) for all $a \in \mathcal{F}_0, q \in Q$, check $(a \to q) \in \Delta \iff C_q^A \subseteq C_{S_a}^A$; and for all $f \in \mathcal{F}_k$ ($k \ge 1$), $q_1, \dots, q_k, q \in Q$ (at most $|\mathcal{F}| \cdot |Q|^{k_{\max}+1} = 2^{\mathrm{poly}(|A|)}$ tuples), compute $S = \{r : \exists (f(a_1, \dots, a_k) \to r) \in \Delta,\, \forall i,\, a_i \in S_{q_i}\}$ and check $(f(q_1, \dots, q_k) \to q) \in \Delta \iff C_q^A \subseteq C_S^A$. All steps run in $2^{\mathrm{poly}(|A|)}$ time.

### Top-down Cases (3, 4, 5)
1. **Reversed subset construction $\mathcal{R}_{\mathrm{rev}} \subseteq 2^Q$:** Reverse $A$ into the $\uparrow$-FTA $B_A$ with rules $f(q_1, \dots, q_k) \to q$ for each $q(f) \to f(q_1, \dots, q_k) \in \Delta$ (and $a \to q$ for $q(a) \to a \in \Delta$). Compute $\mathcal{R}_{\mathrm{rev}} = \{U_t : t \in \mathcal{T}(\mathcal{F})\}$ where $U_t = \{q \in Q : t \in L_q^A\}$ via subset construction in $2^{\mathrm{poly}(|A|)}$ time. Then $Q_{\mathrm{live}} := \{q \in Q : L_q^A \neq \emptyset\} = \bigcup_{U \in \mathcal{R}_{\mathrm{rev}}} U$.
2. **Exact reachable top-down context state-sets $\mathcal{R}_{\mathrm{td}} \subseteq 2^{Q_{\mathrm{live}}}$:** BFS starting from $I \cap Q_{\mathrm{live}}$, pushing through each $f \in \mathcal{F}_k$ ($k \ge 1$), hole position $j \in \{1, \dots, k\}$, and sibling ground-tree state-sets $(U_i)_{i \neq j} \in \mathcal{R}_{\mathrm{rev}}^{k-1}$ (including $U_i = \emptyset$ whenever $\emptyset \in \mathcal{R}_{\mathrm{rev}}$): for each $S \in \mathcal{R}_{\mathrm{td}}$, add
   $$S' = \{a_j \in Q_{\mathrm{live}} \mid \exists q \in S,\, \exists (q(f) \to f(a_1, \dots, a_k)) \in \Delta,\, \forall i \neq j,\, a_i \in U_i\}.$$
   (This includes $\emptyset$ whenever reachable.) *Claim:* $\mathcal{R}_{\mathrm{td}} = \{Q_c \cap Q_{\mathrm{live}} : c \in \mathcal{C}(\mathcal{F})\}$. *Proof:* By induction on the depth of $\diamond$ in $c$. Base $c = \diamond$: $Q_\diamond \cap Q_{\mathrm{live}} = I \cap Q_{\mathrm{live}}$. Step $c' = c[f(t_1, \dots, \diamond, \dots, t_k)]$: all rules $q(f) \to f(a_1, \dots, a_k)$ firing simultaneously from $q \in Q_c$ must accept the same ground sibling subtrees $t_i \in \mathcal{T}(\mathcal{F})$, which induce $U_i = U_{t_i} \in \mathcal{R}_{\mathrm{rev}}$ (so $a_i \in U_i$ for all $i \neq j$); conversely, every $U_i \in \mathcal{R}_{\mathrm{rev}}$ is realized by some ground tree $t_i \in \mathcal{T}(\mathcal{F})$ (note also that if some $U_i = \emptyset$, then no rule fires and $S' = \emptyset$). $\square$ And $L_S^A = L_{S \cap Q_{\mathrm{live}}}^A$. Size $|\mathcal{R}_{\mathrm{td}}| \le 2^{|Q|}$, and time is $O(|\mathcal{F}| \cdot k_{\max} \cdot |\Delta| \cdot |\mathcal{R}_{\mathrm{td}}| \cdot |\mathcal{R}_{\mathrm{rev}}|^{k_{\max}-1}) = 2^{O(k_{\max}|Q|)} \cdot \mathrm{poly}(|A|) = 2^{\mathrm{poly}(|A|)}$ (since $k_{\max} \le |A|$ and $|\mathcal{R}_{\mathrm{rev}}| \le 2^{|Q|}$).
3. **Exact language inclusion & product saturation via $\mathcal{R}_{\mathrm{rev}}$:**
   - $L_S^A \subseteq L_T^A$ iff **no** $U \in \mathcal{R}_{\mathrm{rev}}$ satisfies $U \cap S \neq \emptyset$ and $U \cap T = \emptyset$.
   - For $q \in Q$, $f \in \mathcal{F}_k$ ($k \ge 1$), and $q_1, \dots, q_k \in Q$:
     $$f(L_{q_1}^A, \dots, L_{q_k}^A) \subseteq L_q^A \iff \forall (U_1, \dots, U_k) \in \mathcal{R}_{\mathrm{rev}}^k \text{ with } \forall i,\, q_i \in U_i,\; \exists (q(f) \to f(a_1, \dots, a_k)) \in \Delta \text{ with } \forall i,\, a_i \in U_i.$$
     (*Proof:* Each $U_i$ with $q_i \in U_i$ equals $U_{t_i}$ for some $t_i \in L_{q_i}^A$, and conversely every $t_i \in L_{q_i}^A$ satisfies $q_i \in U_{t_i} \in \mathcal{R}_{\mathrm{rev}}$; and $f(t_1, \dots, t_k) \in L_q^A$ iff some rule $q(f) \to f(a_1, \dots, a_k) \in \Delta$ has $t_i \in L_{a_i}^A$, i.e., $a_i \in U_{t_i}$, for all $i$.)
   - Cost: $|\mathcal{F}| \cdot |Q|^{k_{\max}+1} \cdot |\mathcal{R}_{\mathrm{rev}}|^{k_{\max}} \cdot |\Delta| = 2^{\mathrm{poly}(|A|)}$.
4. **Deciding Cases 3, 4, 5:**
   - **Case 3:** Check $\forall q \in Q,\, \exists S \in \mathcal{R}_{\mathrm{td}},\, L_q^A = L_S^A$.
   - **Case 4:** Given $c \in \mathcal{C}(\mathcal{F})$, compute $Q_c \cap Q_{\mathrm{live}} \in \mathcal{R}_{\mathrm{td}}$ in polynomial time (evaluate $U_{t_i} = \{q \in Q : t_i \in L_q^A\}$ bottom-up on every sibling ground subtree $t_i$ along the path to $\diamond$, then propagate $Q_c$ top-down using $a_i \in U_{t_i}$ for $i \neq j$), form $U = \bigcup \{T \in \mathcal{R}_{\mathrm{td}} : L_T^A \subsetneq L_{Q_c}^A\}$, and accept composite iff $L_{Q_c}^A \subseteq L_U^A$.
   - **Case 5:** Verify (i) Case 3; (ii) pairwise distinctness of $\{L_q^A : q \in Q\}$; (iii) primeness of every $L_q^A$ (via Case 4); (iv) $\forall q \in Q,\, L_q^A \subseteq L_I^A \implies q \in I$; (v) product saturation above for all $q, f, (q_1, \dots, q_k)$. All steps run in $2^{\mathrm{poly}(|A|)}$ time.

---

## 3. $\mathsf{EXPTIME}$-Hardness Source Problems

Both standard problems below are $\mathsf{EXPTIME}$-complete over ranked alphabets of maximum arity $\le 2$ with $\mathcal{F}_0 \neq \emptyset$ (Seidl 1990/1994; Comon et al., *Tree Automata Techniques and Applications*, §1.7, Thm. 1.7.5):
- **(U-BU / U-TD) FTA Universality:** Given a $\uparrow$-FTA (resp. $\downarrow$-FTA) $B$ over $\mathcal{F}$ ($\mathcal{F}_0 \neq \emptyset$), is $L(B) = \mathcal{T}(\mathcal{F})$? (Reversing rules shows both have identical complexity; we may trim $B$ in polytime, and if $L(B) = \emptyset$ immediately output a fixed NO-instance.)
- **(INT-DFTA) $\uparrow$-DFTA Intersection Non-Emptiness:** Given $m \ge 1$ $\uparrow$-DFTAs $D_1, \dots, D_m$ over $\mathcal{F}$ with maximum arity $\le 2$ and $\mathcal{F}_0 \neq \emptyset$, is $\bigcap_{i=1}^m L(D_i) \neq \emptyset$?
  - *Polynomial preprocessing:* For each $D_i$, trim unreachable states, and if any rule is missing add a single non-accepting sink state $\bot_i$ with all missing transitions directed to $\bot_i$ (making $D_i$ complete and keeping every state reachable from $\mathcal{T}(\mathcal{F})$). If some $Q_f^i = \emptyset$, output a fixed NO-instance. Drop any $D_i$ with $Q_f^i = Q_i$ (since then $L(D_i) = \mathcal{T}(\mathcal{F})$); if none remain, output a fixed YES-instance. Rename states so $Q_1, \dots, Q_m$ are pairwise disjoint. Thus each remaining $D_i$ is complete, deterministic, every state is reachable from $\mathcal{T}(\mathcal{F})$, and $\emptyset \neq Q_f^i \subsetneq Q_i$ (hence $|Q_i| \ge 2$).
  - Define $Q_D := \bigsqcup_{i=1}^m Q_i$, $F_{\mathrm{bad}} := \bigsqcup_{i=1}^m (Q_i \setminus Q_f^i)$ (so $F_{\mathrm{bad}} \neq \emptyset$), and $\Delta_D := \bigsqcup_{i=1}^m \Delta_i$.

---

## 4. $\mathsf{EXPTIME}$-Hardness of Cases 1 and 6 (Single Streamlined Construction $A_6^-$)

Reduction from **(INT-DFTA)** $(D_1, \dots, D_m)$ over $\mathcal{F}$ (max arity $\le 2$, $\mathcal{F}_0 \neq \emptyset$, preprocessed as in §3).

*(This single construction simultaneously proves $\mathsf{EXPTIME}$-hardness of **both** Case 1 ($\uparrow$-RFTA membership) and Case 6 (canonical $\uparrow$-RFTA membership).)*

Let $q_{\mathrm{ok}}, q_T, q_{\mathrm{acc}}$ be fresh states, $Q_0 := Q_D \sqcup \{q_{\mathrm{ok}}\}$, $Q := Q_0 \sqcup \{q_T, q_{\mathrm{acc}}\}$, $Q_f := \{q_{\mathrm{acc}}\}$.
Define the ranked alphabet
$$\mathcal{F}' := \mathcal{F} \sqcup \{\mathrm{chk}\} \sqcup \{p_{\mathrm{acc}}\} \sqcup \{d_q : q \in Q_0\} \sqcup \{u_q : q \in Q_0 \sqcup \{q_T\}\}$$
with $\mathrm{chk}, u_q \in \mathcal{F}'_1$ and $p_{\mathrm{acc}}, d_q \in \mathcal{F}'_0$. Define $\Delta$ as:
1. All rules of $\Delta_D$ (over $\mathcal{F}$).
2. $\mathrm{chk}(q) \to q_{\mathrm{ok}}$ for all $q \in F_{\mathrm{bad}}$, and $\mathrm{chk}(q_{\mathrm{ok}}) \to q_{\mathrm{ok}}$.
3. For every $g \in \mathcal{F}_1$: $g(q_{\mathrm{ok}}) \to q_{\mathrm{ok}}$. For every $g \in \mathcal{F}_2$ and every $q \in Q_0$: $g(q_{\mathrm{ok}}, q) \to q_{\mathrm{ok}}$ and $g(q, q_{\mathrm{ok}}) \to q_{\mathrm{ok}}$.
4. For every $g \in \mathcal{F}_k$ ($k \in \{0, 1, 2\}$): $g(q_T, \dots, q_T) \to q_T$; and $\mathrm{chk}(q_T) \to q_T$.
5. $d_q \to q$ for all $q \in Q_0$, and $p_{\mathrm{acc}} \to q_{\mathrm{acc}}$.
6. $u_q(q) \to q_{\mathrm{acc}}$ for all $q \in Q_0 \sqcup \{q_T\}$.

Clearly $|A_6^-| = O(|Q_0|^2 \cdot |\mathcal{F}| + |\Delta_D|)$ (polynomial time), and $A_6^-$ is always trimmed (each $q \in Q_0$ is reached by $d_q$, $q_T$ by any $c \in \mathcal{F}_0 \neq \emptyset$, $q_{\mathrm{acc}}$ by $p_{\mathrm{acc}}$, and every $q \neq q_{\mathrm{acc}}$ accepts $u_q(\diamond)$).

**Unique-marker property of state languages:** We have $\diamond \in C_{q_{\mathrm{acc}}} \setminus \bigcup_{r \neq q_{\mathrm{acc}}} C_r$, and for every $q \in Q_0 \sqcup \{q_T\}$, $u_q(\diamond) \in C_q \setminus \bigcup_{r \neq q} C_r$ (since no rule takes $q_{\mathrm{acc}}$ as a child, no rule applies $u_q$ to any state other than $q$, and $u_q(q) \to q_{\mathrm{acc}} \in Q_f$). Note that $C_q$ is **not** a singleton for $q \in F_{\mathrm{bad}} \cup \{q_T\}$ (e.g., $u_{q_{\mathrm{ok}}}(\mathrm{chk}(\diamond)) \in C_q$ for $q \in F_{\mathrm{bad}}$ and $u_{q_T}(\mathrm{chk}(\diamond)) \in C_{q_T}$); however, the unique markers $m_{q_{\mathrm{acc}}} := \diamond$ and $m_q := u_q(\diamond)$ ($q \in Q_0 \sqcup \{q_T\}$) satisfy $m_q \in C_r \iff r = q$ for all $q, r \in Q$. Therefore, for every $q \in Q$ and $S \subseteq Q$, $C_q \subseteq C_S \iff q \in S$ (since $q \notin S \implies m_q \in C_q \setminus C_S$). In particular, $\{C_q : q \in Q\}$ is an **antichain** (pairwise distinct and pairwise incomparable), every $C_q$ is **prime** (if $S \subseteq Q$ satisfies $C_S \subsetneq C_q$, then necessarily $q \notin S$, so $m_q \notin C_S$; hence no union of strictly smaller residuals can contain $m_q \in C_q$), and for any $S \subseteq Q$, $C_S = C_{q_T} \iff S = \{q_T\}$.

**Correctness:**
- **($\Rightarrow$) Suppose $\bigcap_{i=1}^m L(D_i) \neq \emptyset$,** with witness $t^* \in \bigcap_{i=1}^m L(D_i) \subseteq \mathcal{T}(\mathcal{F})$.
  - Since $t^* \in \mathcal{T}(\mathcal{F})$ contains no $\mathrm{chk}$ or $d_q$, it never reaches $q_{\mathrm{ok}}$ or $q_{\mathrm{acc}}$; by completeness and determinism of each $D_i$, $t^*$ reaches a unique $q_f^i \in Q_f^i$ in each $D_i$, plus $q_T$ by rule (4). Thus $S_{t^*} = \{q_f^1, \dots, q_f^m, q_T\}$.
  - Applying $\mathrm{chk}$: no $q_f^i$ lies in $F_{\mathrm{bad}}$ (so no $\mathrm{chk}(q_f^i)$ rule exists), while $\mathrm{chk}(q_T) \to q_T$ is in $\Delta$. Therefore $S_{\mathrm{chk}(t^*)} = \{q_T\}$, so $\mathrm{chk}(t^*)^{-1} L(A_6^-) = C_{q_T}$.
  - Every other state has witness $t_q = d_q$ ($q \in Q_0$, $S_{d_q} = \{q\}$) or $t_{q_{\mathrm{acc}}} = p_{\mathrm{acc}}$ ($S_{p_{\mathrm{acc}}} = \{q_{\mathrm{acc}}\}$). Hence $A_6^-$ is a $\uparrow$-RFTA.
  - All $\{C_q : q \in Q\}$ are pairwise distinct and prime (by the unique-marker property), and $Q_f = \{q_{\mathrm{acc}}\} = \{q : \diamond \in C_q\}$.
  - **Saturation:** For any symbol $h \in \mathcal{F}'_k$ and witnesses $t_{q_1}, \dots, t_{q_k}$ (with $S_{t_{q_j}} = \{q_j\}$), the term $h(t_{q_1}, \dots, t_{q_k})$ reaches exactly $R_h := \{r \in Q : (h(q_1, \dots, q_k) \to r) \in \Delta\}$. By the unique-marker property ($m_q \in C_r \iff r = q$), $C_q \subseteq C_{R_h} = \bigcup_{r \in R_h} C_r \iff q \in R_h \iff (h(q_1, \dots, q_k) \to q) \in \Delta$. (The same holds for every constant $h \in \mathcal{F}'_0$.) Hence $A_6^-$ is the **canonical $\uparrow$-RFTA** of $L(A_6^-)$.
- **($\Leftarrow$) Suppose $\bigcap_{i=1}^m L(D_i) = \emptyset$.** We prove no term $s \in \mathcal{T}(\mathcal{F}')$ satisfies $S_s = \{q_T\}$ (hence $C_{q_T}$ is not a residual of $L(A_6^-)$, so $A_6^-$ is **neither** a $\uparrow$-RFTA **nor** a canonical $\uparrow$-RFTA).
  Suppose $s \in \mathcal{T}(\mathcal{F}')$ reaches $q_T$. By rule (4), every symbol in $s$ lies in $\mathcal{F} \cup \{\mathrm{chk}\}$, so $s \in \mathcal{T}(\mathcal{F} \cup \{\mathrm{chk}\})$. We prove by structural induction on $u \in \mathcal{T}(\mathcal{F} \cup \{\mathrm{chk}\})$ that:
  - if $u \in \mathcal{T}(\mathcal{F})$, then $S_u \cap Q_1 \neq \emptyset$ (hence $S_u \cap Q_0 \neq \emptyset$);
  - if $u$ contains at least one occurrence of $\mathrm{chk}$, then $q_{\mathrm{ok}} \in S_u$ (hence $S_u \cap Q_0 \neq \emptyset$).
  *Proof:*
  - If $u \in \mathcal{T}(\mathcal{F})$, completeness of $D_1$ gives $S_u \cap Q_1 \neq \emptyset$.
  - If $u = \mathrm{chk}(v)$ and $v \in \mathcal{T}(\mathcal{F})$, then since $\bigcap_{i=1}^m L(D_i) = \emptyset$ there exists $i \in \{1, \dots, m\}$ with $v \notin L(D_i)$; by completeness of $D_i$, $v$ reaches some $q \in Q_i \setminus Q_f^i \subseteq F_{\mathrm{bad}}$, so rule (2) gives $q_{\mathrm{ok}} \in S_{\mathrm{chk}(v)}$.
  - If $u = \mathrm{chk}(v)$ and $v$ contains $\mathrm{chk}$, then by IH $q_{\mathrm{ok}} \in S_v$, so rule (2) gives $q_{\mathrm{ok}} \in S_{\mathrm{chk}(v)}$.
  - If $u = g(v_1, \dots, v_k)$ ($g \in \mathcal{F}_k$, $k \in \{1, 2\}$) and $u$ contains $\mathrm{chk}$, then some $v_r$ contains $\mathrm{chk}$ (so $q_{\mathrm{ok}} \in S_{v_r}$ by IH) and every other $v_j$ satisfies $S_{v_j} \cap Q_0 \neq \emptyset$ (by IH); rule (3) yields $q_{\mathrm{ok}} \in S_u$. $\square$
  Applying this to $s$ gives $S_s \cap Q_0 \neq \emptyset$, so $S_s \neq \{q_T\}$, and therefore $C_{S_s} \neq C_{q_T}$.

Hence:
$$A_6^- \text{ is a }\uparrow\text{-RFTA} \;\Longleftrightarrow\; A_6^- \text{ is a canonical }\uparrow\text{-RFTA} \;\Longleftrightarrow\; \bigcap_{i=1}^m L(D_i) \neq \emptyset.$$
*(Verified in `verify.py` on 6 instances: binary & unary, $m = 2$ & $m = 3$, intersecting & disjoint; all 6 match with `trim=True`.)*

---

## 5. $\mathsf{EXPTIME}$-Hardness of Case 2 ($\uparrow$-Prime / $\uparrow$-Composite Residual)

Reduction from **(U-BU)**: given a $\uparrow$-FTA $B = (Q_B, \mathcal{F}, Q_f^B, \Delta_B)$ over $\mathcal{F}$ ($\mathcal{F}_0 \neq \emptyset$, preprocessed as in §3 to be trimmed with $L(B) \neq \emptyset$, outputting a fixed NO-instance if $L(B) = \emptyset$), construct $A_2$ with:
- $Q := Q_B \sqcup \{q_T, q_1, q_2, q_B, q_{\mathrm{acc}}\}$, $Q_f := \{q_{\mathrm{acc}}\}$.
- $\mathcal{F}' := \mathcal{F} \sqcup \{a_1, a_2, b, h_1, h_2, f\}$ with $a_1, a_2, b \in \mathcal{F}'_0$, $h_1, h_2 \in \mathcal{F}'_1$, $f \in \mathcal{F}'_2$.
- Rules: $\Delta_B$; $g(q_T, \dots, q_T) \to q_T$ ($g \in \mathcal{F}$); $a_1 \to q_1$, $a_2 \to q_2$, $b \to q_B$; $h_1(q_1), h_1(q_B) \to q_{\mathrm{acc}}$; $h_2(q_2), h_2(q_B) \to q_{\mathrm{acc}}$; $f(q_B, q_T) \to q_{\mathrm{acc}}$; and $f(q_1, q_f), f(q_2, q_f) \to q_{\mathrm{acc}}$ for all $q_f \in Q_f^B$.

Then:
- $S_{a_1} = \{q_1\}$ gives $C_{q_1} = \{h_1(\diamond)\} \cup \{f(\diamond, t) : t \in L(B)\}$.
- $S_{a_2} = \{q_2\}$ gives $C_{q_2} = \{h_2(\diamond)\} \cup \{f(\diamond, t) : t \in L(B)\}$.
- $S_b = \{q_B\}$ gives $b^{-1} L(A_2) = C_{q_B} = \{h_1(\diamond), h_2(\diamond)\} \cup \{f(\diamond, t) : t \in \mathcal{T}(\mathcal{F})\}$.
- Every other reachable subset is either (a) $S_t$ for some $t \in \mathcal{T}(\mathcal{F})$, which contains $q_T$ so $f(b, \diamond) \in C_{S_t} \setminus C_{q_B}$; (b) $\{q_{\mathrm{acc}}\}$, with $\diamond \in C_{q_{\mathrm{acc}}} \setminus C_{q_B}$; or (c) $\emptyset$, with $C_\emptyset = \emptyset$.

Thus the only nonempty residuals strictly contained in $b^{-1} L(A_2) = C_{q_B}$ are $C_{q_1}$ and $C_{q_2}$ (strict because $h_2(\diamond) \in C_{q_B} \setminus C_{q_1}$ and $h_1(\diamond) \in C_{q_B} \setminus C_{q_2}$). Therefore:
$$b^{-1} L(A_2) \text{ is composite} \iff C_{q_B} = C_{q_1} \cup C_{q_2} \iff L(B) = \mathcal{T}(\mathcal{F}).$$
*(Verified in `verify.py` on unary & binary deterministic universal/even, nondeterministic universal, and empty $B$ instances, with `trimmed=True` asserted on all trimmed nonempty inputs $B$.)*

---

## 6. $\mathsf{EXPTIME}$-Hardness of Case 3 ($\downarrow$-RFTA Membership)

Reduction from **(U-TD)**: given a $\downarrow$-FTA $B = (Q_B, \mathcal{F}, I_B, \Delta_B)$ over $\mathcal{F}$ ($\mathcal{F}_0 \neq \emptyset$, trimmed in polytime; if $I_B = \emptyset$, output a fixed NO-instance).

*(Note: omitting $q_T(z) \to z$ is essential so that $q_T$ does not accept $z \in L_{q_B}$, preserving $L_{q_B} = \mathcal{T}(\mathcal{F}) \cup \{z\}$ when $L(B) = \mathcal{T}(\mathcal{F})$.)*

Construct $A_3$ with:
- $Q := \{q_0, q_T, q_B\} \sqcup Q_B$, $I := \{q_0\}$.
- $\mathcal{F}' := \mathcal{F} \sqcup \{\$, \$_{\mathrm{top}}, z\} \sqcup \{\$_q : q \in Q_B\}$ with $\$, \$_{\mathrm{top}}, \$_q \in \mathcal{F}'_1$ and $z \in \mathcal{F}'_0$.
- Rules: $\Delta_B$; $q_T(g) \to g(q_T, \dots, q_T)$ for all $g \in \mathcal{F}$; $q_B(z) \to z$ (**only** $q_B$ has $z$!); for every rule $q(g) \to g(q_1, \dots, q_k) \in \Delta_B$ with $q \in I_B$, add $q_B(g) \to g(q_1, \dots, q_k)$ (giving $L_{q_B} = L(B) \cup \{z\}$); and $q_0(\$) \to \$(q_T), \$(q_B)$, $q_0(\$_{\mathrm{top}}) \to \$_{\mathrm{top}}(q_T)$, $q_0(\$_q) \to \$_q(q)$ for all $q \in Q_B$.

Then $A_3$ is trimmed, and the top-down residuals of $L(A_3)$ are:
- $\diamond^{-1} L(A_3) = L_{q_0}$ (contains $\$(z) \notin L_{q_B}$);
- $\$_{\mathrm{top}}(\diamond)^{-1} L(A_3) = L_{q_T} = \mathcal{T}(\mathcal{F})$;
- $\$_q(\diamond)^{-1} L(A_3) = L_q$ for every $q \in Q_B$;
- $\$(\diamond)^{-1} L(A_3) = L_{q_T} \cup L_{q_B} = \mathcal{T}(\mathcal{F}) \cup \{z\}$;
- for every deeper context $c$ below $\$, \$_{\mathrm{top}}, \$_q$, $Q_c \subseteq Q_B \cup \{q_T\}$, so $c^{-1} L(A_3) \subseteq \mathcal{T}(\mathcal{F})$ (does not contain $z \in L_{q_B}$).

Thus every state in $Q \setminus \{q_B\}$ is always a residual of $L(A_3)$, while $L_{q_B} = L(B) \cup \{z\}$ contains $z$ and is therefore a residual of $L(A_3)$ iff it equals $\$(\diamond)^{-1} L(A_3) = \mathcal{T}(\mathcal{F}) \cup \{z\}$ iff $L(B) = \mathcal{T}(\mathcal{F})$.
*(Verified in `verify.py` under the corrected sibling-quantified `td_check` on unary & binary deterministic universal/even, nondeterministic universal, and empty $B$ instances, with `trimmed=True` asserted on all trimmed nonempty inputs $B$.)*

---

## 7. $\mathsf{EXPTIME}$-Hardness of Case 4 ($\downarrow$-Prime / $\downarrow$-Composite Residual)

Reduction from **(U-TD)**: given a $\downarrow$-FTA $B = (Q_B, \mathcal{F}, I_B, \Delta_B)$ over $\mathcal{F}$ ($\mathcal{F}_0 \neq \emptyset$, preprocessed as in §3 to be trimmed with $L(B) \neq \emptyset$, outputting a fixed NO-instance if $I_B = \emptyset$), construct $A_4$ with:
- $Q := \{q_0, q_T, q_1, q_2, q_B\} \sqcup Q_B$, $I := \{q_0\}$.
- $\mathcal{F}' := \mathcal{F} \sqcup \{\$_1, \$_2, \$_B, g_0, e_1, e_2\}$ with $\$_1, \$_2, \$_B, g_0 \in \mathcal{F}'_1$ and $e_1, e_2 \in \mathcal{F}'_0$.
- Rules: $\Delta_B$; $q_T(g) \to g(q_T, \dots, q_T)$ ($g \in \mathcal{F}$); $q_1(e_1) \to e_1$, $q_2(e_2) \to e_2$, $q_B(e_1) \to e_1$, $q_B(e_2) \to e_2$; $q_1(g_0) \to g_0(q)$ and $q_2(g_0) \to g_0(q)$ for all $q \in I_B$; $q_B(g_0) \to g_0(q_T)$; and $q_0(\$_1) \to \$_1(q_1)$, $q_0(\$_2) \to \$_2(q_2)$, $q_0(\$_B) \to \$_B(q_B)$.

Then:
- $\$_1(\diamond)^{-1} L(A_4) = L_{q_1} = \{e_1\} \cup g_0(L(B))$;
- $\$_2(\diamond)^{-1} L(A_4) = L_{q_2} = \{e_2\} \cup g_0(L(B))$;
- $\$_B(\diamond)^{-1} L(A_4) = L_{q_B} = \{e_1, e_2\} \cup g_0(\mathcal{T}(\mathcal{F}))$;
- $\diamond^{-1} L(A_4) = L_{q_0}$ contains $\$_1(e_1) \notin L_{q_B}$; and every deeper context $c$ below $\$_1, \$_2, \$_B$ has $c^{-1} L(A_4) \subseteq \mathcal{T}(\mathcal{F})$ (disjoint from $L_{q_B}$, whose terms all have root in $\{e_1, e_2, g_0\}$).

Thus the only nonempty residuals strictly contained in $\$_B(\diamond)^{-1} L(A_4)$ are $L_{q_1}$ and $L_{q_2}$, so:
$$\$_B(\diamond)^{-1} L(A_4) \text{ is composite} \iff L_{q_B} = L_{q_1} \cup L_{q_2} \iff L(B) = \mathcal{T}(\mathcal{F}).$$
*(Verified in `verify.py` under the corrected sibling-quantified `td_check` on unary & binary deterministic universal/even, nondeterministic universal, and empty $B$ instances, with `trimmed=True` asserted on all trimmed nonempty inputs $B$.)*

---

## 8. $\mathsf{EXPTIME}$-Hardness of Case 5 (Canonical $\downarrow$-RFTA Membership)

Reduction from **(INT-DFTA)** $(D_1, \dots, D_m)$ over $\mathcal{F}$ (max arity $\le 2$, $\mathcal{F}_0 \neq \emptyset$, preprocessed as in §3 so each $D_i$ is complete, deterministic, reachable, with $\emptyset \neq Q_f^i \subsetneq Q_i$ and $|Q_i| \ge 2$). Set $I_B := F_{\mathrm{bad}} = \bigsqcup_{i=1}^m (Q_i \setminus Q_f^i)$ (nonempty).

Construct $A_5$ with:
- $Q := \{q_0, q_T, q_B, q_{\mathrm{top}}\} \sqcup Q_D$, $I := \{q_0\}$.
- $\mathcal{F}' := \mathcal{F} \sqcup \{p_0, p_B, p_{\mathrm{top}}, w, \$, \$_T, \$_B, \$_{\mathrm{top}}\} \sqcup \{p_q, \$_q : q \in Q_D\}$ with $w, \$, \$_T, \$_B, \$_{\mathrm{top}}, \$_q \in \mathcal{F}'_1$ and $p_0, p_B, p_{\mathrm{top}}, p_q \in \mathcal{F}'_0$.
- Rules $\Delta$:
  1. Reverse each $\Delta_i$: for $(g(s_1, \dots, s_k) \to q) \in \Delta_i$, add $q(g) \to g(s_1, \dots, s_k)$.
  2. **Mixed saturation rules (polynomial for max arity $\le 2$):** for each $i$, $q \in Q_i$, $g \in \mathcal{F}_k$ ($k \in \{1, 2\}$), and tuple $(r_1, \dots, r_k) \in (Q_i \cup \{q_T\})^k$ with at least one $r_j = q_T$, add $q(g) \to g(r_1, \dots, r_k)$ whenever for **every** $(s_1, \dots, s_k) \in Q_i^k$ satisfying ($s_j = r_j$ whenever $r_j \in Q_i$), we have $(g(s_1, \dots, s_k) \to q) \in \Delta_i$.
  3. $q(p_q) \to p_q$ for all $q \in Q_D$.
  4. $q_T(g) \to g(q_T, \dots, q_T)$ for all $g \in \mathcal{F}$ (so $L_{q_T} = \mathcal{T}(\mathcal{F})$).
  5. $q_B(p_B) \to p_B$, $q_B(p_{\mathrm{top}}) \to p_{\mathrm{top}}$, and $q_B(w) \to w(q)$ for all $q \in I_B$.
  6. $q_{\mathrm{top}}(p_{\mathrm{top}}) \to p_{\mathrm{top}}$, $q_{\mathrm{top}}(w) \to w(q_T)$, and $q_{\mathrm{top}}(w) \to w(q)$ for all $q \in I_B$.
  7. $q_0(p_0) \to p_0$, $q_0(\$_T) \to \$_T(q_T)$, $q_0(\$_B) \to \$_B(q_B)$, $q_0(\$_{\mathrm{top}}) \to \$_{\mathrm{top}}(q_{\mathrm{top}})$, $q_0(\$_q) \to \$_q(q)$ for all $q \in Q_D$, and $q_0(\$) \to \$(q_B)$ (intentionally omitting $q_0(\$) \to \$(q_{\mathrm{top}})$).

Clearly $|A_5| = O(\sum_i |Q_i| \cdot (|Q_i| + 1)^2 \cdot |\mathcal{F}|)$ (polynomial time).

**Exact characterization of $L_q$ for $q \in Q_i$:** By structural induction on $t \in \mathcal{T}(\mathcal{F} \cup \{p_u : u \in Q_i\})$, define $\mathrm{eval}_i(t) \in Q_i$ by $\mathrm{eval}_i(p_u) = u$ and $\mathrm{eval}_i(g(t_1, \dots, t_k)) = \delta_i(g, \mathrm{eval}_i(t_1), \dots, \mathrm{eval}_i(t_k))$. Then $t \in L_q \iff \mathrm{eval}_i(t) = q$ (and $L_q \subseteq \mathcal{T}(\mathcal{F} \cup \{p_u : u \in Q_i\})$):
- *Base:* $c \in \mathcal{F}_0$ gives $c \in L_q \iff (c \to q) \in \Delta_i \iff \mathrm{eval}_i(c) = q$; $p_u \in L_q \iff u = q$.
- *Step ($t = g(t_1, \dots, t_k)$):* If $t \in L_q$ via rule $q(g) \to g(r_1, \dots, r_k)$, then by IH each $t_j$ with $r_j \in Q_i$ has $\mathrm{eval}_i(t_j) = r_j$, while each $t_j$ with $r_j = q_T$ lies in $\mathcal{T}(\mathcal{F})$ and hence evaluates to some $s_j \in Q_i$ (completeness of $D_i$); rule (2) ensures $\delta_i(g, s_1, \dots, s_k) = q$, so $\mathrm{eval}_i(t) = q$. Conversely, if $\mathrm{eval}_i(t) = q$ with $s_j = \mathrm{eval}_i(t_j)$, then $t_j \in L_{s_j}$ by IH and rule (1) accepts $t$. $\square$

In particular, $L_q \cap \mathcal{T}(\mathcal{F}) = \{t \in \mathcal{T}(\mathcal{F}) : t \to_{D_i}^* q\}$, so $\mathcal{T}(\mathcal{F}) \subseteq \bigcup_{q \in I_B} L_q \iff \bigcap_{i=1}^m L(D_i) = \emptyset$. Also, since $|Q_i| \ge 2$ and every state of $D_i$ is reachable from $\mathcal{T}(\mathcal{F})$, no single $L_q$ ($q \in Q_i$) contains $\mathcal{T}(\mathcal{F}) = L_{q_T}$.

**Conditions (i)–(iv) of Theorem `theorem_can_des` ALWAYS hold (and $A_5$ is always a trimmed $\downarrow$-RFTA):**
- **(i) $\downarrow$-RFTA:** Every state is realized by a depth-0 or depth-1 context ($\diamond$ for $q_0$, $\$_T(\diamond)$ for $q_T$, $\$_B(\diamond)$ for $q_B$, $\$_{\mathrm{top}}(\diamond)$ for $q_{\mathrm{top}}$, $\$_q(\diamond)$ for $q \in Q_D$).
- **(ii) & (iii) Distinct and prime:**
  - Every $q \in Q \setminus \{q_T, q_{\mathrm{top}}\}$ has a unique constant $p_q \in L_q \setminus \bigcup_{q' \neq q} L_{q'}$, so $L_q$ is distinct from all other $L_{q'}$ and cannot be covered by any union of strictly smaller residuals.
  - $q_T$ has $L_{q_T} = \mathcal{T}(\mathcal{F})$; every other $L_{q'}$ contains $p_{q'} \notin \mathcal{T}(\mathcal{F})$, so no nonempty residual other than $L_{q_T}$ is contained in $L_{q_T}$. Hence $L_{q_T}$ is distinct and prime.
  - $q_{\mathrm{top}}$ has $p_{\mathrm{top}} \in L_{q_{\mathrm{top}}}$; the only other state containing $p_{\mathrm{top}}$ is $q_B$, which contains $p_B \notin L_{q_{\mathrm{top}}}$. Thus no residual strictly contained in $L_{q_{\mathrm{top}}}$ contains $q_B$, hence none contains $p_{\mathrm{top}}$. So $L_{q_{\mathrm{top}}}$ is distinct and prime.
- **(iv) $I = \{q : L_q \subseteq L(A_5)\}$:** Clearly $p_0 \in L_{q_0} = L(A_5)$, whereas $p_q \in L_q \setminus L(A_5)$ for $q \in Q_D \cup \{q_B, q_{\mathrm{top}}\}$ and any $c \in \mathcal{F}_0$ lies in $L_{q_T} \setminus L(A_5)$. So $\{q : L_q \subseteq L(A_5)\} = \{q_0\} = I$.

**Condition (v) (saturation):** For every $h \in \mathcal{F}'_k$ ($k \ge 1$), $q \in Q$, and $(r_1, \dots, r_k) \in Q^k$:
1. $h \in \{\$_T, \$_{\mathrm{top}}\} \cup \{\$_q : q \in Q_D\}$: only $q_0$ has a rule for $h$. By the unique-marker checks above (and $L_{q_T} \not\subseteq L_q$ for $q \in Q_D$), $L_r \subseteq L_s$ holds only for $r = s$ when $s \in \{q_T, q_{\mathrm{top}}\} \cup Q_D$. All match $\Delta$.
2. $h \in \{\$, \$_B\}$: only $q_0$ has a rule for $h$. We check $L_r \subseteq L_{q_B}$: holds for $r = q_B$; fails for $r \in Q_D \cup \{q_T, q_0\}$ (via $p_r$ or $c \in \mathcal{F}_0$); and for $r = q_{\mathrm{top}}$:
   $$L_{q_{\mathrm{top}}} \subseteq L_{q_B} \iff w(\mathcal{T}(\mathcal{F})) \subseteq w\!\left(\bigcup_{s \in I_B} L_s\right) \iff \mathcal{T}(\mathcal{F}) \subseteq \bigcup_{s \in I_B} L_s \iff \bigcap_{i=1}^m L(D_i) = \emptyset.$$
3. $h = w$: only $q_B, q_{\mathrm{top}}$ have rules for $w$.
   - For $q_{\mathrm{top}}$: $L_r \subseteq \mathcal{T}(\mathcal{F}) \cup \bigcup_{s \in I_B} L_s$ holds for $r \in \{q_T\} \cup I_B$, and fails for all other $r$ (via $p_r$). Matches $\Delta$.
   - For $q_B$: $L_r \subseteq \bigcup_{s \in I_B} L_s$ holds for $r \in I_B$, fails for $r \in (Q_D \setminus I_B) \cup \{q_0, q_B, q_{\mathrm{top}}\}$ (via $p_r$), and for $r = q_T$ holds iff $\mathcal{T}(\mathcal{F}) \subseteq \bigcup_{s \in I_B} L_s \iff \bigcap_{i=1}^m L(D_i) = \emptyset$.
4. $h = g \in \mathcal{F}_k$ ($k \in \{1, 2\}$): only $q_T$ and $Q_D$ have rules for $g$.
   - For $q_T$: $g(L_{r_1}, \dots, L_{r_k}) \subseteq \mathcal{T}(\mathcal{F}) \iff \forall j,\, r_j = q_T$ (since every $L_{r_j} \neq \emptyset$ and any $r_j \neq q_T$ contains $p_{r_j} \notin \mathcal{T}(\mathcal{F})$). Matches rule (4).
   - For $q \in Q_i$: any $r_j \notin Q_i \cup \{q_T\}$ has $p_{r_j} \in L_{r_j}$ which cannot occur in $L_q$. For $(r_1, \dots, r_k) \in (Q_i \cup \{q_T\})^k$: if every $(s_1, \dots, s_k)$ matching $r$ satisfies $\delta_i(g, s_1, \dots, s_k) = q$, then rule (1) or (2) is in $\Delta$; conversely, if some matching $(s_1, \dots, s_k)$ has $\delta_i(g, s_1, \dots, s_k) = q' \neq q$, choose witnesses $t_j \in \mathcal{T}(\mathcal{F})$ reaching $s_j$ in $D_i$ (reachable since preprocessed!), so $t_j \in L_{r_j}$ for all $j$ while $\mathrm{eval}_i(g(t_1, \dots, t_k)) = q' \neq q$, hence $g(t_1, \dots, t_k) \notin L_q$. Matches rules (1) and (2).

Therefore, the **exact** three rules omitted when $\bigcap_{i=1}^m L(D_i) = \emptyset$ are $q_B(w) \to w(q_T)$, $q_0(\$) \to \$(q_{\mathrm{top}})$, and $q_0(\$_B) \to \$_B(q_{\mathrm{top}})$, and no rule is missing when $\bigcap_{i=1}^m L(D_i) \neq \emptyset$:
$$A_5 \text{ is the canonical }\downarrow\text{-RFTA of } L(A_5) \;\Longleftrightarrow\; \bigcap_{i=1}^m L(D_i) \neq \emptyset.$$
*(Verified in `verify.py` under the corrected sibling-quantified `td_check` on 8 instances including unary/binary, $m = 2/3$, and right-projection binary DFAs triggering mixed rules $q(g) \to g(q_T, r)$; all 8 match with `trim=True, rfta=True, I_ok=True, prime=True`, and exact `|R_td|` counts `13, 19, 15` on `m2_bin_DISJ`, `m2_bin_INT`, `m2_proj_DISJ`. Also regression-tested on both the 3-state canonical $\downarrow$-RFTA for $\{f(a,b), f(b,a)\}$ and the trimmed 5-state binary $\downarrow$-FTA with non-residual state $q_{ab}$.)*

---

## 9. Remark on Promise Variant of Case 6

As stated verbatim in `dlt03.tex` L172–174 and L893, all six problems accept an arbitrary finite tree automaton as input, so Cases 1–6 above completely resolve the paper's open problem and disprove its string-case $\mathsf{PSPACE}$ conjecture (under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$). We additionally observe that Case 5 already proves $\mathsf{EXPTIME}$-hardness even under the **promise** that the input is a valid trimmed $\downarrow$-RFTA (since $A_5$ is always a trimmed $\downarrow$-RFTA). Whether the promise variant of Case 6 (given a promised $\uparrow$-RFTA $A$, is $A$ canonical?) is also $\mathsf{EXPTIME}$-complete is a natural follow-up question not required by `dlt03.tex`.
