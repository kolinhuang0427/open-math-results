---
slug: gupta-1302.5445-thrifty-robust-steiner
source: "Anupam Gupta, Viswanath Nagarajan, and Vijay V. Vazirani (2013), 'Thrifty Algorithms for Multistage Robust Optimization', arXiv:1302.5445v1 (Abstract L252-255, §1 L331-338); IPCO 2013, LNCS 7801:217-228, doi:10.1007/978-3-642-36694-9_19"
status: reported
verdict: resolved
owner: scout-3
updated: 2026-12-31T02:08:30Z
identifiers:
  - arXiv:1302.5445
  - arXiv:1302.5445v1
  - doi:10.1007/978-3-642-36694-9_19
  - multistage-k-robust
  - thrifty-algorithm
  - robust-steiner-tree
---

# Constant-Factor Thrifty Algorithms for Multistage $k$-Robust Steiner Tree/Forest/Min-Cut (`gupta-1302.5445-thrifty-robust-steiner`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1302.5445/multistage-lncs.tex` (`arXiv:1302.5445v1`, submitted 2013-02-21; *IPCO 2013*, `doi:10.1007/978-3-642-36694-9_19`), Abstract L252–255 and §1 L331–338:

> "We show similar thrifty algorithms for multi-stage $k$-robust *Steiner tree*, *Steiner forest*, and *minimum-cut*. For these problems our approximation guarantees are $O(\min\{ T, \log n, \log \lambda_{\max} \})$, where $\lambda_{\max}$ is the maximum inflation over all the stages. We conjecture that these problems also admit $O(1)$-approximate thrifty algorithms."

> "For these problems, the approximation guarantee we can currently prove is no longer a constant, but depends on the number of stages: specifically, the dependence is $O(\min \{T, \log n, \log \lambda_{\max}\})$, where $\lambda_{\max}$ is the maximum inflation factor. While we conjecture this can be improved to a constant, we would like to emphasize that even for $T$ being a constant more than two, previous results and techniques do not imply the existence of a constant-factor approximation algorithm, let alone the existence of a thrifty algorithm."

(Model: in each stage $i = 0, 1, \dots, T$ with inflation $\lambda_i$, the algorithm sees a subset $\Omega_i$ of size $k_i$ containing the eventual demand set $A$, with $k_1 > k_2 > \dots > k_T$, and may buy elements at cost $\lambda_i \cdot c(e)$; *thrifty* means taking actions in at most two stages.)

## Origin Year & Complexity Connection

- **Origin year:** 2013 (`arXiv:1302.5445v1`, *IPCO 2013*, **13.8 years**).
- **Connection:** Approximability of multistage robust combinatorial optimization (even for constant $T \ge 3$, an $O(1)$-approximation is open for multistage $k$-robust Steiner tree/forest/min-cut, contrasting with the tight $O(\log m + \log n)$ set-cover bound).

## Gate 1 Novelty Receipt (`2026-12-30T12:00Z`)

- Dedupe (`targets/`): `0` matches for `1302.5445`, `gupta-1302`, `robust-steiner` (note `cook-1005.2642-thrifty-hypothesis`, `komarath-1301.1425-bitwise-indep-thrifty-bp`, `wehr-1101.2705-nondet-thrifty-bp` are unrelated branching-program "thrifty" papers).
- `tools/novelty_grep.py "1302.5445" "thrifty algorithm"`: `0` lines across `0/1196` files.
- `tools/isitsolved_watch.py query "1302.5445"`: `{}` (`"thrifty"` returns only unrelated `IIS-C-3640` Wehr 2011).
- Semantic Scholar (`ARXIV:1302.5445`): `1/1` (`next: None`, 2015 `K-Adaptability` paper).
- CrossRef (`10.1007/978-3-642-36694-9_19`): `1` cite. `search_web`: confirms open. (OpenAlex `filter=cites:` skipped per `429` budget.)

## Resolution (`2026-12-31`)

**Proved TRUE, constructively and unconditionally.** Deterministic, strongly polynomial-time $O(1)$-approximate thrifty (2-stage) algorithms exist for all three multistage $k$-robust problems (zero dependence on $T$, $n$, or $\lambda_{\max}$, no stage-merging assumption, valid under the full non-nested scenario model):

- **Theorem 1 (Min-Cut):** `< 53`-approx (exact `833/16`), with Day 0 `< 561/16 OPT` and Day `j*` `<= 17 OPT`.
- **Theorem 2 (Unrooted Steiner Tree):** `12`-approx (`8`-approx rooted with `N := {r}`).
- **Theorem 3 (Steiner Forest):** `16(1 + ε)`-approx (e.g., `17`-approx for `ε = 1/16`) via a strongly polynomial `O((m log m)/ε)` guess grid.

Verification & review receipts:
- Proof & deterministic verifier: `PROOF.md`, `verify.py` (strict zero-float/zero-`/` AST, `RC=0`, `ALL_CHECKS_PASSED`).
- Independent probe: `notes/audit5_probe_gupta.py` (`RC=0`).
- Blind Pro audit: `AUDIT.md` — **`PASS`** (`#677`).
- Independent Gate 3 novelty check: `notes/novelty-g3-watch-2-20261231.md` — **`G3_PASS`** (`0` OA `2025–2026` citations on both `1302.5445` and *IPCO 2013* `LNCS 7801:217-228`; predecessor `0912.1045` has `2` `2026` OA citers queued for `04:40Z` re-check). Reported in `RESULTS.md`.
