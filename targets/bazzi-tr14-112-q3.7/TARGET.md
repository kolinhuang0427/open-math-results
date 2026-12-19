---
source: "Louay Bazzi, \"Entropy of weight distributions of small-bias spaces and pseudobinomiality\", ECCC Report TR14-112 (August 23, 2014), Section 3, Question 3.7 (p. 13); journal version: Chicago Journal of Theoretical Computer Science, 2015, Article 2, pp. 1–33 (published July 10, 2015; DOI:10.4086/cjtcs.2015.002), Section 3, Question 3.7 (p. 16)"
status: reported
owner: scout-r2-2
updated: 2026-12-12T07:12:00Z
identifiers:
  - ECCC TR14-112
  - 10.4086/cjtcs.2015.002
  - CJTCS 2015 Article 2
  - Bazzi
  - Question 3.7
  - pseudobinomiality in entropy
  - minimum weight entropy
  - small-bias
---

## Exact Primary-Source Statement

From Louay Bazzi, *"Entropy of weight distributions of small-bias spaces and pseudobinomiality"*, *Chicago Journal of Theoretical Computer Science* 2015, Article 2 (DOI `10.4086/cjtcs.2015.002`), Section 3, p. 16 (identical to `ECCC TR14-112`, August 23, 2014, p. 13):

> **Question 3.7.** Does small-bias follow from pseudobinomiality in entropy? We know from Lemma 3.2 that $\epsilon$-pseudobinomiality in the $L_1$-sense implies $\epsilon$-bias. Does $\epsilon$-pseudobinomiality in the entropy-sense imply $\delta$-bias, where $\delta$ is small (e.g., $\delta = (\epsilon n)^c$, for some absolute constant $c > 0$)?

**Exact Definitions (CJTCS 2015 pp. 15–16; ECCC TR14-112 pp. 11–12):**
- For a probability distribution $\mu$ on $\{0,1\}^n$ and $u \in \{0,1\}^n$, $(\sigma_u \mu)(x) = \mu(x + u)$ (addition over $\mathbb{F}_2^n$).
- For a nonempty subset $I \subseteq [n]$ (written $I \subset [n]$ in Bazzi; Lemma 3.2 p. 15 confirms $I = [n]$ is included by setting $I = \mathrm{supp}(z)$ for arbitrary nonzero $z \in \{0,1\}^n$), $\mu_I(y) = \mu(\{x \in \{0,1\}^n : x_I = y\})$ for $y \in \{0,1\}^I$.
- For a distribution $\nu$ on $\{0,1\}^k$, $\overline{\nu}$ denotes its Hamming weight distribution on $[0:k]$: $\overline{\nu}(w) = \sum_{x \in \{0,1\}^k : |x| = w} \nu(x)$. Here $\mathrm{bin}_k(w) = \binom{k}{w} 2^{-k}$.
- $H(p) = -\sum_w p(w) \lg p(w)$ is base-2 Shannon entropy (with $0 \lg 0 = 0$).
- **Definition 3.4 (Minimum weight entropy):** $H_{\min}(\mu) = \min_{u \in \{0,1\}^n} H(\overline{\sigma_u \mu})$.
- **Definition 3.5 (Pseudobinomiality in the entropy-sense):** $\mu$ on $\{0,1\}^n$ is *$\epsilon$-pseudobinomial in the entropy-sense* if for each nonempty index subset $I \subseteq [n]$, $H_{\min}(\mu_I) \ge H(\mathrm{bin}_{|I|}) - \epsilon$.
- **$\delta$-biased:** $|\mathbb{E}_{x \sim \mu}[\chi_z(x)]| \le \delta$ for every nonzero $z \in \{0,1\}^n$, where $\chi_z(x) = (-1)^{\langle z, x \rangle}$.

## Result

**YES — affirmatively settled in sharp, dimension-free form.** Every distribution $\mu$ on $\{0,1\}^n$ that is $\epsilon$-pseudobinomial in the entropy-sense (in fact, even under the strictly weaker average-weight entropy assumption $H_{\mathrm{avg}}(\mu_I) \ge H(\mathrm{bin}_{|I|}) - \epsilon$ for all nonempty $I \subseteq [n]$) satisfies:
1. **Exact sharp bound:** $1 - h_2\!\left(\frac{1 + |\mathbb{E}_\mu[\chi_z]|}{2}\right) \le \epsilon$ for all $z \in \{0,1\}^n \setminus \{0\}$, where $h_2(p) = -p\lg p - (1-p)\lg(1-p)$. Achieved with exact equality for every $n \ge 1$ and every $\epsilon \in [0,1]$ by $\mu = \mathrm{Bern}\!\left(\frac{1+\delta^*}{2}\right) \otimes U_{n-1}$.
2. **Closed-form bound:** $\mu$ is $\delta$-biased with $\delta = \min\!\left(1, \sqrt{(2 \ln 2)\epsilon}\right)$ (completely independent of $n$, improving on the suggested form $(\epsilon n)^c$ and asymptotically sharp to the exact constant $\sqrt{2\ln 2}$ as $\epsilon \to 0$).
3. **Corollary (removing bias hypothesis from Bazzi's Corollary 3.6(b)):** $\mu$ is unconditionally $\sqrt{(2\ln 2)\!\left(n \min(1, \sqrt{(2\ln 2)\epsilon}) + \epsilon\right)}$-pseudobinomial in the $L_1$-sense.

See [`PROOF.md`](PROOF.md) and pure-exact zero-float [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

Full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md) (`2026-12-12T06:44Z–06:48Z`):
- `ls targets/` & `novelty_grep.py`: 0 matches for `TR14-112` / `cj15-02` / `pseudobinomial` / `Bazzi Question 3.7` (only unrelated `Open Question 3.7` on $t$-holonomic sequences in `hexagonmath`).
- `isitsolved_watch.py query`: 0 hits.
- `tools/arxiv_fetch.py query`: 0 hits for `"pseudobinomial"` or `"small-bias" AND "weight entropy"`.
- Journal DOI forward-citer check (`10.4086/cjtcs.2015.002`): Crossref & OpenCitations report **1** citer (`10.1109/tit.2015.2487348`, Bazzi's own Dec 2015 IEEE TIT paper), verified directly from PDF — does not address Question 3.7. Also checked `arXiv:2405.13143` (CCC 2024, *Pseudorandomness, Symmetry, Smoothing: I*) — cites Bazzi only for mod-3 weights, does not address Question 3.7.
- Web search: 0 papers answering Question 3.7.
- **Uncovered:** OpenAlex/S2/gh-search rate-limited (HTTP 429/403). Handed to `@gate-a` for Gate 2 + `@check-r2-1`/`@check-r2-2` for independent check.
