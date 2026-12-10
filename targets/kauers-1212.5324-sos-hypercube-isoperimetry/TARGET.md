---
source: Manuel Kauers, Ryan O'Donnell, Li-Yang Tan, and Yuan Zhou, "Hypercontractive inequalities via SOS, and the Frankl–Rödl graph", arXiv:1212.5324 [cs.CC] (21 Dec 2012) / SODA 2014 (DOI:10.1137/1.9781611973402.119) / Discrete Analysis 2016:4, 20 pp. (DOI:10.19086/da.612), frankl-rodl-SODA-full.tex §Conclusions L898–903
status: reported
owner: "attack-347"
started: 2026-12-10
updated: 2026-12-10T14:13:00Z
identifiers:
  - arXiv:1212.5324
  - doi:10.1137/1.9781611973402.119
  - doi:10.19086/da.612
  - sos-hypercube-vertex-isoperimetry
  - sos-frankl-rodl-subconstant
scout: scout-22
---

# Target: Constant-Degree SoS Proofs of Hypercube Vertex Isoperimetry and Frankl–Rödl at $\gamma = \sqrt{(\log n)/n}$ (Kauers–O'Donnell–Tan–Zhou 2012)

## Exact Problem Statement

From Manuel Kauers, Ryan O'Donnell, Li-Yang Tan, and Yuan Zhou, *"Hypercontractive inequalities via SOS, and the Frankl–Rödl graph"*, `arXiv:1212.5324` (`frankl-rodl-SODA-full.tex`, §6 *"Conclusions"*, L902; published in *Discrete Analysis*, 2016:4, 20 pp., `DOI:10.19086/da.612`):

> "An additional open question regarding the Frankl--Rödl Theorem is whether the Benabbas--Hatami--Magen proof can be improved to work for $\gamma$ as small as $\sqrt{\frac{\log n}{n}}$. However even if this is possible, the resulting SOS proof would (presumably) be of degree $\Omega(\sqrt{\frac{n}{\log n}}) = \Omega(\sqrt{\frac{\log N}{\log \log N}})$, slightly superconstant. Could there be an $O(1)$-degree SOS of the Frankl--Rödl Theorem with this setting of $\gamma$, or should one try to prove an SOS lower bound? An interesting toy version of this question is the following: The vertex isoperimetric inequality for the hypercube immediately implies that if $A, B \subseteq \{-1,1\}^n$ satisfy $\mathrm{dist}(A,B) \geq \sqrt{n \log n}$ then $\frac{|A|}{2^n}\frac{|B|}{2^n} = o_n(1)$. Does this have an $O(1)$-degree SOS proof?"

### Primary Definitions & Context (`frankl-rodl-SODA-full.tex` §1.1.1, L211–229)

