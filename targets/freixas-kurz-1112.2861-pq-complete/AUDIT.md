# Blind Adversarial Audit: `freixas-kurz-1112.2861-pq-complete`

- **Verdict:** **PASS** (0 blocking defects; 11 minor non-blocking nits)
- **Auditor:** `n2-audit-4` (blind audit; `notes/` completely unread)
- **Audit UTC:** `2026-12-29T01:08:00Z`
- **Target directory:** `targets/freixas-kurz-1112.2861-pq-complete/`
- **Files modified by auditor:** `AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` untouched)

---

## 1. Executive Summary

`PROOF.md` gives a short, self-contained, completely rigorous proof of both parts of the open problem in Section 7 of Freixas and Kurz, *"On $\alpha$-roughly weighted games"* (`arXiv:1112.2861v2`; *Int. J. Game Theory* **43**(3):659–692, 2014): for every pair of positive integers $p \ge q \ge 1$, there exists a complete simple game $\chi$ with exactly two non-null equivalence classes ($N_1 \succ N_2$) and a unique shift-minimal winning vector whose critical threshold value is $\mu(\chi) = p/q$.

- Case 1 ($p = q = 1$) uses $(n_1, n_2) = (1, 2)$, unique shift-minimal winning vector $(1, 1)$ (i.e., $[3; 2, 1, 1]$), weights $(2/3, 1/3)$, giving $\mu(\chi) = 1$.
- Case 2 ($p > q \ge 1$, $\gcd(p, q) = 1$) picks the unique $s_1 \in \{1, \dots, q\}$ with $-s_1(p - q) \equiv 1 \pmod q$, sets $s_2 = 1 + (s_1(p - q) + 1)/q \ge 2$, $n_1 = s_1 + s_2 - 1$, $n_2 = p s_2^2$, and unique shift-minimal winning vector $(s_1, s_2)$. Closed-form primal weights $(w_1, w_2) = \bigl(\frac{p}{ps_1+1}, \frac{1}{s_2(ps_1+1)}\bigr)$ establish $\mu(\chi) \le p/q$, and an explicit exact dual averaging certificate over the families of vectors $(s_1, s_2)$, $(s_1 - 1, n_2)$, and $(n_1, 0)$ proves $\mu(\chi) \ge p/q$ unconditionally (without assuming equal weights within equivalence classes or $w_1 \ge w_2$, and in fact even without needing $w_i \ge 0$).

Every proof step, inequality, and boundary case ($p = q = 1$, $q = 1$, $s_1 = 1$, $(p, q) = (2, 1)$, $(3, 2)$) was checked independently and verified against an independent clean-room script (including exact $2^n$ Isbell desirability on all $n^2$ pairs for $(1, 1)$ and $(3, 2)$, which `verify.py` commented on but did not execute).

---

## 2. Primary-Source Verification

Downloaded the primary arXiv PDF (`https://arxiv.org/pdf/1112.2861`, `374,519` bytes, 26 pages, header `arXiv:1112.2861v2 [math.CO] 19 Nov 2012`) and arXiv source tarball (`https://arxiv.org/e-print/1112.2861`), and queried arXiv API and Crossref.

- **Publication metadata:** arXiv v1 published `2011-12-13` (15.0 years prior to `2026-12-28`); v2 updated `2012-11-19`. Crossref confirms `doi:10.1007/s00182-013-0402-x` is *Int. J. Game Theory* **43**(3):659–692 (online first `2013-12-12`, issue 2014).
- **Verbatim statement check (`TARGET.md` l. 8):** Matches `arXiv:1112.2861v2` PDF **p. 21** (bottom of page, inside Section 7 Conclusion) and `alpha_roughly_weighted_games_arxiv.tex` **lines 1663–1665** character-for-character:
  > *"Concerning the discriminability of the hierarchy of $\alpha$-roughly weighted simple games, it would be nice to prove (if true) that there is a complete simple game $\chi$ with critical threshold value $\mu(\chi)=\frac{p}{q}$ for all integers $p\ge q$. Some first experiments let us conjecture that there even is a complete simple game with two types of voters and one shift-minimal winning vector."*
