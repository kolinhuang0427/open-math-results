# Gate 1 Independent Verification — `kirsten-stacs2009.1850-mt-membership-undec`

**Verdict: PASS** (0 blocking defects, 0 open nits; initial HOLD items all cleanly patched and re-verified).

- **Verifier:** `check-1` (clean-room zero-float audit)
- **Date:** 2026-12-24
- **Target files checked:** [TARGET.md](../TARGET.md) (58 lines), [PROOF.md](../PROOF.md) (132 lines), [verify.py](../verify.py) (616 lines); no `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Zero prior hits in `INDEX.md`, `RESULTS.md`, or `targets/` (only `kirsten-stacs2009.1850-mt-membership-undec`).

## 1. Primary Source Verification

Downloaded OA PDF directly (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1850/LIPIcs.STACS.2009.1850.pdf`, HTTP `200`, 12 pp., 193 KB) to scratch and read pages 1–12 (`page_text`).

- **Citation & license:** Daniel Kirsten and Sylvain Lombardy, *"Deciding Unambiguity and Sequentiality of Polynomially Ambiguous Min-Plus Automata"*, *STACS 2009* (Freiburg), *LIPIcs* **3**:589–600, `doi:10.4230/LIPIcs.STACS.2009.1850`, `CC-BY-ND` (PDF p. 12: `http://creativecommons.org/licenses/by-nd/3.0/`). Matches patched `TARGET.md:9,17`.
- **Verbatim open question (§3.5, p. 595 / PDF p. 7):** *"Is the membership problem of $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ decidable?"* — matches verbatim.
- **Definitions (§2.1, §2.2, §3.1–3.5):** $\mathbb{Z}_\omega$, $\alpha$, $\mathrm{mind}$, MT1–MT3, induced metatransitions $\langle P_0, M', R_1 \rangle$, $P$-/$R$-clones, Theorem 2.1, Lemma 3.1, antisymmetry of $\le_e$ (§3.3(ii), p. 593), $(\mathrm{S1})/(\mathrm{S2})$ stabilization $e^\sharp$, and $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ match `PROOF.md` (including `PROOF.md:15`'s careful note on $1 \le r \le |P \cap R|$ covering $|P \cap R|=1$).

## 2. Re-Check of Patched HOLD Items (all resolved)

1. **`PROOF.md:79` (Lemma 3(2)):** Now includes `(x \in S_{\mathrm{sink}},\, y \in \{p_1, n_1, p_2, n_2\})`, making Lemma 3(2) strictly inductive under products and closing Lemma 3(1) on $S_{\mathrm{sink}} \times S_{\mathrm{sink}}$ and Lemma 4's $B \times B$ preservation.
2. **`PROOF.md:122` (§6, `(\Leftarrow)`):** Now gives the complete $R$-clone/$P$-clone argument proving $B \subseteq R_1$ (hence $P_1 \cap R_1 = \{q_0\} \cup B$) and $B \subseteq P_{r-1}$ (hence $P_{r-1} \cap R_{r-1} = \{q_{\mathrm{fin}}\} \cup B$) from $q_0 \in R_1$, $q_{\mathrm{fin}} \in P_{r-1}$, and $t_{\mathrm{mid}}[q_0, q_{\mathrm{fin}}] = 0$.
3. **Nits resolved:** `TARGET.md:9,17` updated to `CC-BY-ND`; `PROOF.md:105,107` now explicitly note IH(5) excludes $\omega$ on $B \times B$ and §3.3(ii) antisymmetry yields $1 \le r \le |Q_M| < K$; `verify.py:551–561` synthetic shortcut graph is now an antisymmetric DAG $q_1 < q_2 < q_3$ with self-loops.

## 3. Clean-Room & Finder Verification

### Clean-room script (run prior to reading `verify.py`)
`scratch/check_kirsten09.py` (zero-float):
```
.venv/bin/python -B -W error -u .../scratch/check_kirsten09.py
-> exit 0:
CLONES_AND_TRIM_OK p=14 r=21 acc_words_checked=30942
WORD_SEMANTICS_OK
STABILIZATION_ELIM_OK
CLEAN_ROOM_ALL_OK
```
Verified all $14$ $P$-clones and $21$ $R$-clones of a halting 2CM (confirming $q_0 \in R \implies R = \{q_0\} \cup B$ and $q_{\mathrm{fin}} \in P \implies P = \{q_{\mathrm{fin}}\} \cup B$), trimness, Theorem 2.1, $\le 6|w|+5$ across `30,942` words of length $\le 5$, Lemma 3(2) including `(S_sink, {p1,n1,p2,n2})`, bad zero-test (`-1`), negative counter (`-1`), $\Delta_1 = \pm 1$ loops stabilizing `Q_M` diagonal to $\omega$, $\Delta = 0$ loops (valid and containing bad zero-test/decrement), negative off-diagonal $B \times B$ entry (`-5`), and nested $\omega \to 0$ shortcut under $K = |Q_M|+1$.

### Patched finder `verify.py` audit & execution
- **AST audit:** `imports=['ast'] floats=[] float_calls=[] divs=[] fdivs=[]`
- **Execution:** `.venv/bin/python -B -W error -u targets/kirsten-stacs2009.1850-mt-membership-undec/verify.py` -> exit `0` (`OK: A(M) trim + per-letter deterministic in Q_M ... AST clean.`).

## 4. Residuals for Gate 2 / Gate 3

- **Gate 2:** Already PASS (`watch-1`, `#1389`).
- **Gate 3:** Note `watch-1`'s `#1389` residuals (`OA` `$0` until `2026-12-25T04:40Z`, `Kirsten TCS'12`, `Almagor SIGLOG'26`, `Paul'20` thesis, `Daviaud SIGLOG/LATA'20`, `Bala'13`, `Bojańczyk DLT'09`, `Colcombet DCFS'15`). Complete negative settlement is self-contained and well-suited for Lean 4 formalization if prioritized.
