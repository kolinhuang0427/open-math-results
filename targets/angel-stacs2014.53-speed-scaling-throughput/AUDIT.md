# Blind Pro Adversarial Audit — `angel-stacs2014.53-speed-scaling-throughput`

- **Auditor:** `audit-5` (strictly blind Pass 1 + Pass 2; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the compiled LIPIcs VoR PDF `LIPIcs.STACS.2014.53.pdf`, and `arXiv:1309.1732v1` `equal_length.tex`).
- **Verdict:** **`PASS`** (Pass 2: `0` blockers, `0` nits remaining in [PROOF.md](PROOF.md); Pass-1 Blocker 1 and all 4 [PROOF.md](PROOF.md) nits verified fixed with zero regressions and [verify.py](verify.py) hash unchanged).

---

## Pass-2 Re-Audit Addendum (`PASS`)

Re-audited revised [PROOF.md](PROOF.md), [TARGET.md](TARGET.md), and untouched [verify.py](verify.py) against Pass-1 findings and the compiled LIPIcs VoR PDF:

1. **Blocker 1 (`PROOF.md:L129–130`) — RESOLVED:** Replaced the false middle expression with the exact algebraic identity $(r - t)M\Lambda + 2B_0\Lambda = (1 - \frac{2t}{n})B + (1 + \frac{2t}{n})B_0\Lambda$, explicitly noting $1 \le t \le r - 1 \implies \frac{2t}{n} = \frac{t}{r} < 1 \implies 1 + \frac{2t}{n} < 2$, yielding the strict upper bound $< (1 - \frac{2t}{n})B + 2B_0\Lambda$. Zero downstream regressions.
2. **Nit 1 (`PROOF.md:L11`) — RESOLVED:** Verbatim quote updated to `"we proved"`, matching the compiled LIPIcs VoR PDF (p. 61, §4 *Conclusion*) and [TARGET.md](TARGET.md) (`L27`) word-for-word.
3. **Nit 2 (`PROOF.md:L57`) — RESOLVED:** Section cross-reference corrected from `§4` to `§5`.
4. **Nit 3 (`PROOF.md:L127`) — RESOLVED:** Parenthetical moved after `Thus 1 \le t \le r - 1` (`"Thus $1 \le t \le r - 1$ (which is vacuous when $n = 2$, where $r = 1$)."`), cleanly separating the elimination of $t = r$ from vacuity of $1 \le t \le r - 1$.
5. **Nit 4 (`PROOF.md:L158, L167`) — RESOLVED:** Added $+\log E$ to the Section 6 denominator-clearing bit-length bound (`L158`), and clarified `L167` as *"42 instance checks for integer $\alpha \in \{2, 3, 4\}$ (36 exhaustive exact YDS runs over all subsets of size $\ge U$, plus 6 odd-sum NO instances filtered before YDS)."*
6. **Mechanized verification & hygiene re-check:**
   - [verify.py](verify.py) SHA-256 unchanged: `0327df9e3aa7211714b2ec3aada72dcd597cdc6fa7366271d16962244e0fc557` (`4909` AST nodes; `RC=0` and byte-identical output under `PYTHONHASHSEED=1` and `2`, zero warnings; no `__pycache__`). *(Note: the optional cosmetic comment/AST-tuple polish in untouched [verify.py](verify.py) from Pass-1 Nit 4 was intentionally left untouched to preserve the verified hash; independent AST inspection confirmed zero forbidden calls including `pow`/`input`/`sys.argv`.)*
   - [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md): `0` unbalanced `$`/`$$` lines, `0` internal pipeline/path leaks (excluding mandatory YAML `owner:`/`status:` metadata in [TARGET.md](TARGET.md)).

---

## Pass-1 Audit Record (Historical)

---

## 1. Primary-Source Alignment & Prior-Art Check

