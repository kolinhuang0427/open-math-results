# Independent Check Report — `szykula-1407.5068-interval-respecting` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T04:07:14Z`
- **Verdict:** **PASS**
- **Target:** `targets/szykula-1407.5068-interval-respecting/`
- **Primary Sources:**
  - `arXiv:1407.5068v3` (`[cs.FL]`, *CIAA 2015*, LNCS 9223:279–291, `doi:10.1007/978-3-319-22360-5_23`; `tools/.arxiv_cache/eprint/1407.5068/monotonic.tex` §4 Discussion L402)
  - `arXiv:1207.2556v1` (`[cs.FL]`, *DMTCS* 15(3):61–72, 2013, `doi:10.46298/dmtcs.619`; `tools/.arxiv_cache/eprint/1207.2556/main.tex` §2 L90–132, §3 L201–203, §4 L314–316 & L353–368)
  - `arXiv:2508.15655` (`tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` L358–374, Class `A4^\dag`)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Verbatim match:** `TARGET.md` L20 and `PROOF.md` L5 match `monotonic.tex` L402 verbatim (`\emph{respects intervals of a directed graph} \cite{GK2013AutomataRespectingIntervals}`).
- **Metadata & compiled numbering:**
  - `1407.5068.html` matches `v3 [cs.FL]`, *CIAA 2015*, LNCS 9223:279–291, `doi:10.1007/978-3-319-22360-5_23`.
  - Under `monotonic.tex` (`llncs` separate counters): `Prop 4` (`\mathcal{A}_{+1}`, L375) and `Corollary 2` (`ORIENTED` NP-complete, L391) are exact.
  - Under `1207.2556/main.tex` (shared `[Theorem]` counter): `Theorem 3.2` (`main`, L201), `Corollary 4.1` (L314), and `Corollary 4.3` (L364) are exact; typo `\ell > 1` at L358 is noted accurately.
  - `livelist1_preprint.tex` L358–374 matches `A4^\dag` (weakly connected dense graph, strongly connected DFA).
- **L15 compliance:** **PASS** — full exact settlement (**`NP`-complete**) simultaneously across all 5 natural formalizations (`IR_conn`, `IR_nontriv`, `IR_any_conn`, `IR_any_nontriv`, and `IR_chain` with or without `scc-dense`), even on strongly connected, congruence-simple DFAs.
- **Minor non-blocking editorial nits:**
  - `PROOF.md` L30 cites `Lemma 2.1 (cond, L115)`; under `main.tex`'s shared `[Theorem]` counter, `quotient1` (L74) is Prop. 2.1 and `cond` (L110) is **Lemma 2.2**.
  - `PROOF.md` L38 (`Class A4^\dag`) and L42 (`IR_chain`) omit repeating `"strongly connected"` in the bullet summaries (though Theorem 1 guarantees strong connectivity on all output DFAs and strong connectivity is poly-time checkable for `NP` membership).
  - `PROOF.md` L68 mentions `"e.g. F_3 below"` before $F_3$ is defined ($\mathcal{A}^\circ$ with $\Sigma = \emptyset, N = 3$).

## 2. Independent Line-by-Line Proof Review