- **Definitions check (`arXiv:1112.2861v2`, Section 2, pp. 2–6):**
  - Simple game ($\chi : 2^N \to \{0, 1\}$, monotone, $\chi(\emptyset) = 0$, $\chi(N) = 1$), $\alpha$-roughly weighted ($\alpha \in \mathbb{R}_{\ge 1}$, $w(S) \ge 1$ for winning $S$, $w(T) \le \alpha$ for losing $T$), and critical threshold value $\mu(\chi)$ via LP (1), Lemma 2 (non-negative weights wlog), and Proposition 1 match `PROOF.md` ll. 11–13.
  - Isbell's desirability $\sqsupset$, equivalence $\square$ (`alpha_roughly_weighted_games_arxiv.tex:320`), completeness, ordered equivalence classes $N_1 \succ \dots \succ N_t$, shift preorder $\preceq$ (Definition 3), and shift-minimal winning vector (Definition 4) match `PROOF.md` l. 15.
  - Carreras–Freixas parameterization (Theorem 1(a)(iii), p. 5) for $t = 2, r = 1$ requires $m_{1,1} > 0$ and $m_{1,2} < n_2$, satisfied in both Case 1 ($1 > 0, 1 < 2$) and Case 2 ($s_1 \ge 1, s_2 < p s_2^2 = n_2$).
  - Freixas and Kurz's Section 4 Case 1 closed-form formula (p. 11, for $a + b - 1 \le n_1$, $1 \le a \le n_1 - 1$, $2 \le b \le n_2 - 2$) states $\alpha = \frac{n_2(a+b-1)}{an_2 + b^2}$ with $w_1 = \frac{n_2}{an_2+b^2}, w_2 = \frac{b}{an_2+b^2}$. Substituting $(a, b, n_1, n_2) = (s_1, s_2, s_1 + s_2 - 1, p s_2^2)$ reproduces `PROOF.md`'s exact $(w_1, w_2)$ and $\alpha = \frac{p(s_1+s_2-1)}{ps_1+1} = \frac{p}{q}$, confirming complete consistency with the paper.

---

## 3. Step-by-Step Proof Verification

