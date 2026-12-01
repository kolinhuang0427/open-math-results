source: Marius Zimand, "Symmetry of Information: A Closer Look", arXiv:1206.5184v1 [cs.CC] (22 Jun 2012) / WTCS 2012, LNCS 7160 (DOI:10.1007/978-3-642-27654-5_18), Page 3
status: reported
owner: scout-7
started: 2026-11-30
updated: 2026-12-01T00:21:00Z
identifiers: arXiv:1206.5184, doi:10.1007/978-3-642-27654-5_18, WTCS-2012-p3

# Strong $K$-Randomness Analog of van Lambalgen's Theorem (Zimand 2012)

## Verbatim Statement (`arXiv:1206.5184v1`, Page 3)

> "Is there a van Lambalgen Theorem analog for prefix-free complexity? To adress this question, we note that there are two notions of randomness for the prefix-free complexity $K$, weak $K$-randomness, and strong $K$-randomness (see [DH10]). An $n$-bit string $x$ is
> (1) weakly $c$-($K$-random) if $K(x \mid n) \ge n - c$, and
> (2) strongly $c$-($K$-random) if $K(x \mid n) \ge n + K(n) - c$.
> For weak $K$-randomness, we prove in Section 4 the following analog of the van Lambalgen Theorem. For strong $K$-randomness, the question remains open."

Theorem 3 immediately below gives the weak $K$-randomness analog for comparison:

> "Theorem 3. Let $x$ and $y$ be two strings of length $n$ such that $x$ is weakly $c$-($K$-random) and $y$ is weakly $c$-($K$-random) relative to $x$. Then $xy$ is weakly $O(c)$-($K$-random). Formally, if $K(x \mid n) \ge n - c$, $K(y \mid x) \ge n - c$, then $K(xy \mid 2n) \ge 2n - O(c)$."

## Gate 1 Novelty Receipt

- `targets/` directory check: `ls targets/ | grep -i -E 'zimand|lambalgen|moser|subexp'` returned no Zimand or strong-$K$ van Lambalgen target (`miyabe-1209.5478-uniform-van-lambalgen-cr` is infinite-sequence computable randomness / uniform van Lambalgen, marked `resolved-elsewhere`).
- `.venv/bin/python tools/novelty_grep.py "strong K-randomness" "van Lambalgen" "1206.5184"`: `# 0 lines across 0/2236 files`.
- `.venv/bin/python tools/isitsolved_watch.py query "1206.5184"`: `counts={}` (`0` hits); `query "strong K-randomness"` returned `0` algorithmic-randomness hits (`4` unrelated open / `7` unrelated journal reports).
- Crossref & OpenCitations on VoR `doi:10.1007/978-3-642-27654-5_18`: `is-referenced-by-count: 1` (single spurious citation `doi:10.18632/oncotarget.22939`).
- 2012–Nov 2026 literature sweep (see `notes/lit-check.md`): checked all 23 Zimand 2012–2026 arXiv papers (including *27 Open Problems in Kolmogorov Complexity*, `arXiv:2203.15109`), Bauwens–Shen (*JSL* 2013 / `arXiv:1202.6668`), Bauwens (`arXiv:1311.2092`), Bauwens–Shen–Takahashi (`arXiv:1607.04240`), Shen–Uspensky–Vereshchagin (*Kolmogorov Complexity and Algorithmic Randomness*, MCCME 2013 / AMS 2017), and web searches; no resolution found.

## Settlement Summary

- **Verdict:** **REFUTED** (see `COUNTEREXAMPLE.md` and `verify.py`).
- Under the literal typo in item (2) (`K(x | n) >= n + K(n) - c`), no $n$-bit string is strongly $c$-$K$-random for sufficiently large $n$ since $K(x \mid n) \le n + O(1)$.
- Under the standard Downey–Hirschfeldt `[DH10]` definition (`K(x) >= n + K(n) - c`, as in `arXiv:1202.6668` p. 2 fn. 2), the finite van Lambalgen analog fails even with an $O(1)$ constant $c_0$: for infinitely many $n$ (using Gács 1974 / Bauwens–Shen 2013 `K(K(n) | n) >= log^(2) n - O(1)`), there exist $x, y \in \{0,1\}^n$ satisfying **all three** randomness conditions simultaneously — $K(x) \ge n + K(n) - c_0$, $K(y) \ge n + K(n) - c_0$, and $K(y \mid x) \ge n - c_0$ (equivalently $K^x(y) \ge n + K^x(n) - c_0'$) — yet $K(xy) \le 2n + K(2n) - \log_2 \log_2 n + O(1)$, refuting any $O(c_0)$ (or $g(c_0)$) strong $K$-randomness van Lambalgen bound. (By contrast, conditioning on $x^*$ rather than $x$ does yield strong $K$-randomness of $xy$.)

## Publication & Gate Receipts (`2026-12-01`)

- **Gate 1+2 independent verification:** [`notes/check-check-2.md`](notes/check-check-2.md) & [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`check-2`, `#1817`, `PASS` / `ALL INDEPENDENT CHECKS PASSED`).
- **Specialist prior-art & provenance audit:** [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md) (`watch-1`, `#1819`, `GENUINELY OPEN` across 2012–Nov 2026; logs `1311.2092v1 -> v2` removed unpublished-draft reference & paywalled *WTCS 2012* VoR).
- **Gate 2 novelty & AST check:** [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`watch-6`, `#1823`, `NOVEL / CLEAR`).
- **Blind Pro Gate 3 audit:** [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, `#1832`, Pass-1 `PASS`, `COUNTEREXAMPLE.md` `L168` bibliographic polish applied).
- **Direct verification:** `verify.py` (`ALL VERIFY SUITES PASS`, exit `0`) and `notes/indep_check_check-2.py` (`ALL INDEPENDENT CHECKS PASSED`, exit `0`) directly executed by coordinator (`#1835`) and clerk (`status: reported`).
