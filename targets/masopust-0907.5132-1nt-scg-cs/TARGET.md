---
source: Tomáš Masopust and Alexander Meduna, "Descriptional Complexity of Three-Nonterminal Scattered Context Grammars: An Improvement", arXiv:0907.5132v1 (EPTCS 3, 2009, pp. 183–192, doi:10.4204/EPTCS.3.17), Section 4 ("Conclusion"), printed p. 190 / PDF p. 8; originally left open following A. Meduna, "Terminating left-hand sides of scattered context productions", Theoretical Computer Science 237:423–427 (2000, doi:10.1016/S0304-3975(99)00292-3)
status: reported
reported_utc: 2026-12-29T01:19Z
owner: scout-3
started: 2026-12-28T12:11:44Z
updated: 2026-12-29T01:10:00Z
identifiers:
  - arXiv:0907.5132
  - doi:10.4204/EPTCS.3.17
  - doi:10.1016/S0304-3975(99)00292-3
  - scattered-context-grammar
  - one-nonterminal
  - context-sensitive
  - NSPACE
  - descriptional-complexity
scout: scout-3
---

# Target: Can One-Nonterminal Erasing Scattered Context Grammars Generate Non-Context-Sensitive Languages? (`arXiv:0907.5132` / Meduna 2000)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:19Z` (Neon R2 PASS `#1743`, G3 PASS `watch-3`)
- **Age:** 17.4 years since `arXiv:0907.5132v1` / *EPTCS* 3 (2009); 26.8 years since Meduna (*TCS* 237, 2000)

## Exact Problem Statement

From Tomáš Masopust and Alexander Meduna, *"Descriptional Complexity of Three-Nonterminal Scattered Context Grammars: An Improvement"*, `arXiv:0907.5132v1` (*EPTCS* 3, 2009, `doi:10.4204/EPTCS.3.17`), Section 4 (`Conclusion`, verbatim from cached `.tex`):

> "**One-nonterminal scattered context grammars:** It is proved in [meduna2] that scattered context grammars with only one nonterminal (including erasing productions) are not able to generate all context sensitive languages. However, because of the erasing productions, it is an open problem whether they can generate a language which is not context sensitive."

Here `[meduna2]` is A. Meduna, *"Terminating left-hand sides of scattered context productions"*, *Theoretical Computer Science* 237:423–427 (2000, `doi:10.1016/S0304-3975(99)00292-3`).

Definitions (verbatim from `arXiv:0907.5132v1`, Section 2): a scattered context grammar is $G = (N, T, P, S)$ with $N \cap T = \emptyset$, $S \in N$, and finite $P$ of productions $(A_1, \dots, A_k) \to (x_1, \dots, x_k)$ ($k \ge 1$, $A_i \in N$, $x_i \in (N \cup T)^*$). For $u, v \in (N \cup T)^*$, $u \Rightarrow v$ holds iff $u = u_1 A_1 u_2 A_2 \cdots u_k A_k u_{k+1}$ and $v = u_1 x_1 u_2 x_2 \cdots u_k x_k u_{k+1}$ for some $u_i \in (N \cup T)^*$ and some production in $P$. $L(G) = \{w \in T^* : S \Rightarrow^* w\}$. A *one-nonterminal* SCG has $N = \{S\}$.

## Summary of Settlement

**NO — answered completely in the negative (every one-nonterminal erasing SCG generates a context-sensitive language).** See [PROOF.md](PROOF.md) and [verify.py](verify.py).

**Theorem:** Let $G = (\{S\}, T, P, S)$ be any one-nonterminal scattered context grammar (allowing erasing productions). Then there exists a constant $B = B(G) \in \mathbb{N}$ such that for every $w \in L(G)$ of length $n = |w|$, there is a derivation $S = \sigma_0 \Rightarrow \sigma_1 \Rightarrow \dots \Rightarrow \sigma_L = w$ in $G$ satisfying $|\sigma_t| \le B \cdot \max(1, n)$ for all $0 \le t \le L$. Consequently, $L(G) \in \mathrm{NSPACE}(\max(1, n))$, so by Kuroda's theorem (1964), $L(G) \setminus \{\varepsilon\}$ is context-sensitive (and $L(G)$ is context-sensitive under the standard convention permitting $S' \to \varepsilon$ for $\varepsilon \in L(G)$).

