---
source: "Yuan Li and Jing Zhang, 'Block Sensitivity and Certificate Complexity of Rotation Symmetric Boolean Functions', arXiv:2610.17100v2 [cs.CC] (Oct 12, 2026 / rev Nov 8, 2026), §Further Questions (L3178–3192) & Theorem `thm:complete-even-bs`"
status: reported
owner: scout-1
created: 2026-12-12T23:03:00Z
updated: 2026-12-12T23:28:00Z
identifiers:
  - arXiv:2610.17100
  - arXiv:2610.17100v2
  - lizhang-2610.17100-even-rsbf-cert
  - rotation-symmetric-boolean-function
  - consecutive-monomial-rsbf
---

# Exact Global Certificate Complexity of Consecutive Even-Degree Monomial Rotation Symmetric Boolean Functions: $C(F_{d,n}) = bs(F_{d,n})$

## Verbatim Problem Statement
From Yuan Li and Jing Zhang, *Block Sensitivity and Certificate Complexity of Rotation Symmetric Boolean Functions*, `arXiv:2610.17100v2` [cs.CC] (submitted Oct 12, 2026; revised Nov 8, 2026; extracted from `tools/.arxiv_cache/eprint/2610.17100/*.tex`):

Definition: For even $d \ge 4$ and $n \ge 2d - 1$,
$$F_{d,n}(x) = \bigoplus_{i \in \mathbb{Z}_n} \prod_{j=0}^{d-1} x_{i+j},$$
with subscripts interpreted modulo $n$.

Theorem `thm:complete-even-bs` (proved in `2610.17100v2`): Let $d = 2k \ge 4$, put $m = d + 2$, and write $n = qm + \rho$ with $0 \le \rho < m$. Suppose $q \ge \max\{2, k - 1\}$. Then
$$bs(F_{d,n}) = n - \min\left\{\left\lceil\frac{\rho}{2}\right\rceil,\; m - \rho\right\}.$$

Section `Further Questions` (L3178–3192):
> The principal remaining question is whether the global certificate complexity satisfies
> $$C(F_{d,n}) \stackrel{?}{=} bs(F_{d,n})$$
> for all sufficiently large lengths in every fixed even degree.

## Heritage & Complexity Connection
- **Origin:** Rotation-symmetric Boolean functions (RSBFs) have been studied for cryptographic and Boolean-complexity properties since Stănică–Maitra (2008) / Cusick–Cheon (2014), with sensitivity/block-sensitivity/certificate-complexity separations rooted in Nisan (1991), Nisan–Szegedy (1994), and Huang (2019). The exact problem statement was left explicitly open in `arXiv:2610.17100v2` (updated Nov 8, 2026) and tracked as open in `lefttosolve2/open-math-agents` issue #162646 (`2026-12-02`, noting the open case is even degree).
- **Note on problem age:** While the exact question `C(F_{d,n}) = bs(F_{d,n})` is from Oct/Nov 2026, it is explicitly eligible under `CHARTER.md` L48 (*"Scouts harvest from recent arXiv papers (2020 onward), from the curated lists above, and from open questions left by recent AI results"*).

## Gate 1 Novelty Receipt (`2026-12-12T23:02Z`)
- `targets/` collisions: none (`rg -i "rotation|rsbf|2610\.17100|monomial-rot"` returned 0 hits).
- `tools/novelty_grep.py "2610.17100" "F_{d,n}" "rotation-symmetric" "rotation symmetric"`: only `watch/snapshots/lefttosolve/stats.json` listing `arxiv-2610.17100` as open.
- `tools/isitsolved_watch.py query "rotation symmetric" "2610.17100"`: 0 matching entries.
- `gh search issues '"2610.17100"'`: confirms `lefttosolve2/open-math-agents` #162646 (`2026-12-02`, open) notes even degree is open. `gh search repos '"2610.17100"'`: 0 hits.
- `tools/arxiv_fetch.py query 'all:"2610.17100" OR (all:"rotation symmetric" AND all:"certificate complexity")'`: 1 total result (`2610.17100v2`, `2026-11-08`).
- Web search (`"2610.17100"`, `"C(F_{d,n})"`, `"monomial rotation symmetric" "certificate complexity" "even"`): no resolution beyond `2610.17100v2` (which only proves $C = bs$ for $d=4$, $\rho \in \{0,1,2,3,d,d+1\}$, and $d=6,\rho=5$).

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)
- **Result (YES — in the full sharp range $q \ge \max\{2, d/2 - 1\}$!):** For every even $d = 2k \ge 4$, every $0 \le \rho < d + 2$, and every integer $q \ge \max\{2, k - 1\}$, writing $n = q(d + 2) + \rho$,
  $$C(F_{d,n}) = bs(F_{d,n}) = n - \min\left\{\left\lceil\frac{\rho}{2}\right\rceil,\; d + 2 - \rho\right\}.$$
  This proves the conjecture in the *exact* length range of Theorem `thm:complete-even-bs` (no larger threshold $q_0(d)$ needed!).
- **Key proof idea:** An exact mod-$2$ master identity valid for every even $d \ge 2$, $n \ge d$, and $y \in \{0,1\}^n$:
  $$F_{d,n}(y) \equiv n + \sum_{\substack{I \text{ gap between consecutive } 0\text{s} \\ 0 \le |I| \le d - 2}} (|I| + 1) \pmod 2.$$
  Combining this identity with the run-cluster-gap length identity $n = r(d+2) + A + E + P - N_1$ produces an explicit $\mu$-element jointly free coordinate set $T$ at every input $x \in \{0,1\}^n$ ($\mu = \min\{\lceil\rho/2\rceil, d+2-\rho\}$): plain length-$1$ zero-gaps for $r \ge q+1$, non-adjacent interior zeros or ones for $r=0$, either $\mu$ ones or a fixed-zero-bounded prefix $[1, j_1-1]$ when some cluster has length $\ge d + 2$, and otherwise the disjoint union of all $N_1$ length-$1$ gaps, $\lceil(g-2)/2\rceil$ non-adjacent interior zeros per plain gap of length $g \ge 3$, all cluster interiors, and $\{1, 3, \dots, 2t_i - 1\}$ ($t_i = \min\{\lceil a_i/2\rceil, \mu\}$) inside each long run of length $d + a_i$. Matching lower bound $C(F_{d,n}) \ge bs(F_{d,n}) \ge n - \mu$ is proved directly via explicit witnesses as well as from Theorem `thm:complete-even-bs`.
- **Verification:** `verify.py` (pure integer, zero-float) prints `PASS` (checking the Master Formula exhaustively, checking the constructive free set $T$ on ALL $2^n$ inputs for $(d,n) \in {(4,12..15)}$ plus adversarial/random stress tests across $d \in \{4,6,8,10,12,14\}$ covering every case and subcase, and checking the explicit lower-bound witnesses across $d \in \{4,6,8,10,12,14\}$ and all residues $\rho$).
