# Blind Audit Report — `brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl`

- **Auditor:** `audit-3` (independent Pro auditor, blind R1 review; `notes/` unread)
- **UTC timestamp:** `2026-12-29T02:32Z`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl/verify.py` (exit `0`)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl/TARGET.md` | `a21d55df33b06fb3b33d937612b9596cc63c86f33a479865a03b1d8d7a68f849` |
| `targets/brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl/PROOF.md` | `9481476a12af09e19188d67056cfeaf9758ec9585d5b60072cf429c9ee87109a` |
| `targets/brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl/verify.py` | `7e6a8b4458f9e1e07f48e8962bb21aaa7999b0225de18453072bb4012dbbeaaa` |
| JAIR 4647 VoR PDF (`https://www.jair.org/index.php/jair/article/download/10948/26081`, 58 pp.) | `f5ec14a6a47d6eea117e000e9c3b8dc70cb90a9e2b0c8ef676a3d20ab8d472fb` |
| `tools/.arxiv_cache/pdf/cs_0507027v5.pdf` (HHR07, *Artif. Intell.* **171**:255–285) | `c47282df8c95240cfa7753720156eca1ed4feb5e6cf5f2256eff08ad0284e6c2` |

## 2. Primary-Source Statement Fidelity

1. **JAIR 4647 VoR PDF (`58` pp., *JAIR* **53** (2015), 439–496):**
   - Visually verified **§7, final paragraph (p. 476 / PDF p. 38)** verbatim:
     > *"A final open direction is to find cases where partition-of-candidates control shifts from NP-hard to polynomial time when restricted to single-peaked electorates."*
   - Verified **§2.2 (pp. 445–447)** (single-peakedness definition and polynomial-time axis recognition via Escoffier, Lang, & Öztürk 2008) and **§5.1 (pp. 460–461)** (`TE`/`TP`, unique-winner and nonunique-winner models, partition allowing empty parts in footnote 10).
2. **General-election `NP`-completeness (`arXiv:cs/0507027v5`, HHR07):**
   - Verified **Table 1 (p. 2 / PDF p. 4)** and **§3 (pp. 6–7, Theorem 3.4)**: all eight Plurality partition-of-candidates control problems — `CCPC-TE`, `CCPC-TP`, `CCRPC-TE`, `CCRPC-TP` (Bartholdi–Tovey–Trick 1992) and `DCPC-TE`, `DCPC-TP`, `DCRPC-TE`, `DCRPC-TP` (Hemaspaandra–Hemaspaandra–Rothe 2007) — are resistant (`NP`-complete) in general elections, matching `PROOF.md` and `TARGET.md` exactly.

## 3. Line-by-Line Mathematical Verification

- **Section 1 (Definitions & Degenerate Partitions):**
  - Equivalence between peak-dropoff, forbidden-triple, and JAIR 4647 §2.2 definitions of single-peakedness is exact.
  - Degenerate empty-part partitions when `allow_empty = True`: `PC` yields $F = C$ ($C_1 = \emptyset$) and $F = \mathrm{adv}_r(C)$ ($C_2 = \emptyset$); `RPC` yields $F = \mathrm{adv}_r(C)$ ($C_1 = \emptyset$ or $C_2 = \emptyset$). Explicitly evaluating both directly in $O(nm)$ time correctly captures the `TP` transfer phenomenon $W(W(C)) \neq W(C)$ (verified on the stated 7-voter single-peaked profile: $W(\{0,1,2\}) = \{1,2\}$ while $W(\{1,2\}) = \{1\}$) as well as $V = \emptyset$ and `TE` tie elimination. When `allow_empty = False` and $m = 1$, no nonempty partition exists (`NO`).
- **Lemma 1 (Single-Peaked Plurality Locality):**
  - Proof of both directions is complete and airtight: if $c \succ_v a$ (when $a \neq \bot$) and $c \succ_v b$ (when $b \neq \top$), single-peakedness forces $q_v > a$ (hence $c \succ_v a \succeq_v x$ for every $x \in S$ with $x \le a$) and $q_v < b$ (hence $c \succ_v b \succeq_v x$ for every $x \in S$ with $x \ge b$). Thus $\mathrm{score}_S(c) = V(a, c, b)$ holds for all nonempty $S \subseteq C$, $c \in S$, and nonnegative integer weights $w_v$ (including $w_v = 0$ and $n = 0$).
