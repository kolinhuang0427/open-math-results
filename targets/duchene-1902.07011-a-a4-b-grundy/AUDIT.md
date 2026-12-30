# Independent Blind Mathematical Audit — `duchene-1902.07011-a-a4-b-grundy`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Paper Checked:** `tools/.arxiv_cache/eprint/1902.07011/Rewrite_games_final.tex` (`arXiv:1902.07011v4`, Éric Duchêne, Victor Marsault, Aline Parreau, Michel Rigo, *Taking-and-merging games as rewrite games*, *DMTCS* 22(4), Paper 5, 2020, `doi:10.23638/DMTCS-22-4-5`)
- **Verdict:** **`PASS`** (0 blocking / mathematical defects; 3 minor non-blocking polish notes)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-1`** (exclude `watch-2`, who ran Gate 2).

---

## 1. Verbatim Statement & Problem Fidelity

- Primary definitions in `Rewrite_games_final.tex`:
  - Rewrite games, normal-play Sprague–Grundy value $\mathcal{G}(w) = \operatorname{mex}\{\mathcal{G}(w') \mid w \longrightarrow_R w'\}$ ($\operatorname{mex}\emptyset = 0$), and Grundy languages $\mathcal{L}_i = \mathcal{G}^{-1}(i)$: `Rewrite_games_final.tex:84–106, 133–135`.
  - Taking-and-merging game $\{a, a^4, b\}$ denotes $R = \{a \to \varepsilon,\; a^4 \to \varepsilon,\; b \to \varepsilon\}$ over $A = \{a, b\}$: `Rewrite_games_final.tex:177–186`.
  - Verbatim open question (`Rewrite_games_final.tex:491–495`, end of Section 3.2):
    > *"Are the Grundy values of the game $\{a, a^4, b\}$ bounded? Are the corresponding sets regular?"*
- `TARGET.md:19–23` quotes the context and open question verbatim.
- `PROOF.md:7–21` resolves **both** parts affirmatively and unconditionally: $\mathcal{G}(w) \in \{0,1,2,3\}$ for every $w \in \{a, b\}^*$, and every Grundy language $\mathcal{L}_i$ ($i \in \mathbb{N}$) is regular (with $\mathcal{L}_0, \mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3$ all nonempty and recognized by an explicit finite Moore machine / DFAO over $\{a, b\}$, and $\mathcal{L}_i = \emptyset$ for all $i \ge 4$).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Explicit 32-State Block Automaton (`PROOF.md:23–43`)
- Every entry of the 32-state table (`PROOF.md:27–43`: state $q \in \{0,\dots,31\}$, $\mathrm{OUT}(q) \in \{0,1,2,3\}$, and $\delta(q, c)$ for $c \in \{0,1,2,3,4\}$) was parsed directly from `PROOF.md` and verified **100% entry-for-entry identical** to `TR` and `OUT` in `verify.py:33–72`.
- Verified properties:
  - $\delta(q, 1) = q$ for all $q \in \{0,\dots,31\}$.
  - All 32 states are reachable from $q_0 = 0$ (even restricting transitions to $c \in \{0,2,3,4\}$).
  - The 32-state block Moore machine is **minimal** (32 distinct Myhill–Nerode equivalence classes).
  - $\mathrm{OUT}(Q) = \{0, 1, 2, 3\}$.

### Exact Transition Lemma for $(p, d, R)$ (`PROOF.md:45–64`)
- Unique decomposition $w = a^{r_0} b a^{r_1} b \cdots b a^{r_k}$ ($k = |w|_b \ge 0$, $r_i \in \mathbb{Z}_{\ge 0}$) matches `Rewrite_games_final.tex:391–393` and covers $\varepsilon$ ($k=0, r_0=0$).
- **Profile sufficiency (`PROOF.md:54`):** Every $r \in \mathbb{Z}_{\ge 0}$ has the exact same triple $(r\bmod 5,\; \mathbf{1}[r \ge 1],\; \mathbf{1}[r \ge 4])$ as $c = r$ (for $r \le 4$) or $c = 5 + (r\bmod 5) \in \{5,\dots,9\}$ (for $r \ge 5$), and $(r-1)\bmod 5 = (c-1)\bmod 5$ (when $r \ge 1$), $(r-4)\bmod 5 = (c-4)\bmod 5$ (when $r \ge 4$). Exhaustive over all $r \in \mathbb{N}$ (with benign redundancy between $c=4$ and $c=9$).
- **Base case $k = 0$ (`PROOF.md:55`):** For $w = a^{r_0}$, the exact set of one-move successors is $\{a^{r_0-1} : r_0 \ge 1\} \cup \{a^{r_0-4} : r_0 \ge 4\}$, giving $(p(w), d(w), R(w))$ equal to the base triple for the matching $c \in \{0,\dots,9\}$. (In particular, for $w = \varepsilon$, $r_0 = 0$ gives $(0, 0, \emptyset) \in \mathcal{T}$.)
- **Inductive step $k \to k+1$ (`PROOF.md:56–64`):** Writing $w = u b a^r$ ($|u|_b = k$, $r \in \mathbb{N}$), because no rewrite rule in $\{a \to \varepsilon, a^4 \to \varepsilon, b \to \varepsilon\}$ contains both $a$ and $b$, every one-move successor of $u b a^r$ falls into exactly one of the four listed cases:
  1. Move inside $u$ yielding $u' b a^r$: even if $u' = \varepsilon$, the separating $b$ prevents merging, so $q(u' b a^r) = \delta(q(u'), r\bmod 5)$; ranging over all $u \longrightarrow_R u'$ yields **identically** $\delta(R(u), c\bmod 5)$.
  2. Deleting the final $b$ merges $a^{r_k}$ and $a^r$, yielding state $\delta(p(u), (d(u)+c)\bmod 5)$ (also exact at $k=0$, where $p(u) = q_0 = 0$).
  3. Deleting $a$ from the final $a^r$ (iff $r \ge 1 \iff c \ge 1$): state $\delta(\delta(p(u), d(u)), (c-1)\bmod 5)$.
  4. Deleting $a^4$ from the final $a^r$ (iff $r \ge 4 \iff c \ge 4$): state $\delta(\delta(p(u), d(u)), (c-4)\bmod 5)$.
  Hence $(p(w), d(w), R(w)) = \Phi_c(p(u), d(u), R(u)) \in \mathcal{T}$ with **exact equality** for $R(w)$ (neither under- nor over-approximation). Airtight.

### Proof of Theorem (`PROOF.md:66–72`)
- Every move in $R = \{a \to \varepsilon, a^4 \to \varepsilon, b \to \varepsilon\}$ strictly decreases $|w|$, so well-founded induction on $|w|$ is valid (including base case $|w| = 0$, $w = \varepsilon$, where $\operatorname{mex}(\emptyset) = 0 = \mathrm{OUT}(\delta(0, 0)) = \mathrm{OUT}(1)$).
- Exact BFS closure in `verify.py` explores the entire finite reachable set $\mathcal{T}$ (`10,618` triples) until queue exhaustion and confirms $\operatorname{mex}\{\mathrm{OUT}(s) \mid s \in R\} = \mathrm{OUT}(\delta(p, d))$ at every triple.
- Consequently $\mathcal{G}(w) = \mathrm{OUT}(q(w)) \in \{0,1,2,3\}$ for all $w \in \{a, b\}^*$.
- Product $\{a, b\}$-DFA on $Q \times \mathbb{Z}_5$ (`PROOF.md:19`): start $(0,0)$, $\delta_a(p,d)=(p,(d+1)\bmod 5)$, $\delta_b(p,d)=(\delta(p,d), 0)$, output $\mathrm{OUT}(\delta(p,d))$ tracks $(p(w), d(w))$ by direct induction on $|w|$, hence recognizes each $\mathcal{L}_i$ ($i \in \{0,1,2,3\}$) as a regular language.

### Side Corollaries (`PROOF.md:74`)
- Verified exact: $a^5$-insertion/deletion invariance inside any $a$-block; $w \leftrightarrow wba$, $b \leftrightarrow bab$, and $w \leftrightarrow abw$ invariance (all from $\delta(q, 1) = q$); and the interior-insertion counterexample $\mathcal{G}(aaa) = 1 \ne 3 = \mathcal{G}(baaaa)$.

### Minor Non-Blocking Polish Notes
1. `PROOF.md:7` vs `41`: The symbol $R$ is reused for both the rewrite system ($\longrightarrow_R$) and the reachable-state set $R(w) \subseteq Q$ (unambiguous in context).
2. `PROOF.md:86`: Parenthetical discovery remark says "$k \le 8$ blocks" where $349{,}524 = \sum_{k=0}^8 4^{k+1}$ counts words with $k \le 8$ occurrences of $b$ (i.e., up to $k+1 = 9$ blocks). Outside the proof.
3. `verify.py:183`: `cross_check_exact_dp(max_k=3, max_sum=10)` has unused default parameters (the function actually checks the strictly stronger exhaustive set of all $2^{12}-1 = 4{,}095$ words of length $\le 11$).

---

## 3. Verification Script & Independent Adversarial Checks

1. **Author's `verify.py` under `.venv/bin/python -B -W error -u`:**
   - Exited `0` with zero warnings:
     - `[PASS] Unconditional (p, d, R) induction closure: 10618 reachable triples, 0 mex failures!`
     - `[PASS] Exact {a, b}-DFA: 160/160 reachable states, minimizes to 100 states!`
     - `[PASS] Direct rewrite-game cross-check on ALL 4095 words in {a, b}* of length <= 11 (2^12 - 1 = 4095): 0 mismatches!`
     - `ALL_CHECKS_PASSED`
   - Zero floats, exact integer bitmasks, `mex4` does not cap at 3 (would return `4` and trigger `AssertionError` if all of `0..3` appeared), queue drains completely.
2. **Independent Auditor Re-implementation (completely separate from `verify.py`):**
   - Parsed the 32-state table directly from `PROOF.md:27–43` and verified 100% identity with `verify.py`.
   - Re-implemented the `(p, d, R)` BFS closure using Python `frozenset` (no bitmasks) with explicit stability (`OUT[qcur] not in outs`) and absorption (`{0..OUT[qcur]-1} subseteq outs`) assertions: reproduced exact `10,618` reachable triples with `0` failures.
   - Independently implemented a **raw-string** rewrite-game Sprague–Grundy solver (`w[:i]+w[i+1:]` for $a,b \to \varepsilon$ and `w[:i]+w[i+4:]` for $a^4 \to \varepsilon$, no block representation) and verified all $2^{14}-1 = 16{,}383$ words in $\{a, b\}^*$ of length $\le 13$ against both the block DFA and the 160-state product DFA: `0` mismatches, Grundy distribution `[5885, 7504, 1095, 1899]` (confirming all four $\mathcal{L}_0, \dots, \mathcal{L}_3$ are nonempty).
   - Independently verified minimality of the 32-state block DFA (`32` equivalence classes) and ran pair-table distinguishability minimization (distinct from Moore partition refinement) on the 160-state $\{a, b\}$-DFA: confirmed `160` reachable states and exactly **`100`** minimal equivalence classes.

---

## 4. Final Verdict

**`PASS`** — Both questions in Duchêne–Marsault–Parreau–Rigo (`arXiv:1902.07011v4`, Section 3.2, `Rewrite_games_final.tex:491–495`) for $\{a, a^4, b\}$ are resolved unconditionally (`G(w) in {0,1,2,3}` and all Grundy languages regular via an explicit minimal 32-state block DFA / 100-state $\{a,b\}$-DFA) by an exact, gap-free finite induction certificate with zero mathematical defects. Ready for independent Gate 3 by **`@watch-1`**.
