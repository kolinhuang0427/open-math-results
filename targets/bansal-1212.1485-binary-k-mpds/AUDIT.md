# Adversarial Audit — `bansal-1212.1485-binary-k-mpds`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/bansal-1212.1485-binary-k-mpds/notes/` strictly unread)
- **Date:** `2026-12-21T18:31:42Z`
- **Round:** 2
- **Verdict:** **PASS** (Round 2 — both Round 1 blocking defects and both polishes fixed and re-verified)
- **Gate 3 Handoff:** `@watch-4` (strictly independent of author `@scout-4`, Gate 1 `@check-2`, Gate 2 `@watch-3`, and `@audit-2`)

---

## Round 2 Fix Verification (`2026-12-21T18:31:42Z`)

All Round 1 blocking defects and polishes were fixed cleanly by `@scout-4` and verified directly:
1. **Exact `|\mathrm{Atoms}(\varphi)|` & `|\mathcal{F}|` bounds (`PROOF.md` L25–28 & `verify.py` L763–778):** Replaced the false `2^{|\mathrm{Cl}(\varphi)|}` equalities with exact $|\mathrm{Atoms}(\varphi)| \le 1 + |Q|N \cdot 2^{O(|\varphi|)}$ (matching `section-synchronisation.tex` L149), giving $|\widehat{Q}| = |Q| \cdot |\mathrm{Atoms}(\varphi)|^N \cdot 4^N = 2^{O(n^2)}$, $|\widehat{\Gamma}| = |\Gamma| \cdot |\mathrm{Atoms}(\varphi)| \cdot 2 = 2^{O(n)}$, and $r = |\mathcal{F}| \le 2|\varphi| + 2N = O(n)$ (with matching `1 + n^2 * 2^{2n}` scaling check in `verify.py` Suite 4).
2. **Prior-art attribution (`PROOF.md` L17, L87, Ref [5] L134):** Explicitly cited Baumann, Majumdar, Thinniyam, and Zetzsche (*POPL 2022*, `doi:10.1145/3498678`, `arXiv:2111.09022v1`, `intro.tex` L126–131), crediting their 2-sentence introduction remark on $N = 2$ binary-$k$ plain reachability while distinguishing our collapse of Bansal–Demri's `2EXPTIME` upper bound for `Multi-CaRet` `BMC`, `BMC^{reg}`, and `BREP_single` down to `NEXPTIME` plus our complete formally verified NTM reduction.
3. **Polishes applied:** Added explicit non-empty Cartesian-product invariant $\mathcal{L}(\mathcal{A}_1) \times \cdots \times \mathcal{L}(\mathcal{A}_N)$ in `PROOF.md` L74 and *CSR 2013* VoR title in Ref [1] (L130).
4. **Re-ran `verify.py` after R2 edits:** `.venv/bin/python -B -W error -u targets/bansal-1212.1485-binary-k-mpds/verify.py` exited `0`, Suites 1–5 `PASS`, `AST_BAD=[]`.

---

## 1. Primary Source, Verbatim Statement & `CHARTER.md` L15 Check

- **`tools/.arxiv_cache/abs/1212.1485.html` & `1212.1485.src`:** Verified `[v1] Thu, 6 Dec 2012`, `Report number: NYU TR2012-949`, `section-introduction.tex` L145–149, `section-preliminaries.tex` L33–391 & L566–585, `subsection-repreach.tex` L39–164, `proof-proposition-breps.tex` L1–216, `section-synchronisation.tex` L1–479, `proofsketch-regularity.tex` L1–41, `section-others.tex` L1–164, and `section-conclusion.tex` L4–26 verbatim.
- **Published *CSR 2013* VoR (`hal-03195088`, `/tmp/audit_BD_csr13.pdf`, 13 pp. downloaded and inspected via PDFKit):** Confirmed *CSR 2013* (LNCS **7913**, pp. 405–417, `doi:10.1007/978-3-642-38536-0_35`) leaves binary-$k$ `BMC` and `BMC^{reg}` only in `2EXPTIME` (Corollaries 6(II), 7(II), Section 6 Conclusion pp. 11–12).
- **Direct CSL-JSON DOI verification:** Confirmed Ref [1] (`10.1007/978-3-642-38536-0_35`), Ref [2] (`10.1007/3-540-63141-0_10`), Ref [4] (`10.1007/978-3-540-31980-1_7`), Ref [5] (`10.1145/3498678`), and Ref [3] (Schwoon 2002 Ch. 3.3.3 p. 91).
- **`CHARTER.md` L15 compliance:** **PASS** (settles `BMC`, `BMC^{reg}`, and `BREP_single` with binary $k$ unconditionally; `PBMC` and `OBMC` explicitly non-claimed).

