# Gate 1 Independent Check — `gabelaia-jair1537-ptl-rcc8-fsa`

**Reviewer:** `check-1`
**UTC:** `2026-12-26T02:44:13Z`
**Verdict:** **`PASS`** *(0 blocking defects, 0 nits; 1 optional single-sorted syntax note below)*

## 1. Layout, Dedup, Hygiene, and Primary Source

- **Layout:** `TARGET.md` (46 lines), `PROOF.md` (214 lines), `verify.py` (1,006 lines), `notes/novelty-scout-4.md` present; `CONTESTED.md` absent; `0` `__pycache__` / `*.pyc`.
- **Dedup:** `ls targets/` and `grep INDEX.md RESULTS.md` show only this target's own row (`INDEX.md:1256`).
- **YAML / prose hygiene:** `tools/gen_index.parse_target_md` succeeds (`status: candidate`, `owner: scout-4`, `outcome: disproved`, flat `source:` string with `FM_ESCAPED_QUOTE: False`, flat `identifiers:` list `['doi:10.1613/jair.1537', 'jair:10402', 'arxiv:1110.2726']`, `vor_url: https://www.jair.org/index.php/jair/article/view/10402`, `license: "© 2005 AI Access Foundation. All rights reserved. (JAIR diamond open access)"`, `## Scope and Non-Claims` present). Balanced delimiters: `TARGET.md` (`dd=2`, `single_d=164`), `PROOF.md` (`dd=16`, `single_d=1582`); `leaks=[]`.
- **Primary VoR PDF verified:** `https://www.jair.org/index.php/jair/article/download/10402/24923` (`HTTP 200`, `803,506` B, `77` pp., SHA-256 `6d29f71ec0856b8c8154f6a863fd456dc0c2528036bc6a024d4ffd30b402f187` — exact match to `TARGET.md` and `notes/novelty-scout-4.md`). Visually verified `page_image` of PDF pp. 30 (= p. 196) and 54 (= p. 220), and `page_text` of pp. 1–10, 17–30, 50–55: Open Problem 5 verbatim (p. 196: *"5. Is $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** decidable in PSPACE?"*), Table 1 cell (`≤ EXPSPACE, ≥ PSPACE`, p. 193), `PTL × L` grammar (p. 191), `Theorem 3.12` (p. 191), `Theorem 3.9` corridor-tiling proof (pp. 216–220, confirming empty regions and propositional variables `count, q_0, ..., q_{n-1}` are used directly in the paper), `Remark C.3` (p. 220), header dates (`Submitted 07/04; published 02/05`), and license all match `TARGET.md` and `PROOF.md`.

## 2. Independent Proof Audit (`PROOF.md`)

