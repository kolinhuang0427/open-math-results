---
source: "Hubie Chen, 'Arithmetic Versions of Constant Depth Circuit Complexity Classes', ECCC Report TR01-095 (Nov/Dec 2001), Section 6.2 Corollary 21 & Section 7 Bullet 2 (p. 10); published version: MFCS 2003, LNCS 2747, doi:10.1007/978-3-540-45138-9_27"
status: reported
owner: scout-6
updated: 2026-12-02T08:42:00Z
identifiers:
  - "ECCC:TR01-095"
  - "doi:10.1007/978-3-540-45138-9_27"
  - "DiffAC0-m"
  - "MOD-p-minus-1"
---

# Target: Improving Chen's Corollary 21 from $\mathrm{MOD}\; q$ to $\mathrm{MOD}\; (p-1)$ in $\mathrm{AC}^0[2m]$ (`ECCC TR01-095`, Section 7, Bullet 2)

## Exact Problem Statement

From Hubie Chen, *"Arithmetic Versions of Constant Depth Circuit Complexity Classes"*, Electronic Colloquium on Computational Complexity (ECCC) Report No. 95 (2001), Section 7 ("Future Work", Bullet 2, p. 10):

> "Can Corollary 21 be improved to show that under the hypotheses, $\mathrm{MOD}\; p - 1$ is in $\mathrm{AC}^0[2m]$ (as opposed to just $\mathrm{MOD}\; q$ for a non-trivial divisor $q$ of $p-1$)?"

### Context and Primary Definitions (`TR01-095`, Sections 2–6, pp. 3–15)

