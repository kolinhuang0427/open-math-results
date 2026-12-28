# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/korovin-cs0207068-unary-kbo/` (`arXiv:cs/0207068v1`, *ICALP 2001* LNCS **2076**:979–992, `doi:10.1007/3-540-48224-5_79`; *ACM TOCL* **6**(2):361–388, Apr. 2005, `doi:10.1145/1055686.1055692`; `korovin_voronkov_kbnp.tex` `L2305–2307`)
**Verdict:** **PASS (R2)** — both required fixes (`TARGET.md` CrossRef page ranges + relative links, and `PROOF.md` Lemma 4(b) `|T_M^+(W_h)| ≥ k` + Lemma 5 Case 4 Claim 0 proof) and all 3 optional polish nits verified closed (`verify.py` unchanged, exit `0`, `IMPORTS: []`, `AST_BAD: []`, `PASS`).

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:cs/0207068` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2002-07-17; 27 pages; `korovin_voronkov_kbnp.tex`, 2684 lines).
- Verbatim open problem (`L2301–2307`) and definitions (`L265–295`, `L322–334`, `L384–399`, `L429–434`, `L476–552`, `L2016–2031`) match `TARGET.md`. Pure ordering constraints (`=_{TA}`, `≻`, plus optional `⪰`) match `L2016–2031` and `L2305–2307` (`CHARTER.md` L15 compliant: full membership in `P` for every fixed unary signature, weight function, and compatible precedence).
- **Required Fix #1 (`TARGET.md` L2, L18, L41):**
  - CrossRef `https://api.crossref.org/works/10.1145/1055686.1055692` returns `volume: '6'`, `issue: '2'`, **`page: '361-388'`**, Apr. 2005 (not `272–297`).
  - CrossRef `https://api.crossref.org/works/10.1007/3-540-48224-5_79` returns **`page: '979-992'`**, 2001 (not `974–985`).
  - `TARGET.md` L41 uses local `file:///Users/kolin/...` links — change to relative `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`.

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `PROOF.md` before viewing author `verify.py`.

