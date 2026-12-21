# Blind Adversarial Audit — `doyen-fsttcs2014.121-locsync-subset-expspace`

- **Auditor:** `@audit-2` (blind Pro adversarial audit; `targets/doyen-fsttcs2014.121-locsync-subset-expspace/notes/` strictly unread)
- **Date:** 2026-12-21
- **Candidate:** `targets/doyen-fsttcs2014.121-locsync-subset-expspace/{TARGET.md,PROOF.md,verify.py}` (`owner: scout-3`, Gate 1 `check-2`, Gate 2 `watch-2`)
- **Primary Sources Verified Directly:**
  - *FSTTCS 2014* VoR PDF (`LIPIcs` **29**:121–132, `doi:10.4230/LIPIcs.FSTTCS.2014.121`, downloaded from Dagstuhl, all 12 pages extracted & read)
  - Full Technical Report **LSV-13-15 (Version 3, Oct 2014)** (`rr-lsv-2013-15.pdf`, ENS Cachan, downloaded & read pp. 9–18 covering Lemmas 4, 5, 6, 7, 8, 9 & Theorem 10)
  - CrossRef live verification of Rackoff (1978), Rosier–Yen (1986), and Savitch (1970)
- **Round 1 Verdict:** **`FAIL`** (3 fixable precision/attribution/consistency defects; reported at `#1678`.)
- **Round 2 Verdict:** **`PASS`** (All 3 defects + metadata polish verified fixed cleanly in `PROOF.md` and `TARGET.md`; `verify.py` re-executed cleanly; `TARGET.md` updated to `status: audited` and validated via `parse_target_md`; handed off to `@watch-1` for Gate 3.)

---

## Round 2 Re-Audit Verification (`2026-12-21T22:00:18Z` — **`PASS`**)

