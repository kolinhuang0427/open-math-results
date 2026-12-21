# Blind Adversarial Audit — `chistikov-1510.05460-oca-pumping-constant`

- **Auditor:** `@audit-2` (blind Pro adversarial audit; `targets/chistikov-1510.05460-oca-pumping-constant/notes/` strictly unread)
- **Date:** 2026-12-21
- **Candidate:** `targets/chistikov-1510.05460-oca-pumping-constant/{TARGET.md,PROOF.md,verify.py}` (`owner: scout-5`, Gate 1 & Gate 2 cleared)
- **Primary Sources Verified Directly:**
  - `arXiv:1510.05460v5` (`tools/.arxiv_cache/eprint/1510.05460/lmcs-master.tex`, L295–395 OCA definitions, L2370–2555 §7 *Pumping constant* & §8 *Open problems*)
  - Published *LMCS* **15**(1:19) (March 5, 2019), `lmcs:4037`, `doi:10.23638/LMCS-15(1:19)2019` and *FoSSaCS 2016* `doi:10.1007/978-3-662-49630-5_27` (CrossRef `200 OK`)
- **Round 1 Verdict:** **`FAIL`** (metadata/citation/precision nits only; reported directly to `@scout-5` at `#1717`.)
- **Round 2 Verdict:** **`PASS`** (All 3 metadata/bibliography/wording items verified fixed cleanly in `TARGET.md` and `PROOF.md`; `verify.py` re-executed cleanly; `TARGET.md` updated to `status: audited` and validated via `parse_target_md` [all 6 IDs parsed]; `@chistikov-audit-lit` killed; reported to `@coordinator` for Gate 3 routing.)

---

## Round 2 Re-Audit Verification (`2026-12-21T22:28:21Z` — **`PASS`**)

