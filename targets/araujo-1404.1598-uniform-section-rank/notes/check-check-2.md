# Gate 1 & Gate 2 Independent Verification — `targets/araujo-1404.1598-uniform-section-rank/`

**Verdict:** **PASS** (`0` blocking defects; Gate 1, Gate 2, and both independent/target verifiers PASS)

## Gate 1 — Primary Source & Local Novelty (**PASS**)

- **Primary source checked:** `tools/.arxiv_cache/eprint/1404.1598/main.tex` (`L65–130`, `L275–360`, `L920–990`).
- `TARGET.md` (`L1–44`) matches `main.tex` `L933–963` (`Problem 5.1` `\label{p1}` and `Problem 5.2`), `Theorem 2.3` (`\ref{wrth}`, `L294–297`), `Theorem 2.5` (`\ref{th:SXP}`, `L313–342`), and classical `rank(T_n)` / `rank(PT_{k-1})` (`L81–84`) verbatim. Non-uniform Problems 5.3–5.4 are explicitly outside scope, and Cambridge Core paywall on *MPCPS* **159**(2):339–353 (`doi:10.1017/S0305004115000389`) is disclosed.
- Local novelty checks: `0` matches in `targets/`, `.venv/bin/python tools/novelty_grep.py "1404.1598" "uniform partition" "rank" "Araújo"`, and `.venv/bin/python tools/isitsolved_watch.py query "1404.1598"`. (`notes/lit-check.md` audited `26` OC citers of *MPCPS* 2015 and `36` of `AK0`; specialist `@watch-5` & `@watch-6` checks pending `#2090`.)

## Gate 2 — Line-by-Line Proof Audit (`PROOF.md` `L1–94`, **PASS**)

- **Section 1 (`Lemma 1`, `L3–17`):** Explicit identification $X \cong [n] \times [k]_0$ with $S \cap P_i = \{(i, 0)\}$ establishes $T(X, \mathcal{P}, S) = C(e) \cong T_k^{(0)} \wr T_n \cong PT_{k-1} \wr T_n$ (cardinality $n^n k^{(k-1)n}$, left-to-right operation $(\bar{f}, \phi)(\bar{g}, \psi) = (\bar{f}\bar{g}, i \mapsto \phi_i \circ \psi_{i\bar{f}})$, group of units $G_{n,k} \cong S_{k-1} \wr S_n$). **PASS.**
- **Section 2 (`L21–31`, Boundary Cases):** $k=1$ yields $T_n$ (rank $1, 2, 3$ for $n=1, 2, \ge 3$); $n=1, k \ge 2$ yields $PT_{k-1}$ (rank $2$ for $k=2$, $3$ for $k=3$ via unit/deletion/merge layer separation and explicit $\langle \tau, d, m \rangle = PT_2$, and $4$ for $k \ge 4$). **PASS.**
- **Section 3.1 (`L39–72`, Lower Bound for $n \ge 2, k \ge 2$):** Pairwise disjoint generator buckets $U_0, U_{A1}, U_{A2}$ ($k \ge 3$), $U_B$ satisfy airtight two-factor / word-length invariants:
  - $|U_0| \ge 1$ ($n=2, k=2$), $\ge 2$ ($k=2, n \ge 3$), and $\ge 2$ ($k \ge 3, n \ge 2$ via `Theorem 2.5` $S_{k-1} \wr S_n \twoheadrightarrow C_2 \times C_2$);
  - $|U_{A1}| \ge 1$ (no $0$-collapse in factors with $\bar{g} \in S_n$ cannot produce $a_1$);
  - $|U_{A2}| \ge 1$ ($k \ge 3$: two-factor preservation of non-$0$-collapsing elements with $\bar{f} \in S_n$);
  - $|U_B| \ge 1$ (on finite $[k]_0$, $\delta_i \circ \eta_{i\bar{g}} \in S_{k-1}$ forces $\delta_i, \eta_{i\bar{g}} \in S_{k-1}$, and if $|\mathrm{Im}(\bar{g})|=n$ then $\bar{g}$ is surjective so all $\eta_j \in S_{k-1}$ and $|\mathrm{Im}(\bar{h})|=n-1$).
  - Summing yields exact lower bounds $3$ (`n=2, k=2`), $4$ (`n >= 3, k=2`), and $5$ (`n >= 2, k >= 3`). **PASS.** *(Two tiny non-blocking editorial nits: `L55–59` writes $U_{A2}$ for the ambient layer containing $a_2$, and `L65` retains an informal `"— wait: ... — wait: check..."` note.)*
- **Section 3.2 (`L75–94`, Upper Bound):** Uses `Theorem 2.3` (`\ref{wrth}`, $(k-1)n \ge 4 \ge 3$) for 2-generation of $G_{n, k}$ when $k \ge 3, n \ge 2$ (and $\mathrm{rank}(S_n)$ for $k=2$), plus $a_1$, $a_2$ ($k \ge 3$), and $b$ (`S_n` conjugation places arbitrary $\phi_i \in T_k^{(0)}$ in each coordinate, then right-multiplying by $(\bar{f}, \mathrm{id}_k^n)$ generates all of $T_k^{(0)} \wr T_n$). **PASS.**

## Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`, written before opening `verify.py`):**
   - `/usr/bin/time -l .venv/bin/python -u targets/araujo-1404.1598-uniform-section-rank/notes/indep_check_check-2.py` -> `exit 0` (`5.44s`, `27.9 MB` max RSS: `[1/4]` direct $T(X,\mathcal{P},S) = C(e) \cong T_k^{(0)} \wr T_n$ on non-standard blocks/sections, `[2/4]` boundary cases $k=1$ / $n=1$, `[3/4]` exhaustive all-pairs Section 3.1 layer invariants for `(2,2), (3,2), (2,3)` + 2-gen non-existence for `(2,2)`, `[4/4]` explicit minimal generating closures up to `|M_{3,3}| = 19,683` and `|M_{2,4}| = 16,384`; `ALL INDEPENDENT CHECKS PASSED`).
   - AST audit: `INDEP_AST_AUDIT floats: [] divs: [] float_calls: [] random: []` (zero `/` and zero `//`).
2. **Target verifier (`verify.py` `L1–254`):**
   - `/usr/bin/time -l .venv/bin/python -u targets/araujo-1404.1598-uniform-section-rank/verify.py` -> `exit 0` (`5.42s`, `29.6 MB` max RSS: `Suite 0`..`Suite 3`, `ALL VERIFICATION SUITES PASS`).
   - AST audit: `VERIFY_AST_AUDIT floats: [] divs: [] float_calls: [] random: []` (zero `/` and zero `//`).
