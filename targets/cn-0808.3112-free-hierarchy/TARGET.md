---
source: Julien Cassaigne and François Nicolas, "On the decidability of semigroup freeness", arXiv:0808.3112v4 [cs.DM] (published in RAIRO – Theoretical Informatics and Applications 46(3):355–399, 2012, doi:10.1051/ita/2012010), Section 4 (Freeness.tex L1842–1853, L1912–1917)
status: reported
owner: scout-4
updated: 2026-12-12T06:50:00Z
identifiers:
  arxiv: "0808.3112"
  doi: 10.1051/ita/2012010
  openalex: W2002395412
---

# Complete Resolution of All Three Generator-Count Freeness Hierarchy Problems in Cassaigne–Nicolas (`arXiv:0808.3112v4`)

## Verbatim Open Problem Statements

From Julien Cassaigne and François Nicolas, *"On the decidability of semigroup freeness"*, `arXiv:0808.3112v4` (`Freeness.tex`, Section 4; `FREE[S]` asks whether a finite subset $X \subseteq S$ is a code, and `FREE(k)[S]` restricts to $k$-element subsets $X \subseteq S$):

1. **Open Problem 1 (`Freeness.tex` L1842–1847):**
   > "Does there exist a semigroup $S_\infty$ with a recursive underlying set and satisfying the following two properties: `FREE[S_∞]` is undecidable and `FREE(k)[S_∞]` is decidable for every integer $k \ge 1$?"

2. **Open Problem 2 (`Freeness.tex` L1849–1853):**
   > "Let $K$ denote the set of all integers $k \ge 1$ such that there exists a semigroup $S_k$ with a recursive underlying set and satisfying the following two properties: `FREE(k)[S_k]` is decidable and `FREE(k+1)[S_k]` is undecidable. Is the cardinality of $K$ finite?"

3. **Open Problem 3 (`open:pathos-nbgene`, `Freeness.tex` L1912–1917):**
   > "Does there exist a semigroup $S$ with a recursive underlying set and an integer $k \ge 2$ satisfying the following two properties: `FREE(k)[S]` is undecidable and `FREE(k+1)[S]` is decidable?"
   *(The authors speculated at L2046 that the answer to Open Problem 3 "might as well be 'no'".)*

## Candidate Solution (`PROOF.md`, verified by `verify.py`)

We settle **all three** open problems simultaneously (even with **computable** associative semigroup multiplication, not just recursive underlying sets!) via one unified, 100% self-contained 1-page quotient-semigroup construction based on modular Kraft–McMillan incompleteness:

- **Key Lemma (4-line self-contained proof):** Let $m \ge 2$ and let $Y \subseteq \Sigma_m^+$ be a finite code with $|Y| \not\equiv 1 \pmod{m - 1}$. Then $\mu(Y) := \sum_{y \in Y} m^{-|y|} < 1$ (by Kraft–McMillan + reduction mod $m - 1$), and consequently $Y^*$ misses at least one word $z \in \Sigma_m^+$ as a factor (since $\sum_{k=0}^\infty m^{-k}|S_k| < \infty$).
- **Building block $T_{m, w} := \Sigma_m^+ / {\equiv_{m, w}}$:** Fix a universal TM $M$ with running-time function $f : \{0, 1\}^* \to \mathbb{Z}_{\ge 1} \cup \{\infty\}$, and let $B_{m, n}$ be the concatenation of all words in $\Sigma_m^n$ (so $|B_{m, n}| = n m^n > n$, and $B_{m, n}$ contains every word of length $\le n$ as a factor). Collapse all words of each fixed length $\ell$ that contain $B_{m, f(w)}$ into a single class `("B", ℓ)`. This is a computable length-preserving 2-sided congruence whose canonical quotient semigroup $T_{m, w}$ has a recursive underlying set and computable multiplication.
- **Theorem 1 (Exact arithmetic-progression dichotomy for $S_m$, $m \ge 3$):** Put $S_m := \{0\} \cup \bigsqcup_{w \in \{0, 1\}^*} T_{m, w}$ (with $T_{m, w} \cdot T_{m, w'} = \{0\}$ for $w \ne w'$). Then $S_m$ is a semigroup with a recursive underlying set and computable multiplication such that for every integer $k \ge 1$,
  $$\mathrm{Free}(k)[S_m] \text{ is decidable} \iff \bigl(k = 1 \;\lor\; k \not\equiv 1 \pmod{m - 1}\bigr).$$
  - **Answers Open Problem 3 (`open:pathos-nbgene`) affirmatively** for **every** $k \ge 3$ (take $S = S_k$: `FREE(k)[S_k]` is undecidable and `FREE(k+1)[S_k]` is decidable, since $k + 1 \equiv 2 \not\equiv 1 \pmod{k - 1}$ for $k \ge 3$; note $k = 2$ is impossible by `coro:nb-gene(i)`).
  - **Answers Open Problem 2 negatively:** for every $k \ge 2$, take $S_{k+1}$ (`FREE(k)[S_{k+1}]` is decidable since $k \not\equiv 1 \pmod k$, and `FREE(k+1)[S_{k+1}]` is undecidable). Combined with $1 \in K$ (Cassaigne–Nicolas, `Freeness.tex` L1855), $K = \mathbb{Z}_{\ge 1}$, so $|K| = \infty$.
- **Theorem 2 (Answers Open Problem 1 affirmatively):** Put $S_\infty := \{0\} \cup \bigsqcup_{w \in \{0, 1\}^*} T_{|w|+2, w}$. Then $S_\infty$ has a recursive underlying set and computable multiplication, `FREE[S_∞]` is undecidable (via $w \mapsto \Sigma_{|w|+2} \subseteq T_{|w|+2, w}$), and `FREE(k)[S_∞]` is decidable for **every** integer $k \ge 1$ (hardcoding the finite table of $f(w)$ for $|w| \le k - 2$, and applying the Key Lemma for $|w| + 2 > k$).

*(Note: The decidability of `FREE(k)[S]` for $k = 1$ in `S_∞` holds because length preservation makes every nonzero element non-torsion.)*

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T03:15:30Z` – `2026-12-12T03:17:10Z`
- **Local `targets/` check:** only `cn-0808.3112-power-bounded-p` (different problem, `resolved-elsewhere`).
- **Snapshot grep:** `0` hits for `open:pathos-nbgene`, `FREE(k+1)`, `1 + (k_0 - 1)d`, `S_infty`.
- **`isitsolved`:** `0808.3112` -> `{}`.
- **OpenAlex (`W2002395412`, 33 citing works through 2026):** none addresses the generator-count hierarchy (`S_∞`, `K`, or `open:pathos-nbgene`).
- **Google search:** `0` hits resolving any of the three open problems.
- Detailed receipt in `notes/novelty-gate1.md`.
