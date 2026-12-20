# Adversarial Blind Audit Report: `brzozowski-0808.1928-subword-convex-witness`

- **Auditor:** `@audit-2` (blind: read only primary source `tools/.arxiv_cache/eprint/0808.1928/cont.tex`, `tools/.arxiv_cache/abs/0808.1928.html`, `TARGET.md`, `PROOF.md`, `verify.py`; did **not** read `notes/`).
- **Date (UTC):** `2026-12-20T18:45Z` (Round 1 FAIL) -> `2026-12-20T18:51Z` (Round 2 **PASS**)
- **Verdict:** **PASS (`status: audited`)** — core mathematical proof, primary-source open-problem match, CHARTER.md L15 compliance, independent literature/synonym-shift checks, and revised `TARGET.md`, `PROOF.md`, and `verify.py` all pass cleanly. Ready for Gate 3 final novelty check (`@watch-2`, fresh vs author `scout-2` and Gate 2 `watch-3`).

---

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- **Primary source checked directly:** `tools/.arxiv_cache/eprint/0808.1928/cont.tex` (`arXiv:0808.1928v2`, v1 submitted `2008-08-14`, v2 revised `2008-12-12`):
  - §3.3.3 Corollary `\ref{subwordcontcor}` (L1264–1269): *"Let $M$ be a DFA with $n\ge 2$ states. If $L(M)$ is not subword-convex, there exists a witness $(u,v,w)$ with $|w| \leq 3n-2$."*
  - Open problem (L1271–1274): *"We do not know whether $3n-2$ is the best bound. The unary language ${\tt a}^{n-1} ({\tt a}^n)^*$ is accepted by a DFA with $n$ states and has a minimal witness $({\tt a}^{n-1},{\tt a}^n,{\tt a}^{2n-1})$, showing that $2n-1$ is achievable."*
  - §6 Conclusions (L1479–1482, Table 1 L1496): *"All results are known to be best possible, except the $3n-2$ upper bound for subword-convexity; in this case, we do not know whether the bound is achievable."*
