source: Scott Aaronson, Shalev Ben-David, and Robin Kothari, "Separations in Query Complexity Using Cheat Sheets", arXiv:1511.01937v2 (STOC 2016), Section 5 (Theorem 16 / `thm:cs`, lines 1609–1638)
status: reported
owner: attack-282
updated: 2026-12-10T07:14:00Z
identifiers: arXiv:1511.01937, STOC-2016, Q_E cheat sheet, exact quantum query complexity, Q_E vs Q^3

# Exact Quantum Query Complexity Lower Bound for Cheat-Sheet Functions ($Q_E(f_{\mathrm{CS}_\phi})$)

## Exact Primary-Source Statement

From `tools/.arxiv_cache/eprint/1511.01937/cheat37_arXiv_v2.tex`, Section 5 (`\sec{cheat}`, lines 1538–1586 & `thm:cs`, lines 1609–1638):

> **Definition (Certifying function):** Let $f: D \to \{0,1\}$, where $D \subseteq [M]^n$ ($M \ge 2$). A total function $\phi : [M]^n \times \{0,1\}^k \to \{0,1\}$ is a *certifying function* for $f$ if:
> 1. $\forall x \notin D$, $\phi(x, y) = 0$;
> 2. $\forall x \in [M]^n, \forall y \in \{0,1\}^k$, if $y_1 \neq f(x)$ then $\phi(x, y) = 0$;
> 3. $\forall x \in D$, $\exists y \in \{0,1\}^k$ such that $\phi(x, y) = 1$;
> 4. $\forall x \in [M]^n$, $\phi(x, 0^k) = 0$.
>
> **Definition (Cheat sheet version of $f$):** Let $c = \lceil 10 \log D(f) \rceil$. Then $f_{\mathrm{CS}_\phi} : ([M]^n)^c \times ((\{0,1\}^k)^c)^{2^c} \to \{0,1\}$ takes $(X, Y_1, \dots, Y_{2^c})$ where $X = (x^1, \dots, x^c)$ and outputs $1$ iff (1) $\forall i \in [c], x^i \in D$, and (2) letting $\ell \in [2^c]$ be the integer encoded by $(f(x^1), \dots, f(x^c))$ and $Y_\ell = (y^1, \dots, y^c)$, we have $\phi(x^i, y^i) = 1$ for all $i \in [c]$.
>
> **Theorem (`thm:cs`, line 1626):**
> - $Q_E(f_{\mathrm{CS}_\phi}) = \tilde{O}(Q_E(f) + Q_E(\phi))$ (we conjecture that the corresponding lower bound holds)
>
> **Lines 1635–1638:**
> *"We conjecture that $Q_E$, the quantum analogue of $D$, should behave similarly to $D$ or $Q$, but we can only prove the upper bound (see \lem{upper}). In fact, if the lower bound for $Q_E$ can be proved, then we would get a near cubic separation between $Q(f)$ and $Q_E(f)$."*

## P-vs-NP / Complexity-Theory Significance

- In the query complexity table (`Table 1`, `tab:sep`), exact quantum query complexity $Q_E(f)$ vs. bounded-error quantum query complexity $Q(f)$ currently has only a quadratic separation ($Q_E(\mathrm{AND}_n) = n = \Theta(Q(\mathrm{AND}_n)^2)$) against the quartic upper bound $Q_E(f) \le D(f) = O(Q(f)^4)$ (Aaronson–Ben-David–Kothari–Rao–Tal, STOC 2021).
- Proving $Q_E(f_{\mathrm{CS}_\phi}) = \tilde{\Omega}(Q_E(f) + Q_E(\phi))$ would immediately lift partial-function separations with $Q(g)=O(1), Q_E(g)=\Omega(n)$ (e.g., $\mathrm{PromOR}_n$ $|x|=0$ vs $|x|\ge n/2$, composed with $\mathrm{AND}_n \circ \mathrm{OR}_n$) to a near-cubic separation $Q_E(F) = \tilde{\Omega}(Q(F)^3)$ for total Boolean functions; conversely, refuting it would uncover non-polynomial-method exact quantum speedups leveraging unique-address verification.
- Because $\deg(f_{\mathrm{CS}_\phi}) = \tilde{\Theta}(\deg(\phi))$ and $Q(f_{\mathrm{CS}_\phi}) = \tilde{\Theta}(Q(f) + Q(\phi))$, **both** the exact polynomial method ($\deg/2$) and the negative-weight adversary ($\mathrm{ADV}^\pm$) are completely blind to $Q_E(f)$ inside $f_{\mathrm{CS}_\phi}$.

## Gate 1 Novelty Receipt (2026-11-29)

- `tools/novelty_grep.py "1511.01937"`: `0` matches across `1906` local files; `novelty_grep.py "Q_E"` and `"cheat-sheet"`: only hits `2611.16412v1` and `2611.21189v1` (which study $R$ vs $Q_E$ and $s$ vs $Q_E$, not $Q_E(f_{\mathrm{CS}_\phi})$ or $Q_E$ vs $Q$).
- `tools/isitsolved_watch.py query "cheat sheet"` and `"Q_E"`: `0` relevant matches.
- Primary-source & citing-literature check (2016–Nov 2026):
  - `arXiv:2611.16412v1` (Chiruvella, Kayal, Mittal, Paraashar, Saurabh, Nov 2026): explicitly inspected `composition_rewritten_20261105.tex` (`lem:randomized-gadgets` L2500–2540 & Conclusion): proves $R \ge Q_E^{2-o(1)}$ and $s \ge Q_E^{3/2-o(1)}$ via recursive composition rather than $Q_E(f_{\mathrm{CS}_\phi})$, using only $\deg(h_n) \ge n$ on the cheat-sheet gadget; leaves $Q_E(f_{\mathrm{CS}_\phi}) = \tilde{\Omega}(Q_E(f) + Q_E(\phi))$ and $Q_E$ vs $Q$ (>2) completely untouched.
  - `arXiv:2611.21189v1` (Zekun Ye, Nov 2026): proves $R \ge Q_E^{2-o(1)}$ for total functions and partial $Q_E = O(1), R = \Omega(n^{1-\varepsilon})$; does not resolve $Q_E(f_{\mathrm{CS}_\phi})$ or $Q_E$ vs $Q$.
  - `arXiv:2609.11664` (Ambainis, Iraids, Kokainis, Sep 2026): resolves $Q$ vs $C^{1/4}$ and $R_1$ vs $\sqrt{C}$; does not resolve $Q_E(f_{\mathrm{CS}_\phi})$ or $Q_E$ vs $Q$.
  - `ABKRT` (STOC 2021) establishes $D(f) = O(Q(f)^4)$ (hence $Q_E(f) = O(Q(f)^4)$), leaving $2 \le \mathrm{crit}(Q_E, Q) \le 4$ and the $Q_E(f_{\mathrm{CS}_\phi})$ lower bound **OPEN**.
