# Proof: $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) = \mathsf{Log(DCFL)}$ with $O(\log^2 n)$ Pushdown Height

**Source problem:** Eric Allender and Klaus-Jörn Lange, *"Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata"*, `ECCC TR10-070` (2010) / *Proc. 25th IEEE CCC* (2010), pp. 172–180 / *Theory of Computing* **10**(8):199–215 (2014, `doi:10.4086/toc.2014.v010a008`), §4 (*"Remarks on reversibility"*, pp. 210–211).

**Status:** Resolves the headline question ($\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) \stackrel{?}{=} \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) = \mathsf{Log(DCFL)}$) and all four open bullets of §4 (relations to $\mathsf{OROW\text{-}TIME}(\log n)$ and $\mathsf{PPM\text{-}Time}(\log n)$, polylogarithmic pushdown height, and reversible membership of one-input-face MPCVP and One-Dimensional Sandpile).

---

## 1. Definitions and Preliminaries

### 1.1 Reversible Auxiliary Pushdown Automata (`ToC 2014`, §1–2 & Def. 4.1)
An **AuxPDA** $M$ has a read-only two-way input tape (with endmarkers $\vdash, \dashv$), a read/write worktape (whose length alone is bounded by space $S(n)$), a pushdown stack over a fixed finite alphabet $\Gamma$ (with bottom marker $\$$; each step reads the top symbol of the stack and replaces it by a word in $\Gamma^*$, allowing peeking via $a \mapsto a$, pushing via $a \mapsto w$, and popping via $a \mapsto \varepsilon$), and finite control state set $Q_M$. We write $C \vdash D$ when configuration $D$ follows from configuration $C$ in one step.

By Definition 4.1 of Allender–Lange (2014), a deterministic AuxPDA is **reversible** if it is backdeterministic: for **every** configuration $C$ (reachable or not), $|\{D : D \vdash C\}| \le 1$. (Equivalently, its entire configuration graph has indegree $\le 1$ and outdegree $\le 1$.) Let $\mathsf{RevAuxPDA\text{-}SST}(S(n), H(n), T(n))$ denote languages accepted by reversible AuxPDAs using worktape space $O(S(n))$, pushdown height $O(H(n))$, and running time $O(T(n))$; then $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) = \bigcup_c \mathsf{RevAuxPDA\text{-}SST}(\log n, n^c, n^c)$.

We use two standard reversible building blocks from Allender–Lange (2014, p. 201–202):
- **Fact A (`Theorem 1.3`, Lange–McKenzie–Tapp, *JCSS* 60(2):354–367, 2000):** Any injective function computable in deterministic space equal to its input size is computable in the same space bound by a reversible Turing machine. In particular, for any fixed $k \ge 1$ and any function $g : \{0,1\}^{kw} \to \{0,1\}^w$ computable in space $\le Cw$ (constant $C \ge k + 1$), define the **total involution** $F_g : \{0,1\}^{Cw} \to \{0,1\}^{Cw}$ by
  $$F_g(u, v, 0^{(C-k-1)w}) := (u, v \oplus g(u), 0^{(C-k-1)w}), \qquad F_g(u, v, z) := (u, v, z) \text{ for } z \neq 0^{(C-k-1)w}.$$
  Since $F_g$ is a bijection computable in space $Cw$ (the input block length), Fact A yields a reversible TM computing $F_g$ strictly inside that $Cw$-cell block (leaving all other worktape tracks, the input head, and the stack untouched). Because the reversible TM has at most $|Q_R| \cdot (Cw) \cdot |\Gamma_R|^{Cw} = 2^{O(w)}$ configurations and is deterministic and halting, its running time is automatically $2^{O(w)} = n^{O(1)}$ whenever $w = O(\log n)$.
  *(Similarly, a reversible fixed-width $w$-cell copy/swap between two registers or setting $b \mapsto b \oplus [r = 0]$ is a special case of Fact A.)*
- **Fact B (`Proposition 1.4`, Allender–Lange 2014):** The following are computable deterministically and reversibly using $O(\log n)$ worktape space and zero extra stack height (or exact buffer length $r$):
  1. Starting with input head at $\vdash$ and blank worktape, compute $|x| = n$ in binary on the worktape and return the input head to $\vdash$ (time $O(n \log n)$).
  2. Starting with input head at $\vdash$, integer $j \in \{1, \dots, n\}$ in binary on the worktape, and bit $b = 0$, XOR $x_j$ into $b$ and return the input head to $\vdash$ (time $O(n \log n)$). Specifically, walk right to cell $j$ (counting down a copy of $j$), flip `b ^= input[head]` *while the head is at cell $j$*, and walk back left to $\vdash$ (restoring the counter to $j$): this map $(j, b) \mapsto (j, b \oplus x_j)$ is a globally reversible involution, so executing the exact same routine cleanly erases $b$ back to $0$ (equivalently, one may run Prop. 1.4(2) forward on `F_BASE_RD` and its exact edge-reversal on `F_BASE_UNRD`).
  3. Given a dedicated $r$-cell worktape buffer holding $y \in \{0, 1\}^r$ (and length $r$ stored on a separate track, or delimited by `#` in $\Gamma$), reversibly push $y$ onto the stack while clearing the buffer to $0^r$ (time $O(r)$): on each cell $a \in \{0, 1\}$, replace $a$ with $0$ in the buffer while pushing $a$ onto the stack and moving right; halt at end-of-buffer and return head left.
  4. The exact inverse of (3): given a buffer holding $0^r$ and stack top holding $y^R \#$, reversibly pop $y$ back into the buffer (time $O(r)$).

