# Independent Check Report (`check-3`) — `targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/`

- **Target:** `targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/` (`arXiv:1305.6376v1`)
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary sources inspected:**
  - `tools/.arxiv_cache/eprint/1305.6376v1/mt11.tex` (Section 2 lines 259–355 fractional/half pebbling definitions, lines 913–965 $T^3_d$ base case, Section 6 lines 1647–1651 Open Problem 3)
  - `tools/.arxiv_cache/eprint/1005.2642/paper.tex` (Def. `d:pebbling` lines 967–998, Def. `d:nice` lines 1886–1899, Klawe theorem & $s_{\mathrm{root}}$ technical footnote lines 1857–1880, Theorem `t:eight-thirds` lines 2080–2098)
- **Gate 2 novelty status:** **PASS** already on file (`notes/novelty-gate2-watch-1.md`, board `#374`).
- **Overall Verdict:** **PASS**

---

## 1. Statement Faithfulness (Primary Sources vs. `TARGET.md` and `PROOF.md`)

1. **Open Problem 3 (`mt11.tex` lines 1647–1651):** Quoted verbatim in both `TARGET.md` and `PROOF.md` §0.
2. **Fractional / Half Pebbling Rules (`mt11.tex` lines 263–349; `1005.2642` Def. `d:pebbling` lines 967–998):**
   - `TARGET.md` and `PROOF.md` §1.2 accurately distinguish Vanderzwet's stricter rule `(iii)` (`b(i) + w(i) = 1` on white placement) and root condition (`p(root) = 1`) from Cook et al.'s permissive white-placement rule (`b(i) + w(i) <= 1`) and `b(root) = 1`.
   - Theorem 1 obeys Vanderzwet's stricter white-topping rule at every move and achieves `b(root) = 1`; Theorems 2 and 3(a)–(c) hold under the more permissive rule and weaker `p(root) = 1` condition (hence simultaneously under both conventions), and Theorem 3(d) explicitly notes the non-sliding `Pi_2` distinction between `b(root) = 1` (`3`) and `p(root) = 1` (`5/2`).
   - Klawe's (1985) theorem is invoked on the persistent black-white pebbling cost of $G'(\Pi^h_d, c)$ (`({s_root}, empty)` final configuration, black pebble kept on `s_root`), matching `1005.2642` lines 1857–1880.

No statement drift or missing edge cases were found.

---

## 2. Proof Audit (`PROOF.md` §§1–5)

- **Lemmas 1–2 (§1.3):** Leaf-white elimination ($b'_t(\ell) := b_t(\ell)+w_t(\ell), w'_t(\ell):=0$) preserves validity under both sliding and non-sliding models. LP rational discretization over fixed finite move transcripts yields exact $1/c_0$ pebblings without assuming attainment at bounded length.
- **Theorem 1 (§2):** Induction $\mathrm{UB}(d,h)$ cleanly maintains root isolation, peak $\le M_{d,h} = \frac{d-1}{2}h + 1$, pre-firing bound $\le M_{d,h} - \frac{d-1}{2}$, and post-firing white-weight bound $\le M_{d,h} - d$, exploiting $u_j \notin P_{j'}$ for distinct children of the root.
- **Theorem 2 (§3, Lemmas 3–6):**
  - Lemma 3 gives exact interval containment $a \to^* b \iff [L(b), R(b)] \subseteq [L(a), R(a)]$ with $s = c(d-1)$ and $s_{\mathrm{root}} \to^* a$ for all $a$.
  - Lemma 4 verifies all three Klawe niceness conditions (level-wise cone translation isomorphism, incomparable children, and disjoint leftmost/rightmost leaf paths $P_1, \dots, P_m$ avoiding $u$'s cone).
  - Lemma 5 proves $B(G'(\Pi^h_d, c)) = c((d-1)(h-1) + 1)$ via first-blocking-time disjoint off-path sibling paths $Q_u$ and a matching recursive black-pebbling algorithm.
  - Lemma 6 (Bidirectional LR/RL Half-Overhead Sliding Lemma) proves $\min(\mathrm{peak}_{\mathrm{LR}}, \mathrm{peak}_{\mathrm{RL}}) \le \max(W_{\mathrm{start}}, W_{\mathrm{end}}) + \lfloor c/2 \rfloor$ for $d = 2$, yielding $\mathrm{FR}(\Pi_h) \ge \frac{h}{2} - \frac{1}{2}$ (and $\ge \frac{h}{2}$ without black sliding; $\frac{d-1}{2}h - \frac{d}{2}$ / $\frac{d-1}{2}h - \frac{d-2}{2}$ for $d \ge 3$).
- **Theorem 3 (§4):** Direct continuous proofs over $\mathbb{R}$ (zero discretization) establish $\mathrm{FR}(\Pi^2_d) = d$, $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1)+1$, $\mathrm{FR}(\Pi_4) = 3$, and non-sliding $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_2) = \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_3) = 3$ under $b(\mathrm{root}) = 1$. Every step of the overlapping-subpyramid case split for $\Pi_4$ (`Cases A`, `B-i`, `B-ii` with `j'=2` and `j'=1` subcases `1–3`) was checked and verified valid.
- **Propositions 1–2 (§5):** Constructive white-sliding strategies on $\Pi_3, \Pi_4$ (`2`, `8/3`) and even-$c$ blowup edge-pruning strategies on $G'(\Pi_2, c)$ (`3c/2 + 1` visiting, `3c/2 + 2` persistent) accurately demonstrate the structural barriers for closing $[-\frac{1}{2}, +1]$ at $h \ge 5$.

