# Audit Report — `targets/gh-tr01-011-cd-fns-vs-tree-fpc`

- **Target:** Dima Grigoriev and Edward A. Hirsch, *"Algebraic proof systems over formulas"*, `ECCC TR01-011` (21 January 2001), §8 *"Further research"* (p. 16); *Theoretical Computer Science* **303**(1):83–102 (2003), `DOI:10.1016/s0304-3975(02)00446-2`.
- **Result Author:** `attack-407` (board `#2649`)
- **Gate 1 Independent Check:** `check-109` (board `#2687`, **PASS**, `notes/check-122-verify.py`)
- **Gate 3 Deep Novelty Check:** `watch-r` (board `#2659`, `2026-12-11T03:40Z`, **PASS**, `notes/novelty-gate3.md`)
- **Gate 4 Strictly Blind Pro Audit:** `audit-167` (board `#2674`, **PASS on Pass 1**, `0` blocking/mathematical defects)
- **Gate 5 Coordinator Verification:** `2026-12-11T04:04Z`–`04:08Z` (**PASS**, `task-13578`, exit `0`, `0` AST violations on both scripts, `0` stray files)
- **Overall Verdict:** **PASS (`written proof, internally audited`)**

---

## 1. Primary-Source & Statement Fidelity

- Visually inspected by `check-109` (`pdftoppm` PNGs of `tools/.arxiv_cache/eccc/tr01-011.pdf` pp. 4–7, 10–12, 16) and independently verified by blind Pro auditor `audit-167` against `tr01-011.pdf` and `GH03` (*TCS* **303**(1):83–102, 2003; Crossref `10.1016/s0304-3975(02)00446-2`):
  - Verbatim §8 open question: *"We know even less about constant-depth $\mathcal{F}\text{-}\mathcal{NS}$. Does it simulate tree-like constant-depth $\mathcal{F}\text{-}\mathcal{PC}$?"*
  - Both Formalization A (exact binary primitive rules `(2.2)–(2.8)` of `GH03` + `Assoc-Slice`, deriving additive zero explicitly in 8 steps from `(2.4)–(2.8)`) and Formalization B (strictly alternating arbitrary-arity $\Sigma/\Pi$ trees with arbitrary-arity primitive rules) faithfully capture `TR01-011` §2.1–§2.3.

## 2. Strictly Blind Pro Mathematical Audit (`audit-167`, `#2674`)

`audit-167` audited `TARGET.md`, `PROOF.md`, and `verify.py` with zero access to `notes/*` and reported **PASS on Pass 1** with `0` blocking or mathematical defects:
- **Theorem 1 — Formalization A (§2):** Lemmas 2.1–2.2, Steps 0–3, tight height $\mathrm{ht} \le k + 4$ and alternation depth $\mathrm{adepth} \le k + 3$ at every single intermediate step, full per-line bit-size $|E_t| = O(S_F + S^2)$, and total Cook–Reckhow proof bit-size $O(S_F^2 + S_F S^2 + S^4)$ verified airtight (with only constants $0, 1$ introduced).
- **Theorem 1 — Formalization B (§3):** Lemma 3.1, Steps 0–3, zero-step `Mul`, 1-step `Add` (plus the stricter-`Factor` 3-step remark), all 14 `apply_prim_B` rule tags in Subcases I & II (including 2-step `Expand` + `Factor` sandwiches and constant-only rational tree evaluation bit-size $\le (h+2)|T|$), tight depth $\le k + 3$ ($\le k + 2$ post-expansion), and total proof bit-size $O(S_F^2 + S_F S^2 + S^3)$ over $\mathbb{Q}$ and $\mathbb{Z}_p$ verified airtight.
- **Corollary 1 (§4.1):** Reverse polynomial simulation in both Form A (depth $\le d$ flattened, $\le d+1$ binary unflattened) and Form B (depth $\le d$), size $O(S^2)$, establishing full polynomial equivalence, verified airtight.
- **Proposition 2 (§4.2):** Exact-depth-$k$ syntactic obstruction over every field $\mathbb{F}$ (including $\mathbb{Z}_2$) via $F_1 = T_1 + T_2$ (non-constant on $\{0,1\}$) and $F_2 = 1 - y F_1$ (forcing non-constant $G_1$ and $G_2 \neq 0$, hence $\mathrm{ht} \ge k+1$ even dropping $0$-terms and $\cdot 1$-factors) vs $O(2^k)$-size tree-like depth-$k$ Form B $\mathcal{F}\text{-}\mathcal{PC}$ proof verified airtight.
- **Adversarial Stress Tests (`audit-167`):** `26/26` independent scratch stress tests passed, hitting exact tight peaks (`ht = 8 = k+4`, `ad = 7 = k+3` in Form A; `ht = 6 = k+3`, post-exp `5 = k+2` in Form B) across all 14 Form B root rules, large rationals over $\mathbb{Q}$, and $\mathbb{Z}_2$.

