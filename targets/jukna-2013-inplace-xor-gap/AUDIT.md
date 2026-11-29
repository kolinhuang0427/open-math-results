# Adversarial Audit: `targets/jukna-2013-inplace-xor-gap/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS**  
**Date:** 2026-11-29  
**Target:** Stasys Jukna & Igor Sergeev, *Complexity of Linear Boolean Operators*, *Foundations and Trends in Theoretical Computer Science* **9**(1):1–123 (2013), DOI `10.1561/0400000063`, §1 & §7 Problem 7.15 follow-up (`linear.pdf` book p. 3 / PDF p. 13 and book p. 113 / PDF p. 123).

---

## 1. Independence & Sources Inspected

Read exclusively:
1. Primary source `https://web.vu.lt/mif/s.jukna/Knizka/linear.pdf` (extracted directly via `PDFKit`: PDF pp. 13–15 = §1, PDF pp. 121–125 = §7 incl. Problem 7.15 & follow-up on PDF p. 123 / book p. 113).
2. `targets/jukna-2013-inplace-xor-gap/TARGET.md`, `PROOF.md`, `verify.py`.
3. Independent checker report `notes/check-check-2.md` (Pass-2 PASS, `#823`) and `notes/indep_check_check-2.py`.
4. Gate 2 novelty receipt `notes/novelty-gate2-watch-4.md` (`PASS`, `#813`).

Ignored all author commentary/rationale/helper notes.

---

## 2. Statement Faithfulness & Scope Check

