# Consolidated Internal Audit — `dal-lago-hofmann-lmcs2010-qbal-unbounded-exists`

- **Result ID:** `#420` (Milestone)
- **Target:** [`targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/)
- **Primary Source:** U. Dal Lago and M. Hofmann, *"Bounded Linear Logic, Revisited"*, *Logical Methods in Computer Science* **6**(4:7), 2010, pp. 1–31, **§2.9, p. 14** (`doi:10.2168/LMCS-6(4:7)2010`, `arXiv:0904.2675v5`, `lmcs:1064`; prelim. *TLCA 2009*, LNCS 5608, pp. 80–94, `doi:10.1007/978-3-642-02273-9_8`; VoR PDF SHA-256 `7b93b82cef2a5247e012bf8603aab6b955787ac7e6e2e8c2fb777060ad2182a7`).
- **Outcome:** `disproved` (**NO** — exact characterization **$\mathrm{QBAL}_\exists \equiv \mathrm{PR}$**): adding unbounded existential quantification $\exists x : \emptyset.\, A$ to $\mathrm{QBAL}$ yields exactly the primitive recursive functions $\mathrm{PR}$ (soundness in Grzegorczyk class $\mathcal{E}^{K+3}$ / $F_{K+2}$ via stratified affine-dispatcher realizability, Theorem 1; completeness via `copy` + linear-state iteration, Theorem 2) and does **not** embed all of second-order intuitionistic logic $\mathrm{LJ}$ / $\mathrm{G2i}$ under any non-vacuous computational interpretation (Theorem 3). **Formal sharpness caveat (Proposition 4):** without computational non-vacuity, using the unsatisfiable constraint $C_\bot = \{1 \le 0\}$ ($\mathcal{V}_{C_\bot} = \emptyset$), plain polytime $\mathrm{QBAL}$ itself already admits a strongly compositional, $\llbracket\cdot\rrbracket$- and $\mathrm{forget}$-preserving encoding $A^* := \forall x : \{1 \le 0\}.\, !_{z < 0} A^\flat$ of every $\mathrm{G2i}$ proof (vacuously realized and undecodable to $\mathbb{N}_\infty$ or $\mathbf{Bool}$).
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T04:31:30Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `4bbb853669f9bdb6cc569ee7c655bacac3ecfc84fe555aba9733449da4ac7e77`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/PROOF.md) (promoted verbatim from `notes/attack-3-proof.md`): `8686aaeed49cddc4266a3f0cfbfdde261279c04b505928a3bf5923ea441feea3`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/verify.py) (promoted verbatim from `notes/attack-3-verify.py`; no pre-existing root `verify.py`): `2e9a40d11ad559f08dd994b18640fb49fc84b411930ee916cb1e9f8ba340d099`
- [`notes/audit-2-r1.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/audit-2-r1.md) (blind Pro R1 `PASS`): `0556e3465d9cb61ab0ac785269f7d8f886ffc5b2663c29b9057c19b5be8b9c3f`
- [`notes/watch-1-g2.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/watch-1-g2.md) (Gate 2 `CLEAR`): `60cd2e0e35ae9853826439876dbc7503c2365e3ca23581031c579d34fc29db4d`
- [`notes/watch-2-g3.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/watch-2-g3.md) (Gate 3 `PASS/CLEAR`): `a1413155d3d49ab9a94a421b72c808f95f1f42eaf7c7c4ada0ed1ebcfb56233d`
- [`notes/novelty-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/novelty-scout-1.md): `4a55aa0b03103c8cf185e63e6cae7984a6eb0c52711a007e019e4f6b8d596ab3`
- [`notes/flash-second-look-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/flash-second-look-scout-1.md): `c966260876f293bcf5812927bbe1bd63302ee581d849c7d55a63092393343acd`
- [`notes/scout-4-cap-and-star-model.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/scout-4-cap-and-star-model.md): `0e33f1e9d3e510865e18a3e6927dfd3a6937043fde1e491e65677b7eceedb4b9`
- [`notes/scout-4-probe.md`](file:///Users/kolin/Documents/open-math/targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/notes/scout-4-probe.md): `6ee7ead681e903553f3e143ff4dab3e9e6c08ad3fdbc5c3f5e1384b076827b9c`
- Primary VoR PDF (`lmcs1064.pdf`, *LMCS* **6**(4:7), 2010, 31 pp.): `7b93b82cef2a5247e012bf8603aab6b955787ac7e6e2e8c2fb777060ad2182a7`

## 2. Internal Audit Trail (`audit-2`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-2-r1.md` — `R1 PASS`, `0` blockers `B*`, `3` minor non-blocking expositional nits `N1–N3`):**
  - Cross-checked directly against `arXiv:0904.2675v5` (`bllr.tex`): §2.9 L1094–1113 verbatim question, all 17 sequent rules of $\mathrm{QBAL}$, all 7 subtyping clauses, boundedness on $\forall \overline{x} : C.\, A$, set-theoretic semantics $\llbracket\cdot\rrbracket_\rho$, $\mathrm{forget}(\cdot)$, and $\mathrm{G2i}$ (Fig. 2). Confirmed why higher-order Ackermann cannot be typed in $\mathrm{QBAL}_\exists$ (`P_!` blocks linear context promotion; `†A := ∃z:∅. !_{y<z} A` fixes $z$ before $x$ is unpacked by `L_{∃x}`).
  - Audited **Lemma 1** (polynomial witness weight & computability), **Lemma 2** (affine linearity & 1-step diamond property), **Lemma 3** (phased normalization, frozen level-$k$ dispatchers, exact weight arithmetic, Grzegorczyk $\mathcal{E}^{k+3}$ / $F_{k+2}$ bounds), **Lemma 4** (prefix-monotone right-nested `!`-lists for polarity-monotonicity), **Proposition 1** (soundness across all 17 rules + 7 subtyping clauses), **Theorem 1** (PR soundness on $\mathbb{N}_\infty$ and word algebras $\mathbb{W}_\infty$), **Theorem 2** (PR completeness using only $\exists x : \emptyset$), **Theorem 3** (negative resolution of §2.9 via System F Ackermann $A_n(n)$ and 1-bit non-PR diagonal predicate $D(n)$), and **Proposition 4** (vacuous-constraint $C_\bot = \{1 \le 0\}$ degeneracy in plain $\mathrm{QBAL}$).
  - External AST audit of `attack-3-verify.py`: `imports=['ast', 'pathlib']`, `floats=[]`, `divs=[]`, `float_call=False`.
  - **Independent adversarial stress test (`audit-2`, zero shared code):** 3-level affine-dispatcher evaluator stressing inverted level nesting (level-1 dispatcher with level-3 payload expanding to a `Case` table containing a level-1 dispatcher), level-3 dispatcher in unselected `Case` branch, and level-3 dispatcher in discarded lambda argument — `15/15` distinct redex pairs satisfied 1-step diamond property, strict affine linearity & Level-0 weight decrease held throughout, and phased == leftmost-outermost == rightmost-innermost (`steps = 8`).
  - **Minor non-blocking expositional nits (`N1–N3`; `PROOF.md` and `verify.py` kept verbatim):**
    - `N1` (Thm. 3(1)–(2)): state explicitly that the decoding proof $\emptyset; \widetilde{\mathbb{N}} \vdash \mathbb{N}_\infty$ (resp. $\emptyset; \widetilde{\mathbb{B}} \vdash \mathbf{Bool}$) represents the identity on numerals/Booleans (excluding trivial constant-output weakening proofs).
    - `N2` (Prop. 1 `L_{∀α}` case): note that any fresh free second-order atom $\beta$ in $B$ is mapped arbitrarily in $\rho$ (e.g., to the 1-element realizability set $\mathbf{1}$).
    - `N3` (§5 proof of Thm. 3(2)): exact additive constant in $W(u_n)$ is $+3$ rather than $+2$ (still $O(n)$, zero proof impact).

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/verify.py` (exit `0`, `<1s`):

```text
[CHECK 0] AST self-audit PASSED (zero floats, zero ast.Div, stdlib-only)
[CHECK 1] T(Pi) affine linearity, strict Level-0 decrease, and 1-step diamond property
  Verified 1-step diamond property across 7 distinct redex pairs + strict Level-0 weight decrease
