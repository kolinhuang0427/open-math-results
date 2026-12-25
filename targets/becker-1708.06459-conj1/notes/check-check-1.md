# Gate 1 Independent Verification — `becker-1708.06459-conj1`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 2 tiny non-blocking nits)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-1.md`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for `arXiv:1708.06459` / `EPTCS.252.7` / Blanchet-Sadri uniform-length partial words in `targets/`, `INDEX.md`, or `RESULTS.md`; other `becker-*` targets are unrelated).
- Hygiene grep across `TARGET.md` and `PROOF.md` clean (only bare YAML `owner: scout-1` in `TARGET.md:4`; `status: candidate`, `outcome: proved`, top-level `source`/`vor_url`/`license`/`doi`/`arxiv`, `## Scope and Non-Claims`, relative links only, no `## Literature Check` section).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://arxiv.org/pdf/1708.06459v1` (15 pp., PDF 1.4, EPTCS 252 overlay VoR).
- **Metadata verified:** Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins, *"Unavoidable Sets of Partial Words of Uniform Length"*, *EPTCS* **252** (2017), pp. 26–40 (*AFL 2017*), `doi:10.4204/EPTCS.252.7`, `arXiv:1708.06459v1`. VoR p. 1 / p. 26 prints verbatim: `© J. Becker, F. Blanchet-Sadri, L. Flapan & S. Watkins. This work is licensed under the Creative Commons Attribution License.` (CC BY).
- **Verbatim check (pp. 26–32, 37–39; p. 31 / PDF p. 6 visually verified via `page_image` at high resolution):**
  - Section 2 definitions (avoiding, two-sided infinite word, compatibility), Section 3 $T_0, T_0'$, Section 3.2 Eq. (1) defining $X_2$, **Conjecture 1** (*"Set $X_2$, defined by Eq. (1), is avoidable when $y_1 \le x_2 \le x_1 \le y_2$."*), Section 4 Theorem 4 statement, and Section 5's count of `41,650` sets for $m \le 100$ all match verbatim.
  - Note: Theorem 4 (pp. 37–39) is properly scoped in `## Scope and Non-Claims` as relying on the authors' proof rather than being re-proved here.

## 3. Hand Audit of `PROOF.md`

- **Step 1 (Reformulation & Lemma 1):** $d = m-1, s = x_1+1, t = y_1+1$ translates $0 \le y_1 \le x_2 \le x_1 \le y_2$ to $1 \le t \le d-s \le s \le d-t$ (`(I)`), and avoiding $X_2$ is exactly (R1)–(R5). Lemma 1 blow-up $w(i) = w_0(\lfloor i/g \rfloor)$ holds for all $i \in \mathbb{Z}$ (including negative $i$) with period $g p_0$ (which remains $\le 2d = 2(m-1)$).
- **Step 2 (Lemmas 2 & 3):** Odd-cycle word $u_n = (ab)^r abc$ ($n = 2r+3 \ge 3$) avoids $\{(a,a),(b,b),(c,c),(a,c)\}$ cyclically. Half-rotation word (odd $m_0$, $1 \le \sigma \le \tau \le d-1$, $L = d-\sigma$, $2d$-periodic) satisfies (R1)–(R5) cleanly (for (R5), $2d \le d+L+\tau \le x(i)+\tau < 2d+\tau < 3d$, putting $x(i+t) \in [0, \tau) \subset [0, d)$).
- **Step 3 (Cases 1–4):**
  - Case 1 ($v_2(s) > v_2(d)$): $(a^p b^p)^{\mathbb{Z}}$ ($p = 2^{v_2(d)}$) has $d \equiv p, s \equiv 0 \pmod{2p}$. Exact.
  - Case 2 ($v_2(t) = v_2(d)$): $(b^p c^p)^{\mathbb{Z}}$ has $d \equiv t \equiv p \pmod{2p}$. Exact.
  - Case 3 ($s = 2t$): forces $d$ even and $t$ odd; Subcase 3a ($t=1 \implies (4,2,1)$, $(abc)^{\mathbb{Z}}$) and Subcase 3b ($t \ge 3$ odd, $(d/2)r \equiv 1 \pmod t$, parity-interleaved $u_t$) satisfy (R1)–(R5) exactly.
  - Case 4 ($2s = d+t$): forces $d, t$ even and $s \ge 3$ odd with $\gcd(d, s) = 1$; $dr \equiv 1 \pmod s$, $u_s((ir) \bmod s)$ satisfies (R1)–(R5) since $t \equiv -d \pmod s$. Exact.
