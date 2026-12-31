> **Packaging addendum (2026-12-31):** Independent Gate 3 returned **`G3_PASS`** (`notes/novelty-g3-watch-3-20261231.md`); all 3 minor items from §5 below (L186 remark typo `t^2(1 + z)`, softening §4.4 minimality claim, and hygiene/prior-art cleanup) have been applied in [`PROOF.md`](PROOF.md) and byte-identical [`verify.py`](verify.py). Note: `audit-2` did not re-read the packaging diff.

# Blind Adversarial Pro Audit — `targets/pantone-1403.5014-conj-wilf/`

- **Auditor:** `audit-2` (strictly blind against draft + `arXiv:1403.5014v2` TeX source; board summary ignored)
- **Date:** 2026-12-31
- **Audited files:**
  - `targets/pantone-1403.5014-conj-wilf/notes/pro-attempt-audit-1-20261231.md`
  - `targets/pantone-1403.5014-conj-wilf/notes/verify_audit1.py`
- **Independent probe:** `targets/pantone-1403.5014-conj-wilf/notes/audit2_probe_pv.py` (`.venv/bin/python -B -W error -u` → `RC=0`, `AST_ZERO_FLOAT_OK`, `ALL_AUDIT2_PV_PROBES_PASSED`)
- **Verdict:** **`PASS`** (zero fatal flaws; complete, human-checkable, unconditionally valid disproof of Pantone & Vatter's Conjecture 1.2 / `conj-wilf` via an explicit infinite 3-parameter family of length-$8$ rearrangements; 1 minor arithmetic typo in a non-essential parenthetical remark on L186 + 2 minor packaging nits noted below).

---

## 1. Primary Source & Verbatim Definition Verification

Fetched `arXiv:1403.5014` (`v2`, submitted 2014-03-20, last revised 2014-09-11 — confirmed latest version via `tools/arxiv_fetch.py abs 1403.5014`) and read `tools/.arxiv_cache/eprint/1403.5014/rearrangement.tex`:

- **Alphabet & order (`rearrangement.tex` L136–137):** Positive integers $\mathbb{P} = \{1, 2, 3, \dots\}$ with the contiguous **factor** dominance order ($w = w^{(1)} v w^{(2)}$ with $|v| = |u|$ and $v_i \ge u_i$ for all $i$). Exact match.
- **Generating function (`rearrangement.tex` L140–142):** Bivariate in `(length, weight)` plus occurrence counter $z$:
  $$A_u(x, y, z) = \sum_{w \in \mathbb{P}^*} x^{|w|} y^{\|w\|} z^{\text{\# of factors dominating } u}.$$
- **Wilf-equivalent (`rearrangement.tex` L145):** $A_u(x, y, 0) = A_v(x, y, 0)$ (equivalently $M_u(x, y, -1) = M_v(x, y, -1)$ via §2, L256–262).
- **Strongly Wilf-equivalent (`rearrangement.tex` L164):** $A_u(x, y, z) = A_v(x, y, z)$ (equivalently $M_u(x, y, z) = M_v(x, y, z)$).
- **Verbatim Conjecture 1.2 (`\label{conj-wilf}`, L176–179):** *"If two words in $\mathbb{P}^\ast$ are Wilf-equivalent then they are strongly Wilf-equivalent."*
- **Prepending `$1^r$` Corollary (`Proposition 5.1(b)`, `\label{prop-we-1}`, L540–561):** Verified directly in `rearrangement.tex`: $M_{1u}(x, y, z) = \frac{xy M_u(x, y, z)}{1 - M_u(x, y, z)}$ is injective on $x\mathbb{Z}[y, z][[x]]$, so $u, v$ are Wilf-equivalent (resp. strongly Wilf-equivalent) iff $1u, 1v$ are. Thus $1^r u(a, c, b)$ and $1^r v(a, c, b)$ validly give counterexamples of every length $k \ge 8$.

---

## 2. Line-by-Line Mathematical Proof Audit

### 2.1 Minimal-Cluster Framework & Lemma 1 (§2)
- **Non-minimal overlaps / marked clusters:** Verified against `rearrangement.tex` §2 (L214–226, Figure 1, L242–262). By Goulden–Jackson inclusion-exclusion, an $m$-cluster marks an arbitrary overlapping subset of $m$ dominating factors (even when additional unmarked embeddings exist in the same word), and every $m$-cluster with fixed start positions $(i_1, \dots, i_m)$ is uniquely obtained from its minimal $m$-cluster by adding arbitrary non-negative integers at each of the $|c|$ positions, giving $C_u(x, y, z) = M_u(\frac{x}{1-y}, y, z)$ and $A_u(x, y, z) = (1 - \frac{xy}{1-y} - C_u(x, y, z-1))^{-1}$ over $\mathbb{P}^*$.
- **Lemma 1 (Finite-state automaton & $|\mathcal{S}_u| \le 2^{k-2}$):** Checked every detail. Only prior marked copies at starts $i_r - \delta$ with $1 \le \delta \le k - 2$ can overlap the active $(k-1)$-suffix $\{i_r + 1, \dots, i_r + k - 1\}$, so $|\mathcal{S}_u| \le 2^{k-2}$ is exact. Every transition multiplies by $x^d$ ($d \ge 1$), so $I - z T_u(x, y) \equiv I \pmod{x}$ is invertible in $\mathbb{Z}[y, z][[x]]$, proving uniqueness.

### 2.2 Exact Wilf-Equivalence Proof for All $1 \le a < c < b$ (§3)
- **6-state transition tables & Equations `(U0)–(U2)`, `(V0)–(V2)`:** Independently transcribed EVERY cell of both $6 \times 7$ transition tables and EVERY term of all six displayed equations from the prose into `audit2_probe_pv.py` and verified exact equality against Lemma 1 — **zero typos** in the tables or equations.
- **Step 2 Elimination `(4u)–(4v)`:** Re-derived `(U2) - \gamma(U1)` and `(V2) - \gamma(V1)` by hand: RHS cancels identically, $U_2/V_2$ coefficient is $-\gamma$, all higher $\gamma^2 t^5, \gamma t^6, \alpha\gamma^2 t^7$ terms cancel, yielding exact `(4u)` and `(4v)` for all $z$.
- **Step 3 Cyclotomic collapse at $z = -1$:** Re-derived by hand: using $1 + t^2 + t^4 = (1 - t + t^2)(1 + t + t^2)$, $1 + t^3 = (1 - t + t^2)(1 + t)$, and $(1 + t + t^2)(1 + t^3) = (1 + t)(1 + t^2 + t^4)$, Rows `(U0)–(U1)` in $(U_1, W_u, U_3)$ match `(V0)–(V1)` in $(V_1, W_v, V_3)$ term-for-term, and $W_u, W_v$ reduce to the identical linear combination of $(U_1, U_3)$ / $(V_1, V_3)$.
- **Step 4 Invertibility:** At $x = 0$, $M^{(2)}(0) = \operatorname{diag}(1, B/C)$, invertible in $\mathbb{Q}(A, C, B)$, hence $M^{(2)}(x) \in \mathrm{GL}_2(\mathbb{Q}(A, C, B)[[x]])$, forcing $U_1 = V_1$ and $U_3 = V_3$ at $z = -1$, hence $M_u(x, y, -1) = M_v(x, y, -1)$ and $A_u(x, y, 0) = A_v(x, y, 0)$ for all $1 \le a < c < b$.
- **Minor non-fatal typo caught on L186 (parenthetical Remark):** The Remark at the end of §3 writes:
  > `$(1 + t + t^2)(1 - z t^3) - (1 + t)(1 - z t^2 - z t^4) = t^2(1 + z)(1 + t)$`
  Exact expansion yields $(1 + t + t^2 - z t^3 - z t^4 - z t^5) - (1 + t - z t^2 - z t^3 - z t^4 - z t^5) = \mathbf{t^2(1 + z)}$ (the $t^3, t^4, t^5$ terms cancel identically; there is no $(1 + t)$ factor). This does not affect Theorem 1's proof (and still vanishes iff $z = -1$), but should be fixed before packaging.

### 2.3 Non-Strong-Wilf-Equivalence Proof (§4)
- **§4.1 ($L = 8 \dots 12$):** Verified all 16 compositions by hand; exact multiset equality of $(m, \text{weight})$ holds for all $1 \le a < c < b$.
- **§4.2 ($L = 13$):** Independently transcribed all 16 rows of the table in `audit2_probe_pv.py` and verified every weight and cluster symbolically, yielding exact $[x^{13}](M_u - M_v) = z^3(z+1) y^{11b}(y^a - y^c)(y^c - y^b)$.
- **§4.3 ($A_u - A_v$):** Since $1 \le a < c < b$, $11b + a + c$ is strictly smaller than $11b + 2c$, $12b + a$, and $12b + c$, and substituting $x \mapsto x/(1-y)$, $z \mapsto z - 1$ through the $1 + O(x)$ denominator gives exact $[x^{13} y^{11b+a+c}](A_u - A_v) = (z-1)^3 z = z^4 - 3z^3 + 3z^2 - z \neq 0$.
- **§4.4 Witness $w^* = 3132333333333$:** $|w^*| = 13$, $\|w^*\| = 36$; $u = 31323323$ embeds at positions $\{1, 3, 5, 6\}$ ($\eta_u = 4$), while $v = 31332323$ embeds only at $\{3, 5, 6\}$ ($\eta_v = 3$, since $w^*_4 = 2 < 3 = v_4$).

---

## 3. Verifier Inspection & Independent Adversarial Probe

- **Audit of `notes/verify_audit1.py`:** Ran `.venv/bin/python -B -W error -u targets/pantone-1403.5014-conj-wilf/notes/verify_audit1.py` → exit code `0`, `ALL_CHECKS_PASSED`. Strict zero-float & zero-`/` AST guard, Bareiss fraction-free determinants over $\mathbb{Z}[x, A, C, B, z]$ and $\mathbb{Z}[x, y]$, literal avoiding-word DFAs, brute-force clusters, and exact $834{,}451{,}800$-word DP all verified clean with zero bugs.
- **Independent probe `notes/audit2_probe_pv.py`:** Executed `.venv/bin/python -B -W error -u targets/pantone-1403.5014-conj-wilf/notes/audit2_probe_pv.py` → exit code `0`:
  - `AST_ZERO_FLOAT_OK`
  - `PROSE_SECTION3_TABLES_AND_EQS_OK` (every cell of both prose tables and all 6 prose equations verified verbatim; L186 remark typo confirmed as $t^2(1+z)$)
  - `PROSE_SECTION4_L13_TABLE_OK` (all 16 prose rows at $L = 13$ verified verbatim)
  - `A_GT_1_AND_PREPENDED_1_DFA_OK` (independent literal avoiding-word DFAs verify exact $A_u(x, y, 0) = A_v(x, y, 0)$ over $\mathbb{Z}[x, y]$ for **$a = 2 > 1$** cases `(2, 3, 5)` and `(2, 4, 5)`—where letters $< a$ exist in $\mathbb{P}$—and for the length-$9$ prepended pair `131323323` vs `131332323`)
  - `FULL_WORD_DP_W_LE_36_OK` (independent cluster-free DP over ALL words in $\mathbb{P}^*$ of weight $\le 36$ across all lengths $L = 0 \dots 36$ confirms exact Wilf-equivalence everywhere, zero discrepancy for all $L \le 12$, exact bivariate discrepancy $z^4 - 3z^3 + 3z^2 - z$ at $(L, W) = (13, 36)$, AND confirms **univariate weight-only** discrepancy $[y^{36}](A_u(1, y, z) - A_v(1, y, z)) = z^4 - 3z^3 + 3z^2 - z \neq 0$, with $(13, 36)$ being the unique $(L, W)$ with $W \le 36$ having any discrepancy!).

---

## 4. Live Citation Verification

All 8 cited external references verified live against CrossRef and arXiv (`tools/arxiv_fetch.py`):
- `arXiv:1403.5014v2` (v1 2014-03-20, v2 2014-09-11; latest) & *DMTCS* proc. FPSAC 2014 `10.46298/dmtcs.2394` — verified.
- `10.37236/88` (Kitaev–Liese–Remmel–Sagan, *E-JC* **16**(2), #R22, 2009) & `10.46298/dmtcs.2688` (FPSAC 2009) — verified.
- `10.1007/s00013-018-1170-4` (Fidler–Glasscock–Miceli–Pantone–Xu, *Arch. Math.* **110**(6), 539–547, 2018) — verified.
- `10.1016/j.ejc.2018.08.006` (Bloom–Saracino, *Eur. J. Combin.* **76**, 199–207, 2019) — verified.
- `10.1112/jlms/s2-20.3.567` (Goulden–Jackson, *J. Lond. Math. Soc.* **s2-20**(3), 567–576, 1979) — verified.
- `10.1016/j.aam.2012.08.003` (Elizalde–Noy, *Adv. in Appl. Math.* **49**(3–5), 351–374, 2012) — verified.

---

## 5. Required Patches & Minor Polish Nits Before Packaging

- **Fatal flaws:** None (`0`).
- **Required patch (1 minor typo in non-essential remark):**
  1. **L186 parenthetical remark:** Fix `= t^2(1 + z)(1 + t)` → `= t^2(1 + z)` in `$(1 + t + t^2)(1 - z t^3) - (1 + t)(1 - z t^2 - z t^4) = t^2(1 + z)$`.
- **Minor packaging nits:**
  2. **§4.4 parenthetical minimality remark (L232–234):** The claim that `(31323323, 31332323)` is unique among all $3^8$ ternary length-8 words and no counterexample exists for binary $k \le 10$ / quaternary $k \le 7$ / $S_6, S_7$ is not verified inside `verify_audit1.py`; when packaging `PROOF.md`/`COUNTEREXAMPLE.md`, either restrict the claim to "smallest member of the family `u(a, c, b), v(a, c, b)`" (leaving the exhaustive screening clearly marked as unverified auxiliary search, or omitting it) so every factual claim in `PROOF.md` is backed by `verify.py`.
  3. **Packaging hygiene:** Strip internal identifiers (`verify_audit1.py`, `SOLVED_DRAFT`, `Gate 3`, etc.) when promoting to `PROOF.md`/`verify.py`, and optionally fold the $a = 2 > 1$ DFA check `(2, 3, 5)` and univariate `[y^36]` check into `verify.py`.
