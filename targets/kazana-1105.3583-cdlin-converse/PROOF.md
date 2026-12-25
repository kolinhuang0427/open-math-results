# Unconditional Separation of $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ from Total Time $O(|x| + |R(x)|)$

**Target:** Conjecture of Wojciech Kazana and Luc Segoufin, *"First-order query evaluation on structures of bounded degree"*, *Logical Methods in Computer Science* **7**(2:20):1–8, 2011 (`doi:10.2168/LMCS-7(2:20)2011`; VoR PDF `https://lmcs.episciences.org/903/pdf`, byte-identical to `arXiv:1105.3583v4` [cs.LO], `CC-BY-ND 2.0`), VoR §2.2, p. 4:

> *"In particular if $R$ is in $\mathrm{Constant-Delay}_{\mathrm{lin}}$ then the enumeration problem $R$ can be solved in time $O(|x| + |\{y : R(x, y)\}|)$. From the best of our knowledge it is not known whether the converse is true or not. We conjecture that it is not."*

(See also the informal restatement in VoR §1, p. 2. We prove the formal statement in Section 2.2 for general enumeration problems, i.e., binary relations $R$, unconditionally confirming the conjecture. The specialized question for fixed-schema first-order queries $\mathrm{Enum}_{\mathcal{C}}(\phi)$ over restricted classes $\mathcal{C}$ of finite structures is distinct and is not addressed here.)

---

## Main Theorem

**Theorem.** *In the uniform-cost addition Random Access Machine ($\mathrm{RAM}^+$) model — covering both the exact Durand–Grandjean (2007) [3] space-bounded model (where running time $T$ requires all addresses and register contents to be bounded by $O(T)$, and $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ requires space $O(|x|)$) and the unbounded-register $\mathrm{RAM}^+$ variant — there exists a binary relation $R \subseteq \{0, 1\}^* \times \mathbb{N}^3$ such that:*
1. *$R$ can be enumerated (without repetitions) in total time and space $O(|x| + |\{y : R(x, y)\}|)$ (in fact, $|\{y : R(x, y)\}| = |x|^2$ for every $x \in \{0, 1\}^*$, and every tuple $(b, i, j) \in R(x)$ satisfies $b \in \{0, 1\}$ and $0 \le i, j < |x|$, so every coordinate is $< \max(2, |x|) = O(|x|)$);*
2. *$R \notin \mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ (even if the constant-extra-memory restriction on the enumeration phase is dropped entirely).*

*Remark on output encoding (tuple output vs. bit-by-bit output).* Under the uniform-cost $\mathrm{RAM}^+$ model used in Kazana–Segoufin (2011) and Durand–Grandjean (2007) [3] (§1.2, p. 4), each solution $y = (b, i, j)$ is a $3$-tuple stored in three separate registers, each bounded by $\max(2, |x|) = O(|x|)$, printed in $O(1)$ time. Moreover, if one instead demands bit-by-bit binary output with total output size $\|R(x)\| := \sum_{y \in R(x)} |y|$, defining
$$R_{\mathrm{bin}}(x) := \{b\,\mathrm{bin}_\ell(i)\,\mathrm{bin}_\ell(j) : 0 \le i, j < n\}$$
for $n = |x| \ge 1$ (with $b = 1 \iff x \in L$, $\ell = \lceil \log_2 n \rceil$, and $R_{\mathrm{bin}}(\varepsilon) := \emptyset$) gives $\|R_{\mathrm{bin}}(x)\| = \Theta(n^2 \log n)$ for $n \ge 2$ (and $\|R_{\mathrm{bin}}(x)\| = 1$ for $n = 1$), total enumeration time and space $O(n^2 \log n) = O(|x| + \|R_{\mathrm{bin}}(x)\|)$ (for $n = 1$, $O(1)$), and the same contradiction because the very first output bit $b$ decides $x \in L$ in $O(n)$ time and $O(n)$ space.

