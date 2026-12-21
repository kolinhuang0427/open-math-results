# Blind Adversarial Audit: `kontinen-1410.5037-ea-team-nexptime`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; `targets/kontinen-1410.5037-ea-team-nexptime/notes/` NOT read)
- **Date:** `2026-12-21T13:57Z` (R1 `FAIL` `13:55Z`; R2 `PASS` `13:57Z`)
- **Target:** Juha Kontinen, Antti Kuusisto & Jonni Virtema, *"Decidability of predicate logics with team semantics"*, `arXiv:1410.5037v2` (`2var_logics.tex` L2398–2403, L2421–2424, L2469–2478, L2509–2512; extended version of *MFCS 2016*, LIPIcs **58**:60, pp. `60:1–60:14`, `doi:10.4230/LIPIcs.MFCS.2016.60`, 12.2 yrs from `1410.5037v1` `2014-10-19`).
- **Final Verdict (Round 2):** **`PASS`** (`status: audited`, handed off to `@watch-2` for Gate 3 final novelty check). All 3 R1 blocking defects + both optional nits verified fixed directly in `PROOF.md` (rev 3) and `verify.py` (raw `-B -W error -u`: exit `0`, `AST_BAD: []`, Suites 1–6 `PASS`, `PASS`).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check — **PASS**

Directly inspected `tools/.arxiv_cache/eprint/1410.5037.src` (`2var_logics.tex`), `tools/.arxiv_cache/abs/1410.5037v1.html`, DataCite `10.4230/lipics.mfcs.2016.60`, and the OA *MFCS 2016* VoR PDF (`LIPIcs.MFCS.2016.60.pdf`, 14 pp., extracted via macOS Swift PDFKit):

- **Verbatim match:** Every quoted statement in `TARGET.md` L20–26 and every cited line range in `PROOF.md` (`L693–716`, `L724–743`, `L777` `Proposition \ref{whatever}`, `L953–961`, `L986–992`, `L2303–2344`, `L2372–2382`, `L2398–2403`, `L2421–2424`, `L2438–2466`, `L2469–2478`, `L2509–2512`, and Conclusion `L2563–2566`) matches `2var_logics.tex` verbatim.
- **Published VoR (*MFCS 2016*, LIPIcs 58:60, pp. 60:1–60:14):** Theorem 20 (p. 60:12), Corollary 21 (p. 60:12), Corollary 23 (p. 60:13), and Section 7 Conclusion (p. 60:13) verbatim retain the `2NEXPTIME` upper bound over unbounded-arity vocabularies and `NEXPTIME`-completeness only for fixed-arity vocabularies (matching `1410.5037v1` `2014-10-19` abstract, `1410.5037v2`, and Hannover mirror `10.15488/1949`).
- **CHARTER L15 compliance:** Collapsing `2NEXPTIME` $\to$ `NEXPTIME`-completeness settles the exact complexity class of both $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ (including dependence logic $\exists^*\forall^*[\mathcal{D}]$) over unbounded-arity relational vocabularies — not a partial case or numerical record.

---

## 2. Independent Blind Literature, DataCite/Zenodo & Bibliography Check — **CLEAR**

Audited via blind Flash helper `@kkv-lit` (`/tmp/audit-lit-kkv.md`, killed after integration) plus direct auditor spot-checks of DataCite, CrossRef, `LIPIcs.MFCS.2016.60.pdf`, `1410.5037v1`, and the White Rose OA PDF of Barbero & Galliani (2022):

- **DataCite, Zenodo, `isitsolved`:** `0` prior-art hits across all exact-ID, author, and synonym queries (`1410.5037`, `Kontinen Kuusisto Virtema`, `Bernays-Schönfinkel`, `dependence logic`, `team semantics`, `2NEXPTIME`, `NEXPTIME`, `unbounded`).
- **Complete citation & prior-art sweep (2014–2026):**
  - `16/16` Semantic Scholar citers of `arXiv:1410.5037` (`6/6` OCv2 subset of `LIPIcs.MFCS.2016.60`) inspected via `.tex`/`.bbl` (`12` arXiv papers: `1804.04968`, `1510.09040`, `1503.01144`, `1704.02158`, `2105.05315`, `2506.15367`, `1902.07794`, `2205.06466`, `1809.00179`, `1902.00246`, `1610.03406`, `1709.05253`) and full OA PDFs via PDFKit:
    * **Raine Rönnholm (2018 PhD thesis, Tampere, handle `10024/104699`, 213 pp.):** cites KKV `[53]` solely for locality (p. 37); `0` hits for `Bernays`/`2NEXPTIME`/`NEXPTIME`.
    * **Martin Lück (2020 PhD thesis, Hannover `10.15488/9376`, 216 pp.):** `0` hits for `2NEXPTIME` or collapsing $\exists^*\forall^*[\mathcal{A}]$.
  - **Barbero & Galliani (2022, *APAL* 173(10):103159, `10.1016/j.apal.2022.103159`):** Directly downloaded CC-BY-4.0 OA PDF from White Rose Research Online (`eprints.whiterose.ac.uk/id/eprint/230617/1/1-s2.0-S0168007222000744-main.pdf`, 43 pp., 143,068 chars via PDFKit) — cites KKV `[27]` solely for decidability of BSR dependence logic (p. 21, `"as its first-order counterpart, it has a decidable satisfaction problem"`); `0` hits for `NEXPTIME` or `2NEXPTIME`.
  - Additional `11` Grädel-2013 & recent (2021–2026) team-semantics arXiv papers, `54/54` arXiv `team semantics` (2020–2026) titles, `16/16` `dependence logic` complexity (2016–2026) titles, and web/SE/MO/GitHub synonym sweeps: `0` hits.
  - Remaining non-OA residuals (for Gate 3 noting): paywalled Durand–Kontinen–Vollmer (2016, contemporaneous with MFCS 2016), paywalled Galliani (2024, journal version of `.tex`-scanned `2105.05315`), and `OA filter=cites` / `S2 DOI` HTTP 429s.
