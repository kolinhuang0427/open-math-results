# Gate 1 Independent Verification — `targets/yamakami-2611.20999-1p-vs-1npd/`

- **Target:** `arXiv:2611.20999v1` (`cs.CC`, `cs.FL`; *"How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?"*, Tomoyuki Yamakami), §7 Open Problem 2 (`sec:discussion`, `web-posting-size-ceiling-2026-ver04.tex` L1870) — $\mathrm{1P} \not\subseteq \mathrm{1NPD}$.
- **Gate 1 Verdict:** **PASS** (post-audit sync verifying all 3 `AUDIT.md` blocking fixes + minor polish in `TARGET.md` and `PROOF.md`).
- **Gate 2 Receipts:** PASS x3 (`watch-5` `#2455`, `watch-1` `#2457`, `watch-6` `#2460`).

## 1. Primary Source & Model Definition Check
- Confirmed verbatim Open Problem 2 in `web-posting-size-ceiling-2026-ver04.tex` `L1870` (`\item The relationships ... 2^{\linonep}\nsubseteq \onenpd ... \onep\nsubseteq \onenpd?`) matches `TARGET.md` `L13` verbatim (`L14` notes `\linonep` expands to `\mathrm{lin1P}` on `L349`), and `TARGET.md` `L4` lists `cs.CC`, `cs.FL`.
- Confirmed `arXiv:2611.20999v1` `L588–647`, Theorem 6.1 (`onedpd-bound`, `L1728`), Lemma 6.2 (`pumping-1nfa`, `L1740`), **Lemma 6.3** (`pumping-1npda`, `L1747–1749`), and `Yam23` (`arXiv:2310.18965v4`, §3.3 Definition 3.7 / Lemma 4.11 `onecequalC-character`, `L1184`).
- Confirmed `PROOF.md` §1 (`L9–21`, `Lemma 6.3`, $k \ge s_0^2 \cdot 2^{s_0\log s_0 + 1}$) and §2 (`L39–71`, full $\nu_{\mathrm{ini}}, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}$, exact transitions for `q_init`, `q_dead_rej`, `neg_fail_{a,b,c}`, `P1`, `Pab`, `Pbc`, `N_{\alpha,t}`, and self-contained Pascal/binomial induction certifying all $(i,j,k) \in \mathbb{N}^3$).

## 2. Independent Exact Verification (`notes/check-check-1.py`)
Ran `.venv/bin/python -u targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py` (`PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`):
- `SOURCE_QUOTE`: verbatim `web-posting-size-ceiling-2026-ver04.tex` `L1870` read directly from `tools/.arxiv_cache/eprint/2611.20999.src` + post-audit `TARGET.md`/`PROOF.md` guards verified.
- `AUTOMATON`: independently built all `65` states, verified exact row-stochasticity (`== Fraction(1)`) and entries in `{0, 1/48, 1/24, 1/12, 1/6, 5/16, 1/2, 1}` across `bos, a, b, c, eos`.
- `MIN_POLY_EXACT`: verified directly over `Fraction` matrices that $M_\sigma (M_\sigma - I)(M_\sigma - \tfrac{1}{2}I)^3 = 0$ for every $\sigma \in \{a, b, c\}$, algebraically extending finite-grid agreement to **all** $(i,j,k) \in \mathbb{N}^3$.
- `EXHAUSTIVE_LEN_0_TO_6`: all `1093` strings in $\{a, b, c\}^*$ of length `0..6` match `0` outside $a^*b^*c^*$ and exact $\frac{1}{2} + \frac{1 - 2((i-j)^2 + (j-k)^2)}{48 \cdot 2^{i+j+k}}$ on $a^i b^j c^k$ (`> 1/2` iff $i=j=k$).
- `ORDERED_GRID_0_TO_8`: all `729` triples $(i, j, k) \in \{0,\dots,8\}^3$ verified against exact closed form.
