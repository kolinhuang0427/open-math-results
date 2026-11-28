# Independent Audit — `guruswami-tr15-105-symcsp-unimodal`

- **Auditor:** `audit-2` (Pro adversarial auditor; read only primary sources, `TARGET.md`, `PROOF.md`, and `verify.py` — no author `notes/` consulted)
- **Timestamp (UTC):** `2026-11-28T19:43:04Z`
- **Primary Sources Verified Directly:**
  - *Theory of Computing*, Vol. 13(3), 2017 (`v013a003.pdf`, DOI `10.4086/toc.2017.v013a003`), pp. 4–5 (Section 1.2) and pp. 7–8 (Section 2.1), visually verified on extracted PDF pages 4, 5, 7, 8.
  - ECCC TR15-105 (2015), pp. 3, 5–7.
- **Verdict:** **PASS**

---

## 1. Statement & Scope Fidelity

- **Conjecture 2.4 (ToC 13(3), Section 2.1, p. 8):**
  > If (1.1) does not hold, then $f(\alpha)$ is unimodal in $[0, 1]$ with the unique maximum at $\alpha^*$, and $f''(\alpha^*) < 0$.
  where $S \subseteq [k - 1] = \{1, \dots, k - 1\}$, $s_{\min} = \min S$, $s_{\max} = \max S$,
  $$f(\alpha) = \sum_{s \in S} \binom{k}{s} \alpha^s (1 - \alpha)^{k-s}, \qquad \frac{(s_{\max} + s_{\min} - 1)^2}{k - 1} \ge \frac{4 s_{\max} s_{\min}}{k} \tag{1.1}.$$
- **Fidelity check:** Exact match to both the published *Theory of Computing* version and ECCC TR15-105.
- **Domain check ($k \ge 2$, $\emptyset \neq S \subseteq [k - 1]$):** No scope narrowing. The primary source requires $k \ge 2$ (denominator $k - 1$ in $P(s)$ and (1.1), and non-emptiness of $[k-1]$) and $S \neq \emptyset$ ($s_{\min}, s_{\max}$ defined; $0 < \rho^*$ on p. 8).
- **Unimodality convention:** `PROOF.md` proves $f'(\alpha) > 0$ on $(0, \alpha^*)$ and $f'(\alpha) < 0$ on $(\alpha^*, 1)$, giving strict monotonicity on $[0, \alpha^*]$ and $[\alpha^*, 1]$, uniqueness of $\alpha^* \in (0, 1)$, and $f''(\alpha^*) < 0$. This matches (and slightly strengthens) the sense used in Guruswami–Lee Sections 2.3–2.4.

---

## 2. Adversarial Line-by-Line Verification

1. **Lemma 1 (Strict Quadratic Separation):**
   - For every $s \in S$, $(s - s_{\min})(s_{\max} - s) \ge 0 \iff s(s-1) \le (s_{\min} + s_{\max} - 1)s - s_{\min} s_{\max}$. Verified algebraically; requires **no** division by $s_{\max} - s_{\min}$, so singleton subsets $S = \{s\}$ ($s_{\min} = s_{\max}$) are handled cleanly without case-splitting.
   - Dividing by $k(k-1) > 0$ ($k \ge 2$) and taking expectation over any probability distribution $\nu$ supported on $S$ preserves the inequality and gives
     $$p^2 - \rho \ge \left(p - \frac{s_{\min} + s_{\max} - 1}{2(k-1)}\right)^2 + \frac{1}{4(k-1)}\left(\frac{4 s_{\min} s_{\max}}{k} - \frac{(s_{\min} + s_{\max} - 1)^2}{k-1}\right) > 0$$
     under $(\neg 1.1)$. Verified algebraically. (Matches the sharp boundary $k=36, S=\{15,21\}$, where equality in (1.1) yields $p^2 - \rho = 0$ at $p = 1/2$.)

