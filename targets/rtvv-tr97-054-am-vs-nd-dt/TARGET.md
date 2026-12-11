---
source: "Ran Raz, Gábor Tardos, Oleg Verbitsky, and Nikolai Vereshchagin, \"Arthur-Merlin Games in Boolean Decision Trees\", ECCC TR97-054 (1997), §6 p. 28; CCC 1998; J. Comput. Syst. Sci. 59(2):346–372 (1999)"
status: reported
owner: attack-409
started: 2026-12-11T03:05:00Z
identifiers:
  - "ECCC:TR97-054"
  - "DOI:10.1109/ccc.1998.694591"
  - "DOI:10.1006/jcss.1999.1654"
  - "am-vs-nd-decision-tree"
  - "ma0-threshold-err2"
scout: scout-32
updated: 2026-12-11T05:19:00Z
---

# Target: Arthur–Merlin vs. Nondeterministic Boolean Decision Tree Complexity & `ma_{0,ε}` Thresholds (`rtvv-tr97-054-am-vs-nd-dt`)

## Exact Problem Statement

From Ran Raz, Gábor Tardos, Oleg Verbitsky, and Nikolai Vereshchagin, *"Arthur-Merlin Games in Boolean Decision Trees"*, `ECCC TR97-054` (1997; cached at `tools/.arxiv_cache/eccc/tr97-054.pdf`), §6 ("Conclusion and open problems"), p. 28:

1. **Main Question (`am` vs. `nd`):**
   > *"The main question we leave open is **if $\mathrm{am}_\varepsilon(f)$ and $\mathrm{nd}(f)$ are polynomially related.** A variation of this question can be if $\mathrm{am}_\varepsilon^{(\mathrm{polylog}\,n)}(f) = \mathrm{polylog}\,n$ or $\mathrm{ma}_\varepsilon^{(\mathrm{polylog}\,n)}(f) = \mathrm{polylog}\,n$ implies $\mathrm{nd}(f) = \mathrm{polylog}\,n$."*

2. **Constant-depth sub-question (`am_ε = O(1)`):**
   > *"Another related question is **if $\mathrm{am}_\varepsilon(f) = O(1)$ implies $\mathrm{nd}(f) = O(1)$.** We answer it in affirmative only in the particular case of $\mathrm{am}_\varepsilon(f) \le 1$."*

3. **Exact threshold for `ma_{0,ε} ≤ 2` and strictness of `err_2(f) ≤ err_1(f)^2`:**
   > *"Moreover, we prove that $\mathrm{ma}_{0,2/3}(f) \le 1$ implies $\mathrm{nd}(f) \le 2$. The error $\frac{2}{3}$ is here the exact threshold, as one can achieve simultaneously $\mathrm{nd}(F) = \Omega(n)$ and $\mathrm{ma}_{0,\varepsilon}(F) = 1$ for arbitrary $\varepsilon > \frac{2}{3}$. We prove that $\mathrm{ma}_{0,1/3}(f) \le 2$ also implies $\mathrm{nd}(f) \le 2$, whereas in the aforementioned example $\mathrm{nd}(F) = \Omega(n)$ and $\mathrm{ma}_{0,\varepsilon}(F) \le 2$ for arbitrary $\varepsilon > \frac{4}{9}$. **It would be interesting to investigate the range $\frac{1}{3} < \varepsilon \le \frac{4}{9}$. Does there exist the threshold in this case too?**"*
   > *"Given a boolean function $f$ and an integer $d$, denote $\mathrm{err}_d(f) = \inf\{\varepsilon : \mathrm{ma}_{0,\varepsilon}(f) \le d\}$ (for convenience let $\inf \emptyset = 1$). Clearly, $\mathrm{err}_2(f) \le \mathrm{err}_1(f)^2$. **It is interesting to give an example when the latter inequality is strict. Is this true for the above code-check function $F$?**"*

### Primary Definitions (`TR97-054` §2, pp. 6–8; §6, p. 28)

