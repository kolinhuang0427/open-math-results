# Gate 1 Independent Check — `hella-1609.06951-val-minc` (`check-1`)

**Verdict: `PASS`** (zero blocking defects; 4 tiny optional non-blocking polishes below).

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance
- **arXiv fetch (`tools/arxiv_fetch.py`):** Fetched `1609.06951v2` (`abs` + `eprint`), extracted `mincmc.tex` and `arxiv-version.tex` (`\longtrue`).
- **DOI CSL-JSON (`doi.org`):** All 4 DOIs returned HTTP `200` and match authors/titles/venues/volumes/pages/dates:
  - `10.1093/logcom/exz008`: Hella, Kuusisto, Meier, Virtema, *J. Logic Comput.* **29**(5):605–630 (`2019-04-10`).
  - `10.4230/LIPIcs.MFCS.2017.32`: same authors, *LIPIcs, Volume 83, MFCS 2017*, pp. `32:1-32:14` (`2017`).
  - `10.23638/LMCS-15(2:4)2019`: Hannula (sole author), *LMCS* **15**(2) (`2019-04-26`).
  - `10.23638/LMCS-15(2:2)2019`: Lück, *LMCS* **15**(2) (`2019-04-11`).
- **Verbatim match (`mincmc.tex`):**
  - Conclusion L1091–1093 matches `TARGET.md` L22 / `PROOF.md` L7 (save literal `Proposition~\ref{a:val-eminc-minc-equiv}` vs `Theorem 33`; see nit 1).
  - Exact shared-counter numbering verified: Example 20 (`ex:smincsing`, L578 + `pic0` L126–156), Lemma 22 (`Plemma`, L625–746), Lemma 31 (`lem:val-minc-lax-lower-bound`, L890), Corollary 32 (`cor:val-minc-strict`, L1065), Theorem 33 (`a:val-eminc-minc-equiv`, L1069–1084), Table 2 (L552–568), Table 5 (`tbl:val`, L1213–1228).
  - Lax and strict team semantics (L492–543) and `VAL` definitions match `PROOF.md` §2.
- **`isitsolved_watch.py query --no-fail "1609.06951"`:** `{}` (`0` hits).
- **`CHARTER.md` L15 scope:** **Full open problem settled** — exact complexity of `VAL(MInc)`, `VAL(EMInc)` (`coNEXPTIME`-complete) and `VAL(MInc_s)`, `VAL(EMInc_s)` (`co-2NEXPTIME`-complete), matching Lemma 31 and Theorem 33.

## 2. Independent Line-by-Line Proof Audit (`PROOF.md`)
- **Proposition 2.1 (`EMInc` $\leftrightarrow$ `MInc`):** Sound under both lax and strict semantics (flatness of $\varphi_{\mathrm{subst}}$ forces unique disjoint split $T = T_{\mathrm{bad}} \sqcup T_{\mathrm{good}}$, and $k = \mathrm{md}(\varphi)$ covers every inclusion-atom nesting depth).
- **Theorem 1 (Lax `coNEXPTIME`-complete):**
  - **Lemma 3.1:** Sound. Arbitrary union closure of lax `MInc` holds (including infinite $T_0$); $k$-bisimulation invariance holds across all operators; unraveling $\mathcal{C}(\Phi, d)$ from $\mathrm{tp}_d(r_0)$ to height $\le d$ preserves $\sim_d$.
  - **Lemma 3.2:** Sound. For every $w \in W'$ and $\Box\theta \in \mathrm{subOcc}_\Box(\varphi)$ with odd $\mathrm{die}(w, \Box\theta) = i$, $R[w] \not\subseteq f_i(\theta)$ guarantees $w$ has depth $< d$ and witness child $v^*(w, \Box\theta) \in W'$. Inductive claim $f'_i(\psi) \subseteq f_i(\psi) \cap W'$ holds at $i=0$, odd stages (incl. `maxsub` literal, $\Diamond$, and $\Box$ Case 5a/5b using decreasingness of $f_i$), and even stages; $|W'| \le \sum_{t=0}^d m_\Box^t \le (d+1)\max(1, m_\Box)^d$ (incl. $m_\Box=0$).
  - **Theorem 1:** Sound ($2^{O(n \log n)}$ guess + Lemma 22 poly-time check + Lemma 31 lower bound + Prop. 2.1).
- **Theorem 2 (Strict `co-2NEXPTIME` upper bound):**
  - **Remark 4.1:** Sound ($\Theta \in \mathrm{VAL}(\mathrm{MInc}) \setminus \mathrm{VAL}(\mathrm{MInc}_s)$ at depth 1).
  - **Lemma 4.2:** Sound. P-morphism identity $R_{\mathcal{C}}[\mathrm{tp}_k(w)] = \mathrm{tp}_{k-1}(R[w])$ reflects strict truth backward across all operators (incl. $\lor_s$ preimage partition and $\Diamond_s$ choice lifting).
  - **Theorem 4.3 (Small-Core & Absorption):** Sound. Core budget $K(\psi) \le |\varphi|\cdot 2^{|\varphi|}$; all 6 inductive cases (incl. $S = \emptyset$, disjoint split $S'_1, S'_2$ in $\lor_s$, parent choice in $\Box$, and injective preimage $v \mapsto w_v$ in $\Diamond_s$) hold without gaps.
  - **Lemma 4.4 (Double-Exponential Bound):** Sound. Team minimality yields $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \varphi) \cap T = T \setminus \{w\}$, so $|T| \le M(\varphi) \le 2^{n \cdot 2^n}$. Edge minimality on layered DAGs yields $\mathcal{I}(u, e) \cap R[u] = R[u] \setminus \{v\}$ (submodel $\mathcal{K}|_{\ge t+1} = \mathcal{K}_e|_{\ge t+1}$ unchanged, Theorem 4.3(3) handles re-inserted $e=(u,v)$ for $J^{(e)}$, empty $J^{(e)}$ gives contradiction directly), so $|R[u]| \le 2^{m_\Box} M(\varphi)$. Bound $(n+1)2^{n\cdot 2^n}(2^{n+n\cdot 2^n})^n \le 2^{4n^2\cdot 2^n}$ verified for all $n \ge 1$ ($n=1$: $6 \le 8$).
  - **Lemma 4.5 & Theorem 2:** Sound. Both directions of (1)–(7) hold (incl. Kuhn matching in $O(|C_\psi||C_{\psi_1}|^2)$ for $\Diamond_s$ and $\sum_{j=0}^K \binom{|W|}{j} \le (|W|+1)^K$). Total deterministic check time $2^{2^{O(n)}}$.
