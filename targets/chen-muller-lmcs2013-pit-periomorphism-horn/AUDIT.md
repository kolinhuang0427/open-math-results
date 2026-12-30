# Consolidated Internal Audit — `chen-muller-lmcs2013-pit-periomorphism-horn`

- **Result ID:** `#419`
- **Target:** [`targets/chen-muller-lmcs2013-pit-periomorphism-horn/`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/)
- **Primary Source:** H. Chen and M. Müller, *"An Algebraic Preservation Theorem for $\aleph_0$-Categorical Quantified Constraint Satisfaction"*, *Logical Methods in Computer Science* **9**(1:15), 2013, pp. 1–23, **§9 ("Discussion"), p. 21** (`doi:10.2168/LMCS-9(1:15)2013`, `arXiv:1207.6696v3`, `lmcs:1009`; VoR PDF SHA-256 `c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854`). *(Corrects pre-publish `TARGET.md`'s "§6, p. 21" section-number typo; p. 21 lies in §9.)*
- **Outcome:** `disproved` (**NO** — unconditionally for every alternation rank $t \ge 1$, even when $\varphi(x)$ is quantifier-free $\Pi_0 \subseteq \Pi_t$): for every $r \ge 1$, the countably infinite $\aleph_0$-categorical Fraïssé reduct $\mathfrak{A}_r = (A;\; R_r,\; U)$ ($R_r$ arity $2r+2$, $U$ unary) has $\varphi(x) := \neg U(x)$ equivalent to the $\Sigma_{2r+1}$ positive Horn formula $\psi_r(x)$ (hence preserved by all surjective periomorphisms by Chen–Müller Proposition 5.4), yet not equivalent to any $\Pi_{2r+1}$ positive Horn formula (hence not to any $\Pi_t$ positive Horn formula for $1 \le t \le 2r+1$; taking $r = \max(1, \lceil (t-1)/2 \rceil)$ refutes every $t \ge 1$, including even $t$ via $\Pi_{2r} \subseteq \Pi_{2r+1}$).
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T03:44:31Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `83ac08a61346198e9893c0d0b97d501821dc2c2cafa4350dba238f46afb83dc1`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/PROOF.md) (promoted verbatim from `notes/attack-2-proof.md`): `430d14e4febd7af3f490e01c5ccea2bbb6c627ed1d9a8d840000ebe90cd2c8d6`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/verify.py) (promoted verbatim from `notes/attack-2-verify.py`): `e62ccdbb8f821e5c2b6ce2ea986bf590308c59605d1d71e59db7b03613c0dbab`
- [`notes/screening-verify-baseline.py`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/screening-verify-baseline.py) (preserved pre-existing root `verify.py`, `6877` B): `331955afb1ff937ea6cb0da9f6e680685d69aa21c2931a3719cf43cb9e96866e`
- [`notes/audit-1-r1.md`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/audit-1-r1.md) (blind Pro R1 `PASS`): `4a840229f1f47329af7fb99b2f342a68fdd9ed354446bc6f2e5f3e99befab885`
- [`notes/watch-3-g2.md`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/watch-3-g2.md) (Gate 2 `CLEAR`): `48eb67b842964e1401b70a3d07be995cf60d687c2a172c24082f7062d2d66cc0`
- [`notes/watch-4-g3.md`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/watch-4-g3.md) (Gate 3 `PASS/CLEAR`): `bf393755a7abe9576e3ed625aa83e02be3be23f594709b73b119892d666e0763`
- [`notes/novelty-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/novelty-scout-1.md): `c1905e116d5bc800ff1a0c542c6b42821454a7d6edab43ba038de5fcc8ce344e`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/chen-muller-lmcs2013-pit-periomorphism-horn/notes/scout-1-attack.md): `dc6cc2119e9f2553e645dd119255f9cf06dc8347db40927e1d713b376c2c021d`
- Primary VoR PDF (`lmcs1009.pdf`, *LMCS* **9**(1:15), 2013, 23 pp., `CC BY-ND 2.0`): `c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854`

## 2. Internal Audit Trail (`audit-1`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-1-r1.md` — `R1 PASS`, `0` blocking flaws, `0` proof gaps, `2` minor non-blocking verifier/comment nits `N1–N2`):**
  - Confirmed exact verbatim question and definitions directly against `lmcs1009.pdf` (`c862201e9052fe2fcdcd2123ebf6a9aae9c5421ddb6e096ca863bfd98ab3c854`, **§9 "Discussion", p. 21**, §1 p. 3, §2.4 p. 5, §3.1 p. 5, Prop. 5.4 p. 10, §6 p. 12): $\aleph_0$-categoricity (Ryll–Nardzewski), positive Horn (`=`, $\perp$, $\wedge$, $\exists$, $\forall$), surjective-periomorphism preservation, and prenex $\Pi_t$/$\Sigma_t$ hierarchy (covering both even and odd $t \ge 1$).
  - Audited **§2** (Fraïssé class $\mathcal{K}_r$, axioms (A1)–(A4), HP/JEP/free AP, countably infinite homogeneous $\mathcal{M}_r$, oligomorphic reduct $\mathfrak{A}_r$); **§3** ($\psi_r(x)$ is $\Sigma_{2r+1}$ positive Horn; both directions of $\neg U(x) \equiv_{\mathfrak{A}_r} \psi_r(x)$ under arbitrary variable identifications); **§4.1** (Lemma 1 prenex merging across $\wedge$); **§4.2** (Lemma 2 innermost $\forall$-elimination via single witness $a^*$ across all atomic forms and Cases 1–3); **§4.3** ($r$-round positive extension strategy, basic preservation, Upgrade ($\star$), Causality ($\star\star$), induction on $j=1,\dots,r$, empty $U_k$/$V_k$, reused elements, and $z=a$).
  - Independent AST audit of `attack-2-verify.py`: `imports = ['itertools', 'random', 'sys']`, `floats = []`, integer-only `binops = ['Add', 'BitAnd', 'BitOr', 'FloorDiv', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub']`, plus exact Stirling counts $\sum_{k=1}^4 S(4,k)(2^k-1)=79$ and $\sum_{k=1}^6 S(6,k)(2^k-1)=2227$.
  - **Independent exhaustive $r=3$ and empty-$U_1$ ($\Sigma_{2r}$) checks (`audit-1`):** exhaustively verified $A_3$ preservation on all $7^7 = 823{,}543$ tuples of an adversarial $r=3$ game (`590,619` true in $L$, `100%` preserved in $R$), plus empty-$U_1$ ($\Sigma_{2r}$) games for $r=2$ (all $7^5 = 16{,}807$ tuples) and $r=3$ (all $6^7 = 279{,}936$ tuples): `0` failures.
  - **Minor non-blocking polish nits (`N1–N2`; `PROOF.md` and `verify.py` kept verbatim):**
    - `N1` (`verify.py` L218 comment): stale inline comment writes `4,213 patterns`, whereas the exact asserted count on L277 is `2,227`.
    - `N2` (`verify.py` L509–524): for $r=3$, Check 3 tests `15,000` sampled 8-tuples plus the worst-case adversarial chain (unlike $r=1,2$ which enumerate all tuples); `audit-1` independently verified all $7^7 = 823{,}543$ tuples exhaustively.

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/chen-muller-lmcs2013-pit-periomorphism-horn/verify.py` (exit `0`, `<1s`):

```text
[PASS] Check 1 (Fraisse HP/JEP/AP for K_1, K_2, K_3): 120 amalgamations & substructures verified.
[PASS] Check 2 (Lemma 2 exhaustive for r=1): all 79 patterns verified (Case1=65, Case2=9, Case3=5).
[PASS] Check 2 (Lemma 2 exhaustive for r=2): all 2227 patterns verified (Case1=1709, Case2=247, Case3=271).
[PASS] Check 3 (Adversarial r-round game simulations for r=1,2,3): 45 games exhaustively verified (0 failures).
[PASS] Check 4 (Proposition 3 witness/refutation extensions for r=1,2,3): verified.
ALL_CHECKS_PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-3`, `notes/watch-3-g2.md`, `2026-12-30T03:42Z`, `CLEAR`):** Upfront GitHub (`0/4` repo search, `joshnunley` `68/68`, `BoundlessResearch` `1/1`, `lluiseriksson` Dec-19 snapshot `0` real hits), `novelty_grep.py`, `isitsolved_watch.py` (`4/4`), HexagonMath (`4/4`), Figshare (`4/4`), Zenodo (`4/4`), Crossref (`is-referenced-by-count=0`), OpenCitations v2 (`1/1`: Wrona 2014 Ord-Horn QCSP, distinct), OpenAlex (`W2095557882 cbc=5 [2023:1, 2021:1, 2017:3]`, LICS'12 `cbc=3`), `arXiv` (`5/5`; `1207.6696v3` latest; `.src`-scanned `1310.1016` and `1210.6893`, `0` hits), `search_web` (`7/7` clear).
  - *G2 residuals:* `OA filter=cites:W2095557882` (`429`; `5` citers unenumerated beyond the 1 `OCv2` 2014 citer), `S2` (`LMCS 404`, `arXiv 429`, `LICS'12 /citations 429`), `q_cm` physics noise (`1,567` hits, top 15 checked), `DBLP`/`zbMATH` not bypassed, GitHub code search not run, `lluiseriksson` checked via local `2026-12-19` snapshot.
