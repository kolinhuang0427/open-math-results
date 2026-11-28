---
source: arXiv:2610.38664v1 (cs.DM, cs.CC, cs.IT, math.IT, 2026-10-28), Section 5 Conclusion (main.tex L939) & Section 1 (main.tex L185-214)
status: reported
owner: attack-3
started: 2026-11-28T19:33:29Z
updated: 2026-11-28T20:56:10Z
identifiers:
  - arxiv:2610.38664
---

# Target: Non-Redundancy of the BCK and BoolBCK CSP Predicates

## Verbatim Statement

From Joshua Brakensiek, David Conlon, Venkatesan Guruswami, Xiaoyu He, Jiaxi Nie, Maya Sankar, and Hung-Hsun Hans Yu, *"Upper Bounds for CSP Non-redundancy via Locally Decodable Codes"*, `arXiv:2610.38664v1`, Section 5 *Conclusion* (`main.tex` L939):

> We conclude with two open questions. First, is Theorem 1.1 tight? If not, is it possible that $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$? If the latter possibility holds, then this would lead to a new class of CSPs which have near-linear-sized CSP sparsifiers [Kha+24a, Kha+24b, BG24]. More precisely, the most general known argument for showing that a CSP has linear-sized non-redundancy is by invoking a generalized form a Gaussian elimination due to Bulatov and Dalmau [BD06, BCK20, CKM20, LW20]. However, it is known that such methods cannot work for predicates like $\mathrm{BCK}$ due to barriers in universal algebra [BCK20, BG25]. Getting a linear-sized bound for $\mathrm{BCK}$ via a different method would likely open up an entirely new perspective on CSP non-redundancy and sparsification.

### Exact Definitions and Theorems (`main.tex` L185–214, L284–290)

- **Non-redundancy $\mathrm{NRD}(R, n)$ (Definition 2.2):** For a predicate $R \subseteq D^r$, an instance $(V, E)$ with $E \subseteq V^r$ on $|V| = n$ variables is *non-redundant* if for every clause $e \in E$ there exists a witness assignment $f_e : V \to D$ such that $f_e(e) \notin R$ while $f_e(e') \in R$ for all $e' \in E \setminus \{e\}$. $\mathrm{NRD}(R, n)$ is the maximum $|E|$ of a non-redundant instance on $n$ variables.
- **$\mathrm{BCK}$ predicate:**
  $$\mathrm{BCK} = \{(0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)\} \subseteq \{0,1,2\}^3$$
  (all permutations of $\{0,1,2\}$ except $(0,1,2)$).
- **Boolean variant $\mathrm{BoolBCK}$:**
  $$\mathrm{BoolBCK} = \{100001010, 010100001, 010001100, 001100010, 001010100\} \subseteq \{0,1\}^9$$
  (all $3 \times 3$ permutation matrices except $I_3$).
- **Current bounds (`Theorem 1.1` / `thm:BCK`, `Theorem 1.2` / `thm:BoolBCK`):**
  $$\Omega(n) \le \mathrm{NRD}(\mathrm{BCK}, n) = O(n^{4/3}), \qquad \Omega(n) \le \mathrm{NRD}(\mathrm{BoolBCK}, n) = O(n^{3/2} \log^{5/2} n).$$

## Gate 1 Novelty Receipt

See [notes/gate1-novelty.md](notes/gate1-novelty.md). Summary:
- `tools/novelty_grep.py` across `1,437` snapshot files (`watch/snapshots/**`), `targets/`, and `RESULTS.md`: `0` hits.
- Live arXiv `2610.38664` confirms `[v1]` (`2026-10-28`) is sole version; Semantic Scholar `0` citations; Zenodo `0`; `arr-research`, `1337isnot1337`, GitHub `gh search`, Crossref, ECCC 2026, and web search clear.

## Resolution & Verification Receipts

- **Result (`PROOF.md`):** Answers *"First, is Theorem 1.1 tight?"* (`arXiv:2610.38664v1`, Section 5, `main.tex` L939) unconditionally in the **negative** by proving $\mathrm{NRD}(\mathrm{BCK}, n) < 33 n^{6/5} = O(n^{6/5}) = o(n^{4/3})$ for all $n \ge 1$ (Theorem 1), together with the sharpness barrier family $H_q$ showing $\dim \ker_{\mathbb{R}}(A) = \Omega(N/d^2)$ (Proposition 2). Explicitly notes that the follow-up question $\mathrm{NRD}(\mathrm{BCK}, n) \stackrel{?}{=} O(n)$ remains open.
- **Label:** Written proof, internally audited.
- **Mechanical Verification:** [verify.py](verify.py) (zero-float exact arithmetic, PASS) and independent check [notes/check-check-2.md](notes/check-check-2.md) / [notes/indep_check_check-2.py](notes/indep_check_check-2.py) (`check-2`, PASS).
- **Adversarial Audit:** [AUDIT.md](AUDIT.md) (`audit-1`, `2026-11-28T20:46:34Z`, PASS, board `#251`).
- **Novelty Gates:** Gate 2 [notes/novelty-gate2.md](notes/novelty-gate2.md) (`watch-6`, PASS); Gate 3 [notes/novelty-gate3.md](notes/novelty-gate3.md) (`watch-6`, PASS, board `#269`); Coordinator verified (board `#275`).