*(Note on `Fact B(3)–(4)`: Allender–Lange's Prop. 1.4 replaces buffer symbols with blank $\sqcup$; replacing with $0$ instead is identical verbatim and ensures every zeroed register holds $0^w$ canonically before and after every subroutine call. Using delimiter `#` in $\Gamma$ avoids even counting $r$ on the push/pop loop: push pushes until the fixed end-of-buffer marker `|` on the worktape track; pop pops until hitting `#` on the stack, leaving the buffer head back at cell $0$.)*

### 1.2 The `CROW-PRAM` Model (`GHR95`, pp. 22–25; Dymond–Ruzzo 2000)
Following Greenlaw, Hoover, and Ruzzo (*Limits to Parallel Computation*, Oxford Univ. Press, 1995, pp. 22–25 — co-authored by W. L. Ruzzo of Dymond–Ruzzo 2000; cached `tools/.eccc_cache/ghr95.pdf`), a **`CROW-PRAM`** $\mathcal{P}$ consists of:
- A polynomial pool of processors $P_0, P_1, \dots, P_{P(n)-1}$ ($P(n) \le n^{c_P}$), each executing a fixed finite program of instructions $\mathrm{inst}(0), \dots, \mathrm{inst}(L-1)$ (more generally, any `L`-computable $\mathrm{inst}(n, p, \mathrm{pc})$).
- Shared memory cells $C_0, C_1, \dots, C_{M(n)-1}$ ($M(n) \le n^{c_M}$), with a preassigned **owner** function $\mathrm{owner}(n, j) \in \{0, \dots, P(n)-1\}$ computable in `L` (typically $\mathrm{owner}(n, j) = j$). Only processor $\mathrm{owner}(n, j)$ may write to $C_j$; concurrent reads are allowed.
- Unbounded local memory cells $R_0, R_1, R_2, \dots$ per processor (with $R_0$ as accumulator), plus a reserved activation register $R_{\mathrm{act}}$ in $P_0$ (initially $0$, so only $P_0$ is active at $t = 0$; any processor $p \le R_{\mathrm{act}}$ is active; `SETACT α` writes to $R_{\mathrm{act}}$ of $P_0$).
- Instructions (`GHR95` Table 2.1–2.2, with addressing modes $\alpha, \beta \in \{R_i, RR_i, C_i, CR_i\}$ where $i$ is a program constant): `α ← β` (move), `IDENT` ($R_0 \leftarrow p$), `CONST c` ($R_0 \leftarrow c$), `ADD α`, `SUB α`, `MULT c`, `DIV c`, `SETACT α`, `GOTO pc'`, `IFZERO pc'`, `HALT`. (Adding general word-bounded `MULT α`, `DIV α`, `MOD α`, `SHIFT α`, and bitwise `AND/OR/XOR α` is supported identically since all operate on $O(\log n)$-bit integers in `L`.)
- Synchronous three-phase step cycle: read shared memory (values from end of step $t - 1$), execute local computation, write to local/shared memory (all active processors simultaneously; when $P_0$ executes `HALT`, all processors halt permanently).
- Input/output convention (`GHR95` Def. 2.2.1): on input $x \in \{0,1\}^n$, initially $C_0 = n$, $C_j = x_j$ ($1 \le j \le n$), $C_j = 0$ ($j > n$), all local cells $R_k = 0$, `pc` $= 0$, `halted` $= 0$. $\mathcal{P}$ accepts $x$ iff after $T(n) \le d \log_2 n$ steps, $C_1 = 1$.
- **Word-size bound (`GHR95` p. 25):** *"for $t \ge \log n$ no number may exceed $O(t)$ bits in $t$ steps."* Since $T(n) \le d \log_2 n$, there is a fixed constant $B \ge 2$ such that every integer ever held in any register or memory cell fits strictly in $w(n) - 1$ bits (i.e., $[-2^{w-2}, 2^{w-2}-1]$, where $w(n) := B \lceil \log_2(n + 2) \rceil$; values are stored in $w$-bit two's-complement $[-2^{w-1}, 2^{w-1}-1]$, and all addresses fit in $[0, 2^{w-2}-1]$). *(For $n \le 1$, $\mathcal{P}$'s output is hardcoded in finite state.)*

---

## 2. Main Theorem: Reversible Simulation of `CROW-TIME(log n)` in $O(\log^2 n)$ Stack Height

**Theorem 1.** *Let $L$ be decided by a `CROW-PRAM` $\mathcal{P}$ running in time $T(n) \le d \log_2 n$ with $P(n), M(n) \le n^{c_P}$ and word width $w(n) = B \lceil \log_2(n + 2) \rceil$ bits (as in §1.2). Then*
$$L \;\in\; \mathsf{RevAuxPDA\text{-}SST}\bigl(O(\log n),\; O(\log^2 n),\; n^{O(1)}\bigr).$$

### Proof

#### Step 1: Functional Time-Unrolling (Depth-$T$ Recurrence with $S = 7$ Sub-Calls)
Reserve a dedicated local address $\mathrm{ACT\_IDX} := 2^{w-1} - 1$ on $P_0$ for $R_{\mathrm{act}}$ (disjoint from both static program register indices and any dynamically computed `RR_i` address, since all runtime integers lie strictly in $[-2^{w-2}, 2^{w-2}-1]$). Define the **query domain**
$$\mathcal{Q}_n := \{0, 1, 2, 3\} \times \{0, \dots, 2^{w-1}-1\} \times \{0, \dots, 2^{w-1}-1\},$$
representing four query kinds:
- `kind = 0` (`HALT`): $p = 0, \mathrm{addr} = 0$; returns `halted(t)` $\in \{0, 1\}$.
- `kind = 1` (`PC`): $\mathrm{addr} = 0$; returns `pc` of processor $p$ after step $t$.
- `kind = 2` (`LOCAL`): returns local cell $R_{\mathrm{addr}}$ of processor $p$ after step $t$ (with `addr = ACT_IDX` for $R_{\mathrm{act}}$ of $P_0$).
- `kind = 3` (`SHARED`): $p = 0$; returns shared cell $C_{\mathrm{addr}}$ after step $t$.

Denote the exact value of query $Q = (\mathrm{kind}, p, \mathrm{addr})$ after $t$ steps by $\mathrm{Val}_n(Q, t) \in \{0,1\}^w$ (representing the two's-complement integer in $[-2^{w-1}, 2^{w-1}-1]$; out-of-range `p` or `addr` returns $0$).

**Base case ($t = 0$):**
$$\mathrm{Val}_n((0,0,0), 0) = 0, \quad \mathrm{Val}_n((1,p,0), 0) = 0, \quad \mathrm{Val}_n((2,p,\mathrm{addr}), 0) = 0,$$
$$\mathrm{Val}_n((3,0,\mathrm{addr}), 0) = \begin{cases} n & \text{if } \mathrm{addr} = 0, \\ x_{\mathrm{addr}} & \text{if } 1 \le \mathrm{addr} \le n, \\ 0 & \text{if } \mathrm{addr} > n. \end{cases}$$

**Inductive step ($t \ge 1$):** Fix $Q = (\mathrm{kind}, p, \mathrm{addr})$ and let $q_p := \mathrm{owner}(n, \mathrm{addr})$ if `kind = 3`, else $p$. (For `kind = 0`, set $q_p := 0$.) We evaluate **at most $S = 7$ non-nested sub-queries** $Q_1, \dots, Q_7$ at time $t - 1$, returning $v_1, \dots, v_7$ (with skipped sub-queries defined as $v_k := 0$), where each decision flag $\mathrm{cond}_k \in \{0, 1\}$ and each sub-query $Q_k$ is an `L`-computable function of $(n, Q, v_1, \dots, v_{k-1})$ alone:

1. **Sub-call 1 (`HALT`):** Always ($\mathrm{cond}_1 = 1$), query $Q_1 := (0, 0, 0)$ to obtain $v_1 = \mathrm{halted}(t - 1)$.
   - *If `kind = 0`:* If $v_1 = 0$, sub-call 2 queries $Q_2 := (1, 0, 0)$ for $P_0$'s program counter $v_2$; skip $k = 3, \dots, 7$; output $1$ iff $v_1 = 1 \lor \mathrm{inst}(v_2) = \mathtt{HALT}$. *(Thus active processors execute step $t$ concurrently with $P_0$'s `HALT` and freeze from step $t + 1$ onward; under the alternative convention cancelling other processors on $P_0$'s `HALT` step itself, include `PC(0, t-1)` as an 8th sub-call, giving $16^T = n^{O(1)}$.)*
2. **Sub-call 2 (`ACT` / `PC(0)`):** For `kind` $\in \{1, 2, 3\}$, if $v_1 = 0$ ($\mathrm{cond}_2 = 1$), query $Q_2 := (2, 0, \mathrm{ACT\_IDX})$ to obtain $v_2 = R_{\mathrm{act}}(t - 1)$.
3. **Sub-call 3 (`PC(q_p)`):** For `kind = 1`, always ($\mathrm{cond}_3 = 1$) query $Q_3 := (1, p, 0)$ to obtain $v_3 = \mathrm{pc}_p(t - 1)$. For `kind` $\in \{2, 3\}$, if $v_1 = 0 \land q_p \le v_2$ ($\mathrm{cond}_3 = 1$, i.e., $q_p$ is active and the machine is not halted), query $Q_3 := (1, q_p, 0)$ to obtain $v_3 = \mathrm{pc}_{q_p}(t - 1)$.
   - *If `kind = 1`:* Skip $k = 4, 5, 6$. If $v_1 = 0 \land p \le v_2$ and $\mathrm{inst}(v_3) = \mathtt{IFZERO}\; pc'$, sub-call 7 queries $Q_7 := (2, p, 0)$ for $R_0(t - 1)$. Output $v_3$ unchanged if $v_1 = 1 \lor p > v_2 \lor \mathrm{inst}(v_3) = \mathtt{HALT}$; else $pc'$ (for `GOTO pc'`, or `IFZERO pc'` with $v_7 = 0$); else $v_3 + 1$.
4. **Sub-call 4 (`DST` indirect write index):** For `kind` $\in \{2, 3\}$, if $v_1 = 0 \land q_p \le v_2$ and $\mathrm{inst}(v_3)$ writes to an indirect cell of matching space (`RR_i` for `kind = 2`, `CR_i` for `kind = 3`), query $Q_4 := (2, q_p, i)$ to obtain $v_4 = R_i(t - 1)$.
   Now define the `L`-computable predicate $\mathrm{writes} \in \{0, 1\}$ indicating whether processor $q_p$ writes to $( \mathrm{kind}, q_p, \mathrm{addr} )$ at step $t$ (when $v_1 = 0 \land q_p \le v_2$):
   - for `kind = 2`: `α ← β` with `α = R_addr` or (`α = RR_i` and $v_4 = \mathrm{addr}$); or `addr = 0` and $\mathrm{inst}(v_3) \in \{\mathtt{IDENT}, \mathtt{CONST}, \mathtt{ADD}, \mathtt{SUB}, \mathtt{MULT}, \mathtt{DIV}\}$; or `p = 0` and `addr = ACT_IDX` and $\mathrm{inst}(v_3) = \mathtt{SETACT}$;
   - for `kind = 3`: `α ← β` with `α = C_addr` or (`α = CR_i` and $v_4 = \mathrm{addr}$).
   *(Check `SETACT`: `q_p = 0` for `LOCAL(0, ACT_IDX, t)`, so it checks $P_0$'s own instruction — and $P_0$ is always active since $R_{\mathrm{act}} \ge 0$!)*
5. **Sub-call 5 (`PTR` indirect source index):** For `kind` $\in \{2, 3\}$, if $\mathrm{writes} = 1$ and the source operand $\beta$ of $\mathrm{inst}(v_3)$ is indirect (`RR_j` or `CR_j`), query $Q_5 := (2, q_p, j)$ to obtain $v_5 = R_j(t - 1)$.
6. **Sub-call 6 (`SRC` or `OLD`):** For `kind` $\in \{2, 3\}$:
   - If $\mathrm{writes} = 1$ and $\mathrm{inst}(v_3)$ reads a memory operand $\beta$ (`R_j`, `RR_j`, `C_j`, or `CR_j`): query $Q_6 := (2, q_p, \mathrm{src\_addr})$ (for `R_j`/`RR_j`) or $(3, 0, \mathrm{src\_addr})$ (for `C_j`/`CR_j`), where $\mathrm{src\_addr} = j$ (direct) or $v_5$ (indirect), obtaining $v_6$.
   - If $\mathrm{writes} = 0$: query $Q_6 := Q = (\mathrm{kind}, p, \mathrm{addr})$ to obtain the unchanged previous value $v_6 = \mathrm{Val}_n(Q, t - 1)$.
   - *(Note: if $\mathrm{writes} = 1$ and $\mathrm{inst}(v_3) \in \{\mathtt{IDENT}, \mathtt{CONST}\; c, \mathtt{MULT}\; c, \mathtt{DIV}\; c\}$, skip sub-call 6!)*
7. **Sub-call 7 (`ACC`):** For `kind = 2`, if $\mathrm{writes} = 1$ and $\mathrm{inst}(v_3) \in \{\mathtt{ADD}, \mathtt{SUB}, \mathtt{MULT}, \mathtt{DIV}\}$, query $Q_7 := (2, q_p, 0)$ to obtain $v_7 = R_0(t - 1)$.

**Combine function $\mathrm{Comb}(n, Q, v_1, \dots, v_7)$:**
- For `kind = 0`: $[v_1 = 1 \lor \mathrm{inst}(v_2) = \mathtt{HALT}]$.
- For `kind = 1`: if $v_1 = 1 \lor p > v_2$ then $v_3$; else updated `pc` (using $v_3, v_7$).
- For `kind` $\in \{2, 3\}$: if $\mathrm{writes} = 0$ then $v_6$; else: $v_6$ (for `α ← β` or `SETACT`), $q_p$ (`IDENT`), $c$ (`CONST c`), $v_7 + v_6$ (`ADD`), $v_7 - v_6$ (`SUB`), $v_7 \cdot c$ (`MULT c`), $\mathrm{trunc}(v_7 / c)$ (`DIV c`). (For optional word-bounded `MULT α`/`DIV α`/`MOD α`/`SHIFT α`/`AND`/`OR`/`XOR α`, apply the corresponding operation to $(v_7, v_6)$ truncated to $w$ bits.)

**Correctness of recurrence:** By induction on $t \ge 0$, $\mathrm{Val}_n(Q, t)$ equals the exact state of $\mathcal{P}$ at the end of step $t$ (by synchronous three-phase semantics, every read at step $t$ sees step $t - 1$ values, and only $\mathrm{owner}(n, \mathrm{addr})$ writes to $C_{\mathrm{addr}}$; when `halted = 1` or $q_p > R_{\mathrm{act}}$, no writes occur and `pc` is preserved). In particular, all three functions:
$$\mathrm{cond}_k(n, Q, v_{<k}), \qquad \mathrm{SubQ}_k(n, Q, v_{<k}), \qquad \mathrm{Comb}(n, Q, v_1, \dots, v_7)$$
and $\mathrm{Init}(n, Q, \mathrm{inb}, b)$ are computable in deterministic space $O(w(n)) = O(\log n)$ (grade-school arithmetic/division/comparison on $w$-bit integers and `L`-computable `owner`/`inst`). Notice critically that $\mathrm{cond}_k$ and $\mathrm{SubQ}_k$ depend **only** on $(n, Q, v_1, \dots, v_{k-1})$, never on $v_k, \dots, v_7$ or the output!

---

#### Step 2: Globally Reversible AuxPDA $R_{\mathcal{P}}$ (Clean Recursive Bennett Uncomputation)

**Worktape layout** (constant number of tracks, total size $O(w(n)) = O(\log n)$ bits):
- `n` ($\lceil \log_2(n+2)\rceil$ bits, never altered during recursion) and derived `w, T` ($O(\log \log n)$ bits);
- query registers `Q = (kind, p, addr)` (2 bits + two $w$-bit buffers) and step counter `t` ($w$-bit buffer);
- sub-call value registers `v_1, …, v_7` (seven $w$-bit buffers) and output register `out` ($w$-bit buffer);
- scratch query register `tmpQ` (2 bits + two $w$-bit buffers), 1-bit flag registers `flag`, `inb`, `bit`, plus a dedicated $Cw$-bit scratch block for Fact A involutions (constant $C$ large enough to compute $\mathrm{cond}_k$, $\mathrm{SubQ}_k$, $\mathrm{Comb}$, $\mathrm{Init}$, `t == 0`, `t ± 1`).

**Stack alphabet $\Gamma$:** Fixed finite alphabet
$$\Gamma := \{0, 1, \#, \$\} \cup \{\mathtt{TOP}\} \cup \{\mathtt{F}_1, \dots, \mathtt{F}_7, \mathtt{B}_1, \dots, \mathtt{B}_7\}.$$
Every pushed frame ends with its unique call-site tag $\tau \in \{\mathtt{TOP}, \mathtt{F}_1, \dots, \mathtt{F}_7, \mathtt{B}_1, \dots, \mathtt{B}_7\}$ on **top** of the stack, and encodes the saved buffers separated by `#` (using Fact B(3)–(4), resetting cleared buffers to $0^w$).

**Subroutine contract:** We define two **disjoint** sets of finite control states, `F_*` (forward `RevEval`) and `B_*` (backward `RevEval^{-1}`), preserving `n, w, T` and satisfying for every valid $(Q, t)$ with $0 \le t \le T(n)$, every stack $s$ ending in an allowed tag, and every $y \in \{0, 1\}^w$:
- `F_ENT` on $(Q, t, v_{1..7} = 0^7, \mathrm{out} = 0, \mathrm{tmpQ} = 0, \mathrm{flags} = 0;\; s)$ reaches `F_EXIT` on $(Q, t, v_{1..7} = 0^7, \mathrm{out} = \mathrm{Val}_n(Q, t), \mathrm{tmpQ} = 0, \mathrm{flags} = 0;\; s)$ (exact same stack $s$!).
- `B_ENT` on $(Q, t, v_{1..7} = 0^7, \mathrm{out} = y, \mathrm{tmpQ} = 0, \mathrm{flags} = 0;\; s)$ reaches `B_EXIT` on $(Q, t, v_{1..7} = 0^7, \mathrm{out} = y \oplus \mathrm{Val}_n(Q, t), \mathrm{tmpQ} = 0, \mathrm{flags} = 0;\; s)$ (exact same stack $s$!).

**Transitions of `F_*`:**
1. **`F_ENT`:** Peek the top stack symbol $\tau$ (without popping, via $\tau \mapsto \tau$). Compute `flag ^= [t = 0]` via Fact A.
   - If `flag = 1` ($t = 0$): clear `flag ^= [t = 0]` (Fact A) and go to `F_BASE`.
   - If `flag = 0` ($t > 0$): go to `F_CHK_1`.
2. **`F_BASE` ($t = 0$):**
   - Compute `inb ^= [kind = 3 ∧ 1 ≤ addr ≤ n]` via Fact A.
   - If `inb = 1`: call Fact B(2) to flip `bit ^= x_addr` (returning input head to $\vdash$), and **require `inb = 1`** on exit into `F_BASE_INIT` (halt/dead-end if `inb = 0`). If `inb = 0`: skip straight to `F_BASE_INIT`.
   - Apply Fact A involution `out ^= Init(n, Q, inb, bit)`.
   - If `inb = 1`: call Fact B(2) (its own inverse) to clear `bit ^= x_addr` back to $0$, and **require `inb = 1`** on exit into `F_BASE_END` (halt/dead-end if `inb = 0`). If `inb = 0`: skip straight to `F_BASE_END`.
   - Clear `inb ^= [kind = 3 ∧ 1 ≤ addr ≤ n]` via Fact A, then apply `flag ^= [t = 0]` and transition to `F_EXIT` **only if `flag = 1`** (halt/dead-end if `flag = 0`).
   *(Every join checks `inb = 1` vs `inb = 0` — unchanged by Fact B(2) and `Init`! — so indegree $\le 1$ globally.)*
3. **Compute phase (`k = 1, 2, …, 7`):** At `F_CHK_k`:
   - Compute `flag ^= cond_k(n, Q, v_1, …, v_{k-1})` via Fact A.
   - If `flag = 0`: go to `F_JOIN_k` (leaving `v_k = 0` and `flag = 0`).
   - If `flag = 1`:
     - Clear `flag ^= cond_k(n, Q, v_1, …, v_{k-1})` via Fact A (`flag = 0`).
     - Compute `tmpQ ^= SubQ_k(n, Q, v_1, …, v_{k-1})` via Fact A.
     - Push `(Q, v_1, …, v_{k-1}, tag = F_k)` onto the stack via Fact B(3) (clearing `Q, v_1, …, v_{k-1}` to $0$), swap `tmpQ ↔ Q` (leaving `tmpQ = 0` and `Q = Q_k`), decrement `t ← t - 1` (mod $2^w$), **peek and require stack top `τ = F_k`** (halt if not), and jump to `F_ENT`.
       *(Before entering `F_ENT`, worktape holds `(Q_k, t - 1, v_{1..7} = 0, out = 0, tmpQ = 0, flags = 0)` and stack top holds `F_k`.)*
     - Upon return from `F_EXIT` (which peeks `F_k` and transitions to `F_AFT_k`): swap `Q ↔ tmpQ` (moving `Q_k` to `tmpQ` and clearing `Q` to $0$), pop `(F_k, v_{k-1}, …, v_1, Q)` via Fact B(4), swap `out ↔ v_k` (storing $v_k = \mathrm{Val}_n(Q_k, t - 1)$ and clearing `out` to $0$), increment `t ← t + 1` (mod $2^w$), uncompute `tmpQ ^= SubQ_k(n, Q, v_1, …, v_{k-1})` via Fact A (restoring `tmpQ = 0`), set `flag ^= cond_k(n, Q, v_1, …, v_{k-1})`, and transition to `F_JOIN_k` **only if `flag = 1`** (halt/dead-end if `flag = 0`).
   - At `F_JOIN_k`: backward transitions branch uniquely on `flag` (`1 → F_AFT_k`, `0 → F_CHK_k`, ensuring global indegree $\le 1$!). Forward, require `flag = cond_k(n, Q, v_1, …, v_{k-1})` (halt if not), clear `flag ^= cond_k(n, Q, v_1, …, v_{k-1})` back to $0$, and go to `F_CHK_{k+1}` (or `F_COMB` after $k = 7$).
4. **`F_COMB`:** Apply Fact A involution `out ^= Comb(n, Q, v_1, …, v_7)`. Go to `F_UCHK_7`.
5. **Uncompute phase (`k = 7, 6, …, 1`):** Exact reverse-order uncomputation of `v_k` using `B_ENT`:
   At `F_UCHK_k`:
   - Compute `flag ^= cond_k(n, Q, v_1, …, v_{k-1})` via Fact A.
   - If `flag = 0`: go to `F_UJOIN_k` (leaving `flag = 0`).
   - If `flag = 1`:
     - Clear `flag ^= cond_k(n, Q, v_1, …, v_{k-1})` (`flag = 0`). Compute `tmpQ ^= SubQ_k(n, Q, v_1, …, v_{k-1})`.
     - Push `(Q, v_1, …, v_{k-1}, out, tag = F_k')` via Fact B(3) (clearing `Q, v_1, …, v_{k-1}, out` to $0$), swap `tmpQ ↔ Q`, swap `v_k ↔ out`, decrement `t ← t - 1` (mod $2^w$), **peek and require stack top `τ = F_k'`** (halt if not), and jump to `B_ENT`.
       *(Worktape holds `(Q_k, t - 1, v_{1..7} = 0, out = v_k, tmpQ = 0, flags = 0)` and stack top holds `F_k'`.)*
     - Upon return from `B_EXIT` (which peeks `F_k'` and jumps to `F_UAFT_k`): swap `Q ↔ tmpQ`, swap `out ↔ v_k` (moving the erased `out = 0` back into `v_k` and clearing `out` to $0$), pop `(F_k', out, v_{k-1}, …, v_1, Q)` via Fact B(4), increment `t ← t + 1` (mod $2^w$), uncompute `tmpQ ^= SubQ_k(n, Q, v_1, …, v_{k-1})`, set `flag ^= cond_k(n, Q, v_1, …, v_{k-1})`, and transition to `F_UJOIN_k` **only if `flag = 1`** (halt/dead-end if `flag = 0`).
   - At `F_UJOIN_k`: backward transitions branch uniquely on `flag` (`1 → F_UAFT_k`, `0 → F_UCHK_k`). Forward, require `flag = cond_k(n, Q, v_1, …, v_{k-1})` (halt if not), clear `flag ^= cond_k(n, Q, v_1, …, v_{k-1})` back to $0$. For $k > 1$, go to `F_UCHK_{k-1}`. For $k = 1$, apply `flag ^= [t = 0]` and transition to `F_EXIT` **only if `flag = 0`** (halt/dead-end if `flag = 1`).
6. **`F_EXIT`:** Backward transitions branch uniquely on `flag` (`flag = 1 → F_BASE_END`, `flag = 0 → F_UJOIN_1`, both flipping `flag ^= [t = 0]`). Forward, apply `flag ^= [t = 0]`, **require `flag = 0`** (halt/dead-end if `flag = 1`), and peek stack top $\tau \in \{\mathtt{TOP}, \mathtt{F}_1, \dots, \mathtt{F}_7, \mathtt{B}_1', \dots, \mathtt{B}_7'\}$:
   - $\tau = \mathtt{TOP}$: pop $\mathtt{TOP}$ and go to `HALT_CHECK`.
   - $\tau = \mathtt{F}_k$: go to `F_AFT_k` (leaving $\mathtt{F}_k$ on top for `F_AFT_k` to pop).
   - $\tau = \mathtt{B}_k'$: go to `B_UAFT_k`.
   - *(All other $\tau$: halt/dead-end!)*

**Transitions of `B_*` (`RevEval^{-1}`):** Defined as the **exact edge-reversal** of `F_*` (renaming states `F_*` $\to$ `B_*`, swapping `F_ENT` $\leftrightarrow$ `B_EXIT`, `F_EXIT` $\leftrightarrow$ `B_ENT`, and replacing each call to `F_ENT` (resp. `B_ENT`) with a call to `B_ENT` (resp. `F_ENT`) using disjoint tags `B_1, …, B_7` and `B_1', …, B_7'` in $\Gamma$):
- `B_ENT` checks `t = 0`: if `1` runs `B_BASE` (identical to `F_BASE`, guarding `inb = 1` on Fact B(2) exits and `flag = 1` after `flag ^= [t = 0]` at `B_BASE_END`) and goes to `B_EXIT`; if `0` runs the exact inverse of `F_UCHK_1..7` (for $k = 1, \dots, 7$, pushing `(Q, v_{<k}, out, tag = B_k')`, **peeking `τ = B_k'`** into `F_ENT` with `out = 0`, and in `B_UAFT_k` swapping `out ↔ v_k` **before** popping `(B_k', out, v_{<k}, Q)` and guarding **`flag = 1`** into `B_UJOIN_k`), runs `B_COMB` (`out ^= Comb(n, Q, v_{1..7})`), runs the exact inverse of `F_CHK_7..1` (for $k = 7, \dots, 1$, pushing `(Q, v_{<k}, out, tag = B_k)`, swapping `v_k ↔ out`, **peeking `τ = B_k`** into `B_ENT`, and in `B_AFT_k` swapping `out ↔ v_k` **before** popping `(B_k, out, v_{<k}, Q)` and guarding **`flag = 1`** into `B_JOIN_k`), and at `B_JOIN_1` applies `flag ^= [t = 0]` and transitions to `B_EXIT` **only if `flag = 0`**.
- `B_EXIT` branches backward on `flag` (`1 → B_BASE_END`, `0 → B_JOIN_1`), applies `flag ^= [t = 0]`, requires `flag = 0`, peeks $\tau \in \{\mathtt{F}_1', \dots, \mathtt{F}_7', \mathtt{B}_1, \dots, \mathtt{B}_7\}$, and jumps uniquely to `F_UAFT_k` / `B_AFT_k` (halt otherwise).

*(Note: include `F_1', …, F_7', B_1', …, B_7'` in the finite alphabet $\Gamma$, so $|\Gamma| = 33$ is a fixed constant! Every Fact A call site AND every Fact B(1)–(4) call site uses its own disjoint copy of `LMT 2000`'s / `Prop. 1.4`'s finite control states, and the `q_a` states require the cleared buffer cell to equal `0` when stepping backward; all `t ← t ± 1` updates are taken modulo $2^w$ so they remain bijections even on unreachable `t = 0` configurations.)*

**Top-level wrapper (`START` → `HALT_CHECK`):**
1. `START`: using Fact B(1), compute `n = |x|` onto the reserved track (input head returns to $\vdash$). If $n \le 1$, branch to dedicated halting states `ACCEPT_SMALL` / `REJECT_SMALL` (disjoint from `ACCEPT` / `REJECT`!). Else compute `w = B * ceil(log_2(n + 2))` and `T = d * ceil(log_2 n)` via Fact A (so $T \ge T(n)$ for all $n \ge 2$, and $14^T \le 14^d \cdot n^{d \log_2 14} = n^{O(1)}$), set `Q := (3, 0, 1)` (i.e., `SHARED(1)`), `t := T`, all other buffers $0$, push `TOP` onto the stack (above `$`), **peek and require stack top `τ = TOP`**, and enter `F_ENT`.
2. `HALT_CHECK` (reached when `F_EXIT` pops `TOP`, with empty stack `$`, `out = C_1(T(n))`): if `out = 1`, enter halting state `ACCEPT`; else enter halting state `REJECT`.

---

#### Step 3: Verification of All Four Required Properties

1. **Global Reversibility (Backdeterminism on ALL configurations):**
   - Every Fact A call-site copy and every Fact B(1)–(4) call-site copy has global indegree $\le 1$ and outdegree $\le 1$ (by `LMT 2000` and Allender–Lange `Prop. 1.4`).
   - Every branch-join (`F_BASE_INIT`, `F_BASE_END`, `F_JOIN_k`, `F_UJOIN_k`, and their `B_*` mirrors) merges two predecessors whose outgoing transitions enforce strictly opposite values of a 1-bit flag (`inb = 1` vs `inb = 0`, or `flag = 1` vs `flag = 0`), so every join configuration has at most one predecessor even among unreachable configurations.
   - `F_EXIT` (resp. `B_EXIT`) merges `F_BASE_END` (`flag = 1`) and `F_UJOIN_1` (`flag = 0`) (resp. `B_BASE_END` and `B_JOIN_1`), guarded explicitly on both outgoing edges and restored via `flag ^= [t = 0]` at entry.
   - `F_ENT` (resp. `B_ENT`) merges callers whose final jump explicitly peeks and requires pairwise distinct top-of-stack tag symbols $\tau \in \{\mathtt{TOP}, \mathtt{F}_k, \mathtt{B}_k'\}$ (resp. $\{\mathtt{F}_k', \mathtt{B}_k\}$); every configuration at `F_ENT` (resp. `B_ENT`) therefore has at most one predecessor globally.
   - Every return target `F_AFT_k`, `F_UAFT_k`, `B_AFT_k`, `B_UAFT_k`, and `HALT_CHECK` is entered exclusively by `F_EXIT` (on `TOP`, `F_k`, `B_k'`) or `B_EXIT` (on `F_k'`, `B_k`) upon peeking its own unique tag $\tau \in \Gamma$ (disjoint dispatch tables: `B_k` is absent from `F_EXIT`!).
   - `START` has indegree $0$; `ACCEPT_SMALL`, `REJECT_SMALL`, `ACCEPT`, and `REJECT` are pairwise distinct halting states with outdegree $0$ and disjoint entry conditions.
   Hence $R_{\mathcal{P}}$ is **globally reversible**!

2. **Correctness (by induction on $t = 0, 1, \dots, T(n)$):**
   For every $t \ge 0$, every valid $Q \in \mathcal{Q}_n$, every stack $s$ ending in an allowed tag, and every $y \in \{0, 1\}^w$:
   - *Base ($t = 0$):* `F_BASE` (resp. `B_BASE`) executes `out ^= Init(n, Q, inb, bit)` while leaving `n, Q, t = 0, v_{1..7} = 0, tmpQ = 0, flags = 0` and stack $s$ untouched, returning `out = Val_n(Q, 0)` (resp. `y ^ Val_n(Q, 0)`).
   - *Step ($t \ge 1$):* By the IH for $t - 1$ applied to `F_ENT`, sub-calls $k = 1, \dots, 7$ leave `v_k = Val_n(Q_k, t - 1)` when $\mathrm{cond}_k = 1$ (and $0$ otherwise), restoring stack $s$ and all other registers after every call. Then `F_COMB` sets `out = Comb(n, Q, v_1, …, v_7) = Val_n(Q, t)`. Finally, uncomputation sub-calls $k = 7, \dots, 1$ invoke `B_ENT` with the exact same `Q_k` and `cond_k` (since `v_{<k}` and `Q` were never altered), which by the IH maps `v_k` to `v_k ^ Val_n(Q_k, t - 1) = 0` while keeping `out` and `s` intact. Thus `F_EXIT` is reached with $(Q, t, 0^7, \mathrm{Val}_n(Q, t), 0, 0;\; s)$. The identical induction on `B_ENT` (computing `v_1..v_7` via `F_ENT`, XORing `Comb` into `y`, and erasing `v_7..v_1` via `B_ENT`) establishes `out = y ^ Val_n(Q, t)` with stack $s$ intact.
   At the top level, `HALT_CHECK` sees `out = Val_n((3, 0, 1), T(n)) = C_1(T(n))` with empty stack `$`, so $R_{\mathcal{P}}$ accepts iff $x \in L(\mathcal{P})$.

3. **Worktape Space and Pushdown Height:**
   - The worktape holds a constant number ($O(1)$) of $w(n)$-bit registers plus $Cw(n)$ scratch space for Fact A, totaling $O(w(n)) = O(\log n)$ bits.
   - Each active recursion frame pushes `Q` ($3$ words of length $w(n)$, or `2` words + `2` bits), up to $k - 1 \le 6$ saved sub-call words $v_1, \dots, v_{k-1}$, and at most $1$ saved `out` word — at most $10$ $w(n)$-bit words plus delimiters/tag, i.e., $O(w(n)) = O(\log n)$ symbols from $\Gamma$. Since $t$ strictly decreases by $1$ on every recursive call and stops at $t = 0$, the recursion depth is at most $T + 1$, so the maximum pushdown height is
     $$O\bigl((T + 1) \cdot w(n)\bigr) \;=\; O(\log^2 n).$$

4. **Polynomial Running Time:**
   Let $\tau(t)$ be the maximum running time of a single call to `F_ENT` or `B_ENT` at depth $t$.
   - At $t = 0$: Fact B(2) runs at most twice ($O(n \log n)$ steps) and Fact A runs $O(1)$ times on $O(\log n)$ space ($n^{c_1}$ steps), so $\tau(0) \le n^{c_2}$ for a constant $c_2$.
   - At $t \ge 1$: at most $7$ forward recursive calls and $7$ backward recursive calls (at most $14$ calls total) at depth $t - 1$, plus $O(1)$ Fact A calls ($n^{c_1}$ steps) and $O(w(n))$ stack/register moves. Thus
     $$\tau(t) \;\le\; 14\,\tau(t - 1) + n^{c_3}$$
     for a constant $c_3 \ge c_2$. Solving the linear recurrence yields $\tau(t) \le 14^t \cdot n^{c_3} + \frac{14^t - 1}{13}\,n^{c_3} \le 2 \cdot 14^t \cdot n^{c_3}$. Since $T(n) \le d \log_2 n$,
     $$\tau(T(n)) \;\le\; 2 \cdot 14^{d \log_2 n} \cdot n^{c_3} \;=\; 2 \cdot n^{d \log_2 14 + c_3} \;=\; n^{O(1)}. \quad \square$$

*(Note on `FORK` activation: If $\mathcal{P}$ uses Fortune–Wyllie binary `FORK` instead of `SIMDAG`'s `act` register — assigning forked children of $p$ indices $2p+1, 2p+2$ so $\mathrm{parent}(p) = \lfloor (p-1)/2 \rfloor$ is `L`-computable — replacing $Q_2$ with `ACTIVE(p, t-1)` and adding `ACTIVE(parent(p), t-1)` works identically with the same $O(\log n)$ worktape, $O(\log^2 n)$ stack height, and $n^{O(1)}$ time.)*

---

## 3. Corollaries — Settling All Four Open Questions of Allender–Lange (2014, §4)

Recall the established equality cited in Allender–Lange (`ToC 2014`, p. 200 & p. 210):
$$\mathsf{Log(DCFL)} \;=\; \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) \;=\; \mathsf{CROW\text{-}TIME}(\log n) \qquad (\text{Sudborough 1978; Dymond–Ruzzo, \emph{JACM} \textbf{47}(1):16–45, 2000}).$$

- **Corollary 1 (Exact Collapse):**
  $$\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) \;=\; \mathsf{RevAuxPDA\text{-}SST}\bigl(O(\log n), O(\log^2 n), n^{O(1)}\bigr) \;=\; \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) \;=\; \mathsf{Log(DCFL)} \;=\; \mathsf{CROW\text{-}TIME}(\log n).$$
  *Proof.* By definition $\mathsf{RevAuxPDA\text{-}SST}(O(\log n), O(\log^2 n), n^{O(1)}) \subseteq \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)}) \subseteq \mathsf{DAuxPDA\text{-}TIME}(n^{O(1)}) = \mathsf{CROW\text{-}TIME}(\log n)$, and Theorem 1 supplies the closing inclusion $\mathsf{CROW\text{-}TIME}(\log n) \subseteq \mathsf{RevAuxPDA\text{-}SST}(O(\log n), O(\log^2 n), n^{O(1)})$. $\square$