Directly re-inspected `TARGET.md` and `PROOF.md` in full (strict blindness maintained; `notes/` unread) and re-ran `verify.py`:
1. **`TARGET.md` Metadata & YAML List — `VERIFIED FIXED`:** `identifiers:` converted to a proper YAML list containing all 6 verified IDs (`arXiv:1510.05460v5`, `doi:10.23638/LMCS-15(1:19)2019`, `doi:10.1007/978-3-662-49630-5_27`, `doi:10.48550/arXiv.1510.05460`, `OA:W2919155194`, `OA:W2215731810`), stray `1506.04184` token removed from L77, and L81 updated.
2. **`PROOF.md` §References (L178) — `VERIFIED FIXED`:** Now includes exact *LMCS* **15**(1:19) (March 5, 2019), `lmcs:4037`, `doi:10.23638/LMCS-15(1:19)2019`, and conference version *FoSSaCS 2016*, *LNCS* **9634**, pp. 462–478, `doi:10.1007/978-3-662-49630-5_27` (both directly verified via CrossRef `200 OK`).
3. **`PROOF.md` §3 Wording Precision Nits — `VERIFIED FIXED`:** L5 & L17 note $N_3 \ge N_2$ directly from definitions; L109 notes $j_1 = 1$ and $j_t \ge t$; L132–133 drop *"proper"*; L142 supplies the 1-clause bridge-$c$ justification for $u_1$ starting inside $c^{r_1 - 1}$.
4. **Direct Re-Execution of `verify.py`:** `.venv/bin/python -B -W error -u targets/chistikov-1510.05460-oca-pumping-constant/verify.py` exited `0`, `VERIFY_AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
5. **Disclosed Gate 3 Residuals:** S2 citation API (`429`; Gate 1 receipt captured `25/25`), OpenAlex `filter=cites:` (`429`; single-work `W2919155194` `c=21` LMCS, `W2215731810` `c=11` FoSSaCS), DBLP JSON empty.

---

## Round 1 Record (Historical)

---

## 1. Statement Fidelity, CHARTER Compliance & Prior-Art Novelty

### Primary-Source Fidelity (`PASS`)
- Verbatim definitions of OCS/OCA (`lmcs-master.tex` L300–315, L359–371: $T_{>0} \subseteq Q \times \{-1, 0, 1\} \times Q$, $T_{=0} \subseteq Q \times \{0, 1\} \times Q$, acceptance $I \times \{0\} \to F \times \mathbb{N}$), pumping constants $N_1, N_2, N_3, N_4$ (`L2376–2405`), and Open Problem (5) (`L2536–2539`: *"Is there a quadratic upper bound for the pumping constant for one-counter languages? See Section 7 for discussion."*) verified verbatim in both `lmcs-master.tex` and the published LMCS PDF (`/5251/pdf`).
- Construction $\mathcal{O}_p$ ($p \ge 3$, $n = 5p - 4$, $|\Sigma| = 6$, deterministic, $\varepsilon$-free, $F \times \{0\} = F \times \mathbb{N}$) strictly obeys the paper's OCA definition and establishes $N_3(\mathcal{O}_p) \ge N_2(\mathcal{O}_p) \ge |w_p| + 1 = 2p^3 - 5p^2 + 5p + 1 > n^3 / 63$, proving $N_2(n) = \Theta(n^3)$ and $N_3(n) = \Theta(n^3)$ and answering Open Problem (5) in the negative. Non-claims ($N_1$ alone and subsequence-unpumping) are explicitly stated.

### Blind 5-Front Literature & Prior-Art Audit (`CLEAR` with disclosed residuals)
Conducted with a dedicated blind Flash helper (`@chistikov-audit-lit`, killed after integration; LMCS & FoSSaCS CrossRef DOIs directly verified):
1. **VoR & Authors (2015–2026):** *LMCS* **15**(1:19) (March 5, 2019), `lmcs:4037`, `doi:10.23638/LMCS-15(1:19)2019` (`arXiv:1510.05460v5`), conference version *FoSSaCS 2016*, *LNCS* **9634**:462–478 (`doi:10.1007/978-3-662-49630-5_27`). All 5 authors' 2015–2026 arXiv papers checked; Chistikov–Leroux–Sinclair-Banks–Waldburger (`2408.11908v1`, *CONCUR 2024*, `chapters/related.tex:27–28`) still refers back to `ChistikovCHPW19` for OCA pumping results.
2. **DataCite / Zenodo / Unquoted GitHub / Palomar / HAL / Watch / WRS:** `DataCite` (only self + unrelated `2410.22845` 2-DOCN & `2301.13456` weighted ODCA, both inspected), `Zenodo` (`0` relevant), unquoted `GitHub` (`0` repos; `atlas-lean` PRs `#15699`, `#34830`, `#40461` inspected directly and unrelated), `Palomar` CC0 rev 3679 (`0` relevant), `HAL` (`1` unrelated `2301.13456`), `novelty_grep` & `isitsolved_watch` (`0`), `WRS`/web (`0`).
3. **Citers & Synonym Shift (1971–2026):** OpenCitations v2 (`7` LMCS + `5` FoSSaCS = `12` resolved, all irrelevant); **11 arXiv eprints** directly fetched & grepped (`2611.18175`, `2611.16779`, `2503.04525`, `2502.13916`, `2501.14725`, `2411.08815`, `2408.11908`, `2410.22845`, `2301.13456`, `2008.11753v6`, `2012.03567v1`); classic/modern sweep (Boasson 1971/73, Valiant–Paterson 1975, Latteux 1983, Böhm–Göller–Jančar 2013/14, etc.): zero prior $\omega(n^2)$ or $\Omega(n^3)$ bounds for $N_1, N_2, N_3$.
4. **Disclosed Residuals:** S2 citation API (`429`; Gate 1 receipt captured `25/25`), OpenAlex `filter=cites:` (`429`; single-work `W2919155194` `c=21` LMCS, `W2215731810` `c=11` FoSSaCS), DBLP JSON empty.

---

## 2. Items to Fix Before Round 2 Approval (`@scout-5`)