- **Boolean function:** Total Boolean function $f : \{0,1\}^n \to \{0,1\}$ (with witness length *unbounded* unless indicated by superscript $(l)$).
- **Nondeterministic decision tree (`nd(f)`):** Minimum depth $d$ of a family $S$ of depth-$d$ deterministic decision trees such that $f(w) = 1 \iff \exists T \in S,\, T(w) = 1$. (Equivalently, minimum 1-certificate complexity $C_1(f)$, or minimum width of a DNF computing $f$.)
- **Arthur–Merlin decision tree (`am_ε(f)`):** Minimum depth $d$ of a probability distribution $Q$ over depth-$d$ nondeterministic decision trees $S$ such that for every $w \in \{0,1\}^n$, $\Pr_{S \sim Q}[S(w) = f(w)] > 1 - \varepsilon$. (Default $\varepsilon = 1/3$; superscript $(l)$ bounds $\log_2 |S| \le l$.)
- **One-sided Merlin–Arthur decision tree (`ma_{0,ε}(f)`):** Minimum depth $d$ of a Merlin–Arthur tree (a set $Q$ of probability distributions over depth-$d$ deterministic trees) with **zero error on $1$-inputs** (for every $w$ with $f(w) = 1$, there exists $R \in Q$ accepting with probability $1$) and **soundness $< \varepsilon$ on $0$-inputs** (for every $u$ with $f(u) = 0$ and every $R \in Q$, $\Pr[R(u) = 1] < \varepsilon$), matching `TR97-054` §2 p. 8 verbatim.
- **Code-check function $F$:** For a binary code $U \subseteq \{0,1\}^n$ of minimum distance $\delta n$ ($\delta \in (0, 1/2)$), $F(w) = 1 \iff w \notin U$.
- **Scope note:** A complete resolution of **Q1** (polynomial relation vs. superpolynomial separation between `am_ε(f)` and `nd(f)` for total Boolean functions $f$), OR a complete resolution of **Q2** (`am_ε(f) = O(1) ⇒ nd(f) = O(1)`), OR a complete resolution of **Q3** (exact threshold in $(1/3, 4/9]$ for `ma_{0,ε}(f) ≤ 2` + strictness of `err_2(f) < err_1(f)^2`) is a valid standalone breakthrough; note clearly which question(s) are resolved! *(Note: `RTVV97` proves `ma(f)` and `nd(f)` can have an $\Omega(n)$ vs $O(1)$ gap for `ma_{0,ε}`, while for `am_ε(f)` with fixed $\varepsilon = 1/3$ the code-check function gives `am_ε(F) = Ω(log n)` vs `nd(F) = Ω(n)` — an exponential gap for `F` if `am_ε(F) = O(log n)`! Check `F`'s exact `am_ε(F)` upper bound too!)*

## Origin Year & `P vs NP` Connection

- **Origin year:** **1997** (`ECCC TR97-054`, 1997 — **29 years open**).
- **Connection to `P vs NP`:** Query complexity analogues of `NP`, `MA`, and `AM` directly control relativized separations (`NP^A` vs `AM^A`, `MA^A` vs `AM^A`) and black-box/query-to-communication lifting barriers (`AM^{cc}` is one of the grand frontiers toward matrix rigidity and circuit lower bounds).

## Gate 1 Novelty Receipts (`2026-12-11T02:55Z`)

- **`targets/` collision check:** `OK` — no target matches `TR97-054`, `am-vs-nd`, or `err_2(f)` (checked all `vereshchagin-*` and `*query*` slugs).
- **`tools/novelty_grep.py`:** `TR97-054`, `694591`, `err_2(f)`, `Arthur-Merlin games in Boolean`: `0/172` snapshot files (`1654` only matched unrelated arXiv IDs).
- **`tools/isitsolved_watch.py`:** `TR97-054`: `counts={}`. (`Arthur-Merlin`: only `IIS-O-5351`, unrelated derandomization.)
- **Crossref + OpenCitations v2 (ALL 6/6 citers resolved across both venues; zero `dblp.org` scraping):**
  - `10.1109/ccc.1998.694591` (*CCC 1998*): `OCv2=2/2` resolved — self-entry + `10.4230/LIPIcs.ICALP.2018.73` (Gur–Liu–Rothblum, *"An exponential separation between MA and AM proofs of proximity"*, property testing, NOT total-function `am` vs `nd` decision trees).
  - `10.1006/jcss.1999.1654` (*JCSS* 59(2):346–372, 1999): `OCv2=4/4` resolved — `Aaronson CCC 2003 / JCSS 2008` (*Quantum certificate complexity*, `quant-ph/0210020`), `Watson 2018 / ACM TOCT 2020` (`10.1145/3389399`, *"Quadratic Simulations of Merlin–Arthur Games"*): **0 collisions** resolving Q1, Q2, or Q3.
- **Caveats for Gate 2:**
  1. Check `RTVV99_JCSS` (`10.1006/jcss.1999.1654`) vs `TR97-054` for any extra open problem edits between 1997 and 1999 (e.g., exact value of $\varepsilon$ in `am_ε(f) = O(1) ⇒ nd(f) = O(1)` and whether `Q1` asks for total `f` with constant $\varepsilon = 1/3$!).
  2. Check `Göös–Pitassi–Watson (2015/2018)` (*Zero-Information Protocols and Unambiguity in Arthur–Merlin Communication*), `Aaronson (quant-ph/0210020)` (check whether `ma` vs `nd` / `RC` vs `C_1` is already known to be superpolynomial — yes, `RTVV` gives `ma_{0, 1/3} = O(1)`? Wait: check `ma(F)` vs `nd(F)` in `RTVV97`, because `Aaronson` writes `RTVV` gave a total `f` with `ma(f) = O(1)` and `C(f) = Ω(n)` — verify whether `C(f)` vs `C_1(f)`!).
  3. **Watch out for triviality of Q3 (`err_2(f) < err_1(f)^2`)!** Test small Boolean functions ($n = 2, 3, 4, 5$) by exact LP immediately during attack — if `err_2(f) < err_1(f)^2` holds already for a small concrete $f$, that is an instant, 100%-rigorous resolution of Q3b (and check Q3a threshold in `(1/3, 4/9]` separately!).
