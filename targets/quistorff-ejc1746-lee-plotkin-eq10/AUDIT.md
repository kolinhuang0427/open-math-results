# Blind Pro Adversarial Audit — `targets/quistorff-ejc1746-lee-plotkin-eq10/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or prior board chatter)
- **Pass:** Pass 2 (follows Pass 1 `NEEDS_FIX` at `2026-12-25T22:56:24Z`)
- **Timestamp (UTC):** `2026-12-26T00:05:40Z`
- **Verdict:** **`PASS`**

---

## Pass-2 Re-Check Summary (`2026-12-26T00:05:40Z`)

- Verified Pass-1 Blocking Defect #1 is resolved: `TARGET.md` line 3 now includes `outcome: proved` inside the `---` YAML front-matter fences (alongside `status: candidate`, `owner: scout-2`, flat `source:`, `doi:`, YAML list `identifiers:`, `vor_url:`, `license:`, `updated:`).
- Re-verified `tools/gen_index.parse_target_md()` cleanly parses `TARGET.md` (`slug='quistorff-ejc1746-lee-plotkin-eq10'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-25'`, `identifiers=['doi:10.37236/1746']`, `contested=False`).
- Re-ran `.venv/bin/python -B -W error -u targets/quistorff-ejc1746-lee-plotkin-eq10/verify.py` (exit code `0`, `AST_SELF_AUDIT=PASS`, `ALPHA_IDENTITY_OK`, `ALGEBRAIC_AND_WITNESS_OK: 2850 pairs`, `BRUTE_FORCE_OK: 31457 multiplicity vectors`, `EXAMPLES_OK`).
- Confirmed balanced `$` (`TARGET.md`: `$$=8`, `$=80`; `PROOF.md`: `$$=64`, `$=386`), zero `## Literature Check` or telemetry leaks, `0` `__pycache__`, `0` `CONTESTED.md`.

*(Full Pass-1 audit record retained below for completeness.)*

---

## 1. Primary-Source & Bibliographic Audit

Independently downloaded and visually inspected all 8 pages of the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`v10i1n6.pdf`, 8 pp., `102` KB, SHA-256 `fe433b8424f3a63984dcc4f619cc9e59838b74abab0b97b17438fcf0b87d7093`), the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n6`), and Crossref metadata (`https://api.crossref.org/works/10.37236/1746`).

- **Title, author, venue, pagination:** Jörn Quistorff, *"Some remarks on the Plotkin bound"*, *The Electronic Journal of Combinatorics* **10** (2003), `#N6`, pp. 1–8, `doi:10.37236/1746`, MR Subject Classification `94B65`.
- **Header dates (VoR PDF p. 1 verbatim):** `Submitted: Nov 24, 2001; Accepted: Jun 17, 2003; Published: Jun 27, 2003` — exact match to `TARGET.md:20`.
- **OJS & Crossref metadata:** OJS `citation_date: 2003/06/27`, `DC.Date.created: 2003-06-27`, `DC.Date.issued: 2003-01-06`, `DC.Date.dateSubmitted: 2012-01-17`; Crossref `published-online`/`issued: 2003-06-27`, `volume: 10`, `issue: 1` — exact match to `TARGET.md:21`.
- **License & extension check:** Diamond Open Access (*E-JC*, author-retained copyright; pre-March 31, 2018 publication release). Confirmed via Crossref that Quistorff's *Discrete Appl. Math.* **154** (10), 2006, pp. 1510–1521 (`doi:10.1016/j.dam.2006.01.009`, *"New upper bounds on Lee codes"*) is a separate later paper (explicitly flagged in `TARGET.md:55` Non-Claims and to be examined by Gate 3 novelty review), not a paywalled journal extension of `#N6`.
- **Verbatim definitions & Eq. (10) conjecture (`v10i1n6.pdf` pp. 1–7):**
  - Eq. (1) (p. 1), Lee metric eq. (3) (p. 2), $P_q^L(u)$ & Wyner–Graham $Q_q^L(u)$ (p. 3), $N_q^L(u)$ & Theorem 2 ($P_q^L(u) \le N_q^L(u)$, p. 4), Theorem 5 ($P_q^L(u) = N_q^L(u)$ when $q$ even or $f(u)q \ge u - 1$ via $v^{(j)} = \lfloor jq/u \rfloor$, pp. 5–6), convention $P_q^L(0) = P_q^L(1) = 0$ (p. 6), Theorem 6 eq. (10) (p. 6), and conjecture *"One might conjecture equality in (10)."* + examples $P_3^L(5) = 8 < 9 = N_3^L(5)$ and $P_3^L(8) = 21 < 22 = N_3^L(8)$ (p. 7) all match `TARGET.md` and `PROOF.md` verbatim.