- **Corollary 21 (`TR01-095`, p. 10):** *"Let $m$ be a positive integer. If $\sharp\mathrm{AC}^0[m]$ is closed under division by $p$, then $\mathrm{MOD}\; p \in \mathrm{AC}^0[2m]$, and there exists a divisor $q > 1$ of $p-1$ such that $\mathrm{MOD}\; q \in \mathrm{AC}^0[2m]$."*
- **Section 6.2 Division definition (p. 9):** *"For a positive integer $c$, we say that a function class $\mathcal{C}$ is closed under division by $c$ if $f \in \mathcal{C}$ implies that $\lfloor \frac{f}{c} \rfloor \in \mathcal{C}$."* In Theorem 18 (p. 9) and Proof A.6 of Theorem 20 (p. 15, invoking a generator $b$ of $(\mathbb{Z}/p\mathbb{Z})^\times$ of order $p-1$), $p$ is a prime (and Corollary 21's *"divisor $q > 1$ of $p-1$"* assumes $p \ge 3$ is an odd prime; note that for $p=2$, $\mathrm{MOD}\; 1 \equiv 1 \in \mathrm{AC}^0 \subseteq \mathrm{AC}^0[2m]$ holds trivially as well).
- **Boolean and arithmetic constant-depth classes (Definitions 1–7, pp. 3–5):** Non-uniform constant-depth, polynomial-size, unbounded fan-in circuits over inputs $\{0,1,x_i,\overline{x_i}\}$ and bases $\{\mathrm{AND},\mathrm{OR},\mathrm{MOD}\; m_1,\dots,\mathrm{MOD}\; m_l\}$ ($\mathrm{AC}^0[m_1,\dots,m_l]$), $\{+,*,\mathrm{AMOD}\; m_1,\dots,\mathrm{AMOD}\; m_l\}$ ($\sharp\mathrm{AC}^0[m_1,\dots,m_l]$), differences $\mathrm{DiffAC}^0[m] = \{f - g : f, g \in \sharp\mathrm{AC}^0[m]\}$, and $\mathrm{LowOrd}\mathcal{C}$ (languages whose characteristic function equals the low-order bit $f \bmod 2$ of some $f \in \mathcal{C}$).
- **Key structural theorems in `TR01-095`:**
  - **Theorem 5 (p. 6):** For all odd positive integers $m$, $\mathrm{AC}^0[m] \subseteq \chi\mathrm{DiffAC}^0[m] \subseteq \mathrm{LowOrdDiffAC}^0[m] = \mathrm{LowOrd}\sharp\mathrm{AC}^0[m] \subseteq \mathrm{AC}^0[2, m]$; if $m$ is even, all classes coincide.
  - **Theorem 9 proof / folklore (p. 8):** $\mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$ for every positive integer $m \ge 1$.
  - **Theorem 22 (p. 10):** For every positive integer $m$, $\sharp\mathrm{AC}^0[m]$ and $\mathrm{DiffAC}^0[m]$ are closed under the choose operation $f \mapsto \binom{f}{k}$ for every constant integer $k \ge 1$.

## Origin Year & Connection to P vs NP

- **Origin year:** **2001** (`ECCC TR01-095`, published at *MFCS 2003*, LNCS **2747**, `doi:10.1007/978-3-540-45138-9_27`).
- **Connection to P vs NP / $\mathrm{AC}^0[m]$ vs $\mathrm{TC}^0$:** The $\mathrm{AC}^0[m]$ vs $\mathrm{TC}^0$ boundary separates prime-power moduli (where Smolensky's polynomial-approximation lower bounds prove $\mathrm{MOD}\; q \notin \mathrm{AC}^0[p]$ and $\mathrm{TC}^0 \neq \mathrm{AC}^0[p]$) from composite moduli $2m$ having two distinct prime factors (where $\mathrm{AC}^0[6] \neq \mathrm{NP}$ or even $\mathrm{EXP}^{\mathrm{NP}} \not\subseteq \mathrm{ACC}^0$ pushed the frontier for decades). Chen (2001) proved that arithmetic division closure in $\sharp\mathrm{AC}^0[p, p-1, m]$ holds unconditionally (Theorem 18) and asked in Corollary 21 / Section 7 whether division by $p$ in $\sharp\mathrm{AC}^0[m]$ forces full $\mathrm{MOD}\; (p-1) \in \mathrm{AC}^0[2m]$ (for instance, for $m=1$ and prime $p=7$, forcing $\mathrm{MOD}\; 6 \in \mathrm{AC}^0[2]$, an unconditional contradiction proving $\sharp\mathrm{AC}^0$ is not closed under division by $7$, and for general odd prime $q \mid m$ with $p \nmid 2m$, forcing $\mathrm{MOD}\; (p-1) \in \mathrm{AC}^0[2m]$ instead of only a divisor $q > 1$ of $p-1$).

## Solution Summary (YES — Resolved in [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/chen-tr01-095-div-mod-pminus1/PROOF.md))

**Answer: YES.** For every positive integer $m \ge 1$ and every prime $p \ge 2$, if $\sharp\mathrm{AC}^0[m]$ is closed under division by $p$, then $\mathrm{MOD}\; (p-1) \in \mathrm{AC}^0[2m]$.

- For $p = 2$, $\mathrm{MOD}\; 1 \equiv 1 \in \mathrm{AC}^0 \subseteq \mathrm{AC}^0[2m]$ is immediate.
- For odd prime $p \ge 3$, take a primitive root $b \in \{2,\dots,p-1\}$ modulo $p$ ($b' := b-1 \ge 1$) and form $g(x) := \prod_{i=1}^n (1 + b' x_i) = b^{\sum x_i} \in \sharp\mathrm{AC}^0 \subseteq \sharp\mathrm{AC}^0[m]$ as in Chen's Theorem 20. By closure under division by $p$, $r(x) := g(x) - p \lfloor g(x)/p \rfloor = (b^{\sum x_i} \bmod p) \in \mathrm{DiffAC}^0[m]$ takes values in $\{1, \dots, p-1\}$ and satisfies $r(x) = 1 \iff (p-1) \mid \sum_{i=1}^n x_i$. Applying **Theorem 22** (choose closure of $\mathrm{DiffAC}^0[m]$, whose complete elementary proof via Vandermonde and ordered-trie product decomposition is also included in `PROOF.md`) at the $L+1 = \lfloor \log_2(p-1) \rfloor + 1 = O(1)$ constant powers $k = 2^j$ ($0 \le j \le L$) produces $h_j(x) := \binom{r(x)}{2^j} \in \mathrm{DiffAC}^0[m]$. By **Lucas' Theorem modulo 2**, $h_j(x) \bmod 2$ equals the $j$-th binary bit of $r(x)$, so by **Theorem 5** and **Theorem 9**, all $L+1$ binary bits of $r(x)$ lie in $\mathrm{LowOrdDiffAC}^0[m] \subseteq \mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m]$. Checking $r(x) = 1$ via a constant-fan-in conjunction $\ell_0(x) \land \bigwedge_{j=1}^L \neg \ell_j(x)$ keeps $\mathrm{MOD}\; (p-1)$ in $\mathrm{AC}^0[2m]$.

## Gate 1 Novelty Check Receipt

- **Checked (UTC):** `2026-12-01T17:40:00Z` – `2026-12-02T02:55:00Z`
- **Local directory check:** `ls targets/` shows `0` entries mentioning `chen-tr01-095`, `Hubie Chen`, `DiffAC`, `LowOrd`, or `AMOD`.
- **`.venv/bin/python tools/novelty_grep.py "TR01-095" "Hubie Chen" "DiffAC" "LowOrd" "MOD p" "choose operation"`:** `0` relevant hits across `watch/snapshots/`.
- **`.venv/bin/python tools/isitsolved_watch.py query "Arithmetic Versions of Constant Depth Circuit Complexity Classes"` / `"Arithmetic Constant-Depth Circuit Complexity Classes"`:** `0` matching solved/open entries (`isitsolved_watch` only returned unrelated `rigidity-tensors-disjointness-vol-r1` via keyword overlap).
- **Primary source & published VoR:**
  - `ECCC TR01-095` PDF (`https://eccc.weizmann.ac.il/report/2001/095/`, downloaded to `/tmp/eccc/tr01-095.pdf`, 15 pages, posted Nov/Dec 2001, `0` ECCC revisions) read in full.
  - Published VoR: *Arithmetic Constant-Depth Circuit Complexity Classes*, *MFCS 2003*, LNCS **2747**, `doi:10.1007/978-3-540-45138-9_27` — Springer chapter PDF is paywalled (`link.springer.com` metadata checked).
- **Citation & literature sweep (2001–Dec 2026):**
  - **Crossref** (`10.1007/978-3-540-45138-9_27`): `is-referenced-by-count: 0`.
  - **OpenCitations** (`doi:10.1007/978-3-540-45138-9_27`): `0` citing entries (`[]`).
  - **OpenAlex**: `W117826154` (*ECCC 2001* entry) has `cited_by_count: 0`; `W1581401015` (*MFCS 2003* `10.1007/978-3-540-45138-9_27`) has `cited_by_count: 2`, with `1` indexed citer `W2738243513` (*"Bounded depth arithmetic circuits"*, Allender–Datta 2004 metadata record matching the ICALP 1999 / JCSS 2001 abstract on `#AC^0`/`GapAC^0` without `AMOD`/`DiffAC^0[m]`/`MOD (p-1)`).
  - **Semantic Scholar & arXiv API caveat:** Semantic Scholar API returned `HTTP 429` rate-limiting during queries (`arXiv` API returned `HTTP 403` to automated `export.arxiv.org`), mitigated via OpenAlex, Crossref, OpenCitations, and Google web searches (`"Arithmetic Constant-Depth Circuit Complexity Classes" "MOD" "division"`, `"Bounded-depth arithmetic circuits" "Samir Datta"`, `"TR01-095" "Chen"`, `"Hubie Chen" "Arithmetic Versions of Constant Depth Circuit Complexity Classes"`), all returning `0` prior resolutions of Section 7 Bullet 2.
- **Unsearched scope:** Paywalled Springer *MFCS 2003* VoR PDF (`10.1007/978-3-540-45138-9_27`), unpublished sections of Samir Datta's 2004 Rutgers PhD dissertation, and any unindexed citations behind S2 `HTTP 429`.

## Verification Receipt

- **Script:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/chen-tr01-095-div-mod-pminus1/verify.py) (Suites `0–3`: AST audit + exhaustive primitive-root/Lucas bit extraction mod primes $p \le 47$ and Boolean cubes + Vandermonde signed choose closure + ordered-trie product-gate / sum-gate / Theorem 5 `AMOD` $(l,a)$ checks).
- **Command & output:** Run post-edit via `/usr/bin/time -l env OMP_NUM_THREADS=1 .venv/bin/python -u /Users/kolinhuang/Documents/open-math/targets/chen-tr01-095-div-mod-pminus1/verify.py` -> `ALL VERIFICATION SUITES PASS`.
- **Independent verification & audits:**
  - `.venv/bin/python -u targets/chen-tr01-095-div-mod-pminus1/notes/indep_check_check-2.py` (`388` lines) -> `exit 0`, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED.` (`notes/check-check-2.md`).
  - Prior-art & *MFCS 2003* VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-attack-1.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