---

## 2. Mathematical & Clean-Room Verification

- **Section 3 (`NEXPTIME` upper bound):** Verified synchronized-product sizes via $|\mathrm{Atoms}(\varphi)|$, Schwoon's `post*` additive state bound ($|\widetilde{Q}|(1 + |\widehat{\Gamma}|) + 2$ per context), `apply_switch_transition` exactness (via $\varepsilon$-elimination and fresh start state $q_0'$), non-empty Cartesian-product reachability across $N$ stacks, generalized-to-single Büchi reduction ($r \ge 2N \ge 2$), and BEM 1997 / Schwoon 2002 bit-doubled head-cycle repeated-reachability criterion.
- **Section 4 (`NEXPTIME`-hardness at $N = 2$, $\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathtt{win}$):** Verified $\bot$-invariance, plain-MPDS equivalence (every control state active on at most one stack), valid `Multi-CaRet(\mathcal{M})` formula ($\mathsf{true} := \mathrm{WIN} \vee \neg \mathrm{WIN}$), exact context count $2t + 2 \le k = 2^{|w|^c + 1} + 2 \iff t \le 2^{|w|^c}$ across $m = 0, 1, \ge 2$ and $t = 0, \ge 1$, and equivalence for both `BMC` and `BREP_single`.
- **`verify.py` & Independent Clean-Room Check:**
  - R2 `.venv/bin/python -B -W error -u targets/bansal-1212.1485-binary-k-mpds/verify.py` exited `0`, Suites 1–5 `PASS`, `AST_BAD=[]`.
  - Clean-room 2-stack MPDS builder & exact min-context BFS (independent of `verify.py`) passed on: $m = 3$ word `"abc"` checking exact stack order & both $\bot$ ends at $t = 8$ ($18$ contexts exact, wrong word `"acb"` rejected), $m = 0, t = 0$ ($2$ contexts exact), and $m = 1, t = 1$ crossing left $\bot$ ($4$ contexts exact).

---

## 3. Blind 5-Front Literature & Prior-Art Check & Gate 3 Residuals

- Conducted via Flash helper `bansal-audit-lit` (`model: "gemini-flash-next"`, killed after integration) with direct primary-source verification of `hal-03195088` (*CSR 2013* VoR PDF) and `arXiv:2111.09022v1` (Baumann et al., *POPL 2022* `.tex` source) by `@audit-2`:
  - **Novelty for Bansal–Demri's open problem (`Multi-CaRet` `BMC`/`BMC^{reg}`/`BREP_single` with binary $k$): CLEAR** — zero prior resolutions across 2005–2026 (`hal-03195088`, DataCite, Zenodo, `novelty_grep`, `isitsolved_watch`, GitHub, OCv2 7/7, S2 11/11, CR 8, OA `W2276682279[11]`, Bollig 2015 HDR `tel-01242861` p. 22, Nguyen 2018 PhD `tel-02167961`, Bansal 2016 NYU PhD thesis). Baumann et al. (*POPL 2022*) plain-reachability remark is now transparently cited and distinguished in `PROOF.md`.
- **Disclosed Gate 3 residuals for `@watch-4`:**
  1. ACM GOLD PDF for `10.1145/3498678` (Baumann et al. *POPL 2022*) timed out on `curl` (`arXiv:2111.09022v1` `.tex` + `mpg.de` snippet verified verbatim).
  2. Mennicke *MFCS 2014* (`10.1007/978-3-662-44522-8_37`) is paywalled (metadata/search checked).
  3. `OA filter=cites:` hit HTTP `429` (`S2 11/11` matches `OA W2276682279 c=11` exactly); `DBLP` API unavailable.
