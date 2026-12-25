# Blind Independent Audit — `milson-ejc1498-conj6-1-simplex-distinct`

**Verdict:** `PASS` (Pass 1)
**Timestamp (UTC):** `2026-12-25T22:44:25Z`
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *E-JC* VoR PDF, OJS/Crossref/arXiv metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/gate board posts were not read)
**Target:** `targets/milson-ejc1498-conj6-1-simplex-distinct/` (`owner: scout-2`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Electronic Journal of Combinatorics* Version of Record PDF (downloaded from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r20/pdf`, 14 pages, `159K`, SHA-256 `b1ceca8fbf5af5acc269aebb4e7af07a06c2ae4e722293c8f6a1918a39f88a1d`), the *E-JC* OJS landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r20`, Crossref API (`10.37236/1498`), and arXiv `math/0003126v1`:

- **Citation & dates:** R. Milson, *"Composition sum identities related to the distribution of coordinate values in a discrete simplex."*, *The Electronic Journal of Combinatorics* **7** (2000), `#R20`, pp. 1–14, `doi:10.37236/1498` (preprint `arXiv:math/0003126v1`, `journal_ref: Electronic J. Combinatorics, 7 (2000), #R20`). PDF p. 1 records `Submitted: March 27, 2000; Accepted: April 13, 2000`; OJS metadata records `citation_date: 2000/04/13`, `DC.Date.created: 2000-04-13`, `DC.Date.issued: 2000-01-01`, `DC.Date.dateSubmitted: 2012-01-17`; Crossref records `issued: 2000-04-13`. Exact match in `TARGET.md`.
- **License & zero paywalled journal extension:** *E-JC* is a peer-reviewed Diamond OA journal (pre-2018 author-retained copyright). Crossref title search confirms `10.37236/1498` is the sole published VoR with no paywalled journal extension.
- **Verbatim statement & definitions (PDF pp. 2, 12–13):**
  - Section 6 (p. 13) Conjecture 6.1 quote in `TARGET.md` L32 matches the compiled VoR PDF character-for-character.
  - The discrete order simplex $S^N(n) = \{(x_1, \dots, x_N) \in \mathbb{N}^N : 0 \le x_1 < \dots < x_N \le n\}$ with $\mathbb{N} = \{0, 1, 2, \dots\}$ and $1$-indexed coordinates $x_1, \dots, x_N$ matches PDF p. 2 ($S^3(n)$) and p. 12 ($S^5(n)$, where the fiber size for $x_3 = j + 1$ is $\binom{j+1}{2}\binom{n - j - 1}{2}$).
  - Parameter range: $1 \le d < N/2$ strictly strengthens $d < N/2 - 1$ for all $N > 2$ (and is sharp, since at $d = N/2$ for even $N$ the reversal $x_i \mapsto n - x_{N+1-i}$ gives $e_l(m_d) = e_l(m_{d+1})$).
  - Scope honesty: `TARGET.md` transparently notes that the proof settles Conjecture 6.1 for $2 \le l \le l_0(N, d, n)$ with $l_0(N, d, n) \ge 2$ for every $n \ge N$ and $l_0(N, d, n) = \Theta_{N, d}(\sqrt{n}) \to \infty$ as $n \to \infty$ (covering both the literal quantifier for fixed $(N, d, n)$ and the fixed-$l$, large-$n$ reading), while explicitly not claiming the stronger global inequality for all $2 \le l \le n - N + 2$, the sparse-coordinate remark on p. 13, or the bijective Theorem 5.1 question on p. 14.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every step, identity, inequality, and boundary case ($N = 3$, $d = 1$ / $a = 0$, $n = N$ / $k = 1$, $l = 2, 3, 4$, and $n \ge 2N - 1$) was verified line by line:

1. **Multiplicity & elementary symmetric polynomial reduction (pp. 1–2):**
   - For $0 \le i \le k = n - N + 1$, $m_d(i) = \binom{d-1+i}{d-1}\binom{k+N-d-i}{N-d}$ matches both $S^3(n)$ (VoR p. 2) and $S^5(n)$ (VoR p. 12) and direct tuple enumeration. $e_1(m_d) = \binom{n+1}{N}$ is independent of $d$; $a = d - 1 \ge 0$, $b = N - d$, $a + b = N - 1$, $b - 1 - a = N - 2d \ge 1 \implies 0 \le a \le b - 2$. Airtight.
2. **Step 1 (Lemma 1 & Eq. (1)):**
   - Extension of $\sum_{j=0}^{\min(m,i)}$ to $j = 0..m$ adds only $0$ terms since $0 \le i + 2m - j < 2m$ when $i < j \le m$.
   - Both Chu–Vandermonde steps, the multinomial identity $\binom{m}{m-j}\binom{m-j}{r} = \binom{m}{r}\binom{m-r}{m-r-j}$, and $\binom{i+m}{2m-r}\binom{2m-r}{m} = \binom{i+m}{m}\binom{i}{m-r}$ (checked separately for $i < m - r$ and $i \ge m - r$) hold for all $m \ge 0, i \ge 0$.
   - Denominator degree $(2a+1) + (2b+1) = (2a+3) + (2b-1) = 2N$ yields Eq. (1) exactly (including $k = 0$, where both sides vanish). Airtight.
3. **Step 2 (Lemma 2 & Lemma 3 — $\mathrm{TP}_2(\mathbb{Z}_{\ge 0}[x])$ total positivity):**
   - Lemma 2(1): Pascal recurrence for $r = 0$ and $r \ge 1$ holds for all $m \ge 0$ and all $j \ge 0$ (including boundary $j = 0, m+1$ and $r = 1, m+1$).
   - Lemma 2(2): Tridiagonal constraint $|r_1 - c_2| \le 1, |r_2 - c_1| \le 1$ with $r_1 < r_2, c_1 < c_2$ forces $r_2 = r_1 + 1 = c_2$, $c_1 = r_1$, leaving only two nonzero-off-diagonal $2 \times 2$ minors: $1 + x^2$ ($r_1 = 0$) and $1 + x + x^2$ ($r_1 \ge 1$), both in $\mathbb{Z}_{\ge 0}[x]$. Since $(M^m)_{r,c} = 0$ for $|r - c| > m$, Cauchy–Binet over $\mathbb{Z}[x]$ applies as a finite sum and preserves $\mathrm{TP}_2(\mathbb{Z}_{\ge 0}[x])$ for all $m \ge 0$.
   - Lemma 3: $P_a P_b - P_{a+1} P_{b-1} = 2x(P_a Q_c - Q_a P_c)$ with $c = b - 1 > a$; expanding $M^c = M^a M^{c-a}$ (valid since $c - a \ge 1$, upper limit $c - a$ exact because $(M^{c-a})_{j,0} = S_{c-a, j} = 0$ for $j > c - a$) expresses $P_a Q_c - Q_a P_c$ as a sum of products of $2 \times 2$ minors of $M^a$ and $(M^{c-a})_{j,0}$ ($1 \le j \le c - a$), all in $\mathbb{Z}_{\ge 0}[x]$. At $x = 0$, $M(0)$ and hence $M^a(0)$ are unit lower triangular (including $a = 0$, $M^0 = I$), giving $[x^0]$ of the $j = 1$ minor equal to $1$ and $(M^{c-a})_{1,0}(0) = c - a = b - 1 - a$, so $[x^1](P_a P_b - P_{a+1} P_{b-1}) \ge 2(b - 1 - a) = 2(N - 2d)$ (and $[x^0] = 0$). Airtight.
4. **Step 3 (Part 1, $l = 2$):**
   - Extracting $[x^k]$ from Eq. (1) for $k \ge 1$ drops only nonnegative $r \ge 2$ terms, giving $p_2(m_d) - p_2(m_{d+1}) \ge 2(N-2d)\binom{k+2N-2}{2N-1} = 2(N-2d)\binom{n+N-1}{2N-1} > 0$, hence $e_2(m_{d+1}) - e_2(m_d) \ge (N-2d)\binom{n+N-1}{2N-1} > 0$. Airtight.
5. **Step 4 (Part 2, $2 \le l \le l_0(N, d, n)$):**
   - Indicator bounds $1 - t \le \mathbf{1}_{t=0} \le 1 - t + \binom{t}{2}$ hold for all integers $t \ge 0$, yielding exact 1st- and 2nd-order Bonferroni bounds on $l!\, e_l(m)$ with $3\binom{l}{3} = \binom{l}{2}(l-2)$ and $3\binom{l}{4} = \binom{l}{2}\frac{(l-2)(l-3)}{4}$ (valid for all $l \ge 2$, with $l < 3$ and $l < 4$ terms vanishing).
   - $p_3 \le M^2 S$, $p_2^2 \le M^2 S^2$, $(l-2) + (l-2)(l-3)/4 = (l-2)(l+1)/4$, $\binom{k+2N-2}{2N-1} \ge k^{2N-1}/(2N-1)!$, $M(m_d) \le (k+N)^{N-1}/(a!\,b!)$ (valid since $a < N, b < N, a+b = N-1$, and $M(m_d) \ge 1 > 0$), and $(l-2)(l+1) < l^2$ for $l \ge 3$ yield the strict inequality whenever $l^2 (2N-1)! (k+N)^{2N-2} \le 8(N-2d)(a!\,b!)^2 k^{2N-1}$.
   - For $n \ge 2N - 1$, $k \ge N \implies k + N \le 2k$ yields the closed-form $l_0(N, d, n) = \Theta_{N,d}(\sqrt{n}) \to \infty$, and the concluding check $a!\,b! \le (N-1)!$, $((N-1)!)^2 / (2N-1)! = (N \binom{2N-1}{N-1})^{-1}$, and $\frac{8(N-2)}{2^{2N-2} N \binom{2N-1}{N-1}} < 1$ confirms $l_0 \le k + 1$ for all $N \ge 3$. Airtight.

---

## 3. Computational & Packaging Verification

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/milson-ejc1498-conj6-1-simplex-distinct/verify.py`
   - Result: Exit `0` (`0.09s`, `AST_SELF_AUDIT=PASS`, `LEMMA1_OK`, `LEMMA2_OK` (`18,225` minors), `LEMMA3_OK` (`190` pairs), `PARTS1_AND_2_OK` (`1,170` triples), `DIRECT_TUPLE_CHECK_OK`, `THRESHOLD_GROWTH_OK: l0(5,1,100000)=3`).
   - External AST check (`/tmp/audit_milson.py`): `EXT_AST_OK imports=['ast', 'pathlib']`, zero `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`ast.Pow`/`ast.Mod`/`eval`/`exec`/`compile`/`__import__`/`pow` and zero banned math imports. Pure-integer `divmod` is used only at lines 50 (`exact_div`), 73 (`isqrt_floor`), and 197 (`l0_threshold`).
2. **Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_milson.py`, `0.19s`):**
   - Brute-force tuple & $l$-subset enumeration of $S^N(n)$ without `m_d` formulas (`15` checks across `(3,3)..(5,6)`): exact match to $e_l(m_d)$ and $e_l(m_{d+1}) > e_l(m_d)$.
   - Intermediate Chu–Vandermonde identities in Lemma 1 (`m=0..8, i=0..11`): exact match.
   - Independent $M^m$ (`m=0..7`, `D=9`): unit-lower-triangular at $x = 0$, column $0 = S_{m,r}$, all `10,368` $2 \times 2$ minors in $\mathbb{Z}_{\ge 0}[x]$.
   - Exact 1st- and 2nd-order Bonferroni bounds (`114` checks across $N \in \{3..7\}$).
   - Direct large-$n$ exact $e_l(m_{d+1}) > e_l(m_d)$ verification at nontrivial $l_0 \ge 3$: `(3,1,600): l0=3`, `(3,1,2000): l0=5`, `(4,1,30000): l0=7`, `(5,1,100000): l0=3`, `(5,2,100000): l0=2`.
3. **Packaging & Hygiene:**
   - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, `owner: scout-2`, `contested: False`).
   - Balanced `$`/`$$` in `TARGET.md` and `PROOF.md`; zero `## Literature Check`, no `CONTESTED.md`, zero telemetry/agent/gate/rate-limit/absolute-path/raw-TeX leaks; `0` `__pycache__`.
   - *(Non-blocking note for Gate 3: `arXiv:math/0003126v1` is the arXiv preprint of this VoR and is not listed in `TARGET.md`'s `identifiers`; Gate 3 should sweep `doi:10.37236/1498`, `math/0003126`, and `math-ph/9912007`.)*

---

## 4. Verdict & Handoff

**`PASS` (Pass 1).** Ready for independent Gate 3 novelty audit by `watch-3` (`watch-4` excluded).
