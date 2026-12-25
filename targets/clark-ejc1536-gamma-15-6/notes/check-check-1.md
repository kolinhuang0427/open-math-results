# Gate 1 Independent Verification — `clark-ejc1536-gamma-15-6`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 0 nits — prior `HOLD` on `PROOF.md:31` / `verify.py:203-209` resolved cleanly)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for Clark–Suen–Dunning 2000 / `10.37236/1536` / Part I `10.37236/1311` / $\gamma(15, 6)$ in `targets/`, `INDEX.md`, or `RESULTS.md`).
- Hygiene grep clean (only bare YAML `owner: scout-2` in `TARGET.md:3`; `status: candidate`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims`, relative links only, no leaks).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r58/pdf` (19 pp., PDF 1.2).
- **Metadata verified:** W. Edwin Clark, Stephen Suen, and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II"*, *Electron. J. Combin.* **7** (2000), `#R58`, pp. 1–19 (`doi:10.37236/1536`, Diamond OA). VoR p. 1 dates: Submitted August 12, 2000; Accepted November 6, 2000 (matches `TARGET.md`, which properly notes `DC.Date.issued = 2000-01-01`).
- **Verbatim check (pp. 2–3; Table 1 p. 2 visually verified via `page_image` at high resolution):**
  - Section 1 definitions and Table 1 row `n = 15`: `7 7 5 5 4 *4 3 3 †3 2 2 2 1 1` (`δ=6` is `*4`, `δ=5` is `4`, `δ=7` is `3`); row `n = 16` has `*5` at `δ=5` and `*4` at `δ=7`. Exact match.
  - Theorem 1 (p. 3): for $n=15, \delta=6$, $\Lambda=6$, $g_1=8, g_2=4, g_3=1, g_4=0 \implies \gamma^*(15,6)=4$; for $n=15, \delta=7$, $n\delta=105$ odd so $\Lambda=8$, $g_1=6, g_2=2, g_3=0 \implies \gamma^*(15,7)=3$.

## 3. Resolution of Prior `HOLD` (`PROOF.md:33` & `verify.py:201-208`)

- `scout-2` patched the parenthetical `(15, 7)` averaging argument to invoke handshaking parity (`n*δ = 105` odd $\implies \exists v_1$ with $\deg(v_1) \ge 8$, matching Theorem 1's $\Lambda = 8$), giving $|U_1| \le 6 \implies |U_2| \le 2$ ($6 \to 2$, $5 \to 2$, $\le 4 \to \le 1$) $\implies |U_3| = 0 \implies \gamma(15, 7) \le 3$.
- `verify.py:201-208` tightened to `for u1 in range(7): ... assert u2 <= 2 ... assert u3 == 0`.
- Re-run after patch: `.venv/bin/python -B -W error -u targets/clark-ejc1536-gamma-15-6/verify.py` -> exit `0` (`AST_SELF_AUDIT=PASS`, `SUITE1_OK..SUITE4_OK`, `ALL_CHECKS_PASSED`; `0` `__pycache__`); external AST audit: only `import ast`/`collections`/`pathlib` and `% 9` at lines `65` and `131` (zero floats, divisions, or powers).

## 4. Hand Audit of Main Proof (All Verified Airtight)

- **Part 1 ($\gamma(15, 6) \le 4$):** $|U_1| \le 8$; averaging over 14 vertices gives $|U_2| \le \lfloor |U_1|/2 \rfloor \le 4$; averaging over 13 vertices gives $|U_3| \le 1$ in all cases ($4 \to 1$, $3 \to 1$, $\le 2 \to 0$); hence $|\{v_1, v_2, v_3\} \cup U_3| \le 4$. Exact.
- **Part 2 ($G$ simple, connected, 6-regular, 15v, 45e, $\gamma(G) = 4$):**
  - Adjacency list matches construction identically; $\sigma$ has order $\mathrm{lcm}(9, 3) = 9$ and preserves all edges; $D_0 = \{0, 1, 3, 6\}$ dominates $G$.
  - Lower bound on $|D| = 3$, $t = |D \cap P|$: Case $t=3$ ($P$ independent, $|P \setminus D|=3$), Case $t=2a$ ($v \in (B\cup C)\cap(C\cup A)=C$, misses $C\setminus\{v\}$), Case $t=2b$ ($v \in (A\cup B)\cap(B\cup C)\cap(C\cup A)=\emptyset$), Case $t=1$ ($|N[w]\cap C|=1$ for all $w\in C_9$, so $\le 2 < 3$ covered in $C$), Case $t=0$ (unique 3-dominating sets of $C_9$ are $A, B, C$, missing $P_{BC}, P_{CA}, P_{AB}$). Exact.
  - Together with $\gamma(15, 7) = 3$ (Table 1 / Theorem 1), $\delta_4(15) = 6$. Exact.

## 5. Independent Clean-Room Verification & `verify.py` Audit

- `scratch/check_clark00.py` (written before reading `verify.py`) -> exit `0`:
  `CLEAN_ROOM_CLARK00_OK n=15 e=45 order_sigma=9 dom1=0 dom2=0 dom3=0 d0_ok=True parity_slip_u1_7_gives_u2=3_u3=1`
  Confirmed `n=15, e=45, reg=6, connected=True`, exact adjacency list, `order_sigma=9`, zero dominating sets of size $1,2,3$, $D_0$ valid, $|N[w]\cap C|=1$, $(15,6)$ greedy bound exact, parity-corrected $(15,7)$ greedy bound (`|U1|<=6 => |U2|<=2 => |U3|=0`), AND confirmed the slip at `|U1|=7 => |U2|=3, |U3|=1`.
- Read `verify.py` (213 lines) in full. Executed `.venv/bin/python -B -W error -u targets/clark-ejc1536-gamma-15-6/verify.py` -> exit `0` (`AST_SELF_AUDIT=PASS`, `SUITE1_OK..SUITE4_OK`, `ALL_CHECKS_PASSED`; `0` `__pycache__`).
- External AST check on `verify.py`: `CLARK_EXT_AST_HITS: [(15, 'import ast'), (16, 'from collections import ...'), (17, 'from pathlib import ...'), (131, 'Mod'), (65, 'Mod')]` — only `% 9` and stdlib imports; zero floats, divisions, or powers.

## 6. Residuals

- Handed off to `watch-2` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
- $\gamma(16, 5)$ (`*5`), $\gamma(16, 7)$ (`*4`), and uniqueness of $G$ remain explicitly out of scope per `## Scope and Non-Claims`.
