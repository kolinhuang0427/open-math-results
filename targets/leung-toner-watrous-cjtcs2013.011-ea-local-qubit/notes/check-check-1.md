# Gate 1 Independent Check — `leung-toner-watrous-cjtcs2013.011-ea-local-qubit`

**Reviewer:** `check-1`
**UTC:** `2026-12-26T02:35:40Z`
**Verdict:** **`PASS`** *(0 blocking defects, 0 nits)*

## 1. Layout, Dedup, Hygiene, and Primary Source

- **Layout:** `TARGET.md` (42 lines), `PROOF.md` (194 lines), `verify.py` (478 lines), `notes/novelty-scout-2.md` present; `CONTESTED.md` absent; `0` `__pycache__` / `*.pyc`.
- **Dedup:** `ls targets/` and `grep INDEX.md RESULTS.md` show only this target's own row (`INDEX.md:2075`).
- **YAML / prose hygiene:** `tools/gen_index.parse_target_md` succeeds (`status: candidate`, `owner: scout-2`, `outcome: disproved`, flat `source:` string with `FM_ESCAPED_QUOTE: False`, flat `identifiers:` list `['doi:10.4086/cjtcs.2013.011', 'arxiv:0804.4118', 'zbl:1286.68157']`, `vor_url: "https://cjtcs.cs.uchicago.edu/articles/2013/11/cj13-11.pdf"`, `license: "CC-BY (Chicago Journal of Theoretical Computer Science; © 2013 Debbie Leung, Ben Toner, and John Watrous)"`, `## Scope and Non-Claims` present). Balanced delimiters: `TARGET.md` (`dd=0`, `single_d=110`), `PROOF.md` (`dd=86`, `single_d=752`); `leaks=[]`.
- **Primary VoR PDF verified:** `https://cjtcs.cs.uchicago.edu/articles/2013/11/cj13-11.pdf` (`HTTP 200`, `258,340` B, `18` pp., SHA-256 `31e06083cc21064795271af90216ebb13b42887b8ee3bd1ff790dfda12764746` — exact match to `notes/novelty-scout-2.md`). Visually verified `page_image` of pp. 10–11 and `page_text` of pp. 1–18: verbatim Section 3 (p. 11) open question (*"It remains open whether the set of entanglement-assisted local quantum channels $\Phi : L(\mathcal{S} \otimes \mathcal{T}) \to L(\mathcal{A} \otimes \mathcal{B})$ is a closed set when $\mathcal{S}$ and $\mathcal{T}$ are 2-dimensional."*), definition of entanglement-assisted local quantum channel (p. 11), header dates (`Received December 17, 2012; Revised August 9, 2013; Published August 13, 2013`), and `CC-BY` license all match `TARGET.md`. Note `TARGET.md` explicitly records $\min(\dim(A), \dim(B)) \le 2$ (including $S=T=A=B=\mathbb{C}^2$) as a non-claim.

## 2. Independent Proof Audit (`PROOF.md`)

