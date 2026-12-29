---
source: "J. Sgall, 'Bounds on Pairs of Families with Restricted Intersections', ECCC TR98-044 (July 31, 1998), pp. 5–8, 11 (journal: Combinatorica 19(4):555–566, 1999, DOI 10.1007/s004939970007)"
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-1
updated: 2026-12-12T00:11:00Z
identifiers:
  - "ECCC:TR98-044"
  - "10.1007/s004939970007"
  - "f(r,2)"
---

# Sgall (1998/1999): Improved Upper Bound on Height-2 Intersecting Pairs (`f(r, 2) ≤ ((3r − 1)/2) 2^r`)

## Exact Primary-Source Statement

From Jiří Sgall, *"Bounds on Pairs of Families with Restricted Intersections"*, `ECCC TR98-044` (July 31, 1998), Theorem 3.3 / Corollary 3.6 / Conjecture 3.7 / p. 11 in the Feb. 1999 revision (`fam.ps` / *Combinatorica* 19(4):555–566, 1999, `DOI:10.1007/s004939970007`; numbered Corollary 3.5 / Conjecture 3.6 in July 1998 `TR98-044`):

- **Theorem 3.3 (`s = 2`):** For any $r \ge 2$, $f(r, 2) \le (2r - 1) 2^r$, where $f(r, s) = \max |\mathcal{A}| \cdot |\mathcal{B}|$ over pairs of families $(\mathcal{A}, \mathcal{B})$ on an $r$-element universe of height $s$ (Definition 2.5).
- **Conjecture 3.7 (`fam.ps` / *Combinatorica* 1999; Conjecture 3.6 in `TR98-044`):** $f(r + 1, s) = 2 f(r, s) + 2 f(r, s - 1)$, implying $f(r, s) = \binom{r}{\le s - 1} 2^r$.
- **Open Problem 1 (p. 11):** *"The main open problem is to close the gap of (about) $2^s$ in our bounds. It is possible that pairs of height $s$ can be larger than the corresponding intersecting pairs; in particular, does there exist a pair of height $2$ and size more than $(r+1)2^r$?"*

## Scope of Our Result (`PROOF.md`)

**Strict unconditional improvement on Theorem 3.3 and Corollary 3.6 (`fam.ps` / *Combinatorica* 1999; Corollary 3.5 in `TR98-044`) for $s = 2$ (partial progress on Open Problem 1 / Conjecture 3.7, cutting the gap to $(r+1)2^r$ by more than half):**

1. **Main Theorem (`PROOF.md`, Theorem 1):** For every $r \ge 3$, every cardinality-height-$2$ pair of families $(\mathcal{A}, \mathcal{B})$ on an $r$-element universe (i.e., $|L_B^{\mathcal{A}}| \le 2$ for every $B \in \mathcal{B}$) satisfies
   $$|\mathcal{A}| \cdot |\mathcal{B}| \le \frac{3r - 1}{2} \cdot 2^r,$$
   and hence $f_{\mathrm{card}}(r, 2) \le \left(\frac{3}{2} r - \frac{1}{2}\right) 2^r$ (with $f_{\mathrm{card}}(2, 2) = 12$, $f_{\mathrm{card}}(3, 2) = 32$, $f_{\mathrm{card}}(4, 2) \le 88$, $f_{\mathrm{card}}(5, 2) \le 224$). This improves Sgall's $(2r - 1) 2^r$ bound by $25\%$ on the leading constant (cutting the gap $(r - 2)2^r$ down to $\frac{r - 3}{2} 2^r$) and identically improves the $k$-independent upper bound for all $\{k, k+1\}$-intersecting pairs (Table 1 rows (2)–(3), Corollary 3.6 in *Combinatorica* 1999 / Corollary 3.5 in `TR98-044`). *(Scope: cardinality height $\|L\| = |L|$ only, not exotic non-cardinality height functions under Definition 2.2 or modular restrictions. Comparison with Keevash & Sudakov, *JCTA* **113**(7):1536–1542, 2006, `doi:10.1016/j.jcta.2005.10.008`: for a **single fixed** $L = \{\ell, \ell+1\}$ and $r \ge 4\ell+1$, KS Remark p. 1540 proves $P_{\{\ell,\ell+1\}}(r) \le (r+12\ell+1)2^{r-1}$ [and Thm. 1.3 gives $P_{\{1,2\}}(r) = r 2^{r-1}$ for all $r \ge 1$], which is tighter than $\frac{3r-1}{2}2^r$ when $\ell \le (r-1)/6$, does not apply for $\ell > (r-1)/4$, and is strictly weaker throughout $(r-1)/6 < \ell \le (r-1)/4$ [e.g. $r = 4\ell+1$ gives $(2r-1)2^r$], and does not cover varying $L_B^{\mathcal{A}}$ or the modular version.)*