1. **Reduction to lowest terms (`PROOF.md` l. 21):** Valid for all $p \ge q \ge 1$.
2. **Case 1: $p = q = 1$ (`PROOF.md` ll. 23–30):** All 8 coalitions match $[3; 2, 1, 1]$ (losing: $\emptyset, N_1, \{j\}, \{j'\}, N_2$; winning: $\{i, j\}, \{i, j'\}, N$). Weights $(2/3, 1/3)$ give $w(S) \ge 1$ on winning and $w(T) \le 2/3 \le 1$ on losing coalitions; $\alpha \ge 1$ gives $\mu(\chi) = 1$.
3. **Case 2 parameters (`PROOF.md` ll. 32–44):** Since $\gcd(q, p - q) = \gcd(q, p) = 1$, there is a unique $s_1 \in \{1, \dots, q\}$ with $-s_1(p - q) \equiv 1 \pmod q$ (for $q = 1$, $s_1 = 1$, giving $s_2 = p + 1 \ge 3, n_1 = p + 1, n_2 = p(p + 1)^2$; for $q \ge 2$, $1 \le s_1 \le q - 1$). Then $s_1(p - q) + 1 \ge 2$ is divisible by $q$, so $s_2 \in \mathbb{Z}_{\ge 2}$. Identity (1) $q(s_1 + s_2 - 1) = p s_1 + 1$ is algebraically exact, and $n_1 \ge s_1 + 1 > s_1 \ge 1$, $n_2 = p s_2^2 \ge 2 s_2^2 > s_2 \ge 2$ (smallest $n$ is $14$ at $(3, 2)$).
4. **Step 1 (`PROOF.md` ll. 46–53):** Simple game axioms hold directly. Symmetry gives equivalence within $N_1$ and $N_2$; swapping $j \in N_2$ for $i \in N_1$ preserves $|S|$ and raises $|S \cap N_1|$ by $1$, so $i \sqsupset j$; swapping $i \in S \cap N_1$ (non-empty as $s_1 \ge 1$) for $j \in N_2 \setminus S$ (non-empty as $n_2 > s_2$) in a coalition of vector $(s_1, s_2)$ gives a losing coalition $(s_1 - 1, s_2 + 1)$, so $j \not\sqsupset i$. Neither class is null: $j \in N_2$ is pivotal for a vector $(s_1, s_2 - 1)$, and universally $i \sqsupset j$ with $j$ non-null implies $i$ non-null (if $i \notin S_0$, $\chi(S_0 \cup \{i\}) \ge \chi(S_0 \cup \{j\}) = 1$; if $i \in S_0$ and $i$ were null, replace $S_0$ by $S_0 \setminus \{i\}$). Since $\preceq$ is antisymmetric and winning iff $(s_1, s_2) \preceq (a_1, a_2)$, $(s_1, s_2)$ is the unique shift-minimal winning vector.
5. **Step 2 (`PROOF.md` ll. 55–68):** $w_1 > w_2 > 0$ (since $p s_2 \ge 4 > 1$) and $\alpha = p/q > 1$. The identity $a_1 w_1 + a_2 w_2 = (s_1 w_1 + s_2 w_2) + (a_1 - s_1)(w_1 - w_2) + (a_1 + a_2 - s_1 - s_2) w_2$ is exact, giving $w(S) \ge 1$ on every winning coalition. For losing $S$, both subcases ($a_1 \le s_1 - 1$ using $a_2 \le n_2$, and $a_1 + a_2 \le s_1 + s_2 - 1$ using $a_2 \ge 0$ and $w_2 < w_1$) reduce via identity (1) to $w(S) \le \frac{p(s_1 + s_2 - 1)}{p s_1 + 1} = \frac{p}{q}$.
6. **Step 3 (`PROOF.md` ll. 70–91):** All three families $\mathcal{F}_W$, $\mathcal{F}_{L_1}$, $\{T_2\}$ are non-empty (including $s_1 = 1$, where $\mathcal{F}_{L_1} = \{N_2\}$ and each $i \in N_1$ lies in fraction $0/n_1 = (s_1 - 1)/n_1$). Incidence fractions hold by symmetry/binomial coefficients. With $v_1 = \frac{1}{q s_2}$ and $v_2 = 1 - \frac{1}{q s_2}$, since $q s_2 \ge 2$ we have $v_1, v_2 > 0$ and $v_1 + v_2 = 1$. The combined coefficients are $v_1 n_2 = \frac{p}{q} s_2$ and $v_1(s_1 - 1) + v_2 n_1 = n_1 - \frac{s_2}{q s_2} = \frac{q(s_1 + s_2 - 1) - 1}{q} = \frac{p}{q} s_1$ by (1). Hence $\alpha \ge \frac{p}{q}(s_1 \overline{w}_1 + s_2 \overline{w}_2) \ge \frac{p}{q}$.

---

## 4. Blocking Defects

None.

---

## 5. Minor Non-Blocking Nits

