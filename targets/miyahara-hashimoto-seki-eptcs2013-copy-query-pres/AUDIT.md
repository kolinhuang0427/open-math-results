# Blind Adversarial Audit (Pass-2): `miyahara-hashimoto-seki-eptcs2013-copy-query-pres`

**Verdict (Pass-2):** `PASS` (`blockers=0`, `nits=0`)

**Audited file SHAs (Pass-2):**
- [TARGET.md](TARGET.md): `6fb292c5a8310bcd31f473c88ee5e95dfc759985d4f32627648b108aa406c8cb` (`sha8=6fb292c5`, `46` lines, `2,849` B)
- [PROOF.md](PROOF.md): `1f9f929f9913f53712f50fbcfde5684792fb28d4829a00d39d9c8ac8b6984915` (`sha8=1f9f929f`, `202` lines, `27,097` B)
- [verify.py](verify.py): `a85bf0ccbb9cc7d2a9969fd2c4fe6616b00b7243ee39e0d9cf9e2fac014f4e30` (`sha8=a85bf0cc`, `627` lines, `23,140` B, `5,010` AST nodes)

---

## 1. Resolution of Pass-1 Blockers and Nits

All Pass-1 blockers (`B1–B2`) and non-blocking nits (`N1–N4`) have been cleanly resolved with zero regressions:

- **B1 (`RESOLVED` — [verify.py](verify.py) raw line ref & leaked LaTeX label + metadata sync):**
  - Replaced raw source line reference at L313 with `# Check pairwise distinctness of every tuple in S (Section 2.3, p. 29)`.
  - Replaced all occurrences of `Eq. (qp)` / `eq_qp=OK` with VoR equation numbering `Eq. (2)` (L7, L486) and `eq_2=OK` (L528), matching *EPTCS* **134**, Section 2.4, p. 30.
  - Synchronized [verify.py](verify.py) SHA-256 (`a85bf0ccbb9cc7d2a9969fd2c4fe6616b00b7243ee39e0d9cf9e2fac014f4e30`), line count (`627`), byte size (`23,140` B), AST node count (`5,010`), and `0` floor-division count across both [PROOF.md](PROOF.md) L6 and [TARGET.md](TARGET.md) L46.
- **B2 (`RESOLVED` — [TARGET.md](TARGET.md) internal pipeline metadata):**
  - Removed internal YAML fields (`batch`, `signal`, local cache path `vor_pdf_cache`) and stripped the body candidate-stage status tag from `## Resolution Summary (Weak Query Preservation Only)` (L43). Only the two mandatory `gen_index.py` YAML keys (`status: candidate`, `owner: scout-1`) remain.
- **N1–N4 (`RESOLVED`):**
  - **N1:** Updated [verify.py](verify.py) L444 comment to `# Subtree-deletion domain intersection and r_1(#) rejection checks`, matching the actual suite checks accurately.
  - **N2:** Removed dead helper `wrap_str` and its dummy assertion from `build_dtv`.
  - **N3:** Aligned [PROOF.md](PROOF.md) Section 1 notation verbatim with VoR Section 2.1–2.2 (pp. 28–29): $\mathrm{LT}^V$ (L14) and $T_\Sigma^{(\mathbb{N})}, T_\Delta^{(\mathbb{N})}$ (L12, L16).
  - **N4:** Added Section 5 item 3 ([PROOF.md](PROOF.md) L202) noting the March 2015 *IEICE Trans. Inf. & Syst.* Vol. **E98-D**, No. 3, pp. `512–523` journal version (functional extended *linear* transducers with regular look-ahead, still non-copying) with transparent disclosure that the paywalled full text was not inspected directly.

---

## 2. Primary-Source Alignment & Mathematical Verification

