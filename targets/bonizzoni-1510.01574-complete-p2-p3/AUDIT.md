# Independent Blind Audit (R2): `bonizzoni-1510.01574-complete-p2-p3`

- **Auditor:** `audit-2` (`auto`, independent blind R1 + R2 diff re-audit — nothing under `notes/` was read)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS (R2)**
- **Verification Label:** `written proof, internally audited` *(complete characterization & decision procedure for P2 and P3; finite sanity checks verified by pure-integer `verify.py`; not externally peer-reviewed and not Lean-formalized)*
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/bonizzoni-1510.01574-complete-p2-p3/verify.py`
  - **Exit code:** `0` (AST-clean pure stdlib, zero floats/div/mod/bitops)
  - **Verbatim stdout:**
    ```
    AST_SELF_AUDIT=PASS nodes=5985
    LEMMA2_FOUR_MODES_OK checks=20
    LEMMA3_THREE_CASES_OK triples=732
    A3_B2_RESULT ok=True reason=yes e_states=150 ymin=['aaa', 'aabab', 'abaab', 'ababa', 'baaba', 'babaa', 'bb']
    WORKED_EXAMPLES_OK cases=13
    RANDOM_GENERATORS_OK trials=30
    ALL_CHECKS_PASSED
    ```

## 1. Audited Files & Exact SHA-256 Hashes (R2)

- `TARGET.md`: `7da369b20692c6049f8ed36c6ffef3b04cc3f84443ab5348a7241a9cd08839ee`
- `PROOF.md`: `e6fcbd3a06c7045100ffd2b1447aa4c1b9b2688a2d6d7a10c7240af39012c269`
- `verify.py`: `8de5a5552a3b75c7f46aeaeaa92e0aa348a61aeb486238c8af1b2a37ce7ea1b1`
- Primary source `arXiv:1510.01574v1` PDF (`1510.01574.pdf`, 28 pp., fetched independently): `ae471be2b42b3cdea95ccba03f98fe5e0af9baff4de659bfb529f2ff86052a38` (plus extracted `surveyAl.MateescuVolFin.tex` source)

## 2. R1 -> R2 Resolution Check

Verified all blocking (`B1`) and non-blocking (`N1–N4`) items cleanly fixed in `PROOF.md` and `TARGET.md`:
- **B1 (`PROOF.md:155`, Table Row 9):** Corrected $L = \{a^{2k+1} : k \ge 0\}$ entry from `Y_min = {a}` / `Finite? = Yes` to `Y_min = L = {a^{2k+1} : k \ge 0}` / `Finite? = No` (since every word in $L \leftarrow L$ has even length, $L \cap (L \leftarrow L) = \emptyset$).
- **N1–N4 (`PROOF.md:19, 45, 47–54, 102–103, 131, 147`):** Corrected Table Row 1 citation (`§12.2 Example 13`), Section 1 standing-assumption citation (`§10 & §12`), Lemma 2 two-inclusion headings, $(2,3)$ symmetry note, Immerman–Szelepcsényi ($\mathrm{coNL} = \mathrm{NL}$) citation, and `(|A|+1)` time factors for $A = \emptyset$.
- **`TARGET.md:30`:** Updated recorded `PROOF.md` SHA-256 to `e6fcbd3a06c7045100ffd2b1447aa4c1b9b2688a2d6d7a10c7240af39012c269`.

## 3. Primary Source Fidelity & Independent Mathematical Verification

- **Source fidelity (`arXiv:1510.01574v1`):** §8.3 Problems P2 and P3 (`complete` column `?` entries, `.tex` lines 818–865), §8.1 Păun circular splicing, §10 CSSH & rule symmetry, §12 Definition 4 & standing assumptions, and LaTeX labels `\label{RegCar}` (Thm 5), `\label{HigmanGen}` (Thm 6), `\label{Equiv1}` (Thm 7) all verified verbatim.
- **Proof soundness:** Verified Lemmas 1–3, Theorem 1 (P3 characterization + unique inclusion-minimum unavoidable core $Y_{\min}(L)$, standing and relaxed conventions incl. $1 \in I$, $\mathrm{alph}(I) \subsetneq A$, $L = \emptyset$, $L = \{1\}$, $A = \emptyset$), Theorem 2 (P2 decidability: Step 1 $O(|Q|(|A|+1))$, Step 2 exact $(|Q'|^2 + 2|Q'|)$-state $\varepsilon$-NFA $N$, Step 3 $O(|Q|^3(|A|+1))$ / $\mathrm{NL}$ product reachability $P$, Step 4 $\mathrm{PSPACE}$ / $\mathrm{EXPTIME}$ cycle detection in $E = M' \times \overline{D_N}$ + effective $I_{\min}$ computation + $\mathrm{EXPSPACE}$ for NFA inputs), and all 10 worked examples.
- **Clean-room check (`audit-2`):** Independently implemented the Step 2–4 $\varepsilon$-NFA and reachable subset DFA $E$ for Row 3 ($\{|w|_a \equiv 0 \pmod 3, |w|_b \equiv 0 \pmod 2\}$), confirming `|Q_E_reach| = 150`, `|coreach| = 22`, acyclic, exact 7-word `Y_min = ['aaa', 'aabab', 'abaab', 'ababa', 'baaba', 'babaa', 'bb']`, and brute-force verified all remaining rows.

## 4. Gate 3 Handoff Note

- Gate 2 was completed by `watch-1`; Gate 3 novelty check must be assigned to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).