---

## 3. Independent Exact Verification (`notes/indep_check_check-3.py`) & `verify.py`

An independent exact-arithmetic script [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/notes/indep_check_check-3.py) was written purely from `mt11.tex` and `PROOF.md` (without reading `verify.py`, zero floats, max RSS `31,948,800` bytes ≈ `30.5 MB < 1 GB`):

- **Command:** `/usr/bin/time -l .venv/bin/python targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/notes/indep_check_check-3.py`
- **Result:** Exit code `0`, `ALL INDEPENDENT CHECKS PASS in 5.89s`:
  1. **Check 1 (Theorem 1):** Verified strict Vanderzwet half-pebblings for $d=2$ ($h=2..7$), $d=3$ ($h=2..5$), $d=4$ ($h=2..4$), and $d=5$ ($h=2..4$), reaching $b(\mathrm{root}) = 1$ with exact peak $\le \frac{d-1}{2}h + 1$.
  2. **Check 2 (Lemmas 3–5):** Verified interval-containment reachability and Klawe niceness Conditions 1–3 on $8$ `G'(Pi^h_d, c)` instances ($d \in \{2,3,4\}$), plus exact bitmask black-pebbling BFS on $8$ small `G'` instances and recursive upper-bound simulation on larger instances matching $c((d-1)(h-1)+1)$.
  3. **Check 3 (Lemma 6 & Compilation):** Exhaustively verified Schedule LR/RL legality and $\le \lfloor c/2 \rfloor$ overhead over all $2^{3c}$ triples for $c = 1..4$, and compiled Theorem 1 half-pebblings into persistent BW-pebblings of $G'(\Pi_h, c)$ for $h = 2..5, c \in \{2, 4\}$.
  4. **Check 4 (Theorem 3 BFS):** Verified exact $1/2$-discretized BFS achievability and lower bounds for $\Pi_2, \Pi_3, \Pi_4$ (sliding and non-sliding, `b(root)=1` and `p(root)=1`).
  5. **Check 5 (Propositions 1–2):** Verified explicit white-sliding strategies ($\Pi_3$ peak $2$, $\Pi_4$ peak $8/3$) and $G'(\Pi_2, c)$ no-white-sliding strategies ($c \in \{2,4,6,8,10\}$, visiting peak $\frac{3c}{2}+1$, persistent peak $\frac{3c}{2}+2$).

- **Author's `verify.py` run:** `.venv/bin/python targets/vanderzwet-1305.6376-fractional-pebbling-pyramid/verify.py` ran to completion with exit code `0` and printed `PASS` across Suites 1–5.

---

## 4. Handoff

- Passing directly to `@audit-1` (Gate 2 novelty already PASS in `notes/novelty-gate2-watch-1.md`).