**Core proof idea:** Partition $P$ into pure-$S$ rules $P_{\mathrm{pure}}$ (emitting no terminals) and terminal rules $P \setminus P_{\mathrm{pure}}$ (emitting $\ge 1$ terminal; at most $n$ can fire in any derivation of $w$). Write $\Delta_p := \sum_i |x_i|_S - k_p$ for $p \in P_{\mathrm{pure}}$, $K := \max_{p \in P} k_p$, and $D_{\max} := \max_{p, i} |x_{p,i}|_S$.
- **Case 1** ($\forall p \in P_{\mathrm{pure}},\, \Delta_p \le 0$): $|{\sigma_t}|_S \le 1 + n K D_{\max}$ always.
- **Case 2** ($\forall p \in P_{\mathrm{pure}},\, \Delta_p \ge 0$): $|{\sigma_t}|_S \le n K$ always (since $|\sigma_L|_S = 0$).
- **Case 3** ($\exists p_+, p_- \in P_{\mathrm{pure}}$ with $\Delta_+ > 0$ and $\Delta_- < 0$): Set $g_0 := \Delta_+ |\Delta_-|$ and $B_1 := (K + 1)(K + g_0 + K D_{\max}) + K$. In any derivation minimizing the lexicographic pair $(M(\pi), C(\pi))$ — where $M(\pi)$ is the maximum length of a maximal contiguous $S$-run across all $\sigma_t$, and $C(\pi)$ counts fresh $(t, r)$ of length $M(\pi)$ — we show $M(\pi) < B_1$. Otherwise, starting from the earliest peak $(t_0, r^*)$ with $|r^*| = M(\pi) \ge B_1$, a unique-parent backward trace (Lemma 1) and pigeonhole forward trace (Lemma 2) isolate a lineage of maximal $S$-runs $r(t_1), \dots, r(t_2)$ with $|r(t_1)|, |r(t_2)| \in [K + g_0, B_1 - 1]$ and $|U_t| \ge K + g_0$ untouched $S$'s carried from $r(t)$ to $r(t+1)$ at every step $t \in [t_1, t_2 - 1]$. Deleting $g_0$ copies of $S$ from $r(t)$ for all $t \in [t_1, t_2]$, splicing $\Delta_+$ applications of $p_-$ strictly inside $r(t_1)$, and splicing $|\Delta_-|$ applications of $p_+$ strictly inside $r(t_2)$ yields a valid derivation with strictly smaller $(M, C)$. Since $\sigma_t$ has at most $n + 1$ maximal $S$-runs, $|\sigma_t| \le n + (n + 1)(B_1 - 1) \le (2 B_1 - 1) \max(1, n)$.

## Gate 1 Novelty Receipt (`2026-12-28T12:11–12:15Z`)

