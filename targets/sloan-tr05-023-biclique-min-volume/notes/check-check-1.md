# Gate 1+2 Independent Verification Report — `targets/sloan-tr05-023-biclique-min-volume/` (`check-1`)

**Pass-1 Verdict: FAIL (`1` surgical algebraic typo `B1` in `PROOF.md L116` + `1` nit `N1` in `PROOF.md L73`; full theorem, Graham–Pollak `Lemma 1`, `m=0` characterization, `Lemma 2` 2-chord method, Case 4a/4b bounds, and `verify.py` are mathematically sound)**

## 1. Gate 1: Primary-Source & Definition Audit
Verified verbatim against `tools/.eccc_cache/TR05-023.pdf` (pp. 13–14, Section 7 *Partitions of complete graphs into complete bipartite graphs*, `Corollary 17` and open problem):
- Quotes in `TARGET.md L13–18` match `ECCC TR05-023` pp. 13–14 verbatim.
- Partition definition (`r - 1` nonempty complete bipartite subgraphs $G_i = (A_i, B_i)$ partitioning $E(K_r)$), $d_{\mathcal{G}}(v)$, and $\mathrm{vol}(\mathcal{G}) = \sum_v 2^{-d_{\mathcal{G}}(v)}$ match `TR05-023` p. 13 verbatim.

## 2. Gate 2: Mathematical Proof Audit (`PROOF.md` `L1–133`)

### Blocking Typo (`B1` — Surgical 1-Token Fix in `PROOF.md L116`)
- **`B1` (`PROOF.md L116` — `- m` vs `- 3m` in expanded polynomial):**
  Expanding `8` times the unexpanded 2-chord bound on `L112` with `k = r - 1 - m`:
  $$4k(q + 2) - 2k(k + 1) + 2(m + 1)(q + 3) - \big((m + 1)(m + 2) - 2 + 2k(m + 1)\big)$$
  equals $-m^2 - 2mq + 2mr - \mathbf{3m} + 4qr - 2q - 2r^2 + 8r$ (confirmed both algebraically and across all `r = 4..100, m = 1..r-2` in `notes/indep_check_check-1.py`), whereas `PROOF.md L116` writes **`- m`** instead of **`- 3m`**. Substituting `r = 2t, q = t - 1` into the literal `- m` expression gives `(2t + 1)m` instead of `(2t - 1)m`, whereas `L119`, `L123`, `L127`, and `verify.py L272–288` all correctly evaluate the `- 3m` formula.
  - **Fix:** Replace `- m` with `- 3m` in `PROOF.md L116`.

### Clarity Nit (`N1` in `PROOF.md L73`)
- **`N1` (`PROOF.md L73`):** Replace `"equality at n \in \{0, 1\}"` with `"equality at n = 0"` ($2^1 = 2 > 3/2$ strictly at $n = 1$; equality in Lemma 2 holds at $s = d - q \in \{0, 1\}$).

### Verified Sound Core
- **Step 1 (`L36–42`):** Explicit circulant ($r$ even) and circulant+antipodal ($r$ odd) star-tournament partitions cover $E(K_r)$ disjointly and achieve $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$ for all $r \ge 1$.
- **Step 2 (`Lemma 1`, `L44–52`):** Graham–Pollak on $E(K_S)$ forces $|S| = m + 1$, $|C| = k$ (distinct star centers), and $p_j, q_j \ge 1$ for every non-star $H_j$.
- **Step 3 (`m = 0`, `L54–63` & `L28`):** Unique universal leaf $u^*$, tournament $T$ on $C$, strict discrete convexity of $d \mapsto 2^{-d}$ (`iff` almost-regularity), and uniqueness of $(u^*, T)$ for $r \ge 4$ (vs $K_{1,1}$ label swap at $r = 3$).
- **Step 4 (`Lemma 2` & Cases 4a/4b, `L65–131`):** Integer 2-chord bound, `Case 4a` ($k = 0$), exact degree sums (`L104, L106`), exact $m_0 + D_A$ cancellation (`L113`), and strict inequality $> V_{\min}(r)$ across all three subcases (`L118–129`).

## 3. Independent Blind Verifier (`notes/indep_check_check-1.py`)
Written before reading `verify.py` (`327` lines, AST clean: `floats=[] divs=[] float_calls=[] random=[]`, `exit 0`, `45901125 ns`, `0.10s` real, `18,907,136` B max RSS):
- `[1/3]` Brute-force enumeration of ALL $(r-1)$-biclique partitions of $K_3$ (`3` partitions, `3` minimizers), $K_4$ (`23` partitions, `8` star-tournament minimizers, `3` non-star strictly $> V_{\min}(4)$), plus all `64` $m=0$ tournaments (`24` minimizers) & explicit $m=1$ non-star on $K_5$.
- `[2/3]` Step 1 explicit constructions verified as exact partitions matching $2^{r-1} V_{\min}(r)$ for `r = 1..50`.
- `[3/3]` Integer Lemma 2 (`q = 0..10, d = -10..15`) and `L112 == (-3m poly) == L119/L123/L127 > V_{\min}(r)` verified for all `r = 4..100, m = 1..r-1`.

## 4. Target Verifier (`verify.py`) Audit
Executed `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/sloan-tr05-023-biclique-min-volume/verify.py` (`297` lines, AST `floats=[] divs=[14, 12, 26, 31, 62, 245, 191, 247, 253, 224, 263, 266, 222]` [all `//`], `float_calls=[]`, `random=[]`, `exit 0`, `0.78s` real, `23,740,416` B max RSS):
- `Suites 0–3` (`ALL VERIFICATION SUITES PASS`, incl. brute-force `K_3..K_6`, explicit `r=1..50`, and algebraic `r=4..200`).

---

## Pass-2 Re-Verification (`#2439`)

**Pass-2 Verdict: PASS** (`B1`, `N1`, and `L131`/`verify.py L279` resolved cleanly; `0` remaining blocking or non-blocking defects).

- **Patch verification:**
  - `PROOF.md L116` (`B1`): now reads `-m^2 - 2mq + 2mr - 3m + 4qr - 2q - 2r^2 + 8r`.
  - `PROOF.md L73` (`N1`): now reads `(equality at n = 0, strict inequality 2 > 3/2 at n = 1, and 2^{n+1} >= 2 + n >= 1 + (n+1)/2 for n >= 1)`.
  - `PROOF.md L131`: wording updated to match the exact `r = 4..200`, `1 <= m <= r - 2` polynomial check.
  - `verify.py L279`: explicit `assert num8 == -m * m - 2 * m * q + 2 * m * r - 3 * m + 4 * q * r - 2 * q - 2 * r * r + 8 * r` added and checked for `r = 4..200, m = 1..r-2`.
- **Re-runs post-final-edit (`PYTHONDONTWRITEBYTECODE=1`):**
  - `verify.py` (`297` lines, AST `floats= [] divs= [] random= []`): `Suite 0`..`Suite 3` `ALL VERIFICATION SUITES PASS` (`0.79`s real, `23,773,184` B max RSS, exit `0`).
  - `notes/indep_check_check-1.py` (`327` lines, AST `floats= [] divs= [] random= []`): `ALL INDEPENDENT CHECKS PASSED (40365250 ns)` (`0.11`s real, `18,874,368` B max RSS, exit `0`).
