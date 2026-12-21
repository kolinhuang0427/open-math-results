# Adversarial Audit — `goller-0912.4117-ocp-ef-data-pnp`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/goller-0912.4117-ocp-ef-data-pnp/notes/` strictly unread)
- **Date:** `2026-12-21T17:08:30Z`
- **Round:** 2
- **Verdict:** **PASS** (Round 2 — all 3 Round 1 citation/precision defects fixed and re-verified)
- **Gate 3 Handoff:** `@watch-4` (strictly independent of author `@attack-2`, Step-0 `@watch-1`/`goller-lit`, Gate 1 `@check-1`, Gate 2 `@watch-3`, and `@audit-2`)

---

## Round 2 Fix Verification (`2026-12-21T17:08:30Z`)

All three Round 1 blocking citation/precision defects were fixed cleanly by `@attack-2` and verified directly:
1. **Section number fixed (`PROOF.md` L4 & `verify.py` L6):** Updated `Section 7` → **`Section 8`** (`goeller.tex` L1051–1081 / *STACS 2010* LIPIcs Vol. 5, p. 415).
2. **Unverified theorem numbers dropped (`PROOF.md` L49):** Replaced unverified `[Kre88, Theorem 3.1]` and `[Wag87, Theorem 6.1]` with `[Kre88]` and `[Wag87]` (matching `goeller.tex` L1072's `\cite{Wag87}`).
3. **Bit-operation complexity tightened (`PROOF.md` L102):** Updated to $O(p_R^{3/2})$ arithmetic / $O(p_R^{3/2} \log^2 p_R) = O(k^3 \log^{7/2} k)$ bit operations for trial division, $O(k^3 \log^2 k)$ bit operations for computing all $P_t, A_t^{(0)}, A_t$, and **$O(k^4 \log^2 k)$ bit operations** across all $O(k^2)$ pairs $(t, p)$ for direct evaluation of $c_{t, p}$.
4. **Re-ran `verify.py` after R2 edit:** `.venv/bin/python -B -W error -u targets/goller-0912.4117-ocp-ef-data-pnp/verify.py` exited `0`, `ALL 7 SUITES PASS`, `AST_BAD: []`.

---

## 1. Primary Source, Verbatim Statement & `CHARTER.md` L15 Check

- **`tools/.arxiv_cache/abs/0912.4117.html` & `0909.1102.html`:** Verified exact submission histories (`0912.4117`: `[v1] Mon, 21 Dec 2009`, `[v2] Wed, 3 Feb 2010`, `jref: STACS 2010`; `0909.1102`: `[v1] Sun, 6 Sep 2009`).
- **`tools/.arxiv_cache/eprint/0912.4117.src` (`goeller.tex`):** Verified Table L228–229, OCP/OCN & $\mathsf{EF}$ definitions L274–362, polynomial-time reductions L799, and verbatim open question L1051–1081 (**Section 8**).
- **`tools/.arxiv_cache/eprint/0909.1102/einzaehler.tex`:** Verified L2040–2145 (Theorem `T EF` and the $\mathsf{AC}^0$ CRT-to-binary barrier remark).
- **`GoMaTo09` (`10.1109/LICS.2009.37`, `/tmp/GoMaTo09_LICS09.pdf`, all 10 pp. inspected via PDFKit):** Verified `§II` (pp. 2–3), `Lemma 1`–`Lemma 2` & `Proposition 3` (pp. 4–5), `§V` & `Theorem 10` / `Corollary 11` (pp. 6–8), `§VI` p. 8 (fixed-$\mathsf{EF}$ $\mathsf{P}^{\mathsf{NP}[\log]}$-hardness & fixed-depth MMA remark), and `§VIII` p. 10 (open complexity gap).
- **Direct DOI metadata check (all 6 DOIs in `PROOF.md` §8):** Verified exact titles, venues, volumes, issues, pages, and years via `doi.org` CSL-JSON & CrossRef (`GoLo10`, `GL13`, `GoMaTo09`, `Kre88`, `RS62`, `Wag87`).
- **`CHARTER.md` L15 compliance:** **PASS.** Resolves the exact open question in full (data complexity of $\mathsf{EF}$ over OCPs — and already OCNs, with a single fixed $\exists\mathsf{X}$-free pure-$\mathsf{EF}$ formula $\varphi_0$, $|\varphi_0| = 59$, depth $5$, $10$ props — is $\mathsf{P}^{\mathsf{NP}}$-complete), plus Corollary 1 (`GoMaTo09` action-labeled model) and Corollary 2 (constant min/max-depth MMA dag-formulas).

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

- **Fact 1 (`OddLexMaxSAT -> OddLexMax3SAT`):** Checked Tseitin gate encodings (`not`, `and`, `or`), single-variable / unused-variable cases, root unit clause, and least-significant copy-bit $z$. Exact bijection on satisfying assignments preserving strict lexicographic order and parity of $x_r^*$.
- **Lemma 1 (Disjoint-Block CRT Order-Embedding):**
  - Verified $P_t > 2^{k+2}$, $P_t / 2^{t+1} - 2 < A_t < P_t / 2^{t+1}$, $A_t \ge 1$, $q_t \nmid A_t$, and $c_{t, q_t} \in \{1, \dots, q_t - 1\}$ for all $k \ge 1$ and $t \in [k]$.
  - Verified edge case where an auxiliary prime $p \in B_t \setminus \{q_t\}$ satisfies $c_{t, p} = 0$ (first occurring at $k = 14, t = 6, q_6 = 17, p = 109$): Lemma 1(4) remains **100% sound**, because $c_{t, q_t} \ne 0$ uniquely recovers $x_t$ from (R1) and (R2) locks $(n \bmod q_t, n \bmod p) \in \{(0, 0), (c_{t, q_t}, 0)\}$, forcing $n \equiv 0 = x_t c_{t, p} \pmod p$ in both cases.
  - Verified strict lex order-isomorphism $n(x) - n(y) > P(2^{-(k+1)} - 2/P_s) > 0$ (including $s = k$), local-CRT uniqueness on $[0, P-1]$, $|\mathcal{B}| \le (k+1)^2$, Rosser–Schoenfeld [RS62, Theorem 3, Corollary] $p_r < r(\ln r + \ln \ln r)$ for $r \ge 6$, and the R2-corrected polynomial bit-operation bounds.
- **Section 4 & Lemmas 2–4 ($\mathcal{O}(\Phi)$ and $\varphi_0$):**
  - Verified strict OCN property ($\delta_0 \subseteq \delta_{>0}$, weights $\in \{0, 1\}$ in $\delta_0$ and $\{-1, 0, 1\}$ in $\delta_{>0}$), $|\varphi_0| = 59$, $\exists\mathsf{F}$-depth $= 5$, zero $\exists\mathsf{X}$, and exact size bound $|\mathcal{O}(\Phi)| = O(k^5 \log^2 k + m k^3 \log^3 k)$.
  - Verified Lemma 2 (decrement cycles + $n = 0$ & $n' = 0$ edge cases), Lemma 3 (strict reachability isolation between $\mathsf{Val}^{(1)}$ and $\mathsf{Val}^{(2)}$ via disjoint proposition indices `1`/`2`; upper-bound gadget rejecting all $n > P$ via $(z^{(i)}, P)$ while (R0) rejects $n = 0$ and $n = P$), and Lemma 4 (strict increment $v^{(1)} \xrightarrow{+1} q_{\mathrm{inc}}$ enforcing $n' \ge n + 1$, UNSAT empty $W(\Phi)$, unique maximum $n^* = n(x^*)$, and LSB extraction modulo $q_k$).
  - Verified action-labeled translation (Theorem 1 upper bound & Corollary 1), Corollary 2 (checked directly against `GoMaTo09` §V–§VI p. 8), and both depth-4 $\exists\mathsf{X}$ remarks in §6.2 (L237).

---

## 3. Verification Script & Independent Clean-Room Checks

- **`verify.py` R2 execution:** `.venv/bin/python -B -W error -u targets/goller-0912.4117-ocp-ef-data-pnp/verify.py` exited `0` (`ALL 7 SUITES PASS`; `AST_BAD: []` — zero floats, zero `/`, `//`, `**`).
- **Independent clean-room model checker (written from scratch):**
  - Verified all $16/16$ Boolean functions for $k = 2$ on $[0, 2P + 5]$ ($P = 2310$) across **three** variants: (i) main pure-$\mathsf{EF}$ $\varphi_0$, (ii) §6.2 L237 Option A ($\exists\mathsf{X}\,\mathtt{pos}$ on cycles + $\exists\mathsf{X}\exists\mathsf{X}\,\mathtt{pos}$ at $z^{(i)}$), and (iii) §6.2 L237 Option B ($z^{(i)} \xrightarrow{-1} q_{\mathrm{pos}}$ + $\exists\mathsf{X}\,\mathtt{pos}$ everywhere) — **all 48/48 runs `PASS`!**

---

## 4. Blind 5-Front Literature & Prior-Art Check & Gate 3 Residuals

- Conducted via Flash helper `goller-audit-lit` (`model: "gemini-flash-next"`, killed after integration) with direct primary-PDF verification by `@audit-2`:
  - **Novelty verdict: CLEAR (zero prior resolutions 2009–2026).**
  - Directly verified OA PDFs: **Anthony Widjaja To (2010) Edinburgh PhD thesis** (`/tmp/to2010.txt`, Ch. 8 `Prop. 8.6.4` & Ch. 9 `Table 9.1` p. 202 confirm fixed-`EF` data complexity remains *"in $\mathsf{P}^{\mathsf{NP}}$ & $\mathsf{P}^{\mathsf{NP}[\log]}$-hard"* — closing the To 2010 thesis residual!), **Christoph Haase (2012) Oxford DPhil thesis** (`10.5287/ora-gpjjqxr6j`), `GoLo10` LIPIcs PDF, `GoMaTo09` LICS PDF, `Vester 2014` (`1409.5681v1`), `GH21` (`2011.07091`), `FLP26` (`icdt.2026.13`), `DWF24` (`s10270-024-01159-z`), `Almagor–Assa–Boker 2023` (`2308.03308v3`), `Invariants 2024` (`2408.11908v1`), and Lin's publication list through 2026.
  - Mandatory `DataCite` + `Zenodo` (explicit `AND`/quoted) + `GitHub` + `novelty_grep.py` + `isitsolved_watch.py` + `OCv2` (all 28 citers across `GL13`/`GoLo10`/`GoMaTo09` resolved) + arXiv/web synonym sweeps (`Min-Max Arithmetic`, `1-VASS`, fixed-`EF`): `0` resolutions.
- **Disclosed Gate 3 residuals for `@watch-4`:**
  1. `GL13` (*SIAM J. Comput.* **42**(3):884–923, 2013, `10.1137/120876435`) has no OA manuscript (closed in OpenAlex; checked via 2014–2024 citers).
  2. `Vester 2015` (ATVA, DTU 403), `Li et al. 2020`, `Feng et al. 2020`, `GHOW 2012` full PDFs paywalled (metadata/abstracts checked).
  3. `OA filter=cites:` (`W2078894460[20]`, `W2962794883[16]`, `W2148775051[43]`) and `S2` returned HTTP `429` during this sweep (`DBLP` errored; note `To 2010` PhD thesis residual is now **closed**).
