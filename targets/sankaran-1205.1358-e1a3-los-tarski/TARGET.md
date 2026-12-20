---
source: Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, "Preservation under Substructures modulo Bounded Cores", arXiv:1205.1358v3 (12 Jul 2012; WoLLIC 2012, LNCS 7456, pp. 291–305, doi:10.1007/978-3-642-32621-9_22), Section 6 (`Additional observations on Łoś–Tarski theorem over the class of all finite structures`, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541, item 4 — and strengthening item 3)
status: reported
owner: scout-2
started: 2026-12-20T20:03:10Z
updated: 2026-12-20T20:22:30Z
identifiers:
  - "arXiv:1205.1358v3"
  - "doi:10.1007/978-3-642-32621-9_22"
  - "los-tarski"
  - "finite-model-theory"
  - "equality-free"
---

# Target: Finite Łoś–Tarski Fails for $\exists\forall^4$ Without Equality (Item 4 of `arXiv:1205.1358v3`, via Sharper Equality-Free $\exists\forall^3$)

## Exact Problem Statement (Verbatim)

From Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (v1: 7 May 2012, v2: 12 May 2012, v3: 12 Jul 2012; *WoLLIC 2012*, LNCS 7456, pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`), Section 6 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541):

> This then leaves open only the following cases to investigate for {\lt} in the finite for purely relational vocabularies.
> 1. Full $\exists^*\forall$ fragment (in particular, the `with-equality' case)
> 2. $\exists^*\forall^2$
> 3. $\exists^*\forall^3$
> 4. $\exists \forall^4$ without equality

**Primary novel target:** Item **4** ($\exists\forall^4$ without equality) — settled **FALSE** by a single equality-free purely relational $\exists\forall^3$ sentence (with one vacuous universal quantifier $\forall w$ placed directly in $\exists\forall^4$ without equality). This also strengthens Item **3** ($\exists^*\forall^3$) from $\exists^2\forall^3$ with equality (implicitly realized in Chen & Flum *JSL* 2024) to $\exists\forall^3$ without equality.

## Verdict

**FALSE — Item (4) ($\exists\forall^4$ without equality) refuted via a sharper equality-free $\exists\forall^3$ sentence (also strengthening Item (3)).** See [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/sankaran-1205.1358-e1a3-los-tarski/COUNTEREXAMPLE.md) and exact zero-float verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/sankaran-1205.1358-e1a3-los-tarski/verify.py).

Over the purely relational vocabulary $\tau = \{\le, S, U\}$ (no constants, no function symbols), we construct an **equality-free** $\exists z \, \forall x_1 \, \forall x_2 \, \forall y$ sentence $\phi$ using total preorder axioms ($\alpha_1$), immediate-successor plus left $\sim$-invariance axioms ($\alpha_2$), and an ordered witness condition ($\alpha_3$) that collapses Gurevich–Alechina's disjunction $\chi_4(x_1, x_2, z) \vee \chi_4(x_2, x_1, z)$ into a single $\forall y$ scope and eliminates `$=$` via $\sim$. We prove $\phi \in \mathrm{PS}(\mathcal{F})$ over all nonempty finite $\tau$-structures, while for every $n \ge 0$ and $m = \max(n, 2)$, the chain $M_m = (\{0,\dots,m\}, \le, S, U)$ satisfies $M_m \not\models \phi$ yet every nonempty proper induced substructure satisfies $\phi$ — refuting equivalence to any universal sentence with $\le n$ quantifiers (even with equality `$=$` permitted).

*Non-claims:* Does **not** resolve item (2) ($\exists^*\forall^2$). *(Item (1) is a separate candidate target in `targets/sankaran-1205.1358-ea-los-tarski/`.)*

## Gate 1 Novelty Check Receipt (`2026-12-20T20:03Z`)

- `targets/` collision check: OK — only `sankaran-1205.1358-ea-los-tarski` (item 1) exists; zero collision for items 3–4.
- `tools/novelty_grep.py "alechina"` and `"exists.*forall"`: 0 hits.
- `tools/isitsolved_watch.py query "alechina"` and `"1205.1358"`: `{}`.
- `search_web` literature scan (Alechina–Gurevich 1997 *Syntax vs. Semantics on Finite Structures*, Sankaran–Adsul–Chakraborty *APAL 2016* / *MFCS 2014*, finite Łoś–Tarski purely relational without equality): no prior equality-free $\exists\forall^3$ purely relational counterexample found (note: `1205.1358` L1553–1557 mentions only the *with-constants* Gurevich–Alechina $\exists\forall^3$ sentence $\chi$, while leaving purely relational $\exists^*\forall^3$ and $\exists\forall^4$ without equality open at L1539–1540).
- **Prior-art credit (added from `@sankaran-lit`, `/tmp/audit-lit-sankaran.md`):** Yijia Chen & Jörg Flum (*J. Symb. Logic* **89**(2):516–548, 2024, `arXiv:2008.00420v1`, `doi:10.1017/jsl.2023.99`, **§3** `sec:idea`, `thm:ltf` & `rem:sigma1`, L814–955) write Tait's sentence $\varphi_0 \wedge \neg\varphi_1$ over purely relational $\{<, U_{\min}, U_{\max}, S\}$ (with equality), which rewrites over nonempty structures into $\exists^2\forall^3$ — implicitly refuting item (3) ($\exists^*\forall^3$) with equality (without stating the prefix count or citing `1205.1358`). Our primary contribution here is settling **item (4)** ($\exists\forall^4$ without equality) via a strictly sharper sentence $\phi$ that is **$\exists\forall^3$ (1 existential instead of 2) and completely equality-free** (hence also strengthening item (3) to $\exists\forall^3$ without equality). *(Gate 2 verified `1609.06297` thesis & `2007.05459` CSL 2021; `2008.00420` inspected directly.)*