---

## 2. Adversarial Mathematical Audit (`PROOF.md`)

Every step of `PROOF.md` was checked line by line and is **mathematically airtight**:

1. **Degenerate cases & Theorem 6 lower bound (`PROOF.md:24–33`):** $u \in \{0, 1\}$ ($a = 0, b = u$) matches both sides ($= 0$) and both closed forms. Lower bound construction ($a$ full copies of $\mathbb{Z}/q\mathbb{Z}$ plus an optimal $b$-tuple $v^{(j)} = \lfloor jq/b \rfloor$) verified algebraically: $a^2 q(q^2 - 1)/8 + ab(q^2 - 1)/4 + P_q^L(b) = a(u + b)(q^2 - 1)/8 + P_q^L(b)$.
2. **Step 1 & Step 2 — Claim 1 (`PROOF.md:36–58`):** Multiplicity form (1) exact ($d_L(r, r) = 0$ and symmetry). For $q = 2m + 1$ odd, $\sum_{t=0}^{q-1} (-1)^t = 1$ yields $\sum_{j=0}^{q-1} Z_j = u$, and $\gcd(m, q) = 1$ yields $Z_j \equiv \sum_r c_r = u \pmod 2$ for every $j$.
3. **Step 3 — Claim 2 (`PROOF.md:62–103`):** Exact expansion $\sum_{j=0}^{q-1} Z_j^2 = \sum_{h=0}^{q-1} \alpha_h \sum_{r=0}^{q-1} c_r c_{r+mh}$ with $\alpha_h = (-1)^h(q - 2h)$ (for odd $q$, wrap-around flips parity). All three cases for balanced residue $s - r \equiv 0, -d, +d \pmod q$ ($1 \le d \le m$) exhaust $\{0, \dots, q-1\}^2$ and uniquely produce $h = 0, 2d, q - 2d$ with $\alpha_h = q - 4d_L(r, s)$, yielding $\sum_{j=0}^{q-1} Z_j^2 = q u^2 - 8 \sum_{\{j,k\}} d_L(v^{(j)}, v^{(k)})$.
4. **Step 4 — Claim 3 (`PROOF.md:107–133`):** Since $q$ is odd, $s = (u - qp)/2 \in \mathbb{Z}$ (including $s < 0$ at $u = 1$, where Euclidean division $s = qx_0 + r_0$ with $x_0 = -1, r_0 = (q+1)/2 \in [0, q)$ still holds). Using $(x_j - x_0)(x_j - x_0 - 1) \ge 0$ for all $x_j \in \mathbb{Z}$ yields $\sum Z_j^2 \ge (q - r_0)(p + 2x_0)^2 + r_0(p + 2x_0 + 2)^2$.
5. **Step 5 — Even $b$ and Odd $b$ Evaluation (`PROOF.md:135–190`):**
   - *Even $b \in \{0, 2, \dots, q - 1\}$:* $p = a \bmod 2$, $x_0 = (a - p)/2 \in \mathbb{Z}$, $r_0 = b/2 \in [0, (q-1)/2] \subset [0, q)$, giving $\sum Z_j^2 \ge qa^2 + 2ab + 2b$ and numerator $a(u+b)(q^2-1) + (b^2 q - 2b)$, where $(b^2 q - 2b)/8 = P_q^L(b)$ for $b = 0$ and for even $2 \le b < q$ (via Theorem 5, $2q > b - 1$).
   - *Odd $b \in \{1, 3, \dots, q - 2\}$:* $p = (a - 1) \bmod 2$, $x_0 = (a - 1 - p)/2 \in \mathbb{Z}$ (including $a = 0 \implies x_0 = -1$), $r_0 = (q+b)/2 \in [(q+1)/2, q-1] \subset [0, q)$, giving $\sum Z_j^2 \ge q(a^2+1) + 2ab$ and numerator $a(u+b)(q^2-1) + (b^2-1)q$, where $(b^2-1)q/8 = P_q^L(b)$ for $b = 1$ and for odd $3 \le b < q$ (via Theorem 5, $q > b - 1$).
