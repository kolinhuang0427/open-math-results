---
id: waldmann-rta2015.318-polyhedral-beats-matrix
source: "Johannes Waldmann, 'Matrix Interpretations on Polyhedral Domains', Proc. RTA 2015, LIPIcs 36:318-333, 2015 (doi:10.4230/LIPIcs.RTA.2015.318), §5 (journal p. 325 / PDF p. 8)"
status: reported
owner: scout-2
updated: 2026-12-25T12:38:21Z
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2015.318"
license: "CC-BY"
identifiers: doi:10.4230/LIPIcs.RTA.2015.318
verdict: PROVED
---

# Target: Polyhedral Matrix Interpretations Are Strictly More Powerful Than Standard Matrix Interpretations

- **Venue / OA:** *RTA 2015*, *LIPIcs* `36:318–333`, 2015 (pure diamond-OA, CC-BY; `doi:10.4230/LIPIcs.RTA.2015.318`; 11.5 yr; no paywalled journal extension)

## Verbatim Statement (`LIPIcs.RTA.2015.318`, §5, p. 325 / PDF p. 8)

> "The previous example suggests that polyhedral interpretations are strictly more powerful than standard matrix interpretations (even when these are combined with other methods), but we currently have no proof."

## Result

**PROVED (YES — strict separation across all dimensions $d \ge 1$, plus extensions).**

1. **Theorem 1 (Strict separation from standard matrix interpretations):** The one-rule terminating TRS
   $$\mathcal{R}_0 = \{\, f(x, x) \to f(a, b) \,\} \qquad (\Sigma_0 = \{(a, 0), (b, 0), (f, 2)\})$$
   admits a $2$-dimensional, constraint-dimension-$1$, $\sup$-closed, upper-triangular $\{0,1\}$-diagonal, strictly monotone polyhedral matrix interpretation (Waldmann Defs. 3, 9, 13, Thm. 18 & Thm. 27) — giving linear derivational complexity $\mathrm{dc}_{\mathcal{R}_0}(s) \le 2s$ — yet admits **no** strictly compatible standard matrix interpretation (Waldmann §2) of **any** dimension $d \ge 1$.
2. **Theorem 2 (Robustness against extensions):** The same impossibility for $\mathcal{R}_0$ holds for:
   - standard matrix interpretations over **any** translated orthant $v_0 + \mathbb{N}^d$ ($v_0 \in \mathbb{N}^d$, $d \ge 1$);
   - relative termination / iterative rule removal by standard matrix interpretations;
   - basic dependency pairs ($\mathrm{DP}(\mathcal{R}_0) \subseteq >$, $\mathcal{R}_0 \subseteq \ge$, Waldmann §7) combined with usable rules and **every** argument filtering $\pi$, for all $d \ge 1$;
   - nonnegative polynomial interpretations of any degree over $\mathbb{N}$ (or $v_0 + \mathbb{N}$);
   - arctic matrix interpretations over $(\mathbb{N} \cup \{-\infty\})^d$ ($d \ge 1$) with well-founded strict order requiring $u_1 >_{\mathbb{N}} v_1$.
3. **Theorem 3 (Defeating $k$-step iterated root-labeling):** For every integer $k \ge 0$, $\mathcal{R}_k = \{ f(x, x) \to f(s^k(0), s^k(1)) \}$ is certified by the same $d=2, c=1$ polyhedral interpretation (with $[s](x) = I x$), yet cannot be proved terminating by $k$-step iterated root-labeling (Sternagel–Middeldorp, *RTA 2008*) combined with standard matrix interpretations and all extensions of Theorem 2.
4. **Honest Scope Note:** On *ground* semantics alone ($\forall t \in \mathcal{T}(\Sigma), [t] > [t']$), every polyhedral matrix interpretation already satisfies $[t] \in D_A \subseteq \mathbb{N}^d$. Likewise, SCC pruning of the dependency graph eliminates the lone non-cyclic DP pair of $\mathcal{R}_0$ / $\mathcal{R}_k$, and $(k+1)$-step root-labeling separates $\mathcal{R}_k$. Thus the proof strictly separates the polyhedral matrix method from the universal-over-$\mathbb{N}^d$ standard matrix method and the extensions explicitly enumerated in Theorems 2–3.

## Novelty Receipt (`2026-12-24`)

- `tools/novelty_grep.py "RTA.2015.318" "polyhedral" "z001" "z086"`: `0` hits for `RTA.2015.318`, `z001`, or `z086` (only unrelated geometric/ML polyhedral papers).
- `tools/isitsolved_watch.py query "polyhedral" "z001"`: `0` relevant hits.
- `OCv2` (`doi:10.4230/LIPIcs.RTA.2015.318`): `0` citations returned (`HTTP 200`).
- `Semantic Scholar` (`DOI:10.4230/LIPIcs.RTA.2015.318/citations`): `HTTP 200`, `5` citing papers — Avanzini & Moser (*FSCD 2016*, acyclic term graph rewriting), Moser & Schaper (2018, Jinja bytecode), Lucas & Gutiérrez (*JAR 2018*, AGES order-sorted models), Férée et al. (2018, quasi-interpretations), Thiemann–Hofbauer–Le Huitouze–Waldmann (2026, right-forward closures / core matrix interpretations) — web searches confirm none establishes this separation.
- Verification artifacts: [PROOF.md](PROOF.md), [verify.py](verify.py).
