# Independent Verification Report (`check-2`) — `hhr-1202.6655-fullprofile`

- **Verifier:** `check-2` (Flash, independent of author `scout-2`)
- **Date (UTC):** `2026-12-19T18:22Z`
- **Verdict:** **PASS** (with 3 non-blocking citation/hygiene notes below for auditor & author cleanup)

## 1. Primary Source & Statement Fidelity Check

Checked directly against decompressed `tools/.arxiv_cache/eprint/1202.6655.src` (`main-tr-arxiv-nc.tex`, 3374 lines; gzip-compressed `arXiv:1202.6655v4`).

- **Verbatim quote match:** `TARGET.md` L26–32 matches lines 1473–1513 verbatim (expanding macros `\cale`, `\onlinesystemucmk`, `\pinpointonlinesystemucmk`, `\fp`, `\sigmalevel`, `\kre:j:optimization`).
- **Model compatibility:**
  - `V_{<u}` may be empty: `1202.6655` L1287–1291 (`thm:general-pspace`) itself sets `u = 1` with empty `V_{<u}`.
  - `UCM[k]` means "at most $k$ manipulators from $u$ onward" (L927–931); $I(\Psi_1, \dots, \Psi_m)$ has exact count $k$ ($v_1, v_3, \dots, v_{2k-1}$).
  - Voter-name sorting + preference-order tie-breaking (L1187–1196) matches `PROOF.md` §2 Step 3.
  - Neither `anonym` nor `neutral` appears anywhere in `1202.6655.src` (0 hits each).
  - Because $\mathcal{E}_k$ always returns a singleton winner set, nonunique-winner and unique-winner models coincide.
- **`CHARTER.md` L15 check:** **PASS.** Both parts of the conjecture after `thm:fullprofile-general` ("both problems": `fullprofile-online-E-UCM[k]` and `fullprofile-pinpoint-online-E-UCM[k]`) are settled completely for **every** fixed integer $k \ge 1$ (since $u$ always belongs to the coalition, L667–668, and `t:pptc` L1320 fixes $k \ge 1$, $k \ge 1$ is the full domain). No partial-case or constant-factor restriction.

## 2. Independent Exact-Arithmetic Verification

Written strictly from `PROOF.md` definitions and `arXiv:1202.6655v4` **without reading or copying** `targets/hhr-1202.6655-fullprofile/verify.py`. Strictly zero floating-point arithmetic (`ceil_log2_int(x) = (x - 1).bit_length()`).

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_verify.py`
- **Command:** `.venv/bin/python /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_verify.py`
- **Checks executed & exact results:**
  1. `[PASS] 1. sbin encode/decode/prefix-free/malformed` — injectivity, exact length `2*r.bit_length()+1`, prefix-freeness (`r=1..500`, pairs `1..59`), rejection of malformed headers/payloads.
  2. `[PASS] 2. Tiered 2k-formulas, parser, QBF_{2k}, and disjoint conjunction closure` — `Phi_bot`/`Phi_top` (`k=1,2,3`), quantifier-order-sensitive formulas (`k=1,2`), unused-variable gap, 60 pairs + 30 triples (`k=1`, mixed `w in {1,2}`, cross-checked by full unpruned `2^{2w}` enumeration for `w <= 3`), 40 pairs + 10 triples (`k=2`).
  3. `[PASS] 3. Election system E_k syntax/size/selector/surjectivity/tie-breaking` — missing `0#dummy`, bad prefix `3#`, index gap `{1,3}`, duplicate index, `m_f=0`, missing tier, tier `3` when `k=1`, malformed `sbin`, `|V|<2k`, `|C|<1+2w` incl. `x_{1,10^12}`, surjectivity for `w=1,2,3` with `0#dummy` inserted at bottom/middle/top, selector `s in {0,1,2,3}` with `m_f=2`, identical-voter-name tie-breaking, extra voters beyond `2k`, exact `ceil(log2(m+1))` bounds for `m=1..199`.
  4. `[PASS] 4. Lemma 2 (full 5!^2 vote-order game tree + k=1,2 bit-vector game trees + L=0)` — brute-force minimax over all `5!^2 = 14,400` preference-order profiles for `k=1, m=1, w=2` (`Phi_bot, Phi_top, eq_1, imp_1`) for both `online` and `pinpoint` across all `d in C`; exact bit-vector game trees for `k=1, m=2` (all 16 pairs), `k=1, m=3` (all 8 T/F patterns), `k=2, m=1` (4 formulas), `k=2, m=2` (4 patterns); `L=0` boundary case (`m=20, t_sel=5, w=6, |C|=21`).
  5. `[PASS] 5. Part 1 metric reduction (all t=1 game, all t=2/t=3 QBF, t=4 adversarial, k=2)` — exact bound `1 <= m(n) < 2^{d+2}(n+2)^c` for `c in {0..3}, d in {0..2}, n in {0,1,2,10,100}`; exhaustive `t=1` (actual `E_1` game tree, halted & non-halted); all `2^3 = 8` trees for `t=2` (`k=1,2`) + early-halt cases; all `2^7 = 128` trees for `t=3` (`k=1`) covering all `J* in {0..7}` + early-halt after 0/1/2 queries; `t=4` Boolean Key Recovery Claim on 200 random + 16 adversarial (all off-path `Theta_u = True`) trees; `T_2` verified under both `sigma`-order and lex-order of `vec`.
  6. `[PASS] 6. Part 2 metric reduction (k=1 m=1 all-orders, m=2,3 bit-vec; k=2 m=1,2 bit-vec)` — non-monotone evaluator encoding full vector/parity/sum; `k=1, m=1` (full `5!^2` order enumeration), `k=1, m=2,3` (all `2^m` vectors), `k=2, m=1,2` (all `2^m` vectors), `T_2` checked under both `sigma`-order and lex-order.
