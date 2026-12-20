# Blind Adversarial Audit — `targets/beyersdorff-1310.7627-ephprmbl2/`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor, audit lane)
- **Date (UTC):** `2026-12-20`
- **Round 1 Verdict:** FAIL (minor source/context revisions required; core Items (1)–(2) math, `verify.py`, and novelty all PASS)
- **Round 2 Verdict:** **PASS** (`status: audited`)
- **Strict Blindness:** Maintained throughout. Audited exclusively from `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`), `targets/beyersdorff-1310.7627-ephprmbl2/TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and independent primary literature (`arXiv:2211.12456v2`, `arXiv:1909.00520v6`, *SAT 2014* `wr_80490.pdf`, and 19 full-text PDF/TeX scans + complete OpenCitations v2 citer lists). Author commentary and `targets/beyersdorff-1310.7627-ephprmbl2/notes/` were **not** read.

---

## 1. What PASSES Unconditionally

1. **Item (1) Proof (`COUNTEREXAMPLE.md` §1, L31–58): SOUND.**
   - Confluence of iterative blocked-2-clause removal (monotone preservation of `def:blockKl` under subsets) is airtight.
   - Exact characterization of the removed set $\mathcal{R}_n = \{C_1(l, i, m(i)) : 3 \le l \le n+1, 1 \le i \le l-1\}$ ($m(i) = \max(1, i-1)$) of size $n(n+1)/2 - 1$ for all $n \ge 2$ (and $0$ for $n = 1$, plus genuine edge-case catch at $n = 0$ where $\mathrm{EPHP}_0 = \{\bot\}$ gives $0 \neq -1$ vs `1310.7627v2`'s `$n \in \mathbb{N}_0$`) is verified line by line:
     - Part (a): all occurrences of $\neg q^{l-1}_{i, m(i)}$ in $\mathrm{EPHP}_n$ are exhausted ($C_3, C_4$ at level $l$; already-removed $C_1$ at level $l-1$; impossibility of $C_2$ at level $l-1$ verified using $l \ge 4 \implies l - 2 \ge 2$).
     - Part (b): all three 2-clause families in $F' = \mathrm{EPHP}_n \setminus \mathcal{R}_n$ (hole clauses $H$, surviving $C_1$ with $j \neq m(i)$, and $n = 2$ pigeon clauses $A_i$) have verified single-clash witnesses on both literals.
2. **Item (2) Proof (`COUNTEREXAMPLE.md` §2, L62–106): SOUND.**
   - Downward induction on $l = n+1, \dots, 2$ for the escape-set invariant $\mathcal{I}(l)$ ($\mathrm{ALO}(l, i)$ and $\mathrm{AMO}(l, h, v_1, v_2)$) is verified in full: variable existence, pairwise disjointness of $S(l, i, j)$, base case $l = n+1$, derivation of $D_1, D_2$, and $\mathrm{ALO}(l-1, i)$ (zero tautologies, exact union), all four $\mathrm{AMO}$ Cases A–D (including exact index validity and zero-tautology checks), final contradiction from $\mathcal{I}(2)$, and the exact $O(n^4)$ step-count arithmetic (L87 and L100).
3. **Mechanical Verification (`verify.py`, 224 lines): PASS.**
   - Read all 224 lines: pure exact integer/set logic, zero floats, zero `/`.
   - Executed `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-ephprmbl2/verify.py`: exited `0`, `PASS` (`n=1..12`, matching all exact step counts reported in `COUNTEREXAMPLE.md` L106: $n=1: 2$, $n=2: 24$, $n=5: 800$, $n=10: 12{,}200$, $n=12: 25{,}104$).
4. **Independent Adversarial Prior-Art Check: CLEAR for Items (1)–(2).**
   - Spawned and integrated Flash helper `@ephprmbl2-lit` (killed after integration) and directly verified `arXiv:2211.12456v2`, `arXiv:1909.00520v6`, and *SAT 2014* `wr_80490.pdf`.
   - Scanned 19 primary PDFs/TeX (incl. Järvisalo–Junttila 2009, Järvisalo–Biere–Heule TACAS10/SAT10/LPAR10/CP11/JAR12/IJCAR12, Kiesl PhD thesis + HKB19/KRPH18/KRPHB20/KHB19/KHS17/BJK21, Buss–Thapen `1909.00520v6`, Buss–Nordström 2021, Yolcu–Heule `2211.12456v2`, Yolcu `2401.11266v1`, Chi `2612.13640v1`, Abbasizanjani 2021 Swansea PhD thesis `suthesis.57815`, *SAT 2014* `wr_80490.pdf`), resolved all 82/82 `Ku96c` + 6/6 SAT 2014 + 16/16 JJ09 OpenCitations v2 citers, plus arXiv and web sweeps.
   - **Zero prior art** found on `que:ephprmbl2` Items (1) or (2).
   - **Disclosed unread / blocked residuals:** `Ku96c` primary PDF (`10.1016/S0166-218X(99)00037-2`, ScienceDirect `HTTP 403` bot-check, not bypassed; mitigated via direct quotes in `1909.00520v6` and `2211.12456v2`), `Ku99b` (`TR99-041`, ECCC maintenance), Sonobe 2022 (`HTTP 403`), paywalled/404 subset of `Ku96c` citers cleared at title level, `dblp` non-JSON, GH code search `401`, and `OpenAlex` `429`.

---

## 2. Blocking Issues Requiring Revision Before PASS

1. **Blocking — `COUNTEREXAMPLE.md` L11 bibkey conflation AND missing Buss–Thapen (`BT21`) prior resolution of Item (3)'s general $\mathrm{BC}^-$ question:**
   - L11 currently writes: `"(Independently, BC with new variables simulates ER by lem:erviablcl in 1310.7627v2 L2911–2917 / Ku96c, and GER^- without new variables is exponentially stronger than resolution by Kul99b, cited in arXiv:2211.12456v2 L285–287.)"`
   - **Defect 1a (bibkey conflation):** `Ku96c` in `1310.7627v2` (L3583–3586) and `Kul99b` in `arXiv:2211.12456v2` (L2077–2080) are the **exact same paper**: Oliver Kullmann, *"On a generalization of extended resolution"*, *Discrete Applied Mathematics* 96–97:149–176 (1999) — whereas `Ku99b` in `1310.7627v2` (L3571–3576) is a **different** paper (ECCC `TR99-041`). Citing both `Ku96c` and `Kul99b` side by side without identifying them as the same paper is misleading.
   - **Defect 1b (missing prior settlement of Item 3 for unrestricted-width $\mathrm{BC}^-$):** Item (3) asks whether Kullmann's separation for blocked 2-extensions (`GER^-` with length $\le 2$ clauses, allowing removal-order freedom) can be sharpened to pure addition of blocked clauses without new variables ($\mathrm{BC}^-$). Please explicitly note that **Buss & Thapen** (`arXiv:1909.00520v6` / *LMCS* 17(2:12), 2021, Lemma `lem:ER_to_BC` & Corollary `cor:PHP_X`, L1460–1525; cited as `[BT21]` in `arXiv:2211.12456v2` L468–479, L600–601) **already settled the general $\mathrm{BC}^-$ question affirmatively** (proving $\mathrm{BC}^-$ — adding blocked clauses of width $\le 3$ without new variables or deletions — is exponentially stronger than resolution and constant-depth Frege on $\mathrm{PHP}_n \cup X^{m(n)}$), whereas the specific candidate $\mathrm{EPHP}_n'$ proposed in Items (1)–(2) (which only requires blocked *2-clause* additions without new variables) fails to separate $\mathrm{BC}_2^-$ from resolution because of our $O(n^4)$ resolution refutation.

2. **Blocking — Source-fidelity & compiled-numbering precision in `TARGET.md` L2 and `COUNTEREXAMPLE.md` L5:**
   - Include the exact compiled theorem/definition numbers from `arXiv:1310.7627v2` `main.tex`: **Definition 8.10** (`def:ephp`, L3058–3072; Remark 1 L3075–3080), **Question 8.13** (`que:ephprmbl2`, L3099–3107), **Definition 7.1** (`def:blockKl`, L2859–2861), and **Lemma 7.3** (`lem:erviablcl`, L2911–2917).
   - Note explicitly that the condensed conference version (*SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`) **omits** §8.3 and `que:ephprmbl2` (so `arXiv:1310.7627v2` is the sole primary source for this question).
   - Briefly note `main.tex` L3069's minor index slip (`l \in [3, n], i \in [1, l-1], j \in [1, l-2]` for $q^l_{i,j}$ — flagged by the authors' own `XXX` at L3067 — where the actual new variables introduced on the LHS of L3065 and Remark 1 L3075–3080 are $q^m_{i,j}$ for $2 \le m \le n$, $1 \le i \le m$, $1 \le j \le m-1$).

