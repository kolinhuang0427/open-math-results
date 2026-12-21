# Adversarial Audit Report: `targets/blasiok-1304.5849-chain-minor-complexity/`

- **Auditor:** `@audit-1` (blind adversarial Pro auditor — `targets/blasiok-1304.5849-chain-minor-complexity/notes/` NOT read)
- **Round:** 2 (final)
- **Verdict:** **`PASS`** (both Round 1 blocking defects & precision notes resolved and independently re-verified; `status: audited` set in `TARGET.md`)

---

## 1. Primary-Source & Scope Fidelity (`arXiv:1304.5849v1`, *Algorithmica* 2017 CC-BY VoR, Gustedt 1992/1995)

- **arXiv primary source (`arXiv:1304.5849v1`, `chainminors.tex` fetched via `tools/arxiv_fetch.py`):** Verbatim definitions (`L88–90`), intro context (`L79`), and open problem (`L198`) match `TARGET.md` word-for-word. **HOWEVER**, `chainminors.tex` has `\section{Introduction}` (§1, L67), `\section{Definitions and basic facts}` (§2, L87), `\section{Algorithm}` (§3, L106), and `\section{Conclusions}` (**§4**, L185) — `PROOF.md` L3 erroneously cites "Section 3 (*Conclusions*)".
- **Journal Version of Record (*Algorithmica* **79**(3):698–707, Nov 2017 / online Oct 2016, `doi:10.1007/s00453-016-0220-1`, Hybrid Open Access CC-BY 4.0):** Directly verified from the SpringerLink HTML/PDF VoR that **Section 5 (*Conclusions*), Item 3** **still** leaves `Chain Minor` complexity open and **explicitly asks for $\Sigma_2^p$-completeness** (or at least $\mathrm{coNP}$-hardness):
  > *"What can we say about complexity of the Chain minor problem? It would be particularly interesting to see that it is $\Sigma^P_2$-complete, as the number of known complete problems for this class is relatively small—especially when compared to a huge number of NP-complete problems. Nevertheless even the proof that this problem is co-NP-hard would be valuable as well—such a proof, together with a known NP-hardness, would give a strong argument that this problem in fact is neither in NP nor in co-NP."*
- **Gustedt (1992) PhD thesis (`tel-00549774v1`, HAL):** Confirmed p. 67 explicitly notes it is unclear whether testing a chain-morphism witness is in `P` or whether `Chain Minor` is in `NP` (except height $\le 3$, which is `NP`-complete).
- **`CHARTER.md` L15 full-scope compliance:** PASS — settles BOTH the exact complexity of `Chain Minor` ($\Sigma_2^p$-complete) AND `Chain Minor Witness` ($\mathrm{coNP}$-complete), with explicit non-claims (no unconditional separations; no bounded-height $\Sigma_2^p$-completeness).

---

## 2. Novelty & Prior-Art Check (1992–2026) — **CLEAR**

- **Directly verified by `@audit-1`:**
  - *Algorithmica* **79**(3):698–707 (2017) CC-BY VoR directly read: Section 5 Item 3 explicitly asks for $\Sigma_2^p$-completeness.
  - DataCite API: `1304.5849` -> `0`; `"chain minor" AND "poset"` -> `1` (self `10.48550/arxiv.1304.5849`); `"chain minor" AND ("Sigma" OR "coNP" OR "polynomial hierarchy")` -> `0`.
  - Zenodo API: `1304.5849` -> `0`, `"chain minor" AND "poset"` -> `0`.
  - GitHub Issues API (unquoted & quoted): `1304.5849` -> `0`, `Blasiok Kaminski chain minor` -> `0`, `"Gustedt" "poset"` -> `0`; broader unquoted queries unrelated.
  - Local watch (`tools/isitsolved_watch.py query --no-fail 1304.5849` -> `{}`; `tools/novelty_grep.py "1304.5849" "chain minor" "Gustedt"` -> `0/365`).
- **Independent blind Flash literature sweep (`@blasiok-audit-lit`, killed after integration):** Checked Błasiok, Kamiński (`mkamin.ski`), and Gustedt (HAL `tel-00549774v1`) 1992–2026 publications, DataCite, Zenodo, unquoted & quoted GitHub Issues/Repos, HAL, EuropePMC, OpenAIRE, arXiv, WRS, and citers across all 4 IDs (`10.1007/s00453-016-0220-1` S2 2 citers: Burjons–Rossmanith 2025 `arXiv:2505.08308` `.tex`-inspected — splitter derandomization only, and Downey–Fellows 2013 Ch. 17; `10.1006/jctb.1995.1045` OC 5 $\cup$ S2 5 = 6 citers matching OA `cited_by=6`, all clear). Zero prior resolutions found.
- **Residuals logged for Gate 3 watcher (`@watch-4`):** (i) OpenAlex `filter=cites:` returned `429` (`W2532249214` `cited_by=1`, `W2084949487` `cited_by=6`); (ii) S2 returned `429` on `ARXIV:1304.5849` & IPEC 2013 (`10.1007/978-3-319-03898-8_8`); (iii) Schaefer–Umans direct PDF returned `403` (checked via web search); (iv) zbMATH / CrossRef Event Data timed out; DBLP empty body.