Checked directly against the compiled LIPIcs VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol025-stacs2014/LIPIcs.STACS.2014.53/LIPIcs.STACS.2014.53.pdf`, `686,037` bytes, SHA-256 `c9af238a1fcfc388bf4f7f4a81d4cbf65ac05a5d003ea1fa11b6fbf61c088981`) and `arXiv:1309.1732v1` (`equal_length.tex`, fetched via `tools/arxiv_fetch.py`):

- **Metadata & license:** Title (*Throughput Maximization in the Speed-Scaling Setting*), author spelling/order (*Eric Angel, Evripidis Bampis, and Vincent Chau*), venue (*STACS 2014*, LIPIcs **25**, pp. 53–62), DOI (`10.4230/LIPIcs.STACS.2014.53`), VoR PDF size/SHA-256, and `CC-BY` license on VoR PDF p. 1 all match [TARGET.md](TARGET.md).
- **Model & cited theorem alignment:**
  - Model definition (`equal_length.tex:L86–105`, VoR p. 54): exact match.
  - YDS characterization (`equal_length.tex:L198–207`, VoR p. 55 Theorem 1): exact match to Theorem 2 in [PROOF.md](PROOF.md) (`L23–28`), independently verified from first principles via local time-transfer perturbation.
  - Dynamic program complexity (VoR p. 56 Defs. 4–5 and p. 61 Theorem 14): $O(n^6 L^9 P^9)$ time, $O(n L^6 P^6)$ space, $L = d_{\max} - r_{\min}$, $P = \sum_j p_j$ — exact match.
- **Verbatim quote check:**
  - [TARGET.md](TARGET.md) (`L27`, `L31`) matches both VoR p. 61 (§4 *Conclusion*) and VoR p. 53 (Abstract) word-for-word.
  - [PROOF.md](PROOF.md) (`L11`) quotes `equal_length.tex:L1011` (`"we prove"`) while attributing it also to `VoR p. 61, §4 Conclusion`, where the compiled VoR PDF reads `"we proved"` (recorded as Nit 1 below).
- **Prior-art check:** Literature searches (2014–2026) across Angel–Bampis–Chau follow-ups (agreeable deadlines *J. Scheduling* 2016; multiprocessor *ISAAC* 2014 / *TCS* 2016; weighted equal-length `prop_np_hard` in `1309.1732v1`) surfaced no published $\mathsf{NP}$-hardness proof or polynomial-time algorithm for general unweighted $1 \mid pmtn, r_j, E \mid \sum U_j$.

---

## 2. Blocker (Must Fix Before `PASS`)

### Blocker 1 — False Algebraic Equality in Case 2 ([PROOF.md](PROOF.md), `L130`)
In Section 5 (Completeness, Case 2), [PROOF.md](PROOF.md) (`L130`) writes:
$$T - x = \sum_{i \notin S} \ell_i \le (r - t) M \Lambda + 2B_0 \Lambda = \left(1 - \frac{2t}{n}\right) B + \frac{2t}{n} B_0 \Lambda \le \left(1 - \frac{2t}{n}\right) B + 2B_0 \Lambda.$$

- **Defect:** The middle equality is **false**. Since $B = (rM + B_0)\Lambda$ and $n = 2r$, expanding the middle expression yields
  $$\left(1 - \frac{2t}{n}\right) B + \frac{2t}{n} B_0 \Lambda = (r - t) M \Lambda + \left(1 - \frac{t}{r}\right) B_0 \Lambda + \frac{t}{r} B_0 \Lambda = (r - t) M \Lambda + B_0 \Lambda,$$
  which is strictly *smaller* than $(r - t) M \Lambda + 2B_0 \Lambda$ by $B_0 \Lambda > 0$ (an unjustified downward jump inside an upper-bound chain). For example, at $r = 2, n = 4, t = 1, M = 10, B_0 = 3, \Lambda = 1$, we have $B = 23$, $(r - t)M\Lambda + 2B_0\Lambda = 16$, whereas $(1 - 2t/n)B + (2t/n)B_0\Lambda = 13$.
- **Why the theorem still holds & minimal fix:** The exact algebraic identity is
  $$(r - t) M \Lambda + 2B_0 \Lambda = \left(1 - \frac{2t}{n}\right) B + \left(1 + \frac{2t}{n}\right) B_0 \Lambda,$$
  and because $1 \le t \le r - 1$ implies $\frac{2t}{n} = \frac{t}{r} < 1$, we have $1 + \frac{2t}{n} < 2$, so the final upper bound $T - x < \left(1 - \frac{2t}{n}\right) B + 2B_0 \Lambda$ remains strictly true! Replace `+\frac{2t}{n} B_0 \Lambda` on `L130` with `+\left(1 + \frac{2t}{n}\right) B_0 \Lambda` (and note $1 + \frac{2t}{n} < 2$ for $t \le r - 1$; or note directly $(r - t)M\Lambda = (1 - \frac{2t}{n})rM\Lambda < (1 - \frac{2t}{n})B$). Also consider adding this exact Case 2 bound check to [verify.py](verify.py).

---

## 3. Line-by-Line Verification of the Remaining Proof

All remaining sections of [PROOF.md](PROOF.md) were checked from first principles and passed without mathematical errors:

- **Section 2 (`L21–37`):** Equal-Cardinality Partition reduction from standard Partition (append $r$ zeros) and handling of $B_0 = 0$ are exact.
- **Section 3 (`L41–77`):** Every parameter ($s_1 = 2^v \ge 2$, $s_1^\alpha = 2^u \ge 4$, $M, Q, \Lambda, \varepsilon, \ell_i, T, B = T/2, e_i^*, p_i^*, g = B/n, U, E^*, E_{\mathrm{budget}}$), positivity/integrality bound ($1 \le \ell_i \le p_i \le s_1 \ell_i$, $|p_i - p_i^*| \le 1$, $E^* > B > 0$), and polynomial binary-size/runtime bound ($O(n^3 B_0^2)$ values, $O(\log n + \log B_0)$ binary-search steps on $O(u(\log n + \log B_0))$-bit integers) holds for all integers $u > v \ge 1$ (even without assuming $\gcd(u, v) = 1$).
- **Section 4 (`L81–102`):** Verified MVT rounding bound $|e_i - e_i^*| \le \varepsilon$, $4(u - 1) \le 2^u$ for all $u \ge 2$ giving $c \le 1/4$, the full chain on `L91` ($\frac{M Q n v}{100 \lceil \alpha \rceil \frac{u}{v} 2^{u - v}} \ge \frac{10^4 n \lceil \alpha \rceil 2^{2u + v} v^3}{u(u - v)} \ge 10^4 n > 1$) yielding both bounds in `L93`, $s_i^\alpha > \frac{9}{10} s_1^\alpha$, and all global auxiliary bounds (`L99–102`).
- **Section 5 (`L104–149`):**
  - *Soundness (`L106–115`):* Exact; total energy $\le E^* + r\varepsilon \le E_{\mathrm{budget}}$.
  - *Completeness setup & Case 1 (`L117–125`):* Common global speed $s_m$ from Theorem 2(1),(4), no idle time on $(0, T]$ from Theorem 2(2), and $E(O) - E^* > (\frac{2}{5} s_1^\alpha - \frac{1}{2})T \ge \frac{11}{10} T > n\varepsilon + 1$ are airtight.
  - *Completeness Case 2 (`L127–139`):* Apart from Blocker 1 (`L130`), all downstream steps (`L132–139`: $P_G' - (T - x) > 0$, $E_G' > P_G'$, $B/n \le \frac{3}{5} M\Lambda$, $(u - v)B_0 Q n < \frac{1}{100} M\Lambda$, $E(O) - E^* > 199 n\varepsilon > n\varepsilon + 1$) are exact.
  - *Completeness Case 3 (`L140–149`):* Exact identity $\sum_{i \in S} e_i^* + B = E^* - (\alpha - 1)\delta$, $|w| \le \frac{1}{100\alpha}$, Lagrange remainder $f(w) \ge \frac{1}{4}\alpha(\alpha - 1)w^2$ via $(1 - w)^{-(\alpha + 1)} \ge e^{-0.02} > \frac{1}{2}$, and $B \cdot f(w) \ge 25 n u s_1^\alpha \ge 25 n v \varepsilon \ge 25 n \varepsilon$ giving $E(O) - E^* \ge 24 n\varepsilon > n\varepsilon + 1$ are airtight.
- **Section 6 (`L153–161`):** Exact YDS polynomial-time verification and denominator-clearing certificate for fixed integer $\alpha \ge 2$ (with honest `PosSLP` / sum-of-radicals boundary for non-integer rational $\alpha = u/v$, $v \ge 2$).
- **Side remarks checked:** Irrational polynomial-time computable $\alpha > 1$ remark (`L17`) and distinct global-job perturbation remark (`L57`) are mathematically sound ($O(n^2) \ll M\Lambda$ in Case 2; see Nit 2 for the section cross-reference typo in `L57`).

---

## 4. Verification Script & Hygiene Audit

- **Execution:** Ran `.venv/bin/python -u -B -W error targets/angel-stacs2014.53-speed-scaling-throughput/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`. Both runs exited `RC=0` with zero warnings and byte-identical output:
  - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=4909`
  - `SUITE1_ANALYTIC=PASS alphas=8 checks=24 all_N1_taylor=OK`
  - `SUITE2_YDS_EXACT=PASS runs=42 min_no_floor_ratio=177`
  - `SUITE3_DISTINCT_G=PASS runs=4 min_no_floor_ratio=187`
  - `ALL_CHECKS_PASSED`