- **Step 3 (Case 5, remaining primitive triples):**
  - Subcase 5a ($s=t$ or $v_2(s-t) > v_2(d)$): forces $d$ even; $m_1 = d/2^{v_2(d)}$ odd gives $\sigma_1 = \tau_1 \notin \{0, d\}$, choosing $m_0 \in \{m_1, 2d-m_1\}$ puts $1 \le \sigma = \tau \le d-1$. Exact.
  - Subcase 5b ($2 \le d \le 15$): all $46$ primitive triples tabulated and independently verified (exact set match + direct `X_2` avoidance).
  - Subcase 5c ($d \ge 16$): `(II)` ($0 < a < d, 0 < b < d, d < c < 2d$ with $u=s, v=t-s, w_0=-t$) forces $a+b+c = 2d$, hence $1 \le a < a+b \le d-1$.
    - **Claim A:** All 4 ranges cover $\{3,\dots,d-2\} \cup \{d+2,\dots,2d-2\}$ without gaps; endpoint convexity checks for $f(x) = d/(x-1)+2x$ on $[3, d/5+1]$ and $g(x) = d/x+2x+2$ on $[2, d/5]$ ($f(3)=g(2)=d/2+6<d$, $f(d/5+1)=g(d/5)=2d/5+7<d$) and $m=3,5$ bounds ($d+3<2d$, $5d/3+5<2d$) all hold strictly for $d \ge 16$. Exact.
    - Choice of $(\alpha, \beta)$ guarantees $g = \gcd(\alpha, d) \neq 2$, $\gcd(\beta, g) = 1$, $d \nmid \alpha$, and either $d, \alpha$ odd or $v_2(\alpha) < v_2(d)$.
    - **5c(i) ($g=1$):** $\alpha$ odd, all 7 excluded residues $\{0, 1, 2, d-1, d, d+1, 2d-1\}$ ruled out rigorously using Cases 3 & 4 and (I); Claim A yields valid odd $m_0 = (m\alpha^{-1}) \bmod 2d$. Exact.
    - **5c(ii) ($g \ge 3$):** $\alpha'$ odd, $\gcd(\alpha', 2d') = 1$; sweeping $j \in \{0,\dots,g-1\}$ hits $0 < (m_{j^*}\beta) \bmod 2d \le 2d' = 2d/g$ since $\gcd(\beta, g) = 1$; $d(g-2) > g^2$ holds for all $d \ge 16$ in both even ($d' \ge 2$) and odd ($d' \ge 3$) cases, yielding (II). Exact.
- Period bound in `TARGET.md` ($\le 2(m-1)$) holds in all cases (even after Lemma 1 blow-up).

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_becker17.py` (written and run before reading `verify.py`; checks **direct** compatibility against the 6 partial words of Eq. (1) without assuming (R1)–(R5), and parses all 46 rows directly from `PROOF.md`'s markdown table).
- `.venv/bin/python -B -W error -u .../scratch/check_becker17.py` -> exit `0`:
  `CLEAN_ROOM_BECKER17_OK table5b=46 claim_a=5785 m3_45_all=3795 prim46_80=14954`
- Verified exact 46-row `PROOF.md` table match & completeness over $2 \le d \le 15$, Claim A exhaustively for $16 \le d \le 80$ ($5{,}785$ checks), all $3{,}795$ admissible tuples $(m, x_1, x_2, y_1, y_2)$ for $3 \le m \le 45$, and all $14{,}954$ primitive triples for $46 \le d \le 80$.

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (500 lines) in full. Pure integer arithmetic, strict import allowlist `{"ast", "pathlib", "sys"}`, zero `float`/`complex`/`Div`/`FloorDiv`/`Pow`/`pow`.
- External AST check: `BECKER_EXT_AST_HITS` contains only stdlib imports (`ast`, `pathlib`, `sys`), integer `%` (`ast.Mod`), and 3 calls to builtin `divmod` at lines `108`, `115`, `140` (nit #1 below).
- `.venv/bin/python -B -W error -u targets/becker-1708.06459-conj1/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT=PASS`
  - `VERIFY_LEMMA_2=PASS`
  - `VERIFY_SMALL_TABLE=PASS`
  - `VERIFY_CLAIM_A=PASS`
  - `VERIFIED_M3_TO_100=41650`
  - `CASE_COUNTS=[('case1', 13825), ('case2', 7928), ('case3a', 24), ('case3b', 124), ('case4', 248), ('case5a', 2229), ('case5b', 426), ('case5c_i', 13310), ('case5c_ii', 3536)]`
  - `VERIFIED_EXTRA_LARGE_PRIMITIVES=22993`
  - `VERIFIED_5C_II_EXPLICIT=PASS`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Tiny Non-Blocking Nits (0 Blocking Defects)

1. `verify.py:108,115,140` uses builtin integer `divmod` inside helpers `idiv`/`ifloor`/`mod_inv` (exact integer Euclidean division, zero floats; zero `Div`/`FloorDiv`/`Pow` operators).
2. `verify.py:456-459` has a minor stale comment mentioning `(30, 21, 5)` and `gu=12`, whereas `cases` tests `(60, 35, 17)`, `(45, 27, 10)`, `(60, 36, 11)`, `(105, 63, 20)`, `(210, 126, 35)`.

## 7. Residuals

- Handed off to `watch-2` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
- Re-proving Theorem 4 (pp. 37–39) and period minimality remain explicitly out of scope per `## Scope and Non-Claims`.
