# Gate 1 Independent Check — `check-1` (R2 PASS)

- **Target:** `targets/haddad-1104.0291-pi2-reach-expspace/` (`arXiv:1104.0291v2`, *Petri Nets 2011* LNCS 6709:288–307; *Fund. Inf.* **122**(1–2):147–172, 2013, `doi:10.3233/FI-2013-786`)
- **Verdict:** **R2 PASS** (R1 -> R2 fixes `#2150` verified closed; core theorem and proofs 100% mathematically sound & clean-room verified).

## 0. R2 Re-Check (`#2150`)

- `PROOF.md` L76: verified exact per-`u` net counts `(m_a, m_b, m_c, m_d, m_e, m_f, m_g) = (1, 1, e_k, e_{k-1}, e_{k-1}-1, 1, 1)` in `[0, m_u]`, level `k-1` macro-invocation vector `(+1, +e_{k-1}, -e_{k-1}, -1)`, and zero-test order `\sigma_{i,n}^-\sigma_{i,n}` (draining `B_{i,n}` and `p_t` to `0` then refilling).
- `PROOF.md` L89: Ref [4] DOI `10.1016/j.peva.2004.08.004` added.
- `verify.py` L313, L345–409: per-`u` tracking added (`mu = {"t0": 1, "a": 1, "b": 1, "c": ek, "d": e_small, "e": e_small - 1, "f": 1, "g": 1}`), zero-test order flipped to `sigma(i, n, -1); sigma(i, n, 1)` (L396–397), `build_explicit_N0_pi2()` renamed, L313 comment corrected.
- Re-ran `.venv/bin/python -B -W error -u targets/haddad-1104.0291-pi2-reach-expspace/verify.py`: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`. External AST audit: imports `ast`, `collections`, `os`, `fractions.Fraction`; `AST_BAD_OPS: []`; `AST_BAD_CALLS: [(554, 'open')]` (self-AST check only). *(Harmless note: unused `ek` at `verify.py` L359.)*

---

## R1 Archive (original check)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- Extracted `tools/.arxiv_cache/eprint/1104.0291v2.src` to scratch (`src_1104/`) and verified verbatim:
  - `sect2_pi2nets.tex` L436–439 ($\Pi^2$-net definition): exact match (`\pideux` = $\Pi^2$).
  - `sect3_qanalysis.tex` L512–513 (closing remark after `prop:coverability`): exact match.
  - `sect6_conclusion.tex` L24–25 (final sentence of `Perspectives`): exact match.
  - `sect2_pi2nets.tex` L44–46 (symmetric), L235–243 (`{}^\bullet t \neq t^\bullet`, distinct pairs), L292–296 (complexes, reaction graph), L299–305 (WR / $\Pi^1$-net), L341–347 (deficiency), L351–362 (witness), L386–389 (`pr-equiv`, citing `MairesseNguyen09` Prop. 3.9): all match `PROOF.md` §1.
  - `sect3_qanalysis.tex` L387–426 ($\sigma_{i,k+1}$ transitions) and L475–505 (`p_t` witness-place attachment): checked (noting harmless typos in the source paper itself: L404/407/410/413 `(j+1)e_k B_i` shift, L409 `(e_k-1)b_1` for `(e_k-j)b_1`, and L494 `\sigma_{4,n-1}` for `\sigma_{4,n-1}^-`). Note: `mminit.eps`, `mmgen.eps`, `mmfill.eps`, `mminst.eps` could not be rendered locally (`gs`/`pdftoppm` absent, `qlmanage` hung and was canceled), so verification used the explicit equations and prose in `sect3_qanalysis.tex`.
- **DOI CSL-JSON (`doi.org`, HTTP `200`):**
  - `10.3233/FI-2013-786`: Haddad, Mairesse, Nguyen, *Fundamenta Informaticae* **122**(1–2):147–172 (2013). Match.
  - `10.1016/0001-8708(82)90048-2`: Mayr & Meyer, *Advances in Mathematics* **46**(3):305–329 (1982). Match.
  - `10.1145/800113.803630`: Cardoza, Lipton, Meyer, *STOC '76*, pp. 50–54 (1976). Match.
  - CrossRef bibliographic lookup for Ref [4] (`Haddad05`, matching `pi2.tex` L258–261): `10.1016/j.peva.2004.08.004`, *Performance Evaluation* **59**(4):313–336 (2005). Match.
- **`tools/isitsolved_watch.py query --no-fail`:** `"1104.0291"` -> `{}` (prior); `"Haddad"` -> `1` unrelated (`IIS-C-2480`, Eslahchi–Rafiey); `"Mairesse"` -> `{}`; `"Nguyen"` -> `16` unrelated.
- **`CHARTER.md` L15:** Full conjecture settled (general unbounded $\Pi^2$-net reachability is `EXPSPACE`-complete).

## 2. Independent Proof Audit & Clean-Room Exact Verification

- **Lemma 1 & Corollary 1 (Upper bound):** Airtight. Fresh generator $e \notin P$ preserves $e$-coefficient $= 1$ and makes all defining-relation words strictly nonempty even when ${}^\bullet t = \mathbf{0}$ or $t^\bullet = \mathbf{0}$. Reverse-rule lifting along a directed cycle path $t_1,\dots,t_r$ ($r \ge 1$) in the strongly connected component works for all $x \ge t^\bullet$. Mayr–Meyer [2] yields `EXPSPACE` membership (for binary-encoded exponents too; cf. `[Haddad05]` cited at `sect3_qanalysis.tex` L304–305).
- **Lemma 2 (Lower bound):** Airtight. Adding $\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1$ and unit-weight self-loop-free pairs $t_1, t_1^-, t_2, t_2^-$ yields $|\mathcal{C}'|=|\mathcal{C}|+3$, $\ell'=\ell+1$, $\mathrm{rank}_{\mathbb{Q}}(W')=\mathrm{rank}_{\mathbb{Q}}(W)+2$, $\delta(\mathcal{N}')=\delta(\mathcal{N})=0$; explicit witness formula $\mathrm{wit}'(c) = \mathrm{wit}(c) - \mathrm{wit}(c)_{q_f}(e_{\mathrm{flag}_0}+e_{\mathrm{flag}_1})$ verified exact against every column; least-index argument for $k$ (`t_2`), $j < k$ (`t_1`), and $\tau_1,\dots,\tau_{j-1} \in T$ handles all markings $m_0 \in \mathbb{N}^P$ (including $m_0(q_f) \ge 1$ and $m_0(q_f) = 0$) and returns $m \xrightarrow{\sigma^-} m_0$ by symmetry.
- **Corollary 2 (`prop:coverability`):** Core claim is valid (and `p_t` balance genuinely holds!), **but `PROOF.md` L76 contains 2 factual inaccuracies** (required fixes below).
- **Clean-room verifier** (written & run *before* reading author `verify.py`):
  `scratch/clean_check_haddad.py` (`.venv/bin/python -B -W error -u`, exit `0`, zero float, pure `int`/`Fraction`):
  - `LEMMA1_PASS cases=7 3bit_counter_wit=PASS` (incl. non-symmetric WR 3-cycle, multi-weight non-symmetric WR, birth–death empty complex, disconnected 2-component, self-loop + cycle, 3-cycle with empty bag, 3-bit counter + exact `sect3_qanalysis.tex` L93–94 witnesses, and constructive reverse-path lifting on every reachable marking).
  - `LEMMA2_PASS cases=10 neg_fig1_def=1` (empty $T$ with $m_0(q_f)\in\{0,1\}$, transfer cov/uncov, multi-step symmetric $\Pi^2$, `m_0(q_f)=2`, `nodota`-like, 3-bit counter, old self-loop, explicit `wit'(c)`, least-index proof invariant on shortest paths, and negative test on Fig. 1 preserving deficiency `1`).
  - Full explicit `N_0`..`N_n` nets built with per-transition `p_t` places for `n = 0, 1, 2` (`e_0=2, e_1=4, e_2=16`), checking symmetry, WR, deficiency `0`, exact `±e_{p_t}` witnesses, full `mmfill` (`\sigma_{1,n}, \dots, \sigma_{4,n}`), and true-order zero-tests (`\sigma_{i,n}^-\sigma_{i,n}` for `i=1..4`):
    - `MM_NET_PASS n=0 places=14 trans=8 def=0 en=2 min_pt=0`
    - `MM_DELTA n=1 k=1 i=1: a=1 b=1 c=4 d=2 e=1 f=1 g=1 (e_{k-1}=2, e_k=4)`
    - `MM_NET_PASS n=1 places=68 trans=64 def=0 en=4 min_pt=0`
    - `MM_DELTA n=2 k=2 i=1: a=1 b=1 c=16 d=4 e=3 f=1 g=1 (e_{k-1}=4, e_k=16)`
    - `MM_DELTA n=2 k=1: i1_a=1 i2_a=4 i3_a=-4 i4_a=-1`, `k=0: t0_1=0 t0_2=0 t0_3=0 t0_4=0`
    - `MM_NET_PASS n=2 places=122 trans=120 def=0 en=16 min_pt=0`
    - `CLEANROOM_HADDAD_PASS`

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Executed `.venv/bin/python -B -W error -u targets/haddad-1104.0291-pi2-reach-expspace/verify.py`: exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (Suites 1–4).
- External AST audit: imports `ast`, `collections`, `os`, `fractions.Fraction`; `AST_BAD_OPS: []`; `AST_BAD_CALLS: [(543, 'open')]` (self-AST check only). Zero float, zero cheating/tautologies.