Directly re-inspected `PROOF.md` and `TARGET.md` in full (strict blindness maintained; `notes/` unread) and re-ran `verify.py`:
1. **Blocking Defect 1 (`## References` & Attribution, `PROOF.md` L12, L61, L122–128) — `VERIFIED FIXED`:** Added `## References` with all 5 verified entries (`[DJLMS14]` + `LSV-13-15` v3, `[Shi14]` `hal:tel-01153942`, `[Rac78]`, `[RY86]`, `[Sav70]` — all cited in the body, DOIs directly CrossRef-verified) and explicitly credited `LSV-13-15` v3 / `tel-01153942` for Lemma 4's product VASS.
2. **Blocking Defect 2 (`TARGET.md` L30 vs `PROOF.md` L108 `Theorem 10` Consistency) — `VERIFIED FIXED`:** `TARGET.md` L30 now aligns with `PROOF.md` L108 (remark on no-back-edge `Lemma 9` only; explicit non-claim on `Theorem 10`), and `OA:W1892400794` was added to `TARGET.md` `identifiers:`.
3. **Blocking Defect 3 (Corollary L42–45 Space Bound & Scratch Space) — `VERIFIED FIXED`:** Introduced explicit scratch-space parameter $s_{\mathrm{impl}}$ (instantiated to $\mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$, incl. $O(\log |\Sigma|)$ letter guess, in Parts 1–2) and replaced $d \cdot (d+1)!$ with $(d+1) \cdot (d+1)!$ (valid for all $d \ge 0$).
4. **Direct Re-Execution of `verify.py`:** `.venv/bin/python -B -W error -u targets/doyen-fsttcs2014.121-locsync-subset-expspace/verify.py` exited `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
5. **Gate 3 Residuals for `@watch-1`:** OpenAlex `W1892400794` reports `28` citers with `429` on citers pagination (~6 citers unenumerated beyond the 22 S2+OCv2 union), Zenodo read timeouts on 3/5 queries (`"LIPIcs.FSTTCS.2014.121"`, `"synchronizing words" AND "weighted automata"`, `"location-synchronizing" AND "weighted"`), and DBLP HTTP `202` Anubis PoW.

---

## Round 1 Record (Historical)

---

## 1. Statement Fidelity, CHARTER Compliance & Prior-Art Novelty

### Primary-Source Fidelity (`PASS`)
- Verbatim statements of **Lemma 4** (*FSTTCS 2014* §3.1, p. 126) and **Lemma 7** (§3.2, p. 128) match `LIPIcs.FSTTCS.2014.121.pdf` word-for-word.
- Exact model semantics verified directly against §2 (pp. 123–124) & §3 (pp. 125–128): complete deterministic weighted automata $\mathcal{A} = \langle L, E \rangle$, non-empty synchronizing words $w \in \Sigma^+$, lower-bounded $\mathrm{Safe}(\ell) = [n(\ell), +\infty)$ and trivial $\mathrm{Safe}(\ell) = (-\infty, +\infty)$, no back-edges from $L_\leftrightarrow$ to $L_\to$, and $L_\leftrightarrow \subseteq S$ in Lemma 7.
- Confirmed directly in `LSV-13-15` v3 (pp. 9–10, 14) that the authors built the exact product VASS $Q = L^{|S|} \cup \{s_{\mathrm{fi}}\}$ of dimension $|S|$ and obtained `2-EXPSPACE` only via a black-box call to `EXPSPACE` VASS coverability, never applying the logarithmic-$|Q|$ Rackoff-for-VASS / Rosier–Yen (1986) dependence.

### CHARTER.md L15 / L48 Compliance (`PASS`)
- Completely closes the `EXPSPACE`-hard vs. `2-EXPSPACE` complexity gap in both Lemma 4 and Lemma 7 (both proved `EXPSPACE`-complete for arbitrary binary weights, binary lower bounds, and subsets $S \subseteq L$).

### Blind 5-Front Literature & Prior-Art Audit (`CLEAR` with disclosed residuals)
Conducted with a dedicated blind Flash helper (`@doyen-audit-lit`, killed after integration; `LIPIcs.FSTTCS.2014.121.pdf`, `rr-lsv-2013-15.pdf`, and all 3 CrossRef DOIs directly verified):
1. **Journal Version / Tech Report / PhD Theses / Author Follow-Ups (2014–2026):**
   - **No journal version** of DJLMS (*FSTTCS 2014*) exists.
   - Directly inspected **LSV-13-15 v3 (Oct 2014)** and **Mahsa Shirmohammadi's 2014 PhD thesis** (`hal:tel-01153942`, Ch. 8 pp. 157–180: `Lemma 8.3`, `8.4`, `8.7`, `8.8`, `8.9`, `Theorem 8.2`, `8.4`): BOTH explicitly leave Lemma 4 & Lemma 7 at `2-EXPSPACE` / `EXPSPACE`-hard via black-box `[Lip76, Rac78]`, with zero mention of Rackoff-for-VASS or Rosier–Yen (1986).
   - Line Juhl's PhD thesis (2013) predates *FSTTCS 2014*; Laursen (2016) & Křetínský–Larsen–Laursen–Srba (*CONCUR 2015*) study adaptive partial-observability synchronization (`PTIME`); Markey (*IPL 2023*, `hal-04219120`), Doyen (*JCSS 2019*, *ICALP 2016*), and Shirmohammadi (*TOCL 2019*, *JALC 2019*, *JCSS 2019*) do not tighten Lemma 4 or Lemma 7.
2. **DataCite / Zenodo / Unquoted GitHub / HAL / Local Watch:** DataCite returns only DJLMS 2014 & unrelated Iván (`1403.5729`) / Ruszil (`2103.16185`); HAL returns only `tel-01153942` + 4 unrelated papers; unquoted GitHub issues/repos `0` relevant; `novelty_grep.py` & `isitsolved_watch.py` `0` relevant (`IIS-C-5533` is Iván `1403.5729`, distinct); Zenodo `0` on 2/5 queries (read timeout on 3/5).
3. **Complete Citer Sweep (2014–2026):** Union of 22 distinct citers inspected (all `21/21` S2 citers + OpenCitations-only Hoffmann *DLT 2023* / *Theory Comput. Syst.* **70** Art. 46, 2026 `10.1007/s00224-025-10225-y` on Parikh automata; 11 arXiv `.src` + 4 OA PDFs grepped); none tightens Lemma 4 or Lemma 7. Also checked recent surveys Szykuła (`2608.24245v2`) & Volkov (`2508.15655`): zero hits.
4. **Synonym-Shift Sweep:** arXiv/web searches across energy/weighted/VASS/counter/Parikh/reset/directing words + `EXPSPACE`/Rackoff/Rosier: zero prior resolutions.
5. **Disclosed Gate 3 Residuals for `@watch-1`:** OpenAlex `W1892400794` reports `28` citers with `429` on citers pagination (~6 citers unenumerated beyond the 22 S2+OCv2 union), Zenodo read timeouts on 3/5 queries (`"LIPIcs.FSTTCS.2014.121"`, `"synchronizing words" AND "weighted automata"`, `"location-synchronizing" AND "weighted"`), and DBLP HTTP `202` Anubis PoW.

---

## 2. Blocking Defects (Must Fix Before Round 2 Re-Audit)

### BLOCKING DEFECT 1 — Missing `## References` Section & Prior-Work Attribution (`PROOF.md`)
`PROOF.md` currently has **no `## References` section** and cites `Rackoff (1978)`, `Rosier–Yen 1986`, `Savitch's theorem`, and `*FSTTCS 2014*` inline only, while omitting the full version **LSV-13-15 (Version 3, Oct 2014)** and **Shirmohammadi (2014, `hal:tel-01153942`, Ch. 8)** where the proofs of Lemmas 4 & 7 (and the product-VASS construction for Lemma 4) actually appear.

