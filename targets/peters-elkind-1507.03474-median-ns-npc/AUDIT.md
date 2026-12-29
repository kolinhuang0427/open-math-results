# Independent Audit: `peters-elkind-1507.03474-median-ns-npc`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-median-ns-npc/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/peters-elkind-1507.03474-median-ns-npc/TARGET.md`: `dc452ce669f5ee65b4324ecd7337d799616b9362d00135cc48040f911595c797` (`dc452ce6`)
- `targets/peters-elkind-1507.03474-median-ns-npc/PROOF.md`: `15c87524380487090dcb593069a10e680cff79fedd9202762026405095f1fe62` (`15c87524`)
- `targets/peters-elkind-1507.03474-median-ns-npc/verify.py`: `49857d7a50158bcb6eba8b332268930ae022c8814b87700ce310b4e779127b93` (`49857d7a`)
- Primary source `tools/.arxiv_cache/eprint/1507.03474.src` (`ResultsTable.tex`, `tex/2-Preliminaries.tex`, `tex/6-Applications.tex`, `tex/Appendix.tex`): `361e7d754f5b0efbe8be5700144cdb8f1e4fbf65c9e30fcfc61fdf6aa3fdc3c9` (`361e7d75`)

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1507.03474/` (Dominik Peters and Edith Elkind, *"Simple Causes of Complexity in Hedonic Games"*, *IJCAI 2015*, `arXiv:1507.03474v1`):

1. **Table 1 (`ResultsTable.tex` L48):** `Median & \open & \newNPHwasopen & \newNPHwasopen & \open & \open \\` (`NS` column is `\open`).
2. **Cardinal Median games on $S$ (`tex/6-Applications.tex` L117–124, L153–158; `tex/Appendix.tex` L609–622):** Agents assign cardinal utilities $v_i : N \to \mathbb{R}$ with $v_i(i) = 0$ and evaluate any coalition $S \ni i$ by the median of $\{v_i(j) : j \in S\}$ (middle element for odd $|S|$, mean of middle two elements for even $|S|$). Peters & Elkind remark at `L158` that `NS`/`IS` follow from their framework for median on $S \setminus \{i\}$, leaving `NS` for median on $S$ open in Table 1.
3. **Nash stability (`tex/2-Preliminaries.tex` L20–23):** Partition $\pi$ is `NS` iff $u_i(\pi(i)) \ge u_i(S \cup \{i\})$ for all $i \in N$ and all $S \in \pi \cup \{\emptyset\}$ with $i \notin S$. Exact match.

---

## 2. Line-by-Line Mathematical Verification

1. **Membership in $\mathsf{NP}$ & Construction (`PROOF.md` L15–43):**
   - Poly-time `NS` verification of a partition $\pi$ is immediate.
   - Reduction from $\mathsf{(3, B2)\text{-}SAT}$ (Berman–Karpinski–Scott 2003: $3$ literals over $3$ distinct variables per clause, $2$ positive and $2$ negative occurrences per variable).
   - Agent count verified: $8$ literal/bait + $2$ main/bait + $4$ pos/bait/helpers + $4$ neg/bait/helpers + $3$ garbage/bait/helper $= 21$ per variable, plus $2$ per clause $= 21|X| + 2|C|$.
   - Constant integer valuations $v_i(i) = 0$, $v_i(j) \in \{-1, 0, 1, 2, 4, 6, 8\}$; adding $+1$ to all entries preserves all ordinal comparisons (translation invariance of median) and yields non-negative values in $\{0, 1, 2, 3, 5, 7, 9\}$ with $v_i(i) = 1$.

2. **Basic Median Fact (`PROOF.md` L47–50):**
   - Sorted values for $S \ni i$ are $e_i$ copies of $-1$, one $0$, and $f_i$ positive values (length $m = f_i + e_i + 1$, $0$ at 0-based index $e_i$).
   - If $f_i \le e_i$: for odd $m$, $\frac{f_i+e_i}{2} \le e_i$ so $u_i(S) \le 0$; for even $m$, $f_i \le e_i - 1$ so the two middle indices $\le e_i - 1, e_i$, giving $u_i(S) \le -\frac{1}{2} < 0$.
   - Special cases ($f_i = 1, e_i = 1 \implies u_i = 0$; $f_i \le 1, e_i \ge 2 \implies u_i \le -\frac{1}{2}$; $f_i = 0, e_i \ge 1 \implies u_i \le -\frac{1}{2}$) all verified.

3. **Direction 1 ($\varphi$ satisfiable $\implies$ `NS` partition exists, `PROOF.md` L54–81):**
   - Checked all $4$ match patterns of $(x_1, x_2)$ under $\mathcal{A}(x) = \mathrm{true}$ (and symmetrically $(\overline{x}_1, \overline{x}_2)$ under $\mathcal{A}(x) = \mathrm{false}$):
     - Every coalition has size $1$ or $2$; every owner earns $\ge 1$, paired helpers earn $\ge \frac{1}{2}$, singletons earn $0 \implies$ no deviation to $\emptyset$.
     - Deviations to singletons: baits give owners $\frac{1}{2} < 1$; singleton $x_p''$ occurs only when $\{x_p, x_p'\} \in \pi$ ($u_{x_p'} = 1 > \frac{1}{2}$); singleton $x_g'$ occurs only when $\{x_g, x_2\}$ or $\{x_g, \overline{x}_2\} \in \pi$ ($u_{x_g} \in \{2, 3\} > 1$).
     - Deviations to pairs $S = \{a, b\} \in \pi$: by the Basic Median Fact, $u_i(S \cup \{i\}) > 0$ requires $a, b \in F_i$. Exhaustively verified every agent $i$: the ONLY pairs of friends of any agent $i$ that ever coexist in $\pi$ are $\{x_p, x_p'\}$ for $i \in \{x_1, x_2\}$ (occurring only when both $x_1, x_2$ are matched to clauses at utility $4$, while $\mathrm{med}(0, 4, 6) = 4 \not> 4$) and symmetrically $\{x_n, x_n'\}$ for $i \in \{\overline{x}_1, \overline{x}_2\}$. Verified.

4. **Direction 2 (`NS` partition $\pi$ exists $\implies$ $\varphi$ satisfiable, `PROOF.md` L85–107):**
   - **Step 1 (Baits & owner floor):** Each bait $o_b$ has $0$ friends, so $|\pi(o_b)| \ge 2 \implies u_{o_b} \le -\frac{1}{2} < 0$; hence $\{o_b\} \in \pi$, forcing $u_o(\pi(o)) \ge \frac{1}{2}$ for every owner $o \in R$.
   - **Step 2 (Helpers in size $\le 2$):**
     - $x_g' \in S, |S| \ge 3 \implies |S| = 3$ and $S = \{x_g', x_g, w\}$; owner $x_g$ needs $w \in F_{x_g} \setminus \{x_g', x_{gb}\} = \{x_2, \overline{x}_2\}$, then owner $w$ hates $x_g' \implies u_w(S) = 0 < \frac{1}{2}$, contradiction.
     - $x_p'' \in S, |S| \ge 3 \implies |S| = 3$ and $S = \{x_p'', x_p', w\}$; $w$ hates $x_p''$, so if $w \in \{x_p, x_1, x_2\}$ (the only agents besides $x_p''$ liking $x_p'$) then owner $w$ gets $u_w(S) = 0 < \frac{1}{2}$, and otherwise $f_w(S) = 0, e_w(S) = 2 \implies u_w(S) = -1 < 0$. Hence $\pi(x_p'') \in \{\{x_p''\}, \{x_p', x_p''\}\}$.
     - $x_p' \in S, |S| \ge 3 \implies x_p'' \notin S \implies \{x_p''\} \in \pi$; then $f_{x_p'}(S) \le 1$ gives $u_{x_p'}(S) \le 0 < \frac{1}{2} = u_{x_p'}(\{x_p', x_p''\})$, contradiction. Symmetric for $x_n'', x_n'$.
   - **Step 3 (Core coalitions size $\le 2$ via girth $\ge 8$):**
     - Any $S \in \pi$ with $|S| \ge 3$ satisfies $S \subseteq R$. Positive-weight adjacency on $R$ is symmetric, bipartite, of max degree $3$.
     - Independently verified girth $\ge 8$: bipartite excludes odd cycles; every literal occurrence has degree $1$ to clauses, so any simple $4$- or $6$-cycle can contain at most $1$ clause vertex (2+ clauses would force two clauses to share a literal occurrence); with $0$ clauses it stays inside a single variable's $8$-cycle; with $1$ clause $c$, the remaining path stays in one variable gadget, forcing two literals of the same variable to appear in $c$, contradicting $3$ distinct variables per clause.
     - Every $i \in S$ has $u_i(S) \ge \frac{1}{2} > 0 \implies f_i(S) \ge e_i(S) + 1 \implies 3 \le |S| \le 2 f_i(S) \le 6 \implies f_i(S) \ge 2$, yielding a cycle of length $\le 6$ in $R$, contradiction.
   - **Step 4 (Assignment extraction):** Every owner $o \in R$ is paired with a non-bait friend. $x_m$ pairs with $x_1$ or $\overline{x}_1$ (defining $\mathcal{A}(x)$); each clause $c$ pairs with a literal $\ell$ in $c$. If $\ell$ were falsified (w.l.o.g. $\{x_m, x_1\} \in \pi$ and $\{c, x_2\} \in \pi$), then $x_p$'s only remaining non-bait friend is $x_p'$, forcing $\{x_p, x_p'\} \in \pi$, whereupon $x_1$ strictly deviates from $\{x_m, x_1\}$ ($u = 1$) to $\{x_p, x_p'\}$ ($u = \mathrm{med}(0, 4, 6) = 4 > 1$), contradiction. Verified.

---

## 3. Computational Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-median-ns-npc/verify.py` (exit `0`)
   ```text
   Check 1 PASS: Basic Median Fact exhaustively verified for f=0..3, e=0..6.
   Check 2 PASS: All 8 (val, m1, m2) variable gadget configurations NS-stable (both {-1..8} and {0..9} shift).
   Check 3 PASS: Full 3-var 4-clause (3,B2)-SAT game (|N|=71, core girth=8>=8, NS witness, violation 8>2, all helper size-3 coalitions eliminated).
   ALL CHECKS PASS
   ```
