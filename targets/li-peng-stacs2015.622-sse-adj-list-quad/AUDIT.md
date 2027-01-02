# Blind Adversarial Audit (Pass-2): `li-peng-stacs2015.622-sse-adj-list-quad`

**Verdict (Pass-2):** `PASS` (`blockers=0`, `nits=0`) — *Pass-1 was `NEEDS_REVISION` (`blockers=3`, `nits=4`); all 3 blockers and all 4 nits are cleanly resolved with zero regressions.*

**Audited file SHAs (Pass-2):**
- [TARGET.md](TARGET.md): `433d08581e6760a7af79270e3420301fcad4de5f315f38d16aa80504a061ca8a` (`sha8=433d0858`, `38` lines)
- [PROOF.md](PROOF.md): `687c65a2a10d9dfafb8be1838b0aa0b13112c3e3abbec03899afc8f782faaf47` (`sha8=687c65a2`, `250` lines)
- [verify.py](verify.py): `1a4a4ed7f80ca55c8b4f117ab6885f49dce3c663eca4a6d5bd0b9038fe5455d9` (`sha8=1a4a4ed7`, `958` lines, `8190` AST nodes)

---

## 1. Resolution of Pass-1 Blockers (`3/3` Resolved) & Nits (`4/4` Resolved)

- **Blocker 1 resolved (Lemma A rescaling & contrapositive of (a), [PROOF.md](PROOF.md) L59–107 & [verify.py](verify.py) Suite 4):**
  - Rescaled $M := \frac{\sqrt{c_0 \mu n}}{4 L}$, $t := \lceil 256 \sqrt{n/(c_0 \mu)}\,L\ln(1000 L) \rceil$, $\tau := \frac{t M}{2n}$, and $T_{\mathrm{try}} := \lceil 16 L \sqrt{n/(c_0 \mu)}\ln(100 s) \rceil$.
  - Independently checked every inequality: $M < n$ (since $m < n^2/2, \mu < 1, L \ge 2$), $\tau \ge 32 \ln(1000 L)$, all three Chernoff regimes and union bound $\Pr[\neg \mathcal{E}_{\mathrm{buck}}] < 0.002$; contrapositive of **(a)** gives $|B_i| < M = \frac{\sqrt{c_0 \mu n}}{4 L}$ for every dropped bucket $i \notin \mathcal{K}$, hence $|V_{\mathrm{drop}}| < L M = \frac{\sqrt{c_0 \mu n}}{4}$ and $\binom{|V_{\mathrm{drop}}|}{2} < \frac{c_0 \mu n}{32} \le \frac{\mu m}{32} < \frac{\mu m}{4}$; Phase-2 rejection bound $\frac{M}{4n} T_{\mathrm{try}} \ge \ln(100 s)$ gives $\overline{p}_i \le \frac{0.01}{s}$. Every downstream constant (`3/16`, `32/(3m)`, `1/(16m)`, `1/3840`, `c = 1886492`, `0.778`, `0.788`) and asymptotic query/time bound $\widetilde{O}((\sqrt{n} + \sqrt{k})\phi^{-2}\varepsilon^{-3/2})$ hold verbatim.
  - [verify.py](verify.py) Suite 4 (L697–856, `171` cases) updates `M_sq` to $c_0 \mu n / (16 L^2)$, checks `sz^2 < M_sq` for every dropped bucket, and explicitly verifies the adversarial Blocker 1 regime (`n=m=10^8, L=27`, `20` dropped buckets of size `16` in $[M/4, M)$ yielding $|V_{\mathrm{drop}}| = 320 < L M$ and $\binom{320}{2} < \mu m / 4$).
- **Blocker 2 resolved (zero raw source-file/line references):** All raw source filenames and raw source line citations have been removed from [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) (`leaks={}`, `raw_L=[]`), replaced by published *STACS 2015* VoR and `arXiv:1209.5052v3` section/page/theorem/lemma references.
- **Blocker 3 resolved (VoR Theorem 3 p. 624 citation):** [TARGET.md](TARGET.md) L29 now accurately cites both VoR Theorem 1 (p. 624, $\widetilde{O}(\sqrt{m}\,\phi^{-4}\varepsilon^{-2})$) and VoR Theorem 3 (p. 624, $\widetilde{O}(\sqrt{m}\,\phi^{-2}\varepsilon^{-2})$), and L33 removes the garbled parenthetical.
- **Nits 1–4 resolved:**
  - **Nit 1:** [PROOF.md](PROOF.md) L147 guards $\ell := 1$ when $h \ge n$ or $h < 8$ (keeping $\ell$ well-defined off $\mathcal{E}_m$ while $h \ge 8$ holds automatically on $\mathcal{E}_m$).
  - **Nit 2:** `ast_self_audit()` in [verify.py](verify.py) L30–88 now strictly rejects all `ast.ImportFrom`, checks `alias.asname is None`, rejects `AugAssign` with `Div`/`Pow`, bans `input`/`argv`/`random`/`bytes`/`bytearray`/`chr`/`ord` in `forbidden_names` and `.argv` attributes, and enforces `open_calls == 1` reading `__file__`.
  - **Nit 3:** [TARGET.md](TARGET.md) L12 and L23 record `CC-BY` matching VoR p. 622 footer verbatim (noting no version digit is printed on VoR p. 1).
  - **Nit 4:** [TARGET.md](TARGET.md) removes the internal novelty receipt / follow-up TODO block cleanly.

---

