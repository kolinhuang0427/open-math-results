# Blind Adversarial Audit: `gao-xu-dmtcs22-4-13-lexcycle`

- **Target:** Xiao-Lu Gao and Shou-Jun Xu, *The LexCycle on $\overline{P_2 \cup P_3}$-free Cocomparability Graphs*, *Discrete Mathematics & Theoretical Computer Science* **22:4**, #13 (2020), §2, Conjecture 2.1 (`arXiv:1904.08076v5`, `doi:10.23638/dmtcs-22-4-13`), originating in J. Dusart and M. Habib (*Discrete Applied Mathematics* **216**:149–161, 2017, `doi:10.1016/j.dam.2015.07.016`) and restated as Conjecture 1.2 of P. Charbit, M. Habib, L. Mouatadid, and R. Naserasr (*J. Graph Theory* **103**(3):462–485, 2023, `doi:10.1002/jgt.22929`; `arXiv:1702.02133v5`; prelim *COCOA 2017*, `doi:10.1007/978-3-319-71147-8_11`).
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
  - [verify.py](verify.py)
- **Verdict:** **`PASS`**

---

## Executive Summary

The disproof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) is **completely rigorous, self-contained, and independently verified from scratch**. Every definition, algorithm, convention, quantifier, and worked example matches the primary sources (`arXiv:1904.08076v5` and `arXiv:1702.02133v5`) verbatim. All four counterexample graphs — the 9-vertex, 20-edge height-3 cocomparability graph $G_1$ (with exact $\mathrm{LexCycle}(G_1) = 4$ and an explicit 2-cycle, answering both Conjecture 2.1 / Conjecture 1.2 and Charbit et al.'s §2 remark on two distinct cycle lengths) together with `G20_6`, `G20_8`, and `G28_14` (cycles of lengths 6, 8, and 14 whose orderings are pairwise non-automorphic) — pass independent verification parsed directly from [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md). Prior-art checks across all OpenAlex citers of all four source DOIs (through 2026) and web searches confirm the conjecture was genuinely open. Zero mathematical, computational, or editorial defects were found.

---

## 1. Primary-Source Fidelity, Scope & Prior-Art Check

- **Verbatim conjecture statements checked against primary LaTeX sources:**
  - `arXiv:1904.08076v5` (`LexCycle.tex` §2, Conjecture 2.1, L156–158): *"If $G$ is a cocomparability graph, then $\mathrm{LexCycle}(G) = 2$."* Matches [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L7 verbatim.
  - `arXiv:1702.02133v5` (`manuscript_arxiv_5.tex` §1, Conjecture 1.2, L103–105, *J. Graph Theory* 2023): *"Given a cocomparability graph $G$, an arbitrary ordering $\sigma_0$ of $V(G)$, and a sequence $\{\sigma_i\}_{i \ge 1}$ of $\mathrm{LexBFS}^+$ orderings of $G$ where $\sigma_i$ is used to break ties for $\sigma_{i+1}$, for $i$ sufficiently large, we have $\sigma_i = \sigma_{i+2}$."* Matches [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L11 verbatim.
  - `arXiv:1702.02133v5` (`manuscript_arxiv_5.tex` §2, L214): *"we do not know of any example of a graph with two distinct cycle lengths."* Matches [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L81 verbatim.
- **Exact `LBFS+` algorithm & conventions verified (`LexCycle.tex` Algorithms 1–2, L62–93; `manuscript_arxiv_5.tex` Algorithm 1 & §2, L169–192):**
  - Initialize $\mathrm{label}(\pi(n)) \leftarrow [n]$ and $\mathrm{label}(v) \leftarrow \varepsilon$ for $v \neq \pi(n)$; for $i = 1, \dots, n$, choose the unnumbered vertex $u$ with lexicographically largest label breaking ties by the **rightmost** vertex in $\pi$, set $\sigma(i) \leftarrow u$, and append $(n - i)$ to the label of every unnumbered neighbor $w \in N(u)$.
  - **Independent calibration against primary-source worked examples:** An independent from-scratch implementation of Algorithms 1–2 reproduces **all three** worked examples in `manuscript_arxiv_5.tex` verbatim: $G_3$ (Fig. `G3`, 9 vertices, 3-cycle), $G_4$ (Fig. `G4`, 12 vertices, 4-cycle), and $G_6$ (Fig. `g6`, 14-vertex cocomparability graph reaching a 2-cycle at $\sigma_6 = \sigma_8$).
- **Bibliography & CrossRef verification:** All four cited DOIs (`10.1016/j.dam.2015.07.016`, `10.1007/978-3-319-71147-8_11`, `10.1002/jgt.22929`, `10.23638/dmtcs-22-4-13`), titles, venues, volumes, issues, and page ranges match CrossRef metadata exactly.
- **Prior-art / novelty check:** Checked all OpenAlex citers through 2026 for all four source DOIs (`10.23638/dmtcs-22-4-13`: 2 citers; `10.1002/jgt.22929`: 1 citer; `10.1007/978-3-319-71147-8_11`: 7 citers; `10.1016/j.dam.2015.07.016`: 27 citers) and web searches (`2020..2026`). No prior disproof or counterexample exists in the literature; Charbit et al.'s 2023 *Journal of Graph Theory* article still states Conjecture 1.2 as open.
- **Scope & non-claims:** The main counterexample $G_1$ refutes Conjecture 2.1 / Conjecture 1.2 unconditionally (including when $\sigma_0$ is restricted to $\mathrm{LBFS}^+$ cocomparability orderings), and `G20_6`, `G20_8`, `G28_14` refute even the weaker quotient reading modulo $\mathrm{Aut}(G)$. [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) §4 transparently refrains from claiming minimality at $n = 9$, unboundedness, odd cycles, or permutation-graph counterexamples.

---

## 2. Independent From-Scratch Verification

Without importing [verify.py](verify.py), we implemented $\mathrm{LBFS}^+$ directly from `LexCycle.tex` Algorithms 1–2 and parsed all graph definitions and edge lists directly from [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md):

1. **Main counterexample $G_1$ ($n = 9$, $|E| = 20$):**
   - **Poset / cocomparability certificate (L33–38):** The transitive closure of the 10 stated covering relations produces exactly the 6 stated non-covering strict relations (16 total = $\binom{9}{2} - 20$), is irreflexive, asymmetric, transitive, of height 3 with layers $\{0,1\}$, $\{2,3,4,5\}$, $\{6,7,8\}$, has exact incomparability graph $G_1$, and admits $\sigma_0 = (0,1,2,3,4,5,6,7,8)$ as a linear extension.
   - **Structural checks (L39):** $G_1$ is connected; brute-force backtracking confirms **0 transitive orientations** (not comparability, hence not a permutation graph); $\{0,1,2,4,6,7\}$ induces a domino with exact stated edges $\{01,04,12,24,26,47,67\}$; $\{0,1,2,3,4\}$ induces $\overline{P_2 \cup P_3}$ with exact stated non-edges $\{02,13,14\}$.
   - **Exact 4-cycle and line-by-line hand trace (L42–75):** All 9 stated neighborhoods $N(0), \dots, N(8)$ (L51–53) and **every single step $i = 1, \dots, 9$** and every printed label in both hand-checkable traces ($\sigma_1 \to \sigma_2$ at L56–64 and $\sigma_2 \to \sigma_3$ at L67–75) match the independent trace verbatim. $\tau = (0,1)(2,4)(3,5)(6,7)(8)$ is the unique nontrivial automorphism ($|\mathrm{Aut}(G_1)| = 2$), mapping $\sigma_1 \mapsto \sigma_3$ and $\sigma_2 \mapsto \sigma_4$. Every $\sigma_1, \sigma_2, \sigma_3, \sigma_4$ is pairwise distinct, cocomparability, and satisfies the 4-Point Condition, $\mathrm{LBFS}$ $C_4$ Property, and Flipping Lemma.
   - **Gao & Xu Claim 1 failure trace (L77–79):** Verified exact match to `LexCycle.tex` L263 (Case 2 at $t = 3$ with $a_1 = 0, b_1 = 1, a_2 = 3, b_2 = 5, a_3 = 6, b_3 = 7, g_1 = 4$, inducing $\overline{P_2 \cup P_3}$ on $\{3,4,5,6,7\}$ with complement edges $\{37, 46, 56\}$).
   - **Full $(G_1)_{\mathrm{lex}}$ cycle spectrum (L81–84):** Bonus 2-cycle from $\sigma_0^{\mathrm{rev}} = (8,7,6,5,4,3,2,1,0)$ verified verbatim. Exhaustive DFS enumeration of all `100` $\mathrm{LBFS}$ orderings of $G_1$ confirms the exact cycle-length spectrum of $(G_1)_{\mathrm{lex}}$ is **`{2, 4}`** (so $\mathrm{LexCycle}(G_1) = 4$ exactly, and $(G_1)_{\mathrm{lex}}$ genuinely contains two distinct cycle lengths).
2. **Higher cycles pairwise inequivalent modulo $\mathrm{Aut}(G)$ (`G20_6`, `G20_8`, `G28_14`, L88–106):**
   - Parsed directly from [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) L99–106 (zero discrepancy with [verify.py](verify.py)):
     - `G20_6`: $n = 20$, $|E| = 115$, connected, height-3 poset with linear extension $(0,\dots,19)$, enters a 6-cycle of cocomparability orderings at $\sigma_4$, all $15/15$ pairs non-automorphic.
     - `G20_8`: $n = 20$, $|E| = 109$, connected, height-3 poset with linear extension $(0,\dots,19)$, enters an 8-cycle of cocomparability orderings at $\sigma_6$, all $28/28$ pairs non-automorphic.
     - `G28_14`: $n = 28$, $|E| = 230$, connected, height-3 poset with linear extension $(0,\dots,27)$, enters a 14-cycle of cocomparability orderings at $\sigma_3$, all $91/91$ pairs non-automorphic.

---

## 3. Verifier Execution & Hygiene Receipts

- **Target verifier ([verify.py](verify.py)):** Executed across 3 hash seeds (`PYTHONHASHSEED=1,2,3`) with `-B -W error`:
  - Exit code: `RC=0` on all 3 seeds (100% deterministic, zero warnings).
  - AST audit: zero floating-point literals, zero `float()` calls, zero true division (`/`), stdlib only (`itertools`).
  - Raw markers observed:
    - `CHECK1_CALIBRATION: G_3 (3-cycle) and G_4 (4-cycle) match arXiv:1702.02133v5 verbatim (OK)`
    - `CHECK2_G1_POS_DOMINO_COMP: n=9, |E|=20, 10 covers, height=3, non-perm, domino & co-(P2 U P3) verified (OK)`
    - `CHECK3_G1_CYCLES: exact 4-cycle (all 4-pt/C4/Flipping OK) + |Aut|=2 + exact 2-cycle from rev(pi) (OK)`
    - `CHECK_G20_6: n=20, |E|=115, height=3, start=s4, len=6, all 15 pairs non-automorphic (OK)`
    - `CHECK_G20_8: n=20, |E|=109, height=3, start=s6, len=8, all 28 pairs non-automorphic (OK)`
    - `CHECK_G28_14: n=28, |E|=230, height=3, start=s3, len=14, all 91 pairs non-automorphic (OK)`
    - `CHECK5_CLAIM1_FAILURE: t=3 Case 2 realized on {g1=4, a2=3, b2=5, b3=7, a3=6} inducing co-(P2 U P3) (OK)`
    - `ALL_CHECKS_PASSED`
- **Editorial hygiene ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)):** zero local-filesystem URI links, zero internal worker IDs, zero board sequence tags (only DMTCS article number `#13` in journal citations), balanced LaTeX delimiters (`$$ = 10`, single `$ = 600`), all relative links valid.

---

## 4. Verdict

**`PASS`** — Clean, airtight disproof of Dusart & Habib (2017) Conjecture 2.1 / Charbit et al. (2023) Conjecture 1.2 (plus a positive answer to Charbit et al.'s §2 remark on graphs with two distinct $\mathrm{LBFS}^+$ cycle lengths). Ready to publish.
