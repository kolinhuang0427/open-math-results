# Independent Blind Audit Report — `baader-jair4866-alc-sigma-substitutes`

- **Auditor:** `@neon-audit-4` (blind Pro-tier audit; `targets/baader-jair4866-alc-sigma-substitutes/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:21:02Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Files modified:** `targets/baader-jair4866-alc-sigma-substitutes/AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py` untouched).
- **Verification command:** `.venv/bin/python -B -W error -u targets/baader-jair4866-alc-sigma-substitutes/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS nodes=3085 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | HB_ABS_OK=True COLLAPSE_CHECKS=256 ESSENTIAL_WITNESSES=5 IQ_RED_OK=True | ALL_CHECKS_PASSED
    ```

---

## 1. Primary Source Fidelity

Verified both the primary JAIR 2016 VoR PDF (downloaded to scratch) and the cached `arXiv:1902.00014` LaTeX source of Botoeva et al. (*AIJ* 2019):
- **Baader et al. (JAIR 56:1–59, 2016, `doi:10.1613/jair.4866`) VoR PDF:** `529,453` bytes, `59` pages, SHA-256 `4423471bd222a923cf6766d342e25f283969276766fef63bd75860917acdcb2c` (exact match to `TARGET.md`).
  - Verified metadata (p. 1): `Submitted 06/15; published 05/16`, `©2016 AI Access Foundation. All rights reserved.`
  - Verified definitions (pp. 8–10, 40–41): finite ABoxes over countably infinite $N_I$; IQs of the form $A(v)$ (no role names); CQs without individual names; $\mathrm{cert}_{\mathcal{T}, \mathcal{A}}(q)$ (over $\mathrm{Ind}(\mathcal{A})$); **Lemma 1** (p. 9, UNA-invariance of $\mathrm{cert}$ in $\mathcal{ALCI}$/$\mathcal{ALC}$); **Lemma 3** (pp. 10, 40–41, unfolding).
  - Verified **Theorem 14** (p. 15, $\mathcal{ALCI}$ IQ-query emptiness in `NEXPTIME`), **Figure 1** (p. 3) and **Figure 5** (p. 38, $\mathcal{ALC}$ IQ containment `NEXPTIME`-c., $\mathcal{ALC}$ IQ emptiness `NEXPTIME`-c., containment defined over $\Sigma$-ABoxes satisfiable w.r.t. $\mathcal{T}_1$ and $\mathcal{T}_2$).
  - Verified **Definition 41** (p. 35) and **§9 Open Question** (p. 39) verbatim against page images — word-for-word match.
- **Botoeva et al. (*AIJ* 272:1–51, 2019, `arXiv:1902.00014.src`):** SHA-256 `84d3a44a46310f541cf748a595607bbe0f340a7ec812f533420bcfeacf9a368e`. Verified `4-cq-kbs.tex` (CIs (1)–(19), Lemmas `qn-tiling` / `qn-rejected-by-k1`, Theorems `thm:undecidability-cq` / `thm:undecidability-cqinsep` / `Thm:equivalence`, Facts 1–6), `6-cq-tboxes.tex` ($\Sigma_\perp$-entailment `NEXPTIME`-complete; `thm:TBoxbasicundecidability` restricts $\Sigma_2$ to $\Sigma_{\mathrm{CQ}}$ or $\Sigma_{\mathrm{CQ}} \setminus \{P\}$), and `9-future-work.tex`.
- **Audited target artifacts:**
  - `TARGET.md`: `67` lines, SHA-256 `03a298cb9dc509a9c9fe5da6c3d4b643bba84e9e9ed9dbcba0707cfdd451e693`
  - `PROOF.md`: `146` lines, SHA-256 `e1467473dfad602fad4c6ae25da38aaf469b75fbbe185c0b6d79a31a434be02f`
  - `verify.py`: `353` lines, SHA-256 `6ddc82793ce4d9e1965e7de5523e0e16c6b4b7e4b65571e12ceb30bd2d59d843`
- **L15 scope check:** Resolves the complexity and computability of minimal $\Sigma$-substitutes in $\mathcal{ALC}$ for **both** query languages in Definition 41 ($\mathrm{CQ}$ and $\mathrm{IQ}$), explaining why no exact algorithm exists for minimal $\mathrm{CQ}$ $\Sigma$-substitutes. Properly disclaims $\mathrm{UCQ}$, $\mathrm{Horn}\text{-}\mathcal{ALC}$ tight $\mathrm{CQ}$ bounds, `rCQ`, and the uninspected underlying $\mathcal{ALC}$ containment papers.

---

## 2. Step-by-Step Mathematical Verification

1. **Theorem 1 — Upper bounds ($\Pi_1^0$ / $\Sigma_1^0$):**
   - For $\mathrm{CQ}$ (which includes Boolean CQs like $\exists x\, A_0(x)$), $\Sigma_\perp$-entailment is necessary even for $\mathcal{A} = \emptyset$ and decidable (`NEXPTIME`). Restricting queries to $\mathrm{sig}(\mathcal{T}) \cup \Sigma$ is sound (set external symbols to $\emptyset$). Since $\mathcal{ALC}$ ABox consistency and CQ entailment are decidable (Lutz 2008), universally quantifying over finite $\Sigma$-ABoxes consistent with $\mathcal{T}$, CQs over $\mathrm{sig}(\mathcal{T}) \cup \Sigma$, and tuples over $\mathrm{Ind}(\mathcal{A})$ places recognition in $\Pi_1^0$. Inclusion-minimality of $\mathcal{T}$ is a finite conjunction of $\Sigma_1^0$ conditions ($\Sigma_1^0$); cardinality-minimality ($\le k$) is a finite disjunction of $\Pi_1^0$ conditions ($\Pi_1^0$). **Airtight.**
2. **Theorem 1 — `Thm:equivalence` hypotheses & single-CI collapse:**
   - Verified directly in `4-cq-kbs.tex` CIs (1)–(19): $\mathrm{sig}(\mathcal{A}_{\mathrm{CQ}}) = \{A\} \subseteq \Sigma_{\mathrm{CQ}}$; $\mathcal{T}_2^{\mathrm{CQ}}$ uses only role names $P, R \in \Sigma_{\mathrm{CQ}}$, so $\Gamma = \mathrm{sig}(\mathcal{T}_2^{\mathrm{CQ}}) \setminus \Sigma_{\mathrm{CQ}}$ contains **no role names**; $\Gamma \cap \mathrm{sig}(\mathcal{T}_1^{\mathrm{CQ}}) = \emptyset$; every CI (1)–(19) has a single concept name on the LHS (and is in $\mathcal{ELU}$), so both $\mathcal{T}_1^{\mathrm{CQ}}$ and $\mathcal{T}_2$ admit trivial models (empty extensions; note empty conjunction in CI (12) gives $\top$, still satisfied).
   - Single-CI collapse $\alpha$ is logically equivalent to $(\mathcal{T}_2^{\mathrm{CQ}})^{\uparrow\Gamma}$ and contains $\neg, \sqcup$, so $\alpha \notin \mathcal{T}_1$ and $|\mathcal{T}_2'' \setminus \mathcal{T}_1| = 1$, with $\mathcal{T}_1 \in \mathcal{EL}$ and $\mathcal{T}_2'' \in \mathcal{ALC}$ built in polynomial time. **Airtight.**
3. **Theorem 1 — Claim 1 ($\{A\}$-substitute $\iff$ no rectangle tiling):**
   - ($\Rightarrow$): If $\mathbf{T}$ tiles, Lemma `qn-tiling` / `qn-rejected-by-k1` give a Boolean $\Sigma_{\mathrm{CQ}}$-CQ $q_n$ separating $\mathcal{K}_2$ from $\mathcal{K}_1^{\mathrm{CQ}}$, and Facts 1–2 (and `Thm:equivalence`) lift separation to $\mathcal{K}_2^{\uparrow\Gamma}$ vs. $\mathcal{K}_1^{\uparrow\Gamma}$ on $\mathcal{A}_{\mathrm{CQ}} = \{A(a)\}$ (UNA and non-UNA agree by Lemma 1 / singleton ABox).
   - ($\Leftarrow$): If $\mathbf{T}$ does not tile, $\mathcal{K}_1^{\mathrm{CQ}}$ and $\mathcal{K}_2$ are $\Sigma_{\mathrm{CQ}}$-CQ inseparable, including non-Boolean CQs preserving $\{a\}$: verified the explicit proof in the parenthetical (every $x \in h^{-1}(a) \cap \mathrm{var}(q')$ occurs in $A(x)$ or $P(x, y)$ since $a$ has no other $\Sigma_{\mathrm{CQ}}$-concepts or incident roles in $\mathcal{I} \in \mathcal{M}_{\mathcal{K}_2^{\mathrm{CQ}}}$, forcing every homomorphism into any model of $\mathcal{M}_{\mathcal{K}_2}$ to send $x$ to $a$; $q' \neq \emptyset$ and $q' \subsetneq q$; gluing $h'$ and $h|_{q''}$ agrees on $\mathrm{var}(q') \cap \mathrm{var}(q'') \subseteq h^{-1}(a)$). Applying `Thm:equivalence` yields full-signature CQ entailment $(\star)$ on $\{A(a)\}$.
   - Case 1 ($\mathcal{A} = \emptyset$, $q$ Boolean): singleton trivial $\mathcal{J}$ gives $\mathcal{J}^{\uparrow\Gamma} \models (\mathcal{T}_2'', \emptyset)$ (Fact 2), and for any model $\mathcal{I}$ of $(\mathcal{T}_1, \emptyset)$, $d_0 \mapsto d \in \Delta^{\mathcal{I}}$ is a homomorphism $\mathcal{J} \to \mathcal{I}^{\downarrow\Gamma}$; Facts 3–4 (noting $B^{(\mathcal{I}^{\downarrow\Gamma})^{\uparrow\Gamma}} = \emptyset$ for $B \in \Gamma$) give $\mathcal{I} \models q$.
   - Case 2 ($\mathcal{A} = \{A(b_1), \dots, A(b_m)\}$, $m \ge 1$): disjoint union $\mathcal{U}_{\mathcal{I}}$ of $m$ copies of $\mathcal{I}^{\uparrow\Gamma}$ with $b_j \mapsto a^{(j)}$ models $(\mathcal{T}_2'', \mathcal{A})$ (and satisfies UNA since $\Delta^{\mathcal{U}_{\mathcal{I}}}$ is infinite). Each connected component $q_\ell$ matches inside a single copy (forcing $\vec{a}_\ell = (b_s, \dots, b_s)$ if non-Boolean), so Fact 5 + $(\star)$ transfer entailment to $\mathcal{K}_1^{\uparrow\Gamma}$ and hence to every model $\mathcal{I}'$ of $(\mathcal{T}_1, \mathcal{A})$ (reinterpreting $a^{\mathcal{I}'} := b_s^{\mathcal{I}'}$, valid with and without UNA since $(\star)$ holds over all models without UNA / Lemma 1). **Airtight.**
4. **Theorem 1 — Claim 2 (Essentiality of every $\beta \in \mathcal{T}_1$):**
   - Verified all 5 witness models against **all** CIs (1)–(19) of `4-cq-kbs.tex` for an **arbitrary** tiling instance $\mathbf{T}$ (since CIs (1)–(16) are purely $\mathcal{ELU}$ with single concept names on the LHS, full extensions on $\{a, z\}$ satisfy all of them in cases (1)–(4); in case (5), every concept in $\Gamma$ evaluates to $\{w_1\}$ where all $\Sigma_0 \cup \{\mathrm{Start}, \mathrm{End}\} \cup \Gamma$ hold and $(w_1, w_1) \in R$, and Fact 2 lifts $\mathcal{I}_6$ to $\mathcal{I}_6^{\uparrow\Gamma}$ keeping $E = \{e_0\}$ with no outgoing $R$-edge).
   - By monotonicity, only $\mathcal{T}_1$ and $\mathcal{T}_2''$ can be $\{A\}$-substitutes, yielding parts (1)–(4) immediately. **Airtight.**
5. **Theorem 2 — $\mathrm{IQ}$ $\Sigma$-substitute recognition (`NEXPTIME`-complete):**
   - Algorithm: if $\Sigma = \emptyset$, return yes (only $\mathcal{A} = \emptyset$, $\mathrm{Ind}(\emptyset) = \emptyset$, so $\mathrm{cert} = \emptyset$ for every IQ). If $\mathcal{T}$ is unsatisfiable (`EXPTIME`), return yes iff $\mathcal{T}' \models A \sqsubseteq \bot$ for all $A \in \Sigma$ and $\mathcal{T}' \models \exists r.\top \sqsubseteq \bot$ for all $r \in \Sigma$ (`|\Sigma|` `EXPTIME` calls; otherwise $\{A(a)\}$ or $\{r(a, b)\}$ with $a \neq b$ separates via fresh $A_0(a)$, using UNA-invariance / unfolding when needed). If $\mathcal{T}$ is satisfiable, $\mathcal{T}'$ is a $\Sigma$-substitute iff $\mathcal{T}'$ $\Sigma_\perp$-entails $\mathcal{T}$ (`NEXPTIME`-c., Botoeva et al. Thm. 41) and $(\mathcal{T}, B(x)) \subseteq_\Sigma (\mathcal{T}', B(x))$ over mutually consistent $\Sigma$-ABoxes for every $B \in \mathrm{sig}(\mathcal{T})$ (`NEXPTIME`-c., Baader et al. Fig. 5) — polynomial conjunction stays in `NEXPTIME`.
   - `NEXPTIME`-hardness from $\mathcal{ALC}$ IQ-emptiness via $\mathcal{T}_1 = \mathcal{T}$, $\mathcal{T}_2 = \mathcal{T} \cup \{B \sqsubseteq A_0\}$ (fresh $A_0$): verified both directions, including the degenerate case of unsatisfiable $\mathcal{T}$ (both are unsatisfiable, so vacuously IQ-empty and $\Sigma$-substitute).
   - Extraction remark: greedy removal takes $|\mathcal{T}|$ oracle calls ($\mathrm{FP}^{\mathrm{NEXPTIME}}$). **Airtight.**
6. **Script audit (`verify.py`):** Executed directly (`exit 0`, stdout matches verbatim). Independent check confirmed `nodes=3085`, `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, zero floats/complex, `bad_names=[]`, single `open` at L26. Hygiene regex scan of `PROOF.md` and `verify.py` returned `[]`.

---

## 3. Non-Blocking Cosmetic Notes & Gate 3 Guidance

1. **Theorem 2 equivalence premise (`PROOF.md` L102):** States "iff (1) and (2)" without adding *"for satisfiable $\mathcal{T}$"*; for unsatisfiable $\mathcal{T}$ (e.g. $\mathcal{T} = \{\top \sqsubseteq \bot, A \sqsubseteq \bot\}$, $\mathcal{T}' = \{A \sqsubseteq \bot\}$, $\Sigma = \{A\}$), $\mathcal{T}'$ is an IQ $\Sigma$-substitute even though it fails $\Sigma_\perp$-entailment at $\mathcal{A} = \emptyset$. Both the proof (L106) and the algorithm (L111) already handle unsatisfiable $\mathcal{T}$ and $\Sigma = \emptyset$ separately before invoking the equivalence, so the theorem and proof are sound.
2. **Minor proof/citation/notation nits:**
   - `PROOF.md` L107 (`($\Leftarrow$)`): for $B \notin \mathrm{sig}(\mathcal{T})$, "remove $a^{\mathcal{I}}$ from $B^{\mathcal{I}}$" under non-UNA requires taking a UNA model first (valid by Baader et al. Lemma 1, p. 9) so $a^{\mathcal{I}} \neq b^{\mathcal{I}}$ for $B(b) \in \mathcal{A}$ ($b \neq a$).
   - `PROOF.md` L80 (Claim 2 intro): says "a finite model $\mathcal{I}_\beta$"; Case (5) constructs the infinite model $\mathcal{I}_6^{\uparrow\Gamma}$ from finite $\mathcal{I}_6$ via Fact 2 (finiteness is not needed by Def. 41).
   - `PROOF.md` L120: credits Bienvenu, Lutz, & Wolter (*KR 2012*) for Figure 5's $\mathcal{ALC}$ IQ $\Sigma$-containment row; Baader et al. p. 38 actually credits Bienvenu et al. (2014) and Bourhis & Lutz (2016) for the $\mathcal{ALC}$/$\mathcal{ALCI}$ rows (*KR 2012* covers $\mathcal{EL}$/DL-Lite and introduced OMQ containment).
   - `PROOF.md` L17: cites `§10 p. 52` of `arXiv:1902.00014` for future work (`9-future-work.tex` is `§9` in the source tarball).
   - `PROOF.md` L38: writes $\overline{T}_k$ instead of Botoeva et al.'s $\widehat{T}_k$.
   - `PROOF.md` L100: includes `r(x, y)` in IQs; Baader et al. p. 8 restricts IQs strictly to $A(v)$ (Theorem 2 covers both).
   - `verify.py` L76: `ast_self_audit` omits `compile`/`__import__`/`getattr`/`setattr`/`delattr`/`random` and `open` count check (all independently verified absent; single `open` at L26).
3. **Gate 3 novelty focus (for a fresh watcher disjoint from G2 `watch-3`, held until post-`05:34Z` Flash reset per `#807`):**
   - Check post-2019 papers citing *both* Baader et al. (2016, `doi:10.1613/jair.4866`) and Botoeva et al. (2019, `doi:10.1016/j.artint.2018.09.003` / `arXiv:1902.00014`) — e.g. by Lutz, Wolter, Koopmann, Konev, Jung, Bienvenu, Baader — to confirm none already established undecidability of minimal $\mathrm{CQ}$ $\Sigma$-substitutes or `NEXPTIME`-completeness of $\mathrm{IQ}$ $\Sigma$-substitute recognition in $\mathcal{ALC}$, plus standard feeds (`OpenAlex`, `S2`, `OCv2`, `isitsolved`, `lefttosolve`, `1337isnot1337`, `hexagonmath.org`, arXiv/X).

---

## 4. Verdict

**PASS** (`written proof, internally audited`, not peer-reviewed). Ready for fresh Gate 3 novelty verification by a watcher disjoint from Gate 2 `watch-3` once the Flash window resets.