- **Corollary 2 (All 4 §4 Bullets of `ToC 2014`, pp. 210–211):**
  1. **$\mathsf{OROW\text{-}TIME}(\log n)$:** Every owner-read, owner-write PRAM (Rossmanith 1991) is a restricted `CROW-PRAM`, so $\mathsf{OROW\text{-}TIME}(\log n) \subseteq \mathsf{CROW\text{-}TIME}(\log n) = \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ (in fact in $O(\log^2 n)$ stack height).
  2. **$\mathsf{PPM\text{-}Time}(\log n)$:** Every parallel pointer machine (Cook–Dymond 1993) is a `CROW-PRAM` with restricted arithmetic (as noted in `ToC 2014` p. 211), so $\mathsf{PPM\text{-}Time}(\log n) \subseteq \mathsf{CROW\text{-}TIME}(\log n) = \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ (in $O(\log^2 n)$ stack height).
  3. **Polylogarithmic pushdown height:** **Yes** — every language in $\mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$ is accepted by a reversible polynomial-time AuxPDA with pushdown height $O(\log^2 n)$ (Corollary 1).
  4. **One-input-face MPCVP and One-Dimensional Sandpile:** Since both lie in $\mathsf{Log(DCFL)}$ (`ToC 2014` p. 211, refs. `[8, 24, 25]`), by Corollary 1 **both** lie in $\mathsf{RevAuxPDA\text{-}SST}(O(\log n), O(\log^2 n), n^{O(1)}) \subseteq \mathsf{RevAuxPDA\text{-}TIME}(n^{O(1)})$.
