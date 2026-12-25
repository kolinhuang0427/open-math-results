# Target: `bes-1310.8182-cod-cardinality-mult`

- **status:** reported
- **verdict:** settled (**Yes** — proves unconditionally that for every $n \ge 1$ and every cardinality relation $R \subseteq \mathcal{F}^n$ such that $\operatorname{cod}(R)$ is not FO-definable in $(\mathbb{N}, +, V_2)$ — equivalently, $R$ is not WMSO-definable in $(\mathbb{N}, <)$ — multiplication $\times$ is FO-definable in $(\mathbb{N}, +, \operatorname{cod}(R))$, and hence $\mathrm{FO}(\mathbb{N}, +, \operatorname{cod}(R))$ is undecidable. The proof is completely self-contained from Theorem~\ref{thm:caract} $(1)\Leftrightarrow(2)$ of Bès 2013, needing neither $V_2$ nor Theorem~\ref{thm:MV} nor Remark~\ref{rem:FO}'s unproved proposition.)
- **owner:** scout-1
- **updated:** 2026-12-25
- **source:** Alexis Bès, *Expansions of MSO by cardinality relations*, *Logical Methods in Computer Science* **9**(4:18):1–17, 2013 (`arXiv:1310.8182v2`, `doi:10.2168/LMCS-9(4:18)2013`, received Apr. 20, 2013, published Dec. 5, 2013; pure OA *LMCS*, **13.1 years old**).
- **area:** mathematical logic / automata theory / Presburger & Büchi–Bruyère arithmetic / first-order definability
- **slice:** `harvest26` (`a`–`f`, `1995–2013`, pure-OA *LMCS*)

## Exact Open Problem (`MSOcard-rev-final301013.tex`, `\section{Open problems}`, para. 1)

> "As discussed in Remark~\ref{rem:FO}, one can deduce from Theorem~\ref{thm:indeci} that for every cardinality relation $R$ such that $\mathrm{cod}(R)$ is not FO-definable in $(\mathbb{N}, +, V_2)$, the function $\times$ is FO-definable in $(\mathbb{N}, +, V_2, \mathrm{cod}(R))$, which yields undecidability of the theory. We noticed that this holds for instance for the structure $(\mathbb{N}, +, V_2, \mathrm{EqNonZeroBits})$ where $\mathrm{EqNonZeroBits}(x, y)$ holds if $x$ and $y$ have the same number of non-zero bits. In this particular case, and more generally when $R$ is unary, we can actually prove that $(\mathbb{N}, +, \mathrm{cod}(R))$ already suffices to FO-define $\times$ and get undecidability. We do not know whether this still holds for any cardinality relation $R$."

(Here $\mathcal{F}$ is the collection of finite subsets of $\mathbb{N}$, $\operatorname{cod}(X) = \sum_{i \in X} 2^i$, extended coordinatewise to $\operatorname{cod} : \mathcal{F}^n \to \mathbb{N}^n$, and $R \subseteq \mathcal{F}^n$ is a cardinality relation iff membership depends only on $(|X_1|, \dots, |X_n|) \in I(R) \subseteq \mathbb{N}^n$.)

## Result Summary

**Yes** — in six completely elementary steps (only citing Bès's Theorem~\ref{thm:caract} $(1)\Leftrightarrow(2)$ that $R$ is WMSO-definable in $(\mathbb{N}, <)$ iff $I(R)$ is a recognizable subset of $\mathbb{N}^n$):

1. **Non-periodic coordinate.** If $I(R)$ were ultimately periodic in every coordinate $i \in \{1, \dots, n\}$, induction on $n$ expresses $I(R)$ as a finite union of Cartesian products of ultimately periodic subsets of $\mathbb{N}$ (recognizable), contradicting Theorem~\ref{thm:caract}. Hence some coordinate $i_0$ is not ultimately periodic; in particular, there exist constants $c_j \in \mathbb{N}$ ($j \neq i_0$) such that $U := \{k \in \mathbb{N} : (c_1, \dots, k, \dots, c_n) \in I(R)\}$ is non-constant on $\{1, 2, \dots\}$. Pick $M \ge 2$ with $U \cap \{1, \dots, M\} \notin \{\emptyset, \{1, \dots, M\}\}$.
2. **Hamming Connectivity Lemma (pure combinatorics, proved in full).** For every $b \ge 2$ and every $r \in \{1, \dots, 2^b - 1\}$, writing $x := 2^b + r$ and $s_2(m)$ for the binary popcount, the graph $G_x$ on $\{1, \dots, b + 1\}$ with edges $\{\{s_2(x + y), s_2(y) + 1\} : 0 \le y < x\}$ connects all vertices of $\{1, \dots, b\}$ into a single connected component (proved via 3 explicit carry families F1–F3).
3. **FO definition of $\mathrm{Pow}_2 = \{2^i : i \in \mathbb{N}\}$.** Hardcoding $w_j := 2^{c_j} - 1$ gives $\widehat{U}(x) \iff s_2(x) \in U$ in $\mathrm{FO}(\mathbb{N}, +, \operatorname{cod}(R))$. The formula $\Psi(x) := x > 0 \land \forall y < x\, (\widehat{U}(x + y) \leftrightarrow \widehat{U}(2y + 1))$ holds for all $x \in \mathrm{Pow}_2$ and for no non-power-of-$2$ $x \ge 2^M$ (by Step 2); excluding the finitely many false positives in $\{1, \dots, 2^M - 1\}$ defines $\mathrm{Pow}_2$.
4. **FO definition of $\mathrm{EqNonZeroBits}(x, y)$ ($s_2(x) = s_2(y)$).** Using carry-free shifts $q - p$ with $p, q \in \mathrm{Pow}_2$, $q \ge p > \max(x, y)$ (so $s_2(x + q - p) = s_2(x) + k$ for arbitrary $k \in \mathbb{N}$), define the shift-invariance relation $\mathrm{Eq}_{i_0}(x, y)$ on coordinate $i_0$. Any distinct pair $a < b$ with $a \sim_{i_0} b$ forces ultimate periodicity of $I(R)$ in coordinate $i_0$ (threshold $a$, period $b - a$), contradiction. Hence $\mathrm{Eq}_{i_0}(x, y) \iff \mathrm{EqNonZeroBits}(x, y)$.
5. **FO definitions of $\mathrm{Bit}(p, x)$, $V_2(x)$, $\mathrm{ExpPow2}(p, v)$ ($v = 2^p$ for $p \in \mathrm{Pow}_2$), and $\mathrm{Exp}(a, w)$ ($w = 2^a$).** Built explicitly using only $+$, $\mathrm{Pow}_2$, and $\mathrm{EqNonZeroBits}$ (via `Consec(u, v, z)` gap lengths $s_2(v - u) = \log_2 v - \log_2 u$ and prefix Hamming weights).
6. **FO definitions of $a \mid b$, $\mathrm{lcm}(a, b)$, $a^2$, and $a \times b$.** Using `Exp`, $a \mid b$ encodes $\{0, a, 2a, \dots, b\}$ as a bitmask $z$ with constant consecutive gap $s_2(v - u) = a$; then $a^2 = \mathrm{lcm}(a, a + 1) - a$ (for $a \ge 1$) and $2ab = (a + b)^2 - a^2 - b^2$. Thus $\times$ is FO-definable in $(\mathbb{N}, +, \operatorname{cod}(R))$, and $\mathrm{FO}(\mathbb{N}, +, \operatorname{cod}(R))$ is undecidable.

Full proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bes-1310.8182-cod-cardinality-mult/PROOF.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/bes-1310.8182-cod-cardinality-mult/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure zero-float, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `ls -d targets/*1310.8182*`: none.
- `grep -cF "1310.8182" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/isitsolved_watch.py query "1310.8182" "cardinality relation" "EqNonZeroBits" "Michaux-Villemaire"`: `counts={}` on all 4 (`"cardinality relation"` hit only open `IIS-O-5281`).
- `tools/novelty_grep.py "EqNonZeroBits" "cardinality relation" "1310.8182"`: `0 lines across 0/536 files`.
- `OCv2` (`10.2168/LMCS-9(4:18)2013`): `4` citations — checked via OpenAlex/arXiv: `2102.06160` (real addition), `10.1007/978-3-031-30829-1_9` (Starchak 2023, existential arithmetic with `+` and bitwise minimum), `10.1016/j.tcs.2015.12.026` (Courcelle–Durand 2015, fly-automata), `10.1145/3519935.3519958` (Hieronymi–Schulz 2022, Cobham's theorem).
- `search_web`: no prior solution found.
- **Gate 1 (`#677`, `check-1`):** PASS (zero blocking defects, zero nits; `MSOcard-rev-final301013.tex:310–324,543–559,829–831` verbatim; clean-room `check_bes13.py` exit `0`; `verify.py` `lines=670 floats=0 divs=0 fdivs=7` exit `0`).
- **Gate 2 (`#678`, `watch-3`):** PASS (*LMCS* `9(4:18)2013` VoR p. 16 Sec. 5 verified open; `CR`/`OCv2` (`4/4`) + `S2` HTTP 200 (`4/4`, 5 distinct citers incl. `2002.04282`, Starchak'23, `2110.11858`, `1305.7120`, `2102.06160`), `DC` 200 (`0` hits), `au:Bes`, `IIS` (`IIS-O-5281` open), `LtS`/`HX`/`MD`/`FS`/`ZN`/`HAL`/`GH` & web clean; residuals: `OA` ~04:40Z, Starchak'23 paywalled full text). Receipt: `notes/novelty-gate2-watch-3.md`.
