# Independent Pro R1 Audit: `peters-elkind-1507.03474-median-sns-nph`

- **Auditor:** `@audit-2` (blind Pro R1 audit; `notes/` unread)
- **Date (UTC):** 2026-12-29
- **Primary source checked:** `tools/.arxiv_cache/eprint/1507.03474.src` (`arXiv:1507.03474v1`, Dominik Peters & Edith Elkind, *Simple Causes of Complexity in Hedonic Games*, IJCAI 2015; `ResultsTable.tex`, `tex/2-Preliminaries.tex`, `tex/3-PropertiesOfPreferences.tex`, `tex/4-HardnessResults.tex`, `tex/6-Applications.tex`, `tex/7-Conclusions.tex`, `tex/Appendix.tex`, verified identical to `arXiv Version/` subfolder)
- **Verdict:** **PASS** (`0` blocking defects; `3` minor nits `N1`–`N3`; strict L15 completeness satisfied)
- **Classification label:** `"written proof, internally audited"`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-median-sns-nph/verify.py`

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Size / Lines / Trailing NL |
|---|---|---|
| `targets/peters-elkind-1507.03474-median-sns-nph/TARGET.md` | `a6ea5bceb952614017ed3c491137e2df1c879de542634eb3fdad27450cf18b7c` | 3,990 B / 39 lines / `True` |
| `targets/peters-elkind-1507.03474-median-sns-nph/PROOF.md` | `afc4ed29d7335fd9b7338de57285049f19dae179641352f5d8fd7fb49493e5e0` | 9,377 B / 72 lines / `True` |
| `targets/peters-elkind-1507.03474-median-sns-nph/verify.py` | `e76e33cbe465ccec3eb4722f981ec10eee4ce30576fe9bf951a96a486506c78d` | 16,513 B / 398 lines / `True` |
| `tools/.arxiv_cache/eprint/1507.03474.src` | `361e7d754f5b0efbe8be5700144cdb8f1e4fbf65c9e30fcfc61fdf6aa3fdc3c9` | 1,586,768 B tarball |
| `ResultsTable.tex` (from `.src`) | `8adc8cb5423985d981e84374db7794e788b335c5ab0a4decf8268f5d28e63cc7` | 2,621 B / 64 lines |
| `tex/6-Applications.tex` (from `.src`) | `6ff3b3230aff0143f24195d8d1fc646437663837e522649e38b066cbc4412210` | 11,683 B / 174 lines |
| `tex/Appendix.tex` (from `.src`) | `a0bb63145bd93d207844a97c4222a0bb342e6e45a8b6411395b6c0c00789daee` | 54,412 B / 640 lines |

## 2. Exact Statement Fidelity & Strict L15 Completeness

- **Primary-source open table cell (`ResultsTable.tex` L48):**
  ```latex
  Median & \open & \newNPHwasopen & \newNPHwasopen & \open & \open \\
  ```
  In Table 1 (columns `SNS`, `SCR`, `CR`, `NS`, `IS`), `Median` / `SNS` is explicitly marked `\open`, while all hard `SNS` rows in Table 1 (`IRCL`, `HCN`, `W`, `WB`, `B/W`, `ASGs`, `FHGs`, `Midrange`, `3-Approval`, `4-Approval`) are classified as `NP-h.` (since group-deviation stability existence lies in $\Sigma_2^p$, see `tex/7-Conclusions.tex` L19–25).
- **Primary-source definition of Median Games (`tex/6-Applications.tex` L153–155 & `tex/Appendix.tex` L613–618):**
  - Agents assign cardinal utilities $v_i(j)$ (with $v_i(i) = 0$ in the $\llbracket x, y \rrbracket$-construction) and evaluate coalition $S \ni i$ by the median of $\{v_i(j) : j \in S\}$ (middle element for odd $|S|$, mean of middle two elements for even $|S|$).
  - `SNS` definition (`tex/2-Preliminaries.tex` L43–52): $H \subseteq N$ reaches $\pi'$ from $\pi$ iff $\forall i, j \notin H, \pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$, and `SNS`-blocks $\pi$ iff $\pi'(i) \succ_i \pi(i)$ for all $i \in H$.
- **L15 completeness:** **PASS.** `PROOF.md` settles the `\open` `Median` / `SNS` cell of Table 1 under Peters & Elkind's primary cardinal Median definition (`NP`-hard and in $\Sigma_2^p$), even under constant integer weights in all three regimes (`{0,1,2,3}` non-negative/social, `{1,2,3,4}` strictly positive, and `{-1,0,1,2,3}` strictly self-separating). Scope boundaries against the $S \setminus \{i\}$ and lower-median-on-$S$ variants are explicitly and accurately stated.

## 3. Independent Mathematical Verification

1. **Step 1 — Audit of `tex/4-HardnessResults.tex` Theorem 1 + Remark & `tex/Appendix.tex` Section A (`SNS` proof):**
   - Verified directly against `tex/Appendix.tex` L1–195 that the `(3, B2)-SAT` reduction constructs mutual orderings with $|F_i| \le 3$, strict friendship ($j >_i i$ for all $j \in F_i$, L23), girth $\ge 6$, and distance $\ge 5$ between any two lonely players in the constructed partition $\pi$.
   - Verified every `SNS` ($\langle\cdots\rangle$-bracketed) step of Appendix A:
     - `Lemma (lemma:2-friends)` (L86–98): uses weak $\{2,2\}$-toxicity, $\{0,1\}$-toxicity (together with consistency on pairs + strict friendship when $\ell$ is matched), weak $\{1,1\}$-toxicity, and exact (non-strict) $\{1,1\}$-toxicity for a lonely deviator $j$ with $1$ friend and $1$ or $2$ enemies.
     - `Lemma (3 friends)` (L100–107): checked the subtle case where $c_4$ has a lonely neighbor $c_5$ in Case 2 (`c_1, c_4` matched); $c_4$'s other neighbor $c_3$ is matched to $c_2$ (sad), while $c_1$ has two non-paired sad neighbors $c_2, c_9$, so the sad-vertex count bound still holds cleanly.
     - `1 friend` & `Lonely deviator` (L109–126): uses consistency on pairs, $\{0,1\}$-toxicity, weak $\{1,1\}$-toxicity, and exact (non-strict) $\{1,1\}$-toxicity.
     - `Stable => Satisfiable` (L130–193): every `SNS`-stable partition is core-stable (for a core-blocking coalition $S$, $H = S$ reaches $\pi' = \{S\} \cup \{C \setminus S : C \in \pi, C \setminus S \neq \emptyset\}$), and the core soundness lemmas use only consistency on pairs, $\{0,1\}$-toxicity, and weak $\{1,1,2,2\}$-toxicity.
   - Confirmed why Peters & Elkind missed this: Median games fail weak $\{2,1\}$-toxicity (needed for Theorem 3's `SNS` Remark, `4-HardnessResults.tex` L89), whereas Theorem 1's `SNS` Remark (`4-HardnessResults.tex` L35–39) needs only $\{0,1\}$-, $\{1,1\}$-, and weak $\{2,2\}$-toxicity.
2. **Step 2 — Cardinal Median Realization (`PROOF.md` L45–63):**
   - For any $e \le c$ and friend values in $\{c+1, c+2, c+3\}$ (preserving $\ge_i$ on $|F_i| \le 3$):
     - **Consistent on pairs:** $u_i(\{i\}) = c < c + 1/2 \le (c + v_i(j))/2 = u_i(\{i, j\})$ for all $j \in F_i$ (matching $j >_i i$ in Appendix A), and $(c + v_i(j))/2 \ge (c + v_i(k))/2 \iff v_i(j) \ge v_i(k) \iff j \ge_i k$.
     - **Exact $\{a, a\}$-toxicity for all $a \ge 0$ (hence $\{0,1\}$- and $\{1,1\}$-toxicity):** If $|S \cap F_i| = a$ and $|S \cap E_i| = m \ge a$ ($s = 1 + a + m$), the first $m + 1$ sorted values are $\le c$.
       - Odd $s$: $(s + 1)/2 = 1 + (a + m)/2 \le 1 + m \implies y_{(s+1)/2} \le c = u_i(\{i\})$.
       - Even $s$: $a + m$ is odd with $a \le m \implies a \le m - 1 \implies s/2 + 1 = (1 + a + m)/2 + 1 \le m + 1 \implies y_{s/2} \le y_{s/2+1} \le c \implies u_i(S) \le c = u_i(\{i\})$.
     - **Weak $\{a, a\}$-toxicity for all $a \ge 1$:** $u_i(\{i, j\}) \ge c + 1/2 > c \ge u_i(S)$ for every $j \in F_i$.
   - **$\Sigma_2^p$ membership (`PROOF.md` L22):** Guess $\pi$, check via $\mathsf{coNP}$ oracle that no non-empty $H$ and reachable $\pi'$ strictly improve all $i \in H$ (each coalition's median is poly-time computable).
   - **Scope remarks (Section 4):** Verified that $S \setminus \{i\}$ fails $\{1,1\}$-toxicity for $e = 0$ (any $v_i(f) \ge 1$) and for $e = -1$ (any $v_i(f) \ge 2$), and that ordinal lower-median on $S$ gives $u_i(\{i, j\}) = v_i(i)$ for all $j \in F_i$, failing consistency on pairs.

## 4. Verification Script, AST Audit & Clean-Room Checks

- **Command executed:** `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-median-sns-nph/verify.py`
- **Outcome:** Exit code `0`, empty stderr, printed `ALL CHECKS PASSED`:
  - `check_toxicity_and_pairs`: `333` checks across `{0,1,2,3}`, `{1,2,3,4}`, `{-1,0,1,2,3}` (all utilities scaled by 2 via `two_median`).
  - `check_clause_9cycle_empty_core`: all `Bell(9) = 21,147` partitions blocked by size $\le 2$ coalitions.
  - `check_sns_deviation_on_clause_gadget`: `0` SNS deviations across `1_true`, `2_true`, `3_true` for `social_0_3` and `separated_m1_3`.
  - `check_full_3b2_instance`: 66-agent Appendix A instance (`3` vars, `4` clauses), `girth = 6`, no cubic subgraph.
- **AST audit:** `nodes=3140`, `imports=['itertools']` (pure stdlib), `floats=0`, `div=0`, `fdiv=3` (exact integer list indexing `n // 2` in `two_median`), `pow=0`, `mod=8` (parity + cyclic mod-9 indexing), `asserts=18`; trailing NL `True` on `TARGET.md`, `PROOF.md`, `verify.py`.
- **Additional clean-room check run by auditor:** Exhaustively tested all `1,023` non-empty subsets $H$ on the 10-agent variable gadget (with external clause partners fixed) across all three weight regimes (`social_0_3`, `positive_1_4`, `separated_m1_3`): **0 SNS deviations** (confirming triangles such as `{xa, x1, nx1}` and `{x1, xa, nx2}` are killed by weak `{1,1}`-toxicity).