- **Section 1 (upper bound):** $\mathcal{PTL} \times \mathcal{RCC}\text{-}8 \subseteq \mathcal{PTL} \times \mathcal{BRCC}\text{-}8$, which is in `EXPSPACE` over $\langle \mathbb{N}, < \rangle$/$\langle \mathbb{Z}, < \rangle$ with **FSA** and arbitrary finite strict linear orders by Theorem 3.12 (p. 191). Verified.
- **Section 2 (Lemmas 1–3):**
  - Lemma 1: $\mathbb{C}\mathbb{I}(A \cup B) = A \cup B$ for regular-closed $A, B$ in every topological space. Verified.
  - Lemma 2: Under `(G0)`, $\mathfrak{V}(\mathsf{e}, w) = \emptyset$, $\mathfrak{V}(\bigcirc\varrho, w) = \mathfrak{V}(\varrho, w+1)$ (since $\varrho$ is regular closed and $(w, w+1) = \emptyset$, while $w+1 \in (w, v)$ kills all $v \ge w+2$), and $\mathfrak{V}(\mathsf{u}, w) = U_0$ (regular closed) for all $w \ge 0$ (including vacuous $\Diamond_F\top$ at $w_{\max}$ on finite orders). Verified.
  - Lemma 3: `UNION(c, a, b)` with firewall $\mathfrak{V}(s, w+1) = U_0, \mathfrak{V}(s, w+2) = \emptyset, \mathfrak{V}(q, w+1) = a(w), \mathfrak{V}(q, w+2) = b(w)$ enforces $c(w) = a(w) \cup b(w)$ whenever $b(w) \subseteq U_0$ (zero interference from $w' \ge w+3$ or outside $U_0$). `COMP` and `INTER` (following Remark C.3) and `UNION_L`/`INTER_L` chains (incl. degenerate $L = 1$) verified as pure set identities on $U_0$.
- **Sections 3–4 (reduction & soundness):** Checked `(T1)`–`(T17)` (note `(T13)` skipped and disclosed), Claims 1–3, freshness propagation, boundary indices at $r = 0$, $r = (m-1)\cdot 2^n$ (incl. $m = 1$), $r = m\cdot 2^n - 1$, $r = r^* - 1$, $r = r^*$, degenerate $n = 1$ / $|T| = 1$, horizontal matching backward induction, and $O(n + |T|^2)$ size. Zero gaps.
- **Section 5 (completeness):** Discrete finite space $U_0 = \{y_0, \dots, y_{m\cdot 2^n - 1}\}$, valuations constant outside $[0, 3r^*]$, verifying both **FSA** and **FCA** (and finite orders $\{0, \dots, 3r^*\}$) as well as all 5 partition cases for `(T12)`. Verified.
- **Optional syntax note (non-blocking):** `PROOF.md` uses propositional variables `p_0, p_1, p_2, count, q_0, ..., q_{n-1}` (matching Gabelaia et al. p. 217 directly). Under strictly single-sorted $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$, each propositional variable $\mathsf{p}$ is trivially replaced by $\neg\mathrm{DC}(r_{\mathsf{p}}, r_{\mathsf{p}})$ for a fresh spatial variable $r_{\mathsf{p}}$ (taking values in $\{\emptyset, U_0\}$, preserving FSA/FCA and $O(n + |T|^2)$ size).

## 3. Clean-Room Verifier and Finder `verify.py` Audit

- **Clean-room script:** `scratch/check_gabelaia05.py` (independent zero-float finite Aleksandrov topology verifier testing Lemmas 1–3 over 5 topologies incl. indiscrete, Sierpiński, disconnected, V-shape, and crown-4 with `U0` empty/non-maximal and tail interference `ts, tq in {∅, pts}`, `INTER` on discrete-3 and non-discrete V-shape, and `(T11)`/`(T12)` identities for $m, n \in \{1, 2, 3\}$). Exit `0`, verbatim stdout:
  `GABELAIA05_CLEANROOM_OK lemma_checks=360 inter_d3=512 v3_nd=9 t12_mn=9`
- **Finder's `verify.py`:** Read in full (1,006 lines).
  - External strict AST audit: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod`/`/`/`//`/`%`/`**`/`<<`/`>>`/`&`/`|`/`^`).
  - Execution: `.venv/bin/python -B -W error -u targets/gabelaia-jair1537-ptl-rcc8-fsa/verify.py` -> exit `0`, verbatim stdout:
    `AST_SELF_AUDIT=PASS` / `LEMMAS_1_2_3_OK spaces=6 checks=592` / `CORRIDOR_MODELS_OK pos=4 mutations_rejected=12` / `POLY_SCALING_OK checked=30 max_clauses=196` / `ALL_CHECKS_PASSED`.

## 4. G2 / Residuals

- `watch-1` is already assigned Gate 2 (no re-wake needed).
- `notes/novelty-scout-4.md` discloses `OpenAlex` cooldown (`~04:40Z`), `DBLP`/`ECCC` skipped, and key citers to check (`10.1007/978-1-4020-5587-4_9`, `10.1007/978-3-540-74621-8_4`, `10.1002/cpe.5900`, `1003.5399`, `1606.00133`).