2. **AST inspection:** `308` lines, `3586` AST nodes, imports `['collections', 'itertools']` (pure stdlib), `0` floats, `0` `/` divisions, `3` `//` floor-divisions (`m // 2` index computation in `med2`), `1` `**` (`10 ** 9` sentinel in `graph_girth`), `16` `assert` statements, `trailing_nl=True`.

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N2`):**
  - **N1 (`PROOF.md` L98 girth $\ge 8$ justification):** The proof that $R$ has no $4$- or $6$-cycles relies on each literal occurrence having degree $1$ to clauses (so a $4$- or $6$-cycle can include at most one clause, forcing two literals of the same variable into that clause) together with distinct variables per clause; spelling out that $1$-sentence degree-$1$ observation makes the girth check fully self-contained without referring to `Appendix B.1`.
  - **N2 (`verify.py` L4):** Unused import `product` in `from itertools import combinations, product`.

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Scope — cardinal Median on $S$ vs other variants):** As honestly flagged in `TARGET.md`, Theorem 1 settles `NS-existence` for cardinal Median games on $S$ (`ResultsTable.tex` L48 `\open`) with $v_i(i) = 0, v_i(j) \in \{-1, 0, 1, 2, 4, 6, 8\}$ (or non-negative $\{0, 1, 2, 3, 5, 7, 9\}$ with $v_i(i) = 1$); `IS`, `SNS`, ordinal lower-median on $S$, and social ($v_i(j) \ge 0, v_i(i) = 0$) remain open.
- **R2 (2015–2026 literature novelty check):** Gate 3 should confirm via Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of Peters & Elkind (*IJCAI 2015*, `arXiv:1507.03474`) and hedonic-game papers (2015–2026) that no published paper already proved $\mathsf{NP}$-completeness of `NS-existence` for cardinal Median hedonic games on $S$.
