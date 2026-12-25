# Blind Pro Adversarial Audit (Pass 2) — `targets/pachter-ejc1314-conj5-holey-stepdiag/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Pass 1 Date (UTC):** `2026-12-25T16:25:00Z` (`NEEDS_FIX`)
- **Pass 2 Date (UTC):** `2026-12-25T16:30:00Z`
- **Verdict:** **`PASS` (Pass 2)**
- **Summary:** All Pass 1 blocking defects are cleanly resolved, and the tightened Kasteleyn face/cycle-parity argument in `COUNTEREXAMPLE.md:102` is mathematically airtight. The primary-source verbatim statements of Conjectures 2–5 and Figure 3 ($8 \times 8$, $n = 4$, $4$ black horizontal dominoes), the smallest counterexample ($H(4, 1), k = 2$, $\#G = 53{,}858 = 2^1 \cdot 26{,}929$, $164^2 < 26{,}929 < 165^2$, plus $H(5,1)$ at $k=2,3$ and $H(5,2)$ at $k=2$), the pure-integer `verify.py` (exit `0`, AST-clean), and our independent zero-shared-code clean-room verifier (exact fraction-free Bareiss $\mathbb{Z}$-determinant + column-major DP + brute-force $H(3,1)$ enumeration) all **PASS**. Ready for independent Gate 3 novelty audit (`watch-4`; `watch-1` excluded).

---

## 1. Pass 2 Verification of Fixes

Directly inspected the updated `TARGET.md` and `COUNTEREXAMPLE.md` and re-ran `verify.py` (`2026-12-25T16:29:32Z`):

1. **Figure 3 primary-source fix (`TARGET.md:27` & `COUNTEREXAMPLE.md:9-10`) — RESOLVED:**
   - `TARGET.md:27` now accurately describes Figure 3 (p. 8) as *"an $8 \times 8$ square grid ($n = 4$) with $4$ horizontal dominoes placed stepwise from the lower-left corner"*, matching the compiled VoR PDF p. 8 visually.
   - `COUNTEREXAMPLE.md:9-10` now accurately states *"for $n = 4$ ($8 \times 8$ grid), the $4$ black horizontal dominoes occupy the first four positions of the general step-diagonal $d_t = \{(t, t),\, (t, t+1)\}, t = 0, 1, \dots, n - 1$"*.
2. **Tightened Kasteleyn face/cycle-parity proof (`COUNTEREXAMPLE.md:102`) — VERIFIED:**
   - Checked every identity: for any simple cycle $C$ of length $L$ enclosing $v_{\mathrm{int}}$ vertices, $e_{\mathrm{int}}$ interior edges, and $f_{\mathrm{int}}$ elementary $1 \times 1$ faces, face–edge incidence counting gives $4 f_{\mathrm{int}} = 2 e_{\mathrm{int}} + L$ (so $e_{\mathrm{int}} \equiv L/2 \pmod 2$), and planar disk Euler's formula gives $(L + v_{\mathrm{int}}) - (L + e_{\mathrm{int}}) + f_{\mathrm{int}} = 1$, hence $f_{\mathrm{int}} \equiv L/2 + 1 + v_{\mathrm{int}} \pmod 2$.
   - Each interior edge contributes $(\pm 1)^2 = +1$, so the weight product around $C$ is $(-1)^{f_{\mathrm{int}}} = (-1)^{L/2 + 1 + v_{\mathrm{int}}}$. For the central $2m \times 2m$ hole, $v_{\mathrm{int}} = 4m^2$ (even), $L = 8m + 4$, $f_{\mathrm{int}} = (2m + 1)^2$, giving product $-1 = (-1)^{L/2 + 1}$; interior domino removals contribute even $v_{\mathrm{int}}$, while outer-boundary domino removals ($d_0, \dots, d_{k-1}$) merge into the outer face without creating new bounded faces. Hence Kasteleyn's bipartite sign condition holds for all alternating cycles in Suite 4.
3. **Script & Hygiene Re-check:**
   - `.venv/bin/python -B -W error -u targets/pachter-ejc1314-conj5-holey-stepdiag/verify.py`: exit `0` (`AST_SELF_AUDIT=PASS`, `SUITE1_OK`, `SUITE2_OK`, `SUITE3_OK`, `SUITE4_OK`, `ALL_CHECKS_PASSED`).
   - Balanced math delimiters (`TARGET.md`: `8` `$$`, `126` `$`; `COUNTEREXAMPLE.md`: `10` `$$`, `550` `$`), bare YAML `status: candidate` and `owner: scout-2` preserved, zero internal novelty/pipeline leaks, `0` `__pycache__` / `.pyc`, `0` `CONTESTED.md`.

---

## 2. Primary-Source Verification (Compiled VoR PDF & OJS Landing Page)

Directly fetched and visually inspected pages 1 and 7–10 of the compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r29/pdf`, `115,791` B, 10 pp.) and its OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r29`):

