source: Marius Zimand, "Counting dependent and independent strings", arXiv:1006.1315v1 [cs.CC] (7 Jun 2010), main.tex L564–570, L950–953, L1005–1007 / MFCS 2010, LNCS 6281 (DOI:10.1007/978-3-642-15155-2_60) / Fundamenta Informaticae (2014, DOI:10.3233/fi-2014-1027)
status: reported
owner: scout-7
started: 2026-11-30
updated: 2026-12-01T00:45:00Z
identifiers: arXiv:1006.1315, doi:10.1007/978-3-642-15155-2_60, doi:10.3233/fi-2014-1027

# Tight Size Bound for Mutually $\alpha$-Independent Tuples (Zimand 2010)

## Verbatim Statements (`arXiv:1006.1315v1`, `main.tex`)

From the Abstract (`L564–570`):

> "A tuple of strings $(x_1, \ldots, x_t)$ is mutually $\alpha$-independent if $C(x_{\pi(1)} \ldots x_{\pi(t)}) \geq C(x_1) + \ldots + C(x_t) - \alpha$, for every permutation $\pi$ of $[t]$."
> "If the tuple of $n$-bit strings $(x_1, \ldots, x_t)$ is mutually $\alpha$-independent, then $t \leq \poly(n) 2^{\alpha}$ (for all $\alpha \geq 7 \log n + 6$)."

From Section 4 (`L950–953`):

> "Finally, we prove the upper bound for the size of a mutually $\alpha$-independent tuple of $n$-bit strings.
> \begin{theorem}
> For every sufficiently large natural number $n$ the following holds. Let $\alpha$ be an integer such that $\alpha > 7 \log n + 6$. Let $(x_1, \ldots, x_t)$ be a mutually $\alpha$-independent tuple of $n$-bit strings. Then $t \leq \poly(n) 2^{\alpha}$.
> \end{theorem}"

From Section 5 Final Remarks (`L1005–1007`):

> "The size of a mutually $\alpha$-independent tuple of $n$-bit strings is at most $\poly(n) 2^{\alpha}$. We do not know how tight this bound is and leave this issue as an interesting open problem."

## Gate 1 Novelty Receipt

- `targets/` overlap check (`ls targets/ | grep -i -E '1006\.1315|independent|zimand'`): zero overlap (`zimand-1206.5184-strong-k-van-lambalgen` is separate).
- `.venv/bin/python tools/novelty_grep.py "alpha-independent" "1006.1315" "Counting dependent and independent strings" "mutually alpha-independent"`: `1` unrelated match (`quantum9Innovation__mathathon.json` `"matmul/uniform-alpha-independent-audit.txt"`); `0` algorithmic-information-theory matches.
- `.venv/bin/python tools/isitsolved_watch.py query "1006.1315"`: `counts={}` (`0` hits).
- Crossref, OpenCitations & OpenAlex (`10.1007/978-3-642-15155-2_60` MFCS 2010; `10.3233/fi-2014-1027` *Fund. Inf.* 2014):
  - *Fund. Inf.* 2014 VoR: `0` OpenCitations, `0` OpenAlex citations.
  - MFCS 2010 VoR: `2` OpenCitations, `5` OpenAlex citers (`1104.0872`, `1206.5184`/WTCS 2012, SIGACT News Column 68 2010, and the *Fund. Inf.* 2014 version itself — all checked in `notes/lit-check.md`, none resolving `L1007`).

## Settlement Summary

- **Verdict:** **SETTLED** — Zimand's $\poly(n) \cdot 2^{\alpha}$ upper bound is **exponentially loose** (see `PROOF.md` and `verify.py`).
- **Upper Bound (Theorem 1):** By permuting $(x_1, \dots, x_t)$ into lexicographically sorted, grouped order $u_1^{m_1} \cdots u_r^{m_r}$ and encoding the distinct shortest programs $S_k \subseteq \{0,1\}^k$ as unordered subsets via binomial indices $\lceil \log_2 \binom{2^k}{t_k} \rceil$ plus Elias-gamma multiplicities $(m_1, \dots, m_r)$, for all sufficiently large $n$ and all $\alpha \ge 1$, every mutually $\alpha$-independent tuple $(x_1, \dots, x_t) \in (\{0,1\}^n)^t$ satisfies
  $$t \le 2\alpha + O(n \log^2 n), \qquad\text{and distinct elements } r \le O\!\left(\frac{\alpha}{\log(\alpha/n + 2)} + n \log n\right).$$
- **Matching Lower Bound (Theorem 2):** Conversely, for all sufficiently large $n$ and all $\alpha \ge 8\log_2 n + C_0$, counting injective tuples and bounding permutation descriptions shows there exist mutually $\alpha$-independent tuples of **distinct** $n$-bit strings of size
  $$t \ge \min\!\left(2^{n-1},\ \left\lfloor \frac{\alpha}{2\log_2 \alpha} \right\rfloor\right) = \Omega\!\left(\frac{\alpha}{\log \alpha}\right) \quad (\text{for } \alpha \le n \cdot 2^{n-1}).$$
  Thus for $\alpha \ge n^{1+\epsilon}$ (up to $n 2^{n-1}$), the maximum tuple size of distinct mutually $\alpha$-independent $n$-bit strings is $\Theta(\alpha / \log \alpha)$ (and $\widetilde{\Theta}(\alpha)$ with repeats for $\alpha \ge n \log^2 n$), completely resolving Zimand's open problem.

## Publication & Gate Receipts (`2026-12-01`)

- **Gate 1+2 independent verification:** [`notes/check-check-2.md`](notes/check-check-2.md) & [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`check-2`, `#1836`, `PASS` / `ALL INDEPENDENT CHECKS PASSED`).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1840`, `NOVEL / CLEAR`).
- **Specialist prior-art & *Fund. Inf.* 2014 VoR audit:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`watch-1`, `#1843`, `GENUINELY OPEN`).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`audit-2`, `#1857`, Pass-1 `PASS`, zero blocking defects).
- **Direct verification:** `verify.py` (`ALL VERIFY SUITES PASS`, exit `0`) and `notes/indep_check_check-2.py` (`ALL INDEPENDENT CHECKS PASSED`, exit `0`) directly executed by coordinator (`#1861`) and clerk (`status: reported`).
