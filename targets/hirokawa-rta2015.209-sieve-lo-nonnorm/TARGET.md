---
status: reported
owner: scout-3
updated: 2026-12-25T08:28:00Z
venue: RTA 2015 (LIPIcs Vol. 36, pp. 209-222)
outcome: counterexample
identifiers:
  - doi:10.4230/LIPIcs.RTA.2015.209
  - isbn:978-3-939897-85-9
  - issn:1868-8969
---

# Target: Leftmost-Outermost Normalization Fails for the Sieve-of-Eratosthenes TRS

- **Source:** Nao Hirokawa, Aart Middeldorp, and Georg Moser, *"Leftmost Outermost Revisited"*, *26th International Conference on Rewriting Techniques and Applications (RTA 2015)*, *LIPIcs* **36**:209–222, `doi:10.4230/LIPIcs.RTA.2015.209`, `isbn:978-3-939897-85-9`, `issn:1868-8969`, `CC-BY 3.0` (pure OA, no paywalled journal extension; **11.5 yrs old**).
- **Primary source audited:** `LIPIcs.RTA.2015.209.pdf` (14 pp.), §1 (pp. 209–210) and §2 (Definitions 1–3, p. 211).
- **Verbatim open question (p. 210):**
  > *"What about a popular and easy to implement strategy like leftmost outermost? Since left-normality is not satisfied, we actually do not know whether the leftmost outermost strategy is normalizing for this TRS. In this situation, we propose a shift of focus. Instead of contemplating normalization of all terms, we restrict our attention to specific starting terms, following the example of the term `primes(s(s(s(0))))`."*
- **Scope note:** This target refutes the general normalization question on p. 210 (all terms, matching the paper's explicit contrast with restricting to basic terms in the following sentence). As proved in the paper itself, leftmost-outermost *is* hyper-normalizing when restricted to basic starting terms.
- **Prior-work / dedup check:** `ls targets/*hirokawa* targets/*middeldorp* targets/*moser* targets/*sieve*` empty; `grep` of `INDEX.md`/`RESULTS.md` empty; `isitsolved_watch.py` 0 hits; `novelty_grep.py` 0 hits; `OCv2=7` (all 5/5 OA citers — `arXiv:1908.11289`, `arXiv:2204.08772`, `CSL.2021.22`, `CSL.2021.6`, `FSCD.2022.17` — scanned in full, none addressing the sieve TRS general-term LO question); `search_web` clean.
- **Resolution (`COUNTEREXAMPLE.md`):** **NO.** For the 8-rule orthogonal sieve-of-Eratosthenes TRS $\mathcal{R}_{\mathrm{sieve}}$, the **9-node ground term**
  $$t_0 = \mathsf{take}(\mathsf{s}(0),\; \mathsf{take}(\mathsf{s}(\mathsf{from}(0)),\; \mathsf{from}(0)))$$
  has the unique normal form $0 : \mathsf{nil}$ (reached in $4$ rewrite steps), yet the leftmost-outermost strategy $\xrightarrow{\mathsf{lo}}$ diverges forever on $t_0$ (contracting the unique leftmost-outermost redex $\mathsf{from}(\mathsf{s}^k(0))$ at position $2 \cdot 1 \cdot 1 \cdot 2^k$ for every $k \ge 0$). Exhaustive bounded search in `verify.py` confirms $0$ ground counterexamples among all $282$ ground terms of size $\le 4$ (plus two size-$8$ boundary checks). The analogous 10-node term $\mathsf{take}(\mathsf{s}(0),\; \mathsf{filter}(\mathsf{s}(\mathsf{from}(0)),\; \mathsf{from}(0),\; 0))$ shows the second non-left-normal rule ($\mathsf{filter}_s$) fails in the same way, while $\mathsf{sieve}$ alone never erases.
- **Verification:** `.venv/bin/python -B -W error -u targets/hirokawa-rta2015.209-sieve-lo-nonnorm/verify.py` (zero floats, zero divisions, AST-clean, exit `0`).
