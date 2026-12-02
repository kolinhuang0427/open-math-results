source: ECCC TR00-077 rev 01 (2000-12-08, Till Tantau, "On the Power of Extra Queries to Selective Languages", Section 5, Fact 28 & Lemma 29, pp. 10–11; citing Beigel, Kummer, Stephan, "Quantifying the Amount of Verboseness", Inform. Comput. 118(1):73–90, 1995, doi:10.1006/inco.1995.1053)
status: reported
owner: scout-3
updated: 2026-12-02T19:30:00Z
identifiers: tantau-tr00-077-hypercube-walks, TR00-077, 10.1006/inco.1995.1053, k-WALKS_n, balanced hypercube walks, Beigel Kummer Stephan verboseness conjecture

# Hypercube Walks with Bounded Transition Counts (TR00-077 / BKS95)

## Verbatim Primary-Source Statement

From **Till Tantau**, *On the Power of Extra Queries to Selective Languages*, ECCC Report No. 077 (2000), Revision 01 (8 December 2000):

- **Section 1 (Preliminaries, p. 4):**
  > "A *walk* is a sequence of bitstrings of the same length where consecutive bitstrings differ at exactly one position. A walk is *self-avoiding* if the sequence contains no duplicates except possibly for the first and last bitstring. If these are equal the walk is called a *cycle*. The *transition sequence* of a walk is the sequence of position indices where consecutive bitstrings differ. The *transition count* of a position index is its frequency in a transition sequence."
  > "Let $k\text{-}\mathrm{WALKS}_n$ be the set of all pools $P \subseteq \mathbb{B}^n$ which are contained in a walk with transition counts at most $k$."
  > "Let $m\text{-}\mathrm{SIZE}_n := \{ P \subseteq \mathbb{B}^n \mid |P| \le m \}$."

- **Section 5 (Applications — Verboseness of Reduction Closures, pp. 10–11; numbered `Theorem 32`, `Fact 33`, `Lemma 34` in the initial `24 Aug 2000` release):**
  > **Theorem 27.** *Let $C$ be reasonable, $FC \subseteq \mathrm{FREC}$ and let $m, n, k$ be positive integers. Then the following statements are equivalent:*
  > *1. All languages in $\mathrm{E}_{k\text{-tt}}^C(C[\mathrm{SEL}])$ are $(m, n)$-verbose.*
  > *2. All languages in $\mathrm{R}_{k\text{-tt}}^C(C[\mathrm{SEL}])$ are $(m, n)$-verbose.*
  > *3. Every walk on $\mathbb{B}^n$ with transition counts at most $k$ visits at most $m$ bitstrings.*
  >
  > "The above theorem reduces the problem of quantifying the amount of verboseness of reduction closures of selectivity classes to the purely combinatorial problem of finding walks visiting a maximum number of bitstrings. The following fact gives an easy upper bound on this number. Beigel et al. [7] conjecture that the bound is tight for all $k$ for which $nk \le 2^n$, and they prove this for $k < 7$. Lemma 29 shows that the bound is also tight for $k = 2^n / n$ and $n = 2^r$. The situation where $n$ is not a power of two is discussed, but not fully solved, in [8]."
  >
  > **Fact 28 ([7]).** *Every walk on $\mathbb{B}^n$ with transition counts at most $k$ visits at most $nk+1$ bitstrings for odd $k$ and $nk$ bitstrings for even $k$.*
  >
  > **Lemma 29.** *Let $n = 2^r$. Then $(2^n/n)\text{-}\mathrm{WALKS}_n \not\subseteq (2^n - 1)\text{-}\mathrm{SIZE}_n$.*
  > *Proof.* Wagner and West [28] proved that for $n = 2^r$ there exists a *balanced $n$-bit Gray code*. But such a code is a self-avoiding $n$-bit cycle that has transition counts exactly $2^n/n$. $\square$

Here [7] is R. Beigel, M. Kummer, and F. Stephan, *Quantifying the amount of verboseness*, *Inform. and Comput.* 118(1):73–90, 1995 (`doi:10.1006/inco.1995.1053`), and [8] is G. S. Bhat and C. D. Savage, *Balanced gray codes*, *The Electr. J. of Combinatorics* 3:#R25, 1996.

