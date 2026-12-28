# Blind Pro Audit Report: `chen-jair5515-2veto-comb-dcac`

- **Auditor:** `@audit-1` (blind R1 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified:**
  - `targets/chen-jair5515-2veto-comb-dcac/TARGET.md` — SHA-256 `f83a3b08d747097181b2c60ccfd28a531299e15cf0b9495f257dd6b67446229f`
  - `targets/chen-jair5515-2veto-comb-dcac/PROOF.md` — SHA-256 `82ab0f44902c7a9767e55f53024d1e0069801ca01c99cfde644375304cee2214` (matches `TARGET.md`)
  - `targets/chen-jair5515-2veto-comb-dcac/verify.py` — SHA-256 `7fd8c8acd9b242d09705387cf6a80b47f30ef6f3925962cf40fedc608c0ada75` (matches `TARGET.md`)
  - Primary VoR PDF (`https://www.jair.org/index.php/jair/article/download/11100/26290`, Chen, Faliszewski, Niedermeier, & Talmon, *JAIR* **60** (2017), 937–1002, 66 pages, 617,970 bytes) — SHA-256 `8a8dc07a00331874e6ccc8f5b731aa508dd9743fb2cb93a432f184fe6d935cd9` (matches `TARGET.md`; landing page `jair:11100` shows zero errata/corrigenda/retractions).

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against the downloaded publisher VoR PDF (`8a8dc07a...`):

1. **Open question quotes:**
   - §1.2 Footnote 3 (p. 940 / PDF p. 4): *"There is one exception. For $t$-Veto-Comb-DCAC ($t \ge 2$) we only show XP membership. Thus, from our point of view, the case of $t$-Veto-Comb-DCAC is still partially open."* — **exact match.**
   - Table 1(a) (p. 947 / PDF p. 11, inspected visually): row $\mathcal{R}\text{-Comb-DCAC}$, column $t\text{-Veto}$ ($t \ge 2$) is **`? / XP`** — **exact match.**
   - §9 Open Question 1 (p. 978 / PDF p. 42): *"1. We still do not know the exact complexity of 2-Veto-Comb-DCAC. This open question is marked by a question mark (?) in Table 1."* — **exact match.**
   - Theorem 8.5 (p. 977 / PDF p. 41): `t-Veto-Comb-DCAC` in `XP` time $O(m^{2tn} \cdot m \cdot n)$ — **exact match.**
2. **Source-paper typo disclosure:** §4 item 3 (p. 950 / PDF p. 14) indeed prints *"For each fixed integer $t \ge 2$, $t$-Veto-Comb-DCAC is W[1]-hard."* Full inspection of §4 (Theorems 4.1–4.4, pp. 952–960), Appendix A (Theorems 4.5–4.9, pp. 980–983), and §7.1 (p. 975: *"indeed, $t$-Approval-Comb-DCAC is W[1]-hard for $t \ge 2$, as shown in Section 4"*) confirms this is a misprint for `t-Approval-Comb-DCAC` (proved in Theorem 4.4) and that no W[1]-hardness proof for `t-Veto-Comb-DCAC` exists in the paper.
3. **Problem definition (§2.1–§2.2, pp. 942–944):**
   - Strict total orders over $C \cup A$ (no ties; multiset/collection $V$ of $n$ voters); $C \cap A = \emptyset$, $d \in C$, $m = |C \cup A| \ge 1$.
   - $t$-Veto = $(m' - t)$-Approval on $m' = |C \cup \kappa(A')|$ present candidates: bottom $\min(t, m')$ candidates in each vote receive $1$ veto ($0$ points); others receive $0$ vetoes ($1$ point). When $m' \le t$, all candidates tie at $n$ vetoes, so $d \in R(E')$.
   - Non-unique-winner model: $d \notin R(C \cup \kappa(A'), V) \iff \exists p \in C \cup \kappa(A')$ with $\mathrm{veto}_{E'}(p) < \mathrm{veto}_{E'}(d)$.
   - Bundling function $\kappa : A \to \mathcal{P}(A)$ is explicitly listed and **explicitly required to satisfy $a \in \kappa(a)$ for all $a \in A$** (p. 944); budget constraint is $|A'| \le k$ (not $|\kappa(A')| \le k$). All match `TARGET.md` and `PROOF.md` verbatim.

