# Check Report: `targets/jacobsen-2611.34501-cutwidth-vi/`

- **Verdict:** **PASS**
- **Primary Source:** `arXiv:2611.34501v1` (`arxiv_1_.tex` §6 `\section{Conclusion}` L695–699; §1–2 definitions L129–136, L271–273; §4 XP setup L525–562)
- **Gate 2 Receipts:** `watch-1` (`#2075`), `watch-5` (`#2076`), `watch-6` (`#2077`) — all PASS (`notes/novelty-gate2-watch-{1,5,6}.md`).

## Checks Performed

1. **Primary-source alignment:** Confirmed `TARGET.md` cites Section 6 (`Conclusion`, `arxiv_1_.tex` L698) and reproduces the open question and cutwidth/vertex-integrity definitions (`arxiv_1_.tex` L129–136, L271–273, L698) verbatim.
2. **Proof review (`PROOF.md`):** Verified Lemmas 1–3 (block composition associativity, peak preservation, pairwise exchange $\kappa(A)\le\kappa(B)$, intermediate value property), Theorem 4 (Chain Interleaving Minimax Theorem), component isomorphism & schedule counting ($M = 2^{O(k^2)}$), epoch cut weight reduction, Lemma 5 (ILP correctness & ordering reconstruction), and Kannan–Lenstra FPT runtime $2^{2^{O(k^2)}} n^{O(1)}$.
3. **Independent exact-arithmetic verifier (`notes/check-check-1.py`):**

```text
$ .venv/bin/python -u targets/jacobsen-2611.34501-cutwidth-vi/notes/check-check-1.py
BLOCK_ALGEBRA_AND_MINIMAX: PASS
CUTWIDTH_VI_ILP_EXACT: 17/17 graphs matched exact brute-force cutwidth
PASS
EXIT:0
AST_FLOATS: []
FLOAT_CALLS: []
```
