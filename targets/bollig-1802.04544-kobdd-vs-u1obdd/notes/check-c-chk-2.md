# Independent Checker 2 Report (`c-chk-2`): `bollig-1802.04544-kobdd-vs-u1obdd`

- **Date (UTC):** `2026-12-17T07:33Z`
- **Verdict:** **PASS** (verbatim primary-source alignment confirmed; line-by-line audit of Lemmas 1–4 and §6 found `0` defects; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/bollig-1802.04544-kobdd-vs-u1obdd/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1802.04544v1` (`ms.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1802.04544v1`)

Checked directly in `tools/.arxiv_cache/eprint/1802.04544/ms.tex`:
- **Concluding Remarks (`L1927–1929`):**
  > `It is still open whether the complexity class \mathcal{P}(k\textup{-OBDD}), where k is a constant, is a proper subset of the complexity class that consists of all Boolean functions representable in polynomial size by unambiguous nondeterministic OBDDs with only one nondeterministic node at the beginning.`
- **Definition 1 (`L519–521`, unbounded fan-out `∨`-nodes; Appendix F `L2239–2258`):** matches `PROOF.md` L15 & §8.
- **Definition 7 (`L1143–1151`, `simple` `∨_1`-OBDD):** all 4 conditions match `PROOF.md` L17 verbatim.
- **Lemma 13 (`lem:kOBDDtransform`, `L1874`, `L2190–2259`):** `\mathcal{P}(k\text{-OBDD}) \subseteq \mathcal{P}(\vee_1^1\text{-OBDD})` for every constant `k >= 1`.
- **Alignment:** **EXACT MATCH (zero drift).** Separates `\mathcal{P}(k\text{-OBDD}) \subsetneq \bigcup_{j \ge 1} \mathcal{P}(j\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})` for every constant `k >= 1` via explicit padded address-tagged bipartite pointer jumping `g_n^*` (with `g_n^*, \overline{g_n^*}` both in linear-size simple `\vee_1^1`-OBDDs respecting `\pi_n`).

### Line-by-Line Audit Highlights
- **Lemma 1 (`b >= 8`):** All 4 inequalities (`t` odd, `1 <= t <= b/4`; `N+1 <= 2^{2b}`, `12 <= l <= 2b`, `tb < N`; `N(l+1) <= 2^{3b} < 2^{b^3} <= n`; `3tb^2 + 4b <= b^3`) verified.
- **Essentiality (`L78`):** Checked every variable `d_j`, `y_i`, `z_{i,s}` including `a' = 2^{s-1}` colliding with `z_{i'} = a'` (`y_{i'} = 0`, `w[a'] ∈ {0,1}`) and all odd `t` (`v_t ∈ {0, 2^{a'}}`, both even).
- **Lemma 2 (`simple` `∨_1^1`-OBDD upper bound):** Exact size `<= 3n + 3` (`<= 7n + 6` edges), `0` `∨`-nodes for `n = 1` and `1` root `∨`-node with distinct decision-node children for `n >= 2` (`0 ∈ A_req(u)` prevents skipping block 1; `1 <= |F_i| <= tb < N <= 2^l` ensures every reduced tree node reaches both `sink_0` and `s_{i+1}`), exact unambiguity via `i_a = i^*(a)` and `w[a] = β_a(u)`.
- **Lemma 3 (Restriction & `(2k-1)`-round simulation):** Hardwiring `d = 0^q`, `z_{j_a} = a - 1` along `π'` yields `PJ_{t,m}(A, B)` with all `Y_A` strictly before all `Y_B`; DAG bypass preserves `k`-OBDD layers and size `<= S < 2^C`.
- **Lemma 4 (Round-limited `PJ_{t,m}` lower bound):** Padding constant messages, exact rectangle decoupling for odd `j = 2s + 1` and even `j = 2s`, good-tuple collision bounds (`s(s-1)/m + s/m = s^2/m` and `(s-1)^2/m + s/m <= s^2/m`), Pinsker (`sqrt(ln 2 / 2) <= sqrt(1/2)`), double Jensen, subadditivity of conditional entropy, telescoping `ε_{t-1} <= t^3/(4m) + t sqrt(rC/(2m))`, and even-`m` conclusion all checked airtight.
- **Section 6 (`Theorem 1`):** `4t^3 <= b^3/16 <= 2^b` (`b >= 16`), `C > 2^b/(kb^2)`, and contradiction against `S <= n^c` (`b >= 64 + 16k + 2c => 2^b > 128kcb^5 > 4kcb^5`) all verified.

### Minor Non-Blocking Note
- Fix the Springer DOI typo in `TARGET.md` L50 (`s00224-019-09911-3` → `10.1007/s00224-018-9904-z`) before Gate 5 push (already noted in `#906`/`#909`).

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/bollig-1802.04544-kobdd-vs-u1obdd/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/bollig-1802.04544-kobdd-vs-u1obdd/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] obdd_and_essentiality: exh=32768, samp(2,1,1)=500, ess=144, parity(n=2..6)
  [OK] lemma3_restriction_and_simulation: orderings=30, k_obdds=30
  [OK] lemma4_exact_identities: good_tables=5, decouple_protocols=15
  [OK] lemma1_and_sec6_inequalities (b=8..249, k,c=1..50): 242 b-values
  PASS
  ```
