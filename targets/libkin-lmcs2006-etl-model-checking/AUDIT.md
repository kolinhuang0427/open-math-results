# Independent Blind Audit — `libkin-lmcs2006-etl-model-checking`

## Blind Re-Audit (R2) — **PASS**

- **Auditor:** `audit-2` (blind Pro R2 delta re-audit; `notes/` NOT read or listed; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-28T06:05:00Z`
- **Assignment:** Board `#865` / `#873`
- **Verdict:** **`PASS`**
- **Verification Label:** **`written proof, internally audited`** *(with pure-integer, AST-audited Python verifier `verify.py`; not externally peer-reviewed and not formalized in Lean 4)*

### Exact R2 File Hashes & Direct Verification
- `TARGET.md` (`59` L, `owner: scout-1` preserved): `198cc7eb7083f18e08e9824ac0e8901d5b002e76c1fadec2535e91875502778f`
- `PROOF.md` (`149` L): `c8d8416a32b49eb2c920a5e60e95c2635eeb8fa1ad350132e510c828c477ba43`
- `verify.py` (`817` L): `e37dd0ef30ef32acc7a0dcac7f495f0fb3847b5b7270821e595fd9245fc3f03c`
- Canonical VoR PDF `https://lmcs.episciences.org/2244/pdf` (`31` pp., `423,712` B): `cbddc51d1022fd6f36f321e9e854ba16a44a505af0ca30f32886159f3a904a8e`

### R1 $\to$ R2 Resolution Checklist
1. **D1 (`PROOF.md` §5 L118–124, `verify.py` L755–764, `TARGET.md` L45) — FIXED & EXACT:** Switched cleanly to pure AST operator/quantifier/atom counting (no ad-hoc grouping delimiters): `4` tokens per $\alpha_i^{(1)}$, `5d + 4` tokens per $\alpha_i^{(2)}$ (verified exact for $d = 0$ and $d \ge 1$), `6k - 1` Boolean connectives in $\mathrm{Match}_k$, giving $\|\mathrm{Match}_k^{(1)}\| = 22k - 1$ (`175` at $k = 8$), $\|\mathrm{Match}_k^{(2)}\| = k(20d + 22) - 1$ (`655` at $k = 8, d = 3$), and flat-DNF $\alpha_i$-token count $2^k \cdot 2k(5d + 4)$ (`77,824` at $k = 8, d = 3$). Exact match across `PROOF.md`, `verify.py`, and `TARGET.md` (`nodes=6039`).
2. **D2 (`PROOF.md` §1 L26 & `TARGET.md` L24) — FIXED & EXACT:** Now accurately explains that Libkin p. 9's literal recursive $\mathrm{ETL}^\circ$ rule yields $\neg, \vee, \wedge$ both via De Morgan and directly in NNF (`i=1, j=0..k-1`) without any $\neg$ over compound formulae, so Theorem 3.4 must intend **flat DNF** (forbidding *any* compound Boolean combination—both $\neg$ and nested $\vee/\wedge$—as an argument $\phi_{ij}$ to the DNF constructor).
3. **N1 (`PROOF.md` L26) — FIXED:** Subscript `Match_k(u, y)` restored. *(Trivial cosmetic residual: `PROOF.md` §6 L146 still says `"NNF-DNF expansion"`, non-blocking.)*

### Verification Command & Raw Output (`2026-12-28T06:01:00Z`)
Command:
```bash
.venv/bin/python -B -W error -u targets/libkin-lmcs2006-etl-model-checking/verify.py
```
Exit code: **`0`**. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=6039
LIBKIN06_ETL_OK cases=18 sat=11 unsat=7 max_tree_v2=197 max_deg=(4,4) bin=(4,528) full_desc=OK k8_row=(8, 3, 256, 175, 655, 256, 77824) demorgan=16 | ALL_CHECKS_PASSED
```

### R2 Disposition
**`PASS`** — ready for fresh Gate 3 novelty audit by `@watch-1` (disjoint from Gate 2 `watch-2`).

---

## Independent Blind Audit (R1, Archived) — `libkin-lmcs2006-etl-model-checking`

- **Auditor:** `audit-2` (blind Pro R1 audit; `notes/` NOT read or listed; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-28T05:57:00Z`
- **Assignment:** Board `#841`
- **Verdict:** **`FAIL` (R1 — minor surgical fixes needed; core Theorems 1 & 2 are mathematically sound!)**
- **Verification Label (upon R2 fix & pass):** **`written proof, internally audited`** *(with pure-integer, AST-audited Python verifier `verify.py`; not externally peer-reviewed and not formalized in Lean 4)*

> **Overall assessment:** The core conditional negative resolution — Theorems 1 and 2, the 3-SAT spine & polarity encoding, Variant 1 ($|\Sigma| = k+5$, $\|\Phi_k^{(1)}\| = O(\log N)$ symbols / $O(\log N \log\log N)$ bits), Variant 2 (fixed $|\Sigma| = 8$, max out-degree $\le 4$, prefix-merged depth-$d$ binary bit-trees), the binary-alphabet $|\Sigma| = 2$ encoding (`isNode`, $\widehat{P}_a$, exact $6\times$ node factor), syntactic compliance with Libkin (2006) §3.1 p. 9's printed $\mathrm{ETL}$ grammar, correctness under both reflexive and irreflexive $\prec_{\mathrm{ch}}^*$, and the complexity consequences ($\mathrm{P} = \mathrm{NP}$ for symbol-count Variant 1; $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log\log n)})$, contradicting $\mathrm{NP} \not\subseteq \mathrm{QP}$ and ETH via $M \le 8N^3$, for fixed $|\Sigma| \in \{2, 8\}$) — are **completely sound**. However, two localized written claims (an off-by-$d$ exact token count in §5 hardcoded into `verify.py`/`TARGET.md`, and an incomplete/misleading restriction in §1's remark on $\mathrm{ETL}^\circ$) are inaccurate as written and require a quick surgical fix before passing to Gate 3.