- **Gate 3 (`watch-4`, `notes/watch-4-g3.md`, `2026-12-30T03:42:30Z`, `PASS/CLEAR`, disjoint from G2 & R1):** `0` duplicates in `targets/`/`RESULTS.md`, `novelty_grep.py`, `isitsolved_watch.py` (`4/4`), **`S2 LICS12 200 4/4 next=None`** (`2109.02721`, `2104.00406`, Wrona 2014, Martin DFU 2017), `OCv2` (`1/1`), `.src`-scanned `2109.02721`, `2104.00406`, `1310.1016` (`0` hits), Zenodo (`2/2`), DataCite (`2/2`), HAL (`2/2`), HexagonMath (`3/3`), Figshare (`2/2`), GitHub REST (`7/7 200`; `joshnunley`/`lluiseriksson` `0`; unrelated `vibemathing/problem-um-opg-37863-finite-entailment-of-positive-horn-log-055fe2f0` added to `watch/WATCHLIST.md`), `arXiv` (`4/4`), `search_web` (`3/4` OK, `1` empty error) clear.
  - *G3 residuals:* `OA filter=cites:`/`S2 arXiv` `429` (`2023:1` unenumerated), `4` unread bodies (`Wrona 2014`, `Martin 2017`, `2005.04951v14`, `1210.6893v1`), `Palomar` not re-probed, `DBLP` (Anubis PoW), `zbMATH` (SSL), GitHub code search (`401`).

## 5. Non-Claims & Scope Limits

- Answers Chen–Müller's concrete $\Pi_t$ positive-Horn / surjective-periomorphism question (**§9, p. 21**) negatively for every $t \ge 1$; does **not** settle Chen–Flum's distinct Lyndon preservation question for $\Pi_t$ sentences under surjective homomorphisms (for $t > 3$).
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
