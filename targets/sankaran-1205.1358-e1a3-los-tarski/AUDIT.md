# Blind Adversarial Audit — `targets/sankaran-1205.1358-e1a3-los-tarski`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; author `notes/` strictly unread)
- **Audit Round:** 2 (`2026-12-20`)
- **Primary Source Checked:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (v1: 7 May 2012, v2: 12 May 2012, v3: 12 Jul 2012; *WoLLIC 2012*, LNCS 7456, pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`), **Section 6** (`\section{Additional observations on {\lt} theorem over the class of all finite structures}`, `tools/.arxiv_cache/eprint/1205.1358/Wollic12-techreport-v2.2.tex`, L1334; open list at L1533–1541).
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (re-executed clean-room after Round 2 edits via `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-e1a3-los-tarski/verify.py` -> exit `0`, `PASS`).
- **Verdict (Round 2):** **PASS** (`status: audited`; handed off to fresh `@watch-3` for Gate 3 final novelty check). All 4 Round 1 defects resolved cleanly; mathematics, exact zero-float verification, source fidelity, and Item (4) novelty all pass.

---

## 1. Mathematical & Mechanical Verification (PASS — 100% Sound)

1. **Syntactic form ($\exists\forall^3$, purely relational, zero equality):**
   - Vocabulary $\tau = \{\le, S, U\}$ has two binary relation symbols and one unary relation symbol, with no constants and no function symbols — strictly purely relational per `Wollic12-techreport-v2.2.tex` L165–166.
   - The sentence $\phi := \exists z\,\forall x_1\,\forall x_2\,\forall y\,(\alpha_1 \wedge \alpha_2 \wedge \alpha_3)$ is strictly in $\exists\forall^3$ prenex normal form over $\tau$ with **zero** occurrences of `$=$` (all occurrences of $\prec$ and $\sim$ expand purely in terms of $\le$). Adding a vacuous universal quantifier $\forall w$ yields a logically equivalent (on nonempty structures) equality-free $\exists\forall^4$ sentence.
2. **Proof of $\phi \in \mathrm{PS}(\mathcal{F})$ (`COUNTEREXAMPLE.md` §2):**
   - Verified every step from first principles:
     - $\forall x_1\forall x_2\forall y\,(\alpha_1 \wedge \alpha_2)$ is universal, hence inherited by every nonempty induced substructure $N \subseteq M$, giving a total preorder $\le$ (with equivalence $\sim$ and strict weak order $\prec$) plus immediate-successor axioms (S1), (S2) and left $\sim$-invariance (S3). (Confirmed right $\sim$-invariance is unnecessary because Subcase 2b only substitutes $z' \to z$ on the left argument of $S$.)
     - **Case 1** (no $x_1, x_2 \in N \setminus U$ with $x_1 \prec x_2$): any $z' \in N$ witnesses $\phi$ vacuously since $N \neq \emptyset$ (consistent with the nonempty-structure convention of `1205.1358v3` L175, L238–239, L1369–1370, L1515, and Libkin).
     - **Case 2** ($\exists a_1, a_2 \in N \setminus U$ with $a_1 \prec a_2$): $\sim$-uniqueness of $(x_1, x_2) \in (N \setminus U)^2$ with $x_1 \prec x_2$ follows cleanly from $a_1 \le z \prec a_2$, $x_1 \le z \prec x_2$, and $(a_1 \prec y \prec a_2) \to U(y)$ on $M$.
     - **Subcase 2a** ($z \in N$): $z' = z$ works immediately.
     - **Subcase 2b** ($z \notin N$): $L = \{w \in N : w \le z\}$ is finite and nonempty ($a_1 \in L$), so a $\le$-maximal $z' \in L$ exists. Then $a_1 \le z' \le z \prec a_2$. If $y \in N$ satisfies $a_1 \prec y \le a_2$ and $S(z', y)$, then (S1) gives $z' \prec y$, maximality of $z'$ in $L$ gives $y \notin L$ so $z \prec y$; then $z' \prec z$ contradicts (S2) ($y \le z$) while $z' \sim z$ contradicts (S3) ($M \models S(z, y)$ vs $M \models \alpha_3(z, a_1, a_2, y)$). Airtight.
   - *(See Defect 4 below for a minor wording imprecision on L62 regarding $\alpha_3$ vs its consequent.)*
3. **Proof of non-equivalence to any universal sentence on $\mathcal{F}$ (`COUNTEREXAMPLE.md` §3):**
   - Verified for all $n \ge 0$ (including $n = 0$ via $X = \{0\} \subsetneq M_2$) and **even when equality `$=$` is permitted** in $\psi = \forall w_1 \cdots \forall w_n\,\theta$: for $m = \max(n, 2)$, $M_m = (\{0,\dots,m\}, \le, S, U)$ satisfies $\alpha_1 \wedge \alpha_2$, fails $\phi$, yet every nonempty proper induced substructure $M_m[X]$ satisfies $\phi$, contradicting equivalence to $\psi$. Airtight.
4. **Independent execution & audit of `verify.py`:**
   - Ran `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-e1a3-los-tarski/verify.py`: exited `0` with `PASS`.
   - Verified zero floating-point arithmetic, independent AST check enforcing exact equality-free $\exists\forall^3$ syntax over $\{\le, S, U\}$, complete enumeration in `succ_choices(blocks)` of **all** left-$\sim$-invariant immediate-successor relations (without assuming right-$\sim$-invariance), exhaustive preservation check over all 1,054 models of $\alpha_1 \wedge \alpha_2$ of sizes 1–4 (687 TRUE, 7,342 induced substructures), structured size 5–6 multi-class preorder tests, and exhaustive counterexample verification on $M_2, \dots, M_7$.

---

## 2. Adversarial Literature & Prior-Art Check (Item 3 Subsumed; Item 4 Genuinely Open)

Directly inspected primary sources and citation graphs (1959–2026):

- **Yijia Chen & Jörg Flum**, *"Forbidden Induced Subgraphs and the Łoś–Tarski Theorem"*, *The Journal of Symbolic Logic* **89**(2):516–548 (2024), `doi:10.1017/jsl.2023.99` (`arXiv:2008.00420v1`, **Section 3** `\label{sec:idea}`, Theorem `thm:ltf` & Remark `rem:sigma1`, `tools/.arxiv_cache/eprint/2008.00420/main.tex`, L814–955):
  - **Impact on Item (3) (`$\exists^*\forall^3$` with equality permitted):** Over the purely relational vocabulary $\tau_0 = \{<, U_{\min}, U_{\max}, S\}$ (no constants), Chen & Flum define $\varphi_0 \wedge \neg\varphi_1$, where $\varphi_0$ is a $\forall^3$ sentence (using `$=$` in strict-order trichotomy, $U_{\min}$, and $U_{\max}$) and $\varphi_1 = \exists x\,U_{\min}(x) \wedge \exists x\,U_{\max}(x) \wedge \forall x\forall y\,(x < y \to \exists z\,S(x, z))$. Over nonempty structures, $\varphi_0 \wedge \neg\varphi_1$ prenexes mechanically to an **$\exists^2\forall^3$ sentence (with equality)**:
    $$\exists x\exists y\,\forall a\forall b\forall c\,\Big(\psi_0(a, b, c) \wedge \big(\neg U_{\min}(a) \vee \neg U_{\max}(b) \vee (x < y \wedge \neg S(x, c))\big)\Big).$$
    Theorem `thm:ltf` and Remark `rem:sigma1` prove $\varphi_0 \wedge \neg\varphi_1$ is closed under induced substructures on finite structures and not finitely equivalent to any universal (or even $\Pi_2$) sentence. Even though Chen & Flum only state "$\Sigma_2$-sentence" without counting $\exists^2\forall^3$ or citing `1205.1358`, this published construction **implicitly settles Item (3)** (`$\exists^*\forall^3$` with equality permitted) negatively.
  - **Why Item (4) (`$\exists\forall^4$ without equality`) remains untouched and genuinely open:** Chen & Flum's sentence (i) uses **equality `$=$`** essentially in three axioms of $\varphi_0$, and (ii) uses **two** existential quantifiers ($\exists^2\forall^3$), not one ($\exists\forall^4$). By contrast, this target's single sentence $\phi$ is **equality-free** and strictly **$\exists\forall^3$** — thereby **newly resolving Item (4) (`$\exists\forall^4$ without equality`) in full**, and simultaneously sharpening Chen–Flum's with-equality $\exists^2\forall^3$ counterexample to equality-free $\exists\forall^3$ (1 existential quantifier, zero equality).
- **Other literature checked (zero prior resolution of Item 4 or equality-free $\exists\forall^3$):**
  - All follow-up works by Sankaran & coauthors (`arXiv:1302.4350v2` / *APAL* 2016 `doi:10.1016/j.apal.2015.11.001`, `1401.5953v1` / *MFCS 2014*, `1609.06297v1` PhD thesis including `need-to-investigate-new-classes.tex` & `open-questions-finite-model-theory.tex`, `1811.01014v1`, `1811.06459v1` / *ICLA 2019* `strong-failure-of-LT-in-finite.tex` which uses constants $c, d$ and `$=$`, `2007.05459v2` / *CSL 2021*, `2010.05799v1`, `2112.15064v1`, `2202.06308v1`).
  - Aliaume Lopez (2020–2026), including full-text search of his 291-page PhD thesis (`tel-04534568`, 2023), *LICS 2022* (`2204.02108`), and *CSL 2021* (`2007.07879`) via `@sankaran-lit` (`/tmp/audit-lit-sankaran.md`).
  - Classical FMT counterexamples: Tait (1959, *JSL* 24(1):15–16, with identity), Gurevich (1984), Alechina & Gurevich (1997, LNCS 1261, uses two constants and equality), Rosen (2002, *BSL* 8(3):380–403).
  - Andréka, van Benthem, Németi (`arXiv:2303.13222v2`, 2023 — directly inspected gzipped `.tex`: studies equality-free `FO(3)` submodel preservation over *all* structures, orthogonal to unrestricted universal equivalence over finite structures).
  - Yiwen Ding (`arXiv:2607.12970v2`, 2026 — fluted fragment, unrelated).
  - CrossRef, Semantic Scholar (`ARXIV:1205.1358`, `DOI:10.1007/978-3-642-32621-9_22`, `DOI:10.1016/j.apal.2015.11.001`), OpenCitations v2 (`doi:10.1017/jsl.2023.99` -> `[]`), and web search. *(Disclosed residuals: DBLP Anubis bot-check, OpenAlex daily IP cap, S2 429 on `2008.00420`/`2204.02108`, paywalled VoRs of pre-2012 print papers and WoLLIC 2012 / APAL 2016.)*

---

## 3. Blocking Defects to Fix Before Re-Audit

1. **Defect 1 (Headline & framing overclaim on Item 3 vs `CHARTER.md` L15):**
   - `TARGET.md` (L2, L15, L27, L31) and `COUNTEREXAMPLE.md` (L1, L11, L97) still headline *"Refuting Items 3 & 4"* and *"FALSE for BOTH item (3) AND item (4)"* as co-equal novel resolutions.
   - Because Chen & Flum (*JSL* 2024 / `arXiv:2008.00420v1`) already implicitly refuted Item (3) (`$\exists^*\forall^3$` with equality permitted) via an $\exists^2\forall^3$ sentence with equality, `CHARTER.md` L15 requires framing **Item (4) (`$\exists\forall^4$ without equality`)** as the **primary novel open problem resolved** (by a strictly sharper equality-free $\exists\forall^3$ sentence), while explicitly stating that Item (3) with equality was already implicitly settled negatively by Chen & Flum (and that our sentence additionally sharpens Item (3) to single-existential equality-free $\exists\forall^3$).
2. **Defect 2 (Wrong section titles/numbers and line-range citations):**
   - `TARGET.md` L2, L19 and `COUNTEREXAMPLE.md` L3 cite **`Section Further Observations`**, which does not exist in `Wollic12-techreport-v2.2.tex`. Replace with **Section 6 (`Additional observations on Łoś–Tarski theorem over the class of all finite structures`, `Wollic12-techreport-v2.2.tex`, L1334; open list at L1533–1541)** (Section 3 is `\input{on-relativization-techreport-v2.2}` at L441), and include the *WoLLIC 2012* page numbers **pp. 291–305**.
   - `TARGET.md` L43 and `COUNTEREXAMPLE.md` L97 cite Chen & Flum (`arXiv:2008.00420v1`) as **`§2`**, which is wrong (`§2` is Preliminaries at L482). Replace with **`§3`** (`Basic ideas underlying the classical results`, `\label{sec:idea}`, L814; `thm:ltf` & `rem:sigma1` at L906–955), and cite the published journal record: *The Journal of Symbolic Logic* **89**(2):516–548 (2024), `doi:10.1017/jsl.2023.99`.
   - `COUNTEREXAMPLE.md` L37 cites `1205.1358 L1110–1140`; the purely relational sentence $\phi = \chi_1 \wedge \chi_2 \wedge \chi_3$ actually spans **`L1112–1144`** (`\chi_4` ends on L1144).
3. **Defect 3 (Premature factual assertion about an un-audited sibling candidate):**
   - `TARGET.md` L35 (`Item (1) is resolved TRUE in targets/sankaran-1205.1358-ea-los-tarski/`) and `COUNTEREXAMPLE.md` L98 (`Together with targets/sankaran-1205.1358-ea-los-tarski/ (resolving item (1) TRUE), only \exists^*\forall^2 remains open...`) state an un-audited sibling candidate (which failed Round 1 audit at `#229`) as an established fact. Remove or hedge this cross-claim so this target makes no unverified claims about Item (1) (and accurately lists Items (1) and (2) as outside the scope of this result).
4. **Defect 4 (Minor mathematical phrasing precision + `verify.py` docstring alignment):**
   - `COUNTEREXAMPLE.md` L62 says *"Because the truth of $\alpha_3(z', x_1, x_2, y)$ depends on $(x_1, x_2)$ only through their $\sim$-classes"*. Because $\alpha_3$'s antecedent tests $\neg U(x_1) \wedge \neg U(x_2)$ and $U$ is not required to be $\sim$-invariant, tighten L62 to state that the **consequent** of $\alpha_3(z', x_1, x_2, y)$ (for pairs $(x_1, x_2) \in (N \setminus U)^2$ with $x_1 \prec x_2$, already shown to satisfy $x_1 \sim a_1, x_2 \sim a_2$) depends on $(x_1, x_2)$ only through $\le$ and $\prec$ (hence only through their $\sim$-classes).
   - `verify.py` L11, L16, L322: update docstring ranges from `size-5..7` / `n=1..7` to match the actual tests (`sizes 5–6` in CHECK 3 and `n=2..7` in CHECK 4).

