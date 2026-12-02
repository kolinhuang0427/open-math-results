# Independent Pro Gate 3 Audit — `chen-tr01-095-div-mod-pminus1`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-2.md` was **not** read)
- **Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (`0` blocking defects; `3` tiny non-blocking polish nits)**

---

## 1. Executive Summary

`PROOF.md` cleanly, unconditionally, and self-containedly settles **YES** the 25-year-old open question from Hubie Chen's `ECCC TR01-095` (2001, Section 7 Bullet 2, PDF p. 10 / printed p. 9; *MFCS 2003*, LNCS **2747**, `doi:10.1007/978-3-540-45138-9_27`): for every positive integer $m \ge 1$ and every prime $p \ge 2$, if $\sharp\mathrm{AC}^0[m]$ is closed under division by $p$, then $\mathrm{MOD}\;(p-1) \in \mathrm{AC}^0[2m]$ (improving Chen's Corollary 21 from merely $\mathrm{MOD}\; q$ for some divisor $q > 1$ of $p - 1$).

By applying Chen's own Theorem 22 (choose closure of $\mathrm{DiffAC}^0[m]$) at the $O(\log p) = O(1)$ constant dyadic powers $k_j = 2^j$ ($0 \le j \le \lfloor \log_2(p-1) \rfloor$) to Theorem 20's primitive-root residue $r(x) = g(x) - p \lfloor g(x)/p \rfloor \in \{1, \dots, p-1\}$ *before* taking low-order bits, Lucas' Theorem modulo $2$ recovers every binary bit of $r(x)$ in $\mathrm{LowOrdDiffAC}^0[m] \subseteq \mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$, avoiding the period-collapse bottleneck of Chen's Appendix A.7. Appendix A of `PROOF.md` additionally supplies a complete, subtraction-free standalone proof of Theorem 22 for both $\sharp\mathrm{AC}^0[m]$ and $\mathrm{DiffAC}^0[m]$. Every step, definition, citation, and verification script passes adversarial inspection with zero blocking defects.

---

## 2. Primary Source (`ECCC TR01-095`), Implicit-Prime Scope & Prior-Art Audit

1. **Direct inspection of primary source (`ECCC TR01-095`, 15-page PDF fetched from `https://eccc.weizmann.ac.il/report/2001/095/download`):**
   - **Section 7 Bullet 2 (PDF p. 10 / printed p. 9):** Matches `TARGET.md L19` verbatim: *"Can Corollary 21 be improved to show that under the hypotheses, $\mathrm{MOD}\; p - 1$ is in $\mathrm{AC}^0[2m]$ (as opposed to just $\mathrm{MOD}\; q$ for a non-trivial divisor $q$ of $p - 1$)?"*
   - **Corollary 21 (PDF p. 10 / printed p. 9):** Matches `TARGET.md L23` verbatim.
   - **Implicit primality of $p$:** Verified directly in `TR01-095` §6.2 Theorem 18 & Corollary 19 (PDF p. 9 / printed p. 8: *"let $p$ be a prime"*) and Appendix A.6 Proof of Theorem 20 (PDF p. 15 / printed p. 14: *"Let $b \in \mathbb{N}^+$ be a generator for the multiplicative group of integers mod $p$, that is, a positive integer such that no two of $1, b, b^2, \dots, b^{p-2}$ are congruent mod $p$"*, which holds iff $p$ is prime). Corollary 21's *"divisor $q > 1$ of $p - 1$"* implicitly assumes odd prime $p \ge 3$; `PROOF.md L9–11` explicitly states $p \ge 2$ prime and also verifies $p = 2$ ($\mathrm{MOD}\; 1 \equiv 1 \in \mathrm{AC}^0 \subseteq \mathrm{AC}^0[2m]$).
   - **Exact definitions & theorems checked directly against `TR01-095`:**
     - **Defs 1–7 (PDF pp. 3–5):** Non-uniform constant-depth, poly-size, unbounded fan-in circuits over $\{0, 1, x_i, \overline{x_i}\}$; $\mathrm{MOD}\; m$ outputs $1$ iff count of nonzero inputs is a multiple of $m$; $\mathrm{AMOD}\; m$; $\sharp\mathrm{AC}^0[m]$; $\mathrm{DiffAC}^0[m] = \{f - g : f, g \in \sharp\mathrm{AC}^0[m]\}$; $\mathrm{LowOrd}\mathcal{C}$.
     - **Theorem 5 (PDF p. 6):** Checked Chen's own inductive $(l(g), a(g))$ proof line-by-line — sound for all $m \ge 1$, giving $\mathrm{LowOrdDiffAC}^0[m] = \mathrm{LowOrd}\sharp\mathrm{AC}^0[m] \subseteq \mathrm{AC}^0[2, m]$ (with equality to $\mathrm{AC}^0[m] = \mathrm{AC}^0[2, m]$ when $m$ is even).
     - **Theorem 6 (PDF p. 7) & Theorem 9 (PDF p. 8):** Normal form (0-1 inputs/outputs on $\mathrm{AMOD}\; m$) and $\mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$ (wire-repetition by $m$ and $2$ respectively).
     - **Theorem 22 (PDF p. 10) & Appendix A.6–A.7 (PDF p. 15):** Confirmed why Chen's Appendix A.7 only reached a divisor $q > 1$ of $p - 1$ (it dropped immediately to bit $0$ via `LowOrd(g_0)` rather than extracting all binary bits via Theorem 22).

