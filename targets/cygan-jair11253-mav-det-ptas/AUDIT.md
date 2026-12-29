# Consolidated Internal Audit Summary — `cygan-jair11253-mav-det-ptas`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-1` (`#3494`)
- **Primary Source:** Marek Cygan, Łukasz Kowalik, Arkadiusz Socała, and Krzysztof Sornat, *"Approximation and Parameterized Complexity of Minimax Approval Voting"*, *Journal of Artificial Intelligence Research* **63**:495–513 (Nov 2018; extended from *AAAI-17*; `doi:10.1613/jair.1.11253`, `jair:11253/26449`, VoR PDF SHA-256 `51e0f175651668d3482d80a64fb9a3203e8a2be49856761c94d6f3e649223fad`, 19 pp., 0 errata, 8.1y VoR / 9+y *AAAI-17*), §6 (*Concluding Remarks and Open Questions*), p. 510 (Question 1).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/cygan-jair11253-mav-det-ptas/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `5,073` AST nodes, zero floats/div/mod/pow/shifts/bitwise ops).
  ```text
  AST_SELF_AUDIT=PASS nodes=5073 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | N2_EXACT=4 | COVER_RATIO_CHECKS=1523 | COVERS=[(6, 2, 1, 5), (6, 3, 1, 4), (7, 4, 2, 5), (8, 4, 2, 8), (9, 4, 2, 10)] | THM_B_OK t3_nodes=3 m6_nodes=1 big_d=8(nodes=3) r2_d=12(nodes=2) | THM_A_EXACT_MGF_M=72 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `e2e0886c8828ceb066e1832ca31536b883f101d5bebc3e68c56487c876755522` | Kept verbatim (unedited after R1 audit) |
| `verify.py` | `566506e416c0413fdeed2bc81ffa6a57c834fbc76d74a4829c5af6899927b56e` | Exact copy of `notes/verify_mav_det_ptas.py` |
| `notes/screening-verify-scout-3.py` | `130c26d7946ee12911e672270bdf191ee095d5fbebb28dae15b7309a562d306c` | Preserved original screening baseline `verify.py` |
| `notes/audit-2-r1.md` | `e9a5d9b7607bb67d7665bb379bf8a2e5a2d78be68851722183b19204ff7af274` | Blind Pro R1 **PASS** (`#3506`) |
| `notes/watch-4-g2.md` | `39ad1d464a79b98ee63335d24683c787c1065d23f91fad567718ed88f2036ae4` | Disjoint Gate 2 **CLEAR** (`#3504`) |
| `notes/watch-2-g3.md` | `4d05fe1c040f40029c6a84fbce0936b3c69cc165d2350682d223a1a2660f7029` | Disjoint Gate 3 **CLEAR** (`#3511`) |

## Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `e9a5d9b7`, `#3506`)

- **Verdict:** **PASS** (`0` blocking issues, `4` non-blocking nits `N1–N4`; **strict L15 PASS** on §6 Question 1 with Question 2 exponent gap disclosed open).
- Verified model fidelity against *JAIR* **63** (2018) §§4–6 (pp. 501–510), **Theorem A** ($\mathrm{OPT} \ge D = \lceil 260 L_n / \epsilon^2 \rceil$: exact rational base-$\alpha$ MGF, Hadamard LP denominator $\Delta_{\mathrm{LP}} \le (m+1)^{(m+1)/2}$, cleared-denominator bit-length $O(m^2 \log m + m \log(1/\epsilon))$, Raghavan conditional-expectation rounding + deterministic $k$-completion giving $H(y, s_i) < (1 + \epsilon)\,\mathrm{OPT}$), **Theorem B** ($1 \le d' \le D$: greedy Turán covering $\mathcal{H}_{N,p,r}$ $r$-for-$r$ swaps, failure-free soundness, tree depth $T \le 6/\epsilon$), and combined deterministic runtime $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$.
- **Non-blocking nits (`N1–N4`; `PROOF.md` kept verbatim):**
  - **`N1` (§5 Step 1, L168 vs L173):** Minor wording mismatch (running all $d' = 1..D$ vs returning on first hit); both variants are valid.
  - **`N2` (§2 $n = 2$ swap dominance, L42):** Add 1 sentence on $(-2, 0)/(0, -2)/(-2, -2)$ deltas preserving $\max(H_1, H_2)$.
  - **`N3` (Thm. A denominator exponent, L101):** Note explicitly that $U_Z + s_0, s_0 - L_Z + m \le \frac{5}{4}m \le 2m$.
  - **`N4`:** Pre-publish `TARGET.md` routing and Gate 2/3 promotion (now completed).

## Novelty Gates Summary (`watch-4` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-4-g2.md`, `39ad1d46`, `#3504`):** **CLEAR** — `OA` (`JAIR cbc=10`, `0` in `2024–2026`; `AAAI-17 cbc=7`), `S2 AAAI-17 16/16`, `CR 3/3`, `OCv2` (`JAIR 3/3`, `AAAI-17 1/1`, `WINE 14 8/8`), `HAL 3/3`, `DC 2/3 (7/7)`, `HX 4/4`, `Palomar 2/2`, `FS 2/2`, `GH 5/5 200`, `arXiv 7/7`, `web 8/8`, `Lackner–Skowron 2007.01795.src` (`5algorithms.tex:193`).
- **Gate 3 (`notes/watch-2-g3.md`, `4d05fe1c`, `#3511`):** **CLEAR** — closed `ZN 4/4 200 0`, `DC 2/2 200`, `OA 12/12 200`, `OCv2 5/5 200` (incl. all `6` `s10458-023-09610-z` citers & `978-3-030-84997-9_2`), `arXiv 6/6` live (incl. `12/12` author hits through `2607.28575v1`), `4` `.src` scans (`2107.04685`, `2302.11291`, `2505.12699`, `2402.08746`), `JAIR` landing (`0` errata), `HAL`/`HX`/`FS`/`GH`/`NG`/`IIS`, `14` web clear.

## Scope & Disclosed Residuals

- **Scope:** Deterministic $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$-time PTAS for Minimax Approval Voting (`MAV`), settling §6 **Question 1** only (standard deterministic LP / 2-approx cited as subroutines).
- **Explicit non-claims:** §6 **Question 2** (closing the PTAS exponent gap between $n^{\Omega(1/\epsilon)}$ under ETH and $n^{O((1/\epsilon^2)\log(1/\epsilon))}$ for `MAV` or `Closest String`) remains **open**; larger constant factors in $D = \lceil 260 L_n / \epsilon^2 \rceil$ are not optimized.
- **Novelty residuals (not bypassed):** `OA filter=cites:W2903252999`, `S2`, and `CR` returned `HTTP 429` (`7` of `10` older `2017–2023` `OA` citers of `JAIR 11253` unenumerated directly; **`0` in `2024–2026`**); `Sornat (2019)` PhD thesis has no open-access full-text PDF on `depotuw`/`uni.wroc.pl` (defense record checked, all `12` matching `arXiv` hits checked); unread closed/paywalled bodies (`978-3-030-84997-9_2`, `10.1145/3749377`, `978-3-319-23114-3_28`, `aaai.v35i6.16722`, `2017 Lower Bounds`); `GH code 401`, `DBLP` Anubis PoW, `zbMATH` SSL.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