- **Claim 0 (`PROOF.md` L26–33):** Airtight (Bézout + remainder reduction mod $b_1$).
- **Step 1 / Lemma 1 (`PROOF.md` L37–81):** Sound (equality elimination, spanning-forest bound, `lcp` preprocessing of `u(x_i) ≻ v(x_i)` incl. `f^q(t) ≻ t`). (Minor nit: `L51` says `≤ |C|` while `L54` correctly gives `≤ |C| + 1` for ground terms.)
- **Step 2 / Lemma 2 (`PROOF.md` L85–119):** Airtight (`|T_M^+|, |T_M|` recurrence, `offset_M`, `r_M`, exact affine shift, additivity, unranking).
- **Step 3 / Lemma 3 (`PROOF.md` L124–144):** Airtight (`f`-block gap-capping map $\pi$ preserves all comparisons with shift $q \le F$ across `(VV)`, `(VC)`, `(CV)`).
- **Step 3 / Lemma 4 (`PROOF.md` L148–207) & Lemma 5 (`PROOF.md` L211–237):**
  - Lemma 4(a) (`has_f` false) and peak-gap bounds (`L191–207`): airtight.
  - **Required Fix #2 (`PROOF.md` L148–151, L182–185, L235 — Lemma 4(b) counterexample when $\Delta > 0$):**
    As literally stated, Lemma 4(b) allows $\Delta > 0$ without assuming $|T_M^+(W_h)| \ge k$, and `L183` claims that if $T^+(W_{x_0})$ is finite then $q |T^+(W_{x_0})| \ge t$. Counterexample: $\Sigma = \{c{:}1, g{:}1, f{:}0\}$, $W = (1, 1)$, $\Delta = +1$, $E_H = \{x_1 \succ x_0, f(x_0) \succ x_1\}$ ($k = 2, t = 2, q = 1, M = 16 \ge 4k(F+1)$). $E_H$ is satisfiable at $W + \Delta = (2, 2)$ ($\eta(x_0) = g(c)$, $\eta(x_1) = g(f(c))$), yet $|T_M^+(1)| = 1$, so $G_H$ at $W = (1, 1)$ has a positive cycle of weight $1 + 0 = +1 > 0$.
    **Fix:** Add $|T_M^+(W_h)| \ge k$ to Lemma 4(b) (or restrict $\Delta = 0$ when $T^+(W_h)$ is finite); then `L182–185` simplifies cleanly to $d(e) = -q |T_M^+(W_{x_0})| + t \le -k + t \le 0$. In Lemma 5 Case 4 (`L235`), add the 2-line proof that $W_h^{\mathrm{new}} > W_0$ and $W_h^{\mathrm{new}} \equiv w(c) \pmod d$ imply $W_h^{\mathrm{new}} - w(c) \ge (F_w + 1) d \ge d > 0$, so Claim 0 gives $z = g z' \in (\Sigma_1^+)^+$ with $g \in \Sigma_1^+$ and $T_M(W_h^{\mathrm{new}} - w(g)) \neq \emptyset$, whence $|T_M^+(W_h^{\mathrm{new}})| \ge |T_M(W_h^{\mathrm{new}} - w(g))| \ge M + 1 > k$.
  - Lemma 5 Cases 1–3 (`L219–234`): airtight (Case 4 airtight with Fix #2).
- **Steps 4–6 (`PROOF.md` L241–313):** Soundness, completeness, polynomial time ($O(S^3)$ iterations, $O(S^2)$ ops on $O(S^2 \log S)$-bit integers), and non-strict $\succeq$ remark are all sound.

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_korovin.py`, zero floats, written and run before reading author `verify.py`): exit `0`, `CLEAN_ROOM_KOROVIN_PASS`.
  - Confirmed literal Lemma 4(b) counterexample (`d1=1, d2=0, d1+d2=+1 > 0` at `W=(1,1), Δ=+1`).
  - Verified Lemma 2 exact affine shift and unranking for all weights `1..6` (`M=3, has_f=True`).
  - Independent full unary-KBO solver vs. brute force: `150` random constraints across all 6 signature classes (`sat=28, unsat=122`), `0` mismatches.
  - Extra fuzz test of in-place Bellman–Ford parent-cycle extraction across `35,000` random graphs (`N=2..8`): `0` `par==-1` hits, `100%` strictly positive cycles.
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/korovin-cs0207068-unary-kbo/verify.py` → exit `0`, Suites 1–7 all OK (`consts_only`, `f_only`, `one_unary`, `multi_unary`, `multi_unary_f`, adversarial regressions), `PASS`.
  - External AST audit: `IMPORTS: []`, `AST_BAD: []`.

## 4. Non-Blocking Optional Polish Nits

1. `PROOF.md` L51: align `≤ |C|` with `L54` (`≤ |C| + 1` for ground terms).
2. `PROOF.md` L195–196: `c_1(F+1)+1` is unused (only `< -k` is invoked at `L198`).
3. `PROOF.md` L291: replace `r_prev[v]` wording with `r_curr[v] = r_then[u] + d(u,v) ≤ r_curr[u] + d(u,v)`, strict `<` at the predecessor of the vertex on $K$ whose `r` reached its final value strictly last.

## 5. R2 Verification (`#2396`)

- `TARGET.md` L2, L18, L41: confirmed `ICALP 2001 LNCS 2076:979-992`, `ACM TOCL 6(2):361-388`, and relative `[PROOF.md](PROOF.md)` / `[verify.py](verify.py)` links.
- `PROOF.md` L151 & L176: confirmed `|T_M^+(W_h)| ≥ k` added to Lemma 4(b) and single-edge cycle simplified to `d(e) = -q |T_M^+(W_x)| + t ≤ -k + t ≤ 0`.
- `PROOF.md` L226 (Case 4): confirmed Claim 0 proof that `W_h^{new} - w(c) ≥ (F_w + 1) d ≥ d > 0` yields `z = g z' ∈ (Σ_1^+)^+` and `{g(f^a(z'(c))) : 0 ≤ a ≤ M} ⊆ T_M^+(W_h^{new})`, so `|T_M^+(W_h^{new})| ≥ M + 1 > k`.
- `PROOF.md` L51, L186–187, L282: confirmed all 3 optional polish nits applied cleanly.
- `verify.py`: unchanged (verified exit `0`, `IMPORTS: []`, `AST_BAD: []`, `PASS` in R1).
