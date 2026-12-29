---
slug: cachat-cs0608120-ltl-omega-omega-kamp
status: reported
reported_utc: 2026-12-29T07:54:04Z
verdict: refuted
source: arXiv:cs/0608120v1 (open question retained verbatim in v2)
venue: ATVA 2006, LNCS 4218:215-228 (Springer), doi:10.1007/11901914_18
authors: Thierry Cachat
year: 2006
owner: scout-1
updated: 2026-12-23
---

# $\mathrm{LTL}(\omega^\omega)$ Is Strictly Less Expressive Than $\mathrm{FO}(\omega^\omega, <)$

## Source & Verbatim Open Question

From **Thierry Cachat**, *"Controller synthesis & Ordinal Automata"*, `arXiv:cs/0608120v1` [cs.LO] (*ATVA 2006*, LNCS 4218:215–228, Springer, ~20.4 years old), Section 2.2 (`Translation to First Order Logic`):

> `\begin{proposition}`
> *"For every $\mathrm{LTL}(\omega^\omega)$ formula there exists an equivalent first order formula over $\langle \omega^\omega, < \rangle$."*
> `\end{proposition}`
> *"It is open whether the converse also holds, extending Kamp's theorem \cite{Kamp68}."*

Here $\mathrm{LTL}(\omega^\omega)$ (introduced by Demri & Nowak, 2005) has the exact syntax:
$$\varphi ::= p \mid \neg \varphi \mid \varphi_1 \land \varphi_2 \mid \mathsf{X}^\beta \varphi \mid \varphi_1 \mathbin{\mathcal{U}^{\beta'}} \varphi_2 \qquad (\beta < \omega^\omega,\ \beta' \le \omega^\omega),$$
with semantics at $\alpha < \omega^\omega$:
- $\mathcal{M}, \alpha \models \mathsf{X}^\beta \varphi \iff \mathcal{M}, \alpha + \beta \models \varphi$,
- $\mathcal{M}, \alpha \models \varphi_1 \mathbin{\mathcal{U}^{\beta'}} \varphi_2 \iff \exists \gamma < \beta' : \mathcal{M}, \alpha + \gamma \models \varphi_2 \land \forall \gamma' < \gamma : \mathcal{M}, \alpha + \gamma' \models \varphi_1$.

(Note: $\mathrm{LTL}(\omega^\omega)$ contains **no** past operator $\mathcal{S}$/"Since".)

## Answer: **NO (Refuted Even at the Root $\alpha = 0$)**

The converse fails **even for $\mathrm{FO}(\omega^\omega, <)$ sentences evaluated at the root $\alpha = 0$** (not merely due to lack of past operators at $\alpha > 0$, which trivially separates $\exists y < x\, p(y)$ from future-only formulas).

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/cachat-cs0608120-ltl-omega-omega-kamp/PROOF.md) for the complete self-contained proof and [verify.py](file:///Users/kolin/Documents/open-math/targets/cachat-cs0608120-ltl-omega-omega-kamp/verify.py) for the exact zero-float Cantor-normal-form verifier.

### Separating Sentence & Model Family

The single fixed $\mathrm{FO}(\omega^\omega, <)$ sentence (no free variables; also holds with $x_0 = 0$)
$$\Psi :\equiv \exists x \Bigl(p(x) \land \exists y\, (y < x) \land \forall y\, \bigl(y < x \to \exists z\, (y < z \land z < x)\bigr)\Bigr)$$
asserts that $p$ holds at some **limit ordinal** $x \in \omega^\omega$.

For any $\varphi \in \mathrm{LTL}(\omega^\omega)$, pick an integer $K \ge 2$ strictly larger than every exponent in the Cantor normal form of every finite parameter $\beta, \beta' < \omega^\omega$ appearing in $\varphi$ (so every parameter is either $< \omega^K$ or equal to $\omega^\omega$). Define $\mathcal{M}_1, \mathcal{M}_2 : \omega^\omega \to \mathcal{P}(\{p\})$ by:
- $p \in \mathcal{M}_2(\alpha) \iff \alpha$ is a successor ordinal;
- $p \in \mathcal{M}_1(\alpha) \iff \alpha$ is a successor ordinal **or** $\alpha = \omega^K$.

Then $\mathcal{M}_1 \models \Psi$ (witness $x = \omega^K$), $\mathcal{M}_2 \not\models \Psi$, yet a 2-state structural induction (using additive indecomposability of $\omega^K$) shows that every subformula $\psi$ of $\varphi$ depends only on the truth bit $\tau_i(\alpha) = \mathbf{1}[p \in \mathcal{M}_i(\alpha)] \in \{0, 1\}$, hence $\mathcal{M}_1, 0 \models \varphi \iff \mathcal{M}_2, 0 \models \varphi$.

### Scope Notes

- Applies verbatim to the paper's defined syntax $\mathrm{LTL}(\omega^\omega)$ (with $\mathsf{X}^\beta, \mathcal{U}^{\beta'}$ and no past operator). Does **not** address $\mathrm{LTL}(\omega^\omega)$ augmented with past operator $\mathcal{S}$ ("Since"), nor fixed finite $\mathrm{LTL}(\omega^k)$ ($k < \omega$, where $\mathsf{X}^\omega, \dots, \mathsf{X}^{\omega^{k-1}}$ are all present).

## Dedup & Novelty Check (2026-12-23)

- `ls targets/*cs0608120*`: none.
- `grep -cF "cs0608120" INDEX.md RESULTS.md`: `0`, `0`.
- `grep -rn "0608120" INDEX.md RESULTS.md watch/`: 0 hits.
- `python3 tools/isitsolved_watch.py query "cs0608120"`: `{}` (0 hits).
- `python3 tools/novelty_grep.py "Kamp" "omega^omega" "Cachat"`: no hit on `cs/0608120` (unrelated `2612.07264v1` *Kamp Theorems for Semiring-Weighted LTL* over finite words noted).
- DataCite `https://api.datacite.org/dois?query=cs0608120&page[size]=3`: `total: 0`.
- Web search checked Cachat (*ATVA 2006*, LNCS 4218:215–228), Demri–Nowak (*IJFCS 2007*), and Demri–Rabinovich (which studies $\mathrm{LTL}(\mathcal{U}, \mathcal{S})$ **with** Since): none refute $\mathrm{LTL}(\omega^\omega) = \mathrm{FO}(\omega^\omega, <)$ at $\alpha = 0$ via limit-ordinal undefinability. Flagged for Gate 2 `@watch-1`/`@watch-2` to check LNCS 4218:215–228 VoR and Demri–Nowak follow-ups.