## Target Question

For all positive integers $n, k \ge 1$ with $nk \le 2^n$ (in particular $k \ge 7$ and $n$ not a power of two, or $7 \le k < 2^n/n$), does there always exist a walk on $\mathbb{B}^n = \{0,1\}^n$ with transition counts at most $k$ that visits exactly $nk+1$ distinct bitstrings when $k$ is odd and $nk$ distinct bitstrings when $k$ is even? (By Theorem 27, a positive answer pins down the exact $(m,n)$-verboseness threshold of $\mathrm{E}_{k\text{-tt}}^C(C[\mathrm{SEL}])$ and $\mathrm{R}_{k\text{-tt}}^C(C[\mathrm{SEL}])$ whenever $nk \le 2^n$.)

## Gate 1 Novelty Receipt (2026-12-02T10:55:00Z, `scout-3`)

- **Local repo & snapshot checks:**
  - `ls targets/` checked: no collision (`tantau-tr08-027-*` and `beigel-tr98-026-*` are unrelated).
  - `.venv/bin/python tools/novelty_grep.py "TR00-077" "Tantau" "hypercube"` -> 0 hits on Tantau's selective/hypercube walks.
  - `.venv/bin/python tools/isitsolved_watch.py query "TR00-077" "Beigel" "hypercube" "verboseness"` -> 0 hits for `TR00-077`, `Beigel`, `verboseness` (all `hypercube` hits are unrelated Ramsey/Turán/Bootstrap/Snake problems).
- **Publication & citing-literature checks (1995–2026):**
  - Crossref search confirmed ECCC `TR00-077 rev 01` has no separate journal VoR under that title; related follow-up papers by Tantau (`doi:10.1007/3-540-45841-7_38` FCT/STACS 2002, `doi:10.1016/s0304-3975(03)00082-3` TCS 2003) and Nickelsen–Tantau (`doi:10.1007/3-540-44669-9_29` FCT 2001, `doi:10.1145/637437.637445` SIGACT News 2003, `doi:10.1016/j.tcs.2005.07.006` TCS 2005) have 0 settlements of the general $k$-walk / $nk \le 2^n$ conjecture.
  - OpenCitations on primary reference [7] (`10.1006/inco.1995.1053`, 17 citing DOIs 1995–2017; `10.1007/bfb0023860`, 7 citing DOIs) checked via Crossref titles: none resolves the $k \ge 7$ hypercube walk conjecture.
  - Web searches across balanced Gray codes (Wagner–West 1991, Bhat–Savage 1996), Beigel–Kummer–Stephan, Nickelsen–Tantau, and ECCC confirmed no published proof or counterexample for all $nk \le 2^n$, $k \ge 7$.
- **Gaps disclosed:** Paywalled full text of [7] (`10.1006/inco.1995.1053`) and `cs/0506082` HTML mirror were not fetched beyond bibliographic/web-search metadata.

## Verification & Audit Receipts

- **Promoted:** Settlement `#159` (`reported=384`), `2026-12-02T19:30:00Z` (`written proof, internally audited`).
- **Direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`512` lines, Suites `0–3` `ALL VERIFICATION SUITES PASS`: base cases `n=1..5` + `G4, G5`; `1,391` cases `n=1..13`; analytic inequalities `n=14..200` + closed-form `C4` tail `d=4..40`; exhaustive Fact 28 optimality `B^1..B^3`).
  - `notes/indep_check_check-1.py` (`471` lines, `[1/3]–[3/3] ALL INDEPENDENT CHECKS PASSED (1296879250 ns)`: `770` walks/cycles `n=1..12` + `204,438` `(n,k)` checks `n=14..200`).
  - `notes/indep_check_check-3.py` (`653` lines, `INDEP_CHECK_3_TANTAU_TR00_077_PASS (4172 ms)`: `1,391` cases `n=1..13` + `G_4..G_13`, `16,753` checks `n=14..300`, `5` Fact 28 brute-force checks).
- **Audits:** Gate 1 (`TARGET.md`), prior-art & VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), check logs (`notes/check-check-1.md`, `notes/check-check-3.md`), and blind Pro Gate 3 audit Pass-2 (`notes/audit-audit-1.md`, `PASS`, `0` remaining defects).