## 2. Primary-Source Alignment & Complete Mathematical Verification

- **Compiled VoR PDF (`2c9e9680...`, `795,031` B, *STACS 2015*, LIPIcs 30:622–635):** Authors Angsheng Li and Pan Peng, p. 622 CC-BY footer, verbatim §5 p. 633 open problem, VoR Theorems 1 & 3 (p. 624), VoR Lemmas 8, 9, 10, 13 (pp. 627–630; full-version `arXiv:1209.5052v3` Lemmas 2, 3, 4, 8), and Goldreich–Ron (*RSA* **32**(4):473–493, 2008, VoR ref. `[18]`, p. 634) all verified verbatim.
- **Complete proof chain ([PROOF.md](PROOF.md), zero regressions):**
  - Lemma A (rescaled adjacency-list bucket endpoint sampler, zero `(neighbor, index)` queries) — airtight.
  - Lemma B (unbiasedness & variance bound for $\widehat{Z}_v$, arbitrary unbounded degrees) — airtight.
  - Step 0 (49-copy Goldreich–Ron median for unknown $m$ and unknown $c_{\mathrm{true}}$), fixed-point truncation $\widetilde{Z}_{v_j}$ ($0 \le \widehat{Z}_{v_j} - \widetilde{Z}_{v_j} < 1/2$), completeness ($\mathrm{Tr}(S^{2\ell}) = \sum_{v \in V_+} d_G(v)\Phi_v \le 33m/k$, accept prob $\ge 0.778 > 2/3$), soundness (Lemmas 8 & 4 + Cauchy–Schwarz + Chebyshev, reject prob $\ge 0.788 > 2/3$), query/time bound $\widetilde{O}((\sqrt{n} + \sqrt{k})\,\phi^{-2}\varepsilon^{-3/2}) \le \widetilde{O}(\sqrt{m}\,\phi^{-2}\varepsilon^{-3/2})$ on $\mathcal{E}_m$, and boundary notes (a)–(b) ($k^* < 1$, $k > m$) — all airtight.

---

## 3. Verifier, `//` Exactness Audit, Determinism & Hygiene

- **Execution & determinism:** Ran `.venv/bin/python -u -B -W error targets/li-peng-stacs2015.622-sse-adj-list-quad/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True`, empty stderr, `0.10`s per run, `NO_PYCACHE=OK`.
  - Stdout: `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=8190`, `SUITE1_CONSTANTS_AND_BUDGETS=PASS c=1886492 s1=8842 eps_tested=7 ell_e_tested=60`, `SUITE2_3_TRACE_VAR_CS=PASS graphs=7 trace_checks=228 var_checks=912 cs_checks=300 enum_checks=18`, `SUITE4_LEMMA_A_SAMPLER=PASS cases=171`, `SUITE5_PARAM_RANGES=PASS grid=150 h_ge_np=94 h_lt_np=56 m_lt_k_lt_2m=2331 iso_patch=233`, `ALL_CHECKS_PASSED`.
- **AST purity:** Imports `['ast', 'signal', 'sys']` only (`bad=[]`, zero `ImportFrom`/aliases/`/`/`**`/`float`/`complex`/`pow`/`eval`/`exec`/`input`/`compile`/`__import__`/`argv`/`random`), `signal.alarm(30)` at L27, hardened `ast_self_audit()` at L30–88.
- **Complete audit of all 15 `//` (`FloorDiv`) occurrences across 9 lines of [verify.py](verify.py) (`1a4a4ed7`):**
  1. `L129` (2x, `q()`): `(num // g, den // g)` — exact division by `g = igcd(num, den)`.
  2. `L145` (4x, `q_mul()`): `((a[0] // g1) * (b[0] // g2), (a[1] // g2) * (b[1] // g1))` — exact cross-GCD divisions.
  3. `L184` (`q_ceil()`): `-((-a[0]) // a[1])` — exact integer ceiling $\lceil a_0 / a_1 \rceil$ (`a[1] > 0`).
  4. `L188` (`q_floor()`): `a[0] // a[1]` — exact integer floor $\lfloor a_0 / a_1 \rfloor$ (`a[1] > 0`).
  5. `L201` (`comb()`): `num // den` — exact binomial division ($k! \mid n(n-1)\cdots(n-k+1)$).
  6. `L871` (2x, `suite5_parameter_ranges()`): `n // 2` (grid point) and `(n * (n - 1)) // 2` (exact $\binom{n}{2}$).
  7. `L873` (`suite5_parameter_ranges()`): `(n * (n - 1)) // 2` — exact $\binom{n}{2}$.
  8. `L876` (2x, `suite5_parameter_ranges()`): `m // 10`, `m // 2` — integer grid points.
  9. `L923` (`suite5_parameter_ranges()`): `(t_iso + 1) // 2` — exact integer ceiling $\lceil t_{\mathrm{iso}} / 2 \rceil$ ($t_{\mathrm{iso}} \ge 0$).
  *(All 15 `//` operations across all 9 lines are exact integer divisions or intentional mathematical floors/ceilings with zero silent truncation bugs.)*
- **Hygiene & balance:** [TARGET.md](TARGET.md) (`0` display / `72` inline) and [PROOF.md](PROOF.md) (`90` display / `1300` inline) have balanced math delimiters, zero leaks, zero raw source refs, and `NO_PYCACHE=OK`.

---

## 4. Remaining Blockers & Nits

- **Blockers:** `0`
- **Nits:** `0`
