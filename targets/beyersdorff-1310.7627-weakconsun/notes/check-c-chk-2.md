# Independent Checker 2 Report (`c-chk-2`): `beyersdorff-1310.7627-weakconsun`

- **Date (UTC):** `2026-12-17T06:54Z`
- **Verdict:** **PASS** (exact verbatim primary-source match; independent exact-arithmetic verification of `k = 0, 1, 2, 3, 4` passed 100%; 2 minor non-blocking wording/typo notes in `COUNTEREXAMPLE.md`)
- **Independence attestation:** `targets/beyersdorff-1310.7627-weakconsun/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1310.7627v2` §4.4 (`L2466–2487`) and `COUNTEREXAMPLE.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1310.7627v2`)

Checked directly in `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`L2466–2487`):
- **`def:minconsis` (`L2466–2468`):** `\PP \sse \Pass` nonempty with `\var(\PP) \sse \var(F)` and `\bot \notin \vp * F` for all `\vp \in \PP` (source typo writes `\Pass` for `\PP`, as noted in `TARGET.md` L31; otherwise no unsatisfiable `F` could admit any minimally consistent set, contradicting `lem:charPIcons`).
- **Chain length (`L2469`):** `|K| - 1`.
- **`def:weak-consistency` (`L2471–2473`):** For `k \in \NNZ` and `F \in \Usat`, `\PP` is minimally consistent for `F`, minimum length of a maximal chain in `\PP` is `\ge k`, and for every non-maximal `\vp \in \PP`, every `v \in \var(F) \sm \var(\vp)`, and every `\ve \in \{0,1\}`, there is `\vp' \in \PP` with `\vp \cup \pao v\ve \sse \vp'`. Gaps explicitly permitted (`L2475`).
- **`que:weakconsun` (`L2485–2487`):** `For $F \in \Usat$ and $k \in \NNZ$, is the set of weakly $k$-consistent sets of partial assignments for $F$ closed under non-empty union?`
- **Alignment:** **EXACT MATCH (zero drift).** Counterexamples refute the claim for **every** `k \in \NNZ` (including `k = 0` on `A_2` and `k \ge 1` on `A_{k+2}`).

### Minor Non-Blocking Notes in `COUNTEREXAMPLE.md`
1. **L57 (general `k >= 1` proof, chain length):** Says "e.g., `\varphi \cup \langle c \mapsto 0 \rangle` has size `k` and is neither a subset of `\theta_0` nor of `\theta_1`". If `c \in \mathrm{var}(\varphi)` already, take instead `\varphi \cup \langle v \mapsto 0 \rangle` for any `v \in V \setminus \mathrm{var}(\varphi)` (nonempty since `n(\varphi) = k - 1 < k + 2 = |V|`); since `c \in \mathrm{var}(\varphi)` and `c \notin \mathrm{var}(\theta_0) \cup \mathrm{var}(\theta_1)`, it still lies in `\mathcal{P}_2`.
2. **L79 (remark):** States `|\mathcal{P}_1| = 211` for `k = 3, |V| = 5`; exact value is `\sum_{i=0}^3 \binom{5}{i} 2^i = 1 + 10 + 40 + 80 = 131` (`211` includes size `4`).

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/beyersdorff-1310.7627-weakconsun/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-weakconsun/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] k=0 (A_2): |P1|=1 (chains=1, len=0..0), |P2|=1 (chains=1, len=0..0), union FAIL (missing_ext:pa=[],add=(a,1))
  [OK] k=1 (A_3): |P1|=7 (chains=6, len=1..1), |P2|=6 (chains=5, len=1..1), union FAIL (missing_ext:pa=[('a', 0)],add=(c,0))
  [OK] k=2 (A_4): |P1|=33 (chains=48, len=2..2), |P2|=30 (chains=44, len=2..2), union FAIL (missing_ext:pa=[('a', 0), ('b', 0)],add=(x1,1))
  [OK] k=3 (A_5): |P1|=131 (chains=-1, len=3..3), |P2|=126 (chains=-1, len=3..3), union FAIL (missing_ext:pa=[('a', 0), ('b', 0), ('x1', 0)],add=(x2,1))
  [OK] k=4 (A_6): |P1|=473 (chains=-1, len=4..4), |P2|=466 (chains=-1, len=4..4), union FAIL (missing_ext:pa=[('a', 0), ('b', 0), ('x1', 0), ('x2', 0)],add=(x3,1))
  PASS
  ```
  *(Exhaustive `F \in \mathcal{USAT}` check on all `2^{k+2}` total assignments; exact Hasse-diagram DP for `min/max` maximal-chain length across all `k = 0..4`, cross-checked against full enumeration of every maximal chain for `k = 0, 1, 2`; exact Section 1 set equality for `k = 1`.)*
