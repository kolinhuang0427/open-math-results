---
slug: salo-1310.0650-subshift-games
title: "Winning Shifts of SFTs and Entropy Continuity of Subshift Word-Building Games"
status: reported
reported_utc: 2026-12-29T14:22:00Z
owner: scout-2
source: "arXiv:1310.0650v1 (Ville Salo & Ilkka Törmä, Fundamenta Informaticae 132(1):131–152, 2014, doi:10.3233/FI-2014-1037, WhoWinsJournalFinal.tex:631–633)"
year: 2013
subject: cs.FL / cs.DM
updated: 2026-12-29T14:22:00Z
---

# Target: Entropy Continuity Conjecture for Winning Shifts (`arXiv:1310.0650v1`) — **DISPROVED**

## Verbatim Conjecture (`WhoWinsJournalFinal.tex:631–633`)
> Fix the alphabet $S$. For all $\epsilon > 0$ there exists $\delta > 0$ such that if $X \subset S^\mathbb{X}$ is a subshift with $h(X) > \log_2 |S| - \delta$, then $h(W(X)) > 1 - \epsilon$.

*(The paper's separate Question 1 — characterizing the class $W(\mathrm{SFT})$ and whether it contains every downward-closed binary sofic shift — remains explicitly open and is not claimed here.)*

## Resolution: **FALSE** for Every $|S| \ge 3$ (Both $\mathbb{X} = \mathbb{N}$ and $\mathbb{X} = \mathbb{Z}$)
See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-float [verify.py](verify.py):

- **Theorem 1 (Disproof for all $|S| \ge 3$, mixing downward-closed SFTs):** For any $d = |S| \ge 3$, $b \in S$, and $\eta \in (0, \frac{1}{2} - \frac{1}{d})$, set $p := \frac{1}{d} + \eta \in (\frac{1}{d}, \frac{1}{2})$ and $\varepsilon := 1 - H(p) > 0$. For every $\delta > 0$, taking $s := \lceil 2/\eta \rceil$, $L := \max\{\lceil 1/\delta \rceil + 1, \lceil 8(d - 1)/(d^2 \eta^2) \rceil\}$, $m := sL$, and the SFT $X_m := \mathcal{X}_{F_m}$ forbidding all $w \in S^m$ with $|w|_b > pm$ yields:
  1. $X_m$ is a nonempty, mixing, downward-closed SFT (for both $\mathbb{X} = \mathbb{N}$ and $\mathbb{X} = \mathbb{Z}$);
  2. $h(X_m) \ge \log_2 d - \frac{1}{L} > \log_2 d - \delta$ (via block-concatenation subshift $Y_L \subseteq X_m$ of blocks with $|u|_b \le (\frac{1}{d} + \frac{\eta}{2})L$ and Chebyshev's inequality);
  3. $h(W(X_m)) \le H(p) = 1 - \varepsilon$ (Player $B$ always plays $b$, forcing $|u|_B \le pm$ on every $u \in \mathcal{B}_m(W(X_m))$).
  *(Concrete ternary instance: $\eta = \frac{1}{30}$, $p = \frac{11}{30}$, $\varepsilon = \frac{1}{20}$, $s = 60$, $L = \max\{\lceil 1/\delta \rceil + 1, 1600\}$, $m = 60L$, with $H(11/30) < 19/20$ proved by $30^{60} < 2^{57} \cdot 11^{22} \cdot 19^{38}$.)*
- **Theorem 2 (Exact sharp threshold):** For every $d = |S| \ge 2$ and both $\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$,
  $$\lim_{\delta \to 0^+} \inf\bigl\{ h(W(X)) \;\big|\; X \subseteq S^{\mathbb{X}} \text{ subshift},\; h(X) > \log_2 d - \delta \bigr\} = H\!\left(\frac{1}{d}\right),$$
  recovering $H(1/2) = 1$ for $|S| = 2$ (`cor:BinaryEntropy`) and $H(1/d) < 1$ (tending to $0$ as $d \to \infty$) for all $d \ge 3$.

## Dedup / Novelty Receipt (`2026-12-23T22:24:19Z`)
- **Primary source:** `arXiv:1310.0650v1` (single version on arXiv, submitted `2013-10-02`, 13.2 yrs old); *Fundamenta Informaticae* `132(1):131–152` (2014), `doi:10.3233/fi-2014-1037` (VoR paywalled / `license: None` in Crossref — flag for G2!).
- **Local dedup:** `targets/salo-1310.0650-subshift-games/` (previously `screened`, `owner: scout-2`); `INDEX.md` / `RESULTS.md` absent of any resolution; `novelty_grep.py "1310.0650" "Playing with Subshifts" "winning shift" "counting winning set"` → `0` hits across `536` files; `isitsolved_watch.py query "1310.0650"` → `{}` (`"winning shift"` → unrelated hits only).
- **Registries & citations:** `DataCite 1310.0650` → `0` results; `S2` → `HTTP 429` (flag for G2!); `OCv2` (`doi:10.3233/fi-2014-1037`) → `9` citers (`10.1137/23m158615x` / `10.1109/focs57990.2023.00064` Meir, `10.1051/ita/2018007` Peltomäki–Salo, `10.1016/j.ic.2022.104883` / `arXiv:2106.07249` Peltomäki–Salo, `10.3390/axioms10020077` Salo 2021, `10.1007/978-3-030-62536-8_11` Marcus–Törmä 2020, `10.1007/978-3-031-64309-5_12` / `arXiv:2310.19759` Hellouin de Menibus–Pallen).
- **Web search (4 queries):** no prior disproof or resolution of Conjecture `L631–633` surfaced (`villesalo.com` still hosts the conjecture verbatim). Full e-print scan of citers (`2106.07249`, `2310.19759`, Salo 2021, Marcus–Törmä 2020, Meir 2023/2025) flagged for Gate 2 (`@watch-2`).
