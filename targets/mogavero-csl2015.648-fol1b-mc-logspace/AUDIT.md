# Adversarial Audit Report: `mogavero-csl2015.648-fol1b-mc-logspace`

**Verdict: `PASS`**

**Summary:** Verified verbatim against the published *CSL 2015* Version of Record (`LIPIcs.CSL.2015.648`, `CC-BY 3.0`, pp. 648–665). Both Theorem 1 ($\mathrm{FOL}[1\mathrm{b}]\text{ MC} \in \mathrm{L}$, via a deterministic stackless $O(\log N)$-space many-one reduction to $\mathrm{BFVP}$, even with binary $|D_m|$ and optional outer $\neg$) and Theorem 2 ($\mathrm{NC}^1$-hardness under $\mathrm{AC}^0$ reductions) are **mathematically sound, complete, and directly settle the open question in §3 p. 657** (under $\mathrm{L} \ne \mathrm{P}$, $\mathrm{FOL}[1\mathrm{b}]\text{ MC}$ is not $\mathrm{P}$-hard). Both [verify.py](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/verify.py) and an independent zero-shared-code check (`/tmp/independent_mogavero_audit.py`) pass with exit `0` under `.venv/bin/python -B -W error -u`.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded *CSL 2015* VoR PDF (`/tmp/mogavero_csl2015.pdf`, 18 pages, `doi:10.4230/LIPIcs.CSL.2015.648`):

- **Exact open question (§3, VoR p. 657 / PDF p. 10, immediately before Theorem 3.12):**
  > *"FOL[1b] is very well-behaved from the algorithmic point of view too. Indeed, we can provide a PTime model-checking procedure w.r.t. the combined complexity, which is based on a linear reduction to a two-player reachability game, whose solution is known to be in PTime [30]. **It remains open whether the problem is also hard for this class.**"*
  - Verbatim match in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/TARGET.md#L22-L26) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/PROOF.md#L3-L4) confirmed.
- **Definitions verified (pp. 651–655 & 657–659):**
  - Language signature $\mathcal{L} = \langle \mathrm{Ar}, \mathrm{Rl}, \mathrm{ar} \rangle$ with finite nonempty $\mathrm{Ar}, \mathrm{Rl}$ and $\mathrm{ar} : \mathrm{Rl} \to 2^{\mathrm{Ar}} \setminus \{\emptyset\}$ (`Def. 2.1`, p. 651).
  - Relational structure $\mathcal{R} = \langle D_m, \mathrm{rl} \rangle$ with $D_m \ne \emptyset$ and $r^{\mathcal{R}} \subseteq (\mathrm{ar}(r) \to D_m)$ (`Def. 2.2`, p. 652).
  - Syntax, free placeholders, semantics, and `FOL[1b]` fragment (`Def. 3.1–3.4`, pp. 652–655): $\varphi := \bot \mid \top \mid \wp\flat\mathsf{r} \mid (\varphi \wedge \varphi) \mid (\varphi \vee \varphi)$, where $\wp \in \mathrm{Qn}$, $\flat \in \mathrm{Bn}$, and $\mathsf{r}$ is a Boolean combination of relations sharing the same argument set $A$.
  - Section 4 trie-arena reduction (`Fig. 2`, pp. 658–659): confirms that Mogavero–Perelli's reachability game arena is indeed a prefix tree (trie) of depth $\le |\wp|$ and leaves bounded by the input relation tuples.

---

## 2. Line-by-Line Proof Audit ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/PROOF.md))

- **Background (`§2`, L20–24):** Buss (*STOC 1987*) $\mathrm{BFVP} \in \mathrm{ALOGTIME} \subseteq \mathrm{L}$ (and Lynch, *JACM 1977*, $\mathrm{BFVP} \in \mathrm{L}$) and closure $\mathrm{L}^{\mathrm{L}} = \mathrm{L}$ / $\mathrm{FL}$-closure are standard and correctly applied.
- **Step 0 (Outer Boolean structure, L31–36):** Stackless traversal (or left-to-right scan with parenthesis-matching for optional unary $\neg$) runs in $O(\log |\varphi|)$ space and preserves all outer connectives and constants while substituting $F(\alpha)$ at each leaf sentence $\alpha = \wp\flat\mathsf{r}$.
- **Step 1 (Zero-vector test & complementation, L38–52):**
  - Evaluating $\mathsf{r}(\vec 0)$ is a single $\mathrm{BFVP}$ instance of size $O(|\mathsf{r}|) \le O(N)$, hence in $\mathrm{L}$.
  - Dualizing $\wp$ ($\exists \leftrightarrow \forall$) and negating $\mathsf{r}$ commutes with bindings ($(a, x)\neg\psi \equiv \neg(a, x)\psi$), guaranteeing $\mathsf{r}'(\vec 0) = 0$ and therefore $(\mathsf{r}')^{\mathcal{R}} \subseteq \{t_u \mid u \in U\}$ — even when $|D_m|$ is exponentially larger than $|U|$ (binary $|D_m|$).
  - Edge cases $m = 0$ (constant $\mathsf{r} \in \{\bot, \top\}$ or combinations thereof), $U = \emptyset$, and unsatisfiable/tautological $\mathsf{r}$ all emit exact answers (`0` or `¬(0)`).