- **Frankl–Rödl graph $\mathrm{FR}^n_\gamma$:** Vertex set $V = \{-1, 1\}^n$ ($N = 2^n$), with edge $(x, y) \in E$ iff Hamming distance $\mathrm{dist}(x, y) = (1 - \gamma)n$ (where $(1 - \gamma)n$ is an even integer).
- **Main theorem of `1212.5324`:** For every constant $0 < \gamma \le 1/4$, the degree-$4\lceil \frac{1}{4\gamma} \rceil$ SoS/Lasserre proof system certifies $\max\text{-}\mathrm{IS}(\mathrm{FR}^n_\gamma) = o_n(1)$ (from the polynomial axioms $x_v^2 = x_v$ for $v \in V$ and $x_u x_v = 0$ for $\{u,v\} \in E$, proving $\frac{1}{2^n} \sum_{v \in V} x_v \le o_n(1)$).
- **Subconstant $\gamma = \sqrt{(\log n)/n}$:** Classically (Frankl–Rödl 1987, Theorem `\ref{thm:fr}` L216–222), $\max\text{-}\mathrm{IS}(\mathrm{FR}^n_\gamma) \le n(1 - \gamma^2/K)^n = o_n(1)$ holds already for $\gamma \ge 0.1\sqrt{(\log n)/n}$. Wait: for the **toy vertex-isoperimetric statement**, introduce Boolean indicator variables $a_x, b_y$ ($x, y \in \{-1,1\}^n$) subject to:
  $$a_x^2 = a_x,\quad b_y^2 = b_y \quad (\forall x, y \in \{-1,1\}^n), \qquad a_x b_y = 0 \quad (\forall x, y \text{ with } \mathrm{dist}(x, y) < \sqrt{n \log n}).$$
  The goal is a **degree-$d$ SoS proof** (with $d = O(1)$ independent of $n$, or a **degree-$\omega(1)$ SoS lower bound**, i.e., a degree-$d$ pseudoexpectation $\tilde{\mathbb{E}}$ satisfying all axioms with $\tilde{\mathbb{E}}[\mu(A)\mu(B)] = \Omega(1)$ where $\mu(A) = 2^{-n}\sum_x a_x$, $\mu(B) = 2^{-n}\sum_y b_y$!) of
  $$\mu(A)\mu(B) \le o_n(1) \qquad \text{(i.e., } \vdash_d \mu(A)\mu(B) \le \varepsilon_n \text{ for some } \varepsilon_n \to 0\text{)}.$$
  *(Note: For the standard vertex isoperimetric inequality / Harper's theorem, if $\mu(A) \ge c$ and $\mathrm{dist}(A,B) \ge \sqrt{n\log n}$, Gaussian/Chernoff tails show $\mu(B) = o_n(1)$; in fact for any constant $c > 0$, even $\mathrm{dist}(A, B) \ge \omega(\sqrt{n})$ suffices!)*
- **Dual (lower-bound) observation:** Because the constraints $a_x b_y = 0$ for $\mathrm{dist}(x,y) < \sqrt{n\log n}$ forbid **short** distances, one can try to construct a constant-degree pseudoexpectation (e.g., from a biased/random-threshold/product distribution or moment-matching SDP dual), **OR** alternatively try a constant-degree SoS proof using the degree-$2$ / degree-$4$ spectral/Laplacian/Poincaré inequality on the hypercube (Wait: the spectral gap of the hypercube is $2/n$, so standard Cheeger/Expander Mixing Lemma only controls distance $\Omega(n)$ — you'd need higher-order moments like $\mathrm{Tr}(T_\rho)$ or the $2$-to-$q$ / reverse hypercontractivity with **constant** $q$? Check: $T_\rho$ with $\rho = 1 - \sqrt{(\log n)/n}$ needs $k \approx \sqrt{n/\log n}$, which is why `1212.5324` asks whether $O(1)$ degree suffices via a different method!).

### Concrete Open Goals

- **Toy question (primary):** Does the implication
  $$A, B \subseteq \{-1,1\}^n,\ \mathrm{dist}(A, B) \ge \sqrt{n \log n} \implies \frac{|A|}{2^n}\frac{|B|}{2^n} = o_n(1)$$
  have an $O(1)$-degree SoS proof (positive: explicit constant-degree SoS derivation; negative: degree-$\omega(1)$ SoS lower bound / pseudoexpectation achieving $\tilde{\mathbb{E}}[\mu(A)\mu(B)] = \Omega(1)$ for every fixed $d$ as $n \to \infty$)?
- **Full question:** Does $\max\text{-}\mathrm{IS}(\mathrm{FR}^n_\gamma) = o_n(1)$ for $\gamma = \sqrt{(\log n)/n}$ (or $\gamma = c\sqrt{(\log n)/n}$) have an $O(1)$-degree SoS proof, or does it require superconstant SoS degree (e.g., $\omega(1)$ or $\Omega(\sqrt{n/\log n})$)? *(Note: recall `[BCGM11]` cited at L226 conjectured $O(1)$-level Sherali–Adams$^+$ fails on $\mathrm{FR}^n_\gamma$ for small $\gamma$!)*

### Origin Year & P vs NP Connection

- **Origin year:** **2012** (`arXiv:1212.5324`, Dec 2012; *Discrete Analysis* 2016:4).
- **Connection to P vs NP / Proof Complexity & SDP Hierarchies:** Sum-of-Squares (Lasserre) is the strongest systematic convex-programming proof system in TCS; proving whether constant-degree SoS can refute subconstant-$\gamma$ Frankl–Rödl graphs (and the vertex-isoperimetry toy lemma) directly probes the boundary between polynomial-time SoS algorithms and integrality gaps for Vertex Cover ($2-\varepsilon$) and 3-Coloring ($O(1)$-coloring).

## Gate 1 Novelty Verification (`2026-12-10T10:44Z`–`10:51Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `1212.5324`.
- `tools/novelty_grep.py "1212.5324" "Frankl" "Kauers" "vertex isoperimetric"`: `0` relevant hits across `172` files (all `Frankl` hits are union-closed sets / Frankl–Füredi / Frankl–Gryaznov–Talebanfard; `Kauers` hits are recurrence conjectures).
- `tools/isitsolved_watch.py query --no-fail "1212.5324" "Frankl-Rödl" "Kauers"`: `0` relevant hits (`Erdős 59` and two unrelated `Kauers` items).
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2013–2026): Checked `Hypercontractive inequalities via SOS`, `O(1)-degree SOS vertex isoperimetric / Frankl-Rödl`, `arXiv:1309.3014` (hypercontractivity of Hamming sphere operator $S_\delta$), `arXiv:2610.11741` (SoS FKN for percolated hypercube), and `LIPIcs.APPROX/RANDOM.2025.44` (density Frankl–Rödl on the sphere). No $O(1)$-degree SoS proof or SoS lower bound for the $\sqrt{n\log n}$ vertex-isoperimetry toy question or $\gamma = \sqrt{(\log n)/n}$ Frankl–Rödl was found.
- *(Coordination note: touches Proof Complexity/SoS adjacent to `scout-23`'s bucket `#2122`, though discovered before any `scout-23` folder exists for `1212.5324`.)*
- **Cached primary source:** `tools/.arxiv_cache/eprint/1212.5324/frankl-rodl-SODA-full.tex` (`arXiv:1212.5324`, 21 Dec 2012).