*Remark on delay before the first output.* By the standard definition of $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ (Durand–Grandjean 2007; Bagan 2009; Segoufin 2013), the delay between the end of the $O(|x|)$-time precomputation phase and the first output, between any two consecutive outputs, and between the last output and halting are all bounded by a constant $O(1)$ (so the first output appears within total time $O(|x|) + O(1) = O(|x|)$). Note that the theorem uses no assumption on the extra memory of the enumeration phase.

---

## Step 1: Exact $\mathrm{RAM}^+$ Model

Following Grandjean (1996) and Durand–Grandjean (2007), a $\mathrm{RAM}^+$ machine $M$ consists of:
- A read-only input array $\mathrm{IN}[0 \dots n-1]$ holding the input $x \in \{0, 1\}^n$ (with length $n$ available via a `LOAD_LEN` instruction, or equivalently `LOAD_IN(a, b)` reading $\mathrm{IN}[r_b]$ for $r_b < n$ and $0$ otherwise);
- An infinite array of work registers $r_0, r_1, r_2, \dots \in \mathbb{N}$, all initialized to $0$;
- A finite list of instructions $\mathrm{prog}[0 \dots \ell-1]$, each taking unit time (uniform cost) from the instruction set:
  1. `ADD(a, b, c)`: $r_a := r_b + r_c$, `pc := pc + 1`.
  2. `SUB(a, b, c)`: $r_a := \max(r_b - r_c, 0)$, `pc := pc + 1`.
  3. `CONST(a, v)`: $r_a := v$ (fixed constant $v \in \mathbb{N}$), `pc := pc + 1`.
  4. `LOAD_LEN(a)`: $r_a := n$, `pc := pc + 1`.
  5. `LOAD_IN(a, b)`: $r_a := \mathrm{IN}[r_b]$ if $r_b < n$, else $0$; `pc := pc + 1`.
  6. `LOAD_IND(a, b)`: $r_a := r_{r_b}$, `pc := pc + 1`.
  7. `STORE_IND(a, b)`: $r_{r_a} := r_b$, `pc := pc + 1`.
  8. `JZERO(a, target)`: if $r_a = 0$ then `pc := target` else `pc := pc + 1`.
  9. `OUTPUT(a)`: emit the value of $r_a$, `pc := pc + 1`.
  10. `HALT`: stop execution.

Execution starts at `pc := 0` and halts on `HALT` or whenever `pc >= ell`. A machine *decides* a language $L \subseteq \{0, 1\}^*$ in time $T(n)$ if on every $x \in \{0, 1\}^n$ it halts within at most $T(n)$ steps, and its first emitted value is $1$ if $x \in L$ and $0$ if $x \notin L$.