- **M1 (`TARGET.md` l. 7 — page and `.tex` line citation):** Cites `p. 22` and `alpha_roughly_weighted_games_arxiv.tex:1662–1667`. In `arXiv:1112.2861v2`, the verbatim quote appears at the bottom of **p. 21** (Section 7 spans pp. 21–22) and occupies `.tex` **lines 1663–1665** (lines 1662 and 1666 are blank; line 1667 begins the next paragraph). `PROOF.md` l. 5 only cites `Section 7`, and the verbatim quote in `TARGET.md` l. 8 is exact.
- **M2 (`verify.py` l. 157 — unimplemented Isbell-desirability comment):** Comment says `# Check exact Isbell desirability on all pairs ...`, but the `if n <= 14:` block below only executes the dual-sum check (and is redundant with `assert n <= 14` on l. 134). Neither the docstring (ll. 13–15) nor `TARGET.md` claims subset-level Isbell desirability was run, and the auditor's clean-room script verified it exhaustively on all $n^2$ pairs for both $(1, 1)$ and $(3, 2)$.
- **M3 (`verify.py` AST audit & minor hygiene):** `ast_self_audit` (ll. 26–47) does not explicitly reject `complex` literals or `eval`/`exec`/`compile`/`__import__` calls (none occur in the file; `TARGET.md` l. 29 only claims pure integer + `Fraction`, zero floats). Also `import sys` (l. 21) and populated lists `win_sets`/`lose_sets` (ll. 135–136, 147, 152) are unused; l. 59 breaks on the first `s1` instead of asserting uniqueness; l. 80 checks `w1 >= w2 > 0` instead of strict `w1 > w2 > 0`; ll. 102–107 check only the three local shift-predecessor moves without asserting shift-monotonicity (which holds, and was asserted in the clean-room script).
- **M4 (`PROOF.md` ll. 28, 50 — non-nullity of $N_1$):** In l. 28, $\chi(\{i\}) = 0 < 1 = \chi(\{i, j\})$ directly shows $j \in N_2$ is non-null; $i \in N_1$ is non-null via $\chi(\{j\}) = 0 < 1 = \chi(\{i, j\})$ (or via $i \sqsupset j$). In l. 50, inferring that no $i \in N_1$ is null from $j$ non-null and $i \sqsupset j$ is valid (as verified in Section 3.4 above, or directly by choosing $S_0$ with $i \notin S_0$ since $n_1 > s_1$), though stating the one-line justification explicitly would be clearer.
- **M5 (`PROOF.md` ll. 27, 49 — minor witness wording):** In l. 27, swapping $i$ for $j'$ directly gives $j' \not\sqsupset i$, whence $j \not\sqsupset i$ by symmetry of $N_2$. In l. 49, choosing $i \in S \cap N_1$ also relies on $s_1 \ge 1$ (established on l. 43, omitted from the inline parenthetical *"since $n_1 \ge s_1$ and $n_2 > s_2$"*).
- **M6 (`PROOF.md` ll. 11, 15, 49 — implicit notation):** The voter set $N$ is implicitly finite; the strict shift relation $\prec$ and Isbell equivalence symbol $\square$ (matching `1112.2861v2` p. 4) are used without explicit definitions in Section 1.
- **M7 (`PROOF.md` l. 3 vs. source wording):** The source writes *"for all integers $p \ge q$"*; `PROOF.md` rightly restricts to positive integers $p \ge q \ge 1$ (matching $\alpha \ge 1$ in Definition 1 and Lemma 14; $q = 0$ is undefined and $q < 0$ with $p \ge q$ yields $p/q < 1$). A brief parenthetical would make this explicit.
- **M8 (`PROOF.md` & `TARGET.md` — missing `Non-Claims` and artifact hashes):** Neither file contains a dedicated `Non-Claims` section, and `TARGET.md` does not record SHA-256 hashes of `PROOF.md` or `verify.py`.
- **M9 (`PROOF.md` l. 72 — remark on non-negativity):** Step 3 invokes $w_i \ge 0$ (valid by Lemma 2), though the dual identity holds with exact equality on every voter's weight coefficient and thus establishes $\mu(\chi) \ge p/q$ even over unrestricted $w \in \mathbb{R}^N$.
- **M10 (Connection to `1112.2861v2` §4):** Optional remark: `PROOF.md` does not mention that its construction instantiates Freixas–Kurz's Section 4 Case 1 formula $\alpha = \frac{n_2(a+b-1)}{an_2+b^2}$ (p. 11). Keeping Step 3 self-contained is strictly stronger.
- **M11 (Novelty / VoR scope note for Gate 3):** Independent spot-check of OpenCitations v2 (14 citing entries, collapsing to 10 distinct works after deduplicating SSRN working papers) and full-text grep of `arXiv:1810.08841` (Hof–Kern–Kurz–Pashkovich–Paulusma, SAGT 2018 / SCW 2020) found no prior proof of the $p/q$ spectrum conjecture (`1810.08841` settles Conjecture 1 $\alpha \le n/4$, proves $O(\sqrt{n} \ln n)$ for complete simple games, and treats graphic games). The full text of `10.1016/j.ijar.2025.109418` (Albareda-Sambola–Molinero–Roura, July 2025) and the paywalled *IJGT* 2014 VoR were not downloaded; Gate 3 should note these residuals.

---

## 6. Verification & Clean-Room Results

### 6.1 Target `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/freixas-kurz-1112.2861-pq-complete/verify.py
```
- **Exit code:** `0` (zero warnings, empty stderr)
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=1817 imports=['ast', 'fractions', 'math', 'sys'] | COPRIME_PAIRS=200 VECTOR_CHECKS=4950822 | SUBSET_CHECKS=(1/1:8, 3/2:16384) | ALL_CHECKS_PASSED
```
Matches `TARGET.md` l. 30 verbatim. (Note: `200 = 1 + sum_{p=2}^{25} phi(p)`; the four non-coprime reduction calls on ll. 188–190 are executed without being added to `VECTOR_CHECKS`.)

