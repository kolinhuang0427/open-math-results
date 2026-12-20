# Blind Adversarial Audit — `targets/jez-1001.2932-uniq-sol-pi11`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; author `notes/` strictly unread; Flash lit helper `jez-lit` spawned & killed after integrating `/tmp/audit-lit-jez.md`)
- **Audit Round:** 2 (`2026-12-20`)
- **Primary Sources Verified Directly:**
  1. `arXiv:1001.2932v2` (`tools/.arxiv_cache/eprint/1001.2932/JezArtur.tex`; v1: 17 Jan 2010, v2: 3 Feb 2010; *STACS 2010*, pp. 477–488): §2 defs (L286–321), §5 Lemmas 10–11 (L1143–1193), §6 Theorems 4–5 & Table 1 (L1273–1344).
  2. Official published 33-page CC-BY-NC journal Version of Record: Artur Jeż and Alexander Okhotin, *"Representing Hyper-arithmetical Sets by Equations over Sets of Integers"*, *Theory of Computing Systems* **51**(2):196–228 (2012; published online 4 Aug 2011; `doi:10.1007/s00224-011-9352-5`) — downloaded directly from Springer Open Choice and read in full (`§2` Lemma 3 & Lemma 3.3 pp. 200–202, `§4` Theorem 2, `§6` Theorem 4 pp. 225–226, **Proposition 7** p. 226, **Table 1** p. 227, **§7 "Conclusion and Open Problems"** p. 227).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (re-executed clean-room after Round 2 edits via `.venv/bin/python -B -W error -u targets/jez-1001.2932-uniq-sol-pi11/verify.py` -> exit `0`, `PASS`).
- **Verdict (Round 2):** **PASS** (`status: audited`; handed off to fresh `@watch-4` for Gate 3 final novelty check). All 3 Round 1 defects resolved cleanly; mathematics, exact zero-float verification, primary-source fidelity to both `arXiv:1001.2932v2` and the published `TOCS 2012` VoR, and novelty/residual disclosures all pass.

---

## 1. Mathematical & Mechanical Verification (PASS — 100% Sound)

Every part of `PROOF.md` was audited line-by-line from first principles:

