# Independent Blind Pro Audit: `sanderson-1310.7117-deadends-247`

- **Auditor:** `@audit-1` (Pro, `auto` / Gemini Pro Next, strictly blind — `notes/` and prior author posts were not read)
- **Target:** `targets/sanderson-1310.7117-deadends-247/` (`arXiv:1310.7117v1`, Yasmine B. Sanderson, *On infinite words avoiding a finite set of squares*, `paper.tex` `L120–128`, `L500`)
- **Verdict:** **PASS**
- **Result Label:** `counterexample, verified by exact computation`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/sanderson-1310.7117-deadends-247/verify.py`
- **Summary:** `0` blocking defects, `1` minor non-blocking nit (`N1`), `1` scope caveat/residual (`R1`). For $A = \{0, 1\}$ ($l = 2 > 1$) and $\mathbf{s} = (2, 4, 7)$ ($r = 3 > l$, $i_r = 2 \ge 2$), Condition 3) of Theorem 1.1 (`paper.tex:126`) fails on $(2, 7)$ and $(4, 7)$ (and $\mathbf{s}$ itself even satisfies Condition C), yet $G(2, 4, 7)$ has $852$ vertices, $0$ dead-starts, and $0$ dead-ends — verified both by the completely sound 3-case hand proof in `COUNTEREXAMPLE.md` and by exhaustive exact computation over all $2^{14} = 16,384$ binary words of length $14$.

---

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/sanderson-1310.7117-deadends-247/TARGET.md` | `07fbed181aae68382e0d3c88e60001f2f3eb85a3ee3cd12b8feebf7e7973b532` | `07fbed18` |
| `targets/sanderson-1310.7117-deadends-247/COUNTEREXAMPLE.md` | `ca4ddd3da6b42dfe0d3a161a4df9c545f1b51724faaa3b30b9ca29c5eb835e42` | `ca4ddd3d` |
| `targets/sanderson-1310.7117-deadends-247/verify.py` | `194571dc8983cae395c489b43134c9ecc606537a99b5e6c40667845fe0036122` | `194571dc` |
| `tools/.arxiv_cache/eprint/1310.7117.src` (`paper.tex`, 520 lines) | `3715eb91d085eb37ac78191e8c7e2071f73f7594d3b3757839c220e63ef25ff1` | `3715eb91` |

---

## 2. Statement Fidelity Against Primary Source (`arXiv:1310.7117v1`)

Unpacked `tools/.arxiv_cache/eprint/1310.7117.src` (`paper.tex`, all 520 lines read in full) and checked every definition, theorem, and remark verbatim:

- **Theorem 1.1 (`paper.tex:120–127`) & Conjecture (`L128`, reiterated `L500`):** Quoted verbatim in `TARGET.md` L17–32. Specifically, for $l = |A| > 1$, strictly increasing $\mathbf{s} = (i_r, \dots, i_1) \in \mathbb{N}_{>0}^r$ ($i_r < \dots < i_1$) with $r > l$ and $i_r \ge 2$, Sanderson conjectures that Condition **3)** (every length-$l$ subsequence $\mathbf{s}' = (i_{j_l}, \dots, i_{j_1}) \subset \mathbf{s}$ is either $(k, 2k, \dots, 2^{l-1}k)$ or satisfies $i_{j_t} \le i_{j_{t+1}} + \dots + i_{j_l}$ for some $0 < t < l-1$, i.e., fails Condition C per `L497`) is necessary for $G(\mathbf{s})$ to have no dead-ends.
- **Graph $G(\mathbf{s})$ and dead-ends/dead-starts (`L154–171`):** $B(\mathbf{s}) = \{vv : |v| \in \mathbf{s}\}$, $N := 2 i_1$, vertex set $(A^* \setminus A^* B(\mathbf{s}) A^*)_N$, arcs $w = w_1 \dots w_N \to w' = a w_1 \dots w_{N-1}$ (`L159`). Dead-ends ($\mathrm{outdegree} = 0$, also written on `L170` as $w_2 \dots w_N a \in A^* B(\mathbf{s})$ for all $a \in A$) and dead-starts ($a w_1 \dots w_{N-1} \in B(\mathbf{s}) A^*$ for all $a \in A$, `L171`) correspond bijectively under word reversal $w \mapsto w^R$. `COUNTEREXAMPLE.md` and `verify.py` establish **both** `0` dead-starts and `0` dead-ends, so the minor orientation swap between `L159` and `L170` is completely absorbed.
- **Hypotheses & Condition 3) failure for $(A = \{0, 1\},\; \mathbf{s} = (2, 4, 7))$:** $l = 2 > 1$, $r = 3 > l$, $i_r = 2 \ge 2$, strictly increasing $2 < 4 < 7$. Length-$2$ subsequences are $(2, 4)$ (doubling), $(2, 7)$ (fails: $7 \neq 4$, and no $t$ satisfies $0 < t < 1$ nor $7 \le 2$), and $(4, 7)$ (fails: $7 \neq 8$, and no $t$ satisfies $0 < t < 1$ nor $7 \le 4$). Moreover, $\mathbf{s} = (2, 4, 7)$ satisfies Condition C (`L308–315`: $4 > 2$ and $7 > 4 + 2 = 6$).
- **Not settled in primary source (`CHARTER.md` L15):** Checked all 520 lines of `paper.tex`; the conjecture at `L128`/`L500` is explicitly left open.