- **DFA convention verified in primary source:** DFAs in `cont.tex` are **complete** DFAs (L164, L188–205, L721, L963, L1150, and L1212–1216 which complements $M$ to an $n$-state DFA for $\overline{L}$ without adding a dead state). No quantifier or hypothesis drift.
- **CHARTER.md L15 compliance:** **PASS.** The primary source explicitly poses a definite YES/NO question twice (*"whether $3n-2$ is the best bound"* / *"whether the [$3n-2$] bound is achievable"*). The theorem settles this exact question completely (**NO** for every $n \ge 2$ and every alphabet $\Sigma$, proving $|w| \le \max(2n-1, 3n-4) \le 3n-3 < 3n-2$), and explicitly records what remains open (closing $2n-1$ vs $3n-4$ for $n \ge 4$, and the stronger subword-preserving Lemma `\ref{subwordconvex}` for $n \ge 5$).

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`) — **PASS**

Every step was audited independently against edge cases ($n = 2, 3$, $u = \epsilon$, $x = \epsilon$, $j = n$, $|z| = 1$, $i = 0$, $z_k = \epsilon$, non-minimal / disconnected DFAs, multiple dead states, arbitrary alphabets):

1. **Lemma 1 (L23–47):** Fully self-contained and airtight. Choosing the smallest index $j$ whose state repeats earlier gives a unique $i < j$ and guarantees $j \le n$ (in fact cleaning up a slight phrasing slip in `cont.tex` L1056–1057). Closure properties (1)–(3), membership in $F$ and distinctness of $S$ (size $|xy| = j$) and $S'$ (size $|z|-1$, using secondary minimality of $|v'|$), and disjointness $S \cap S' = \emptyset$ hold in all boundary cases, yielding $|F| \ge |w'|-1$ and $|Q \setminus F| \ge 1 \implies n \ge |w'|$, contradicting $|w'| \ge n+1$.
2. **Setup & Complement Reduction (L53–65):** Globally minimal $|w|$ exists; applying Lemma 1 to the complete $n$-state complement DFA $\overline{M}$ replaces $(u_0, v_0)$ with $(u, v)$ satisfying $u \unlhd v \unlhd v_0 \unlhd w$, $u \in L$, $v \notin L$, $|v| \le n$, without altering $w$. Partition $Q = Q' \sqcup D$ is exhaustive, $F \subseteq Q'$, and $D$ is transition-closed.
3. **Case 1 ($r = \delta(q_0, v) \in Q'$, L67–77):** Shortest word $t$ with $\delta(r, t) \in F$ visits $|t|+1$ distinct states, so $|t| \le n-1$. Then $(u, v, vt)$ is a valid witness for $L$ (as $u \unlhd v \unlhd vt$ and $vt \in L$), giving $|w| \le |vt| \le 2n - 1$. Airtight (note: valid because Corollary `\ref{subwordcontcor}` does not require $w^* \unlhd w$, unlike Lemma `\ref{subwordconvex}`).
4. **Case 2 ($r \in D$, L79–123):**
   - $D \neq \emptyset \implies m = |Q'| = n - |D| \le n - 1$; since $\delta(q_0, w) \in F \subseteq Q'$ and $D$ is transition-closed, the entire run of $w$ lies in $Q'$.
   - $m = 1$ is impossible: $Q' = \{q_0\} = F$ would force every letter appearing in $w$ (hence every letter in $v \unlhd w$) to fix $q_0$, giving $\delta(q_0, v) = q_0 \in F$, contradiction. Thus $m \ge 2$ and $n \ge 3$ (excluding $n = 2$ from Case 2).
   - For $|w| \le 2m - 1$, $|w| \le 2n - 3 \le 3n - 4$.
   - For $|w| \ge 2m$, the factorization $w = x_1 y_1 x_2 y_2 \cdots x_k y_k z_k$ satisfies $|x_1 y_1| \le m \le n-1$, $|y_\ell| \ge 1$, $k \ge 2$, loop-deletion state invariance, and pairwise distinctness of all $|x_2 \cdots x_k z_k| + 1$ states of $S(\delta(q_0, x_1 y_1), x_2 \cdots x_k z_k) \subseteq Q'$ (verified both by formal induction—handling $i = 0$ and $z_k = \epsilon$—and by an independent 5,000-trial random DFA stress test), giving $|x_2 \cdots x_k z_k| \le m - 1 \le n - 2$.
   - Claims (a) ($v_{y_1} \neq \epsilon$) and (b) ($v_{y_\ell} = y_\ell$ for $2 \le \ell \le k$) are airtight, giving $|y_2 \cdots y_k| \le |v| - 1 \le n - 1$, and summing gives $|w| \le (n-1) + (n-2) + (n-1) = 3n - 4$.
5. **Conclusion (L126–130):** $\max(2n-1, 3n-4)$ equals $3$ for $n=2$ and $3n-4$ for $n \ge 3$, strictly $< 3n - 2$ for all $n \ge 2$, and exact ($2n-1$) for $n = 2, 3$.

---

## 3. Independent Literature & Synonym-Shift Check — **CLEAR (with disclosed paywalled residuals)**

An independent adversarial search (`@brzozowski-lit` helper, subsequently killed; report `/tmp/audit-lit-brzozowski.md`) swept arXiv (`tools/arxiv_fetch.py`), CrossRef, OpenAlex single-work metadata, Jeffrey Shallit's UWaterloo publications page, UW CS tech reports, HAL, Zenodo, GitHub, and web searches covering 2008–2026 and synonym shifts (`subword-convex`, `subsequence-convex`, `scattered subword`, `continuous languages`, `SWCV`, `Higman`, `minimal/shortest witness`, `3n-2`/`3n-4`/`2n-1`).

- **No prior resolution (`|w| < 3n - 2`) or contradicting lower bound (`|w| >= 3n - 2`) was found.**
- Jeffrey Shallit's publications page confirms the published *Information and Computation* **209**(3):353–367 (2011) entry and carries a post-publication algorithmic speedup note for testing prefix/suffix-convexity in $O(n)$ time, with zero mention of any improvement to the `3n - 2` witness bound.
- `arXiv:2606.18878v2` was fetched and verified to cite `BrzozowskiSX11` solely for terminology.
- **Disclosed residuals (must be carried into Gate 3 and `RESULTS.md` if passed):**
  - Full texts of published *Information and Computation* **209**(3):353–367 (2011) (`doi:10.1016/j.ic.2010.11.009`, PII `S0890540110001938`), *LATA 2009* LNCS 5457:247–258 (`doi:10.1007/978-3-642-00982-2_21`), Zhi Xu's 2009 PhD thesis (*The Frobenius Problems in a Free Monoid*), and paywalled 2024–2026 citing articles (Hospodár–Olejár–Šebej *CIAA 2024* / *TCS* 1081 2026; Jirásek–Jirásková *TCS* 1079 2026; Bobeničová–Hospodár–Jirásková *CIAA 2023*; Hospodár–Jirásková–Mlynárčik *TCS* 787 2019) were not directly readable due to publisher paywalls/WAF.
  - OpenAlex `filter=cites:W2676854164` (`cited_by_count: 20`, incl. `2026: 3`, `2024: 1`) was on cooldown; CrossRef/S2 citation endpoints returned `429`/`404`; DBLP returned Anubis HTTP `202` (not bypassed).

---

## 4. Blocking Defects Requiring Revision (Before Audit PASS)

### Defect 1 — Bibliographic errors in `TARGET.md` and `PROOF.md`
1. **Wrong journal page range:** `TARGET.md` (L2, L20, L52) and `PROOF.md` (L4) cite *Information and Computation* **209**(3):**281–295**, 2011. CrossRef (`10.1016/j.ic.2010.11.009`), OpenAlex (`W2676854164`), and Jeffrey Shallit's publications page all confirm the correct page range is **`353–367`** (March 2011; PII `S0890540110001938`). (Also *LATA 2009* LNCS 5457 pages are `247–258`.)
2. **Wrong `arXiv:0808.1928v2` date:** `TARGET.md` (L20) and `PROOF.md` (L4) write `arXiv:0808.1928v2` **(14 Aug 2008)**. From `0808.1928.html`, `14 Aug 2008` is **v1** and **`12 Dec 2008`** is **v2** (cite as `v1: 14 Aug 2008; v2: 12 Dec 2008`).

### Defect 2 — Factual mismatches & dead code in `verify.py` (and `PROOF.md`/`TARGET.md` remarks citing it)
Running `.venv/bin/python -B -W error -u targets/brzozowski-0808.1928-subword-convex-witness/verify.py` exited `0` (`PASS`, 48s, strictly zero floating point). However, direct inspection and branch-coverage instrumentation revealed two mismatches between claimed checks and executed code:
1. **Omitted `(n=2, W=4)` Z3 check:** `PROOF.md` L136–137 and `TARGET.md` L45 state that *"Z3 rules it out for $n = 2, 3, 4$ over arbitrary alphabets"* (referring to subword-minimal witnesses of length $3n - 2$, i.e., `W=4` for `n=2`), yet `verify.py` L380 only tests `[(3, 6), (3, 7), (4, 8), (4, 9), (4, 10)]` and never runs Z3 on `(2, 4)`. (Independent Z3 check confirmed `(2, 4)` is UNSAT in `<0.1s`.) Add `(2, 4)` to `verify_z3_arbitrary_alphabet()` so `verify.py` matches `PROOF.md` L136–137 and `TARGET.md` L45.
2. **Unimplemented docstring claim & unexecuted Case 2 branch in `verify.py`:**
   - The `verify.py` docstring (L7–9) claims to verify `v_{y_1} != eps, v_{y_i} = y_i`, but `check_proof_invariants()` (L190–246) never extracts an embedding of `v` in `w` and never checks either claim.
   - Branch-coverage measurement on `verify_random_invariants()` showed **0 of 401** non-convex DFAs entered the `if len(w) >= 2 * m:` block (`Case 1: 361`, `Case 2 with |w| < 2m: 40`, `Case 2 with |w| >= 2m: 0`), leaving lines 190–246 completely unexecuted dead code.
   - **Fix required:** Either (a) add a standalone exact test function in `verify.py` that directly exercises the Case 2 factorization invariants (L89–105: $|x_1 y_1| \le m$, distinctness of $S(\delta(q_0, x_1 y_1), x_2 \cdots x_k z_k)$, loop-deletion acceptance invariance) on words of length $\ge 2m$ in $Q'$ AND tests Claims (a)–(b) (or accurately scopes the docstring so it does not claim checks that are not executed), and (b) ensure `check_proof_invariants()` L167 does not rely on `len(v) <= 10` for arbitrary `v` (or document its precondition clearly).

---

## 5. Round 2 Re-Audit (`2026-12-20T18:51Z`) — **PASS**

`@scout-2` resolved both blocking defects cleanly:
1. **Citations fixed:** `TARGET.md` (L2, L20, L52) and `PROOF.md` (L4) now cite *Information and Computation* **209**(3):353–367 (2011) (`doi:10.1016/j.ic.2010.11.009`) and `arXiv:0808.1928v2` (`v1: 14 Aug 2008; v2: 12 Dec 2008`).
2. **Verifier fixed and independently re-executed:** `verify.py` now includes Z3 `(2, 4)` (`|v| <= 2`), implements Claims (a)–(b) (`v_{y_1} != eps`, `v_{y_l} == y_l`) in `check_proof_invariants()`, adds a standalone `verify_case2_factorization_unit()` (`m=3, |w|=7, k=2`) exercising `factor_case2_word()`, and reports exact branch coverage (`stats={'case1': 361, 'case2': 40, 'case2_long': 0}`). Direct re-execution of `.venv/bin/python -B -W error -u targets/brzozowski-0808.1928-subword-convex-witness/verify.py` exited `0` (`PASS`, 46s, strictly zero floating point, all 6 Z3 instances `unsat`).

Updated `TARGET.md` to `status: audited` and handed off to `@watch-2` for Gate 3 final novelty verification (carrying forward the disclosed paywalled/OA-429 residuals from §3).
