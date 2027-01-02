# Independent Blind Audit — Pass 2

- **Target:** `targets/bojanczyk-daviaud-guillon-penelle-sreejith-lmcs2020-msop-vs-msou1/`
- **Verdict:** **PASS** (`0` blockers, `0` minor nits)
- **Prior Pass:** Pass 1 `NEEDS_REVISION` (`2` blockers, `4` minor nits; prior `AUDIT.md` SHA8 `dd4e93c6`)
- **OpenAlex credits used:** `0`

## 1. Audited Artifacts & Exact Digests

| File | SHA-256 (first 8) | Full SHA-256 | Size / Lines | Notes |
| --- | --- | --- | --- | --- |
| `TARGET.md` | `52031de9` | `52031de9f72ebe6771a1d79f263eb0869b0156c203f1e8047087b4b90cf284ec` | `4,941` B / `45` lines | Patched N1 (`MSO_{r+1}`) and N2 (qualified Thm 1.3 / Lem 2.2 dependence) on L37 |
| `PROOF.md` | `c4c052d3` | `c4c052d338c33fa4cc0d79d364fb7fcf9a23b96de1373800b2768f1f4b1b3af4` | `29,286` B / `194` lines | Patched N2 (L35), N4 (L50), updated Section 7 summary (L192–193) |
| `verify.py` | `8c80fe17` | `8c80fe17d1c4fcccb5845b5e3334ddafeaff9631da464287b3fd2a1a2a5d1fa9` | `18,048` B / `427` lines | Patched B1 (`NC1`), B2 (`3,840/3,840` tuples), N3 (hardened `ast_self_audit`, multi-element `X`); `3,986` AST nodes, `0` floor-division ops |

## 2. Primary Source Verification (Confirmed from Pass 1)

- **Compiled VoR PDF:** Mikołaj Bojańczyk, Laure Daviaud, Bruno Guillon, Vincent Penelle, and A. V. Sreejith, *Undecidability of a weak version of $\mathsf{MSO}+\mathsf{U}$*, *Logical Methods in Computer Science* **16**(1) (2020), pp. `12:1–12:15`, `doi:10.23638/LMCS-16(1:12)2020`, PDF SHA-256 `050190f2a9c7a7eb99abe59cd1a9035bdeefb004872bcc68ea8fcc1518f251e3` (`5,492,369` bytes; pages 1–5 and 11–15 visually verified via `page_image`).
- **License:** Page 15 (`12:15`) footer prints `CC BY 4.0` (`creativecommons.org/licenses/by/4.0/`).
- **Problem statement & definitions:** All five author names, Section 4 open problem (p. `12:13`), Example 4.1 (p. `12:12`), exact semantics of $\mathsf{MSO}+\mathsf{U}$, $\mathsf{MSO}+\mathsf{U}_1$, $\mathsf{MSO}+\mathsf{U}_2$, and $\mathsf{MSO}+\mathsf{P}$, Proof of Theorem 1.4, Theorem 1.3, Lemma 2.2, and Theorem 4.2 verified verbatim.

## 3. Pass-2 Verification of Pass-1 Findings

### B1 (Pass-1 Blocker) — RESOLVED COMPLETELY

- `verify.py` lines 361–393 replace the hardcoded `NC1` check with an explicit `#^{n_j}`-padded word `w_pad` (`6` blocks with growing lengths `n_j = 10 * j`), concrete disjoint position sets `X_pad` (`bx_pad = {1, 3, 5}`) and `Y_pad` (all `#` positions), direct computation of `mn` and `gnp` from actual positions in `w_pad`, and assertion `gnp > L_prime * (mn + 2)` (`30 > 18` on `(1, 3)` and `70 > 18` on `(3, 5)`). `PROOF.md` line 193 matches accurately.

### B2 (Pass-1 Blocker) — RESOLVED COMPLETELY

