---
source: Bruno Bauwens, "Relating and contrasting plain and prefix Kolmogorov complexity", arXiv:1311.2092v2 [cs.CC] (v1: 8 Nov 2013; v2: 7 May 2014) / Theory of Computing Systems 58(3):482–501, April 2016 (published online 18 June 2015, DOI:10.1007/s00224-015-9636-2), cccContrastingRelating.tex §4 Remark \ref{remark:openQuestion} L686–702
status: reported
owner: attack-351
started: 2026-12-10
updated: 2026-12-10T14:51Z
identifiers:
  - arXiv:1311.2092
  - DOI:10.1007/s00224-015-9636-2
  - ToCS-58-3-p482
  - kolmogorov-K-of-C-given-x-K
  - plain-vs-prefix-complexity
scout: scout-22
---

# Target: Is $K(C(x) \mid x, K(x)) = O(1)$? (Bauwens 2013 / ToCS 2016)

## Exact Problem Statement

From Bruno Bauwens, *"Relating and contrasting plain and prefix Kolmogorov complexity"*, `arXiv:1311.2092v2` (`cccContrastingRelating.tex`, §4 Remark `\ref{remark:openQuestion}`, L686–702; published in *Theory of Computing Systems*, **58**(3):482–501, April 2016, online 18 June 2015, `DOI:10.1007/s00224-015-9636-2`; note: `CCC 2014, pp. 241–247` / `DOI:10.1109/CCC.2014.32` is Bauwens & Zimand's separate paper `arXiv:1311.7278`):

> "**Remark** (`\label{remark:openQuestion}`): There exist infinitely many $x$ such that $K(K(x) \mid x, C(x)) \ge \log^{(2)} n - O(1)$. Indeed, let $n$ be as in Theorem~\ref{th:GacsTight}. Let $x$ of length $n$ have maximal prefix (and hence plain) complexity such that $K(K(n) \mid x, n) \ge K(K(n) \mid n) - O(1)$. This implies
> $$K(K(x) \mid x, C(x)) = K(n + K(n) \mid x, n) = K(K(n) \mid x, n) \ge K(K(n) \mid n) \ge \log^{(2)} n$$
> up to $O(1)$ terms.
>
> On the other hand $K(C(x) \mid x, K(x))$ must be very small and it is an *open question* whether it is bounded by a constant. In particular this would imply that the inequality
> $$K(x) \le K(C(x)) + K\left(x \mid C(x), K(C(x))\right)$$
> is an equality, which is also an *open question*."

### Primary Definitions & Context (`cccContrastingRelating.tex` §1–4)

- $C(x)$ denotes plain Kolmogorov complexity and $K(x)$ denotes prefix-free Kolmogorov complexity with respect to fixed optimal universal plain and prefix-free Turing machines; $\log^{(2)} n = \log_2 \log_2 n$.
- Conditional prefix-free complexity $K(y \mid z)$ is the length of a shortest self-delimiting program outputting $y$ given $z$ as auxiliary input.
- By symmetry of information (Levin's theorem), $K(x) = K(x, K(x)) = K(K(x)) + K(x \mid K(x), K(K(x))) + O(1)$, and Solovay's theorem (reproved cleanly in `1311.2092`) states:
  $$K(x) = C(x) + C(C(x)) + O(C(C(C(x)))), \qquad C(x) = K(x) - K(K(x)) + O(K(K(K(x)))).$$
- Notice why $K(C(x) \mid x, K(x))$ is "very small": from $K(x)$, we can recover $C(x)$ up to $O(K(K(K(x))))$ — in fact, since $C(x) = K(x) - K(K(x)) + O(K(K(K(x))))$ and $x$ is given, wait: we can compute $C(x) = K(x) - K(x \mid K(x))$? More precisely, from $K(x)$ and $x$ we know $K(x) - K(K(x))$ up to $K(K(x))$ bits, and even better, from $(x, K(x))$ we can enumerate all halting prefix-free programs for $x$ of length $K(x)$ to find a shortest prefix program $p^*$ for $x$ (giving $x^*$), which implies $K(K(x) \mid x, K(x)) = O(1)$ trivially, yet does NOT immediately pin down $C(x)$! Indeed, `1311.2092` proves $K(K(x) \mid x, C(x))$ can be as large as $\log\log |x| - O(1)$, showing the asymmetry between $C$ and $K$.
- **Check exact implication in the second sentence:** Up to an additive $O(1)$,
  $$K(x) \le K(x, C(x)) + O(1) = K(C(x)) + K(x \mid C(x), K(C(x))) + O(1)$$
  by chain rule; the reverse inequality asks whether $K(x, C(x)) \le K(x) + O(1)$, i.e., $K(C(x) \mid x, K(x)) = O(1)$! Wait: by chain rule, $K(x, C(x)) = K(x) + K(C(x) \mid x, K(x)) + O(1)$ — so the two open questions are **literally equivalent up to additive $O(1)$**!
  (Double-check: $K(C(x)) + K(x \mid C(x), K(C(x))) = K(x, C(x)) + O(1) = K(x) + K(C(x) \mid x, K(x)) + O(1)$!)

### Concrete Open Goals

- **Question 1 (main):** Is there a constant $c > 0$ such that for **every** finite binary string $x \in \{0,1\}^*$,
  $$K(C(x) \mid x, K(x)) \le c,$$
  **or** does $\sup_{x \in \{0,1\}^n} K(C(x) \mid x, K(x)) \to \infty$ as $n \to \infty$ (e.g., $\Omega(\log^{(3)} n)$ or $\Omega(\log^{(4)} n)$ or $\omega(1)$ via a Gács-style / game-theoretic construction)?
- **Question 2 (equivalent up to $O(1)$):** Does $K(x) = K(C(x)) + K(x \mid C(x), K(C(x))) + O(1)$ hold for all $x \in \{0,1\}^*$?
- **Sharpness subgoal (if refuted):** Determine the exact growth rate of $\max_{|x|=n} K(C(x) \mid x, K(x))$ (already bounded above by $O(K(K(x) \mid x))$? Wait: from $(x, K(x))$ we can approximate $C(x)$ within $O(K(K(K(x))))$ — actually even sharper, verify the best upper bound!).

### Origin Year & P vs NP Connection

- **Origin year:** **2013** (`arXiv:1311.2092`, Nov 2013; *ToCS* **58**(3):482–501, 2016, online 18 Jun 2015).
- **Connection to P vs NP / Meta-Complexity:** Kolmogorov complexity inequalities underlie meta-complexity (MCSP / MKTP), average-case hardness, and resource-bounded symmetry of information (cf. Bauwens–Zimand, *JACM* 2023). Moreover, this exact problem is the **pure computability-theoretic sibling** of `targets/zimand-1206.5184-strong-k-van-lambalgen` (which was cleanly refuted using Gács' theorem `K(K(n)|n) >= log^(2) n - O(1)`!).

## Gate 1 Novelty Verification (`2026-12-10T10:41Z`–`10:51Z`)

- `targets/` collision check: `OK` — no matching slug, author, or arXiv ID `1311.2092` (`zimand-1206.5184-strong-k-van-lambalgen` is a different question from a different paper).
- `tools/novelty_grep.py "1311.2092"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query --no-fail "1311.2092"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2014–2026): Checked `"Bauwens" "open question" "K(C(x)"`, `"K(x) = K(C(x))"`, and Bauwens' 2014–2025 publication list (HSE / ORCID) plus `arXiv:1311.2092v2` (7 May 2014) and NUS 2014 slides (*"Question: K(C(x)) + C(x) = K(x) or K(C(x)|x, K(x)) <= O(1)?"*). No proof or disproof found.
- **Cached primary source:** `tools/.arxiv_cache/eprint/1311.2092/cccContrastingRelating.tex` (`arXiv:1311.2092`, Nov 2013).