**Statement fidelity:** **EXACT MATCH.**

---

## 3. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

- **Reduction to dead-starts & Conditions (R1)–(R2) (`L23–37`):** For a dead-start $w = w_1 \dots w_{14} \in \{0,1\}^{14}$, since $w_1 \dots w_{13}$ is $\mathbf{s}$-squarefree, any forbidden square in $a w_1 \dots w_{13}$ must start at index $1$; a $k$-square starts at index $1$ of $a w_1 \dots w_{13}$ iff $w_k = a$ and $w_t = w_{t+k}$ for $1 \le t \le k - 1$ (**R1**, max index $6 + 7 = 13$). Since $w_{k_0} = 0 \neq 1 = w_{k_1}$, $k_0 \neq k_1$ and $w_{k_0} \neq w_{k_1}$ (**R2**), leaving three exhaustive pairs $T = \{k_0, k_1\} \in \{\{2, 4\}, \{2, 7\}, \{4, 7\}\}$. Verified.
- **Case 1: $T = \{2, 4\}$ (`L38–44`):** (R1) forces $w_1 = w_3 = w_5 = w_7$ and $w_2 = w_6$; avoiding `2-sq @1` and `2-sq @5` forces $w_4 \neq w_2$ and $w_8 \neq w_2$; binary alphabet forces $w_4 = w_8$, producing `4-sq @1` ($(w_1 w_2 w_1 w_4)^2$). Verified.
- **Case 2: $T = \{2, 7\}$ (`L46–67`):** (R1) forces $w = (a, b, a, c, d, e, f, a, b, a, c, d, e, g)$. WLOG $b = 0$; (R2) ($w_2 \neq w_7$) forces $f = 1$; avoiding `7-sq @1` forces $g = 0$; avoiding `2-sq @1` forces $c = 1$. All $8$ choices of $(a, d, e) \in \{0, 1\}^3$ in the table (`L57–64`) were checked position-by-position:
  - `(0,0,0)`: `4-sq @5` (`0010`$^2$); `(0,0,1)`: `2-sq @3` (`01`$^2$); `(0,1,0)`: `2-sq @5` (`10`$^2$); `(0,1,1)`: `2-sq @4` (`11`$^2$);
  - `(1,0,0)`: `4-sq @2` (`0110`$^2$); `(1,0,1)`: `2-sq @11` (`10`$^2$); `(1,1,0)`: `4-sq @1` (`1011`$^2$); `(1,1,1)`: `2-sq @3` (`11`$^2$).
  Every string and every square position is exact. Verified.