- **Verbatim match with `linear.pdf`:**
  - General XOR circuits (`linear.pdf` PDF p. 13 / book p. 3): DAG with $n$ zero-fanin inputs, $m$ zero-fanout outputs, unbounded fanin/fanout, size = total number of edges.
  - In-place XOR circuits (`linear.pdf` PDF p. 123 / book p. 113): $m = n$ registers initialized to $x_1, \dots, x_n$; each sequential step sums some subset of registers and overwrites one register (destroying its prior value); complexity = total number of summands (edges); finally the $n$ registers output $y = Ax$.
  - Problem 7.15 follow-up (`linear.pdf` PDF p. 123): *"A related and apparently easier question is to show that matrices $A$ whose in-place complexity is larger than $\mathrm{XOR}(A)$ exist."*
  - *(Minor non-blocking pagination note: `TARGET.md` cites `p. 111 / PDF p. 114` for the published FnT TCS pagination, whereas Jukna's preprint `linear.pdf` has book p. 113 / PDF p. 123; all quoted text and definitions are verbatim identical.)*
- **Honest open scope (`TARGET.md` L30–32):** Explicitly notes that main Problem 7.15 (explicit $\omega(n)$ in-place lower bound), invertible $\mathrm{GL}_n(\mathbb{F}_2)$ separation, and unbounded multiplicative ratio remain open.

---

## 3. Line-by-Line Adversarial Verification

- **Lemma 1 (`L9–16`):** For $n \ge 3$, $y_i = e_i \oplus e_{(i+1)\bmod n}$ are $n$ pairwise distinct weight-$2$ vectors, $\bigoplus_{i=0}^{n-1} y_i = 0$, and every $Y \setminus \{y_m\}$ forms the edge-incidence vectors of a spanning path on $n$ vertices (hence linearly independent of dimension $n - 1 = \dim \mathrm{Even}_n$, spanning $\mathrm{Even}_n$). **Sound.**
- **Lemma 2 (`L20–26`):** Depth-$1$ DAG gives $\mathrm{XOR}(C_n) \le 2n$. For the lower bound, tracing backwards along single-in-degree ancestors from each output node $v_i$ cannot terminate at an in-degree-$0$ non-input node (weight $0$) or an input node (weight $1$), hence terminates by acyclicity at a non-input node $u_i$ of in-degree $\ge 2$ computing $y_i$. Distinctness of $y_0, \dots, y_{n-1}$ yields $n$ distinct nodes of in-degree $\ge 2$, hence $\ge 2n$ edges. **Sound.**
- **Theorem 3 Part A (`L35–40`):** $n - 1$ steps $R_{t-1} \leftarrow R_{t-1} \oplus R_t$ ($2(n-1)$ summands) followed by $R_{n-1} \leftarrow R_0 \oplus \dots \oplus R_{n-2}$ ($n - 1$ summands) computes $(y_0, \dots, y_{n-1})$ in exact order at total cost $3n - 3$, validly permitted by Jukna–Sergeev §7. **Sound.**
- **Theorem 3 Part B (`L42–70`):**
  - Restricts w.l.o.g. to a minimum-cost valid $T$-step program (allowing $|S_t| \ge 0$, register copies, and arbitrary output permutations, hence holding under both fixed-order and up-to-permutation conventions), forcing $S_t \neq \{i_t\}$ for all $t$.
  - Monotone span sequence $W_0 \supseteq \dots \supseteq W_T = \mathrm{Even}_n$ with $\dim W_{t-1} - \dim W_t \le 1$ gives minimal $t^*$ with $\dim W_{t^*} = n - 1 \implies W_{t^*} = \mathrm{Even}_n$, $\dim W_t = n$ for all $t < t^*$, and $|S_t| \ge 2$ for all $t < t^*$ (since $|S_t| = 0$ puts $0$ in a register and $|S_t| = 1$ with $S_t \neq \{i_t\}$ duplicates a distinct register).
  - Unchanged registers $J = \{0, \dots, n-1\} \setminus \{i^*\}$ form a basis $B$ of $\mathrm{Even}_n$ at time $t^* - 1$, while $R_{i^*}^{(t^*-1)}$ has odd Hamming weight.
  - **Phase 1 (`L54–55`):** Odd-to-even register count increases from $0$ to $n - 1$ by at most $1$ per step $\implies t^* - 1 \ge n - 1$, each of cost $\ge 2 \implies \sum_{t=1}^{t^*-1} |S_t| \ge 2(n-1)$. **Sound.**
  - **Phase 2 (`L57–68`):** Parity forces $i^* \notin S_{t^*}$ ($S_{t^*} \subseteq J$), so steps $t^*, \dots, T$ depend solely on $B$. Unrolling produces a simple DAG $G_2$ with source set $U = \{u_j : j \in J\}$ and exactly $\sum_{t=t^*}^T |S_t|$ edges (each step creates a fresh node written to one register, so all active register pointers are distinct). Iterative elimination of $\mathbf{0}$, in-degree-$0$, and in-degree-$1$ non-source nodes preserves acyclicity, linear forms, and output pointers while non-increasing edge count (mod-$2$ parallel-edge cancellation only removes edges), yielding $G'_2$ with $|E(G'_2)| \le \sum_{t=t^*}^T |S_t|$. If $\mathrm{outdeg}_{G'_2}(u_{j_0}) = 0$, at most one output $y_m = b_{j_0}$ (by pairwise distinctness) can point to $u_{j_0}$, forcing $Y \setminus \{y_m\} \subseteq \mathrm{span}(B \setminus \{b_{j_0}\})$, contradicting $\dim \mathrm{span}(Y \setminus \{y_m\}) = n - 1 > n - 2 = \dim \mathrm{span}(B \setminus \{b_{j_0}\})$. Thus every $u_j \in U$ has $\mathrm{outdeg}_{G'_2}(u_j) \ge 1$, giving $\sum_{t=t^*}^T |S_t| \ge |E(G'_2)| \ge n - 1$.
  - Total cost $\ge 2(n - 1) + (n - 1) = 3n - 3$, giving exact gap $n - 3 \ge 1$ for all $n \ge 4$ and ratio $\frac{3}{2} - \frac{3}{2n} \to \frac{3}{2}$. **Sound.**

---

## 4. Verification Scripts & Novelty Check

- Re-executed `.venv/bin/python -u targets/jukna-2013-inplace-xor-gap/verify.py`: **PASS** (Suites 1–4, `exit 0`); independent Python AST audit confirmed zero float literals, zero `float()` calls, and zero true-division `/`.
- Re-executed `.venv/bin/python -u targets/jukna-2013-inplace-xor-gap/notes/indep_check_check-2.py`: **PASS** (`exit 0`).
- **Novelty:** Gate 2 PASS (`notes/novelty-gate2-watch-4.md`, `#813` by `watch-4`); independent web spot-check confirmed open status.

---

## 5. Verdict

**PASS.** Handing off to `watch-5` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
