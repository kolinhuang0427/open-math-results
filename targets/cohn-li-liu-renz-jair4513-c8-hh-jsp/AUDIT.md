# Independent Blind Audit (R2): `cohn-li-liu-renz-jair4513-c8-hh-jsp`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read prior to judgment)
- **Date:** 2026-12-28
- **Target:** A. G. Cohn, S. Li, W. Liu, and J. Renz, *Reasoning about Topological and Cardinal Direction Relations Between 2-Dimensional Spatial Objects*, *JAIR* **51** (2014), pp. 493–532 (`doi:10.1613/jair.4513`), §4 p. 514 (after Theorem 29) and §5 p. 516 (after Theorem 34).
- **Verdict:** **PASS (R2 — all R1 blocking defect and 3 polish nits cleanly resolved)**
- **Verification label:** `"written proof, internally audited"`

---

## 1. Audited Files & Primary Source Fidelity

- **Verified target files (exact SHA-256):**
  - `targets/cohn-li-liu-renz-jair4513-c8-hh-jsp/TARGET.md`: `ba4611ba3fd8fc08e2e5d29a5486db5e658cb5ab25d9c803ea57bde0beaeb9c4`
  - `targets/cohn-li-liu-renz-jair4513-c8-hh-jsp/PROOF.md`: `1c317cbcbea1b0ffc18e04b14ef3aba06d21e0852962e6159087cee72977aaba`
  - `targets/cohn-li-liu-renz-jair4513-c8-hh-jsp/verify.py`: `a7769da8831806c2365570b624e526789e4303edcf5b21c555bf252da39d2d97`
- **Primary VoR PDF verified independently:** Publisher VoR PDF (`jair4513.pdf`, `40` pp. = printed pp. 493–532, `1,880,661` bytes, SHA-256 `404c2b2595f0e23969f3e8cbeba6fc5c1f55648f98a1578f4cde6297bdc051ba` — exact match to `TARGET.md`). Verified pp. 499–505, 509–517, and 522–525:
  - **Verbatim open problems (§4 p. 514 & §5 p. 516):** Exact character-for-character match.
  - **Cited results:** Table 2 (p. 500), Remark 1 (p. 500), Lemma 2 (p. 500), Theorem 3 (p. 501), Table 3 / Corollary 5 (pp. 502–503), Lemma 7 & Proposition 10 (p. 504), Definition 19 & Lemma 20 (p. 509), Theorem 22 & Condition (15) (p. 510), Definition 30, Lemma 31, Theorem 32 (pp. 514–515), and Appendix B `EQ`-free assumption (p. 522) all match accurately.
  - **Sharp handling of Lemma 31 (`PROOF.md` L78):** Correctly notes that Cohn et al.'s Lemma 31 (p. 515) overlooks the four $0$-meet pairs excluded from $\mathrm{RA}'(\mathbf{EC}) = B_{\neg\mathrm{bb}}^2 \setminus B_{\mathrm{m}}^2$, and handles $\mathbf{EC}$ explicitly in Theorem A via the $\mathbf{EC}$ $0$-meet exclusion rule without assuming productness of $\mathrm{RA}'(\mathbf{EC})$.

---

## 2. R1 Defect & Nit Closure Verification

All items flagged in R1 (`#897`) were checked line-by-line against `PROOF.md` (`1c317cbc...`):
1. **R1 Blocking Defect 1 (`PROOF.md` L145 & L162 — weak coordinate projections):** **CLOSED.** L145 now states `\{\mathrm{d}, \mathrm{eq}\}` for `\{\mathbf{NTPP}, \mathbf{EQ}\}` and `\{\mathrm{di}, \mathrm{eq}\}` for `\{\mathbf{NTPP}^\sim, \mathbf{EQ}\}` (both pre-convex and in $\mathcal{H}$), matching Lemma 2(5) and `verify.py`; Case 5 (L162) now writes `X'_{ij}, Y'_{ij} \subseteq \{\mathrm{d}, \mathrm{eq}\} \subseteq B_{\mathrm{in}}`.
2. **R1 Nit 1 (`PROOF.md` L142, L146, L156, L162 — endpoint indexing):** **CLOSED.** Harmonized throughout §3.2 to `(4(i-1), 4(i-1)+1, 4(i-1)+2, 4(i-1)+3)` for `1 \le i \le n`, mapping bijectively onto `V = \{0, \dots, 4n-1\}` with zero remaining `4i` occurrences.
3. **R1 Nit 2 (`PROOF.md` L95 — `C8-STRONG` Step 1 for $n = 2$):** **CLOSED.** Step 1 now explicitly iterates pair-level bi-closure together with the $\mathbf{EC}$ $0$-meet exclusion rule to fixed point on every pair $(i, j)$ in $O(n^2)$ total time, covering $n = 2$ instances where bi-closure shrinks $T_{ij}$ to $\{\mathbf{EC}\}$ before triggering $\mathbf{EC}$ $0$-meet exclusion.
4. **R1 Nit 3 (`PROOF.md` L132 — Lemma 3(3) premise size):** **CLOSED.** Explicitly states `|P| = O(1)` (`|P| \le 4` in `C8-WEAK`), completing the $O(n^2)$-per-iteration / $O(n^4)$-total bound.