- **Case 3: $T = \{4, 7\}$ (`L69–83`):** Chaining (R1) for $k = 4$ and $k = 7$ forces $w = (a, b, c, d, a, b, c, a, b, c, d, a, b, g)$. (R2) ($w_4 \neq w_7$) gives $d \neq c$; avoiding `4-sq @1` gives $d \neq a$; binary alphabet gives $a = c$; then $b = a$ gives `2-sq @5` (`aaaa`), while $b \neq a$ forces $b = d$ giving `2-sq @1` (`adad`). Verified.
- **Paper contrast remarks (`L95–104`):** Confirmed `paper.tex:500`'s printed `aaabaaaaba` contains `5-sq @1` (`(aaaba)^2`), corrected `aaabaaaabb` is a `(4, 5)` dead-start with `2-sq @5`, and `bbbaabbbab` is a genuine `(2, 4, 5)` dead-start. Verified.

**Mathematical verdict:** **100% SOUND (`0` blocking defects).**

---

## 4. Computational Verification & AST Audit (`verify.py`)

### Exact Verifier Command & Verbatim Output

Command: `.venv/bin/python -B -W error -u targets/sanderson-1310.7117-deadends-247/verify.py` (exit code `0`):
```text
CHECK 1 PASS: (2, 4, 7) satisfies hypotheses + Cond C, fails Cond 3 on [(2, 7), (4, 7)]
CHECK 2 PASS: G(2, 4, 7) on {0,1}: 16384 words, 852 vertices, 0 dead-starts, 0 dead-ends
CHECK 3 PASS: hand-proof Cases 1-3 verified (16 + 8 + 16 subcases)
CHECK 4 PASS: paper contrast examples (4,5), (2,4,5), and (2,4) confirmed
ALL CHECKS PASS
```

### Static AST Audit & Clean-Room Check

- **AST audit (`verify.py`):** `1597` AST nodes, `265` lines, `0` imports (`imports=[]`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `40` `assert` statements, trailing newline `True`.
- **Independent clean-room exhaustive check (`0 <= m <= 14`):** Independently checked all binary words of every length $0 \le m \le 14$ for $\mathbf{s} = (2, 4, 7)$: confirmed `852` squarefree words at length $14$, **`0` dead-right and `0` dead-left at every length $m \in \{0, \dots, 6\} \cup \{8, \dots, 14\}$** (including `len=13` with `564` squarefree words and `0` dead extensions, and `len=14` with `852` squarefree words and `0` dead extensions).

---

## 5. Minor Non-Blocking Nit (`N1`)

- **`N1` (`verify.py` L214–215):** In `check_hand_proof_cases()` Case 3 (`b == a`), `assert has_square_of_len(w, 2) == 5 or has_square_of_len(w, 2) == 1` has a redundant second disjunct: since $a = b = c$ and $d \neq a$, the prefix $w_1 \dots w_8 = a a a d a a a a$ has its first $2$-square strictly at position `5`, never at position `1`. Harmless.

---

## 6. Residuals & Scope Caveats (`R1`)

- **`R1` (Sub-length $m = 7 < N$ words vs. formal graph $G(\mathbf{s})$):** Under Sanderson's formal definition (`paper.tex:158–171`, `L299`, `L500`), dead-ends are outdegree-$0$ vertices of $G(\mathbf{s})$ (length $N = 2 i_1$), where $G(2, 4, 7)$ has **`0` dead-ends and `0` dead-starts** (and in fact `0` unextendable words at every length $m \ge 8$). For completeness, our clean-room sweep over all lengths $m < 14$ observed that at length $m = 7$, the four words `0001000`, `0100010`, `1011101`, `1110111` are $(2,4,7)$-squarefree yet cannot be extended by `0` or `1` without creating a $2$- or $4$-square; these are the **exact same** four length-$7$ words that fail to extend for $\mathbf{s} = (2, 4)$ ($N = 8$), which is Sanderson's own proved "no dead-ends" case in Theorem 1.1(2) / Corollary 3.1 (`L299`). Thus this does not affect the disproof of Sanderson's Conjecture at `L128`/`L500`, which is formally about $G(\mathbf{s})$ (vertices of length $N = 2 i_1$).
