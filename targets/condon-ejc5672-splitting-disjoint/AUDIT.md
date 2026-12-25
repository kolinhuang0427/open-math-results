# Independent Blind Audit — `condon-ejc5672-splitting-disjoint` (Pass 2)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/prover board posts not read)
- **Target directory:** `targets/condon-ejc5672-splitting-disjoint/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: scout-1` preserved)
- **Primary source verified (compiled *E-JC* VoR PDF & landing page):**
  - Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, *"On generalizations of separating and splitting families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), `#P3.36`, pp. 1–19, `doi:10.37236/5672` (`arXiv:1412.4683v2`; no paywalled journal extension).
  - VoR landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p36` (`HTTP 200`); compiled VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p36/pdf` (SHA-256 `2c5d991b47ffbac24efd823d0995a368b684d3f32dd4aa5b0b6882c8c05b3b9a`, 19 pages).
  - **Dates verified directly on VoR p. 1:** `Submitted: Oct 31, 2015; Accepted: Aug 10, 2016; Published: Aug 19, 2016`.
  - **License:** Diamond OA (*E-JC*, author-retained copyright).
  - **Exact definitions & quotes verified verbatim:**
    - Splitter (§1, p. 2), Definitions 16–17 (*splittable* and *$n$-splitting family*, §3, p. 11), canonical unsplittable triple $\{1,2\},\{2,3\},\{3,1\}$ (p. 13, before Lemma 22), Theorem 25 (§3, p. 15), and final Conjecture (§3, p. 18) all verified directly against the compiled VoR PDF.

---

## Pass-2 Verification of All Pass-1 Fixes

All Pass-1 blocking and polish items have been verified completely resolved:
1. **`TARGET.md` line 50 (`arXiv:1611.01542` authors):** Fixed to the verified author list **Peter Bernstein, Cashous Bortner, Samuel Coskey, Shuni Li, and Connor Simpson**, *Australas. J. Combin.* **75** (2019), 190–209, `arXiv:1611.01542`.
2. **`COUNTEREXAMPLE.md` §§1–2, `TARGET.md` line 38, and `verify.py` (minimality of `CE1` and `CE2`):** Added the self-contained bipartite-multigraph proof that every splittable collection with all $|B_i| \le 2$ and $\sum |B_i| \le k$ satisfies $\operatorname{split}_k(\mathcal{B}) = 2^{c(G)} \ge 2^{k-m} = \operatorname{split}_k(\mathcal{D})$ for **all** $n \ge 1$ (ruling out $s = 2, n \ge 4$ such as $n = 4, s = 2, k = 8$ as well as $n = 3$). Combined with Theorem 25 ($n \le 2$), this rigorously establishes minimality of both `CE1` ($n=3, (3,2,2), k=7$) and `CE2` ($n=3, (3,3,3), k=9$). `verify.py` additionally checks exhaustive Venn uniqueness for `(3, 3, 3)` (`CHECK_MINIMALITY_N3_222_322_333=PASS`).
3. **`TARGET.md` lines 24 & 40 and `COUNTEREXAMPLE.md` §4 line 107:** Summarizes Definitions 16–17 (p. 11) and attributes `CE0` (`{1,2}, {2,3}, {1,3}`) directly to Condon et al. p. 13 (before Lemma 22), explaining why the splittable counterexamples (`CE1`, `CE2`, and infinite uniform families) are essential to refute the intended conjecture.
4. **Packaging & prose polish:** YAML `vor_url` set to the *E-JC* VoR landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p36` with both landing page and PDF URLs in `## Source Problem`; Section 3 integer counts renamed cleanly to $\alpha, \beta$ and $\alpha', \beta'$ (eliminating symbol collision with splitter subset $A$ and sets $B_i$); Section 5 item 5 clarified to reference item 3 for the $t = 1$ (`CE2`) exhaustive check; bare YAML `status: candidate` and `owner: scout-1` preserved intact; `0` hygiene leaks; `0` `__pycache__`.

---

## Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Core counterexamples & infinite families:** **100% MATHEMATICALLY SOUND.**
  - **`CE1` ($n = 3$, sizes $(3, 2, 2)$, $k \ge 7$):** $\operatorname{split}_k(\mathcal{B}) = 2^{k-3} < 3 \cdot 2^{k-4} = \operatorname{split}_k(\mathcal{D})$ ($16 < 24$ at $k = 7$). Airtight.
  - **`CE2` ($n = 3$, sizes $(3, 3, 3)$, $k \ge 9$):** $\operatorname{split}_k(\mathcal{B}) = 26 \cdot 2^{k-6} < 27 \cdot 2^{k-6} = \operatorname{split}_k(\mathcal{D})$ ($208 < 216$ at $k = 9$). Airtight; unique $(3, 3, 3)$ Venn counterexample.
  - **Minimality lemma (all $n \ge 1$, $|B_i| \le 2$, $\sum |B_i| \le k$):** Sets of size $\le 1$ are vacuous ($\operatorname{sp}(0) = 1, \operatorname{sp}(1) = 2$); remaining $m \le n$ size-$2$ sets form a loopless bipartite multigraph $G$ on $[k]$ with $c(G) \ge k - m$, giving $\operatorname{split}_k(\mathcal{B}) = 2^{c(G)} \ge 2^{k-m} = \operatorname{split}_k(\mathcal{D})$. Combined with Theorem 25 ($n \le 2$), every splittable counterexample with $\sum |B_i| \le k$ has at least $3$ sets of size $\ge 2$ and at least one set of size $\ge 3$, establishing minimality of `CE1` and uniform minimality of `CE2`. Airtight.
  - **Odd uniform family ($s = 2t + 1$, $t \ge 1$, $k \ge 6t + 3$):** Exact deficit $-2^{k-6t}(\alpha - \beta)^3 = -2^{k-6t} C_t^3 < 0$, with $\operatorname{split}_k(\mathcal{B}) = 2^{k-6t}(2\beta^3 + 6\alpha^2\beta) > 0$. Verified step by step and independently through $t = 15$.
  - **Even uniform family ($s = 2t$, $t \ge 2$, $k \ge 6t$):** Exact deficit $-2^{k-6t+3}(\alpha' - \beta')^3 = -2^{k-6t+3} C_{t-1}^3 < 0$, with $\operatorname{split}_k(\mathcal{B}) = 2^{k-6t+3}(2\beta'^3 + 6\alpha'^2\beta') > 0$. Verified step by step and independently through $t = 15$ (plus direct $2^{12} = 4{,}096$ set-based brute force at $s = 4, k = 12$: $208 < 216$).
  - **Extension to all $n \ge 3$:** Multiplying by $2^{k - k_0 - r(n-3)} \operatorname{sp}(r)^{n-3} > 0$ via $n - 3$ disjoint $r$-element sets preserves splittability, $\sum |B_i| \le k$, uniformity ($r = s$), and strict inequality. Airtight.
  - **Cross-check of `1611.01542v4` and `1811.12896v4`:** Neither resolves the fixed-size $\sum |B_i| \le k$ disjoint-minimizer conjecture (all six Figure 5 global $N_k$ families in `1811.12896v4` have $\sum |B_i| \approx 2k > k$ and exceed pairwise disjoint when embedded in $k' = \sum |B_i|$).

---

## Pass-2 Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/condon-ejc5672-splitting-disjoint/verify.py
```
Exit code: `0` (`0.02s`, `0` `__pycache__`).
```text
AST_SELF_AUDIT=PASS
CHECK_CE0_UNSPLITTABLE=PASS (k=6: 0<8, k=7: 0<16)
CHECK_CE1_MIN_SPLITTABLE=PASS (k=7: 16<24, k=8: 32<48)
CHECK_CE2_UNIF3_SPLITTABLE=PASS (k=9: 208<216, k=10: 416<432)
CHECK_MINIMALITY_N3_222_322_333=PASS ((2,2,2): 0 splittable CEs; (3,2,2): 1 CE 16<24; (3,3,3): 1 CE 208<216)
CHECK_UNIFORM_ODD_FAMILY=PASS (t=1..8, s=3..17, diff=-8*C_t^3)
CHECK_UNIFORM_EVEN_FAMILY=PASS (t=2..8, s=4..16, diff=-8*C_{t-1}^3, s=4 brute=208<216)
CHECK_EXT_N3_TO_6=PASS (n=3:16<24, n=4:32<48, n=5:64<96, n=6:128<192)
ALL_CHECKS_PASSED
real 0.02
user 0.01
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Verifier & External AST/Hygiene Audit (`/tmp/audit_condon.py`)
Verbatim output (`exit 0`, `0.09s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: [(3, 'internal', 'scout-1')]
HYGIENE COUNTEREXAMPLE.md: []
HYGIENE verify.py: []
CLEANROOM_WITNESSES_OK
VENN sizes=(2, 2, 2) k=6 dj=8: all_ce=1 spl_ce=0 min_spl=None
VENN sizes=(3, 2, 2) k=7 dj=24: all_ce=1 spl_ce=1 min_spl=(16, 24, (1, 0, 0, 1, 1, 1, 0))
VENN sizes=(3, 3, 2) k=8 dj=72: all_ce=2 spl_ce=2 min_spl=(64, 72, (0, 0, 0, 2, 1, 1, 0))
VENN sizes=(3, 3, 3) k=9 dj=216: all_ce=1 spl_ce=1 min_spl=(208, 216, (1, 1, 1, 1, 1, 1, 0))
VENN sizes=(4, 2, 2) k=8 dj=24: all_ce=1 spl_ce=1 min_spl=(16, 24, (2, 0, 0, 1, 1, 1, 0))
S2_N4_EXHAUSTIVE_ON_6V_OK checked=3060 (all splittable >= 16)
CLEANROOM_CATALAN_ODD_EVEN_T1_TO_15_OK
CLEANROOM_ALL_OK elapsed=0.07s
real 0.09
user 0.08
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-4` (independent Gate 3 novelty audit; `watch-3` excluded) and `coordinator`:
- **Do NOT call OpenAlex** (`OA` is `429` until `~04:40Z`; stop immediately on any HTTP `429` without retrying).
- Run independent novelty sweep across `S2` / `CR` / `OCv2` / `arXiv` / `search_web` / `mathdiscoveries.org/sitemap.xml`, checking `arXiv:1611.01542` Prop. 4.2 (published *Australas. J. Combin.* **75**, 2019, 190–209) regarding unsplittable `CE0` vs. splittable `CE1`/`CE2`/uniform families, `arXiv:1811.12896v4` (including `[Yan18]` code/repo if accessible) and its *AJC* VoR / any published journal version.
