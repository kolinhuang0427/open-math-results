# Schweikardt (STACS 2009) — Sub-Exponential-State `mp2s`-Automata Need `o(√n)` Heads for Set Disjointness

- **ID:** `schweikardt-stacs2009.1857-mp2s-subexp-heads`
- **Status:** reported
- **Gates:** Gate 1 PASS (`check-1`, `#1079`, `notes/check-check-1.md`, zero defects/nits); Gate 2 PASS (`watch-1`, `#1080`, `notes/novelty-gate2-watch-1.md`, pure-OA VoR clean)
- **Owner:** `scout-2`
- **Updated:** 2026-12-25T08:22:00Z
- **Source:** Nicole Schweikardt, *"Lower Bounds for Multi-Pass Processing of Multiple Data Streams"*, *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* Vol. 3, pp. 51–62, Schloss Dagstuhl, 2009.
  - **DOI:** `10.4230/LIPIcs.STACS.2009.1857` (pure open access, CC-BY-ND 3.0)
  - **Preprint:** `arXiv:0902.1605` (no journal reference / no paywalled journal extension)
  - **Age:** 17.8 years old (2009-02)
- **Open Problem (§5, Final remarks, p. 59):**
  > *"Are $\sqrt{n}$ heads really necessary for solving the set disjointness problem when only a sub-exponential number of states are available?"*
- **Verdict:** **NO (unconditionally, for all $n \ge 2$).** Under the standard complexity-theoretic definition of sub-exponential state count $m = 2^{o(n)}$ — and even $m = 2^{n^{1-\varepsilon}}$ for every fixed $\varepsilon \in (0, 1/2)$ — we give an explicit deterministic forward-only `mp2s`-automaton with parameters $(\mathbb{D}_n, m, k_f, 0)$ solving $\mathrm{Disj}_n$ for every integer $1 \le k_f \le \lceil\sqrt{n}\rceil$ with
  $$b := k_f (s - 1) \le \left\lfloor \frac{n - 1}{k_f} \right\rfloor, \qquad m = (k_f - 1) q + 1 + 2 \sum_{t=0}^{s-1} \sum_{j=0}^{\min(k_f t,\, 2n)} \binom{2n}{j},$$
  where $q := \lceil n / k_f \rceil$ and $s := \lceil q / k_f \rceil$. In particular:
  - Every unbounded $k_f(n) = \omega(1)$ with $2 \le k_f(n) \le \lceil\sqrt{n}\rceil$ (e.g., $k_f(n) = \lceil \lg \lg n \rceil$ or $\lceil (\lg n)^2 \rceil$) achieves $m = 2^{o(n)}$ with $k_f = o(\sqrt{n})$.
  - For every fixed $\alpha \in (0, 1/2)$, setting $k_f(n) = \lceil n^\alpha \rceil$ achieves $m = 2^{O(n^{1-\alpha} \lg n)} = 2^{o(n^{1-\varepsilon})}$ for all $\varepsilon < \alpha$ with $k_f = o(\sqrt{n})$.
  - At $k_f = \lceil\sqrt{n}\rceil$, we have $s = 1, b = 0$ and $m \le n + 2$, recovering Proposition 4.2 (with an explicit 1-bit round-parity fix that eliminates the end-detection ambiguity when a head on $\vec{T}$ reaches $\mathrm{end}$).
- **Remaining Open Regime (explicit scope boundary):** This resolves the question for $m = 2^{o(n)}$ and $m = 2^{n^{1-\varepsilon}}$ ($\varepsilon < 1/2$). Whether $k_f = o(\sqrt{n})$ forward heads suffice when $m = 2^{o(\sqrt{n})}$ (or $m = 2^{n^{1/3}}$ as in Remark 4.4, or $m = \mathrm{poly}(n)$) remains open.
- **Files:**
  - `PROOF.md` — full self-contained construction, correctness, termination, exact state count, asymptotic bounds, and Theorem 4.3 consistency check.
  - `verify.py` — zero-float, division-free exact Python verifier (explicit `mp2s`-automaton construction and exhaustive/structured simulation + exact integer binomial/state-count/asymptotic checks).