- **§1.1 (Reachability characterization):** Exact for all $x, y, z$ ($z \in [x, y] \setminus \{x, y\} \iff x \leadsto z$ in $D \setminus \{y\}$ and $z \leadsto y$ in $D \setminus \{x\}$; self-loops irrelevant; $x \neq y$ in (iii) correctly justified by `cond` L115 and Volkov L372).
- **Step 1 (`NP` membership):** Valid; $O(N^4)$ interval computation, $O(N^3)$ `scc-dense`, $O(|\Sigma| N^3)$ (i)–(iii), and $\le N - 1$ strictly shrinking steps for `IR_chain`.
- **Step 2 & Lemma 1:** Polynomial-time $\mathcal{A} \mapsto \mathcal{A}^\circ$ ($N$ states, $|\Sigma| + N$ letters). Strong connectivity (Hamiltonian cycle $u \xrightarrow{f_u} \mathrm{next}(u)$), congruence-simplicity (induction along $\mathrm{next}$ via $f_x, f_{\mathrm{next}(u)}$), and zero nontrivial preserved partial orders ($x < y \implies \mathrm{next}(x) < x \implies x \le \mathrm{next}(x)$) are all airtight for $N \ge 3$.
- **Lemma 2 & Corollary 3:** Both directions exact (contiguous arc fibers + strict cyclic order via (ii) and (iii)); each $f_u$ has 2 complementary arc fibers $\{u\}, Q \setminus \{u\}$, so preserves every cyclic order $C$.
- **Lemma 4 (Cycle-Interval Characterization):** All 4 cases of (1) (forcing ($\star\star$)), all 3 order axioms of $\prec_x$ (antisymmetry, totality, transitivity — truncation at first visit to $w$ does not require $P_{uv}$ to avoid $w$), and all 4 interval-equality cases for $1 \le i < j \le N-1$ are airtight (verified: $q_i \notin [q_j, q_0]_D$ forbids any simple $q_j \to q_0$ from visiting $q_i$).
- **Proposition 5 & Step 6:** All implications $(1)\Rightarrow(2)\Rightarrow\{(3),(4),(6)\}\Rightarrow(5)\Rightarrow(1)$ are completely rigorous (nontrivial $\sim_{\mathrm{wcc}} = \nabla$, acyclic $\sim_{\mathrm{scc}} = \Delta$ ruled out by transitive closure giving a nontrivial preserved PO, $f_u$ forces ($\star$), Lemma 4 + Lemma 2 recover orientation of $\mathcal{A}$).

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1407_5068.py` (zero float, zero `/`).
- Command: `.venv/bin/python -B -W error -u .../cleanroom_1407_5068.py` -> **exit 0, `CLEANROOM_PASS`**.
- Output:
  - `[OK] N=3: 64/64 interval eq exact; 8 SC (*) digraphs all scc-dense & cycle-eq`
  - `[OK] N=4: 4096/4096 interval eq exact; 114 SC (*) digraphs all scc-dense & cycle-eq`
  - `[OK] Lemma 2 exact on all 27/27 N=3 transformations`
  - `[OK] Lemma 1 & Proposition 5 exact over all 4095 N=4 digraphs on 6 DFAs`
  - `[OK] N=5 Lemma 1 + cycle check PASS`

## 4. Author `verify.py` Audit & Execution

- **AST & logic audit:** `floats: [] divs: []` (pure exact integer arithmetic). Non-tautological: independently cross-checks reachability intervals against brute-force singular-path DFS on all 64 ($N=3$) and 4096 ($N=4$) digraphs; tests Lemma 4 exhaustively over all 63/4095 nonempty digraphs; tests Prop. 5 & Lemma 2 across 12 $N=4$ DFAs (all 4095 digraphs) and 5 $N=5$ DFAs (all 24 5-cycles); verifies full `MONOTONE-NAE-3SAT -> MONOTONIC -> ORIENTED -> IR` chain on YES ($N=11$) and UNSAT Fano plane ($N=37$, checking all 128 truth assignments, all 128 `(p_i, q_i)` PO closures, and full `is_monotonic_dfa`).
- **Command:** `.venv/bin/python -B -W error -u targets/szykula-1407.5068-interval-respecting/verify.py` -> **exit 0, `PASS`**.
- **Output:**
  - `Suite 1 PASS: reachability interval formula == brute-force DFS on all 64 (N=3) & 4096 (N=4) digraphs.`
  - `Suite 2 PASS: Lemma 4 verified exhaustively — F_3: 8/63 (4 each x 2 cycles, 0 unmatched), F_4: 114/4095 (19 each x 6 cycles, 0 unmatched).`
  - `Suite 3 PASS: Proposition 5 & Lemma 2 verified on 12 DFAs over all 4095 digraphs (N=4) and 5 DFAs over all 24 cycles (N=5).`
  - `Suite 4 PASS: End-to-end MONOTONE-NAE-3SAT -> IR verified on YES (N=11) and NO Fano plane (N=37).`