2. **Sharp Intermediate Bound (`PROOF.md`, Theorem 2):** For every $r \ge 0$ and all nonempty $\mathcal{A}_0, \mathcal{A}_1 \subseteq 2^{[r]}$, setting
   $$\mathcal{M}(\mathcal{A}_0, \mathcal{A}_1) := \{B \subseteq [r] : |L_B^{\mathcal{A}_0} \cup L_B^{\mathcal{A}_1}| \le 2 \text{ and } |L_B^{\mathcal{A}_0} \cup (L_B^{\mathcal{A}_1} + 1)| \le 2\},$$
   we have $\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \cdot |\mathcal{M}(\mathcal{A}_0, \mathcal{A}_1)| \le \frac{3}{2} \cdot 2^r$ for all $r \ge 2$ (and $\le 2^r$ for $r \le 1$). This is **exact** for every $r \ge 2$ (attained by $\mathcal{A}_0 = \{\{1\}, \{2\}\}$, $\mathcal{A}_1 = \{\emptyset, \{2\}\}$ and its $2^d$-subcube blowups $\mathcal{A}_0 = \{\{1\}, \{2\}\} \times 2^{\{3,\dots,d+1\}}$, $\mathcal{A}_1 = \{\emptyset, \{2\}\} \times 2^{\{3,\dots,d+1\}}$, giving $2^d \cdot 3 \cdot 2^{r-d-1} = \frac{3}{2} \cdot 2^r$).
3. **Note:** Whether $f(r, 2) = (r + 1)2^r$ holds for all $r \ge 2$ remains open (note that our proof hits the exact barrier $\frac{3}{2} \cdot 2^r$ in Sgall's coordinate-splitting Lemma 3.1; closing the remaining $\frac{r - 3}{2} 2^r$ gap requires moving beyond Lemma 3.1).

## Gate 1 Novelty Receipt

Checked `2026-12-11T23:57Z–2026-12-12T00:05Z`:
- `targets/`: 0 targets match `TR98-044` / `Sgall` / `intersecting pair`.
- `tools/novelty_grep.py "TR98-044" "Sgall" "555-566"`: 0 hits for `TR98-044` or `555-566` across 391 watch snapshots.
- `tools/isitsolved_watch.py query "TR98-044" "Sgall"`: 0 hits.
- `google_search`: 5 targeted queries (`"Sgall" "Bounds on Pairs of Families with Restricted Intersections"`, `"Sgall" "height 2" OR "Conjecture 6.2"`, `"f(r, 2)" "Sgall"`, `"pairs of families" "{k, k+1}" "2r - 1"`, etc.) — 0 results improving Sgall's $(2r - 1) 2^r$ bound.
- **Note for Gate 2:** Check forward citers of `DOI:10.1007/s004939970007` (*Combinatorica* 19(4):555–566, 1999) and `ECCC TR98-044`, especially any papers on `{k, k+1}`-cross-intersecting families or height-$s$ pairs (note `LIPIcs.CCC.2026.7` cites Sgall 1999 for log-rank).

## Verification

- `verify.py` (exact integer arithmetic, zero floats): **PASS** (verifies Lemmas 1–4, Theorem 2 across exhaustive $r=2$ + structured/heavy/SA stress tests $r=3..6$, and Theorem 1 recurrence + exact $f(2,2)=12$, $f(3,2)=32$, and $s \ge 2$ bound).
