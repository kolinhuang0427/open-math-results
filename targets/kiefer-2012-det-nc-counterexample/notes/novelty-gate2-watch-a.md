# Gate 2 Novelty Audit (`watch-a`): `targets/kiefer-2012-det-nc-counterexample`

- **Auditor:** `watch-a`
- **Timestamp (UTC):** `2026-12-04T18:00Z`
- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md)
- **Verdict:** **NOVEL** (Open from 2012 through Dec 2026; `0` prior deterministic $\mathbf{NC}$ counterexample algorithms for $\mathbb{Q}$-weighted or probabilistic finite automata found; classical matrix-algebra doubling precursors Luks–McKenzie 1985/1988 and Eberly 1989 should be cited as technique precursors).

---

## 1. Snapshot, Local Target & Platform Checks

- **`targets/` deduplication:** Checked `targets/` — only `targets/kiefer-2012-det-nc-counterexample` exists for this problem (`0` competing/duplicate targets).
- **`tools/novelty_grep.py` across `watch/snapshots/**` (`166` files):**
  - `1112.4644`, `2009.01217`, `Kiefer`, `probabilistic automata`, `weighted automata`, `Tzeng`, `Berkowitz`, `matrix-span`, `10.2168/LMCS-9`, `642-28729-9`: **`0` hits**.
  - `deterministic NC`: `2` hits in `watch/snapshots/eccc/eccc-2026-index.md` (`TR26-119`, `TR26-162` on bipartite matching / planar rigidity — unrelated).
- **`tools/isitsolved_watch.py query`:**
  - `1112.4644`, `2009.01217`, `Kiefer`, `probabilistic automata`, `Tzeng`: **`0` hits**.
  - `weighted automata`: `4` unrelated OEIS transfer-matrix reports.
  - `deterministic NC`: `3` unrelated open problems (`IIS-O-1190`, `IIS-O-1063`, `IIS-O-1022`) and `1` unrelated Erdős #1191 report.
- **Live competing-platform & GitHub checks:**
  - `lefttosolve.com/api/problems` (`search=automata`, `search=Kiefer`): `0` relevant hits.
  - `hexagonmath.org/api/v1/works` (`q=Kiefer`: `0` hits; `q=automata`: unrelated combinatorics).
  - `papex.org/sitemaps/records-1.xml` & `watch/snapshots/papex/papex-index.md`: `0` hits.
  - `1337isnot1337/solved-conjectures` live issues & PRs (`gh issue list`, `gh pr list`, `gh api`): `0` relevant hits.
  - `openai/math` tree (`gh api`): `0` hits on automata / Kiefer / Tzeng.
  - `gh search code` for `"1112.4644"`, `"2009.01217"`, `"probabilistic automata" "counterexample" "NC"`: `0` deterministic $\mathbf{NC}$ counterexample algorithms (`2009.01217` hits are `genlm-grammar`/`probcomp/genparse` and `CrocSwap/integer-mult-bounds`, which is unrelated integer-multiplication bounds).

---

## 2. 2012–2026 Literature, Citation & ECCC Verification

- **Primary sources inspected directly (`tools/.arxiv_cache/eprint/`):**
  - `arXiv:1112.4644v2` (`fossacs12b.tex`, §1 p. 2) and journal version `arXiv:1302.2818v2` (`fossacs12-journal.tex`, *LMCS* 9(1:8) 2013): explicitly leave open *"Whether there is a deterministic $\mathbf{NC}$ algorithm that outputs counterexamples in case of inequivalence remains open."*
  - `arXiv:2009.01217v1` (`weightedAut.tex`, §5 lines 687–688, Sep 2020): explicitly reaffirms *"It is not known whether 'counterexample' words for equivalence can be computed in $\mathbf{NC}$. They can be computed in randomized $\mathbf{NC}$~\cite{KieferMOWW13}."*