[CHECK 2] Theorem 1 realizability soundness (up to K=3, bounded forall, exists<=exists, prefix-monotone !-lists)
  add2 (K=1), double (K=2), exp2 (K=3) verified exactly for n=0..3 (every intermediate step affine linear)
  Exact Lemma 3 bounds W(nf(t)) <= B_1(W(t)) and steps <= T_1(W(t)) verified on add2 (n=0..3)
  Prefix-monotone !-list (m=7 > p=3 tail-discarding) verified exactly: output=3
  Bounded R_{forall x} (Case_M) and existential subtyping (exists <= exists) verified exactly
  Theorem 3(2) Boolean extraction verified (O(n) weight u_n -> c_true/c_false on Bool & decorated Bool_tilde)
[CHECK 3] Theorem 2 primitive-recursive completeness in QBAL_exists (copy, add, mul, fact)
  Verified in QBAL_exists: copy(3)=(3,3), add(3,4)=7, mul(3,4)=12, fact(4)=24 (level K=5, steps=8506)
[CHECK 4] System F Ackermann diagonal A_n(n) exact values
  System F `ack` exact values A_n(n) for n=0..3: [1, 3, 7, 61] (matches A_0(0)=1, A_1(1)=3, A_2(2)=7, A_3(3)=61)
[CHECK 5] Proposition 4 vacuous-constraint C_bot={1<=0} translation of G2i into plain QBAL
  Verified FULL plain-QBAL derivations of ch2, succ, iter, ack (empty; Nat^* |- Nat^*), and swap under C_bot={1<=0} with forget(pi^*)=pi (ZERO unbounded exists; V_{C_bot}=empty)