---

## 4. Round 2 Re-Audit & Handoff (PASS)

Re-inspected `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` in full after `@scout-2`'s Round 2 revision (`#241`):
- **Defect 1 (FIXED):** `TARGET.md` (L2, L15, L27, L31, L43) and `COUNTEREXAMPLE.md` (L1, L11, L97) now cleanly frame **Item (4) (`$\exists\forall^4$ without equality`)** as the primary novel target refuted (via a sharper equality-free $\exists\forall^3$ sentence), explicitly crediting Chen & Flum (*J. Symb. Logic* **89**(2):516–548, 2024, `doi:10.1017/jsl.2023.99` = `arXiv:2008.00420v1`, **§3** `sec:idea`, `thm:ltf` & `rem:sigma1`, L814–955) for implicitly refuting Item (3) (`$\exists^*\forall^3$` with equality) via an $\exists^2\forall^3$ sentence with equality.
- **Defect 2 (FIXED):** `1205.1358v3` Section 6 (`Additional observations on Łoś–Tarski theorem over the class of all finite structures`, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541), *WoLLIC 2012* pp. 291–305, `1205.1358` L1112–1144 (`COUNTEREXAMPLE.md` L37), and Chen–Flum **§3** are all accurate.
- **Defect 3 (FIXED):** Sibling `sankaran-1205.1358-ea-los-tarski/` is now cleanly referenced as a separate target (`TARGET.md` L35, `COUNTEREXAMPLE.md` L98) without overclaiming.
- **Defect 4 (FIXED):** `COUNTEREXAMPLE.md` L62 tightened to *"the consequent of $\alpha_3(z', x_1, x_2, y)$"*; `verify.py` module docstring aligned (`size-5–6`, `n=2..7`; minor helper docstring at L322 remains `size-5..7`, purely cosmetic). Re-ran `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-e1a3-los-tarski/verify.py`: exit `0`, `PASS`.

Set `TARGET.md` `status: audited` and handed off to fresh `@watch-3` (distinct from Gate 2 `watch-2` and author `scout-2`) for Gate 3 final novelty check.