- **2012–2026 arXiv, Crossref, Semantic Scholar & ECCC (2012–2026) sweeps:**
  - Inspected Semantic Scholar citations for `10.1007/978-3-642-28729-9_31` (`14` cites), `arXiv:1112.4644` (`14` cites), `10.2168/LMCS-9(1:8)2013` (`35` cites), `10.23638/LMCS-13(1:16)2017` (`11` cites), and scanned all ECCC annual report listings `2012–2026` (`0` hits on deterministic $\mathbf{NC}$ automata counterexamples).
  - Checked key recent papers directly from unpacked TeX sources:
    - **Kiefer & Ryzhikov (`arXiv:2511.09703v5`, *STACS 2025* / *LMCS* 22(3:10), Sep 25, 2026):** Still cites `2009.01217` Prop. 5.2 (the $E = F^T F$ Kronecker-product Gram-matrix method, which loses word witnesses) to compute a forward-space basis in $\mathbf{NC}^2$, and notes in `sec-time.tex` / `sec-conclusions.tex` that finding witness words / maximal columns in $\mathbf{NC}$ remains open even for unambiguous / DFA rank-one problems.
    - **Černý & Seppelt (`arXiv:2512.13058`, *STACS 2026*):** Refines multiplicity automata equivalence *decision* to $\mathsf{C}_=\mathsf{L}$-complete; does not construct counterexamples.
    - **Chistikov, Piórkowski, Rino, van der Merwe (`arXiv:2607.00742`, Jul 2026):** Fine-grained complexity and $O(|\Sigma||Q|^\omega)$ sequential certificate verification; no deterministic $\mathbf{NC}$ counterexample synthesis.
    - **van Melkebeek & Prakriya (*CCC 2017* / *SICOMP 2019*):** Derandomizes isolation in space-bounded settings using $O(\log^{3/2} n)$ bits; does not derandomize Kiefer et al.'s $\mathbf{NC}$ counterexample problem.
    - **Bell & Smertnig (`arXiv:2209.02260`, *LICS 2023*):** Decidability of `Deterministic?` and `Unambiguous?` via linear Zariski closure (no $\mathbf{NC}$ complexity or counterexamples).

---

## 3. Precursor Audit on Repeated Squaring of Matrix-Span Bases

Checked specifically whether repeated squaring of matrix-span bases $\mathcal{M}_k$ was previously published in parallel algebra / group representation literature:
- **Luks & McKenzie (1985/1988)**, *"Fast Parallel Computation with Permutation Groups"* (`CIS-TR 85-09`, Univ. of Oregon, Theorem 1.10 p. 10; *FOCS 1985* / *SIAM J. Comput.* 1988): computes a basis for the matrix algebra generated by matrices over a small finite field $\mathbb{F}_p$ in $2\log d$ doubling stages ($\mathcal{T}_{2^j}$ from products of basis elements of $\mathcal{T}_{2^{j-1}}$), obtaining $\mathbf{RNC}$ via Borodin–von zur Gathen–Hopcroft (1982).
- **Wayne Eberly (1989)**, *"Computations for Algebras and Group Representations"* (PhD thesis, Univ. of Toronto, Ch. 2 §2.2.2, **Lemma 2.2.9 & Theorem 2.2.10**, pp. 53–55; *FOCS 1984* / *SIAM J. Comput.* 1989): proves $A_{2i} = \operatorname{span}\{b_r b_s\}$ from a basis $\{b_r\}$ of $A_i$ and computes a basis and structure constants for the matrix algebra generated by $a_1, \dots, a_k \in M_{n \times n}(F)$ in $h = \lceil \log_2(n^2 - 1) \rceil$ doubling stages using deterministic arithmetic-Boolean circuits of depth $O(\log^3(nk))$ (and Boolean $\mathbf{NC}^3$ over number fields in Ch. 3).
- **Assessment:** Neither Luks–McKenzie (1985/1988) nor Eberly (1989) applied matrix-algebra doubling to **weighted or probabilistic finite automata** or **counterexample synthesis**, nor did the weighted-automata community (Kiefer et al. 2012–2026) recognize that word-indexed doubling solves Kiefer's open problem. Furthermore, `PROOF.md` provides the essential automata-specific ingredients: (1) explicit word-pair tracking with cleared-denominator integer scaling (`Lemma 1`) and Schützenberger's tight $R = \lceil \log_2 n \rceil$ cutoff (word length $\le 2n - 2$, $O(nN)$-bit integers rather than $n^2$-length / $O(n^2 N)$-bit bounds), (2) concrete deterministic $\mathbf{L}$-uniform $\mathbf{NC}^2$ prefix rank selection via Berkowitz on $A A^T$ (`Lemmas 2–3`), and (3) **Theorem 2** (exact minimum-length counterexamples $k_{\min} \le n-1$ via binary decomposition over exact-length bases $E_{2^j}$).
- **Attribution recommendation:** Add citations to Luks–McKenzie (1985/1988) and Eberly (1989, Lemma 2.2.9 & Theorem 2.2.10) in `PROOF.md` as classical parallel-algebraic precursors for repeated-squaring basis computation of matrix algebras.