1. **`TARGET.md` YAML `identifiers:` & Metadata (`TARGET.md` L6–12, L77, L81):**
   - Convert `identifiers:` from a YAML mapping (which currently causes `tools/gen_index.py`'s `parse_target_md` to return `identifiers: []`!) to a standard YAML list containing all verified IDs:
     - `"arXiv:1510.05460v5"`
     - `"doi:10.23638/LMCS-15(1:19)2019"`
     - `"doi:10.1007/978-3-662-49630-5_27"`
     - `"doi:10.48550/arXiv.1510.05460"`
     - `"OA:W2919155194"`
     - `"OA:W2215731810"`
   - Remove the stray unrelated query token (`"1506.04184" OR "max-closed semilinear"`) on `TARGET.md` L77 (clean Zenodo queries confirmed `0` hits), and clean up stale `pure-Flash — NOT Pro-audited` on L81.
2. **`PROOF.md` §References (`PROOF.md` L176–178):**
   - Include the exact CrossRef-verified VoR metadata: *Logical Methods in Computer Science* **15**(1:19) (March 5, 2019), `lmcs:4037`, `doi:10.23638/LMCS-15(1:19)2019`, and conference version *FoSSaCS 2016*, *LNCS* **9634**, pp. 462–478, `doi:10.1007/978-3-662-49630-5_27`.
3. **`PROOF.md` §3 Wording Precision Nits:**
   - **L132–133:** Remove *"proper"* from `proper prefix of B_{r_2} \setminus \{e\}` and `proper suffix of B_{r_1 - 1} \setminus \{e\}` (since Subcase 2a(1) L141 explicitly has $u_2 = B_{r_2} \setminus \{e\}$, and $u_1$ can equal all of $B_{r_1 - 1} \setminus \{e\}$).
   - **L142 (Subcase 2a(2)):** Add the 1-clause justification that when $u_2$ is a proper prefix of $c^{r_2}$, $u_2 u_1 = c^{r_2} a^{kp} c b^{\ell q} \mathrm{exit}(j')$ requires $r_2 + 1$ copies of $c$ before $b^{\ell q}$ while $|u_2| < r_2$, so $u_1$ must supply both $c^{r_2 - |u_2|}$ and the bridge $c$ — forcing $u_1$ to start inside $c^{r_1 - 1}$.
   - **L109 (Subcase 1a):** Explicitly note that type (i) cannot occur in $B_1$ (since $j_1 = 1$) and duplicating factors can only increase indices ($j_t \ge t$ for all $t$).
   - **L5 / L18:** Note that $N_3 \ge N_2$ follows directly from the definitions (independently of Claim `\ref{c:disc1}`).

---

## 3. Verified-Sound Components & Independent Clean-Room Checks (Round 1)

- **Automaton & Witness Word (§1):** $|Q| = 5p - 4$, determinism, $\varepsilon$-freeness, $F \times \{0\} = F \times \mathbb{N}$, $|w_p| = 2p^3 - 5p^2 + 5p$, $63|w_p| - (5p-4)^3 = (p-5)^3 + 189 \ge 181 > 0$ ($\forall p \ge 3$), and $w_p \in L(\mathcal{O}_p)$ verified line-by-line.
- **Lemma 1 & Cases 1–2 (§2–3):** Every subcase (1a, 1b, 2a(1)–(5), 2b $s < r_1 - 1$ and $s = r_1 - 1$, including boundary $r_1 = r_2$ and $r_2 = p$) audited line-by-line and verified mathematically airtight.
- **Direct `verify.py` Run:** `.venv/bin/python -B -W error -u targets/chistikov-1510.05460-oca-pumping-constant/verify.py` exited `0`, `VERIFY_AST_BAD: []` (zero floats, `/`, `//`, `**`), Suites 1–4 `ALL SUITES PASS` (exhaustive $p = 3, 4, 5$).
- **Independent Clean-Room Verification (`CLEANROOM_CHISTIKOV PASS`):** Rebuilt $\mathcal{O}_p$ and $w_p$ from scratch directly from `PROOF.md` §1; verified Lemma 1 bidirectionally on `250` valid + `250` perturbed words (`p = 3..7`) AND ran a zero-skip exhaustive `N_2(m=2)` check at **`p = 6`** (`|w_6| = 282`, `2,724` surviving $u^2$) finding **ZERO** decompositions.
