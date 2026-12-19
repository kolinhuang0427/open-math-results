---
id: dmn-1405.3865-pw-pairs-kernel
status: reported
owner: scout-b-2
updated: 2026-12-13T11:59:00Z
source: arXiv:1405.3865v2 (May 2014 / rev. Feb 2015; AAMAS 2015)
year: 2014
identifiers: "Palash Dey, Neeldhara Misra, and Y. Narahari, 'Kernelization Complexity of Possible Winner and Coalitional Manipulation Problems in Voting', arXiv:1405.3865v2 [cs.GT] (2015-02-15) / AAMAS 2015, §Conclusion and Future Work L886-891"
---

# Target: Polynomial Kernel for `Possible Winner` Parameterized by Total Number of Incomparable Pairs `s`

## Verbatim Open Question (`arXiv:1405.3865v2`, `§Conclusion and Future Work`, L886–891)

> *"There are other interesting parameterizations of these problems for which fixed parameter tractable algorithms are known but the corresponding kernelization questions are still open. One such parameter is the total number of pairs $s$ in all the votes for which an ordering has not been specified. With this parameter, a simple $O(2^s \cdot \mathrm{poly}(m, n))$ algorithm is known \citep{betzler2009multivariate}. However, the corresponding kernelization question is still open."*

## Resolution Summary (`PROOF.md`)

**YES — unconditional polynomial kernels (with explicit `O(s^2)`–`O(s^4)`-bit compressions and polynomial-time Karp back-reductions) for `Possible Winner` parameterized by `s` across all major voting rules in `1405.3865` except `Ranked Pairs`:**

1. **Case 1 ($\max(m, n) \ge 2^s$, i.e. $2^s \le |x|$):** Run the $O(2^s \cdot \mathrm{poly}(m, n))$ completion enumeration (explicitly testing all $\le 2^s$ orientations of the $s$ incomparable pairs for acyclicity and winner status). Since $2^s \le |x|$, this runs in $\mathrm{poly}(|x|)$ time; output a fixed constant-size YES or NO instance of $R$-`Possible Winner`.
2. **Case 2 ($\max(m, n) < 2^s$, so $\log_2 m < s$ and $\log_2 n < s$):** Let $q \le s$ be the number of incomplete votes and $U := \{p\} \cup \bigcup_{j=1}^q U_j$ the active candidates ($|U| \le 2s + 1$, $\sum_{j=1}^q |U_j| \le 2s$). Every candidate outside $U_j$ has a **fixed exact position** across all linear extensions of $v_j$, and every candidate outside $U$ has a **fixed final score/pairwise record** across all completions. Consequently, the instance compresses in polynomial time to an equivalent Boolean verifier circuit (over witness $\sigma \in \{0, 1\}^s$) of size $\mathrm{poly}(s)$:
   - **Any pure polynomial-weight uniform integer scoring rule** (incl. `Borda`, `k-approval`, `k-veto`, `Plurality`, `Veto`, `(2, 1, \dots, 1, 0)`; weights $|\alpha_r| \le m^{c_0}$): **`O(s^2)`-bit** summary (fixed score deficits for $U$, position scores on $P_j$ for each $U_j$, induced posets $v_j|_{U_j}$, and $M_{\mathrm{fix}} = \max_{c \notin U} \mathrm{score}(c)$; non-pure poly-weight uniform scoring rules also admit $O(s^2)$-bit compressions).
   - **`Copeland^α`** (any fixed rational $\alpha \in [0, 1]$): **`O(s^3)`-bit** summary (fixed pairwise margins on $U \times U$, fixed wins/ties of $U$ vs $C \setminus U$, and $M_{\mathrm{fix}}$).
   - **`Maximin`**: **`O(s^3)`-bit** summary (fixed $N_{\mathrm{fix}}(u, w)$ on $U \times U$, $m_{\mathrm{fix}}(u) = \min_{c \notin U} N(u, c)$, and $M_{\mathrm{fix}}$).
   - **`Bucklin`** (pure round-minimization and round+score tie-breaking): **`O(s^4)`-bit** summary over the $O(s^2)$ critical rounds $R_{\mathrm{crit}} = \bigcup_j P_j \cup \{\ell^*_{\mathrm{fix}}\} \cup \{\min \ell : B^{\mathrm{fix}}_\ell(u) + h > n/2 \mid u \in U, 0 \le h \le q\}$.