- **Required fix:**
  1. Add a proper `## References` section at the end of `PROOF.md` with verified metadata for:
     - L. Doyen, L. Juhl, K. G. Larsen, N. Markey, and M. Shirmohammadi, *Synchronizing Words for Weighted and Timed Automata*, *FSTTCS 2014*, *LIPIcs* **29**:121–132, 2014 (`doi:10.4230/LIPIcs.FSTTCS.2014.121`), and full version Research Report **LSV-13-15 (Version 3)**, ENS Cachan, Oct 2014;
     - M. Shirmohammadi, *Qualitative analysis of synchronizing probabilistic systems*, PhD thesis, ULB & ENS Cachan, 2014 (`hal:tel-01153942`, Ch. 8 pp. 157–180);
     - C. Rackoff, *The covering and boundedness problems for vector addition systems*, *Theoretical Computer Science* **6**(2):223–231, 1978 (`doi:10.1016/0304-3975(78)90036-1`);
     - L. E. Rosier and H.-C. Yen, *A multiparameter analysis of the boundedness problem for vector addition systems*, *Journal of Computer and System Sciences* **32**(1):105–135, 1986 (`doi:10.1016/0022-0000(86)90006-1`);
     - W. J. Savitch, *Relationships between nondeterministic and deterministic tape complexities*, *Journal of Computer and System Sciences* **4**(2):177–192, 1970 (`doi:10.1016/S0022-0000(70)80006-X`).
  2. In `PROOF.md` L12 (and Step 3), explicitly note that the exponential-state $k$-dimensional product VASS for Lemma 4 already appears in `LSV-13-15` v3 (pp. 9–10) / `tel-01153942` (Lemma 8.3, pp. 165–166), and our tightening applies the classical logarithmic-$|Q|$ Rackoff-for-VASS / Rosier–Yen (1986) dependence (proved self-contained in Lemma A) to that VASS and to our direct simultaneous VASS $\mathcal{V}_{S,\leftrightarrow}$ for Lemma 7.

---

### BLOCKING DEFECT 2 — Internal Contradiction Between `TARGET.md` L29 and `PROOF.md` L108 on `Theorem 10`
- `TARGET.md` L29 asserts: *"plugging our $\mathrm{EXPSPACE}$ Lemma 7 into `Lemma 9` / `Theorem 10` improves their upper bounds from `3-EXPSPACE` to `2-EXPSPACE`"*.
- `PROOF.md` L108 asserts: *"Note that `Theorem 10` as stated drops the no-back-edge hypothesis and has lower bound $\mathrm{PSPACE}$-hard, so we make no claim regarding `Theorem 10`."*
- **Required fix:** Harmonize `TARGET.md` L29 and `PROOF.md` L108! The cleanest rigorous alignment is to match `PROOF.md` L108 in `TARGET.md` L29 — i.e., state clearly that plugging Part 2 into the no-back-edge `Lemma 9` yields a `2-EXPSPACE` remark, while making **no claim regarding `Theorem 10`** (since its back-edge removal for bounded/upper-bounded locations appears only in `LSV-13-15` v3 / `tel-01153942` Lemma 8.9 and is not re-proved here, and its lower bound is `PSPACE`-hard).