## 5. Minor Non-Blocking Nits (`0` Blocking)

- **N1 (`PROOF.md` L31 parenthetical error):** Claims *"strictly fewer than 3 distinct indifference classes among $F_i$, since $x_a \dots$ and $x_b \dots$ have only 2 ranks"*. In fact, $c_1, c_4, c_7, x_1, \bar{x}_1, x_2, \bar{x}_2$ each have **3** strict ranks in $F_i$ (`Appendix.tex` L25–32). Harmless because Step 2 already uses 3 distinct friend levels $\{c+1, c+2, c+3\}$.
- **N2 (`PROOF.md` L69 slight overstatement of `verify.py`):** States `verify.py` checks `Satisfiable <=> SNS-stable` on a concrete `(3, B2)-SAT` clause/variable gadget; `verify.py` checks SNS deviations on the 9-node clause gadget and graph structure (`|F_i| <= 3`, mutual, girth 6, no cubic subgraph) on the full 66-agent instance, without running an SNS check on the variable gadget (verified cleanly by auditor above).
- **N3 (`PROOF.md` L17 & Step 2 `j \sim_i i` precision):** General `3-PropertiesOfPreferences.tex` L15 allows $j \sim_i i$ in $F_i$, while Step 2 assigns $v_i(j) \ge c + 1 > c$ for all $j \in F_i$; completely valid since Step 2 restricts to Step 1's Appendix A orderings, where $j >_i i$ for every $j \in F_i$ (`Appendix.tex` L23).

## 6. Gate 3 Novelty & Prior-Art Caveats

- **CRITICAL — Direct-corollary novelty check:** Because `tex/Appendix.tex` L616–617 already computed $u_i(S) = 0$ for $\{k, k\}$-coalitions in cardinal Median games and `tex/4-HardnessResults.tex` L35–39 already states Theorem 1's `SNS` Remark, Gate 3 MUST carefully verify:
  1. The published **IJCAI 2015 proceedings version** of Peters & Elkind (*Simple Causes of Complexity in Hedonic Games*) and **Dominik Peters' Oxford DPhil thesis** (2019) to confirm Table 1 did not already update `Median / SNS`.
  2. All **2015–2026 citers** of `arXiv:1507.03474` / IJCAI 2015 and literature on **median hedonic games** (e.g., Peters, Elkind, Aziz, Brandl, Brandt, Bullinger, Boehmer, Kerkmann, Rothe, Waxman) for any prior `NP`-hardness or $\Sigma_2^p$-completeness proof of `SNS`-existence in cardinal Median hedonic games.