---

## 2. Independent Mathematical Audit

### 2.1 Iterated Erdős–Szekeres Lemma & Zero-Veto Median (§3)
- **Lemma 1:** Induction $L_1(t) = 2t + 1 = (2t)^{2^0} + 1$, $L_i(t) = (L_{i-1}(t) - 1)^2 + 1 = (2t)^{2^{i-1}} + 1$ is exact ($L_1(2)=5, L_2(2)=17, L_3(2)=257, L_4(2)=65537$).
- **Lemma 2:** Valid for all $n \ge 1$, including multisets of voters with identical or reversed rankings (since $\succ_n$ is a strict total order on $U_0$, $\rho: U_0 \to [r]$ is always a bijection). Sign check verified: with $u_1 \succ_1 \cdots \succ_1 u_r$ and larger $\rho$ meaning more preferred in $\succ_n$, strictly decreasing $\rho$ gives $\succ_n|_{U_1} = \succ_1|_{U_1}$ and strictly increasing $\rho$ gives its reverse. Total DP time across $n - 1$ reductions is $O(n |U_0|^2)$ (plus $O(nm)$ restriction when called on $U \subseteq A$ in §6.4).
- **Corollary 1:** For $S = \{s_1, \dots, s_{2t+1}\} \subseteq C'$ and $y = s_{t+1}$, every voter ranks either $\{s_{t+2}, \dots, s_{2t+1}\}$ or $\{s_1, \dots, s_t\}$ ($t$ distinct candidates in $C'$) strictly below $y$, so $\mathrm{veto}_{E'}(y) = 0$ regardless of any other candidates present in $C'$.

### 2.2 Algorithm, Soundness, and Completeness (§4–§5)
- **Edge cases checked:** $n = 0$ (returns `NO`, since all candidates have $0$ vetoes so $d \in R(E')$); $A = \emptyset$ (handled via $A_0 = A'' = \emptyset$ whenever some $v_0$ has $c_0 \le t - 1$); $C = \{d\}$ ($c_0 = 0, r_0 = t - 1 \ge 0$); $|C \cup \kappa(A')| \le t$ (cannot be a yes-witness since all candidates tie at $n$ vetoes); $A^* = \emptyset$; $k = 0$; $k > |A|$; identical/duplicate voters; overlapping bundles between $A_0$ and $A_{\mathrm{rem}}$ (including $A_0 \cap \kappa(A_{\mathrm{rem}}) \neq \emptyset$ and $S \cap T_0 \neq \emptyset$).
- **Soundness:**
  - Early-exit squaring: $\mathrm{cap}_j = (2t)^{2^j} = L_{j+1}(t) - 1$ is strictly increasing since $2t \ge 2$, so stopping upon $\mathrm{cap}_j \ge |U|$ iff $|U| < L_n(t)$ is exact for all $n \ge 1, t \ge 1$.
  - Subcase 2a: $A'' = \{a_s : s \in S\} \subseteq A_{\mathrm{rem}} = A_{\mathrm{safe}} \setminus A_0$ is disjoint from $A_0$ and satisfies $|A''| \le |S| = 2t + 1 \le k'$, hence $|A'| = |A_0| + |A''| \le k$. Because every $a \in A'' \subseteq A_{\mathrm{safe}}$ satisfies $\kappa(a) \cap B_{v_0} \subseteq T_0 = \kappa(A_0) \cap B_{v_0}$, we have $\kappa(A') \cap B_{v_0} = T_0$, so at most $c_0 + |T_0| \le c_0 + r_0 = t - 1$ candidates of $C \cup \kappa(A')$ lie below $d$ in $v_0$ (even if $S \cap T_0 \neq \emptyset$), forcing $\mathrm{veto}_{E'}(d) \ge 1$. Meanwhile $y \in S \subseteq \kappa(A'') \subseteq A$ satisfies $y \neq d$ (since $C \cap A = \emptyset$) and $\mathrm{veto}_{E'}(y) = 0$ by Corollary 1, so $d \notin R(E')$.
- **Completeness:**
  - Any yes-witness $A^*$ forces $\mathrm{veto}_{E^*}(d) \ge 1$, so $n \ge 1$ and some $v_0 \in V$ vetoes $d$ in $E^*$, giving $c_0 + |T^*| \le t - 1$ where $T^* = \kappa(A^*) \cap B_{v_0}$, hence $r_0 \ge |T^*| \ge 0$. Picking one $a_x \in A^*$ per $x \in T^*$ produces $A_0^* \subseteq A^*$ with $|A_0^*| \le \min(k, r_0)$ and $\kappa(A_0^*) \cap B_{v_0} = T^*$. Then $A^* \subseteq A_{\mathrm{safe}}$ and $A''^* = A^* \setminus A_0^* \subseteq A_{\mathrm{rem}}$ has size $\le k'$. All three subcases (1, 2a, 2b) therefore accept.
- **Sanity check against `t-Approval-Comb-DCAC` W[1]-hardness (Theorem 4.4):** Verified that this technique does *not* falsely apply to `t-Approval-Comb-DCAC`: under $t$-Veto, an unvetoed candidate $y$ attains the globally optimal score ($0$ vetoes) and defeats $d$ as soon as *one* voter $v_0$ vetoes $d$; under $t$-Approval, adding a monotone chain creates a $0$-point (worst-scoring) candidate rather than a maximum-scoring challenger.

### 2.3 Running Time Analysis (§6) and Remarks (§7)
- Outer choices $(v_0, A_0)$: at most $n \cdot \sum_{j=0}^{t-1} \binom{|A|}{j} \le n t m^{t-1} = O(n m^{t-1})$ for fixed $t \ge 1$.
- Setup per pair: $O(m^2 + n)$ (early-exit squaring executes $\le n - 1$ squarings; whenever a squaring executes, $\mathrm{cap} < |U| \le m - 1$, so $\mathrm{cap}^2 \le (m - 2)^2 < m^2$). Summed over pairs: $O(n m^{t+1} + n^2 m^{t-1}) \le O(n^2 m^{3t})$.
- DFS backtracking: reference-count updates on inclusion map injectively to the leaf obtained by skipping all later elements ($O(m)$ per leaf); non-inclusion/skip ancestors contribute at most $|A_{\mathrm{rem}}| + 1 \le m + 1 = O(m)$ per leaf; leaf evaluation takes $O(nm)$. Thus DFS cost is indeed $O(tm + \Lambda \cdot nm)$:
  - Subcase 1 ($k' \le 2t$): $\Lambda = O(m^{2t}) \implies O(n^2 m^{3t})$ total.
  - Subcase 2b ($k' \ge 2t + 1, |U| < L_n(t)$): using $a \in \kappa(a)$, $|A_{\mathrm{rem}}| \le |U| \le (2t)^{2^{n-1}} \implies \Lambda \le 2^{(2t)^{2^{n-1}}} \implies O(n^2 m^t \cdot 2^{(2t)^{2^{n-1}}})$ total.
  - Subcase 2a (executed at most once): $O(n m^2 + t m^2) \le O(n^2 m^{3t})$.
- Total word-RAM time $O(n^2 m^{3t} + n^2 m^t \cdot 2^{(2t)^{2^{n-1}}})$ is exact (`FPT(n)` for each fixed $t \ge 1$).
- **Remarks 1 & 2 (§7):** Both mathematically sound (Remark 1 for $n \ge 1$; Remark 2 preserves equivalence via canonical bundle representatives while keeping $A$ as the codomain of $\kappa$, giving $|A_{\mathrm{rem}}| \le 2^{|U|}$).

---

## 3. Computational Verification

### 3.1 Provided Verifier (`verify.py`)
Command run cleanly via `.venv/bin/python`:
```text
.venv/bin/python -B -W error -u targets/chen-jair5515-2veto-comb-dcac/verify.py
```
Exit code: `0`. Verbatim stdout (exact match to `TARGET.md`):
```text
AST_SELF_AUDIT=PASS nodes=6808 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | PAPER_WIT=(orig:['c1', 'd'],id:False,bundle:True,new:['c1']) | L_VALS=(5,17,257,65537) ES_ALL_T1N2=120 ES_TRIALS=330 SUB2A_LARGE=4 | RAND=300 UNIQ=100 NONREF=40 STATS=(n0:1,a0:112,s1:348,s2a:10,s2b:70,y:187,n:124) | ALL_CHECKS_PASSED
```

### 3.2 Independent Adversarial Stress Tests
Ran an independent `(m' - t)-Approval` oracle against `fpt_dcac`, `fpt_dcac_unique_destructive`, and `fpt_dcac_non_reflexive`:
- **7 corner cases** ($A = \emptyset$, $C = \{d\}$, $k = 10^{30}$, identical/multiset voters, $|C| \le t$ transitioning to $> t$, Subcase 2a with identical voters): **7/7 PASS.**
- **Overlapping $A_0$/$A_{\mathrm{rem}}$ Subcase 2a test** ($t=2, n=2, |U|=17$, every $u \in A_{\mathrm{rem}}$ having $\kappa(u) = \{u, b_0\}$ overlapping $A_0 = \{b_0\}$): **PASS** (valid size-6 witness verified).
- **Tightness witness ($k' = 2t$ vs $2t + 1$):** 3-voter $2$-Veto instance with $|A|=10$ confirmed `NO` at $k = 4 = 2t$ and `YES` at $k = 5 = 2t + 1$, verifying sharpness of the $2t + 1$ threshold.
- **600 adversarial random instances** ($t \in \{1..4\}, n \in \{1..4\}, |C| \in \{1..5\}, |A| \in \{0..8\}$, duplicate/reversed voters, identity/sparse/dense/nested bundles, $k \in \{0..1000\}$) + **150 unique-winner** + **150 non-reflexive** (with empty bundles & duplicate images): **0 discrepancies, 0 invalid witnesses.**

---

## 4. Non-Blocking Observations (No Fix Required)

1. **`verify.py` comment/label nit:** `verify.py` lines 12 & 632 and print token `PAPER_WIT` call the 5-voter bundle-separation example `"Paper's 5-voter bundle-separation witness"`, though it is an author-constructed illustrative witness rather than an example in Chen et al. (2017). Both `TARGET.md` and `PROOF.md` already omit `"paper's"` and describe it accurately.
2. **Remark 1 ($n = 0$):** §7 Remark 1 implicitly assumes $n \ge 1$ (continuing §6; for $n = 0$, $R(E') \neq \{d\}$ is trivially `YES` iff $|C| \ge 2$ or $(k \ge 1 \land A \neq \emptyset)$).
3. **§6 item 3 skip-node accounting:** The prose charges inclusion edges ($O(m)$) and leaves ($O(nm)$), leaving implicit the $\le |A_{\mathrm{rem}}| + 1 \le m + 1$ skip edges per leaf ($O(m) \le O(nm)$), which leaves the stated $O(tm + \Lambda \cdot nm)$ bound completely valid.

---

## 5. Verdict

**PASS** — `"written proof, internally audited"`. Ready for fresh Gate 3 novelty verification (`@watch-1`, disjoint from Gate 2 `watch-2`).