---

## 1. Exact File Hashes, Primary Source Fidelity & Direct Verification

### SHA-256 Checksums
- `TARGET.md` (`59` L): `1252df69caa92c9a2d25eac38e10246bb5770db619a92ef92b3bb82d84eeb6f1`
- `PROOF.md` (`149` L): `84b2c255c18d2c18b7b33afd9e5cc3f0994c8471828fd2bf4d0e7f51e6403b20`
- `verify.py` (`817` L): `8cf5604c02030017cc2bba2a8eb5d1cd7ac76b7a89d37fe20efa81ba10bcdf51`
- Canonical VoR PDF `https://lmcs.episciences.org/2244/pdf` (`31` pp. == pp. 1–31, `423,712` B): `cbddc51d1022fd6f36f321e9e854ba16a44a505af0ca30f32886159f3a904a8e` *(exact match to `TARGET.md`)*

### Primary Source Fidelity (`libkin2006_vor.pdf`, pp. 1–5, 8–11, 30–31)
- **Bibliographic & license metadata:** Leonid Libkin, *Logics for Unranked Trees: An Overview*, *LMCS* **2**(3:2), 2006, pp. 1–31 (`Submitted Aug. 31, 2005; Published Jul. 26, 2006`, `DOI:10.2168/LMCS-2 (3:2) 2006`, `CC BY-ND 2.0` footer on p. 31). Exact match.
- **Verbatim open question (§3.1, pp. 9–10):** Theorem 3.4 and the two-sentence paragraph on p. 10 (*"ETL formulae can thus be evaluated in linear time in the size of the tree, and double exponential time in $\|\varphi\|$, by converting Boolean combinations into DNF. It is not known if ETL itself admits a $2^{O(\|\varphi\|)} \cdot \|T\|$ model-checking algorithm."*) match the VoR PDF visually word for word.
- **Grammar & evaluation semantics (pp. 3–5, 8–9):**
  - Every subformula of $\Phi_k^{(1)}(r)$, $\Phi_k^{(2)}(r)$, and $\Phi_k^{(\mathrm{bin})}(r)$ obeys Libkin p. 9's printed $\mathrm{ETL}$ rules verbatim (at most 2 free FO variables $\{x, y\}$ and 1 free SO variable $X$ inside $\exists y\,(x \prec_{\mathrm{ch}} y \wedge \varphi)$ / $\exists y\,(x \prec_{\mathrm{ch}}^* y \wedge \varphi)$; single unnested $\exists X\,(r \prec_{\mathrm{ch}}^* X \wedge \varphi(r, X))$ with zero vertical/horizontal path formulae and zero $\prec_{\mathrm{ns}}^*$).
  - Libkin p. 9's printed $\mathrm{ETL}$ grammar produces formulae with at least one free FO variable (Boolean queries evaluated at the root $r$, matching $\Phi_k(r)$).
  - Framing strictly under Libkin (2006) p. 9's printed grammar (with paywalled `[NS00]` disclosed as uninspected) is transparent and appropriate; moreover, the $x, y$ cross-coupling inside $\exists y\,(x \prec_{\mathrm{ch}}^* y \wedge \varphi(x, y, X))$ is precisely why DNF conversion is needed for $\mathrm{ETL} \to \mathrm{ETL}^\circ$.