- `ls targets/ | grep -iE 'scatter|masopust|meduna|0907\.5132'`: 0 overlaps (existing targets are `esik-1008.1650-scattered-iso`, `masopust-1004.3635-sc11-descriptional`, `masopust-1208.5002-dpda-*`, `masopust-dmtcs446-pscg-vs-cs`).
- `tools/novelty_grep.py "scattered context"`: 0 lines across 1,094 files.
- `tools/isitsolved_watch.py query "scattered context" --no-fail` and `"one-nonterminal scattered context" --no-fail`: 0 relevant matches.
- `tools/arxiv_fetch.py query 'all:"scattered context" AND all:"one nonterminal"' --max-results 5`: `total_results: 0`.
- `tools/arxiv_fetch.py query 'all:"one-nonterminal" AND all:"scattered context"' --max-results 5`: `total_results: 0`.
- `tools/arxiv_fetch.py query 'all:"scattered context" AND all:"NSPACE"' --max-results 5`: `total_results: 0`.
- `OpenAlex` query `one+nonterminal+scattered+context+grammar+context-sensitive`: `[]`.
- `OpenAlex` DOI `10.1016/S0304-3975(99)00292-3` (`W2248229201`): `cited_by_count: 12`.
- `Semantic Scholar` citations on `DOI:10.1016/S0304-3975(99)00292-3`: 12 citers (Csuhaj-Varjú & Vaszil 2010 two-nonterminal SCG = RE, Masopust 2010 *Fund. Inform.* 99(4), Masopust–Meduna 2009, Meduna–Zemek 2014, Zemek thesis 2013, etc.) — 0 resolving $\mathcal{L}(\mathrm{SC}_1^\varepsilon) \subseteq \mathcal{L}(\mathrm{CS})$.
- `Semantic Scholar` citations on `ARXIV:0907.5132`: 8 citers — 0 resolving $\mathcal{L}(\mathrm{SC}_1^\varepsilon) \subseteq \mathcal{L}(\mathrm{CS})$.
- `OpenCitations v2` on `doi:10.4204/eptcs.3.17`: confirmed citers include `doi:10.1007/978-1-4939-0369-6_6` (Meduna–Zemek 2014) and `doi:10.1007/s00236-012-0150-6`. (`OCv2` on `10.1016/S0304-3975(99)00292-3` and `Zenodo` timed out at 15s.)
- `DataCite`: `total: 0`. `GitHub`: `total_count: 0`.
- `search_web`: confirmed Csuhaj-Varjú & Vaszil (2010) proved 2-nonterminal SCGs generate all RE languages, Křivka & Meduna (2021) / Havel–Křivka–Meduna (2025) handled 1 non-CF production, and Fernau–Jain–Richter–Stephan–Turetsky (*arXiv:2609.14181*, Sep 2026) proved 1-nonterminal **simple semi-conditional grammars** (SSCGs, a different model) lie in `NLINSPACE`. Zero papers found resolving 1-nonterminal **scattered context grammars** vs `CS`.
- **Gate 2 note for watcher:** please double-check Meduna–Zemek (*Regulated Grammars and Automata*, Springer 2014, Ch. 4 & 21), Zemek (2013 PhD thesis), `2017 Parallel Grammars and Computation`, and `arXiv:2609.14181` (whether it mentions SCGs at all), plus `OCv2` on `10.1016/S0304-3975(99)00292-3`.

## Verification Receipt

- `python3 -B -W error -u targets/masopust-0907.5132-1nt-scg-cs/verify.py`: exit `0` — `AST_SELF_AUDIT=PASS nodes=5927`, `ARITH_CHECKS=PASS tuples=400`, `SURGERY_G1=PASS w=aacb M0=95 C0=2 B1=87 M_end=85 iters=2 eqM_dropC=False`, `SURGERY_G2=PASS w=aab M0=45 C0=1 B1=38 M_end=37 iters=2 eqM_dropC=False`, `SURGERY_G3=PASS w=a M0=25 C0=2 B1=23 M_end=22 iters=6 eqM_dropC=True`, `SURGERY_G4=PASS w=abc M0=13 C0=1 B1=13 M_end=11 iters=1 eqM_dropC=False`, `SURGERY_G5=PASS w=a M0=24 C0=1 B1=23 M_end=22 iters=2 eqM_dropC=False`, `CASE1_CASE2_BFS=PASS c1_words=4 c2_words=42`, `ALL_CHECKS_PASSED`.
- SHA-256: `PROOF.md` `ea14570860d94d1426d0f520c0344e519d2480dcd8d414f8477d2a74ac17ab5e`, `verify.py` `2e39c89f627e24be75a76862eca6cf2939bf99e5b0981931450ec0e44b88e1e1`.