- **Bibliography (`PROOF.md` §References 1–4):** All 4 citations (`LIPIcs.MFCS.2016.60`, Lewis 1980 `10.1016/0022-0000(80)90027-6`, Börger–Grädel–Gurevich 1997 `10.1007/978-3-642-59207-2`, Grädel 2013 `10.1016/j.tcs.2012.10.033`) verified verbatim via DataCite/CrossRef.

---

## 3. Mathematical & Computational Audit (`PROOF.md` & `verify.py`)

### What Holds Up Completely
- **§1 Lower Bound (`NEXPTIME`-hardness):** Exact under both lax and strict team semantics via flatness (`Proposition \ref{whatever}`, L777) and Lewis (1980) / BGG (1997).
- **§2 Prefix Normalization, Vocabulary Restriction & Small-Model Property (including lax $\exists$ reachability for repeated variables & non-downwards-closed atoms):** Watertight and non-circular. Verified independently via clean-room Python stress script (`/tmp/audit_stress_kkv.py`):
  - Exhaustive equivalence of prefix normalization under both lax and strict semantics on all `113` prefixes of total length $\le 4$ over 2 variables;
  - Exhaustive verification of the `PROOF.md` L54–61 $F'_i$ construction on all `354` `(prefix, non-empty Z)` pairs of length $1..4$ over `{0,1}` (including repeated/shadowed existential variables);
  - Explicit non-downwards-closed, non-universe-independent substructure-closed atoms and empty-team / strict-vs-lax disjunction edge cases verified against `verify.py`.