- **Step 2 (Canonical indexing & bijection $C \leftrightarrow S$, L54–70):**
  - Dropping unused bindings ($a' \notin A$, `Def. 3.2(6)`) and vacuous quantifiers ($x \notin V_\flat$, valid since $D_m \ne \emptyset$) preserves semantics.
  - Because `eq_ok(u)` and `in_R'(u)` depend only on the tuple function $t_u$, and `eq_ok(u)` forces $t_u(a) = t_u(a_i)$ whenever $x_a = x_i$, two tuples satisfying `eq_ok` have $\pi(u') = \pi(u) \iff t_{u'} = t_u$. Hence selecting the first index $u \in U$ realizing each $t_u$ (`canonical(u)`) puts $C$ in exact bijection with $S$ with zero duplicates.
  - All predicates (`eq_ok`, `in_R'`, `canonical`, `<_lex`, `same`) recompute representative argument indices $a_i$ on the fly and compose only a constant nesting depth ($\le 4$) of $O(\log N)$-space routines and $\mathrm{BFVP} \in \mathrm{L}$, using strictly $O(\log N)$ deterministic space.
- **Step 3 (Stackless iterative trie-formula emitter, L72–104):**
  - Exact character-for-character equivalence between the recursive left-associated formula $T(\mathrm{root})$ and the stackless iterative emitter holds for all trie shapes (including $k = 1$, $M = 1$, $d = 1, h = 0$, $d = 1, h = 1$, full $D_m^k$, and arbitrary branching): at each level $i$, opening emits $d + h - 1$ copies of `(` (plus `0 op_i` iff $h = 1$), and closing after leaf $u$ emits `)` iff $h = 1$ or $j \ge 2$, which is identically $\mathrm{has\_bot}(u, i) \lor \mathrm{has\_smaller}(u, i)$.
  - Binary-$|D_m|$ comparison (`L81`): checking whether $|D_m|$ has any `1`-bit above position $\lceil \log_2(|U| + 1) \rceil$ and otherwise comparing the low $O(\log N)$ bits is exact under both 0-indexed and 1-indexed bit conventions (verified exhaustively for $0 \le |U| \le 17, 1 \le |D_m| \le 19$ and for $|D_m| = 2^{200}$).
  - Size bound: $|F(\alpha)| = O(|C| \cdot k) \le O(\sum_r |r^{\mathcal{R}}| \cdot |\alpha|)$, summing across $\varphi$ to $O((\sum_r |r^{\mathcal{R}}|) \cdot |\varphi| + |\varphi|)$ (polynomially bounded by $O(N^3)$).
- **Theorem 2 (`NC^1`-hardness, L109–118):** Direct $\mathrm{AC}^0$ embedding of monotone $\mathrm{BFVP}$ ($\{\wedge, \vee, 0, 1\}$, $\mathrm{ALOGTIME}$-complete via De Morgan NNF) into quantifier-free $\mathrm{FOL}[1\mathrm{b}]$ ($\{\wedge, \vee, \bot, \top\}$) over a fixed 1-element $\mathcal{L}$-RS is airtight.

### Minor Non-Blocking Observations (No Fix Required)
1. **$\|\mathcal{R}\|$ convention ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/PROOF.md#L11)):** *CSL 2015* `Def. 2.2` (p. 652) defines $\|\mathcal{R}\| = |\bigcup_{r \in \mathrm{Rl}} r^{\mathcal{R}}|$, whereas `PROOF.md` L11 writes $\|\mathcal{R}\| = \sum_{r \in \mathrm{Rl}} |r^{\mathcal{R}}|$ (the sum of explicit table sizes, which is $\le N$). All logspace and polynomial output-size bounds hold cleanly since $\sum_{r \in \mathrm{Rl}} |r^{\mathcal{R}}| \le N$ and $U$ iterates over distinct relation symbols in $\mathsf{r}$.
2. **Non-claim parenthetical remark ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/PROOF.md#L119)):** Lists `canonical` alongside `deg`/`has_bot` as `TC^0`; strictly speaking `canonical` calls `in_R'` (which is in `NC^1`, not `TC^0`), though closure of `NC^1` under `NC^1` reductions still yields `NC^1`. This remark explicitly disclaims claiming `NC^1`-completeness and does not affect Theorem 1 or Theorem 2.

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Target [verify.py](file:///Users/kolin/Documents/open-math/targets/mogavero-csl2015.648-fol1b-mc-logspace/verify.py) (AST-clean, zero-float, zero-division):**
   ```
   .venv/bin/python -B -W error -u targets/mogavero-csl2015.648-fol1b-mc-logspace/verify.py
   ```
   Exit `0`:
   - `AST_CLEAN`
   - `EDGE_CASES_OK`
   - `RANDOM_SUITE_OK checked=400 flips=94 max_tokens=37`
   - `NC1_EMBED_OK cases=50`
   - `ALL_CHECKS_PASSED`

2. **Independent zero-shared-code check (`/tmp/independent_mogavero_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_mogavero_audit.py
   ```
   Exit `0`:
   - `[1] EXHAUSTIVE_2048_CHAR_FOR_CHAR_OK checked=2048` (all $2^8 = 256$ subsets of $\{0,1\}^3 \times 8$ quantifier prefixes, unsorted + injected duplicates: character-for-character equality between recursive $T(\mathrm{root})$ and stackless iterative emitter, strict binary parenthesization, token bound $\le 4k|C| + |C| + 3$, and exact `CSL 2015 Def. 3.3` semantics)
   - `[2] HUGE_BINARY_DOMAIN_OK (small exhaustive + |D_m|=2^200)` (exact bit-level `compare_deg_lt_binary_dom` verified exhaustively for small values and on sparse/diagonal relations with $|D_m| = 2^{200}$)
   - `[3] FULL_NESTED_SENTENCES_OK checked=500` (full nested outer `AND`/`OR`/`NEG`/`BOT`/`TOP` sentences over multiple argument sets with duplicates, repeated bindings, unused bindings, and vacuous quantifiers)
   - `[4] MP_TRIE_GAME_EQUIVALENCE_OK checked=200` (direct check against Mogavero–Perelli §4 two-player prefix-tree reachability game)
   - `INDEPENDENT_MOGAVERO_AUDIT_ALL_PASSED`
