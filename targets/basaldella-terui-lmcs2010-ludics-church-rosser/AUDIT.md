# Consolidated Internal Audit — `basaldella-terui-lmcs2010-ludics-church-rosser`

- **Result ID:** `#416`
- **Target:** [`targets/basaldella-terui-lmcs2010-ludics-church-rosser/`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/)
- **Primary Source:** Michele Basaldella and Kazushige Terui, *"On the meaning of logical completeness"*, *Logical Methods in Computer Science* **6**(4:11), 2010, pp. 1–35 (`doi:10.2168/LMCS-6(4:11)2010`, `arXiv:1011.1625v2`, `lmcs:1066`, VoR PDF SHA-256 prefix `017a7f5726379c75`, `meaningfinalfinal.tex:L1078–1081, L1401–1407`), §1.3 p. 10.
- **Outcome:** `disproved` (**NO** on the full coinductive calculus $\mathcal{D}$ of `Definition 1.1` across branch-selecting head reduction $\rightharpoonup$, finite-step contextual $\longrightarrow_{\mathrm{BT}}^*$ and $\longrightarrow_{\mathrm{rep}}^*$, strongly convergent transfinite $\Longrightarrow_{\mathrm{BT}}^\infty$ and $\Longrightarrow_{\mathrm{rep}}^\infty$, strongly convergent transfinite $\beta\Omega$-reduction $\Longrightarrow_{\beta\Omega}^\infty$, and productive coinductive parallel reduction $\Rightarrow_1^*$; paired with sharp positive boundary theorems: full Church–Rosser **holds** on finite designs $\mathcal{D}_{\mathrm{fin}}$ under $\longrightarrow_{\mathrm{BT}}$ [Thm. 3], and normal-form invariance + `UN` hold on all of $\mathcal{D}$ [Thm. 4]).
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T01:51:01Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `1c0bda88c79c1d4bff5938763cf5f2cd6721c5fa1bae9673da4a6b138f2281db`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/PROOF.md) (promoted verbatim from `notes/attack-2-proof.md`): `a2d9437eaf4fe7fb849f6a699a07ded6a079e31d25b431c801cb6d7c38979c9c`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/verify.py) (promoted verbatim from `notes/attack-2-verify.py`): `24f332706f100a3842c24f2520ff20fd62c42c37838b1c2cd16d06f75b08b149`
- [`notes/screening-verify-baseline.py`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/screening-verify-baseline.py) (preserved prior screening root `verify.py`, 3,039 B): `92f2fc71102fdfcc3ad318431a349efe815a1caade3e93b8161e06164b21bf32`
- [`notes/audit-1-r1.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/audit-1-r1.md) (blind Pro R1 PASS): `fe66ebb0ef5febc6fd72910b306f990ffd78ecb707df604e559f6fdae104dd50`
- [`notes/watch-3-g2.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/watch-3-g2.md) (Gate 2 `CLEAR`): `3ea808d58200a12161da16195a36aab3e06c55b35a327664c15ba64bddd879f6`
- [`notes/watch-4-g3.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/watch-4-g3.md) (Gate 3 `PASS/CLEAR`): `d189bd75504bf77d983b01935d3054c4ac20bc031bf7613831489a518f79f1cc`
- [`notes/novelty-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/novelty-scout-1.md): `e1868e4c4ead05407b945c3ac25600f0802ac11361324d31c107accef9ea41fb`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/basaldella-terui-lmcs2010-ludics-church-rosser/notes/scout-1-attack.md): `40bf04e2aa020d16a05ffeed1c8e857841ebbfc87b38d3a21aa4119796ca0a9f`