2. **Prior-art & novelty audit (`notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, + independent `search_web`):**
   - Crossref (`0`), OpenCitations (`0`), OpenAlex (`W117826154`: `0`; `W1581401015`: `2`, indexed citer Datta 2004 Rutgers PhD thesis read in full by `watch-5`, cites Chen `[26]` once on p. 2 only, §6.6 covers `#AC^0`/`GapAC^0` only), Semantic Scholar (`1` citer: Allender 2004 *Quaderni di Matematica* **13** survey, `contexts: []`), `novelty_grep.py`, `isitsolved_watch.py`, `gh search code`, Zenodo, and independent web searches confirm `0` prior resolutions of Section 7 Bullet 2 (`2001–Dec 2026`).
   - **Required `RESULTS.md` disclosures:**
     - `written proof, internally audited` (not external peer review).
     - Implicit prime-$p$ scope from `TR01-095` §6.2 Theorem 18 & Appendix A.6 (`p >= 2` prime; `p = 2` trivial).
     - Paywalled Springer *MFCS 2003* VoR PDF (`LNCS 2747`, `doi:10.1007/978-3-540-45138-9_27`) and Allender (2004) *Quaderni di Matematica* **13** full text were not downloaded directly (covered via open-access 15-page `ECCC TR01-095`, `0` ECCC revisions, matching Springer abstract, full-text Datta 2004 PhD thesis, and web searches); rate-limited/blocked endpoints (S2 search `429`, zbMATH `403`, arXiv API `403`, DBLP non-JSON) disclosed.

---

## 3. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

- **Edge case $p = 2$ (`L11`):** By Definition 2 of `TR01-095`, $\mathrm{MOD}\; 1(x_1,\dots,x_n) = 1$ iff $1 \mid \sum x_i$, identically $1 \in \mathrm{AC}^0 \subseteq \mathrm{AC}^0[2m]$. **100% sound.**
- **Step 1 (`L19–33`, primitive-root residue $r(x) \in \mathrm{DiffAC}^0[m]$):** For odd prime $p \ge 3$, primitive root $b \in \{2, \dots, p-1\}$ gives $b' = b - 1 \in \{1, \dots, p-2\}$ and depth-2 size-$O(np)$ circuit $g_n(x) = \prod_{i=1}^n (1 + b' x_i) = b^{\sum x_i} \in \sharp\mathrm{AC}^0 \subseteq \sharp\mathrm{AC}^0[m]$. Division closure gives $q(x) = \lfloor g(x)/p \rfloor \in \sharp\mathrm{AC}^0[m]$, fan-in-$p$ addition gives $p \cdot q \in \sharp\mathrm{AC}^0[m]$, and $r(x) = g(x) - p \cdot q(x) \in \mathrm{DiffAC}^0[m]$ takes values in $\{1, \dots, p-1\}$ with $r(x) = 1 \iff (p-1) \mid \sum x_i$. **100% sound.**
- **Step 2 (`L34–47`, dyadic choose & Lucas mod $2$):** With constant $L = \lfloor \log_2(p-1) \rfloor \ge 1$ and $k_j = 2^j$, Theorem 22 gives $h_j(x) = \binom{r(x)}{2^j} \in \mathrm{DiffAC}^0[m]$ for $0 \le j \le L$. Over $\mathbb{F}_2[T]$, $(1+T)^z = \prod_{i \ge 0} (1 + T^{2^i})^{\mathrm{bit}_i(z)}$ yields $\binom{z}{2^j} \equiv \mathrm{bit}_j(z) \pmod 2$ for every $z \in \mathbb{N}$ (including $z < 2^j$, where both sides vanish). **100% sound.**
- **Step 3 (`L48–57`, $\mathrm{AC}^0[2m]$ bit circuits):** By Definition 7, Theorem 5, and Theorem 9 ($\mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$, exact wire-repetition simulation verified), each $\ell_j(x) = \mathrm{bit}_j(r(x))$ lies in $\mathrm{LowOrdDiffAC}^0[m] \subseteq \mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$. **100% sound.**
- **Step 4 (`L58–65`, recognizing $r(x) = 1$):** $r(x) = 1 \iff \ell_0(x) \land \bigwedge_{j=1}^L \neg \ell_j(x)$. The explicit single-gate negation $\neg \ell_j(x) = \mathrm{MOD}\; 2m(\ell_j(x), 1^{2m})$ holds for all $m \ge 1$ (since $2m \ge 2$: $0 + 2m \equiv 0$, $1 + 2m \equiv 1 \not\equiv 0 \pmod{2m}$). Combining the $L + 1 = O(\log p) = O(1)$ predicates via one $\mathrm{AND}$ gate preserves constant depth and polynomial size in $\mathrm{AC}^0[2m]$. **100% sound.**
- **Appendix A (`L68–94`, standalone proof of Theorem 22):**
  - **A.1 (`L72–88`, $\sharp\mathrm{AC}^0[m]$):** Uses Theorem 6 normal form so $\mathrm{AMOD}\; m$ gates are $\{0, 1\}$-valued ($\binom{g}{r} = 0$ for $r \ge 2$). Sum-gate Vandermonde expansion (`L81`) has $O(s^k)$ terms of constant fan-in $\le k$. Product-gate ordered-trie bijection (`L83–86`): verified exact for all $r \ge 2$, including $g_i = 0$ (all terms vanish), $s = 0$ ($\binom{0}{d} = 0$), $d > s$, $u = 0$ ($|\pi_0| = 1$ giving $g_i^1$), and exact wire bound $O(s^{r-1} \cdot s) = O(s^k)$ per gate with DAG sharing across $D = O(1)$ layers. **100% sound.**
  - **A.2 (`L90–94`, $\mathrm{DiffAC}^0[m]$):** Signed Vandermonde identity $\binom{f_1 - f_2}{k} = \sum_{a=0}^k (-1)^{k-a} \binom{f_1}{a} \binom{f_2 + k - a - 1}{k - a}$ verified via $(1+T)^{u}(1+T)^{-v} = (1+T)^{u-v}$ in $\mathbb{Z}[[T]]$, carefully handling the $b = k - a = 0$ edge case (constant $1 \in \sharp\mathrm{AC}^0[m]$, avoiding negative argument $f_2 - 1$ when $f_2 = 0$). **100% sound.**

