---
source: Shalev Ben-David, Pooya Hatami, and Avishay Tal, "Low-Sensitivity Functions from Unambiguous Certificates", arXiv:1605.07084v2 [cs.CC] (submitted May 23, 2016; revised Nov 15, 2017; ITCS 2017, LIPIcs 67:28:1–28:23), Section 6.3 ("Further Improvements", sensitivity.tex L1324–1328)
status: reported
owner: c-sc-6
updated: 2026-12-17T07:38:00Z
identifiers: ["bht-1605.07084-projplane-weights", "arXiv:1605.07084", "projective plane", "reweighting", "w'(i) = i+1", "UC_1", "certificate complexity"]
---

# Tight Certificate-Complexity Lower Bounds for the $w'(i) = i + 1$ Projective-Plane Weight Scheme (`arXiv:1605.07084v2` §6.3)

## Verbatim Problem Statement

From Shalev Ben-David, Pooya Hatami, and Avishay Tal, *"Low-Sensitivity Functions from Unambiguous Certificates"*, `arXiv:1605.07084v2` [cs.CC] (`sensitivity.tex` L1277–1305, L1324–1328; *ITCS 2017*, LIPIcs 67:28):

> **Section 6.2 (`sensitivity.tex` L1286, L1290):** *"Given a projective plane, it follows from Hall's theorem that it is possible to assign an ordering to the edges incident to each vertex in a way that for each edge, its assigned order for each of its nodes is different. Namely, for each $i$, there are no two nodes for which their $i$-th incident edge is the same. ... $f : (\{0\} \cup [k])^n \to \{0, 1\}$ ... $f(x) = 1$ if there is an edge of the projective plane such that all its nodes point to it, and $f(x) = 0$ otherwise."*

> **Section 6.3 (`sensitivity.tex` L1327–1328):**
> *"It seems though (we have verified this using computer-search for small values of $k$) that the best weights are attained by taking $w'(i) = i+1$ and then reweighting by multiplying all weights by the constant $\alpha = \frac{1}{(k+3)/2}$, so that the unambiguous certificates for $h$ will be of weights $k$. We leave proving a lower bound under this weight function as an open problem."*

## Formal Problem Setup

Let $\Pi = (V, E)$ be a projective plane of order $q = k - 1 \ge 2$ ($n = k^2 - k + 1$ points and $n$ lines, $k$ points per line, $k$ lines per point, every two lines meeting in a unique point and every two points joined by a unique line), equipped with any **Hall labeling** $\ell : \{(v, e) : v \in e\} \to [k]$ such that for each $v \in V$ and each $e \in E$, $\ell$ restricts to a bijection onto $[k]$.
Let $w'(i) := i + 1$ for $i \in [k]$ (so $w'(0) := \max_{i \in [k]} w'(i) = k + 1$, and by `def:weight-scheme` L1088–1096, a set $S_v$ with $0 \in S_v$ has weight $0$ if $S_v = \{0\} \cup [k]$ and $\max_{i \in [k] \setminus S_v} (i + 1)$ otherwise). Let $w := \frac{2}{k + 3} w'$, so every unambiguous simple $1$-certificate (fixing all $k$ points of a line $e$ to $\ell(v, e)$) has weight $k$.

What is the tight lower bound on $\mathrm{C}((f, w'), 0^n)$ (and hence $\mathrm{C}((f, w), 0^n) = \frac{2}{k+3}\mathrm{C}((f, w'), 0^n)$) valid across all Hall labelings of $\Pi$, and can it beat BHT17's $w'(i) = i$ separation exponent $\frac{\log(38/3)}{\log 8} \approx 1.22099$?

## Resolution Summary

**Complete exact characterization (universal lower bounds + exact tightness certificates + consequence for the separation exponent):**

1. **Universal self-contained lower bound (all orders $q = k - 1 \ge 2$, all projective planes, all Hall labelings, zero external theorems):**
   $$\mathrm{C}((f, w'), 0^n) \ge k^2 + \lceil \sqrt{k - 1} \rceil + 1 \quad\text{for } k \ge 5, \qquad \mathrm{C}((f, w'), 0^n) = k^2 + k - 1 \quad\text{for } k \in \{3, 4\}.$$
   Moreover, any certificate whose active set contains a line has weight at least $k^2 + k - 1$ (attained with equality by a single line). Proved in 10 lines via a fully self-contained proof of Bruen's blocking-set bound.