- `verify.py` lines 198–244 remove the `if checked < 400:` gate, building the cached prefix `wp, starts` once per `(p, q)` pair (`12` words total) and verifying `starts[k*k] == s`, `starts[(k+1)^2 - 1] == y`, `wp[y] == "a"`, `wp[y + j] == "b"` ($1 \le j \le p + q$), $m \in [z + 1, z + p + q]$ with $s \le m < y$, `wp[m] == "a"`, and `wp[m + t * per] == "b"` across all `3,840 / 3,840` parameter tuples ($p \in [1, 4]$, $q \in [1, 3]$, $P \in [1, 20]$, $N_0 \in [0, 15]$), matching `PROOF.md` line 191 truthfully.

### N1 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- `TARGET.md` line 37 now reads `blockwise \mathsf{MSO}_{r+1} composition`, matching `PROOF.md` (lines 109, 114, 166).

### N2 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- Both `TARGET.md` line 37 and `PROOF.md` line 35 now accurately distinguish that non-definability of $L_{\mathrm{UP}}$ and strictness over $\mathsf{MSO}+\mathsf{U}_1$ do not depend on Theorem 1.3 or Lemma 2.2, whereas strictness over $\mathsf{MSO}+\mathsf{U}$ and $\mathsf{MSO}+\mathsf{U}_2$ uses Theorem 1.3 and Lemma 2.2 (consistent with Section 5, line 179).

### N3 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- `verify.py` lines 19–78 harden `ast_self_audit()` to require exactly `1` `signal.alarm(30)` call, ban `ast.Lambda` (all 3 lambdas replaced by `always_false` and `is_even`), and ban `environ` and `vars`.
- `verify.py` lines 283–353 expand `check_lemma3_distortions()` to test both single-element and multi-element-per-block (`x_shape in ("single", "multi")`) sets `X, X'`, verifying intra-block consecutive gaps, cross-block $\mathsf{U}_1$ bounds (2), and worst-case interior $\mathsf{U}_2$ bounds (3) across `952` pair intervals.

### N4 (Pass-1 Minor Nit) — RESOLVED COMPLETELY

- `PROOF.md` line 50 now states *"preserves every $\mathsf{MSO}$ formula of quantifier depth at most $m$ over the parameters $(\vec{x}, \vec{X})$ (including derived depth-$1$ relations)"*.

## 4. Verification Script Re-Execution & Determinism (`verify.py`, SHA8 `8c80fe17`)

- Executed `.venv/bin/python -u -B -W error targets/bojanczyk-daviaud-guillon-penelle-sreejith-lmcs2020-msop-vs-msou1/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=0` for both seeds, empty stderr, byte-identical stdout (`226` bytes).
  - Zero `__pycache__` directories created.
- Independent AST and coverage inspection confirms:
  - `3,986` AST nodes, imports strictly `['ast', 'signal', 'sys']`.
  - `0` `ImportFrom`, `0` import aliases, `0` `FloorDiv` (`//`), `0` `Div` (`/`), `0` `Pow` (`**`), `0` float/complex literals, `0` `Lambda` nodes, `0` `pow`/`random`.
  - Exactly `1` `open()` call (on `__file__`, line 20) and exactly `1` `signal.alarm(30)` call (line 410).
  - Execution tracing confirmed `15/15` functions entered (`0` unexecuted stubs).

## 5. Hygiene & Formatting Check

- **Internal/process leakage:** Clean across `TARGET.md` (exempt YAML frontmatter only), `PROOF.md`, and `verify.py`.
- **Math delimiters:** Balanced across all files (`TARGET.md`: `$$=4`, `$=152`; `PROOF.md`: `$$=36`, `$=1,384`).
- **Workspace cleanliness:** Zero `__pycache__` directories and zero stray temporary files in the target directory.

## 6. Final Verdict

**PASS** (`0` blockers, `0` minor nits). All mathematical arguments (Lemmas 1–3 and Theorem 1), source citations, scope statements, and deterministic verification checks are completely sound and ready to accept.
