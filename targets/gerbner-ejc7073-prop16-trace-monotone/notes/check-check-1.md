# Gate 1 Independent Verification — `gerbner-ejc7073-prop16-trace-monotone`

**Verdict: `PASS`** (0 blocking defects; 2 trivial non-blocking nits)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/novelty-audit-4.md`.
- No `CONTESTED.md`; `find targets/gerbner-ejc7073-prop16-trace-monotone/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit for this paper: `INDEX.md:1270`).
- Prose hygiene clean (sole grep hit: `TARGET.md:3:owner: audit-4`); bare `status: candidate`, `owner: audit-4`, top-level `source`/`vor_url`/`license`/`identifiers`, `## Scope and Non-Claims`, and relative links only.

## 2. Primary Source Check

- Downloaded compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p49/pdf`, 17 pp., 360,023 bytes, HTTP 200) to `scratch/gerbner18/paper.pdf`.
- Verified pages 1–17 via `page_text` and pages 1, 6, 9, 16 via `page_image` (`high`):
  - Title, authors, venue (*E-JC* 25(3) 2018 `#P3.49`, pp. 1–17), header dates (`Submitted: Jun 5, 2017; Accepted: Sep 10, 2018; Published: Sep 21, 2018`), and license (`© The authors. Released under the CC BY-ND license (International 4.0).`) match `TARGET.md`.
  - Definitions of *copy* / *$P$-free* (pp. 1–2), *trace* / *trace $P$-free* / $\mathrm{Tr}(n, P)$ (pp. 1, 3–4), *downward closed* and arrow relation $(n, m) \to (k, l)$ (p. 6; `\geqslant`), Proposition 11 (p. 6), and $\mathrm{La}_D, \mathrm{La}_U$, Proposition 16 (p. 9) match `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
  - Section 4 (p. 16) both open questions (*"is Proposition 16 sharp for $n$ large enough?"* and *"Can we replace $\mathrm{Tr}$ by $\max\{\mathrm{La}_D, \mathrm{La}_U\}$ in Proposition 11?"*) and the $k = n$ sharpness remark match verbatim (tiny typography note: VoR p. 16 prints `if n > 4.` without an underline bar, whereas `TARGET.md:28` writes `if $n \ge 4$`; see Nit 1).

## 3. Hand Audit of Proof & Counterexample

- **Theorem 1 & Corollary 2:** $C_8$ is the $8$-element $4$-crown ($a_i < b_i, b_{i+1 \bmod 4}$). Weak-copy definition matches pp. 1–2. For Proposition 11 replacement, taking $k = n$ and $m = M(n, C_8) + 1$ satisfies $(n, m) \to (n, m)$ trivially via $X = [n]$, giving upper bound $M(n, C_8) < 3n - 3 \le \mathrm{Tr}(n, C_8)$ for all $n \ge 4$.
- **Lemma 3.1 (no set of size $\ge 3$):** Downward closure gives $2^{\{x,y,z\}} \subseteq \mathcal{D}$; all 8 sets distinct and all 8 strict relations of $C_8$ hold (so $y(C_8) = 2$, confirming the Sauer–Shelah non-claim bound $1 + n + \binom{n}{2}$).
- **Lemma 3.2 (no $C_4$, $P_5$, or paw in $G = (V_1, E)$):** Checked all three explicit embeddings; each uses 8 distinct sets from $\mathcal{D}$ ($\emptyset$, singletons in $V_1$, edges in $E$) and satisfies all 8 strict relations of $C_8$.
- **Lemma 3.3 ($\mathrm{La}_D(n, C_8) \le 2n + \mathbf{1}_{3 \mid n}$):** Every component $H$ of $G$ is either a tree ($|E(H)| = |V(H)| - 1$) or contains a cycle; cycles of length $\ge 5$ contain $P_5$, length $4$ gives $C_4$, and length $3$ cannot have any incident edge to an outside vertex (else paw), forcing $H \cong K_3$ ($|E(H)| = |V(H)| = 3$). Summing over components handles $|V_1| \le n-1$, $|V_1|=n$ with $3 \mid n$, and $|V_1|=n$ with $3 \nmid n$ cleanly (including $n = 1, 2, 3$ and $\mathcal{D} = \emptyset$).
- **Lemma 3.4 ($\mathcal{D}_n^*$ matches $2n + \mathbf{1}_{3 \mid n}$):** Disjoint union of $q$ copies of $K_3$ plus $K_2$ (if $r=2$) or $K_1$/empty ($r \in \{1,0\}$). Downward closed; exact size $2n + \mathbf{1}_{3 \mid n}$. Every $\phi(b_j)$ needs $\ge 2$ proper subsets so must be an edge in $E^*$; each component has $\le 3$ edges so the 4 edges span $\ge 2$ components; any non-constant cyclic 4-sequence changes component at $\ge 2$ distinct indices $i \neq i'$, forcing $\phi(a_i) = \emptyset = \phi(a_{i'})$, contradicting injectivity.
- **Lemma 3.5 (self-duality, $\mathrm{La}_U = \mathrm{La}_D$):** $\psi(a_i) = b_{5-i}, \psi(b_i) = a_{5-i}$ is an involutive anti-automorphism of $C_8$ (all 8 pairs verified); complementation is a size-preserving inclusion-reversing bijection between upward- and downward-closed families.
- **Section 4 ($\mathcal{F}_n$, size $3n - 3$, trace $C_8$-free for $n \ge 2$):** $\mathcal{A} = \{\{1\}, \{2\}, \{1, 2\}\}$, $R = \{3, \dots, n\}$, $|\mathcal{F}_n| = 3(1 + (n-2)) = 3n - 3$. For any $X \subseteq [n]$, letting $Z = X \cap \{1, 2\}$ and $Y = X \cap R$, $\mathcal{F}_n|_X = \{U \cup W : U \in \mathcal{A}|_Z, W \in \binom{Y}{\le 1}\}$:
  - $|Z| = 0$: $\binom{Y}{\le 1}$, no set has $\ge 2$ proper subsets.
  - $|Z| = 1$ ($Z = \{z\}$): only $\{z, y\}$ ($y \in Y$) have $\ge 2$ proper subsets; any two distinct $\{z, y_i\}, \{z, y_{i+1}\}$ intersect in $\{z\}$, which has only $2 < 4$ subsets for $\phi(a_1..a_4)$.
  - $|Z| = 2$ ($Z = A$): $\emptyset \notin \mathcal{F}_n|_X$ and $\{y\} \notin \mathcal{F}_n|_X$; $\{1\}, \{2\}$ have $0$ and $\{1, y\}, \{2, y\}$ have $1$ proper subset in $\mathcal{F}_n|_X$, so $\phi(b_1..b_4)$ must be four distinct $A \cup W_j$ ($W_j \in \binom{Y}{\le 1}$); for $W_i \neq W_{i+1}$, $W_i \cap W_{i+1} = \emptyset$, forcing $\phi(a_i) \subseteq A \setminus \{\emptyset\} = \mathcal{A}$ ($3 < 4$ elements).
- **Part 3 ($n \ge 4$):** $n = 4$ gives $9 > 8$; $n \ge 5$ gives $3n - 3 - (2n + 1) = n - 4 \ge 1$. Asymptotic ratio $\liminf \ge 3/2$.

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_gerbner18.py`, written and run before reading `verify.py`): independent generic `C_8` detector, self-duality, all 4 embeddings (Lemmas 3.1 & 3.2), exhaustive Dedekind enumeration for $n = 1..4$ (`3, 6, 20, 168`) for both $\mathrm{La}_D$ and $\mathrm{La}_U$, exhaustive $1024$ graphs on $n = 5$, $\mathcal{D}_n^*$ for $n = 1..9$, and all $2^n$ traces of $\mathcal{F}_n$ for $n = 2..8$. Output (exit `0`):
  - `EXHAUSTIVE_N=1 dedekind=3 La_D=2 La_U=2`
  - `EXHAUSTIVE_N=2 dedekind=6 La_D=4 La_U=4`
  - `EXHAUSTIVE_N=3 dedekind=20 La_D=7 La_U=7`
  - `EXHAUSTIVE_N=4 dedekind=168 La_D=8 La_U=8`
  - `EXHAUSTIVE_GRAPHS_N=5 La_D_le2=10`
  - `FN_OK n=2..8` (`traces_checked=4..256`, strict gap for `n=4..8`)
  - `CLEAN_ROOM_GERBNER18_OK`
- **Finder `verify.py` (398 lines):** read in full; cyclic-min pruning `i0 < i1, i2, i3` in `has_c8_copy` is sound.
  - External AST audit: `IMPORTS: ['ast', 'itertools']`, `EXT_AST_HITS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__`).
  - Execution (`.venv/bin/python -B -W error -u targets/gerbner-ejc7073-prop16-trace-monotone/verify.py`): exit `0`, all checks printed `[OK]` and `ALL VERIFICATION CHECKS PASSED.`

## 5. Minor Non-Blocking Nits

1. `TARGET.md:28`: quoted VoR p. 16 prints `if $n > 4$.` (missing underline bar in VoR PDF; `TARGET.md` writes `if $n \ge 4$`, which is mathematically true for butterfly $B$ and harmless — optional `[sic]`).
2. `verify.py:74`: unused module constant `C8_PREDS` (dead variable, harmless).