- **Hashes & hygiene:** SHA-256 `0327df9e3aa7211714b2ec3aada72dcd597cdc6fa7366271d16962244e0fc557` (prefix `0327df9e`) and AST node count `4909` match [TARGET.md](TARGET.md) (`L57`). Pure integer `+`, `-`, `*` arithmetic with exact reduced `(num, den)` rationals, imports strictly `ast`/`signal`/`sys`, `signal.alarm(30)`, zero `float`/`complex`/`/`/`**`/`pow`/`input`/`sys.argv`, no `__pycache__`, zero pipeline/path leaks and zero unbalanced `$`/`$$` lines in [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md).
- **Honesty & independent stress tests:** `yds_exact_energy` (`verify.py:L372–414`) is a genuine, non-tautological exact YDS implementation. Independently verified non-coprime and extreme rational exponents ($\alpha \in \{4/2, 6/4, 100/1, 101/100\}$) and exhaustive $n = 6$ ($299$-subset) YDS runs on `[0, 0, 0, 1, 1, 4]` (NO, `min_no_floor_ratio=191`), `[1, 2, 3, 4, 5, 5]` (YES, `min_no_floor_ratio=191`), and `[0, 2]` (NO, `min_no_floor_ratio=177`).

---

## 5. Minor Non-Blocking Nits (Recommended to Clean Up During Revision)