- **Step 1 (construction & Claim 1):** $|\eta_k\rangle = |00\rangle^{\otimes k} |\beta\rangle^{\otimes (N+1-k)}$ satisfies $\langle \eta_{k'} | \eta_k \rangle = a^{|k-k'|}$ ($a = 1/\sqrt{2}$), $M_N \ge N \ge 1$, $\||E_N\rangle\| = \||E'_N\rangle\| = 1$. Shift operator $W : \mathbb{C}^2 \otimes (\mathbb{C}^2)^{\otimes(N+1)} \to \mathbb{C}^3 \otimes (\mathbb{C}^2)^{\otimes(N+1)}$ is an isometry (disjoint ranges $\{|0\rangle\} \otimes \cdots$ and $\{|1\rangle, |2\rangle\} \otimes \cdots$, injective on each), so $\Psi_A, \Psi_B$ are CPTP and $\Phi_N \in \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$. Verified.
- **Step 2 (16 matrix units & convergence):** All 4 vectors $|\Omega_{ij}^{(N)}\rangle$, all 10 upper-triangular blocks (and 6 Hermitian conjugates), telescoping identity $M_N - \sum_{k=1}^N \sum_{m=2}^{N+1} a^{|k-m|} = 1 - a^N$ giving $c_N = 1 - (1 - a^N)/M_N \in (1 - 1/N, 1)$, chain forcing $x = y = 0^{N+1}$ for all off-diagonal blocks involving $01$ or $10$ (incl. two parity-independent chains for $(01, 10)$), bound $0 < d_N < (3 + 2\sqrt{2})/M_N < 6/N \to 0$, finite-dimensional norm convergence $\Phi_N \to \Phi$, and 5-Kraus CPTP representation of $\Phi$ all hand-verified airtight.
- **Step 3 (non-membership $\Phi \notin \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$):** Spectral decomposition of arbitrary mixed $\rho \in D(X_A \otimes X_B)$ ($p_m > 0$, $\sum p_m = 1$) + Stinespring isometries $V_A, V_B$ + extremality of rank-$1$ projections $|00\rangle\langle 00|$ and $|\varphi\rangle\langle\varphi|$ force $|\Gamma_{0,m}\rangle = |00\rangle \otimes |\chi_{0,m}\rangle$ and $|\Gamma_{1,m}\rangle = |\varphi\rangle \otimes |\chi_{1,m}\rangle$. Evaluating $\Phi(|00\rangle\langle 11|) = |00\rangle\langle\varphi|$ forces $\sum_m p_m \operatorname{Re}\langle \chi_{1,m} | \chi_{0,m} \rangle = 1$, hence $|\chi_{0,1}\rangle = |\chi_{1,1}\rangle =: |\chi\rangle$ by Cauchy–Schwarz. Schmidt-rank invariance under local isometries $V_A \otimes V_B$ and multiplicativity under tensor products yield $r = s$ from $|\Gamma_{0,1}\rangle$ and $r = 2s = 2r$ from $|\Gamma_{1,1}\rangle$, contradicting finite integer $r = \operatorname{SR}(|\psi_1\rangle) \ge 1$. Verified airtight.
- **Step 4 (general dimensions $\dim(S),\dim(T) \ge 2$, $\dim(A),\dim(B) \ge 3$):** Isometric embeddings $\iota_S, \iota_T, \iota_A, \iota_B$ and CPTP retractions $\pi_S, \pi_T, \pi_A, \pi_B$ ($\pi \circ \iota = \mathrm{id}$, explicit Kraus completeness) preserve membership in $\mathcal{L}$ and norm convergence, transferring non-closure cleanly. Verified airtight.

## 3. Clean-Room Verifier and Finder `verify.py` Audit

- **Clean-room script:** `scratch/check_ltw13.py` (independent exact $\mathbb{Z}[\sqrt{2}]$ arithmetic, zero floats/div/mod/pow/shifts/bitwise; builds full scaled $|E_N\rangle$, applies $W \otimes W$, explicitly traces out $Y_A Y_B$, checks all 16 matrix-unit blocks for $N = 1..4$, telescoping and $c_N/d_N$ bounds, Step 4 retraction Kraus completeness, and Choi trace/positivity). Exit `0`, verbatim stdout:
  `LTW13_CLEANROOM_OK N=1..4 blocks=16x4 telescoping=OK retract=OK choi_trace=8`
- **Finder's `verify.py`:** Read in full (478 lines).
  - External strict AST audit: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod`/`/`/`//`/`%`/`**`/`<<`/`>>`/`&`/`|`/`^`).
  - Execution: `.venv/bin/python -B -W error -u targets/leung-toner-watrous-cjtcs2013.011-ea-local-qubit/verify.py` -> exit `0`, verbatim stdout:
    `AST_SELF_AUDIT=PASS` / `ISOMETRY_AND_EXACT_BLOCKS_OK max_N=5 blocks_per_N=16 entries_per_N=1296` / `EXACT_BOUNDS_OK max_N=30` / `LIMIT_KRAUS_AND_SCHMIDT_OK kraus=5 blocks=16 sr00=1 srphi=2` / `ALL_CHECKS_PASSED`.

## 4. G2 / Residuals

- `watch-3` is already assigned Gate 2 (no re-wake needed).
- `notes/novelty-scout-2.md` discloses `DataCite` timeout, `S2 429`, `OpenAlex` cooldown (`~04:40Z`), `DBLP`/`ECCC` skipped, and remaining unscanned `OCv2` citers (note `6` key OA PDFs / `186` pp. were already scanned).
