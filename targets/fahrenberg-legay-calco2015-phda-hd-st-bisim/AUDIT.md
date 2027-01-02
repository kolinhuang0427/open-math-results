# Blind Pro Adversarial Audit — `fahrenberg-legay-calco2015-phda-hd-st-bisim`

- **Auditor:** `audit-5` (strictly blind Pass 1 & Pass 2; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the compiled *CALCO 2015* VoR PDF `LIPIcs.CALCO.2015.101.pdf`, `arXiv:1409.5865`, and `arXiv:2402.01589v3`).
- **Verdict:** **`PASS`** (Pass 2: `0` blockers, `1` cosmetic non-blocking comment note; Pass 1 was `NEEDS_REVISION` with `1` blocker and `3` nits, all resolved cleanly in Pass 2 with zero regressions). Both main theorems — **Theorem 1** (`hd`-bisimilarity $\implies$ `ST`-bisimilarity on all labeled PHDA) and **Theorem 2** (13-cube total auto-concurrent HDA pair $(X, X')$ that is `hhp`-, `hp`-, and `ST`-bisimilar yet not `hd`-bisimilar, refuting CALCO 2015 Theorem 17 ($\Leftarrow$) and Theorem 18) — plus Remark 4.1–4.2 and [verify.py](verify.py) are mathematically sound, internally consistent, primary-source aligned, and independently verified.

---

## 1. Primary-Source Alignment & Prior-Art Check

Verified directly against the compiled LIPIcs VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol035-calco2015/LIPIcs.CALCO.2015.101/LIPIcs.CALCO.2015.101.pdf`, `15` pp., `482,044` bytes, SHA-256 `ee49bcdacaf8a79cb819d2e6b2342170a9faec87661597f2e6e2814e400106cf`), `arXiv:1409.5865` (pp. 10–22), and `arXiv:2402.01589v3` (pp. 14–20):

- **Metadata & license:** Title (*Partial Higher-dimensional Automata*), author names/order (*Uli Fahrenberg and Axel Legay*), venue (*CALCO 2015*, *LIPIcs* **35**, pp. 101–115, 2015), DOI (`10.4230/LIPIcs.CALCO.2015.101`), VoR PDF SHA-256, and `CC-BY` license footer on VoR PDF p. 1 all match [TARGET.md](TARGET.md).
- **Verbatim open-problem quote:** [TARGET.md](TARGET.md) (`L34`) and [PROOF.md](PROOF.md) (`L5`) match VoR PDF p. 114 (Section 7, *Conclusion and Further Work*) word-for-word.
- **Definitions & theorem numbers:** Checked `!\Sigma` with non-strict $i_k \le i_{k+1}$ (p. 106), path objects & `HDP` (p. 107), Definition 7–8 / Theorem 9 / Corollary 10 (p. 108), Section 4.3 / Theorem 12 game (p. 109), Section 5.2 $p$-adjacency (p. 110), Definition 13 / Theorems 14–15 / Corollary 16 (p. 111), Section 6 `ST`/`hp`-bisimilarity (including the broken VoR cross-reference `"6, 2 and 3"`), Theorems 17–18 (p. 112), and Example 19 (`"in the same direction"`, using a $cc$-labeled 2-cube, p. 113).
- **Prior-art check:** Verified `arXiv:2402.01589v3` (Zouari, Ziemiański, Fahrenberg, *ICTAC 2024*): models finitely branching *total* HDAs via presheaves over conclists (Definition 39 `cell-bisimulation`, Theorem 51 `strong Path-bisimulation` for empty-conclist initial cells), does not cite CALCO 2015, and does not treat ordered precubical `hd`-bisimilarity on partial HDAs. No published solution or refutation of CALCO 2015's open problem or Theorem 17–18 discrepancy was found.

---

## 2. Blocker (Must Fix Before `PASS`)

### Blocker 1 — Misstatement of CALCO 2015's Partial Sub-PPS in Definition 8 / Theorem 9, False Theorem 9 vs. Theorem 12 Discrepancy, and Internal Contradiction with Remark 4.1 ([PROOF.md](PROOF.md) `L26, L113–115`; [verify.py](verify.py) `L14–17, L198–208, L463–466`)

- **Defect:**
  1. [PROOF.md](PROOF.md) (`L26`) asserts that Theorem 9 requires $R \subseteq X \times Y$ to be *"closed under all defined componentwise face maps $\delta^\nu_k$"*.
  2. Building on this, Remark 4.2 ([PROOF.md](PROOF.md) `L114–115`) claims that for the non-auto-concurrent $(ab, ac, bc)$ pair (`arXiv:1409.5865` Section 8, Example 8.4, $37$ vs. $29$ cubes): *"under Definition 8 / Theorem 9 (where $R \subseteq X \times Y$ is required to be a sub-PPS closed under both $\delta^0_k$ and $\delta^1_k$), it is not `hd`-bisimilar because $(z_5, z'_4) \in R$ forces $(y_{15}, y'_9) \in R$. (This also shows that Theorem 12's game omits the $\delta^0_k$-retreat move corresponding to $\delta^0_k$-closure in Theorem 9.)"*
  3. [verify.py](verify.py) (`L14–17, L198–208, L463–466`) echoes this by labeling `pps_closed=True` as CALCO 2015 Theorem 9 (`thm9_pps=False`) and `pps_closed=False` as Theorem 12 game only (`thm12_game=True`).
- **Why this is mathematically false in CALCO 2015:**
  - In CALCO 2015 (VoR pp. 105–106), a partial precubical set (`PPS`) has *partial* face maps $\delta^\nu_k : X_n \rightharpoonup X_{n-1}$, and a `PPS` morphism $f : Z \to X$ only requires $\delta^\nu_k \circ f_n = f_{n-1} \circ \delta^\nu_k$ **whenever the involved face maps are defined** (i.e., if $\delta^\nu_k z$ is defined in $Z$, then $\delta^\nu_k f(z)$ is defined in $X$ and equal to $f(\delta^\nu_k z)$; conversely, $\delta^0_k z$ may be *undefined* in $Z$ even when $\delta^0_k f(z)$ is defined in $X$ — which is strictly necessary for path objects $P \to X$, categorical product projections $\pi_X : X \times Y \to X$, and unfoldings $\pi_X : \widetilde{X} \to X$ in Definition 13 to be morphisms in `PPS`!).
  - Consequently, given ANY relation $R \subseteq X \times Y$ satisfying Conditions (1)–(4) of Theorem 9 (equivalently winning the Theorem 12 game), equipping $R$ with the partial face maps $\delta^\nu_k(x, y) := (\delta^\nu_k x, \delta^\nu_k y)$ **iff** $(\delta^\nu_k x, \delta^\nu_k y) \in R$ (and undefined otherwise) makes $R$ a valid object of `PHDA` whose projections $\pi_X : R \to X$, $\pi_Y : R \to Y$ are open maps in `PHDA` (satisfying the exact right lifting property of Definition 7 against `HDP`).
  - **Constructive counterproof:** For the 2014 $(ab, ac, bc)$ pair (`H_ex`, `H_ex'`), we explicitly constructed and verified the $79$-cube partial sub-PPS $Z = R_{\mathrm{game}}$ (with $18$ undefined $\delta^0_k$-faces in $Z$, including $\delta^0_2(z_5, z'_4)$): $Z$ satisfies every precubical and $!\Sigma$-labeling axiom of `LHDA`, and both projections $\pi_1 : Z \to H_{\mathrm{ex}}$ and $\pi_2 : Z \to H_{\mathrm{ex}}'$ are valid `PPS` morphisms satisfying Definition 7's right lifting property for every 1-step `HDP` extension! Thus in **CALCO 2015**, Definition 8 $\iff$ Theorem 9 $\iff$ Theorem 12, and the 2014 $(ab, ac, bc)$ pair **is** `hd`-bisimilar under **all three** (it was only non-`hd`-bisimilar in `arXiv:1409.5865`'s *total*-HDA category `pCub`, where spans $X \leftarrow Z \rightarrow Y$ require total $Z$ — precisely as Fahrenberg and Legay explain on CALCO 2015 p. 102!).
- **Internal contradiction inside [PROOF.md](PROOF.md):** Remark 4.1 (`L110`) asserts that *"Auto-concurrency is essential for Theorem 2: If every cube has strictly increasing labels ($i_1 < i_2 < \cdots < i_n$), then the face index $k$ in any step $\delta^\nu_k$ is uniquely determined by which label is inserted or removed, so `hp`-bisimilarity (preserving labels) automatically preserves $k$."* That statement is **true** under the real CALCO 2015 partial-sub-PPS Theorem 9 / Theorem 12 (we verified the full unfolding proof), yet directly **contradicts** `L114` four lines later, which claimed the *non-auto-concurrent* `hp`-bisimilar 2014 pair separates `hp` from Definition 8 / Theorem 9!
- **Minimal fix:**
  1. In [PROOF.md](PROOF.md) (`L26`): replace *"(closed under all defined componentwise face maps $\delta^\nu_k$)"* with *"(a partial precubical set with partial face maps $\delta^\nu_k(x, y) = (\delta^\nu_k x, \delta^\nu_k y)$ defined whenever $(\delta^\nu_k x, \delta^\nu_k y) \in R$; unlike total precubical sets, a sub-PPS need not be closed under $\delta^0_k$, so Definition 8, Theorem 9, and Theorem 12 coincide)"*.
  2. In [PROOF.md](PROOF.md) (`L113–115`, Remark 4.2): accurately contrast `arXiv:1409.5865` (total HDA `pCub`, where total spans force $\delta^0_k$-closure and separate the 2014 $(ab, ac, bc)$ pair) with **CALCO 2015** (`PHDA`, where partial spans do not force $\delta^0_k$-closure, so Definition 8 / Theorem 9 / Theorem 12 all coincide and make the 2014 pair `hd`-bisimilar, as noted on VoR p. 102 — confirming why our auto-concurrent counterexample $(X, X')$ is genuinely required and resolving the contradiction with `L110`).
  3. In [verify.py](verify.py) (`L14–17, L198–208, L463–466`): rename/document `pps_closed=False` as **CALCO 2015 Definition 8 / Theorem 9 / Theorem 12** (partial sub-PPS) and `pps_closed=True` as **2014 total-HDA (`arXiv:1409.5865` Prop. 6.5)** ($\delta^0_k$-closed total precubical subset).

---

## 3. Audit of Core Proofs (Theorem 1 & Theorem 2 — Sound)

Both main theorems of [PROOF.md](PROOF.md) survive Blocker 1 completely intact:

- **Theorem 1 ([PROOF.md](PROOF.md) `L45–65`, `hd` $\implies$ `ST`):** Checked every step. The proof defines $\widehat{R}$ on pairs $(\rho, \sigma)$ sharing the exact same domain pointed path object $P$ with $(\rho(p_r), \sigma(p_r)) \in R$ for all $r$. Crucially, it **never uses $\delta^0_k$-closure of $R$** — only $(i, j) \in R$, label equality $\lambda = \mu$ on $R$, and Conditions (1)–(4) of Theorem 9 / Theorem 12. Confirmed inductive invariance of the active-event list $L_r(\rho)$ (matching van Glabbeek 2006 and CALCO 2015 Fig. 1 / p. 106), handling of self-loops via the domain path object $P$, partiality, cycles, infinity, and auto-concurrency.
- **Theorem 2 ([PROOF.md](PROOF.md) `L69–103`, 13-cube counterexample $(X, X')$):**
  - *Well-formedness:* Verified all $13$ cubes, totality, all $4$ precubical identities on $z$, and $!\Sigma$ label compatibility for $(a, a) \in !\Sigma_2$ (legal under CALCO 2015 p. 106 non-strict $i_k \le i_{k+1}$).
  - *Non-`hd`-bisimilarity:* Verified Spoiler's winning strategy uses only forward $\delta^0_k$ and $\delta^1_k$ moves ($x_0 \xrightarrow{\delta^0_1} y_1$; reply $y'_1$ loses to $x_1 \xrightarrow{\delta^0_1} e_b$ of label $(b)$, reply $y'_2$ loses to $y_1 = \delta^0_2 z$ since $\delta^0_2 z' = y'_1 \neq y'_2$). Thus $(X, X')$ fails **Definition 8, Theorem 9 (partial sub-PPS), AND Theorem 12** simultaneously.
  - *`hhp`/`hp`/`ST`-bisimilarity & Theorem 17–18 refutation:* Verified all $23$ pointed cube paths, exact `ST`-trace preservation under $\widehat{\varphi}$ (swapping slots $1 \leftrightarrow 2$ across $z$), prefix/backtracking bijection, all four $p$-adjacency clauses (Clause 1 $\leftrightarrow$ Clause 1, Clause 2 $\leftrightarrow$ Clause 2, Clause 3 $\leftrightarrow$ Clause 4 at the exact same index $p$), and that $X, X'$ are higher-dimensional trees ($\widetilde{X} \cong X$, $\widetilde{X'} \cong X'$), confirming $\widehat{R}$ satisfies all five conditions of Theorem 17 (p. 112) and genuinely refutes Theorem 17 ($\Leftarrow$) and Theorem 18.
  - *Remark 4.1 (`L110`):* Verified independently that without auto-concurrency (strictly increasing labels $i_1 < \cdots < i_n$), label equality uniquely determines the face index $k$ in every $\delta^0_k$ and $\delta^1_k$ step, so `hp`-bisimilarity induces a valid partial sub-PPS `hd`-bisimulation on $\widetilde{X} \times \widetilde{Y}$.

---

## 4. Verification Script & Hygiene Audit

- **Execution:** Ran `.venv/bin/python -u -B -W error targets/fahrenberg-legay-calco2015-phda-hd-st-bisim/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True` (byte-identical stdout, zero warnings):
    - `SUITE1_CEX=PASS cubes=13 paths=23 self_hd=OK not_hd=OK hhp_st=OK padj=18`
    - `SUITE2_EX2014_NEG=PASS cubes=37,29 thm12_game=True thm9_pps=False distinct_ab_not_st=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=4210 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
- **Integrity & purity:** SHA-256 `8dac196bdc74caa3640b623606c20eaa08365fdefdb37e3f3138d9b56461ef37` (`sha8=8dac196b`), `487` lines, `4210` AST nodes — matches [TARGET.md](TARGET.md) (`L48`) and [PROOF.md](PROOF.md) (`L124`). Independent AST inspection confirmed `imports=['ast', 'signal', 'sys']`, `ImportFrom=0`, `div=0`, `fdiv=0`, `pow=0`, zero `float`/`complex`/`random`/`pow`/`eval`/`exec`/`compile`/`input`/`__import__`/`sys.argv`, `signal.alarm(30)` active, and `0` `__pycache__`.
- **Hygiene scan on [TARGET.md](TARGET.md) & [PROOF.md](PROOF.md):** Zero raw TeX filename references, zero absolute home paths, zero local file-scheme URIs, zero stray at-signs, zero internal pipeline leaks (excluding mandatory YAML `owner:`/`status:` metadata in [TARGET.md](TARGET.md)), and zero unbalanced `$`/`$$` lines.

---

## 5. Minor Non-Blocking Nits (Recommended to Clean Up During Revision)

1. **[PROOF.md](PROOF.md) (`L100`, VoR p. 110 Clause 2 typo):** The parenthetical correctly notes that VoR p. 110 misprints $x_{p+1} = \delta^1_\ell x_p$ (should be $\delta^1_{\ell-1} x_p$), and [PROOF.md](PROOF.md) already uses the right index on $\tilde{c}_p = \delta^1_2 c_{p-1}$, but omits mentioning that VoR p. 110 also misprints $y_p = \delta^1_{\ell-1} y_{p-1}$ (should be $\delta^1_\ell y_{p-1}$ — the two indices $\ell$ and $\ell-1$ were swapped).
2. **[verify.py](verify.py) (`L324–328`, `p_adjacent_pairs`):** Clauses 3 and 4 only emit the $2$-cube $\to$ $0$-cube direction (`c = z`, `c_alt = x1/x2`), omitting the symmetric *"or vice versa"* $0$-cube $\to$ $2$-cube direction (`padj=18` instead of all `22` symmetric directed pairs), and the comment on `L326` writes `d0_2 d1_1 c` instead of `d1_1 d0_2 c`. Adding the reverse clauses checks all `22` directed pairs directly.
3. **[verify.py](verify.py) (`L31–73`, `ast_self_audit`):** Although `verify.py` has `fdiv=0` (`0` `ast.FloorDiv`), `ast_self_audit()` does not explicitly check `isinstance(node, ast.FloorDiv)`; adding `ast.FloorDiv` hardens the self-audit contract completely.

---

## 6. Pass-2 Re-Audit (`PASS`)

Re-audited [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py) in full under strict blindness after revision. Every Pass-1 finding (`1` blocker and `3` nits) is **resolved** with zero regressions:

- **Blocker 1 — RESOLVED:**
  - [PROOF.md](PROOF.md) (`L22`): Now accurately defines Theorem 9 using a partial precubical set $R \subseteq X \times Y$ with partial face maps $\delta^\nu_k(x, y) := (\delta^\nu_k x, \delta^\nu_k y)$ defined whenever $(\delta^\nu_k x, \delta^\nu_k y) \in R$, noting explicitly that a sub-PPS need not be closed under $\delta^0_k$ and that Definition 8, Theorem 9, and Theorem 12 coincide.
  - [PROOF.md](PROOF.md) (`L129–131`, Remark 4.2): Cleanly contrasts `arXiv:1409.5865` (total-HDA category `pCub`, forcing $\delta^0_k$-closure, where the 2014 $(ab, ac, bc)$ Example 8.4 pair fails) with CALCO 2015 (`PHDA` / `LHDA`, partial sub-PPS, where Definition 8 / Theorem 9 / Theorem 12 coincide and the 2014 pair **is** `hd`-bisimilar via the explicit $79$-cube partial sub-PPS with $18$ undefined $\delta^0_k$-faces, matching VoR p. 102 and fully consistent with Remark 4.1 at `L127`).
  - [verify.py](verify.py) (`L14–17, L207–209, L461–515`): Explicitly constructs the $79$-cube partial sub-PPS `h_sub` (`undef_d0=18`), verifies `check_lhda_axioms(h_sub, require_total=False)` and open-map lifting for both projections $\pi_1 : Z \to H_{\mathrm{ex}}$ and $\pi_2 : Z \to H_{\mathrm{ex}}'$ (every $\delta^0_k$ and $\delta^1_k$ lift), and clearly separates `calco15_partial=True` from `total_pcub_2014=False`.
- **Nit 1 — RESOLVED:** [PROOF.md](PROOF.md) (`L113`) now notes both swapped indices in VoR p. 110 Clause 2 ($x_{p+1} = \delta^1_\ell x_p$ and $y_p = \delta^1_{\ell-1} y_{p-1}$ vs. intended $\delta^1_{\ell-1} x_p$ and $\delta^1_\ell y_{p-1}$).
- **Nit 2 — RESOLVED:** [verify.py](verify.py) (`L338–344`) adds both symmetric reverse directions (`c3_b`, `c4_b`), fixes the Clause 4 comment to `d1_1 d0_2 c` (`L341`), and verifies all `padj=22` symmetric directed $p$-adjacency pairs.
- **Nit 3 — RESOLVED:** [verify.py](verify.py) (`L46–77`) now rejects `(ast.Div, ast.FloorDiv, ast.Pow)` (`L55`), rejects aliased imports via `alias.asname is not None` (`L51`), and enforces `open_calls == 1` (`__file__`, `L59, L76–77`).
- **Pass-2 verifier execution & integrity:** Re-ran `.venv/bin/python -u -B -W error targets/fahrenberg-legay-calco2015-phda-hd-st-bisim/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True` (byte-identical stdout, zero warnings):
    - `SUITE1_CEX=PASS cubes=13 paths=23 self_hd=OK not_hd=OK hhp_st=OK padj=22`
    - `SUITE2_EX2014_NEG=PASS cubes=37,29 calco15_partial=True sub_pps=79 undef_d0=18 total_pcub_2014=False distinct_ab_not_st=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=4818 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
  - SHA-256 `d4acf6f65c427e0f54cbe6d427ecbe5f89af820585d5ee47f120f606a36f71c5` (`sha8=d4acf6f6`), `530` lines, `4818` AST nodes — matches [TARGET.md](TARGET.md) (`L48`) and [PROOF.md](PROOF.md) (`L141`). Independent AST check confirmed `imports=['ast', 'signal', 'sys']`, `ImportFrom=0`, `div=0`, `fdiv=0`, `pow=0`, `signal.alarm(30)` active, and `0` `__pycache__`.
- **Hygiene scan (Pass 2):** Verified [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) have zero unbalanced `$`/`$$` lines, zero raw TeX filename references, zero absolute home paths, zero local file-scheme URIs, zero stray at-signs, and zero internal leaks (excluding mandatory YAML `owner:`/`status:` in [TARGET.md](TARGET.md)).
- **Cosmetic non-blocking observation (`1` nit):** [verify.py](verify.py) (`L356`) retains a single leftover Pass-1 comment phrasing (`# NOT hd-bisimilar under BOTH Theorem 9 (PPS-closed) AND Theorem 12 (game without d^0-retreat)!`); the executable assertions immediately below (`L357–358`) and the updated comments at `L14–17`, `L207–209`, and `L461–499` are completely accurate, so this has zero impact on soundness or `PASS`.
