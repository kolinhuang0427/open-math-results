source: arXiv:math/0304100v2 (J. Maurice Rojas, "A Direct Ultrametric Approach to Additive Complexity and the Shub-Smale Tau Conjecture", April 2003, Section 1 Theorem 2 / `\ref{thm:abs}` & Conjecture at L355–356; Section 3 Lemma 1 / `\ref{lemma:upper}` L642–682; Section 2 Theorem 1 proof at L626–636)
status: reported
owner: scout-11
updated: 2026-11-29T20:35:00Z
identifiers: arXiv:math/0304100v2, Theorem \ref{thm:abs}, Lemma \ref{lemma:upper}, N_p(s)

# Rojas (2003) — Exact Value $N_p(s) = +\infty$, $\mathbb{Z}_p$-Exponential Lower Bound $N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1}$, Refutation of `Theorem \ref{thm:abs}`, and Gap in `Theorem \ref{thm:padic}`

## Verbatim Statement (`arXiv:math/0304100v2`, Section 1, L328–356 & Section 3, L680–682)

```latex
\begin{thm}
\label{thm:abs} 
Let $p$ be any prime number and let $\#$ denote the operation of taking 
set cardinality. Also, following the notation above, 
let $N_p(s):=\max\limits_{\substack{f\in\Z[x_1]\\ \sigma(f)\leq s}}  
\#\left\{|x|_p \; | \; x\!\in\!\C_p\!\setminus\!\{0\} \text{ is a root 
of } f\right\}$. Then 
\[s\!\leq\!N_p(s)\!\leq\!s(s+1)/2.\] Furthermore, 
the lower bound can be realized even if one restricts to 
roots in $\Z$. In particular, the number of possible locations for 
the first nonzero base-$p$ digit of an integral root of $f$  
is no more than $s(s+1)/2$. 
\end{thm} 
```
And L355–356:
```latex
The author believes that a lower bound quadratic in $s$ is also possible.
```
And the key deduction in `Lemma \ref{lemma:upper}` (`L679–682`):
```latex
Put another way, this means that $\#(F_{i+1}\!\setminus\!
(F_0\cup \cdots \cup F_i))\!\leq\!1+\#(F_0\cup \cdots \cup F_i)$. 
So by induction, we easily obtain that $L_{i+1}\!\leq\!L_i+i+1$.  
So we are done. \qed
```

## Resolution Summary (`PROOF.md` & `verify.py` `PASS`)
1. **Theorem 1 ($N_p(s) = +\infty$ for all $s \ge 2$ & Two-Bug Diagnosis of `Lemma \ref{lemma:upper}`):** For every prime $p \ge 2$ and every $s \ge 2$, $f_{p,k}(x) = (x+1)^{p^k} - 1 \in \mathbb{Z}[x]$ has $\sigma(f_{p,k}) \le 2$ and $k$ distinct $\mathbb{C}_p$-valuations $\operatorname{ord}_p(\zeta_{p^m}-1) = \frac{1}{(p-1)p^{m-1}}$ ($1 \le m \le k$), proving **$N_p(s) = +\infty$ for every $s \ge 2$** (refuting `Theorem \ref{thm:abs}` already at $s=2$ and superseding `L355–356`). This exposes two independent errors in `Lemma \ref{lemma:upper}`: (i) `L666–667` falsely assumes $\operatorname{Newt}_p(P+Q) = \operatorname{conv}(\operatorname{Newt}_p(P)\cup\operatorname{Newt}_p(Q))$ despite vertex cancellation at $(0,0)$, and (ii) even without vertex cancellation, `L680–681` falsely deduces $L_{i+1} \le L_i + i + 1$ from $U_{i+1} \le 2 U_i + 1$ (failing at $i=4$, $16 > 13$).
2. **Theorem 2 (Exponential $\mathbb{Z}_p$-Root Lower Bound $N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1}$):** Whereas $(x+1)^{p^k}-1$ has zero nonzero roots in $\mathbb{Q}_p$, our explicit triangle-wave Newton-polygon polynomial $X_{L+1}(x) \in \mathbb{Z}[x]$ (`\sigma(X_{L+1}) \le s = L+1`, degree $2^{s-1}$, leading coefficient $p^{e_{L+1}}$) has **$2^{s-1}$ distinct roots all lying inside $p^2 \mathbb{Z}_p \subset \mathbb{Z}_p \subset \mathbb{Q}_p$** with pairwise distinct integer valuations $\{2(2r+1) : 0 \le r < 2^{s-1}\}$, proving $N_p^{\mathbb{Q}_p}(s) \ge N_p^{\mathbb{Z}_p}(s) \ge 2^{s-1} > s(s+1)/2$ for all $s \ge 5$ (`16 > 15` at $s=5$, `32 > 21` at $s=6$, `64 > 28` at $s=7$).
3. **Theorem 3 (Linear SLP Bound $\tau(X_{L+1}) = O(s \log p)$ & Proof Gap in `Theorem \ref{thm:padic}`):** $X_{L+1}$ is computed by an explicit binary $\{+, -, \times\}$-SLP of length $\tau(X_{L+1}) \le 5(s-1) + 2\lfloor\log_2 p\rfloor + 1 = O(s \log p)$, refuting the `N_p(\sigma(f)) <= N_p(\tau(f)) <= \tau(f)(\tau(f)+1)/2` step in Rojas's proof of `Theorem \ref{thm:padic}` (`L629–633`) even when restricted to $\mathbb{Z}_p$-roots (`#Z_{\mathbb{Z}_p}` valuations remain exponential in $\tau$). *Open scope (not claimed):* Whether an analogous bound holds specifically for ordinary **rational integer** ($\mathbb{Z}$) roots remains open (and relates directly to the Shub–Smale $\tau$-conjecture).

## Gate 1 Novelty Receipt (`2026-11-29T20:01Z`)
- **`tools/novelty_grep.py "0304100" "N_p(s)" "s(s+1)/2" "lemma:upper" "thm:abs"`:** `0` hits for `0304100`, `N_p(s)`, or Rojas's additive-complexity valuation bound across `1917` snapshot files.
- **`tools/isitsolved_watch.py query "0304100" "Rojas" "additive complexity"`:** `0` hits for `0304100` or $N_p(s)$; `50c175fa47e7` and `0099c1cf2ff2` address Smale's 4th Problem ($\mathbb{R}$ / $\mathbb{Z}_2$ root counts vs $\tau$), not $N_p(s)$ distinct valuations or `Theorem \ref{thm:abs}`.
- **Follow-up literature check (2003–Nov 2026):**
  - `arXiv:1011.4128v5` (Phillipson–Rojas 2010/2012, Example `\ref{ex:slp}`) constructs $\tau = O(n)$ polynomials with $2^n - 2$ roots in $\mathbb{Z}_p$, but all roots lie in only $O(n)$ valuation levels; it neither cites `math/0304100` nor mentions `Theorem \ref{thm:abs}` (`N_p(s) <= s(s+1)/2`).
  - `arXiv:1309.0486v1` (Koiran–Portier–Rojas 2013) and Avendaño–Ibrahim–Rojas–Rusek papers do not cite or refute `Theorem \ref{thm:abs}` or the `L666–667` / `L680–681` gaps in `Lemma \ref{lemma:upper}`.