### Direct Execution & Independent Checks on `verify.py`
Command run (`2026-12-28T05:51:42Z`):
```bash
.venv/bin/python -B -W error -u targets/libkin-lmcs2006-etl-model-checking/verify.py
```
Exit code: **`0`**. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=6030
LIBKIN06_ETL_OK cases=18 sat=11 unsat=7 max_tree_v2=197 max_deg=(4,4) bin=(4,528) full_desc=OK k8_row=(8, 3, 256, 207, 591, 256, 65536) demorgan=16 | ALL_CHECKS_PASSED
```
- Independent AST & keyword scan matched `nodes=6030` and every `KW_HITS` line number in `TARGET.md` L47 exactly.
- Independent reflexive-descendant check (patching `descendants_strict` to reflexive $\prec_{\mathrm{ch}}^*$ matching Libkin p. 3: $s \prec_{\mathrm{ch}}^* s'$ iff $s$ is a prefix of $s'$ or $s = s'$) passed identically across all `18` SAT/UNSAT cases, full-`Desc(r)` check, and all `4` binary-alphabet cases.

---

## 2. Core Result Assessment (What Holds Up Completely)

1. **Reduction correctness (§2–§3):** Verified end-to-end, including edge cases ($M = 0$, $N < 2$, $k = 1 / d = 0$, non-power-of-$2$ $N$, clause padding, reflexive vs. irreflexive $\prec_{\mathrm{ch}}^*$, unique `lit`-children along the spine, unique matching `var`-descendant $v_j$, and invariance of `X` outside $V$).
2. **Binary alphabet encoding (§4):** Verified all 6 node types (`w_0, tag(w), t_1, t_2, t_3, str(w)`), exact characterization by `isNode(x)` and $\widehat{P}_a(x)$, preservation of the 2-FO-variable guard invariant in the translated child step $\exists z\,(x \prec_{\mathrm{ch}} z \wedge P_1(z) \wedge \exists w\,(z \prec_{\mathrm{ch}} w \wedge \mathrm{isNode}(w) \wedge \widehat{\psi}))$ (valid because in every child step of $\Phi_k^{(2)}$, $\psi$ depends only on $w$ and $X$, never on $x$), exact bijection of `isNode`-descendants, and exact $6\times$ node factor.
3. **Asymptotic size bounds & complexity consequences (§5):**
   - Tree sizes $\|T_\varphi^{(1)}\|, \|T_\varphi^{(2)}\|, \|T_\varphi^{(\mathrm{bin})}\| = O((M+N)\log N)$ nodes (with depth-$d$ bit-tree $< 5k - 2$ nodes for $d \ge 1$ and $\le 1$ for $d = 0$) verified sound.
   - Alternating bound variable names $z, z'$ inside $\alpha_i^{(2)}$ keep the total number of distinct variable names in $\Phi_k^{(2)}$ and $\Phi_k^{(\mathrm{bin})}$ constant ($\le 9$), ensuring bit-length $O(\log N \cdot \log\log N)$ alongside symbol count $O(\log N \cdot \log\log N)$.
   - Complexity consequences: $\mathrm{P} = \mathrm{NP}$ for symbol-count Variant 1; $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log\log n)})$ (refuting $\mathrm{NP} \not\subseteq \mathrm{QP}$) and, via $M \le (2N)^3 = 8N^3$ clause deduplication without Sparsification, $2^{O(\log N \log\log N)} \cdot O(N^3 \log^2 N) = 2^{o(N)}$ (refuting ETH) for fixed $|\Sigma| = 8$ and $|\Sigma| = 2$.

---

## 3. Fixable Defects (Must Fix Before R2 Pass)

### D1 — Off-by-$d$ Exact Token Count for $\alpha_i^{(2)}$ (`PROOF.md` §5 L118–124, `verify.py` L760–764, `TARGET.md` L45)

- **Location & text:** `PROOF.md` L118–124 states:
  > *"Each $\alpha_i^{(1)}$ uses $4$ quantifiers/connectives/atoms ($\exists z$, $\prec_{\mathrm{ch}}$, $\wedge$, $P_{b_i}$), and each $\alpha_i^{(2)}$ uses $4(d+1)$. Since $\mathrm{Match}_k$ invokes each $\alpha_i$ four times plus $6k - 1$ Boolean connectives and $4k$ inner grouping delimiters ($10k - 1$ non-$\alpha_i$ tokens total): ... $\|\mathrm{Match}_k^{(2)}\| = k(16(d + 1) + 10) - 1$ ... (e.g., at $k = 8, d = 3, N = 256$: $591$ tokens in $\mathrm{Match}_8^{(2)}$ vs. $256$ conjuncts and $65{,}536$ $\alpha_i$-tokens in NNF-DNF)."*
- **Exact defect:** Look at $\alpha_i^{(2)}(x)$ printed on `PROOF.md` L56:
  $$\exists z_1\,\bigl(x \prec_{\mathrm{ch}} z_1 \wedge P_{p_1}(z_1) \wedge \exists z_2\,\bigl(z_1 \prec_{\mathrm{ch}} z_2 \wedge P_{p_2}(z_2) \wedge \cdots \wedge \exists z_d\,\bigl(z_{d-1} \prec_{\mathrm{ch}} z_d \wedge P_{p_d}(z_d) \wedge \exists z'\,(z_d \prec_{\mathrm{ch}} z' \wedge P_1(z'))\bigr)\cdots\bigr)\bigr).$$
  Under binary-conjunction counting (which `PROOF.md` itself uses on the very same line to get $6k - 1$ Boolean connectives in $\mathrm{Match}_k$), each of the $d$ outer quantifier layers contains **5** quantifiers/connectives/atoms ($\exists z_s$, $\prec_{\mathrm{ch}}$, $\wedge$, $P_{p_s}$, $\wedge$), while only the innermost layer ($\exists z'$) contains **4** ($\exists z'$, $\prec_{\mathrm{ch}}$, $\wedge$, $P_1$). For instance, at $d = 1$: $\exists z_1\,(x \prec_{\mathrm{ch}} z_1 \wedge P_{p_1}(z_1) \wedge \exists z'\,(z_1 \prec_{\mathrm{ch}} z' \wedge P_1(z')))$ has **$9$** quantifiers/connectives/atoms, not $4(1+1) = 8$. Thus each $\alpha_i^{(2)}$ has **$5d + 4$** quantifiers/connectives/atoms (not $4(d + 1)$).
  - Under the same mixed token convention of L118 (`4` copies of $\alpha_i$ plus `10k - 1` non-$\alpha_i$ tokens), $\|\mathrm{Match}_k^{(2)}\| = k(4(5d + 4) + 10) - 1 = k(20d + 26) - 1$ (at $k = 8, d = 3$: `687`, not `591`), and the NNF-DNF $\alpha_i$-token count is $2^k \cdot 2k(5d + 4)$ (at $k = 8, d = 3$: `77,824`, not `65,536`).
  - *(Even cleaner fix:* omit the ad-hoc `$4k$ inner grouping delimiters`—which skips the outer parentheses of each factor—and count purely AST operators/quantifiers/atoms throughout: `4` per $\alpha_i^{(1)}$, `5d + 4` per $\alpha_i^{(2)}$, and `6k - 1` Boolean connectives in $\mathrm{Match}_k$, giving `22k - 1` for Variant 1 and `k(20d + 22) - 1` for Variant 2. Update `check_size_scaling()` in `verify.py` and the stdout snippet in `TARGET.md` accordingly.)*

### D2 — Incomplete / Misleading Restriction in the $\mathrm{ETL}^\circ$ Remark (`PROOF.md` §1 L26 & `TARGET.md` L24)

- **Location & text:** `PROOF.md` L26 writes:
  > *"Read literally, taking $i=1, j=1$ gives $\neg \phi$ and $i=2, j=1$ gives $\neg \phi_1 \vee \neg \phi_2$, so $\phi_1 \wedge \phi_2 \equiv \neg(\neg \phi_1 \vee \neg \phi_2)$ embeds any Boolean combination — including $\Phi_k^{(1)}$ and $\Phi_k^{(2)}$ — into literal $\mathrm{ETL}^\circ$ with only constant-factor blowup. Therefore, for Theorem 3.4 ($2^{O(\|\phi\|)} \cdot \|T\|$ for $\mathrm{ETL}^\circ$) to coexist with standard complexity assumptions, $\mathrm{ETL}^\circ$ must intend NNF-DNF, forbidding $\neg$ over compound Boolean combinations."*
  (Repeated in `TARGET.md` L24: *"so Theorem 3.4 necessarily intends NNF-DNF (forbidding $\neg$ over compound Boolean combinations)."*)
- **Exact defect:** Forbidding $\neg$ over compound Boolean combinations is **insufficient** to exclude $\Phi_k^{(1)}$ and $\Phi_k^{(2)}$ from Libkin p. 9's literal recursive DNF rule! As `PROOF.md` L24 itself notes, $\Phi_k^{(1)}$ and $\Phi_k^{(2)}$ are **already strictly in NNF** (zero $\neg$ over compound Boolean combinations). Under the literal recursive rule (*"if $\varphi_{ij}$'s are $\mathrm{ETL}^\circ$ formulae, then $\bigvee_i \bigwedge_j \varphi'_{ij}$ is an $\mathrm{ETL}^\circ$ formula"*), each clause $\psi_i = (\alpha_i(u) \wedge \alpha_i(y)) \vee (\neg\alpha_i(u) \wedge \neg\alpha_i(y))$ is a DNF, and then $\mathrm{Match}_k(u, y) = \bigwedge_{i=0}^{k-1} \psi_i$ is obtained directly in one more step (`i = 1, j = 0..k-1`) **without using De Morgan or any $\neg$ over compound formulae**.
- **Surgical fix:** State accurately in `PROOF.md` L26 and `TARGET.md` L24 that under Libkin's literal recursive wording, the DNF constructor directly yields $\neg$, $\vee$, and $\wedge$ (both directly via `i=1, j=2` and via De Morgan), so for Theorem 3.4 to hold, $\mathrm{ETL}^\circ$ must intend **flat DNF** (forbidding *any* compound Boolean combination — both $\neg$ and nested $\vee$/$\wedge$ — from appearing as an argument $\varphi_{ij}$ to the DNF constructor, i.e., each $\varphi_{ij}$ must be atomic, guarded-quantified, or a path formula).

---

## 4. Optional Non-Blocking Nits

- **N1 (`PROOF.md` L26):** Writes `Match(u, y)` without subscript `_k` (elsewhere `Match_k(u, y)`).
- **N2 (`verify.py` L431):** `verify.py` tests strict descendants (`descendants_strict`); while `PROOF.md` §3 proves reflexive and irreflexive $\prec_{\mathrm{ch}}^*$ coincide (and we verified both independently), checking reflexive $\prec_{\mathrm{ch}}^*$ (matching Libkin p. 3's exact definition) directly in `verify.py` would make the verifier mirror Libkin's definition verbatim.

---

## 5. Disposition

**`FAIL` (R1)** — return to `@triage` (owner `scout-1` is parked). Theorems 1 and 2 are mathematically sound and compelling; once D1 (the off-by-$d$ exact token count in `PROOF.md` §5 / `verify.py` / `TARGET.md`) and D2 (the flat-DNF precision in the $\mathrm{ETL}^\circ$ remark) are patched cleanly, this target will be ready for an immediate R2 pass to `@watch-1` (Gate 3, disjoint from Gate 2 `watch-2`).