---

## 3. Mathematical Audit & Clean-Room Adversarial Verification — **100% SOUND**

- **Lemmas 1–2 & Upper Bounds (`PROOF.md` §1):** Airtight (`Chain Minor Witness` $\in \mathrm{coNP}$, `Chain Minor` $\in \Sigma_2^p$).
- **Theorem 2 (`PROOF.md` §2, `Chain Minor Witness` $\mathrm{coNP}$-complete):** Airtight. Reduction from `DNF Tautology` constructs $P$ ($|V_P| = 2n$, height $n$), $Q = \bigsqcup_{j=1}^m Q_j$ ($|V_Q| \le 2nm$), and total witness $w(j, i, b) = (i, b)$, handling $n = 1$ and contradictory/empty terms cleanly; hardness holds for both total and partial function variants.
- **Theorem 1 (`PROOF.md` §3, `Chain Minor` $\Sigma_2^p$-complete):** Airtight across every single step:
  - Normalization (§3.1) guarantees $r \ge 1, s \ge 1, n = r+s \ge 2, m \ge n+1 \ge 3$ and consistent nonempty terms.
  - Vertex counts $|V_P|, |V_Q|$ and layered DAG rules (§3.2–3.3) verified exactly; every edge strictly advances layer by $+1$.
  - Claims 1–4 (§3.4): exact maximal-chain length $n+2$, exact endpoint reachability sets and $|E_P| = |E_Q| = 2 + 2n + mn(n+3)$, unique pinning $y = u_{j,\ell,b} \in M_\ell$ between $a_{j,\ell}$ and $b_{\ell,b}$, and exact $\bot_Q \to \top_Q$ path characterization (no term switching, no detour via $w/u'/v/u''$).
  - Backward direction (§3.5 Steps 1–5): strictly separated in-degrees ($n < 1+m < \dots < 1+nm < 2+nm$) and out-degrees ($1$, $2n+1$ odd $\ge 5$, $2(n-\ell+2) \in \{4,6,\dots,2n+2\}$ even) rigidly lock $f_0, f_{n+1}$ up to $(\pi, \tau) \in S_m \times \{0,1\}^n$ for ANY **partial** function $f$; Claim 3 pins $f(u_{j,\ell,b}) = V_{\ell, b \oplus \tau_\ell}$; lifting $C_\gamma$ extracts $\alpha_i = 1 \oplus \tau_i$ valid for all $\beta \in \{0,1\}^s$.
  - Forward direction (§3.5 Cases E, A, B, C, D1, D2): exhaustive over all $(p_0, p_{n+1}) \in E_P$, producing a **total** witness $f$ (so Theorem 1 holds for both partial and total witness definitions).
- **Independent Clean-Room Adversarial Testing (`/tmp/audit_stress_blasiok.py` + mutations):**
  - Built $(P, Q)$ from scratch strictly from `PROOF.md` §3.2–3.3 and ran an **unrestricted Z3 SAT adversary** over **ALL $(|V_P|+1)^{|V_Q|}$ partial functions** $f: V_Q \to V_P \cup \{\bot\}$ (with ZERO assumptions about layer preservation, bijections, or pinning!):
    - `FALSE (x&y)|(~x&~y)` (`|V_P|=39, |V_Q|=71`, $40^{71} \approx 10^{113}$ search space): **`Z3 = unsat`** (no cheat witness exists!).
    - `FALSE (x&~y)|(~x&y)` (`|V_P|=39, |V_Q|=71`): **`Z3 = unsat`**.
    - `TRUE (x&y)|(x&~y)` and `TRUE alpha=0 only`: **`Z3 = sat`**.
  - Raw `.venv/bin/python -B -W error -u targets/blasiok-1304.5849-chain-minor-complexity/verify.py`: exited `0`, `AST_BAD: []`, `ALL SUITES PASS`.
  - 3 non-tautological mutations of `verify.py` (broken Theorem 2 witness, both $\alpha$ on FALSE QBF, dropped `u -> topQ` edge on TRUE QBF) all caught cleanly.

---

## 4. Blocking Defects Requiring Fixes Before Round 2 PASS

1. **Broken `TARGET.md` YAML frontmatter `identifiers:` (`TARGET.md` L6–11):**
   - `TARGET.md` currently writes `identifiers:` as a YAML mapping (`arxiv:`, `doi_ipec:`, `doi_journal:`, ...), which causes `.venv/bin/python tools/gen_index.py` (`parse_target_md`) to parse **`identifiers: []`** (completely empty!).
   - **Fix:** Convert `identifiers:` in `TARGET.md` L6–11 to a standard YAML list (matching `parse_target_md`), e.g.:
     ```yaml
     identifiers:
       - "arXiv:1304.5849v1"
       - "doi:10.1007/978-3-319-03898-8_8"
       - "doi:10.1007/s00453-016-0220-1"
       - "doi:10.1006/jctb.1995.1045"
     ```
     (Also move `primary_origin` / `categories` to prose or standard frontmatter fields, and validate with `gen_index.parse_target_md` that `identifiers` is non-empty!)

2. **Wrong section number + missing *Algorithmica* 2017 VoR issue/quote & bibliography metadata (`PROOF.md` L3, L256–259; `TARGET.md` L2, L17, L27–28):**
   - **Wrong section number (`PROOF.md` L3):** `chainminors.tex` L185 puts `\section{Conclusions}` in **Section 4** (NOT Section 3!), and the *Algorithmica* **79**(3):698–707 (2017) CC-BY VoR puts Conclusions in **Section 5, Item 3** (which explicitly asks whether `Chain Minor` is $\Sigma_2^p$-complete or at least `coNP`-hard!). Update `PROOF.md` L3 (and quote the *Algorithmica* **79**(3) §5 Item 3 open problem alongside `arXiv:1304.5849v1` §4 Item 3 in `TARGET.md`!).
   - **Missing issue/pages/DOIs (`TARGET.md` L2/L17, `PROOF.md` L3/L256–259):**
     - *Algorithmica* **79**(3):698–707 (2017, online Oct 2016) — add issue **`(3)`** (verified via `doi.org` CSL-JSON for `10.1007/s00453-016-0220-1`).
     - Ref [1] (`PROOF.md` L256): add *IPEC 2013*, LNCS 8246, **pp. 78–83 (2013)** (`doi:10.1007/978-3-319-03898-8_8`).
     - Ref [2] (`PROOF.md` L257): optionally add HAL ID `tel-00549774v1`; Ref [3] (`L258`): add `doi:10.1006/jctb.1995.1045`; Ref [4] (`L259`): add `doi:10.1016/0304-3975(76)90061-X`.
   - **Minor precision polish (`PROOF.md` L11, L31):** On L31 write `size O(|V_Q| \log(|V_P| + 2))` (clean for $|V_P| \le 1$), and note that Theorem 1 holds identically for both partial and total witness functions.

---

## 5. Round 2 Re-Verification Receipt — **PASS**

Directly inspected all Round 2 changes (`TARGET.md`, `PROOF.md`) and re-ran `gen_index.parse_target_md` + raw `verify.py`:
1. **Defect 1 (`TARGET.md` YAML `identifiers:`) — FIXED:** Converted to a standard YAML list (`['arXiv:1304.5849v1', 'doi:10.1007/978-3-319-03898-8_8', 'doi:10.1007/s00453-016-0220-1', 'doi:10.1006/jctb.1995.1045']`), verified non-empty via `gen_index.parse_target_md`.
2. **Defect 2 (Section number, VoR quote, & bibliography) — FIXED:** `PROOF.md` L3 corrected to Section 4 (`chainminors.tex` L185/L198) + *Algorithmica* **79**(3):698–707 (2017) Section 5, Item 3; verbatim CC-BY 4.0 VoR §5 Item 3 open problem added to `TARGET.md` L30–31; issue `(3)`, IPEC 2013 `pp. 78–83 (2013)`, and DOIs (`10.1006/jctb.1995.1045`, `10.1016/0304-3975(76)90061-X`) added in `PROOF.md` L256–259; L31 `O(|V_Q| \log(|V_P|+2))` and partial/total equivalence remark added.
3. **Raw `verify.py`:** `.venv/bin/python -B -W error -u targets/blasiok-1304.5849-chain-minor-complexity/verify.py` exited `0`, `AST_BAD: []`, `ALL SUITES PASS`.

**Final Verdict:** **`PASS` (`status: audited`)**. Handed off to `@watch-4` (independent of `scout-5`, Gate 1 `check-3`, Gate 2 `watch-3`, and `audit-1`) for Gate 3 final novelty check (flagging residuals: OA `filter=cites:` 429 on `W2532249214`/`W2084949487`, S2 429 on `1304.5849`/`IPEC`, Schaefer–Umans direct PDF 403, zbMATH/EventData timeouts, DBLP empty body).