## 4. Required Fixes (R1 -> R2)

1. **`PROOF.md` L76 — `t_{u,i}` multiplicity:** Change `"adds +1 to \Delta_{k,i}"` to state the exact net counts `(m_a, m_b, m_c, m_d, m_e, m_f, m_g) = (1, 1, e_k, e_{k-1}, e_{k-1}-1, 1, 1)` for `t_{u,i}` in `\sigma_{i,k}` (`k >= 1`), with every intermediate count staying in `[0, m_u]` (and note that at level `k-1`, `(+1, +e_{k-1}, -e_{k-1}, -1)` counts macro-invocations of `\sigma_{j,k-1}`, i.e., `m_u` times that vector per transition `t_{u,j}`).
2. **`PROOF.md` L76 & `verify.py` L384–386 — zero-test macro order:** Change `"every subsequent zero-test invokes \sigma_{i,n}\sigma_{i,n}^-"` to `"\sigma_{i,n}^-\sigma_{i,n}"` (since after `mmfill`, `B_{i,n} = e_n` and `p_t = +m_u`, so a zero-test drains `B_{i,n}: e_n -> 0` and `p_t: +m_u -> 0` via `\sigma_{i,n}^-` first, then refills via `\sigma_{i,n}`, matching `sect3_qanalysis.tex` L490–492), and flip `verify.py` L385–386 to `sigma(i, n, -1); sigma(i, n, 1)`.

## 5. Optional Non-Blocking Polish

- `verify.py` L21 & L398: `build_explicit_N0_N1_pi2()` builds only `N_0` (rename or include `N_1`); `verify_pt_schedule()` tracks one counter per `(k, i)` without per-`u` multiplicities or `B/C/F/S/Q` markings.
- `verify.py` L313: comment says `shared complex` on `pt_net` (private `pt1, pt2` make complexes distinct).
- `PROOF.md` L89: optionally add `doi:10.1016/j.peva.2004.08.004` to Ref [4].