**Note on constants.** Every $\mathrm{RAM}^+$ program $M$ is equivalent (up to a constant multiplicative factor in running time depending only on $M$) to one in which every `CONST(a, v)` instruction has $v \in \{0, 1\}$:
- Shift every direct register index $k$ to $k + 3$, reserving $r_0$ to hold $1$ permanently (set by an initial `CONST(0, 1)`), $r_1$ to hold $0$ permanently (set by `CONST(1, 0)`), and $r_2$ as a temporary address register. For `LOAD_IND(a, b)`, build the constant $3$ in $r_2$ via `CONST(2, 1); ADD(2, 2, 0); ADD(2, 2, 0)`, execute `ADD(2, b+3, 2)`, and execute `LOAD_IND(a+3, 2)` (and symmetrically for `STORE_IND(a, b)`), without touching any simulated register of $M$.
- Replace each `CONST(a, v)` with $v \ge 2$ by a binary double-and-add chain of length $\le 2\lfloor \log_2 v \rfloor + 1$ using `CONST(a+3, 1)`, `ADD(a+3, a+3, a+3)`, and `ADD(a+3, a+3, 0)` — using only constants in $\{0, 1\}$.
- Every jump target is remapped statically to the start of the expanded instruction (with out-of-range targets $\mathrm{target} \ge \ell$ remapped to the end of $M'$). Since the expansion is finite and depends only on $M$, if $M$ runs in time $c n + d$ (and, in the Durand–Grandjean model, with all addresses and register values bounded by $c n + d$) then the normalized program $M'$ runs in time $c' n + d'$ (and with all addresses and register values bounded by $c' n + d'$) for constants $c', d'$ depending only on $M$, producing the exact same output on every input $x$.

*(This remark also generalizes seamlessly if the $\mathrm{RAM}^+$ model is augmented with any fixed finite set of unit-cost arithmetic/bitwise instructions, such as multiplication, integer division, or shifts: adding those opcodes to the universal simulator below preserves $O(1)$ simulation overhead per step.)*

---

## Step 2: Self-Contained Time Hierarchy Lemma: $\mathrm{DTIME}_{\mathrm{RAM}^+}(n^2) \setminus \mathrm{DTIME}_{\mathrm{RAM}^+}(n) \ne \emptyset$

**Lemma.** *In both the Durand–Grandjean space-bounded $\mathrm{RAM}^+$ model (time $T$ with all addresses and register contents $\le O(T)$) and the unbounded-register $\mathrm{RAM}^+$ model, there exists a language $L \subseteq \{0, 1\}^*$ decidable by a $\mathrm{RAM}^+$ machine $D$ in time $O(n^2)$ (and space $O(n^2)$ in the Durand–Grandjean model) that is not decidable by any $\mathrm{RAM}^+$ machine in time $O(n)$ (and space $O(n)$ in the Durand–Grandjean model).*

*Proof.* Define a self-delimiting binary encoding $\mathrm{code}(M) \in \{0, 1\}^*$ for normalized $\mathrm{RAM}^+$ programs (with `CONST` values in $\{0, 1\}$):
- Encode any natural number $u \in \mathbb{N}$ (via standard MSB-first binary $b_1 \cdots b_t$, with $u = 0 \mapsto \mathtt{0}$) as $\mathrm{enc}(u) := b_1 b_1 \cdots b_t b_t \mathtt{01}$.
- Encode an instruction `(op, a, b, c)` (with `op` $\in \{0, \dots, 9\}$ written as a $4$-bit binary string $\mathrm{bin}_4(\mathrm{op})$, and unused arguments set to $0$) as $\mathtt{11}\,\mathrm{bin}_4(\mathrm{op})\,\mathrm{enc}(a)\,\mathrm{enc}(b)\,\mathrm{enc}(c)$.
- Encode $M = (\mathrm{instr}_0, \dots, \mathrm{instr}_{\ell-1})$ as the concatenation of the encoded instructions followed by the terminator $\mathtt{01}$.

For any normalized $M$ and any $k \ge 0$, the padded string $x = \mathrm{code}(M)\,0^k$ parses uniquely to $M$ regardless of $k$.

We give two explicit variants of the fixed universal diagonal $\mathrm{RAM}^+$ machine: $D_{\mathrm{DG}}$ for the **Durand–Grandjean space-bounded $\mathrm{RAM}^+$ model**, and $D_{\mathrm{unb}}$ for the **unbounded-register $\mathrm{RAM}^+$ model**. Both share the same disjoint memory layout and work on input $x \in \{0, 1\}^n$ as follows:

1. **Disjoint memory layout.**
   - Registers $0, \dots, 31$ are fixed scratch registers (holding `n`, `pos`, `prog_len`, `pc`, `steps`, `budget`, `op`, `a`, `b`, `c`, `addr`, `val`, `out`, `halted`, constants `0, 1, 2, 3, 4, 5, 7, 8, 9, 32`, etc.).
   - Instruction `pc` ($0 \le \mathrm{pc} < \mathrm{prog\_len}$) is stored as four words `(op, a, b, c)` at the **odd** addresses
     $$32 + 8\,\mathrm{pc} + 1,\quad 32 + 8\,\mathrm{pc} + 3,\quad 32 + 8\,\mathrm{pc} + 5,\quad 32 + 8\,\mathrm{pc} + 7.$$
   - Simulated register $r_j$ ($j \in \mathbb{N}$) of $M$ is stored at the **even** address
     $$32 + 2j.$$
   Every address formula uses only additions (`j + j`, `pc + pc`, etc.) — no multiplication or division — and the three regions $\{0, \dots, 31\}$, $\{32 + 2j : j \in \mathbb{N}\}$, and $\{32 + 8\mathrm{pc} + s : \mathrm{pc} \in \mathbb{N},\; s \in \{1, 3, 5, 7\}\}$ are pairwise disjoint for **all** natural numbers $j, \mathrm{pc} \in \mathbb{N}$. Moreover, all simulated registers start at $0$ automatically.

2. **Step and space budget ($O(n)$ steps).** Compute $\mathrm{budget} := n^2$ *before* parsing by initializing $\mathrm{budget} := 0$, $i := n$, and looping $n$ times adding $n$ to $\mathrm{budget}$ and subtracting $1$ from $i$. (Exact time: $O(n)$ steps.)

3. **Parsing phase ($O(n)$ steps).** Scan `IN[0 .. n-1]` from `pos := 0`:
   - While `pos + 1 < n` and `(IN[pos], IN[pos+1]) == (1, 1)`: advance `pos += 2`, read $4$ bits into `op` (requiring `pos + 4 <= n` and `op <= 9`), decode three numbers `a, b, c` via doubled-bit pairs (`00 -> 0`, `11 -> 1`, `01 -> stop`, rejecting `10` or premature EOF) by repeatedly executing `val := val + val + bit` — **in $D_{\mathrm{DG}}$ only**, after each doubling step require `val <= budget`, aborting to `parse_fail` if `val > budget` — require `b <= 1` if `op = 2` (`CONST`), store `(op, a, b, c)` at `32 + 8*prog_len + {1, 3, 5, 7}`, and increment `prog_len += 1`.
   - Require `pos + 1 < n` and `(IN[pos], IN[pos+1]) == (0, 1)`.
   - If any check fails (malformed prefix, or an operand exceeding `budget` in $D_{\mathrm{DG}}$), immediately emit `0` and halt.
   - Each loop iteration consumes at least $2$ input bits and executes $O(1)$ $\mathrm{RAM}^+$ instructions, so parsing runs in $O(n)$ total steps.

4. **Simulation phase ($O(n^2)$ steps).** Initialize `pc := 0`, `steps := 0`, `halted := 0`, `out := 0`. While `steps < budget` and `halted == 0`:
   - If `pc >= prog_len`, set `halted := 1` and break.
   - Fetch `(op, a, b, c)` from `32 + 8*pc + {1, 3, 5, 7}`.
   - Execute the instruction on the simulated registers `32 + 2*j` (dispatching on the 10 opcodes `0..9` via a constant-depth comparison chain; for `LOAD_LEN` use `LOAD_LEN`; for `LOAD_IN` use `LOAD_IN`; for `OUTPUT(a)` record `out := mem[32 + 2*a]` and set `halted := 1`; for `HALT` set `halted := 1`). **In $D_{\mathrm{DG}}$ only**, in `do_add` compute `val := mem[T2] + mem[T3]` and check `val <= budget`; if `val > budget`, do **not** write `val` into the simulated register, set `halted := 0`, and break immediately to Phase 5 (emitting `0`).
   - Increment `steps := steps + 1`.
   Each simulated step executes at most a fixed constant $C_{\mathrm{step}} = O(1)$ instructions (independent of $M$, $n$, and the register values of $M$). Hence Phase 4 executes at most $C_{\mathrm{step}} \cdot n^2 + O(1) = O(n^2)$ steps.

5. **Diagonal flip ($O(1)$ steps).** If `halted == 1` and `out == 0`, emit `1`; otherwise emit `0`. Halt.

**Exact space bound for $D_{\mathrm{DG}}$ on *all* inputs $x \in \{0, 1\}^n$.** We claim that for every $n \ge 0$ and every $x \in \{0, 1\}^n$, every register value and every accessed address of $D_{\mathrm{DG}}(x)$ is at most $\max(39, 2n^2 + 32) = O(n^2)$:
- Fixed constants are $\le 32$; `pos <= n` and `pos + k <= n + 4 <= max(39, 2n^2 + 32)` (since $n + 4 \le 39$ for $n \le 1$, and $n + 4 \le 2n^2 + 1$ for $n \ge 2$); `budget <= n^2`; `steps <= n^2`.
- Each encoded instruction occupies at least $2 + 4 + 4 + 4 + 4 = 18$ bits, so no instruction is *stored* for $n < 18$ (nor *fetched* during simulation for $n < 20$, since `parse_done` requires the $2$-bit $\mathtt{01}$ terminator). For $n \ge 18$, before storing (or later fetching) instruction index $p = \mathrm{prog\_len}$, at least $18(p + 1)$ bits have been read, so $8p < n$ and every stored or fetched address satisfies $32 + 8p + 7 \le 39 + n \le 2n^2 + 32$.
- In `decode_nat`, `val <= budget` holds before each doubling step, so transiently `val <= 2*budget + 1 = 2n^2 + 1` and every accepted operand `a, b, c` satisfies `a, b, c <= budget = n^2`. Thus the precomputed addresses `32 + 2*a`, `32 + 2*b`, `32 + 2*c` (stored in scratch registers `T1, T2, T3`) are at most $2n^2 + 32$.
- By induction on executed simulation steps, every simulated register `mem[32 + 2*j]` is $\le \mathrm{budget} = n^2$: all start at $0$; `do_add` adds two values $\le n^2$ (transiently `val <= 2n^2`) and stores only if `val <= n^2`; `do_sub` cannot increase values; `do_const` stores $b \in \{0, 1\} \le n^2$ (since `prog_len >= 1` implies $n \ge 20$); `do_load_len` stores $n \le n^2$; `do_load_in` stores $\{0, 1\} \le n^2$; `do_load_ind` computes `addr = 32 + 2*mem[T2] <= 2n^2 + 32` (an even address $\ge 32$, hence another simulated register $\le n^2$ or unwritten $0$); `do_store_ind` computes `addr = 32 + 2*mem[T1] <= 2n^2 + 32` and stores `mem[T2] <= n^2`. Also `pc + 1 <= n^2 + 1` after `do_jzero`.

Hence $D_{\mathrm{DG}}$ runs in time $O(n^2)$ *and* space $O(n^2)$ on every input $x \in \{0, 1\}^n$ (confirming it is a valid $\mathrm{DTIME}(n^2)$ machine in Durand–Grandjean [3]), while $D_{\mathrm{unb}}$ (omitting the two value guards) runs in time $O(n^2)$ in the unbounded-register $\mathrm{RAM}^+$ model.

Let $L$ be the language decided by $D_{\mathrm{DG}}$ (in the Durand–Grandjean model) or by $D_{\mathrm{unb}}$ (in the unbounded-register model).

**Proof that $L \notin \mathrm{DTIME}_{\mathrm{RAM}^+}(n)$.** Suppose for contradiction that some $\mathrm{RAM}^+$ machine $M_0$ decides $L$ in at most $c_0 n + d_0$ steps on every input of length $n$ (and, in the Durand–Grandjean model, with all addresses and register values bounded by $c_0 n + d_0$). By Step 1, normalize $M_0$ to an equivalent $\mathrm{RAM}^+$ machine $M$ whose `CONST` instructions take values in $\{0, 1\}$, deciding $L$ in at most $c n + d$ steps (and, in the Durand–Grandjean model, with all addresses and register values bounded by $c n + d$) for constants $c, d \in \mathbb{N}$ depending only on $M_0$. Let $K(M) \in \mathbb{N}$ be the maximum operand `(a, b, c)` appearing syntactically in $M$ (independent of $n$). Choose
$$k := \max(c + d + 1,\; K(M) + 1), \qquad x := \mathrm{code}(M)\,0^k, \qquad n := |x| \ge k \ge 1.$$
Then $n^2 \ge k \cdot n \ge \max(c + d + 1, K(M) + 1) \cdot n$, so:
- $n^2 \ge (c + d + 1)n = c n + d n + n > c n + d$ (hence $M(x)$ halts with its decision bit $b \in \{0, 1\}$, where $b = 1 \iff x \in L$, in strictly fewer than $n^2 = \mathrm{budget}$ steps);
- $n^2 \ge (K(M) + 1)n > K(M)$ (hence in $D_{\mathrm{DG}}$, every operand decoded from `code(M)` satisfies `val <= K(M) < budget`, and every `ADD` executed by $M(x)$ produces a value $\le c n + d < \mathrm{budget}$, so neither value guard ever triggers).

Therefore $D(x)$ (whether $D_{\mathrm{DG}}$ or $D_{\mathrm{unb}}$) parses $\mathrm{code}(M)$ without error, completes the simulation of $M(x)$ until `OUTPUT` with `halted == 1` and `out == b`, and emits $1 - b \ne b$. This contradicts the assumption that $M$ decides $L$. $\square$

---

## Step 3: Separating Total Time $O(|x| + |R(x)|)$ from $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$

Using the language $L \in \mathrm{DTIME}_{\mathrm{RAM}^+}(n^2) \setminus \mathrm{DTIME}_{\mathrm{RAM}^+}(n)$ from Step 2 (with $D = D_{\mathrm{DG}}$ in the Durand–Grandjean model, or $D = D_{\mathrm{unb}}$ in the unbounded-register model), define the binary relation $R \subseteq \{0, 1\}^* \times \mathbb{N}^3$ by:
$$R(x) := \begin{cases}
\emptyset & \text{if } |x| = 0, \\
\{(1, i, j) : 0 \le i, j < n\} & \text{if } |x| = n \ge 1 \text{ and } x \in L, \\
\{(0, i, j) : 0 \le i, j < n\} & \text{if } |x| = n \ge 1 \text{ and } x \notin L.
\end{cases}$$

### 1. $R$ is enumerable in total time (and space) $O(|x| + |R(x)|)$

On input $x \in \{0, 1\}^n$:
1. If $n = 0$, halt immediately ($O(1)$ time and space).
2. Run $D(x)$ to determine $b \in \{0, 1\}$ with $b = 1 \iff x \in L$ ($O(n^2)$ time; and in the Durand–Grandjean model, $O(n^2)$ space via $D_{\mathrm{DG}}$).
3. Using two nested loops `for i := 0 to n - 1` and `for j := 0 to n - 1`, emit the $3$-tuple $(b, i, j)$ ($O(n^2)$ time; every register in Step 3 is $\le \max(2, n) = O(n)$).

Every tuple of $R(x)$ is emitted exactly once, every coordinate satisfies $0 \le b \le 1$ and $0 \le i, j < n$ (i.e., $< \max(2, n) = O(|x|)$), and $|R(x)| = n^2$ for all $n \ge 1$. Thus the total running time (and space, under $D_{\mathrm{DG}}$) is $O(n^2) = O(|x| + |R(x)|)$.

### 2. $R \notin \mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$

Suppose for contradiction that $R \in \mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$, witnessed by a $\mathrm{RAM}^+$ enumeration algorithm $E$ consisting of:
- a precomputation phase running in at most $c_1 n + d_1$ steps on every input of length $n$ (and, in the Durand–Grandjean model, with all addresses and register values bounded by $c_1 n + d_1$), and
- an enumeration phase that outputs the first solution tuple $(b, i_1, j_1) \in R(x)$ within at most $c_2$ steps after precomputation finishes (for constants $c_1, d_1, c_2 \in \mathbb{N}$).

Construct a $\mathrm{RAM}^+$ decision algorithm $A$ for $L$: on input $x \in \{0, 1\}^n$:
1. If $n = 0$, emit $0$ and halt. (Notice $D(\varepsilon) = 0$ since $\varepsilon$ fails to parse as $\mathrm{code}(M)$, so $\varepsilon \notin L$.)
2. Run $E$'s precomputation phase and then $E$'s enumeration phase, halting the simulation of $E$ immediately upon its first emitted tuple $(b, i_1, j_1)$ and capturing its first coordinate $b \in \{0, 1\}$. (Shift $E$'s work registers to $r_{j+4}$ so registers $r_0, \dots, r_3$ are preserved for $A$, adding only $O(1)$ multiplicative time overhead and $O(1)$ additive register/address overhead.) Because $|R(x)| = n^2 \ge 1$, $E$ always produces a first output tuple within at most $c_1 n + d_1 + c_2$ simulated steps.
3. Emit $b$ and halt.

**Correctness of $A$.** For $n = 0$, $A(\varepsilon) = 0 = D(\varepsilon)$. For $n \ge 1$:
- If $x \in L$, every tuple in $R(x) = \{(1, i, j) : 0 \le i, j < n\}$ has first coordinate $b = 1$, so $A$ emits $1$.
- If $x \notin L$, every tuple in $R(x) = \{(0, i, j) : 0 \le i, j < n\}$ has first coordinate $b = 0$, so $A$ emits $0$.
(This holds regardless of the order in which $E$ enumerates $R(x)$.)

**Time and space of $A$.** Step 2 takes $O(n) + O(1) = O(n)$ steps; Step 3 takes $O(1)$ extra time and $O(1)$ extra space (it never computes $n^2$!). In the Durand–Grandjean model, every register value and address of $A$ remains $O(n)$. Hence $A$ decides $L$ in linear time (and linear space), contradicting the Lemma ($L \notin \mathrm{DTIME}_{\mathrm{RAM}^+}(n)$).

Therefore $R \notin \mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$, confirming the conjecture of Kazana and Segoufin (2011). $\square$

---

## Verification

[`verify.py`](verify.py) implements an exact integer-only $\mathrm{RAM}^+$ virtual machine (zero multiplication, division, modulo, bitwise ops, or floats) and checks:
1. Pairwise disjointness of scratch registers `0..31`, simulated registers `32 + 2j`, and program words `32 + 8pc + {1, 3, 5, 7}`.
2. Constant normalization (`CONST` $\to \{0, 1\}$ with register shift $+3$) under indirect addressing and out-of-range `JZERO` targets ($\mathrm{target} \ge \ell$).
3. Both universal diagonal $\mathrm{RAM}^+$ machines $D_{\mathrm{DG}}$ (`guarded=True`) and $D_{\mathrm{unb}}$ (`guarded=False`) on five $O(n)$-time machines (`zero`, `one`, `first_bit`, `indirect`, `loop2n`), a silent machine (`HALT`), 7 malformed inputs, and an infinite-loop timeout; plus `M_double` ($56$ bits, confirming unguarded `max_val` blows up past $1{,}000$ bits while $D_{\mathrm{DG}}$ halts with `out == [0]`), a 60-pair large-operand input ($138$ bits, confirming unguarded `max_val` hits $62$ bits and outputs `[1]` while $D_{\mathrm{DG}}$ aborts parsing and outputs `[0]`), and an operand boundary test (`RA = 4095` at $n = 60$ rejected vs. $n = 64$ accepted with `T1 = 8222 <= 2n^2 + 32`), asserting `max_val <= max(39, 2n^2 + 32)` and `max_addr <= max(39, 2n^2 + 32)` on every $D_{\mathrm{DG}}$ run; plus the nested-loop 3-tuple enumerator ($n^2$ distinct triples, coordinates $< \max(2, n)$, empty for $n = 0$) and the $O(1)$-time/$O(1)$-space inverter reading `first_b` without computing $n^2$.
4. Strict AST purity (rejecting `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`, `compile`, and `__import__` across `ast.Constant`, `ast.Name`, `ast.Attribute`, `ast.Import`, and `ast.ImportFrom`).