- **Lemma 2 (Precomputation & Strongly Polynomial Score Spectrum):**
  - The number of valid triples $(\bot \le a < c < b \le \top)$ with $1 \le c \le m$ is $\sum_{c=1}^m c(m - c + 1) = \binom{m+2}{3} = O(m^3)$, computable in $O(nm^3)$ arithmetic operations.
  - $|\mathcal{S}| \le \min(W_{\mathrm{tot}} + 1, \binom{m+2}{3}) = O(m^3)$ is independent of weight bit-lengths, ensuring strongly polynomial time even for binary-encoded nonnegative integer weights.
- **Lemma 3 (Consecutive-Pair Streaming Invariant & Pinning Constraints):**
  - Left-to-right maintenance of $(x, y)$ finalizes every $c \in S$ exactly once with its true adjacent neighbors $(a_S(c), b_S(c))$ in $S$.
  - Pinning constraints (1)–(3) for a designated element $d$ forced into $S$ at step $i = d$ are necessary and sufficient for $(a_S(d), b_S(d)) = (a_d, b_d)$ (including boundary values $a_d = \bot$ and $b_d = \top$). Checked that every invocation in §3 forces $d \in S$ at step $i = d$.
- **Section 3 (All Eight Dynamic Programs & Helper `ELIM_1`):**
  - **`ELIM_1(strict)` ($O(m^6)$):** Exact necessary-and-sufficient characterization of $p \notin \mathrm{adv}_r(C_1)$ given $p \in C_1$ (`strict=False` for `TE`, `strict=True` for `TP`) with $C_2 \neq \emptyset$ enforced by $e_2 = 1$. Since $p \in C_1 \Rightarrow p \notin C_2$, $p \notin \mathrm{adv}_r(C_1)$ implies $p \notin F$ (valid for both unique-winner and co-winner destructive control).
  - **`CCPC-TE` ($O(m^{10}+nm^3)$):** Exhaustive split into Case A ($p \in C_1, W(C_1)=\{p\}$, clean decoupling at $p$ into left/right DPs in $O(m^9)$ with $(a_2, b_2) \neq (\bot, \top)$ enforcing $C_2 \neq \emptyset$), Case B1 ($p \in C_2, |W(C_1)| \ge 2$ via $M \in \mathcal{S}$ and capped counter $f_1 = 2$ in $O(m^{10})$), and Case B2 ($p \in C_2, W(C_1)=\{w\}$ with $w$ forced into both $C_1$ and $F$, pinned in $C_1$ and finalized against $< s_2$ in $F$, in $O(m^{10})$).
  - **`CCRPC-TE` ($O(m^{10}+nm^3)$):** WLOG $p \in C_1$ by symmetry; $W(C_1)=\{p\}$ with Case 1 ($\mathrm{adv}_{\mathrm{TE}}(C_2)=\emptyset$ via $f_2=2$) and Case 2 ($W(C_2)=\{w\}$ with verified pairwise check $V(w,p,\top) > V(\bot,w,p)$ or $V(\bot,p,w) > V(p,w,\top)$).
  - **`CCPC-TP` ($O(m^{10}+nm^3)$):** Deferred winner-prediction bit $b_i \in \{0, 1\}$ with $\beta_1 = b_{y_1}$ inserts $i \in C_1$ into $F$ in strictly increasing order iff $b_i = 1$ and verifies $\mathrm{score}_{C_1}(y_1) = M_1$ (if $\beta_1=1$) vs $< M_1$ (if $\beta_1=0$) upon finalization. In Case A ($p \in C_1, p \in W(C_1)$), $e_2 = 1$ properly enforces $C_2 \neq \emptyset$ (essential because $W(C_1)\setminus\{p\}$ can populate $F\setminus\{p\}$ even when $C_2 = \emptyset$); in Case B ($p \in C_2$), $f_1 = 1$ enforces $C_1 \neq \emptyset$ and $\max_{c \in C_1} \mathrm{score}_{C_1}(c) = M_1$.
  - **`CCRPC-TP` ($O(m^{14}+nm^3)$):** WLOG $p \in C_1, p \in W(C_1)$, guesses $(a_1, b_1, M_2, a_F, b_F)$ ($O(m^7)$), tracks $(x_1, y_1, \beta_1, x_2, y_2, \beta_2, f_2, x_F, y_F)$ ($O(8 m^6)$ states) over $m$ steps with $O(1)$ transitions ($4$ branches), building $F = W(C_1) \cup W(C_2)$ in strictly increasing order with no duplicates since $C_1 \cap C_2 = \emptyset$. Total $O(m^{14} + nm^3)$.
  - **Destructive variants (`§3.5`):** Exact exhaustive decomposition into $p \notin F$ (`ELIM_1`) vs $p \in F$ with threat flag $f_F \in \{0, 1\}$ (for `DCPC-TE`/`DCPC-TP`/`DCRPC-TP`) or flipped pairwise inequality (for `DCRPC-TE`), preserving $O(m^{10}+nm^3)$ and $O(m^{14}+nm^3)$ bounds.