- **Theorem 3 (Strict `co-2NEXPTIME`-hard):**
  - **Proposition 5.1 & §5.2–5.3:** Sound. `2EXP-TILING` ($M = 2^{2^n} \ge 4 > n$); polynomial NNF size $O(N^3 + N^2|C|^2)$; leaf arithmetic (`is_zero`, `is_max`, `aux_x`, `aux_y`, `q_j`, `r_j`) exact for all $n \ge 1$; `has1(k)`/`not_x(k)` exact since $\mathrm{bit}_i(k) = 0$ for all $i \ge n$; bitwise increment conditions (1)–(4) equivalent to $x_2 = x_1 + 1$ with no wraparound.
  - **Soundness (§5.4):** Sound. Claims 1–2 hold even when $\beta_1$-worlds share intermediate nodes under $\Diamond_s^N$ (the reachability property to a $(\vec{p} \in S, 0)$ leaf is preserved per node $u$) and under duplicate leaves; $\Psi_{\mathrm{dup}}, \Psi_{\mathrm{bnd}}, \Psi_H, \Psi_V$ all handle $x=0$, $s^*=0$, $s^*=2^n-1$, $x=M-2$, and duplicate $\alpha$-leaves cleanly.
  - **Completeness (§5.5):** Sound. Unique $s_2(\vec{p})$ leaves bind $\beta_1, \beta_2$ into the same bucket via $\mathrm{match}_\alpha$; $0 \notin E$ forces $Z_{PS} \neq \emptyset$ so $(p_\top, p_\bot \subseteq \beta_1, \mathrm{in\_bit})$ yields $S \neq \emptyset$; unique $\mathrm{aux}_x = s_2((1, 0^n))$ enters $\mathrm{s\_core}_x$ and forces $|S| \le 1$; $\Psi_V$ mirrors identically with $\mathrm{aux}_y$ and $p_\top$.

## 3. Clean-Room Exact-Arithmetic Verification (prior to reading `verify.py`)
Scripts: `scratch/clean_check_hella.py` and `scratch/clean_check_hella_part2.py` (`.venv/bin/python -B -W error -u`, zero floats).
- `CLEANROOM_HELLA_PASS lax=25 pruned=30(trials=224) reflection=30 core_abs=45 n2_inc=15/256 multi=3/225` (exit `0`).
- `PSI_MISS_N2_PASS full=F drops=16/16 dups=4/4 dirty_drops=16/16` (exit `0`).
- `PSI_H_N1_ALL_256_PASS accepted=12/256` (exit `0`).
- Confirmed Remark 4.1 across all 256 subsets of $\{0,1\}^3$, Example 20 strict unraveling failure, Lemma 4.2 reflection, Lemma 4.5 exact Core+Absorption (enumerating all feasible supersets `C_u`) vs literal strict semantics, exact `PROOF.md` §5.3(E) `psi_inc` (`n=2`, `15/256`), exact multi-world resistance (`n=1`, `3/225`), and exact `psi_H` (`n=1`, `12/256`).

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)
- Executed `.venv/bin/python -B -W error -u targets/hella-1609.06951-val-minc/verify.py`: exit `0`, all 5 suites `ALL SUITES PASS`.
- Read all 1,850 lines of `verify.py`: faithful, zero cheating, zero tautologies.
- External AST audit: `IMPORTS: [(27, 'from functools import lru_cache'), (28, 'from itertools import combinations, product')]`, `AST_BAD: []`, `EXT_OPS: []` (zero `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`, `eval`, `exec`, `compile`, `open`, `Decimal`, `Fraction`).

## 5. Tiny Optional Non-Blocking Polishes
1. `TARGET.md` L22 / `PROOF.md` L7: `mincmc.tex` L1093 writes `see Proposition~\ref{a:val-eminc-minc-equiv}.` (same label `a:val-eminc-minc-equiv`, numbered `33`, which is declared `\begin{theorem}`).
2. `PROOF.md` L351: `has1(0)` says "the empty disjunction $\bot$"; writing $p_\bot$ (already in $\Phi$ and forced false by $\Phi_{\mathrm{struc}}$) makes it pure literal syntax.
3. `verify.py` L1132, L1138 (`build_standalone_psi_inc`, Suite 4) includes a redundant `INC(("p_top","p_top"), ("beta2","in_bit"))` and `not_aux` not present in `PROOF.md` §5.3(E) (harmless; Suite 5 `build_psi_HV` and clean-room scripts match `PROOF.md` verbatim).
4. `verify.py` L23 docstring says "all 8 defect mutations" (there are 9, matching `PROOF.md` L459 and the runner output).