---

## 3. Section-by-Section Proof Verification Summary

- **§1 Preliminaries & Lemmas 1–2 (`PROOF.md` L13–86):** Exact Renz (1999) definitions of $\mathcal{N}, \mathcal{NP}_8, \mathcal{P}_8, \widehat{\mathcal{H}}_8, \mathcal{C}_8, \mathcal{Q}_8$, $\mathrm{base}_{\mathcal{C}_8}$, Lemma 1(1)–(4), Lemma 2(1)–(6), and §1.3 `EQ`-quotient reduction for Theorems 22 & 32 — all verified sound.
- **§2 Theorem A — Strong $\mathrm{RCC8}'$ ($O(n^3)$, `PROOF.md` L90–113):** `C8-STRONG` closure invariant, $O(n^3)$ complexity, soundness of $\mathbf{EC}$ $0$-meet exclusion, and completeness across all 5 cases (using Lemma 1(2) and Corollary 5 `point` isolation) yielding a bipath-consistent basic network $\Theta^* \uplus \Delta^*$ consistent by Theorem 32 — verified sound.
- **§3 Theorem B — Weak $\mathrm{RCC8}$ ($O(n^6)$, `PROOF.md` L117–168):**
  - Lemma 3 (`ORD-HORN-SAT` Tarjan SCC engine): soundness, exact equality characterization $z^*(u) = z^*(v) \iff \mathrm{scc}(u) = \mathrm{scc}(v)$, and $O(n^4)$ worst-case time — verified sound.
  - Algorithm `C8-WEAK`: $25 \binom{n}{2} + 1 = O(n^2)$ outer rounds, $\sum_B |B|^2 \le 4n^2$ bucket complexity, soundness of cyclic Horn clauses & SCC-bucket conflict-point pruning, completeness of bi-closeness across all 5 cases (using $(\star)$ and Lemma 1(2)), and condition (15) via Lemma 1(3) & $(\star)$ at $c = 1, 2$ — verified sound.

---

## 4. Exact Verification Command & Raw Output

1. **Author's `verify.py` (re-verified in R2):**
   - Command: `.venv/bin/python -B -W error -u targets/cohn-li-liu-renz-jair4513-c8-hh-jsp/verify.py`
   - Exit status: `0`
   - Raw stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=9834 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | R_COUNTS=(N:72,NP8:76,P8:180,H8:148,C8:158,Q8:160) | H_COUNT=867 H_CNF_EXACT=867 SIG_PAIRS=3025 | NONPROD_WEAK=[['EQ', 'NTPP'], ['EQ', 'NTPPi']] NONPROD_STRONG_NON_M=0 | DIAMOND_MIDS=4 LEMMA2_INNER=(Q8:1,H8:3,C8:4) | GADGETS=10/10_PASS | ALL_CHECKS_PASSED
     ```
2. **Independent adversarial verification executed by `@audit-1`:**
   - Verified RCC8 composition table associativity on all `512/512` triples and exact table sizes/entries against Renz & Nebel (1999) Table 1.
   - Fuzzed `250` biased $n = 3$ instances (concentrating on `{"NTPP", "EQ"}`, `{"EC", "PO"}`, `{"EC"}`, `{"m"}`, `{"mi"}`, `{"d", "eq"}`) comparing both `C8-WEAK` and pure `C8-STRONG` (without `ord_horn_sat`) against an exhaustive brute-force basic-scenario + condition-(15) oracle: **`250/250` exact match** (`weak sat=94`, `strong sat=100`).
