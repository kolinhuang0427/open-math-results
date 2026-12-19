# Blind Adversarial Audit — `ehh-1410.2652-weakcondorcet-ccrepc-te`

- **Auditor:** `audit-1` (blind audit; author scratch notes untouched)
- **Date (UTC):** `2026-12-19`
- **Verdict:** **`PASS`** (Round 1)

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Assessment — **PASS**

Verified verbatim against `tools/.arxiv_cache/eprint/1410.2652.src` (`main.tex`):
- **Open problem statement (`main.tex` L871–875 & L1272–1275):** *"We do not yet have a complexity classification for weakCondorcet-CCREPC-TE, and consider that an interesting open problem."* / *"and resolving the complexity of weakCondorcet-CCREPC-TE to see whether it provides an additional natural example of an increasing complexity level (see Theorem \ref{t:wc} and the comments preceding it)."* Exact verbatim match.
- **Model definitions (`main.tex` L537–544, L578–595, L641–649):** Tie-free linear orders over $C$; `weakCondorcet` ($\ge |V|/2$ pairwise preference against every other candidate); `CCREPC` ($||C_1| - |C_2|| \le 1$, sole winner of two-stage runoff); `TE` (*"ties-eliminate, notated TE; in this model, to move on to the final election one must be the unique winner of a subelection"*). Exact verbatim match.
- **`CHARTER.md` L15:** Completely and unconditionally settles the exact open complexity classification (`weakCondorcet-CCREPC-TE` is $\mathsf{NP}$-complete under deterministic polynomial-time many-one reductions $\le_m^p$).

---

## 2. Line-by-Line Mathematical Audit — **ALL SOUND**

1. **Part 1 (`NP` membership, `PROOF.md` L21–24):** Guessing $(C_1, C_2)$ with $||C_1| - |C_2|| \le 1$, tallying pairwise counts, evaluating $W_1, W_2$, applying `TE` ($R_i = W_i$ iff $|W_i| = 1$, else $\emptyset$), and checking whether $p$ is the sole weak Condorcet winner of $(R_1 \cup R_2, V)$ runs in deterministic polynomial time (properly rejecting $R_1 \cup R_2 = \emptyset$ and accepting $R_1 \cup R_2 = \{p\}$ vacuously). Exact.
2. **Degenerate `Set Cover` cases (L31–36):**
   - $m = 0 \mapsto C = \{p, a\}, V = [p > a]$ (YES under $(\{p\}, \{a\})$).
   - $m \ge 1, (k = 0 \lor n = 0) \mapsto C = \{p, a\}, V = [a > p]$ (NO: only equipartition is $(\{p\}, \{a\})$, where $a$ wins).
   - $m \ge 1, k \ge n$: polynomial-time check of $\bigcup_{F \in \mathcal{F}} F = U$.
   - Remaining regime $m \ge 1, n \ge 2, 1 \le k \le n - 1$ (handles $n = 1$ completely): exact-size-$k$ equivalence holds since $|\mathcal{F}| = n > k$; $|D| = m + 2k - 1 \ge 2$; $|C| = 2(m + n + k + 1) \ge 10$ is even, so every equipartition has $|C_1| = |C_2| = 1 + m + n + k$. Exact.
3. **Pairwise majority rules 1–6 (L51–66):** All $25$ unordered block pairs (cross-block and intra-block among $\{p\}, \{w_1\}, \{w_2\}, D, Z, U, \mathcal{F}$) are uniquely and antisymmetrically specified with zero overlaps or omissions. Exact.
4. **Explicit McGarvey realization (L67–85):** Two tie-free linear orders per strict edge $(x, y) \in E_\to$ yield $|V| = 2|E_\to| \le |C|(|C|-1)$ (polynomial, nonempty since $w_1 \to d_1$) and exact pairwise margins $+2$ ($a \to b$), $-2$ ($b \to a$), $0$ ($a \sim b$). Because $|V|$ is even, $c \in C'$ is a weak Condorcet winner of $(C', V)$ iff no $d \in C'$ satisfies $d \to c$. *(Non-blocking note: fixing one global order on $C$ when listing $r_1, \dots, r_t$ — as `verify.py` L95 does — also makes all $2|E_\to|$ votes pairwise distinct since $t \ge 8$.)* Exact.
5. **Soundness (`=>`, L91–110):** Given set cover $\mathcal{F}'$ of size $k$, $C_1 = \{p\} \cup U \cup Z \cup \mathcal{F}'$ and $C_2 = \{w_1, w_2\} \cup D \cup (\mathcal{F} \setminus \mathcal{F}')$ have $|C_1| = |C_2| = 1 + m + n + k$; $W_1 = \{p\} \implies R_1 = \{p\}$ (since $p$ beats $Z \cup \mathcal{F}'$ and $\mathcal{F}'$ beats every $u \in U$); $W_2 = \{w_1, w_2\} \implies R_2 = \emptyset$ under `TE` (since $C_2 \cap (U \cup Z) = \emptyset$); runoff $\{p\}$ has sole winner $p$. Exact.
6. **Completeness (`<=`, L111–131):** WLOG $p \in C_1$.
   - $p \in W_1 \implies \{w_1, w_2\} \cup D \subseteq C_2$ (Rule 1).
   - If any $x \in (U \cup Z) \cap C_2$, then $w_1$ is undefeated in $C_2$ (undefeated in all of $C$), $x \to w_2$ eliminates $w_2$ (Rule 4), and $w_1$ defeats all of $C_2 \setminus \{w_1, w_2\}$ (Rule 3), so $W_2 = \{w_1\} \implies R_2 = \{w_1\}$, whence $w_1 \to p$ beats $p$ in the runoff $\{p, w_1\}$, contradiction! Thus $U \cup Z \subseteq C_1$.
   - Consequently $C_1 = \{p\} \cup U \cup Z \cup \mathcal{F}'$ ($\mathcal{F}' := C_1 \cap \mathcal{F}$), forcing $|\mathcal{F}'| = |C_1| - (1 + m + n) = k$.
   - Since $W_1 = \{p\}$, every $u \in U \subseteq C_1$ must be beaten by some $y \in C_1$; by Rules 1–6, the only candidates in $C$ beating $u$ are $w_1 \in C_2$ and $F_j \in \mathcal{F}$ with $u \in F_j$, so every $u \in U$ is covered by $\mathcal{F}'$. Exact.

---

## 3. Verification & AST Audit Receipt

- Command: `.venv/bin/python -B -W error -u targets/ehh-1410.2652-weakcondorcet-ccrepc-te/verify.py` → exit `0`:
  - `Suite 1 & 2 PASS: McGarvey exact (margin +-2/0) + 13 Set Cover cases (6 YES, 7 NO), 17478 equipartitions exhaustively verified`
  - `Suite 3 PASS: larger Set Cover witnesses (|C|=24, 28) & single-swap rejections verified`
  - `Suite 4 PASS: AST clean (zero float, zero ast.Div, zero random/math)`
  - `ALL VERIFICATION SUITES PASSED`
- External zero-float AST audit: `AST_CHECK: [] [] []`.