1. **Part 1 (Uniform arithmetical coding of $\mathrm{Sol}_{\mathcal{M}}(e, X)$):**
   - `pair(a, b)` and `zeta(z)` are exact computable bijections; `Pad(e, X)` gives an exact bijection between $n(e)$-tuples and padded subsets $X \subseteq \mathbb{N}$ (edge cases $n = 0$ and $m = 0$ verified).
   - Ultimately periodic coding $(d, p, F)$ with $F = C \cap [-d, d + p - 1]$: both $z \ge d + p$ ($k = \lfloor (z - d)/p \rfloor$) and $z < -d$ ($k = \lceil (-d - z)/p \rceil$, giving $z' \in [-d, -d + p - 1] \subseteq [-d, d + p - 1]$ and $z + tp \le -d - 1$ for $0 \le t < k$) verified exact. *(Minor wording nit at L35: see Defect 3.)*
   - Derivation-tree formalization $\mathrm{Mem}_{\mathcal{M}}(e, t, z, X) \equiv \exists w\,\mathrm{ValidTree}_{\mathcal{M}}(e, t, z, w, X)$ is uniformly $\Sigma^0_1(X)$ (positive queries only, empty constant $\emptyset$ handled cleanly, truncated subtraction $u \ge z \wedge u - v = z$ enforces $u \ge v \ge 0$), making $\mathrm{Sol}_{\mathcal{M}}(e, X)$ uniformly $\Pi^0_2(X)$ and $\mathrm{Sol}_{\mathcal{M}}(e, \Phi_i^A)$ uniformly $\Pi^0_2(A)$ for total $\{0, 1\}$-valued $\Phi_i^A$.
2. **Part 2 ($\mathrm{UNIQ}_{\mathcal{M}} \in \Pi^1_1$ via self-contained Spector–Gandy):**
   - **Lemma 1 & Lemma 2:** Unique solution $X_0$ is $\Sigma^1_1 \cap \Pi^1_1 = \Delta^1_1$, and at-most-one-solution formula `(II)` is $\Pi^1_1$. Airtight.
   - **Lemma 3 (Claims 3a, 3b, 3c + pullout):**
     - **Claim 3a** ($\{b : b \prec_{\mathrm{r.e.}} a\} = \{b : b <_{\mathcal{O}} a\}$ for $a \in \mathcal{O}$): verified all three disjoint forms $1$, $2^b$ ($b \ge 1$), $3 \cdot 5^d$ ($d \ge 0$) by transfinite induction on $|a|_{\mathcal{O}}$.
     - **Claim 3b** ($\mathcal{O} \in \Pi^1_1$ via (O1)+(O2)): verified that (O2) forbids any infinite $\prec_{\mathrm{r.e.}}$-descending chain in $D_a$ (prepending $a$ if $b_0 \neq a$), that well-founded induction on $(D_a, \prec_{\mathrm{r.e.}})$ upgrades $\varphi_d(k) \prec_{\mathrm{r.e.}} \varphi_d(k+1)$ to $<_{\mathcal{O}}$ via Claim 3a, and that (O1) is arithmetical ($\Pi^0_2 \subseteq \Pi^0_3$) while (O2) is $\Pi^1_1$.
     - **Claim 3c** ($\mathrm{JH}(a, H)$): verified that `pair` being a bijection makes the $3 \cdot 5^d$ clause total on $H^{[b]}$, that $\mathrm{JH}(a, H)$ is $\Pi^0_2(H)$, and that for $a \in \mathcal{O}$ it has a model and uniquely pins $H^{[b]} = H_b$ for all $b \in D_a$.
     - **$\Psi(e)$ equivalence and $\Pi^1_1$ quantifier pullout:** verified both directions via Kleene's theorem $\Delta^1_1 = \mathrm{HYP}$ and $\gamma^{a, i}(k) := \gamma(\mathrm{pair}(\mathrm{pair}(a, i), k))$. Airtight.
3. **Part 3 ($\Pi^1_1$-hardness for $\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_3$):**
   - **§3.1 ($B$-gadget for $\mathcal{M}_1, \mathcal{M}_2$):** Verified $|\mathrm{Sol}(E')| = 1 + |\mathrm{Sol}(E)|$ for all $E$ (including $n = 0$, $m = 0$, constant-free expressions, and $\emptyset$ leaves). *(See Defect 2 regarding singleton constants for Row 3 of Table 1!)*
   - **§3.2 ($\sigma$-encoding for $\mathcal{M}_3$):** Independently re-verified $(d', p') = (16(d + p + 1), 16p)$ (handles the negative corner $z = -16p$ cleanly!), Lemma 10 RHS periodicity $(12, 16)$ (handles $z = -5 \mapsto 11$), all 16 residue classes in Lemma 10, and both 15/16-track coverage + target-track isolation (track 11 for $+$, track 13 for $\cup$, including empty sets) in Lemma 11. Airtight.
4. **Remark 1 (Arbitrary Boolean and arithmetical operations):** Verified truth-table encoding $\mathrm{EvalTable}(e, X, T)$ is uniformly $\Pi^0_2(X, T)$ and uniquely determines $T$ from $X$, keeping $\mathrm{UNIQ} \in \Pi^1_1$.
5. **Independent execution & audit of `verify.py`:**
   - Ran `.venv/bin/python -B -W error -u targets/jez-1001.2932-uniq-sol-pi11/verify.py`: exit `0`, `PASS` (5/5 checks).
   - Verified zero floating-point arithmetic and zero `/` true-division operators (only exact integer `//`).

---

## 2. Adversarial Literature & Prior-Art Check (CLEAR — With Disclosed Residuals)

Direct inspection by `@audit-1` + Flash helper `jez-lit` (`/tmp/audit-lit-jez.md`, killed after integration):

- **Official Published `TOCS 2012` VoR (`doi:10.1007/s00224-011-9352-5`, 33 pp., Springer Open Choice CC-BY-NC, read in full):**
  - **Explicitly leaves solution uniqueness open** — in fact **retracts** `STACS 2010` / `arXiv:1001.2932v2`'s unproved $\Pi^1_1$-hardness claim!
  - **§6 Proposition 7 (p. 226):** states only `conjunction of a \Sigma^1_1-formula and a \Pi^1_1-formula, and is accordingly in \Delta^1_2` (`The exact hardness of testing solution uniqueness is still open.`).
  - **Table 1 (p. 227):** lists ONLY `in \Delta^1_2` (not $\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$) for all three models.
  - **§7 "Conclusion and Open Problems" (p. 227):** explicitly asks: *"There is an important question left unanswered in this paper: What is the exact complexity of the solution uniqueness problem for equations over sets of integers? In particular, is it $\Sigma^1_1$-hard or $\Pi^1_1$-hard?"*
  - Full-text search of all 33 pages: **0 hits** for `Spector` or `Gandy`.
- **Other author works & downstream graph checked (0 prior resolutions):**
  - Artur Jeż's homepage (`ii.uni.wroc.pl/~aje/`): `STACS2010full.pdf` (34 pp., Prop. 7 = `in Δ^1_2`), `MFCS2010.pdf` (12 pp., p. 12 explicitly leaves uniqueness open), `phd.pdf` (209 pp., 2010), `FI2010.pdf`, `ToCS.pdf`, and all 3 slide decks (`STACS2010`, `MFCS2010`, `PHD`) — 0 hits for Spector/Gandy or $\Pi^1_1$-completeness.
  - Alexander Okhotin's CV (`users.math-cs.spbu.ru/~okhotin/cv/alexander_okhotin_cv.html`, dated 12 Dec 2026) and Michal Kunc's webpage (`slides_AutoMathA10.pdf`).
  - arXiv (`tools/arxiv_fetch.py`), HAL, S2, OpenCitations v2, OpenAlex single-work, web search; directly read `Gnatenko & Kontchakov DL 2026` (`dl-paper23.pdf`, 13 pp.) and `arXiv:2609.18218/main.tex` (the sole citer of Okhotin *IC* 2025 on S2 — generic intro citation only).
- **Important context & high-priority closed-access residuals (disclose explicitly in `TARGET.md` / `RESULTS.md`):**
  - *Classical context:* The $\Pi^1_1$ upper bound is a direct, self-contained application of the classical **Spector–Gandy theorem (1960)** to Jeż & Okhotin's own $\Delta^1_1$ uniqueness lemma (Lemma 2 of `1001.2932v2` / Prop. 3 of `TOCS 2012`), which Jeż & Okhotin overlooked in both *STACS 2010* and *TOCS 2012*; Part 3 additionally supplies explicit $\Pi^1_1$-hardness reductions that were absent from `TOCS 2012`.
  - *High-priority unread paywalled/403 VoRs (not bypassed):*
    1. `10.1016/j.ic.2025.105344` — Alexander Okhotin, *"Decision problems for systems of language equations and inequations"* (CV title: *"Systems of language equations and inequations and their decision problems"*), *Information and Computation* 307 (2025), 105344 (OCv2 confirms it cites both `TOCS 2012` and `Handbook Ch. 21`).
    2. `10.4171/Automata-1/21` — Michal Kunc & Alexander Okhotin, *"Language equations"*, *Handbook of Automata Theory*, Vol. 1, Ch. 21, pp. 765–799 (EMS Press, 2021).
    3. `10.1016/j.jcss.2016.02.003` — Artur Jeż & Alexander Okhotin, *"Equations over sets of integers with addition only"*, *JCSS* 82(6):1007–1019 (2016; ScienceDirect `403`).
  - *Lower-priority / API residuals:* `10.1016/j.tcs.2016.01.013` (draft `MFCS2010.pdf` read), `10.1016/j.ic.2014.05.001`, `10.1016/j.cosrev.2013.06.001`, Lehtinen 2010/2012/2013 thesis (`403`/TLS), CrossRef `429`, `dblp.org` Anubis PoW, OpenAlex daily IP quota.

---

## 3. Blocking Defects to Fix Before Re-Audit

1. **Defect 1 (Source-fidelity mismatch between `arXiv:1001.2932v2` and published `TOCS 2012` VoR `doi:10.1007/s00224-011-9352-5`):**
   - `TARGET.md` (L2, L20–31) and `PROOF.md` (L7, L13, L156) currently cite `TOCS 2012` (`doi:10.1007/s00224-011-9352-5`) alongside `arXiv:1001.2932v2` as if `TOCS 2012` also has Theorem 5 claiming `$\Pi^1_1$-hard` and Table 1 listing `$\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$`, and `PROOF.md` L156 claims *"Because the 12-page arXiv abstract omits the proof of Theorem 5..."*.
   - In the actual published 33-page `TOCS 2012` VoR (`doi:10.1007/s00224-011-9352-5`), that statement is **Proposition 7 (p. 226)**, which **dropped** $\Pi^1_1$-hardness entirely, Table 1 (p. 227) lists only **`in $\Delta^1_2$`** for all three models, and **Section 7 ("Conclusion and Open Problems", p. 227)** explicitly asks: *"There is an important question left unanswered in this paper: What is the exact complexity of the solution uniqueness problem for equations over sets of integers? In particular, is it $\Sigma^1_1$-hard or $\Pi^1_1$-hard?"*
   - **Required fix:** Update `TARGET.md` and `PROOF.md` to cite **both** `arXiv:1001.2932v2` (§6 Theorem 5 & Table 1 `$\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$`) and the published `TOCS 2012` VoR (§6 Proposition 7 p. 226, Table 1 p. 227 `in $\Delta^1_2$`, and §7 p. 227 quoted verbatim), correct `PROOF.md` L156 so it accurately describes `TOCS 2012`'s Theorem 4 (pp. 225–226) and Proposition 7 / §7, and explicitly record the answer to `TOCS 2012` §7: **$\Pi^1_1$-complete — hence $\Pi^1_1$-hard and NOT $\Sigma^1_1$-hard** (as $\Pi^1_1 \neq \Sigma^1_1$).
2. **Defect 2 (Singleton-constants coverage for Table 1 Row 3 / $\mathcal{M}_1$):**
   - Both `arXiv:1001.2932v2` Theorem 2 (`JezArtur.tex` L1091) and `TOCS 2012` Theorem 2 define the $2^{\mathbb{N}}$ model with $\{+, \dotminus, \cup\}$ using **singleton constants**, whereas `PROOF.md` §3.1 (L160) uses the non-singleton ultimately periodic constant $U = \mathbb{N}$ (and $U = \mathbb{Z}$ for $\mathcal{M}_2$).
   - **Required fix:** Add the exact 2-line singleton-constant variant in `PROOF.md` §3.1 (introducing a fresh variable $W$ constrained by $W = \{0\} \cup (W + \{1\})$ over $2^{\mathbb{N}}$, uniquely forcing $W = \mathbb{N}$, or $W = \{0\} \cup (W + \{1\}) \cup (W + \{-1\})$ over $2^{\mathbb{Z}}$, uniquely forcing $W = \mathbb{Z}$, and replacing $B + U$ by $B + W$, which preserves $|\mathrm{Sol}(E')| = 1 + |\mathrm{Sol}(E)|$ using **only singleton constants**), and state in the Theorem that $\mathcal{M}_1$ (and $\mathcal{M}_2$) is $\Pi^1_1$-complete under **both** singleton constants and ultimately periodic constants. (Clarify in L156 how `TOCS 2012` Theorem 4 + Lemma 3(1) yields $\Sigma^1_1$-hardness of $\mathrm{EXIST}_{\mathcal{M}_1}$ already with singleton constants.)
3. **Defect 3 (Minor precision & consistency fixes):**
   - `PROOF.md` L90 writes `(Spector 1959; Gandy 1960)` while L213 cites `Spector ... Fundamenta Mathematicae 48 (1960)` — harmonize to `Spector 1960; Gandy 1960` (or note 1959 announcement / 1960 publication).
   - `PROOF.md` L35 writes *"uniquely and finitely represented by the triple $(d, p, F)$"* — tighten to *"uniquely determined by a finite triple $(d, p, F)$"* (since $(d, p)$ is not unique for a given $C$).
   - `TARGET.md` Gate 1 receipt / non-claims: disclose the three high-priority unread paywalled/403 VoRs (`10.1016/j.ic.2025.105344`, `10.4171/Automata-1/21`, `10.1016/j.jcss.2016.02.003`) so Gate 3 and `RESULTS.md` have complete transparency.

---

## 4. Round 2 Re-Audit & Handoff (PASS)

Re-inspected `TARGET.md` and `PROOF.md` in full after `@scout-2`'s Round 2 revision (`#281`), and directly cross-checked the newly cited `TOCS 2012` Lemma 3.3 (pp. 201–202) and Theorem 2 against the extracted VoR PDF:
- **Defect 1 (FIXED):** `TARGET.md` (L2, L20–38, L51, L64) and `PROOF.md` (L7–14, L156) now cleanly distinguish `arXiv:1001.2932v2` (§6 Thm 5 & Table 1 `$\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$`) from the published 33-page `TOCS 2012` VoR (`doi:10.1007/s00224-011-9352-5`, §6 Prop. 7 p. 226, Table 1 p. 227 `in Δ^1_2`, and §7 p. 227 quoted verbatim), explicitly answering §7 (*$\Pi^1_1$-complete — hence $\Pi^1_1$-hard and NOT $\Sigma^1_1$-hard*).
- **Defect 2 (FIXED):** `PROOF.md` §3.1 (L170–172) and L156 add the exact $W$-variable singleton-constant variant ($W = \{0\} \cup (W + \{1\})$ on $2^{\mathbb{N}}$, $W = \{0\} \cup (W + \{1\}) \cup (W + \{-1\})$ on $2^{\mathbb{Z}}$) and verified `TOCS 2012` Theorem 2, Theorem 4, Lemma 3(1)–(2), and Lemma 3.3 (pp. 201–202) provenance.
- **Defect 3 (FIXED):** Harmonized `Spector 1960; Gandy 1960` (L90), tightened `(d, p, F)` wording (L35), sharpened `(O1)` to $\Pi^0_2$ (L126), added explicit $\Pi^0_1(g)$ guard (L145), and explicitly disclosed classical Spector–Gandy context plus the 3 high-priority unread VoRs (`10.1016/j.ic.2025.105344`, `10.4171/Automata-1/21`, `10.1016/j.jcss.2016.02.003`) in `TARGET.md` L53–60.
- Re-ran `.venv/bin/python -B -W error -u targets/jez-1001.2932-uniq-sol-pi11/verify.py`: exit `0`, `PASS` (5/5 checks, zero floats).

Set `TARGET.md` `status: audited` and handed off to fresh `@watch-4` (distinct from Gate 2 `watch-1` and author `scout-2`) for Gate 3 final novelty check.