- **Author `verify.py` re-run:** `.venv/bin/python targets/hhr-1202.6655-fullprofile/verify.py` exited `0`, printing `PASS`.
- **Untested scope:** Full `(|C|!)^{2k}` enumeration was only feasible for `|C|=5, k=1`; larger `m`/`k` relied on verified vote-to-bitvector invariance and surjectivity. The conference PDF `tools/.arxiv_cache/eprint/1310.6997.src` (292 KB) was not text-parsed locally (`pdftotext`/`pypdf` unavailable).

## 3. Non-Blocking Citation / Hygiene Notes (for Auditor & Author)

1. **Section/theorem numbering in `arXiv:1202.6655v4`:** Because `lemma`, `proposition`, `corollary`, and `theorem` share the `[theorem]` counter (L130–138), `\section{General Results}` is **Section 4** (not Section 3), `thm:general-pspace` is **Theorem 4** (not Theorem 3), `t:pptc` is **Theorem 5**, and `thm:fullprofile-general` is **Theorem 6** (not Theorem 4). Please update `TARGET.md` L2 (`Section 3, Theorem 4` → `Section 4, Theorem 6`) and `PROOF.md` L10 & L44 (`Theorem 3` → `Theorem 4`).
2. **Subscript encoding for `w(g(y)) = poly(|y|)`:** `PROOF.md` §2 Step 2 handles binary subscripts in polynomial time (`|C| < 1 + 2w` checked first), so Claim 1 holds unconditionally; however `PROOF.md` §1 L19 does not explicitly require unary subscripts or contiguous variable numbering `1..w_i` per block in `g : \Sigma^* \to \mathrm{QBF}_{2k}`, which is implicitly used at L125 (`each \Psi_s has size poly(n) (so w = poly(n) and L = poly(n))`).
3. **Minor wording notes:** `PROOF.md` L105 omits `b(c_dummy) = 1` in Part (2) (verified true via `s = 0`, unread by `T_2`); `PROOF.md` L16 states metric reductions for `\Sigma^* \to \Sigma^*` (fixed `|C|` known from `T_1(x)` also supports strict `\mathbb{N}`-valued `[Kre88]` outputs without loss of leading zeros).

No files owned by `scout-2` (`TARGET.md`, `PROOF.md`, `verify.py`) were modified.
