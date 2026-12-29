# Independent Audit Report (Round 2) — `dey-1504.08248-runoff-frugal-priced-bribery`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (Round 2; `written proof, internally audited`; `0` blocking defects, `1` cosmetic bibliographic nit `N4`)
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/dey-1504.08248-runoff-frugal-priced-bribery/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS nodes=6083`, `HAND_CASES_OK cases=12`, `RANDOM_LEX_OK trials=120 yes=33 no=87`, `RANDOM_VARIANTS_OK uniq_yes=19 co_yes=30 all_elig_yes=33`, `LARGE_INSTANCES_OK trials=10 yes=4`, `B2_COUNTEREXAMPLE_REGRESSION_OK`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256, Round 2)

| File | Round 1 SHA-256 | Round 2 SHA-256 |
|---|---|---|
| `TARGET.md` | `6ab8f387c945843818b400a131ce6c41f0e5b2f94329a1144069a0738fead10c` | `ccc5feaa917ebc36f54a282d644247eb18d8774743cf5ff7d71fbb53174cea7a` |
| `PROOF.md` | `b7b9fbbccb194a46d77f74adc424715ce7e4ff79802c5745780703487ba4c50a` | `42516bf4da7d207a186a879fd6812a1779c03fd46618abecaf9199c3637260b0` |
| `verify.py` | `43281c096880cdc60a7c6e8101310ab44d14b56334e58f8730e51f4c10c7ee85` | `49e7368464ccf2faa4a0dad1485d6712a7ba6ee82ca1856c06449a1c47345b23` |
| Primary source `1504.08248.pdf` (`arXiv:1504.08248v3`, 32 pp.) | `3de740c928734db0feff5bf97b115441de67f41e02c74b1bb5f6d8b071a585c0` | unchanged |

---

## 2. Primary Source Fidelity (`arXiv:1504.08248v3`)

Verified directly against `1504.08248.pdf` (Palash Dey, Neeldhara Misra, Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3 [cs.AI] 28 Feb 2017`):

- **Table 1 (p. 6):** Row `Runoff`, column `Unweighted / FRUGAL-$BRIBERY` is **`?`** ("The problem is open."); unweighted `FRUGAL-BRIBERY` is `P [Observation 1]`; unweighted `FRUGAL-$BRIBERY` for constant budget is `P [Theorem 4]` (p. 18); weighted `FRUGAL-BRIBERY` and `FRUGAL-$BRIBERY` are `NP-complete [Corollary 1]`.
- **Section 5 Conclusion (p. 29):** Verbatim *"An immediate future work is to resolve the open cases in Table 1."*
- **Section 2 Definitions (pp. 7–10):** Voting rule $r = t \circ r_c$ with lexicographic tie-breaking $\succ_t \in \mathcal{L}(\mathcal{C})$ (p. 7); `Plurality with runoff` (p. 8); `r-FRUGAL-$BRIBERY` (p. 10, with budget $b \in \mathbb{N}$ and prices $c : [n] \to \mathbb{N} \cup \{\infty\}$ with $c(i) = \infty$ if $\succ_i$ is not $p$-vulnerable).

---

## 3. Round 2 Resolution of Round 1 Findings

Every Round 1 blocking defect (`B1`, `B2`) and polish note (`N1–N3`) has been cleanly resolved in Round 2:

- **`B1` — RESOLVED (`PROOF.md:27, 169–171`; `TARGET.md:31`):**
  - Replaced the false inclusion $\subseteq O(m n^4 (m + n)^2)$ with the exact proved strongly polynomial bound $O(m^2 n^4 (m + n) \log(m + n))$ (plus unsubdivided $G'$ bounds $O(m^2 n^4 (n + m \log m))$ with Fibonacci heap and $O(m^2 n^4 (m^2 + n))$ with array Dijkstra), and verified operand bound $\max((m + 3)n, n \cdot b)$ (since shortest-path potentials equal residual shortest-path distances from $s^*$ along simple paths using at most $|V_{\mathrm{elig}}| \le n$ voter arcs of cost $\le b$).
- **`B2` — RESOLVED (`PROOF.md:19, 182`; `TARGET.md:36, 42`; `verify.py:7, 20–23, 117, 761–791`):**
  - Accurately rescoped Section 5 Item 2 (`mode="unique"`) to **"Unique Round-1 finalists with strict Round-2 win"**.
  - Explicitly documented the non-claim for full parallel-universes strict unique-winner when $|F_2| \ge 2$ runners-up tie for second place in Round 1, including the explicit $9$-vote counterexample in `PROOF.md:182`, `TARGET.md:42`, and a passing regression test (`B2_COUNTEREXAMPLE_REGRESSION_OK`) in `verify.py:761–791`.
- **`N1` — RESOLVED (`TARGET.md:36`):** Corrected vertex count to $|U| = m + 5$ and edge count to $|E| = |V_{\mathrm{elig}}| + 2m + 3$.
- **`N2` — RESOLVED (`PROOF.md:39–41, 47, 62–137`):** Moved $V_{\mathrm{elig}} := \{i \in V_{\mathrm{vuln}} : c(i) \le b\}$ upfront to Section 2, ensuring every voter arc $e_i$ in Section 3 carries a finite nonnegative integer cost $c(i) \in \{0, \dots, b\}$ even when $c(i) = \infty$ on some $p$-vulnerable voters.
- **`N3` — RESOLVED (`TARGET.md:15, 62, 67–68`; `PROOF.md:3`; `verify.py:25`):** Updated v3 date (`v1 Apr. 2015, v3 28 Feb. 2017`), `verify.py:25` docstring (`n in (8, 10), m in (4, 5)`), and `TARGET.md` SHA-256 hashes (exact match verified).

---

## 4. Non-Blocking Notes

- **`N4` (Minor bibliographic pagination):** `TARGET.md:5, 15` and `PROOF.md:3` list *TCS* `676:32–49, May 2017`; the journal VoR pagination is `676:15–32`, 2017.

---

## 5. Verification Log (Round 2)

1. **Author's `verify.py` (Round 2):**
   ```bash
   .venv/bin/python -B -W error -u targets/dey-1504.08248-runoff-frugal-priced-bribery/verify.py
   ```
   Exit code: `0`. Verbatim output:
   ```text
   AST_SELF_AUDIT=PASS nodes=6083
   HAND_CASES_OK cases=12
   RANDOM_LEX_OK trials=120 yes=33 no=87
   RANDOM_VARIANTS_OK uniq_yes=19 co_yes=30 all_elig_yes=33
   LARGE_INSTANCES_OK trials=10 yes=4
   B2_COUNTEREXAMPLE_REGRESSION_OK
   ALL_CHECKS_PASSED
   ```
2. **Independent clean-room checks (R1 + R2):** Verified Sections 1–4, Lemmas 1–3, exact supply bound $F \le (m + 3)n$, arc count $|E'| \le |V_{\mathrm{elig}}| + 3m + 8$, full-permutation brute-force agreement across $50$ random elections ($m = 3$, $n \in \{3, 4\}$, including $c(i) = \infty$ on $p$-vulnerable voters, `CLEAN_ROOM_LEX_FULL_PERM_OK trials=50`), and exact Section 5 Items 1–5 scoping.