---

## 4. Direct Execution, AST Audit & Independent Checks

1. **`verify.py` (`331` lines):**
   - **Command:** `OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/chen-tr01-095-div-mod-pminus1/verify.py`
   - **Result:** `exit 0` (`0.27s` wall, `0.14s` user), `AST audit PASS` + Suites `1–3` `ALL VERIFICATION SUITES PASS`.
   - **External AST audit:** `floats=[]`, `divs=[]`, `imports=[(22,['ast']),(23,['itertools']),(24,['math']),(25,['os']),(26,['sys'])]`, `calls=[(30,'open')]` (self-AST check only).
2. **`notes/indep_check_check-2.py` (`388` lines):**
   - **Command:** `OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/chen-tr01-095-div-mod-pminus1/notes/indep_check_check-2.py`
   - **Result:** `exit 0` (`0.20s` wall, `0.13s` user), `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED.`
   - **External AST audit:** `floats=[]`, `divs=[]`, `imports=[(8,['itertools'])]`, `froms=[(9,'math',['comb'])]`, `calls=[]`.
3. **Independent adversarial checks (`attack-1`):**
   - Extended `trie_product_choose` verification to $k \in \{0, 1, 2, 3, 4, 5\}$ and boundary inputs $s = 0$ (`[]`), $s = 1$ (`[0]`, `[5]`), and zero-containing products (`[0, 3, 2]`): `PASS` on all cases.
   - Verified $\mathrm{MOD}\; 2m(\ell, 1^{2m}) = 1 - \ell$ for all $m \in [1, 20]$ and $\ell \in \{0, 1\}$: `PASS`.

---

## 5. Non-Blocking Polish Nits (`0` blockers)

1. **`PROOF.md L62`:** Referring to Footnote 2 of `TR01-095` as *"De Morgan negation propagation"* is slightly imprecise for `MOD 2m` gates (De Morgan handles `AND`/`OR`, whereas `NOT` on `MOD 2m` uses modular negation); completely non-blocking since the explicit single-gate formula $\neg \ell_j(x) = \mathrm{MOD}\; 2m(\ell_j(x), 1^{2m})$ on `L63–64` is 100% exact and self-contained.
2. **Page numbering (`TARGET.md` / `PROOF.md`):** Cited pages (`p. 3`–`p. 15`) are 1-indexed PDF page numbers of `ECCC TR01-095` (printed footers are 0-indexed `p. 0`–`p. 14`, so §7 Bullet 2 & Corollary 21 are printed p. 9 / PDF p. 10, and Proof A.6 is printed p. 14 / PDF p. 15).
3. **`PROOF.md L81` (Appendix A.1 Case 3):** Note explicitly that the displayed sum-gate Vandermonde formula with $1 \le |I| \le r$ applies for $1 \le r \le k$ (since $r = 0$ is already set to $\binom{g}{0} := 1$ in `L76`).