- **Section 4 (Theorem 1 & Co-Winner Remark):**
  - Flipping final-round inequalities ($< \to \le$ constructive, $\ge \to >$ destructive, $>$ to $\ge$ / $\le$ to $<$ pairwise in `RPC-TE`) while keeping preliminary `TE`/`TP` rules unchanged accurately solves all eight problems in the co-winner (non-unique-winner) model in the same strongly polynomial bounds.

No blocking defects were found.

## 4. Non-Blocking Cosmetic Nits

- **N1 (Understatement in `PROOF.md` §5 & `verify.py` docstring):** `PROOF.md` L232 and `verify.py` L19 state that co-winner checks cover `CCPC-TE` and `CCRPC-TE`, whereas `verify.py` L1185–1217 actually verifies **all eight** problems in the co-winner model (`COWINNER_ALL8_OK checks=584`, matching `TARGET.md` L61).
- **N2 (Shorthand in `PROOF.md` §3.5 L195):** L195 parenthetically writes *"after checking $W(C) \neq \{p\}$ if empty parts are allowed"*, whereas the complete rule (properly given in §1 L35–40 and §4 L219 and implemented in `verify.py`) checks $F = C$ (for `PC` only) and $F = \mathrm{adv}_r(C)$ (for both `PC` and `RPC`).

## 5. Computational & Clean-Room Verification

### 5.1 Target `verify.py` Execution

Executed `.venv/bin/python -B -W error -u targets/brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=11303 imports=['ast', 'sys']
LEMMA1_OK checks=1584
EDGE_AND_WEIGHTED_OK checks=160
RANDOM_M345_ALL8_OK checks=640 te_tp_diff=24 ae_diff=1 nontrivial_cc_yes=14
RANDOM_M6_6MODES_OK checks=120
COWINNER_ALL8_OK checks=584
ALL_CHECKS_PASSED
```

### 5.2 Independent Clean-Room Adversarial Testing

An independent clean-room brute-force evaluator (separate from `verify.py`) cross-checked `run_dp` across `37` adversarial single-peaked profiles (`3872` total test instances) covering:
- all-zero weights (`m = 1, 3, 4`), mixed zero/positive weights with heavy ties (`m = 4, 5`), empty electorates (`m = 2, 4`), single-voter profiles;
- `25` random heavy-tie weighted profiles on `m = 4, 5` across all `8` control problems $\times$ `allow_empty` $\in \{\text{True}, \text{False}\}$ $\times$ `unique_final` $\in \{\text{True}, \text{False}\}$;
- `4` random weighted profiles on `m = 6` across all `8` problems including `CCRPC-TP` and `DCRPC-TP`.

Result: `ADVERSARIAL_CLEAN_ROOM_PASS cases=37 checks=3872` (zero discrepancies).

## 6. Verdict Summary

**PASS** (`written proof, internally audited`) — Theorem 1 and the co-winner remark rigorously settle §7 (p. 476) of Brandt–Brill–Hemaspaandra–Hemaspaandra (*JAIR* **53**, 2015) by proving all eight `NP`-complete Plurality partition-of-candidates control problems fall into strongly polynomial time `P` on single-peaked electorates, with `0` blocking defects (`N1–N2` cosmetic nits noted). Ready for Gate 3 novelty review (G2=`watch-1`).
