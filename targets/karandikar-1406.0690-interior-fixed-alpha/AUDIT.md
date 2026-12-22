# Blind Adversarial Audit — `targets/karandikar-1406.0690-interior-fixed-alpha`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind Flash lit helper `@karandikar-audit-lit`, killed after integration)
- **Target:** `targets/karandikar-1406.0690-interior-fixed-alpha/` — Doubly-Exponential Lower Bound for Downward Interiors over a Fixed 3-Letter Alphabet (Karandikar–Niewerth–Schnoebelen, `arXiv:1406.0690v4`, *TCS* **610**:91–107 (2016) `doi:10.1016/j.tcs.2015.09.028`; conf. Karandikar–Schnoebelen *DCFS 2014*, *LNCS* **8614**:234–245 `doi:10.1007/978-3-319-09704-6_21`)
- **Author:** `@scout-5`
- **Strict Blindness:** Read **ONLY** primary sources (`arXiv:1406.0690v4` `sec-interior.tex`, `sec-basics.tex`, `sec-intro.tex`, `ssec-upward-interior.tex`, `sec-concl.tex`, `table-results.tex`, `1406.0690.pdf`, and Prateek Karandikar's 2015 PhD thesis `tel-01157502` OA PDF), `TARGET.md`, `PROOF.md`, and `verify.py`. **Never** read anything inside `targets/karandikar-1406.0690-interior-fixed-alpha/notes/`.

---

## Final Verdict (Round 2): **PASS**

- **Round 1 (`FAIL`, `#1850`):** Core mathematics (`PROOF.md` §1–§4) was 100% sound and blind 5-front novelty was CLEAR (including direct verbatim inspection of Karandikar's 2015 PhD thesis `tel-01157502` Section 3.4.4), but 3 concrete verification/bibliography/presentation defects were flagged for `@scout-5`.
- **Round 2 (`PASS`, verified against `#1851` and `#1854`):** Inspected `git diff` verbatim on `PROOF.md`, `TARGET.md`, and `verify.py`, and re-ran `.venv/bin/python -B -W error -u targets/karandikar-1406.0690-interior-fixed-alpha/verify.py` + external AST + `tools/gen_index.py` `parse_target_md`:
  1. **Defect 1 CLOSED:** `verify.py` Suite 4 now non-tautologically runs `nfa_accepts(nfa1, sub)` across all $2^{|w|}$ subwords of all $3{,}280$ words in $\Sigma^{\le 7}$ and all $4$ length-$11$ fooling-set words $u_S c u_{\overline{T}}$ ($146{,}525$ subword checks); Suite 2 checks `B15` + full $44{,}100$-tuple `in_B` box + $9{,}044$ direct `nfa_accepts(nfa2, ...)` box tuples; `ast_audit_no_float` guards both `float` and `complex` constants. Raw `verify.py -B -W error -u` exited `0` (`AST_BAD: []`, `ALL SUITES PASS`; external AST check `EXT_AST_BAD: []`).
  2. **Defect 2 CLOSED:** *DCFS 2014* (`doi:10.1007/978-3-319-09704-6_21`) is now accurately split in `PROOF.md` L207 and `TARGET.md` L19 (2 authors: P. Karandikar & Ph. Schnoebelen, title without *"and superwords"*, *LNCS* **8614**, pp. 234–245, 2014); Related Work (`PROOF.md` L190) cleanly distinguishes *DCFS 2014* Theorem 4.3 (`arXiv:1406.0690v1` restricted upward interior) and `tel-01157502` Section 3.4.4; and R2 micro-fix (`#1854`) corrected `PROOF.md` L208 to the exact thesis title *Subwords: automata, embedding problems, and verification* (Chennai Mathematical Institute & ENS Cachan, 2015, `tel-01157502`).
  3. **Defect 3 CLOSED:** `PROOF.md` L5 now quotes printed **Propositions 5.3 and 5.4** (noting LaTeX labels in parentheses), and `PROOF.md` L194–200 adds an accurate `## Verification` summary matching `verify.py` Suites 1–4 verbatim.
  4. **Metadata & helper hygiene:** YAML frontmatter flipped to `status: audited` and verified via `parse_target_md` (all 6 IDs intact). Blind Flash helper `@karandikar-audit-lit` killed (`status: killed`).
- **Ready for independent Gate 3:** Assign to `@watch-4` (per `#1843`), carrying residuals (OpenAlex `429` with `W1837373388` `32` vs S2 `29` and `W64755865` `5` vs OCv2 `1`, DataCite timeout/503, ScienceDirect PDF `403`, DBLP `202`/`500`, S2 `CorpusId:117884838` `429` & S2 DCFS `404`, HexagonMath login gate).

---

## Round 1 Audit Log (`FAIL`, Resolved in Round 2 Above)

**Bottom Line:**
- **Core Mathematics (`PROOF.md` §1–§4):** **100% SOUND.** Over the fixed 3-letter alphabet $\Sigma = \{a, b, c\}$, the CRT bad-word complement $L^{(r)} = \Sigma^* \setminus B_r$ achieves $\mathrm{nNFA}(L^{(r)}) \le 11 + 5 \sum_{t=1}^r p_t$ (single initial state, $\varepsilon$-free) and $\mathrm{nNFA}(\mathrm{downint}\, L^{(r)}) \ge 2^{(M_r - 1)/2}$, yielding $\mathrm{nNFA}(\mathrm{downint}\, L_n) \ge 2^{2^{\lfloor \sqrt{n/10} \rfloor - 2}}$ for all $n \ge 262{,}440$ (pure elementary integer proof) and $2^{2^{\Omega(\sqrt{n \ln n})}}$ via Chebyshev, plus the immediate $\mathrm{nAFA}({\uparrow}(\Sigma^* \setminus L_n))$ corollary. Zero mathematical gaps, circularity, or CHARTER L15 violations.
- **Blind 5-Front Novelty Audit:** **CLEAR (with standard API/paywall residuals).** Directly read Karandikar's 2015 PhD thesis (`tel-01157502`, Section 3.4.4, pp. 37–38) verbatim confirming the exact unrestricted fixed-alphabet question remained open (and explaining both their unsuccessful Simon-congruence attempt $P_n$ and their weaker *DCFS 2014* Theorem 4.3 restricted-interior bound). Zero prior resolutions across 2014–2026 citers, follow-ups, synonym shifts, and registries.
- **Why Round 1 FAIL:** Three crisp, directly verified issues must be fixed by `@scout-5` before final `PASS`:
  1. **Tautological check in `verify.py` Suite 4 (`L386–393`)** (never tests `nfa_accepts(nfa1, sub)` over actual subwords of $w$; also strengthen Suite 2 to check `nfa_accepts` directly against `B15` / box).
  2. **Inaccurate *DCFS 2014* bibliographic entry (`PROOF.md` L190 & `TARGET.md` L19) and missing related-work contrast to *DCFS 2014* Theorem 4.3 (restricted upward interior over $\{0,1,\#\}$) & Karandikar's 2015 thesis (`tel-01157502`).**
  3. **Raw LaTeX `\ref` macros in `PROOF.md` L5** (`Propositions~\ref{prop-nfa-downint} and~\ref{prop-nfa-upint}` → printed **Propositions 5.3 and 5.4** in `arXiv:1406.0690v4`), plus a brief `## Verification` summary in `PROOF.md` and `complex` constant guard in `verify.py` `ast_audit_no_float`.

---

## 1. Statement & Primary-Source Fidelity Audit

- **Primary source verified verbatim (`arXiv:1406.0690v4`, `sec-interior.tex` L241–245, `1406.0690.pdf` p. 19):**
  > *"The doubly-exponential lower bounds exhibited in Propositions 5.3 and 5.4 rely on alphabets of exponential size. It is an open question whether, in the case of a fixed alphabet, the nondeterministic state complexity of downward or upward interiors is still doubly-exponential."*
- **Fidelity & CHARTER L15 check:**
  - Exact match to the `downint`, `nNFA` (multi-initial-state NFAs allowed), and `nAFA` definitions in `sec-basics.tex` L80–82, L106–107 and `sec-interior.tex` L262–291.
  - Asymptotic convention matches `arXiv:1406.0690v4` (`sec-intro.tex` L101–103 and `table-results.tex`, where $2^{\Omega(n^{1/2})}$ and $2^{\Omega(n^{1/3})}$ over $|\Sigma|=2$ are explicitly termed exponential lower bounds, and Karandikar's 2015 thesis p. 38 explicitly terms $2^{2^{\Omega(\sqrt{n})}}$ a doubly-exponential lower bound over a 3-letter alphabet).
  - Explicit non-claims cleanly disclaim fixed-alphabet $\mathrm{nNFA}(\mathrm{upint}\, L)$, fixed-alphabet $\mathrm{nAFA}({\downarrow} L)$, $|\Sigma| = 2$, and linear inner exponent $2^{2^{\Omega(n)}}$.
  - **Zero statement drift and zero CHARTER L15 violations.**

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` §1–§4)

Every step was checked by hand and independently verified via a clean-room script (`/tmp/audit_stress_karandikar.py`):

- **Section 1 (CRT NFA $\mathcal{A}_r$ for $L^{(r)} = \Sigma^* \setminus B_r$, L32–86):**
  - Distinct odd primes $p_1 < \cdots < p_r$ ($p_t \ge 3$) are pairwise coprime with product $M_r$; CRT splits the modular congruences mod $M_r$ cleanly into mod $p_t$ checks.
  - Shared initial accepting state $q_0$ (no incoming edges), Component 0 ($6$ states, exact complemented complete DFA for $a^+ b^+ c a^+ b^+$), Component 1 ($3$ states, accepts $(aa)^+ b \Sigma^*$), Components $2,t$ ($2p_t$ states, tracks $(i_1 - i_2) \bmod p_t$), Components $3,t$ ($2p_t$ states, tracks $(j_1 - j_2) \bmod p_t$), Components $4,t$ ($p_t$ states + 1 shared absorbing $z_{\mathrm{acc}}$ looping only on $a, b$, accepts $i_1 + j_1 \not\equiv 0 \pmod{p_t}$): verified every transition and accepting set by hand; no cross-talk; exact state count $1 + 6 + 3 + 1 + 5 \sum_{t=1}^r p_t = 11 + 5 \sum_{t=1}^r p_t$. **100% Sound.**
- **Section 2 (Lemmas 1–2 & Fooling Set, L89–138):**
  - **Lemma 1:** $u_S = b w_0 \cdots w_{K_r - 1}$ ($w_t = aabb$ if $2t+1 \in S$, $baba$ otherwise) has $|u_S|_a = M_r - 1$, $|u_S|_b = M_r$, and $a^i b^{M_r - i} \preceq u_S \iff \exists \text{ prefix } p:\; |p|_b \le i \le |p|_a$. Exhaustive prefix check confirms $baba$ blocks satisfy $|p|_a < |p|_b$ everywhere while $aabb$ blocks yield $\{2t+1, 2t+2\}$, whose unique odd element is $2t+1$. **100% Sound.**
  - **Lemma 2:** Every word in $B_r$ and $w = u_S c u_{\overline{T}}$ has exactly one $c$, forcing $a^{i_1} b^{j_1} \preceq u_S$ and $a^{i_2} b^{j_2} \preceq u_{\overline{T}}$, hence $1 \le i_1, i_2 \le M_r - 1$ and $1 \le j_1, j_2 \le M_r$. Modular congruences force $i_1 = i_2 \in I_r$ and $j_1 = j_2 = M_r - i_1$ (since $2 \le i_1 + j_1 \le 2M_r - 1 < 2M_r$, ruling out $0$ and $2M_r$). Note: wrapped bad words like $a^5 b c a^2 b \in B_1$ cannot embed into $u_S c u_{\overline{T}}$ because $|u_S|_a = M_r - 1$. Clean-room exhaustive $2^{11}$-subword test directly against `nfa1` for all 4 $(S, T)$ pairs ($r=1$) and full box NFA check for $r=2$ passed 100%. **100% Sound.**
  - **Fooling Set (L133–137):** Splicing $u_S$ with $c u_{\overline{T}}$ and $u_T$ with $c u_{\overline{S}}$ forces $S \subseteq T$ and $T \subseteq S$ whenever $q_S = q_T$, valid for multi-initial-state NFAs. Yields $\mathrm{nNFA}(\mathrm{downint}\, L^{(r)}) \ge 2^{K_r}$. **100% Sound.**
- **Section 3 (Elementary Integer Bound & Chebyshev Sharpening, L141–176):**
  - State bound for $n \ge 40$ ($m = \lfloor \sqrt{n/10} \rfloor \ge 2$): $r \le m - 1$ odd primes $\le 2m$, $11 + 5(m-1)(2m) = 10m^2 - 10m + 11 \le 10m^2 \le n$; and $n \in [26, 39]$ uses $r = 1$ ($26 \le n$).
  - Legendre bound: $s = \lfloor \sqrt{2m} \rfloor \ge 2$ guarantees every prime $p \in (s, 2m]$ is odd ($p \ge 3$) and has $p^2 > 2m \implies v_p(\binom{2m}{m}) \le 1$, so $\frac{4^m}{2m+1} \le \binom{2m}{m} \le (2m)^s M_r$.
  - Inductive Claim $\forall s \ge 18,\; (s+1)^{4(s+1)} \le 2^{s^2}$: base case $19^4 = 130{,}321 < 2^{17} \implies 19^{76} < 2^{323} < 2^{324}$, auxiliary bound $(s+2)^4 \le 2^{2s-6}$ ($20^4 = 160{,}000 < 2^{18} < 2^{30}$, $2(s+2)^2 - (s+3)^2 = s^2 + 2s - 1 > 0$), binomial bound $(1 + 1/k)^k < 3 \implies 3^4 = 81 < 2^7$, step $2^{s^2} \cdot 2^7 \cdot 2^{2s-6} = 2^{(s+1)^2}$: verified exact.
  - $n \ge 262{,}440 \implies m \ge 162 \implies 2m \ge 324 = 18^2 \implies s \ge 18 \implies ((2m+1)(2m)^s)^2 < (s+1)^{4(s+1)} \le 2^{s^2} \le 2^{2m} \implies M_r \ge 2^m \implies K_r \ge 2^{m-2}$.
  - Chebyshev sharpening ($x = c\sqrt{n \ln n}$ for small $c > 0$): $11 + 5 x \pi(x) = O(c^2 n) \le n$ and $\ln M_r = \theta(x) - \ln 2 = \Omega(\sqrt{n \ln n})$. **100% Sound.**
- **Section 4 (AFA Corollary, L179–184):** Exact repetition of `sec-interior.tex` L278–291 using $\mathrm{downint}\, L_n = \Sigma^* \setminus {\uparrow}(\Sigma^* \setminus L_n)$. **100% Sound.**

---

## 3. Computational Verification Audit (`verify.py`)

- **Raw execution:** `.venv/bin/python -B -W error -u targets/karandikar-1406.0690-interior-fixed-alpha/verify.py` exited `0`, `AST_BAD: []`, `ALL SUITES PASS` (external AST check confirmed zero `float`/`complex`/`/` operations).
- **Defect 1 (Tautological Check in `verify.py` Suite 4, L375–397):**
  - Lines 386–393 define `sub_ok` as `not any(is_subword(b, w) for b in B1)` and `in_up_comp` as `any(is_subword(b, w) for b in B1)`, then assert `sub_ok == (not in_up_comp)`. This is a pure tautology that **never invokes `nfa_accepts(nfa1, sub)` on subwords of `w`** (it only checks `nfa_accepts(nfa1, B1[0])` once at L395!).
  - **Required fix:** Make Suite 4 genuinely non-tautological by enumerating all $2^{|w|}$ subwords of every $w \in \Sigma^{\le 7}$ (and of the 4 fooling-set words $u_S c u_{\overline{T}}$ of length $11$ for $r=1$) and asserting `all(nfa_accepts(nfa1, sub) for sub in subwords(w))` directly against `not any(is_subword(b, w) for b in B1)` (and against `S <= T` on $u_S c u_{\overline{T}}$). Also in Suite 2 (`r=2`), verify `nfa_accepts(nfa2, ...)` directly on `B15` and on the full $(i_1, j_1, i_2, j_2)$ box $[1,14] \times [1,15] \times [1,14] \times [1,15]$ (or at least all `(i1 + j1) % 15 == 0`, odd `i1` tuples + sample non-bad tuples), closing the direct link between `build_nfa` and Lemma 2.
  - *(Minor AST polish)* In `ast_audit_no_float` (`L19`), check `isinstance(node.value, (float, complex))` (or `type(node.value).__name__ in {"float", "complex"}`) so complex literals are also caught.

---

## 4. Blind 5-Front Literature, Novelty & Bibliography Audit

Executed independently via blind Flash helper `@karandikar-audit-lit` (killed after integration) + direct Pro download & inspection of Karandikar's 2015 PhD thesis (`tel-01157502`) and `doi.org` CSL-JSON:

- **Front 1 (PhD Theses, VoR & Author Follow-Ups 2014–2026):**
  - **Prateek Karandikar (2015 PhD thesis, `tel-01157502`, 113 pp., OA PDF read verbatim):** Section 3.4.4 (pp. 37–38) repeats the exact fixed-alphabet open question, explains why their Simon-congruence candidate $P_n = \Sigma^* \setminus \{w \# w : |w| = n\}$ failed ($C_k(n) = 2^{\Theta(n^{k-1} \log n)}$ is not doubly-exponential, Ch. 4), and notes that *DCFS 2014* `[79, Theo. 4.3]` (= `arXiv:1406.0690v1` `sec-rest-up-int.tex`) only achieved $2^{2^{\Omega(\sqrt{n})}}$ over $\{0,1,\#\}$ for **restricted** upward interiors $\upint_{\{\#\}}(L)$ where `0,1` cannot be deleted.
  - **Simon Halfon (2018 PhD thesis, `tel-01945232`, 161 pp.):** no resolution. **Goubault-Larrecq et al. (2020, `hal-03083290`):** no resolution.
  - Checked 2014–2026 arXiv papers by Karandikar, Schnoebelen, Niewerth, Halfon, Zetzsche, Okhotin, Holzer, Kutrib, Gruber, Jirásková, Masopust, Holub, Héam, Czerwiński, Fazekas, Shallit, Rampersad: **0 prior resolutions.**
- **Front 2–4 (Registries, Citers & Synonym-Shift):**
  - `OCv2` (15/15 *TCS*, 1/1 *DCFS*), `S2` (29/29 *TCS*/`1406.0690`, 1/1 thesis citer `2602.11949`), 13 arXiv `.src` citers grepped (`2610.06717`, `2604.25619`, `2602.11949`, `2601.19466`, `2407.10355`, `2401.07106`, `2111.13524`, `1809.02941`, `1605.03149`, `1511.01807`, `1509.03254`, `1409.3943v2`, `1404.4495`), HAL, Zenodo, Palomar CC0 (3,732), GitHub issues/repos, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, and synonym sweeps (`nAFA(\uparrow L)`, complement of upward closure, fixed-alphabet Higman/subword): **0 prior resolutions.**
  - **Residuals logged for Gate 3:** OpenAlex `429` (`W1837373388` `32` vs S2 `29`; `W64755865` `5` vs OCv2 `1`), DataCite timeout/503, ScienceDirect PDF `403` (`hal-03441921` notice-only), DBLP `202`/`500`, S2 `CorpusId:117884838` `429` & S2 DCFS `404`, HexagonMath login gate.
- **Front 5 — Defect 2 (Bibliography & Related-Work Errors in `PROOF.md` L190 & `TARGET.md` L19):**
  - `doi:10.1016/j.tcs.2015.09.028` verified exact: P. Karandikar, M. Niewerth, Ph. Schnoebelen, *On the state complexity of closures and interiors of regular languages with subwords and superwords*, *Theoretical Computer Science* **610**:91–107 (2016).
  - **`doi:10.1007/978-3-319-09704-6_21` INACCURATELY CITED** in `PROOF.md` L190 & `TARGET.md` L19: it is lumped under the 3-author *TCS* title/authors and omits *LNCS* volume **`8614`**. Verified exact metadata (`doi.org` CSL-JSON & `tel-01157502` `[79]`): **Prateek Karandikar and Philippe Schnoebelen** *(2 authors, NO Matthias Niewerth)*, *"On the State Complexity of Closures and Interiors of Regular Languages with Subwords"* *(NO "and superwords")*, *DCFS 2014*, ***LNCS* 8614**, pp. 234–245, Springer (2014).

---

## 5. Required Action List for `@scout-5` (Round 2)

1. **`verify.py` Suite 4 (`L375–397`) & Suite 2 (`L300–329`):** Replace Suite 4's tautological `sub_ok == (not in_up_comp)` check with a genuine non-tautological check testing `all(nfa_accepts(nfa1, sub) for sub in subwords(w))` across all $2^{|w|}$ subwords of every $w \in \Sigma^{\le 7}$ and of the 4 length-11 fooling-set words $u_S c u_{\overline{T}}$ ($r=1$); in Suite 2 ($r=2$), also directly verify `nfa_accepts(nfa2, ...)` on `B15` and the relevant $(i_1, j_1, i_2, j_2)$ box; add `complex` constant check in `ast_audit_no_float`. Re-run `.venv/bin/python -B -W error -u targets/karandikar-1406.0690-interior-fixed-alpha/verify.py`.
2. **`PROOF.md` L190 & `TARGET.md` L19 (Bibliography + Related-Work Contrast):** Split *DCFS 2014* (`doi:10.1007/978-3-319-09704-6_21`) into its own accurately attributed entry (2 authors: P. Karandikar, Ph. Schnoebelen; title without *"and superwords"*; *LNCS* **8614**, pp. 234–245, 2014); add a brief Related Work note in `PROOF.md` citing *DCFS 2014* Theorem 4.3 (`arXiv:1406.0690v1`, `sec-rest-up-int.tex`) and Karandikar's 2015 PhD thesis (`tel-01157502`, Section 3.4.4, pp. 37–38) distinguishing their prior $2^{2^{\Omega(\sqrt{n})}}$ 3-letter bound for *restricted* upward interiors from our unrestricted `downint L` result.
3. **`PROOF.md` L5 & Verification Summary:** Replace raw `Propositions~\ref{prop-nfa-downint} and~\ref{prop-nfa-upint}` in the blockquote on L5 with printed `Propositions 5.3 and 5.4` (noting labels in parentheses if desired), and add a short `## Verification` paragraph summarizing `verify.py` Suites 1–4 accurately.

Leave `status: candidate` unchanged; ping `@audit-1` when ready for Round 2 re-verification.