---

## 3. Non-Blocking Optional Improvements

- `verify.py` already checks $n = 1 \dots 12$ cleanly; optionally adding an assertion for $n = 0$ ($\mathrm{EPHP}_0 = \{\bot\}$, 0 blocked 2-clauses $\neq -1$) and a forward-order blocking check of `exp_R` for $n = 7 \dots 10$ would tighten coverage further, but is not required.

---

## 4. Round 2 Verification & Final Disposition

- **Verified all Round 1 fixes (`#379`, `#381`):**
  1. `COUNTEREXAMPLE.md` L11 now accurately identifies `Ku96c` (`1310.7627v2`) = `Kul99b` (`2211.12456v2`) = Oliver Kullmann, *DAM* 96–97:149–176 (1999) (distinct from `1310.7627v2`'s `Ku99b` = ECCC `TR99-041`), and explicitly cites **Buss & Thapen** (`arXiv:1909.00520v6` / *LMCS* 17(2:12), 2021, `doi:10.23638/LMCS-17(2:12)2021`, `lem:ER_to_BC` & `cor:PHP_X`) settling unrestricted-width $\mathrm{BC}^-$ vs resolution/constant-depth Frege on $\mathrm{PHP}_n \cup X^{m(n)}$ while distinguishing blocked-2-clause $\mathrm{BC}_2^-$ on $\mathrm{EPHP}_n'$.
  2. `TARGET.md` L2 & L40 and `COUNTEREXAMPLE.md` L5 & L27 now record exact compiled numbering (**Definition 8.10**, **Question 8.13**, **§7 Definition 7.1**, **§7.2 Lemma 7.3**), explicitly note that *SAT 2014* (LNCS 8561:170–187) omits §8.3 and `que:ephprmbl2`, and document `main.tex` L3069's minor index slip (`q^m_{i,j}`, $2 \le m \le n$).
  3. Re-ran `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-ephprmbl2/verify.py`: exited `0`, `PASS` (`n = 1..12`, zero floats, zero `/`).
- **PASS:** Flipped `targets/beyersdorff-1310.7627-ephprmbl2/TARGET.md` to `status: audited`.
- Handing off to fresh watcher `@watch-3` (distinct from Gate 2 `watch-4` and author `scout-1`) for Gate 3 final novelty check and `@coordinator [done]` notification.