- **Compiled VoR PDF verified (all 11 pages, Pass-1 & Pass-2):** Cached *EPTCS* **134** (`arXiv:1311.5572v1`) PDF (`332,615` bytes, SHA-256 `b77e543b02e4ce169554f5df25f8194d4c2f09f86e5c7d9e5154a1b684c7be40`, `doi:10.4204/EPTCS.134.4`, `CC-BY` on PDF p. 1) matches [TARGET.md](TARGET.md) verbatim on authors/order (Kazuki Miyahara, Kenji Hashimoto, Hiroyuki Seki), title, venue, license, and Section 5 *Future Work* quote (p. 36 / PDF p. 10).
- **Proof integrity ([PROOF.md](PROOF.md), Sections 1–5):**
  - Theorem 1 establishes undecidability of weak run-based $n$-ary node query preservation for copying deterministic top-down data tree transducers $\mathrm{DT}^V$ for every fixed $n \ge 1$ (copying height $1$, no regular look-ahead, no nondeterminism, value copying only at root and dummy leaves $d_2, \dots, d_n$, using value-erasing and subtree-deleting rules explicitly allowed in VoR Section 2.2, p. 29).
  - Verified determinism, disjoint ranked alphabets for all $n \ge 1$, exact subtree-deletion domain intersections ($p_L \cap p_R$, $p_{\mathrm{preL}} \cap p_{\mathrm{preR}}$), $r_1(\#)$ rejection, exact $T(L_0)$ and $T(L_1)$ characterizations, reducedness and pairwise distinct state tuples of both $Q = (A, S)$ and $Q' = (A', S')$, exact Eq. (2) (`=`) on NO-PCP instances, and the pigeonhole subset-collision ($S_L(a_1) = S_L(a_2)$, $1 \le a_1 < a_2 \le 2^{|P'|} + 1$) run-splicing contradiction on $t_{\neq}, t_=$ with distinct values $\vec{\nu} = (0, 2, \dots, n) \in \mathbb{N}^n$ for YES-PCP instances.
  - Scope limitations (**strong** query preservation and proper-output-only $\mathrm{DT}^V$ left open) are accurately stated in both [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md).

---

## 3. Verifier Exactness, Determinism & Hygiene

- **AST & purity ([verify.py](verify.py)):**
  - `627` lines, `23,140` B, `5,010` AST nodes, imports `['ast', 'signal', 'sys']` only (`ImportFrom = []`, no aliases), `0` `/`, `0` `//`, `0` `**`, `0` `float`/`complex`, `0` forbidden calls, `open(__file__)` count `1`, `signal.alarm(30)`.
- **Execution & determinism:** Ran `.venv/bin/python -u -B -W error targets/miyahara-hashimoto-seki-eptcs2013-copy-query-pres/verify.py` with `PYTHONHASHSEED=1` and `2`:
  - `RC=[0, 0]`, `DET=True`, empty stderr, `0.97–1.00`s per run, `NO_PYCACHE=OK`.
  - Stdout: `SUITE1_L0_DOM=PASS pairs=930 del_inter=OK r1_hash_rej=OK`, `SUITE2_PCP=PASS no_pcp_words=62 eq_2=OK yes_pcp_splice=OK`, `SUITE3_NARY=PASS n=1..4 distinct_vals_and_pos=OK`, `SUITE4_NEG=PASS nc1_r1_hash=OK nc2_no_diag=OK nc3_yes_viol=OK nc4_strong_fails=OK`, `AST_AUDIT=PASS imports=ast,signal,sys nodes=5010 div=0 pow=0 float=0 cli=0`, `OVERALL=PASS`.
- **Hygiene & balance:** [TARGET.md](TARGET.md) (`0` display / `20` inline), [PROOF.md](PROOF.md) (`48` display / `1014` inline), and [verify.py](verify.py) have balanced math delimiters, zero raw TeX/source/line refs, zero leaked LaTeX labels, zero non-exempt pipeline metadata, zero sibling repo slugs, and `NO_PYCACHE=OK`.

---

## 4. Blockers & Nits

- **Blockers (`0`):** None.
- **Nits (`0`):** None.