ALL_CHECKS_PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-1`, `notes/watch-1-g2.md`, `2026-12-30T04:22:54Z–04:25Z`, `CLEAR`):** Upfront GitHub (`joshnunley` 68, `lluiseriksson` 100, `vibemathing` 100, `Galuisss` 23, `1337` 0/0/0, `repos` 0/0), `novelty_grep.py` (6/6), `isitsolved_watch.py` (3/3), OpenAlex (`W2952320118 cbc=24 [2026:2, 2025:1, 2024:2]`), OpenCitations v2 (`10`, `8/8` mapped via OA incl. Dal Lago *MSCS'22* & Atkey *POPL'24*), HexagonMath/Figshare/Zenodo/HAL, `10` `search_web` (incl. `site:arxiv.org`) — `0` prior resolutions.
  - *G2 residuals:* `arXiv`/`CR`/`S2` `429`, `OA 2026:2/2025:1` unenumerated (`filter=cites:` not queried due to `429`), `2` OCv2 DOIs unmapped (`10.1007/978-3-319-12736-1_3` & truncated `10.4230/lipics...10`), paywalled bodies, `DBLP`/`zbMATH`, GitHub code search, `lluiseriksson` p2+.
- **Gate 3 (`watch-2`, `notes/watch-2-g3.md`, `2026-12-30T04:24:14Z–04:31:00Z`, `PASS/CLEAR`, disjoint from G2 & R1):** `RESULTS.md`/`targets/` unique, `NG 6/6` + snapshot scan, `IIS` live + 5/5 exact `0`, `HX` snapshot (`7,081`) + live `6/6`, `FS 3/3`, `ZN 4/4`, `HAL 4/4`, `GH` (`lluiseriksson` 100, `joshnunley` 68, `search_repos` 138/20 incl. unrelated `kgaughan/qbal` esolang, `BR` issues `0`), `CR 8/8 upd=None`, `OA` single-work `8/8` (`W2952320118 cbc=24`, `W1876875653 cbc=30`), **`OCv2` *LMCS 2010* `10` + *TLCA 2009* `11` (`20/20` unique resolved, `19 OA + 1 OCmeta`)** + `6` siblings (`Realiz2011 18/18`, `GBLL2021 0`, `HofmannSurvey2022 4/5`, `Atkey2024 3/3`, `BLL1992 58/169 >=2020`, `dlPCF2011 25/66 >=2020`), `arXiv 11/11` live + **`9` full-text scans** (`8` `.src` + `CSL 2022.26` PDF, `0` hits), `57` `search_web` (`55` OK, `2` empty).
  - *G3 residuals:* `OA filter=cites:`/`S2` `429` (`OA 2026:2/2025:1` for *LMCS 2010* & `2026:4/2025:1` for *TLCA 2009* unenumerated), `DataCite 4/4` TO, `GH vibemathing`/`Galuisss`/`BR contents 403`, `TYPES 2023.5 404`, paywalled bodies (incl. *MSCS 2022*, `GBLL/GBAL`, `perrinelMegathese`, `zenodo.17148077`), `DBLP`/`zbMATH`, GitHub code search, `lluiseriksson` p2+.

## 5. Non-Claims & Scope Limits

- Formal sharpness caveat (`Proposition 4`): the negative resolution rules out any $\llbracket\cdot\rrbracket$-preserving embedding of $\mathrm{G2i}$ into $\mathrm{QBAL}_\exists$ under non-vacuous computational decoding (`Theorem 3`), whereas without non-vacuity the vacuous constraint $C_\bot = \{1 \le 0\}$ embeds $\mathrm{G2i}$ into plain $\mathrm{QBAL}$ itself.
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