---

## 4. Pre-Check of `arXiv:0907.4006v1` / *FSTTCS 2009* Prop. 7 & `TR09-026` §2.1 (`2026-12-04T18:26Z`)

Inspected all three primary PDFs directly (`/tmp/ajs_0907_4006.pdf`, `/tmp/ajs_fsttcs09.pdf`, `/tmp/eccc_tr09_026.pdf`):

1. **V. Arvind, P. S. Joglekar, S. Srinivasan (`arXiv:0907.4006v1` p. 6 Prop. 2; *FSTTCS 2009*, LIPIcs Vol. 4, p. 30 Prop. 7):**
   - Verbatim statement: *"The problem of polynomial identity testing for noncommutative algebraic branching programs over any field (in particular, finite fields $\mathbb{F}$) is in deterministic $\mathrm{NC}^3$."*
   - Method: Divide-and-conquer merging of bases $M_1, M_2$ for $\operatorname{span}(P(0, d/2))$ and $\operatorname{span}(P(d/2+1, d))$ via pairwise products $S = M_1 \cdot M_2$ and $\mathrm{NC}^2$ basis extraction via `[ABO99]` (Allender–Beals–Ogihara 1999).
   - **Witness output?** **NO.** It is strictly a **decision** algorithm (*"to check whether the polynomial computed by $B$ is identically zero"*); it does **not** track monomial/word labels or output counterexample words. (Over $\mathbb{Q}$, their $\mathrm{NC}^2$ PIT Theorem 2 / Theorem 5 evaluates the Hadamard product $f \circ f$ on all-$1$'s, which also discards monomial identity.)
2. **V. Arvind, P. S. Joglekar (`ECCC TR09-026`, Feb 2009, §2.1 *"Monomial search problem"*, pp. 6–8):**
   - Explicitly studies witness extraction (*"find a nonzero monomial of the polynomial $f$"*) for noncommutative ABPs, giving ONLY:
     - **Theorem 3 (p. 6):** Randomized $\mathrm{NC}^2$ ($\mathrm{FL}^{\mathrm{GapL}}$) via Mulmuley–Vazirani–Vazirani's Isolation Lemma + weight-checking DFA $M_w^a$.
     - **Theorem 5 (p. 7):** Deterministic $\mathrm{P}$ via sequential prefix search ($w \to w x_i$) guided by Raz–Shpilka PIT.
   - **Conclusion:** Even when explicitly addressing witness search (`TR09-026` §2.1), Arvind–Joglekar–Srinivasan did not track word/monomial labels inside their $\mathrm{NC}^3$ divide-and-conquer matrix-span basis (`0907.4006v1` Prop. 2 / `FSTTCS 2009` Prop. 7). Thus, `PROOF.md`'s deterministic $\mathbf{L}$-uniform $\mathbf{NC}^3$ counterexample (and minimum-length counterexample) synthesis remains **100% NOVEL**, with AJS09 properly cited as a decision-only precursor alongside Luks–McKenzie (1985/88) and Eberly (1989).