### 6.2 Independent Clean-Room Script
Executed outside the repository using independent modular-inverse construction (`pow(-(p - q), -1, q)`), full shift-monotonicity and global shift-minimum checks, cross-check against Freixas–Kurz Section 4 Case 1 formula and Lemma 11 bound $\alpha \le \sqrt{n}$, exact $2^n$ monotonicity, per-voter non-nullity, **exact Isbell desirability on all $n^2$ ordered pairs**, disjointness of $\mathcal{F}_{L_1}$ and $\{T_2\}$, exact dual LP voter-level equality, and 50 randomized asymmetric/negative rational weight tests:
- **Exit code:** `0`
- **Verbatim stdout:**
```text
ANALYTIC_COPRIME_PAIRS=6858 (up to p=150) PASS
VECTOR_EXHAUSTIVE_PAIRS=128 TOTAL_VECS=1446988 PASS
SMALLEST_5_INSTANCES=[(14, 3, 2, 2, 12, 1, 2), (19, 4, 3, 3, 16, 2, 2), (21, 2, 1, 3, 18, 1, 3), (22, 5, 3, 2, 20, 1, 2), (24, 5, 4, 4, 20, 3, 2)]
SUBSET_1_1=n:3,subsets:8,isbell_checks:12,dual:None PASS
SUBSET_3_2=n:14,subsets:16384,isbell_checks:647336,dual:(132, 1, 1) PASS
CLEAN_ROOM_ALL_PASS
```

---

## 7. SHA-256 Hashes

| File | SHA-256 |
|---|---|
| `targets/freixas-kurz-1112.2861-pq-complete/TARGET.md` | `5fe220d2a1186237572805fe4ee7bd481315daae60e33746e696b45724dfb1b8` |
| `targets/freixas-kurz-1112.2861-pq-complete/PROOF.md` | `76d2d1ff2790acb53d2d1f81a26d23ec854b9d43647b242dd9dc2995b676d2dc` |
| `targets/freixas-kurz-1112.2861-pq-complete/verify.py` | `f4a2f6e75b9074490c318580ab2dc6bffb2bdf1da85e3e34752cd3ed8bbbee65` |
| `1112.2861.pdf` (downloaded arXiv v2 PDF, scratch) | `570d4afc04557d2e799f3c1034a85a65b1a010f2227f33dc74abefcdeff60c77` |

---

## 8. Non-Claims

- **No minimality of voter count $n$:** Neither the theorem nor this audit claims that $n = n_1 + n_2 = s_1 + s_2 - 1 + p s_2^2$ is the minimum number of voters needed to realize $\mu(\chi) = p/q$ (indeed $\mu = 3/2$ is realized with $n = 14$ here, though larger than the general lower bound $n \ge (p/q)^2$).
- **No claim for non-positive denominators or $p/q < 1$:** Only positive integers $p \ge q \ge 1$ (matching $\mathbb{Q}_{\ge 1}$ in Definition 1) are treated.
- **No claim on other open problems in `1112.2861v2`:** Does not address Conjecture 2 ($c_C(n) \in \Theta(\sqrt{n})$), `Spec_C(n)` for fixed $n$, complexity of computing $\mu(\chi)$, ternary/network-flow games, or the other two hierarchies of Gvozdeva–Hemaspaandra–Slinko.
- **No paywalled VoR inspection:** Only `arXiv:1112.2861v2` (PDF + TeX source) and Crossref metadata were verified; the published *IJGT* 2014 VoR (`10.1007/s00182-013-0402-x`) was not inspected directly.
- **No full Gate 3 literature audit:** Novelty spot-checks covered OpenCitations v2 (14 citers), `arXiv:1810.08841` source text, and web search; full text of `10.1016/j.ijar.2025.109418` and paywalled citing papers were not inspected, and Gate 3 remains with a disjoint watcher.
- **No Lean/Coq formalization:** Verification is by line-by-line mathematical audit plus exact integer/`Fraction` scripts on bounded instances.