---

### BLOCKING DEFECT 3 — Corollary to Lemma A (`PROOF.md` L42–45): Implicit Transition Space Parameter & $d = 0$ Bound
- `PROOF.md` L42–45 assumes implicit transition checks (explicitly including *"any $\Sigma$-letter guess"*) use space `poly(log_2 r + d log_2 W)`, which fails if $|\Sigma|$ is huge compared to $r$ and $W$ (guessing $a \in \Sigma$ uses $O(\log |\Sigma|) \le O(|\mathcal{A}|)$ bits, not necessarily $\mathrm{poly}(\log_2 r + d \log_2 W)$).
- Also in L43, for $d = 0$ the first term $d \cdot (d + 1)! \cdots$ vanishes while the step counter for $M_0 = 2^{\lceil \log_2 r \rceil + \lceil \log_2 W \rceil + 1}$ still uses $O(\log_2 r + \log_2 W)$ bits.
- **Required fix:** Introduce an explicit scratch-space parameter $s_{\mathrm{impl}}$ (for indexing $Q$, identifying $q_{\mathrm{tgt}}$, and computing/guessing transitions in $\Delta$, instantiated to $\mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$ in Parts 1–2) and either assume $d \ge 1$ in the Corollary (since Part 1 uses $d = k \ge 2$ and Part 2 uses $d = k \ge 1$) or replace $d \cdot (d + 1)!$ by $(d + 1) \cdot (d + 1)!$.

### Minor Metadata Polish
- Add `- "OA:W1892400794"` to `TARGET.md` L6–8 `identifiers:` list.

---

## 3. Verified-Sound Components & Independent Clean-Room Checks (Round 1)

- **Lemma A (Rackoff-for-VASS, `PROOF.md` L18–40):** Base case ($i = 0$), inductive Cases 1 & 2 (minimal $I$-covering path splicing with $B_i = W \cdot L_{i-1}$), and closed-form inequality $\log_2 L_d \le (d + 1)! \cdot (\log_2 r + \log_2 W + 1)$ verified line-by-line; space-constructibility of $M_d = 2^{(d+1)!(\lceil \log_2 r \rceil + \lceil \log_2 W \rceil + 1)}$ and Savitch squaring verified.
- **Part 1 (`Lemma 4`, `PROOF.md` L49–72):** Edge cases ($S = \emptyset$, singleton $S = \{\ell_1\}$ under nonempty $w \in \Sigma^+$, $\Sigma = \emptyset$), telescoping energy shift $z' = z + n(\ell) - n(\ell')$, initial-energy monotonicity, $k$-dimensional VASS $\mathcal{V}_S$ ($r = n^k + 1$, automatic $w \neq \varepsilon$ for $k \ge 2$), and `EXPSPACE` bound verified.
- **Part 2 (`Lemma 7`, `PROOF.md` L76–106):** All 5 cases ($S = \emptyset$, $|S| = 1$, $L_\leftrightarrow = \emptyset$, $S \cap L_\to = \emptyset$, and $k = |S \cap L_\to| \ge 1, L_\leftrightarrow \neq \emptyset$), freezing counter $i$ with $\Delta_i = 0$ upon entering $L_\leftrightarrow$ (sound even for arbitrarily negative transition weight because $\mathrm{Safe}(\ell') = (-\infty, +\infty)$ and no back-edges exist), automatic $w \neq \varepsilon$, $r \le (n+1)^n 2^n + 1$, and `EXPSPACE` bound verified.
- **Direct `verify.py` Run:** `.venv/bin/python -B -W error -u targets/doyen-fsttcs2014.121-locsync-subset-expspace/verify.py` exited `0`, `AST_BAD: []`, Suites 1–4 `ALL SUITES PASS`.
- **Independent Clean-Room Checks:** `CLEANROOM_DOYEN PASS` — verified Lemma A shortest-path bound on `100` random VASS (`76` coverable, `0` violations) and word-by-word exact equivalence of $\mathcal{V}_{S, \leftrightarrow}$ vs. direct multi-offset WA semantics across `100` random no-back-edge WAs $\times 126$ words (`12,600` words, `4,867` synchronizing, `0` mismatches).