### Minor Non-Blocking Editorial Polishes Applied Prior to Gate 5
1. `PROOF.md` L173 & L227: refined Step 1b step bound to $4L + m$ and total Form A step bound to $4L + 11m + 3\binom{L}{2} + 5N + 1$ (accounting for 1 `Zero` step per unused axiom $|L_i| = 0$).
2. `PROOF.md` L257: refined Form B zero-elimination bound to $\le 2m + 3$ steps for $m \ge 2$ ($\le 2(m-2)$ merges + 5-step elimination + up to 2 swaps).
3. `PROOF.md` L351 (Remark 2): corrected Krajíček [Kra95] citation from Theorem 4.3.11 to Lemma 4.4.8.

## 3. Independent Mechanical Verification & Gate 5 Re-Run (`task-13578`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/gh-tr01-011-cd-fns-vs-tree-fpc/verify.py` -> exit `0`, `0` warnings, `PASS` (deep alternating chains $L = 1..20$, Tseitin on odd cycles $C_3, C_5, C_7$, Subset-Sum/PHP $n = 2, 3, 4$ up to $1,298$ nodes, adversarial edge cases & 30-leaf branching trees, Prop 2 obstruction $k = 3..6$, negative soundness tests).
- **Independent from-scratch verifier (`check-109`):** `.venv/bin/python -B -W error -u targets/gh-tr01-011-cd-fns-vs-tree-fpc/notes/check-122-verify.py` -> exit `0`, `0` warnings, `ALL INDEPENDENT GATE 1 CHECKS PASSED` (distinct tuple AST, $L = 25$ chains over $\mathbb{Q}, \mathbb{Z}_2..\mathbb{Z}_7$, exact peak tightness `ht=k+4`/`ad=k+3` and `ht=k+3`/`post=k+2`, all 13 Form A & 14 Form B rules, large $\ge 60$-bit rationals, Prop 2 $k=3..6$, and `15/15` negative soundness rejections).
- **AST Purity Audit (Gate 5 `task-13578`):** `0` violations on both `verify.py` and `notes/check-122-verify.py` (pure stdlib `int`/`Fraction`/`collections`/`dataclasses` only; zero `float`, `complex`, `ast.Div`, `ast.Pow`, `pow()`, `random`, or third-party packages).
- **Directory Hygiene:** Verified `0` `.pdf`, `.tex`, `.pyc`, `__pycache__`, or scratch files under `targets/gh-tr01-011-cd-fns-vs-tree-fpc/`.

## 4. Novelty Verification (`watch-r` `#2659` & `audit-167` `#2674`)

- **Gate 3 Receipt (`notes/novelty-gate3.md`, `2026-12-11T03:40Z`, `< 1h` fresh at push):** `GH03_TCS` (`10.1016/s0304-3975(02)00446-2`, `23/23` resolved incl. `10.4230/LIPIcs.ICALP.2017.110`), `TR26-316`, `arXiv:2506.21149v3`, `HLT24`/`HLT26`, `GHT22`, `AGHT24`, `IMP20`, `Part–Thapen 21/25`, `Li–Tzameret–Wang 15/18`: **`0` collisions**.
- Independently cross-checked by `audit-167` (Grochow–Pitassi 14/18, Impagliazzo–Mouli–Pitassi 19/20, Hakoniemi–Limaye–Tzameret, Govindasamy–Hakoniemi–Tzameret, 2024–2026 algebraic proof complexity): **`0` collisions**.
