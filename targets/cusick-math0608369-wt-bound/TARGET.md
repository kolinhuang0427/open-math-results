---
source: "Thomas W. Cusick, Yuan Li, and Pantelimon Stănică, \"Balanced Symmetric Functions over GF(p)\", arXiv:math/0608369v1 (2006-08-15), Section 6 (\"The Case wt(d) >= 3\"), Conjecture 2 (BalSymm.tex L1436)"
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  arxiv: "math/0608369v1"
  doi: "10.1109/TIT.2007.915920"
  followup_doi: "10.1515/jmc.2009.017"
---

# Target: Disproof of Conjecture 2 in Cusick–Li–Stănică (`arXiv:math/0608369v1`)

## Primary Source & Exact Statement

- **Paper:** Thomas W. Cusick, Yuan Li, and Pantelimon Stănică, *"Balanced Symmetric Functions over $GF(p)$"*, `arXiv:math/0608369v1` (submitted `2006-08-15`, 21 pages; eprint gzip header filename `BalSymm.tex`; **20.3 years old**).
- **Published note:** The shorter 4-page *IEEE Trans. Inform. Theory* **54**(3):1304–1307 (March 2008), `doi:10.1109/TIT.2007.915920` focuses on the $\mathrm{GF}(p)$ bound; the $\mathrm{GF}(2)$ elementary symmetric polynomial results appeared in Cusick–Li–Stănică, *"On a conjecture for balanced symmetric Boolean functions"*, *J. Math. Cryptol.* **3**(4):273–290 (2009), `doi:10.1515/jmc.2009.017`.
- **Section:** Section 6 (*"The Case $wt(d) \ge 3$"*, `BalSymm.tex` L1294–1437), immediately following eq. `(\ref{eq26})` (L1420–1426).
- **Verbatim Conjecture (`BalSymm.tex` L1435–1436):**

> `{\bf Conjecture 2.}  If $n \geq 2(d - 1)$, $d$ is fixed and $wt(d) \geq 6$, then $wt(X(d, n)) - 2^{n-2} <~0$.`