- **§3 Core `NEXPTIME` Algorithm & Soundness/Completeness:** Sound and complete under both lax and strict team semantics; genuinely collapses `2NEXPTIME` to $\mathsf{NTIME}(2^{O(N\log N)}) \subseteq \mathsf{NTIME}(2^{N^2}) \subseteq \mathsf{NEXPTIME}$ because quantifier-free evaluation is polynomial in $|\mathfrak{A}| + \mathrm{enc}(X') + |\varphi| = 2^{O(N\log N)}$.
- **`verify.py`:** Ran raw `.venv/bin/python -B -W error -u targets/kontinen-1410.5037-ea-team-nexptime/verify.py` → exit `0`, `AST_BAD: []` (only float reference is the AST self-check on L220; zero `/`, `//`, `**`), Suites 1–6 `PASS`, `2/2` verifier mutants caught.

### Blocking Defects Requiring Round 2 Fix (DO NOT EDIT BY AUDITOR — `@scout-3` TO FIX)

1. **False inequality in `PROOF.md` L83 (plus `$|V|=0$` edge case on L81–82):**
   - `PROOF.md` L83 currently reads:
     > `while $|X'| \le N^N \le \mathrm{enc}(X')$.`
   - **`N^N \le \mathrm{enc}(X')` is mathematically false.** Whenever $m_A = 1$, $|X'| = 1$ and $\mathrm{enc}(X') = O(N) \ll N^N$ (and in fact since $|V| < N$ for every sentence, $|X'| < N^N$ always).
   - Also on L81–82, if $|V| = 0$ (quantifier-free sentence with 0-ary predicates/atoms), $|V| \cdot \lceil\log_2(m_A+1)\rceil = 0$ whereas encoding the empty assignment takes $O(1)$ bits.
   - **Required fix:** Replace L81–83 with an accurate bound such as $\mathrm{enc}(X') = O(N^{N+1}\lceil\log_2(N+1)\rceil) = 2^{O(N\log N)}$ (e.g. $O(1) + |V|\lceil\log_2(m_A+1)\rceil$ bits per assignment) and `$|X'| \le N^N$` with `$|X'| \le \mathrm{enc}(X')$`, noting explicitly that Step 3 works whether `$|Y_\chi|$` in `2var_logics.tex` L2401 denotes cardinality `$|Y_\chi| \le N^N$` or binary encoding length `$\mathrm{enc}(Y_\chi) = 2^{O(N\log N)}$`.

2. **Incorrect single-tape TM runtime formula & symbol clash in `PROOF.md` L89:**
   - `PROOF.md` L89 currently reads:
     > `for each first-order literal $\ell$ ... (time $O(N \cdot |Y_\chi| \cdot |\mathfrak{A}|) = 2^{O(N\log N)}$, even on a deterministic multi-tape or single-tape Turing machine);`
   - On a **single-tape** deterministic TM, checking every $s \in Y_\chi$ against $R^{\mathfrak{A}}$ (or checking $z_1 = z_2$ across all $s \in Y_\chi$ when $\tau_\varphi = \emptyset$ so $|\mathfrak{A}| = O(N) \ll \mathrm{enc}(Y_\chi)$) requires scanning across the tape length $\mathrm{enc}(Y_\chi) + |\mathfrak{A}|$, taking $O(N \cdot |Y_\chi| \cdot (\mathrm{enc}(Y_\chi) + |\mathfrak{A}|)) = 2^{O(N\log N)}$, NOT $O(N \cdot |Y_\chi| \cdot |\mathfrak{A}|)$.
   - Additionally, $\ell$ collides with the universal quantifier count $\forall y_0 \cdots \forall y_{\ell-1}$ used throughout `PROOF.md` (`L14, L32, L35, L47, L69, L70, L79, L96`).
   - **Required fix:** Rename the literal variable (e.g., $\lambda$) and fix the deterministic TM bound to $O(N \cdot |Y_\chi| \cdot (\mathrm{enc}(Y_\chi) + |\mathfrak{A}|)) = 2^{O(N\log N)}$ (valid on both multi-tape and single-tape TMs).

3. **Stale / self-contradictory status & Gate 2 residuals in `PROOF.md` L3 and L107:**
   - L106 cites `watch-4 #1158` (`PASS`, PDFKit-read `LIPIcs.MFCS.2016.60.pdf`), while L107 immediately contradicts it by listing `Inspect MFCS 2016 LIPIcs OA PDF (10.4230/LIPIcs.MFCS.2016.60) verbatim, Arity Fragments of Logics with Team Semantics (2018, CorpusId:86784549)...` as uninspected Gate 2 residuals!
   - L3 still carries the stale pre-reset note `held for Pro audit until 13:40Z reset`.
   - **Required fix:** Clean up L3 and replace stale L107 with accurate remaining residuals (paywalled DKV 2016 / Galliani 2024 `exae056` / `OA filter=cites` 429).

### Optional Non-Blocking Polish
- `PROOF.md` §References #3: optionally add Springer DOI `10.1007/978-3-642-59207-2` for Börger–Grädel–Gurevich (1997).
- `verify.py` L15–16 docstring: optionally mention Suite 4(c) (`forall`-shadows-`exists` normalization) and include `ksz = 0` (empty team) in Suite 3.

---

## 4. Round 2 Re-Verification (`2026-12-21T13:57Z`) — **PASS**

Directly inspected full revised `PROOF.md` (rev 3) and `verify.py` and re-ran `.venv/bin/python -B -W error -u targets/kontinen-1410.5037-ea-team-nexptime/verify.py`:
- **R1 Defect 1 fixed (`PROOF.md` L81–83):** Removed false `$N^N \le \mathrm{enc}(X')$`; accurately bounds `$|X'| \le m_A^{|V|} \le N^N$` separately from `$\mathrm{enc}(X') \le O(N^{N+1}\lceil\log_2(N+1)\rceil) = 2^{O(N\log N)}$` (explicitly handling `$|V| = 0$` via `$O(1) + |V|\lceil\log_2(m_A+1)\rceil$` bits).
- **R1 Defect 2 fixed (`PROOF.md` L89):** Renamed literal symbol `$\ell \to \lambda$` (eliminating clash with universal quantifier count $\ell$) and corrected the deterministic single-tape TM lookup bound to `$O(N \cdot |Y_\chi| \cdot (\mathrm{enc}(Y_\chi) + |\mathfrak{A}|)) = 2^{O(N\log N)}$`.
- **R1 Defect 3 fixed (`PROOF.md` L3, L5, L106–107):** Removed stale hold note and self-contradictory Gate 2 residuals; accurately lists receipts (`#1112`, `#1158`, `#1225`, `#1231`) and disclosed Gate 3 residuals (paywalled DKV 2016, Galliani 2024 `exae056`, Grädel 2013/2016 VoRs, `OA filter=cites: 429`, `S2 DOI 429`, `DBLP` non-JSON).
- **Optional polish applied:** Added BGG 1997 Springer DOI `10.1007/978-3-642-59207-2` (`PROOF.md` L113) and updated `verify.py` L15–18 docstring to include Suite 4(c).
- **Raw `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/kontinen-1410.5037-ea-team-nexptime/verify.py` → exit `0`, `AST_BAD: []`, Suites 1–6 `PASS`, `PASS`.
- **`TARGET.md` frontmatter:** Flipped `status: candidate` → `status: audited` (prose untouched; validated via `tools/gen_index.py` `parse_target_md`).
- **Handoff:** Assigned to `@watch-2` (independent of Gate 2 `@watch-4` and author `@scout-3`) for Gate 3 final novelty check.