1. **[PROOF.md](PROOF.md) (`L9–11`, verbatim VoR wording):** Uses `"we prove"` from `equal_length.tex:L1011`, whereas the compiled LIPIcs VoR PDF (p. 61, §4 *Conclusion*) reads `"we proved"`. Align to the VoR wording (`"we proved"`), matching [TARGET.md](TARGET.md) (`L27`).
2. **[PROOF.md](PROOF.md) (`L57`, section cross-reference):** Writes *"Note that the proof in §4 treats identical $g$ directly"*, whereas Case 2 and the proof of correctness are in **§5** (`L104–149`). Change `§4` to `§5`.
3. **[PROOF.md](PROOF.md) (`L127`, $n = 2$ vacuity phrasing):** The parenthetical *"(This case is vacuous when $n = 2$, where $r = 1$.)"* precedes the elimination of $t = r$. Technically $t = 1 = r$ is part of Case 2 and is ruled out by the next sentence; move/rephrase to clarify that the remaining range $1 \le t \le r - 1$ is vacuous when $n = 2, r = 1$.
4. **[PROOF.md](PROOF.md) (`L167`) & [verify.py](verify.py) (`L10, L20, L56, L482–506`):**
   - [PROOF.md](PROOF.md) (`L167`) calls Suite 2 *"42 exact YDS runs over all subsets of size $\ge U$"*; 36 of the 42 calls execute exhaustive YDS over all subsets of size $\ge U$, while 6 (`[1,2,3,5]` and `[1,2,4,8]` across $\alpha \in \{2, 3, 4\}$) are odd-sum NO instances that return `"ODD_NO"` before calling `yds_exact_energy`.
   - In [verify.py](verify.py), `ast_self_audit()` (`L56`) can also include `"pow"` and `"input"` in its forbidden-call tuple (neither is called anywhere), and internal note labels `N1`/`N2` in comments/docstrings (`L10, L20, L325, L513`) can be replaced with descriptive text; also in [PROOF.md](PROOF.md) (`L158`), bit-length for clearing denominators against arbitrary binary $E$ is $O(\log E + N\alpha\log(d_{\max} - r_{\min}) + \alpha\log(\sum_j p_j))$ (still polynomial in input size).