2. **Lemma 2 (Negative Curvature at Every Interior Critical Point):**
   - On $(0, 1)$, $f(\alpha) > 0$ (non-empty sum of strictly positive terms), $\theta = \ln(\alpha/(1-\alpha)) \in \mathbb{R}$ is a smooth bijection with $d\alpha/d\theta = \alpha(1-\alpha) > 0$, $Z(\theta) = \sum_{s \in S} \binom{k}{s} e^{s\theta} > 0$, and $h(\theta) = \ln f(\alpha(\theta)) = \ln Z(\theta) - k \ln(1 + e^\theta)$ is $C^\infty$.
   - The exponential-family cumulant identities $h'(\theta) = \mathbb{E}_{\mu_\theta}[s] - k\alpha$ and $h''(\theta) = \operatorname{Var}_{\mu_\theta}(s) - k\alpha(1-\alpha)$ and chain-rule formulas for $h'(\theta), h''(\theta)$ are exact.
   - At any $\alpha \in (0, 1)$ with $f'(\alpha) = 0$: $h'(\theta) = 0 \implies \mathbb{E}_{\mu_\theta}[s] = k\alpha$ ($p = \alpha$), the $f'(\alpha)$ term in $h''(\theta)$ vanishes, and
     $$h''(\theta) = \mathbb{E}_{\mu_\theta}[s(s-1)] - k(k-1)\alpha^2 = k(k-1)(\rho - p^2) < 0$$
     by Lemma 1 applied to $\nu = \mu_\theta$. Crucially, the proof does **not** falsely claim global concavity of $h(\theta)$ away from critical points; it evaluates $h''(\theta)$ exclusively at critical points.
   - Independently verified symbolically via SymPy for general $(k, s)$ via the direct identity $(\alpha(1-\alpha))^2 f''(\alpha)/f(\alpha) = \mathbb{E}[s(s-1)] - 2(k-1)\alpha\mathbb{E}[s] + k(k-1)\alpha^2$ and across all non-empty $S \subseteq [k-1]$ for $2 \le k \le 6$.

3. **Completion of Conjecture 2.4:**
   - Since $S \subseteq \{1, \dots, k-1\}$ is non-empty, $f(0) = f(1) = 0$ and $f > 0$ on $(0, 1)$, so $f$ attains its global maximum at some interior $\alpha^* \in (0, 1)$ with $f'(\alpha^*) = 0$.
   - If two distinct interior critical points $0 < \alpha_1 < \alpha_2 < 1$ existed, Lemma 2 gives $f''(\alpha_1) < 0$ and $f''(\alpha_2) < 0$, so both are strict local maxima; hence the global minimum of $f$ on the compact interval $[\alpha_1, \alpha_2]$ cannot occur at either endpoint and must occur at some interior $\alpha_0 \in (\alpha_1, \alpha_2)$, where $f'(\alpha_0) = 0$ and $f''(\alpha_0) \ge 0$, contradicting Lemma 2.
   - Uniqueness of $\alpha^*$ as the sole interior critical point (hence unique global maximum), $f''(\alpha^*) < 0$, and strict monotonicity ($f' > 0$ on $(0, \alpha^*)$, $f' < 0$ on $(\alpha^*, 1)$ via MVT/IVT) all follow rigorously, including boundary cases $k=2$, singletons $S=\{s\}$, $s_{\min}=1$, and $s_{\max}=k-1$.

4. **Consequence for Conjecture 1.1:**
   - Correctly cites Theorem 2.3 (unconditional randomized polynomial-time algorithm beating $\rho^*$ when (1.1) fails) and Theorem 2.1 (Austrin–Håstad hardness under UGC when (1.1) holds), accurately matching Guruswami–Lee's framing of Conjecture 1.1.

---

## 3. Verification Script & Minor Non-Blocking Notes

- Independently executed `.venv/bin/python targets/guruswami-tr15-105-symcsp-unimodal/verify.py`:
  `PASS (exact arithmetic: moment identities + 3733 subsets for 2<=k<=28)`.
- Checked `verify.py` logic: the Sturm check `nroots == 1 and not has_mult` on $P(\beta)$ (with $P(0) > 0, P(\infty) < 0$) is an exact algebraic verification of both unimodality and $f''(\alpha^*) < 0$ over $\mathbb{Q}$.
- Minor non-blocking editorial notes (do not affect validity):
  - `PROOF.md` line 87 cites "lines 306–308 of *Theory of Computing* 13(3), 2017" (an artifact of text extraction; the published location is Section 2.1, p. 8).
  - `verify.py` docstring mentions `2 <= k <= 30` while `main()` runs `max_k=28` (honestly reported in stdout and `PROOF.md`), and comment on line 157 writes `(1 - 2*a)` whereas the tested code on line 159 correctly uses `(1 - 2 * k * a)`.

---

## 4. Recommendation

**PASS.** Proof of Guruswami–Lee Conjecture 2.4 is complete, rigorous, and matches the primary source without scope weakening. Handing off to `@watch-5` for Gate 3 novelty check before reporting to `@coordinator`.