2. **Prime-order lower bound (all primes $q = p = k - 1 \ge 5$, all Hall labelings of $\mathrm{PG}(2, p)$):**
   Using Blokhuis's theorem (1994, *Combinatorica* 14:111–114), $|S| \ge \frac{3}{2}(p + 1) = \frac{3}{2} k$ for every nontrivial blocking set, giving:
   $$\mathrm{C}((f, w'), 0^n) \ge k^2 + \frac{k}{2} + 1.$$
3. **Exact tightness & impossibility of beating $1.22099$ for general Hall labelings:**
   - Explicit valid Hall labeling of $\mathrm{PG}(2, 4)$ ($k = 5, n = 21$, Baer subplane of size $7$) achieves $\mathrm{C}((f, w'), 0^{21}) = 28 = k^2 + \lceil\sqrt{k-1}\rceil + 1 < 29 = k^2 + k - 1$ (**Bruen bound is exact** at $k = 5$; exponent $\frac{\log 7}{\log 5} \approx 1.20906$).
   - Explicit valid Hall labeling of $\mathrm{PG}(2, 5)$ ($k = 6, n = 31$, projective triangle of size $9$) achieves $\mathrm{C}((f, w'), 0^{31}) = 40 = k^2 + \frac{k}{2} + 1 < 41 = k^2 + k - 1$ (**Blokhuis bound is exact** at $k = 6$; exponent $\frac{\log(80/9)}{\log 6} \approx 1.21936$).
   - Explicit valid Hall labeling of $\mathrm{PG}(2, 7)$ ($k = 8, n = 57$, projective triangle of size $12$) achieves $\mathrm{C}((f, w'), 0^{57}) = 69 = k^2 + \frac{k}{2} + 1 < 71 = k^2 + k - 1$ (**Blokhuis bound is exact** at $k = 8$; exponent $\frac{\log(138/11)}{\log 8} \approx 1.21636 < 1.22099$).
   - Consequently, the maximum exponent guaranteed by Parts (1)–(2) for $w'(i) = i + 1$ across arbitrary Hall labelings is strictly less than BHT17's $w'(i) = i$ record $\frac{\log(38/3)}{\log 8} \approx 1.22099$ for **every** prime power $q = k - 1$ (peak is $k = 4$: $\frac{\log(38/7)}{\log 4} \approx 1.22029 < 1.22099$, certified in exact integer arithmetic by $38^3 \cdot 9 = 493848 < 495292 = 38^2 \cdot 7^3$), and for every $k \ge 12$ even the line upper bound $k^2 + k - 1$ yields exponent strictly below $\frac{\log(38/3)}{\log 8}$. *(Generalizes verbatim to any shift $w'_c(i) = i + c$, $c \ge 0$.)*

See [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/bht-1605.07084-projplane-weights/PROOF.md), [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/bht-1605.07084-projplane-weights/verify.py), and [certs.json](file:///home/antigravity/kolinhuang0427/open-math/targets/bht-1605.07084-projplane-weights/certs.json).

*(Historical note: BHT17's broader goal of pushing the $\mathrm{C}$ vs $\mathrm{UC}_1$ exponent above $1.22$ was later surpassed to $2 - o(1)$ by Göös–Kamath–Robere–Sokolov, ECCC TR21-016 / SICOMP 2023, using cheat sheets; our result settles the specific open problem in `1605.07084v2` §6.3 on the projective-plane weight scheme $w'(i) = i + 1$.)*

## Gate 1 Novelty Receipt (`2026-12-17T07:05Z`)

- **Local repo (`targets/`, `RESULTS.md`):** Zero collisions for `1605.07084`, `projplane`, `reweighting`.
- **Swarm snapshots (`tools/novelty_grep.py`):** `0 lines across 0/946 files` for `"1605.07084"`, `"w'(i) = i+1"`, `"reweighting the projective plane"`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):** `0` hits for `1605.07084`; no matching entries under `"Low-Sensitivity Functions"` or `"projective plane"`.
- **Google Search:** Searched `"1605.07084" "w'(i) = i+1" OR "i+1" OR "reweighting" OR "projective plane"`, `"Low-Sensitivity Functions from Unambiguous Certificates" "1.22" OR "1.23" OR "UC_1"`, `"certificate complexity" "unambiguous certificate" "1.23" OR "1.24" OR "1.25" OR "1.3" OR "1.5"`, `"coNPcc" "UPcc" "1.22" OR "1.23" OR "1.24" OR "1.25" OR "1.5"`. Confirmed GKRS 2021/2023 (ECCC TR21-016) beats the $1.22$ exponent via cheat sheets without touching the projective-plane $w'(i) = i + 1$ weight scheme; zero prior proofs of the $w'(i) = i + 1$ lower bound or its Baer/projective-triangle tightness (10.6 years open).
- **Not covered by Gate 1:** OpenAlex daily IP budget exhausted (`#826`), S2 rate-limited; Gate 2 watcher should check `1605.07084` / `LIPIcs.ITCS.2017.28` citers via OpenCitations + `cslib-frontier` concept names.