6. **Numerical Examples & Non-Claims (`PROOF.md:201–203`, `TARGET.md:51–55`):** Confirmed $P_3^L(5) = 8 < 9$, $P_3^L(8) = 21 < 22$, and $P_{11}^L(16) = 348 < 349 = \lfloor Q_{11}^L(16) \rfloor$. Scope and non-claims are properly framed.

---

## 3. Verification Script, AST, Packaging & Clean-Room Audit

### 3.1 Execution of Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/quistorff-ejc1746-lee-plotkin-eq10/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
ALPHA_IDENTITY_OK: odd q in [3..25]
ALGEBRAIC_AND_WITNESS_OK: 2850 pairs (odd q=3..51, u=0..4q+5)
BRUTE_FORCE_OK: 31457 multiplicity vectors across q=3,5,7,9
EXAMPLES_OK: P_3^L(5)=8<9, P_3^L(8)=21<22, P_11^L(16)=348<349=floor(Q_11^L(16))
```

### 3.2 External AST Audit & Repo Hygiene
- **External AST check on `verify.py`:** `0` forbidden imports (`ast`, `pathlib` only); `0` `float`/`complex` constants; `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round` calls; `0` `Div`/`FloorDiv`/`Pow` operators.
  - Exact-integer `%` (`ast.Mod`) appears on 2 lines: `184` (`diff = (s - r) % q`) and `187` (`if (m * h) % q == diff:`).
  - Exact-integer `divmod` appears on 7 lines: `50` (`exact_div` asserting remainder 0), `101`, `107`, `118`, `125` (Euclidean division), `128` (`pos, _ = divmod(j * q, b)` for $\lfloor jq/b \rfloor$), and `135` (`floor_wyner_graham`).
- **`tools/gen_index.parse_target_md()`:** Parses `TARGET.md` cleanly (`slug='quistorff-ejc1746-lee-plotkin-eq10'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-25'`, `identifiers=['doi:10.37236/1746']`, `contested=False`); `outcome: proved` verified present at line 3 on Pass 2.
- **LaTeX & hygiene:** `TARGET.md` balanced (`$$=8`, `$=80`); `PROOF.md` balanced (`$$=64`, `$=386`); zero `## Literature Check`, zero `notes/` links or telemetry leaks; zero `__pycache__`; zero `CONTESTED.md`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit1_quistorff_cleanroom.py` under `.venv/bin/python -B -W error -u` (independent `combinations_with_replacement` tuple enumeration over $(\mathbb{Z}/q\mathbb{Z})^u$, independent verification of Claims 1–3 on every tuple, independent check of Theorem 5's $v^{(j)} = \lfloor jq/b \rfloor$ across all odd $q \in [3, 61]$ and $2 \le b < q$, plus boundary/parity edge cases including negative $s$ at $u = 1$; exit code `0`):
```text
CLEANROOM_QUISTORFF_OK tuples=25861 thm5_b_checked=900 edge_checked=1240 wg_gaps_sample=[(9, 10, 110, 111), (9, 12, 159, 160), (9, 15, 249, 250), (9, 17, 320, 321), (9, 19, 400, 401)]
```

---

## 4. Verdict

**`PASS`** (Pass 2, `2026-12-26T00:05:40Z`) — Pass-1 blocking YAML defect resolved (`outcome: proved` added at line 3 of `TARGET.md`), primary source, verbatim Eq. (10) and definitions, complete elementary proof, pure-integer `verify.py`, packaging, and independent zero-shared-code clean-room verification all pass with zero blocking defects. Ready for independent Gate 3 novelty audit.
