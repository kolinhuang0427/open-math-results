# Proof of Caminada's Conjecture 1 on Minimal-Length Grounded Discussions

## Conjecture Proved

From Martin Caminada, *"A Discussion Protocol for Grounded Semantics (proofs)"*, Technical Report, University of Aberdeen, 2015 (§3.3 *"Efficiency (Communication)"*, p. 14; companion proofs report to *TAFA 2015*, LNCS 9524, pp. 59–73):

> "**Conjecture 1.** Let $AF = (Ar, att)$ be an argumentation framework and $A \in Ar$. Let $Lab$ be a strongly admissible labelling that labels $A$ *in* and that has a minimal size among all strongly admissible labellings that label $A$ *in*. When following a smallest number strategy based on $Lab$, the resulting discussion for main argument $A$ will have minimal length among all discussions for $A$ that are won by the proponent."

Here $AF = (Ar, att)$ is finite (Definition 1), the size of a labelling $Lab$ is $|in(Lab) \cup out(Lab)|$ (Footnote 1, p. 2), and the Grounded Discussion Game (GDG), termination, winning condition, $Lab_P$, $Lab_O$, and min-max numbering $\mathrm{MM}_{Lab}$ are given in Definitions 4–8 (pp. 2–8). *(In Footnote 3, p. 6, the preconditions read: `CONCEDE(B)` is applicable iff `HTB(B)` occurred, every attacker $A'$ of $B$ has `RETRACT(A')`, and `CONCEDE(B)` has not occurred; `RETRACT(B)` is applicable iff `CB(B)` occurred, some attacker $A'$ of $B$ has `CONCEDE(A')`, and `RETRACT(B)` has not occurred — matching the prose specification on p. 5.)*

---

## Theorem

Let $AF = (Ar, att)$ be a finite argumentation framework, let $A \in Ar$, and let $Lab$ be a strongly admissible labelling of $AF$ with $Lab(A) = \mathrm{in}$ minimizing $|in(Lab) \cup out(Lab)|$ among all strongly admissible labellings that label $A$ `in`.
1. Every terminated GDG discussion $D^*$ for main argument $A$ in which the proponent follows a lowest-number (smallest-number) strategy based on $Lab$ is won by the proponent, satisfies $Lab_O(D^*) = Lab_P(D^*) = Lab$, and has exact length $2 \cdot |in(Lab) \cup out(Lab)|$.
2. Every terminated GDG discussion $D$ for main argument $A$ that is won by the proponent has length at least $2 \cdot |in(Lab) \cup out(Lab)|$.

Consequently, $D^*$ has minimal length among all GDG discussions for $A$ that are won by the proponent.

---

## Proof

Write $\mathrm{MM} := \mathrm{MM}_{Lab}$. Because $Lab$ is strongly admissible, $\mathrm{MM}(X) \in \mathbb{N}_{\ge 1}$ is finite for every $X \in in(Lab) \cup out(Lab)$ and satisfies:
- if $Lab(X) = \mathrm{in}$, then $Lab(B) = \mathrm{out}$ and $\mathrm{MM}(B) < \mathrm{MM}(X)$ for every attacker $B$ of $X$;
- if $Lab(X) = \mathrm{out}$, then there exists an attacker $Z$ of $X$ with $Lab(Z) = \mathrm{in}$ and $\mathrm{MM}(Z) = \mathrm{MM}(X) - 1 < \mathrm{MM}(X)$ (so any lowest-number `in`-labelled attacker $Z$ of $X$ satisfies $\mathrm{MM}(Z) < \mathrm{MM}(X)$).

### Part 1: Upper bound $|D^*| = 2 \cdot |in(Lab) \cup out(Lab)|$

Let $D^* = [M_1, \dots, M_m]$ be any terminated GDG discussion with $M_1 = \mathrm{HTB}(A)$ in which the proponent plays a lowest-number strategy based on $Lab$: whenever `HTB` is to be played after `CB(B)`, the proponent selects an attacker $C$ of $B$ with $Lab(C) = \mathrm{in}$ minimizing $\mathrm{MM}(C)$. We check that Lemmas 4–8 and Theorems 6–7 of Caminada (2015) hold verbatim with $Lab_{gr}$ replaced by $Lab$:

1. **Boundedness (Lemma 4 for $Lab$):** By induction on moves, every $\mathrm{HTB}(X)$ in $D^*$ has $X \in in(Lab)$ and every $\mathrm{CB}(Y)$ has $Y \in out(Lab)$. (Base: $A \in in(Lab)$ by hypothesis. `CB` step: $Y$ attacks some earlier $\mathrm{HTB}(X)$ with $X \in in(Lab)$, so $Y \in out(Lab)$ by admissibility of $Lab$. `HTB` step: the preceding move is $\mathrm{CB}(Y)$ with $Y \in out(Lab)$, so $Y$ has at least one `in`-labelled attacker in $Lab$, hence the strategy is well-defined and chooses $X \in in(Lab)$.)
2. **Strict $\mathrm{MM}$-descent (Lemmas 5 and 6 for $Lab$):** By simultaneous induction on the prefix length $t \le m$, we verify:
   - **(L5)** After any move $M_i = \mathrm{HTB}(X)$, every `HTB(Z)` or `CB(Z)` move at index $k \in (i, t]$ played before any `CONCEDE(X)` satisfies $\mathrm{MM}(Z) < \mathrm{MM}(X)$.
   - **(L6)** After any move $M_i = \mathrm{CB}(Y)$, every `HTB(Z)` or `CB(Z)` move at index $k \in (i, t]$ played before any `RETRACT(Y)` satisfies $\mathrm{MM}(Z) < \mathrm{MM}(Y)$.

   *Base ($t = 1$):* vacuous. *Step ($t \to t+1$):* Only `HTB` and `CB` moves need checking.
   - If $M_{t+1} = \mathrm{CB}(Z)$: by `STEP (CB)`, $Z$ attacks the last unconceded $\mathrm{HTB}(W)$ move (at some index $j \le t$). Then $W \in in(Lab)$, so $\mathrm{MM}(Z) < \mathrm{MM}(W)$.
     - For **(L5)** at any unconceded $M_i = \mathrm{HTB}(X)$ ($i \le t$): we cannot have $j < i$ (else $M_i$, not $M_j$, would be the last unconceded `HTB` move). Thus either $j = i$ (so $\mathrm{MM}(W) = \mathrm{MM}(X)$) or $j > i$ (so $\mathrm{MM}(W) < \mathrm{MM}(X)$ by IH **(L5)**). In both cases $\mathrm{MM}(Z) < \mathrm{MM}(W) \le \mathrm{MM}(X)$.
     - For **(L6)** at any unretracted $M_i = \mathrm{CB}(Y)$ ($i \le t$): we already have $\mathrm{MM}(Z) < \mathrm{MM}(W)$ (and if $j > i$, $\mathrm{MM}(W) < \mathrm{MM}(Y)$ by IH **(L6)**). We cannot have $j < i$: let $M_{j_0} = \mathrm{HTB}(W_0)$ be the move to which $M_i = \mathrm{CB}(Y)$ replied (so $j_0 < i$ was the last unconceded `HTB` at time $i$). Since $M_j$ is unconceded at time $t \ge i$, it was unconceded at time $i$, ruling out $j_0 < j < i$. If $j \le j_0$, then every `HTB` move after $M_{j_0}$ must have been conceded by time $t$ (for $M_j$ to be the last unconceded `HTB` at time $t$). Now at step $i$, `STEP (CB)` ensured no `CONCEDE` or `RETRACT` was applicable, and playing `CB(Y)` does not allow an immediate `CB`, nor can it trigger `RETRACT(Y)` (else since $i+1 \le t$ and no other `CONCEDE`/`RETRACT` is applicable, we would have $M_{i+1} = \mathrm{RETRACT}(Y)$, contradicting that $M_i = \mathrm{CB}(Y)$ is unretracted at time $t$); nor does `CB(Y)` trigger any `CONCEDE`. Thus $M_{i+1}$ must be an `HTB(W')` move (with $W'$ attacking $Y$, and $i+1 \le t$ since $M_{t+1}$ is `CB`). Because $i+1 > j_0$, `CONCEDE(W')` must have occurred before step $t+1$. Since $W'$ attacks $Y$ and `STEP (CB)` at step $t+1$ requires no `RETRACT` move to be applicable, `RETRACT(Y)` must already have occurred by time $t$, contradicting that $M_i = \mathrm{CB}(Y)$ is unretracted.
   - If $M_{t+1} = \mathrm{HTB}(Z)$: by `STEP (HTB)`, $M_t = \mathrm{CB}(W)$ for some $W \in out(Lab)$, and $Z$ is a lowest-$\mathrm{MM}$ `in`-labelled attacker of $W$, so $\mathrm{MM}(Z) < \mathrm{MM}(W)$.
     - For **(L5)** at any unconceded $M_i = \mathrm{HTB}(X)$ ($i \le t$): since $M_t$ is `CB`, $t > i$, so IH **(L5)** gives $\mathrm{MM}(W) < \mathrm{MM}(X)$, hence $\mathrm{MM}(Z) < \mathrm{MM}(W) < \mathrm{MM}(X)$.
     - For **(L6)** at any unretracted $M_i = \mathrm{CB}(Y)$ ($i \le t$): either $t = i$ ($\mathrm{MM}(W) = \mathrm{MM}(Y)$) or $t > i$ ($\mathrm{MM}(W) < \mathrm{MM}(Y)$ by IH **(L6)**); in both cases $\mathrm{MM}(Z) < \mathrm{MM}(W) \le \mathrm{MM}(Y)$.

3. **No `HTB-CB` repeats (Lemma 7 for $Lab$):**
   - No argument receives both `HTB` and `CB`, since $in(Lab) \cap out(Lab) = \emptyset$.
   - Consider the earliest index $t+1$ creating an `HTB-CB` repeat:
     - If $M_{t+1} = \mathrm{HTB}(X)$, it replies to $M_t = \mathrm{CB}(Y)$ with $X$ attacking $Y$; since $t+1$ is the first repeat, `CB(Y)` did not occur before step $t$, so `RETRACT(Y)` has not occurred yet; yet `CONCEDE(X)` occurred before step $t+1$ (by **(L5)**), making `RETRACT(Y)` applicable at step $t+1$, contradicting `STEP (HTB)`.
     - If $M_{t+1} = \mathrm{CB}(Y)$, then by **(L6)**, `RETRACT(Y)` occurred earlier, contradicting the precondition of `STEP (CB)` that `RETRACT(Y)` has not occurred.

4. **Proponent wins and $Lab_O(D^*) = Lab_P(D^*) = Lab$ (Theorem 6, Lemma 8, Theorem 7 for $Lab$):**
   - By Theorem 3, $D^*$ terminates in finitely many steps. Since no `HTB-CB` repeats occur, $D^*$ cannot terminate on `CB(Y)` (if no `CONCEDE`/`RETRACT` is applicable, $Y \in out(Lab)$ has an `in`-labelled attacker in $Lab$, so `STEP (HTB)` is applicable) nor on `HTB(X)` (since `CONCEDE(X)` or `CB(B)` for some unretracted attacker $B$ of $X$ is applicable). Thus the last move is `CONCEDE` or `RETRACT`.
   - Every `HTB(X)` in $D^*$ must have a matching `CONCEDE(X)`: otherwise take the last unconceded `HTB(X)` in $D^*$; since no `CB` is applicable, every attacker $B$ of $X$ has already been retracted, making `CONCEDE(X)` applicable — contradicting termination. In particular, `CONCEDE(A)` occurs in $D^*$, so $P$ wins $D^*$.
   - Every `CB(Y)` in $D^*$ replied to some `HTB(X)` attacked by $Y$; since `CONCEDE(X)` occurred, its precondition guarantees `RETRACT(Y)` occurred. Conversely, `CONCEDE(X)` implies `HTB(X)` and `RETRACT(Y)` implies `CB(Y)`. Hence $Lab_O(D^*) = Lab_P(D^*)$.
   - Since there are no `HTB-CB` repeats, each $X \in in(Lab_O(D^*))$ appears in exactly one `HTB(X)` and exactly one `CONCEDE(X)`, and each $Y \in out(Lab_O(D^*))$ appears in exactly one `CB(Y)` and exactly one `RETRACT(Y)`, with $in(Lab_O(D^*)) \cap out(Lab_O(D^*)) = \emptyset$. Therefore
     $$
     |D^*| = 2 \cdot |in(Lab_O(D^*)) \cup out(Lab_O(D^*))|.
     $$
   - By Theorem 4, $Lab_O(D^*)$ is strongly admissible, and $A \in in(Lab_O(D^*))$. By step 1 above, $in(Lab_O(D^*)) = in(Lab_P(D^*)) \subseteq in(Lab)$ and $out(Lab_O(D^*)) = out(Lab_P(D^*)) \subseteq out(Lab)$. By minimality of $|in(Lab) \cup out(Lab)|$ among all strongly admissible labellings labelling $A$ `in`, we must have $Lab_O(D^*) = Lab$, and hence
     $$
     |D^*| = 2 \cdot |in(Lab) \cup out(Lab)|.
     $$

### Part 2: Lower bound $|D| \ge 2 \cdot |in(Lab) \cup out(Lab)|$ for every winning discussion

Let $D = [M_1, \dots, M_r]$ be **any** terminated GDG discussion for main argument $A$ that is won by the proponent (under any choices of moves by $P$ and $O$, including discussions that terminate due to an `HTB-CB` repeat after `CONCEDE(A)`).

1. By Definition 7, $D$ contains `CONCEDE(A)`, so $A \in in(Lab_O(D))$.
2. By Theorem 4 (which requires no absence of `HTB-CB` repeats — indeed, if $M_r$ triggers an `HTB-CB` repeat then $M_r$ must be `HTB` or `CB`, so $[M_1, \dots, M_{r-1}]$ has no `HTB-CB` repeats and has the exact same `CONCEDE` and `RETRACT` moves as $D$), $Lab_O(D)$ is a well-defined strongly admissible labelling with $in(Lab_O(D)) \cap out(Lab_O(D)) = \emptyset$ (Lemma 3).
3. By the minimality hypothesis on $Lab$,
   $$
   |in(Lab_O(D)) \cup out(Lab_O(D))| \ge |in(Lab) \cup out(Lab)|.
   $$
4. Now count moves in $D$:
   - For each $X \in in(Lab_O(D))$, $D$ contains `CONCEDE(X)` (Definition 8), and by the precondition of `CONCEDE(X)` (Definition 6), $D$ also contains `HTB(X)`.
   - For each $Y \in out(Lab_O(D))$, $D$ contains `RETRACT(Y)` (Definition 8), and by the precondition of `RETRACT(Y)` (Definition 6), $D$ also contains `CB(Y)`.
   Since the four move types are distinct and arguments within each set $in(Lab_O(D))$ and $out(Lab_O(D))$ are distinct (and the two sets are disjoint), these yield at least $2 \cdot |in(Lab_O(D))| + 2 \cdot |out(Lab_O(D))|$ distinct indices in $\{1, \dots, r\}$. Therefore
   $$
   |D| = r \ge 2 \cdot |in(Lab_O(D)) \cup out(Lab_O(D))| \ge 2 \cdot |in(Lab) \cup out(Lab)| = |D^*|.
   $$

This proves Conjecture 1. $\square$

*(Remark: Equality holds if and only if $D$ has no `HTB-CB` repeats, no un-conceded `HTB`, no un-retracted `CB`, and $Lab_O(D)$ has minimum size among strongly admissible labellings labelling $A$ `in`.)*

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/caminada-2015-gdg-min-length/verify.py
```
Exact zero-float implementation of Definition 6 (Caminada 2015) checking:
- `AF_ex` (p. 3), `AF_ex3` (p. 14), Figure 1 (`strong_adm_AAC.pdf`, p. 4, incl. $E \leftrightarrow F$), Figure 4 (`strong_adm_AAC.pdf`, p. 22);
- all minimal-size strongly admissible labellings, exact length $2 \cdot |in(Lab) \cup out(Lab)|$ under lowest-number strategy with randomized opponent choices, and exact brute-force BFS over **all** legal GDG discussions (including non-lowest-number `P` moves and `HTB-CB`-repeat endings) on 150 random AFs ($n \in \{3..6\}$). Exits `0` and prints `PASS`.