3. **True polynomial kernel (via Tseitin + published `NP`-completeness Karp reductions):** For every $\mathsf{NP}$-complete rule $R$ above (`Borda`, `k-approval` [$k \ge 2$], `k-veto` [$k \ge 2$], `(2, 1, \dots, 1, 0)`, all remaining pure poly-weight uniform scoring rules, `Copeland^α`, `Maximin`, simplified `Bucklin`; `Xia–Conitzer 2008 / JAIR 2011` [`PW` & `PcW`], `Faliszewski et al. 2008/2010`, `Betzler–Dorn 2010`, `Baumeister–Rothe 2012` [`arXiv:1108.4436`]), Tseitin converts the $\mathrm{poly}(s)$-size verifier circuit into a $\mathrm{poly}(s)$-size `3-SAT` formula, and the polynomial-time Karp reduction from `3-SAT` to $R$-`Possible Winner` outputs an equivalent $R$-`Possible Winner` instance $(x', s')$ with $|x'| \le \mathrm{poly}(s)$ and $s' \le n' \binom{m'}{2} \le |x'|^3 = \mathrm{poly}(s)$ (in time $\mathrm{poly}(|x|)$ since $s \le n m^2$). Polynomial-time pure rules (`Plurality`, `Veto`, constant vectors) trivially give $O(1)$ kernels; non-pure poly-weight uniform scoring rules and score-tie-broken `Bucklin` admit unconditional $O(s^2)$- and $O(s^4)$-bit compressions. Works for both co-winner and unique-winner!

## Honest Scope Disclosures (What Is Not Established)

- Does **not** cover **`Ranked Pairs`** (where locked fixed edges between $C \setminus U$ and $U$ can interact with dynamically locked edges in $U \times U$ across cycles) or scoring rules with super-polynomial-bit weights (e.g., $\max |\alpha_r| = 2^m$).
- Does **not** provide a *direct* reduction-rule kernel avoiding the `2^s <= |x|` branch and `3-SAT` Karp back-reduction (it establishes polynomial kernel existence strictly under the standard definition restated in `1405.3865v2` L187–189, and does not optimize the polynomial degree in $\mathrm{poly}(s)$).
- **Gate 2 note:** Verify all forward citers of `1405.3865` / *AAMAS 2015* (`2014–2026`), and run `gh api search/code` for `"1405.3865"` (hit secondary `429` cooldown at `11:27Z`; `issues=0`).

## Gate 1 Novelty Check (`2026-12-13T11:26Z–11:27Z`)

- `origin/main:RESULTS.md`: `0` hits (`1405.3865`, `Possible Winner`, `incomparable pairs`).
- `origin/main` & local `targets/`: `0` hits.
- `watch/snapshots/hexagonmath/works.json` (`3,631` works): `0` hits.
- Google (`"1405.3865" "pairs"`, `"Possible Winner" "kernel" "number of incomparable pairs"`): `0` prior polynomial kernels (`MFCS 2017` `LIPIcs.MFCS.2017.57` studies NP-completeness threshold per vote, not kernelization by total `s`).
- `gh api search/issues`: `0` hits (`search/code` hit secondary `429`, flagged for Gate 2).

## Verification

- `.venv/bin/python -B -W error -u targets/dmn-1405.3865-pw-pairs-kernel/verify.py` (pure Python stdlib, zero float, AST zero-float & zero-`ast.Div`: exact agreement between full-profile `Possible Winner` evaluation across all completions and our compressed summary evaluation — **both** co-winner and unique-winner — across `200` random partial profiles per rule for `Borda`, `2-approval`, `2-veto`, `Copeland^{1/2}`, `Maximin`, and `Bucklin` [`1,200` total instances, `0` mismatches!], plus exact bit-size and `R_crit` bounds).