## 2. Internal Audit Trail (`audit-1`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-1-r1.md`, `2026-12-29` — PASS, `0` blocking defects, `3` minor non-blocking nits `N1–N3`):**
  - Verified verbatim definitions against `arXiv:1011.1625v2` (`meaningfinalfinal.tex`, ll. 470–1600, and `lmcs.cls` ll. 442–463): `Def. 1.1`, identity-free definition, commented conjunction-preserving cut rule (ll. 1074–1083), `Def. 1.7`, `Ex. 1.8(3)`, `Def. 1.9`, `Lem. 1.10`, and `Thm. 1.12`.
  - Verified **Prop. 0** (`Example 1.8(3)`), **Thm. 1** (Versions 1a open depth-6, 1b closed depth-5, 1c finitely generated deterministic; fixed redex depth, zero $\Omega$-subdesigns, strong convergence SC1 forcing finiteness, failure of $\beta\Omega$-CR), **Thm. 2** (closed linear deterministic collapsing tower $T$, depths $3k+4, 3k+1 \to \infty$, $T_A \neq T_B$ fixed points of single-step, transfinite, and productive parallel reductions), **Thm. 3** (positive CR on $\mathcal{D}_{\mathrm{fin}}$ under $\longrightarrow_{\mathrm{BT}}$, Lems. 3.1–3.4 sandwich + simultaneous substitution + Takahashi complete development), and **Thm. 4** (normal-form invariance & `UN` on full $\mathcal{D}$).
  - **Independent adversarial checks executed by `audit-1`:** multi-argument simultaneous substitution with variable capture & name swap (`7/7` reducts joined at `dev(D)` and preserved `[[.]]`), nested `Sum` bound-variable capture + $\Omega$-branch (`11/11` reducts joined and preserved `[[.]]`), and `T8` strict set-replacement collision split.
  - **Minor non-blocking nits (`N1–N3`; `PROOF.md` kept verbatim):**
    - **`N1`:** Primary-source environment numbering off by 1 in §1.1 (`lmcs.cls` shares a single counter: `l-equiv` is **Lemma 1.3** [cited as 1.2], `conj binary` is **Definition 1.4** [cited as 1.3], `conj extension` is **Definition 1.5** [cited as 1.4]; `1.7–1.12` are exact).
    - **`N2`:** `verified_bt_steps` in `verify.py` varies slightly across runs (`3025` / `3077` / `3106` / `3136`) solely from unsorted `set`/`frozenset` iteration + `T7` `[:2]` slice under random `PYTHONHASHSEED` (all steps verified via `verify_bt_path`; comment on l. 1351 says `capped at 10` while code caps `T7` at `2`).
    - **`N3`:** Minor expositional clarity notes in Thm. 2(3) (include finite subdesigns of $K, K_0, K_1$ in $\mathcal{R}$ for positive arity) and Thm. 3 (implicit 3-sorted distinction between $\Rightarrow_1^{\mathrm{pre}}$ and $\Rightarrow_1^{\mathrm{pos}}$).

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/basaldella-terui-lmcs2010-ludics-church-rosser/verify.py` (exit `0`, ~57s):

```text
AST_SELF_AUDIT=PASS nodes=11661
THEOREM1_COUNTEREXAMPLES=PASS open=9 closed=6 det=6
THEOREM2_COLLAPSING_TOWER=PASS steps_A=12 steps_B=12
THEOREM3_FINITE_CR_BT=PASS suite=8 takahashi_edges=55 verified_bt_steps=3025 joined_2step=325
THEOREM4_NF_INVARIANCE=PASS cases=6 edges=197
ALL_CHECKS_PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-3`, `notes/watch-3-g2.md`, `2026-12-30T01:49Z`, `CLEAR`):** Checked `novelty_grep.py`, `isitsolved_watch.py` (`4/4`), HexagonMath (`4/4`), Figshare (`4/4`), Zenodo (`4/4`, incl. `21829530` finite ludics separation distinct), GitHub repos (`4/4`), OA `W2761783297` (`cbc=10`), `OCv2` (`3/3`), **`S2 44/44 next=None`**, `arXiv` (`8/8`; `1011.1625v2` latest), **`16` `.src` scans** (incl. `2112.14967` L256 confirming only weak Thm. 1.12 confluence as of Dec 2021), and `10` `search_web` queries. `0` prior resolutions found.
  - *G2 residuals:* `OA cites/search`, `CR` (×2), `S2 ARXIV/search` `429` (DOI `/citations` returned `44/44 next=None`); unread bodies (`Terui11`, `BaeldeDS15`, `Saurin25`, `Doumane17`, `Petit11`, `BasaldellaT10`, `BasaldellaST10/11`, `RAPIDO` 2015, `zenodo.21829530` archive contents); `DBLP`/`zbMATH`, GitHub code search.
- **Gate 3 (`watch-4`, `notes/watch-4-g3.md`, `2026-12-30T01:47:30Z`, `PASS/CLEAR`, disjoint from G2 & R1):** Checked `targets/` & `RESULTS.md` (`0` dups), `novelty_grep.py`, `WATCHLIST.md`, `isitsolved_watch.py` (`4/4`), OA `W2761783297` (`cbc=10`), CR (`4/None`), `OCv2` (`3/3`), **`S2 44/44 next=None`**, **`7` `.src` scans** (incl. `2112.14967` `L256–262`), `arXiv` (`4/4`), Zenodo (`4/4`), DataCite (`3/3`), HAL (`4/4`), HexagonMath (`4/4`), Figshare (`3/3`), GitHub REST (`6/6 200`), and `2` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* `OA filter=cites:` & `S2 ARXIV:1011.1625` `429`; unread bodies (`Terui 2011`, `Baelde–Doumane–Saurin 2015`, `Saurin 2025`, `Doumane 2017`, `Di Giamberardino 2011`); `Palomar`, `DBLP` (Anubis PoW), `zbMATH` (SSL), GitHub code search (`401`).

## 5. Non-Claims & Scope Limits

- Strict set-replacement $\longrightarrow_{\mathrm{rep}}$ on non-terminating $\mathcal{D}_{\mathrm{fin}}$, unboundedly parallel $\beta\Omega$-reduction, and degenerate signatures ($|A|=0$ or $|A|=1, \mathsf{ar}(a)=0$) explicitly remain open and are NOT claimed.
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