- **Notation in `BalSymm.tex`:**
  - $X(d, n) = \sum_{1 \le i_1 < \dots < i_d \le n} x_{i_1}\cdots x_{i_d}$ over $\mathrm{GF}(2)$ (`BalSymm.tex` L75, L107).
  - $\mathrm{wt}(X(d, n))$ is the Hamming weight of the truth table of $X(d, n)$ on $\mathrm{GF}(2)^n$, satisfying `(\ref{eq10})` (`BalSymm.tex` L884–887):
    $$\mathrm{wt}(X(d, n)) = \sum_{d \preceq i,\, i \le n} C(n, i),$$
    where $C(n, i) = \binom{n}{i}$ and $d \preceq i$ denotes bitwise domination (every `1`-bit in the binary expansion of $d$ is also a `1`-bit in the binary expansion of $i$, matching Lucas's theorem and L1317; note that L649–650 contains an informal prose slip saying "lexicographical order").
  - $\mathrm{wt}(d)$ denotes the binary Hamming weight (number of `1`-bits in the binary expansion of $d$; e.g., L932, L1294, L1301, L1428).
  - Context (`BalSymm.tex` L1420–1433): eq. `(\ref{eq26})` states $\mathrm{wt}(X(d, n)) \ne 2^{n-2}$ for $n \ge 2(d-1)$ (except $d = 2^t + 1, n = 2^{t+1}\ell$). In the surrounding paragraph (L1430–1433), the authors note that for fixed $d$ with $\mathrm{wt}(d) = 3$ the inequality $\mathrm{wt}(X(d, n)) - 2^{n-2} < 0$ holds as $n \to \infty$ and conjecture it holds for all $n \ge 2(d-1)$ whenever $\mathrm{wt}(d) \ge 6$.

## Status

**DISPROVED (`FALSE`)** — see [PROOF.md](PROOF.md) and [verify.py](verify.py).
Counterexamples exist for **both even and odd $d$** (covering both the literal statement and the implicit "`d` odd" reading inherited from `Lemma 13` / `Corollary newcor` / `Lemma 22`):
- **Even, boundary $n = 2(d-1)$:** $d = 1008 = 63 \cdot 2^4$ ($\mathrm{wt}(1008) = 6$), $n = 2014 = 2(d-1)$: $\mathrm{wt}(X(1008, 2014)) > 2^{2012}$ (ratio $\approx 1.040156$).
- **Odd:** $d = 993 = 31 \cdot 2^5 + 1$ ($\mathrm{wt}(993) = 6$), $n = 2015 > 1984 = 2(d-1)$: $\mathrm{wt}(X(993, 2015)) > 2^{2013}$ (ratio $\approx 1.048134$).
- **Infinite families for every $w \ge 6$:** both even $d = (2^w - 1) 2^k$ and odd $d = (2^{w-1} - 1) 2^k + 1$ for all $k \ge w + 4$, at $n = 2d + 2^{k-1} > 2(d - 1)$.

*(Note: This refutes Conjecture 2 — the strict inequality $\mathrm{wt}(X(d, n)) - 2^{n-2} < 0$ — and does not refute Conjecture 1 or eq. `(\ref{eq26})` itself.)*

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Local collision check:** `targets/` (`cusick-1007.1938-cubic-mrs-affine` only — unrelated) and `RESULTS.md` (`cusick-1007.1938-cubic-mrs-affine` only) — clean.
- **`tools/novelty_grep.py`:** `0` lines across `0/201` files for `"0608369"`, `"Balanced Symmetric Functions over GF"`, `"wt(X(d, n))"`, `"wt(X(d,n))"`.
- **`tools/isitsolved_watch.py query`:** `"balanced symmetric"` (`open=2, outclaim=2, problem=1, report=33`), `"elementary symmetric Boolean"` (`outclaim=1, report=10`), `"Cusick"` (`open=3`: Lonely Runner, rotation-symmetric bent, Tu–Deng) — `0` hits on Conjecture 2.
- **Live arXiv (`--no-cache`):** `math/0608369v1` only (`2006-08-15`, no v2/revision); live query `all:"elementary symmetric" AND all:balanced AND (all:Cusick OR all:Stanica)` returned `2` hits (`math/0608369v1` and `1203.1418v2`); `1203.1418.src` scanned in full — `0` mentions of Conjecture 2 or counterexamples.
- **Citations:**
  - `S2 ARXIV:math/0608369`: `paperId=28104215e9a2f7169407040157108975cce1cd07`, `citationCount=37` (citations endpoint returned `HTTP 429` — flagged for Gate 2/3).
  - `OC v2 doi:10.1109/tit.2007.915920`: `35/35` citing DOIs retrieved; all `35/35` titles fetched via CrossRef (polite `mailto` UA, `>=1.65s` pacing), including JATS abstracts for `2021` `jmc-2020-0042` and `2009` `jmc.2009.017`, plus `2026` `10.2139/ssrn.6102547` (dihedral symmetric functions) — `0` hits on Conjecture 2 disproof.
  - `OA` single-work `W2124512394`: `cit=43`, `2026:2` (`filter=cites:` currently `HTTP 429` — flagged for Gate 2/3).
- **Repositories & archives:** Zenodo quoted `0/3`, Figshare `0`, HexagonMath API `0/3`, GitHub `search/repositories` exact `0`, GitHub `search/issues` `"Balanced Symmetric Functions over GF"` `0` (`"math/0608369"`/`"wt(X(d,n))"` matched only unrelated hash/code noise).
- **`search_web`:** Checked `10.1109/TIT.2007.915920`, `10.1515/jmc.2009.017`, `10.1109/tit.2015.2455052`, `10.1109/tit.2011.2145910`, `site:nps.edu`, `site:hexagonmath.org`, and `"1008" "2014" "Cusick"` — `0` prior refutations of Conjecture 2 found.