- **Bibliographic metadata:** Lior Pachter, *"Combinatorial Approaches and Conjectures for 2-Divisibility Problems Concerning Domino Tilings of Polyominoes"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R29`, pp. 1–10 (`doi:10.37236/1314`).
- **Dates:** Compiled VoR PDF p. 1 prints `Submitted: September 24, 1997; Accepted: November 8, 1997`. OJS landing page confirms `citation_date: 1997/11/08`, `DC.Date.created: 1997-11-08`, placeholder `DC.Date.issued: 1997-01-01`, `DC.Date.dateSubmitted: 2012-01-17`, and zero errata.
- **License & finality:** Diamond OA (*E-JC*, author-retained copyright); final peer-reviewed journal VoR with zero paywalled journal extension.
- **Verbatim Conjectures 2–5 (p. 9) & Section 4.2 text (p. 8):**
  - The quote `"We shall call the set of the first n stepwise horizontal edges in the 2n x 2n square grid the step-diagonal."` and Conjectures 2, 3, and 5 match PDF pp. 8–9 verbatim (Conjecture 4 cleanly incorporates Edward Early's preceding sentence defining $H(n, m)$).
  - Page 8 explicitly confirms that "removal of $k$ edges from the step-diagonal" means deleting $k$ dominoes (i.e., the $2k$ endpoint squares of $k$ matching edges along the step-diagonal): *"Figure 3 shows how to place $n$ dominoes so as to ensure the remaining figure has only one tiling ... Propp [9] to ask whether removal of only half the dominoes from the bottom of the step diagonal results in a graph whose number of tilings is interesting."*

---

## 3. Mathematical & Computational Audit (Pass 1 & Pass 2)

### Author's `verify.py`
- Exit code `0` (`0.06s`): `AST_SELF_AUDIT=PASS`, `SUITE1_OK`, `SUITE2_OK` (`h41_k2=53858 odd=26929 bracket=164^2..165^2`), `SUITE3_OK` (`h51_k2=1577868964`, `h51_k3=2423906`, `h52_k2=10676402`), `SUITE4_OK` (`kasteleyn_crt_cases=13`), `ALL_CHECKS_PASSED`.
- External AST check: `IMPORTS: ['ast', 'pathlib']`, `EXT_AST_BAD: []`.

### Independent Clean-Room Verifier (`/tmp/audit1_pachter_cleanroom.py`)
Zero-shared-code exact-integer verifier using (1) exact fraction-free Bareiss $\mathbb{Z}$-determinant on a transposed bipartite Kasteleyn weighting (horizontal $(-1)^r$, vertical $+1$), (2) column-major DP, and (3) direct brute-force backtracking enumeration (`0.09s`, exit `0`, `CLEANROOM_PACHTER_ALL_OK`):
- Exact agreement between Bareiss $\mathbb{Z}$-determinant and column-major DP across all entries of Tables 1–3, plus all remaining small holey squares $H(2, 1), H(3, 2), H(4, 3)$ (confirming $H(4, 1), k = 2$ is the smallest counterexample).
- Confirmed $H(4, 1), k = 2$ yields `#G = 53,858 = 2^1 * 26,929` ($164^2 = 26{,}896 < 26{,}929 < 27{,}225 = 165^2$) under both horizontal and vertical step-diagonal orientations, plus reverse-order failures (`353,604` and `60,282`).
- Confirmed all $2^3 = 8$ subsets of $\{d_0, d_1, d_2\}$ on $H(4, 1)$ and all $2^4 = 16$ subsets on $H(5, 1)$ satisfy the $2$-adic valuation formula $2^{n-m-k}(2r+1)$.
- Confirmed by brute-force backtracking that $\#H(3,1) = 1{,}444$, $\#(H(3,1) \setminus d_0) = 722$, $\#(H(3,1) \setminus \{d_0, d_1\}) = 1$.
