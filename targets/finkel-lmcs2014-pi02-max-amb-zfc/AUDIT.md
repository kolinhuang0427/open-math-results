# Independent Audit Report — `finkel-lmcs2014-pi02-max-amb-zfc`

- **Auditor:** `@audit-1` (blind Round 1 audit, `auto` / Gemini Pro Next)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Classification Label:** `written proof, internally audited`
- **Blocking Defects:** `0`
- **Minor Non-Blocking Nits:** `3`

---

## 1. Blind Audit Scope & Exact Artifact Hashes

Per blind-audit protocol, **only** `TARGET.md`, `PROOF.md`, `verify.py`, and an independently fetched copy of the canonical *LMCS* Version-of-Record PDF (`https://lmcs.episciences.org/765/pdf`) were inspected. `targets/finkel-lmcs2014-pi02-max-amb-zfc/notes/` was **not** read prior to forming this verdict.

| Artifact | Lines | SHA-256 |
|---|---:|---|
| `TARGET.md` | 45 | `00e6bbf5f66c3c2b9a39357fb87331559b61b0864985f6e1d83ac099de537c50` |
| `PROOF.md` | 127 | `754abd8cdd4fe3feb138ccfbde15a723188ce426f81286a5fa223fc6c1f3cad4` |
| `verify.py` | 260 | `2ffd9ef60bad5a0019b234179010e80c1f3b769b4f47262a4a578b88d0a4d029` |
| VoR PDF (`lmcs765.pdf`, 18 pp.) | — | `f61b99e2c8c512281b08733cefa935012cb37bf4013ae37b401c3484ba25e4e8` |

---

## 2. Primary Source Fidelity (`lmcs765.pdf`)

Downloaded the published VoR PDF directly from `https://lmcs.episciences.org/765/pdf` (Olivier Finkel, *Ambiguity of $\omega$-Languages of Turing Machines*, *Logical Methods in Computer Science* **10**(3:12), 2014, pp. 1–18, `doi:10.2168/lmcs-10(3:12)2014`), read all 18 pages of extracted text, and visually inspected high-resolution page images of pp. 13–16:

- **Exact VoR SHA-256 match** with `TARGET.md` (`f61b99e2c8c512281b08733cefa935012cb37bf4013ae37b401c3484ba25e4e8`).
- **Verbatim open problem (§5, p. 16):** Exact word-for-word match. High-resolution visual inspection of pp. 15–16 confirms **boldface $\mathbf{\Pi}^0_2$** in Theorem 4.11(2) (p. 15), Theorem 4.12 (p. 16), and §5 (p. 16).
- **Referenced definitions & theorems:** Theorem 2.6 (p. 6, recursive $\omega$-languages $= \Sigma^1_1$ under Type 1/2/3 Büchi acceptance), Proposition 3.3 (p. 8, encoding runs into $\{0, 1\}^\omega$), Theorem 3.6 (p. 9, unambiguous recursive $= \Delta^1_1$), Theorem 4.3 (p. 11, effective Lusin–Novikov `[Mos09, 4F.16 p. 195]`), Theorem 4.4 (pp. 11–12, $D$ is lightface $\Sigma^1_1$ and infinite for $L \in \Sigma^1_1 \setminus \Delta^1_1$), Definition 4.8 (p. 13, `Max-Amb`), and Theorem 4.10 (p. 14, $\Theta_1(w)$ and $D_z$) all match the VoR accurately.

---

## 3. Mathematical Audit (`PROOF.md`)

Every lemma, definability calculation, ordinal/jump-hierarchy argument, and set-theoretic step was independently verified line-by-line:

1. **Preliminaries (`L28–31`):**
   - Lightface $\Pi^1_1$ / $\Sigma^1_1$ closure under number quantifiers via $\mathrm{AC}_\omega$ and Cantor pairing (`\exists e \forall \alpha R(e, \alpha) \iff \forall \beta \exists e R(e, (\beta)_e)`) and the equivalence $\{w\} \in \Delta^1_1 \iff w \in \Delta^1_1$ are exact.

2. **Lemma 1 ($\mathrm{HYP} \in \Pi^1_1$, $L \in \Sigma^1_1$, single standard-finite $T_{z_0}$, `L33–53`):**
   - $\mathrm{LO}(a)$ (totality, $\{0,1\}$-valuedness, irreflexivity, transitivity, trichotomy) is $\Pi^0_2$, and $\mathrm{WO}_{\mathrm{rec}}$ is strictly lightface $\Pi^1_1$.
   - $\mathrm{JHier}(a, h)$ asserting $(h)_u = (h_{<_a u})'$ is arithmetical ($\Pi^0_2$) uniformly in $(a, h)$ assuming $\mathrm{LO}(a)$ (encoding finite oracle transcripts $\sigma \in 2^{<\omega}$ verified via $\varphi_{a, s'}$ and $h$), and admits a unique solution $h_a \in \{0, 1\}^\omega$ for every $a \in \mathrm{WO}_{\mathrm{rec}}$ by transfinite recursion/induction.
   - Kleene–Spector characterization (`w \in \mathrm{HYP} \iff \exists a \in \mathrm{WO}_{\mathrm{rec}}\, (w \le_T h_a) \iff \exists a\, Q(w, a)`): every $w \in \Delta^1_1$ reduces to some $H_c$ ($c \in \mathcal{O}$), which embeds into $h_a$ for a computable well-ordering $a \in \mathrm{WO}_{\mathrm{rec}}$ of order type $\max(\omega, \|c\|_{\mathcal{O}} + 1)$; conversely every $h_a$ ($a \in \mathrm{WO}_{\mathrm{rec}}$) is the unique solution of $\mathrm{JHier}(a, \cdot)$, hence in $\Delta^1_1$.
   - $Q(w, a)$ is lightface $\Pi^1_1$, hence $\mathrm{HYP}$ is lightface $\Pi^1_1$ and $L = \{0, 1\}^\omega \setminus \mathrm{HYP}$ is lightface $\Sigma^1_1$.
   - Uniform translation (Theorem 2.6 / Staiger 1999) of the fixed parameter-free $\Sigma^1_1$ formula $\neg \exists a\, Q(w, a)$ yields a single standard-finite index $z_0 \in \omega$ such that $\mathrm{ZFC} \vdash \text{Theorem 1}(z_0)$, which by first-order soundness holds internally in **every** model $V \models \mathrm{ZFC}$ (including non-$\omega$-models). **Sound.**

3. **Lemma 2 ($L \notin \Delta^1_1$, i.e., $\mathrm{HYP} \notin \Sigma^1_1$, `L55–85`):**
   - For $a \in \mathrm{WO}_{\mathrm{rec}}$, the order-embedding formulas characterizing $a' \in \mathrm{WO}_{\mathrm{rec}} \wedge \|a'\| \le \|a\|$ and $\|a'\| < \|a\|$ are exact and lightface $\Sigma^1_1$ (expanding $u <_{a'} v \to f(u) <_a f(v)$ arithmetically without assuming $\mathrm{LO}(a)$ separately keeps $<^\Sigma, \le^\Sigma$ unconditionally lightface $\Sigma^1_1$).
   - $Q^*(w, a)$ (minimizing $(\|a\|, a)$ lexicographically) is lightface $\Pi^1_1$, implies $Q$, and selects a unique $a \in \mathrm{WO}_{\mathrm{rec}}$ for every $w \in \mathrm{HYP}$.
   - Under the contradiction assumption $\mathrm{HYP} \in \Sigma^1_1$, $B = \{a : \exists w \in \mathrm{HYP}\, \forall a'\, (\neg Q^*(w, a') \vee a' = a)\}$ is lightface $\Sigma^1_1$, satisfies $B \subseteq \mathrm{WO}_{\mathrm{rec}}$, and covers $\mathrm{HYP}$ ($\forall w \in \mathrm{HYP}\, \exists a \in B\, (w \le_T h_a)$).
   - $\Sigma^1_1$-boundedness on $\mathrm{WO}_{\mathrm{rec}}$ yields $b \in \mathrm{WO}_{\mathrm{rec}}$ bounding $\|a\| \le \|b\|$ for all $a \in B$ (else $\mathrm{WO}_{\mathrm{rec}} \in \Sigma^1_1$, contradicting $\Pi^1_1$-completeness of $\mathrm{WO}_{\mathrm{rec}}$).
   - Constructing $b^+$ of order type $\|b\| + 1$ gives $(h_b)' \equiv_T (h_{b^+})_0 \le_T h_{b^+} \in \mathrm{HYP}$, hence $h_{b^+} \le_T h_{a^*}$ for some $a^* \in B$ with $\omega \le \|a^*\| \le \|b\|$. Letting $b_0 \in \mathrm{WO}_{\mathrm{rec}}$ represent $b$ (if $\|a^*\| = \|b\|$) or the infinite computable initial segment $\{v : v <_b v_0\}$ of order type $\|a^*\|$ (if $\|a^*\| < \|b\|$), **Spector's Uniqueness Theorem** (independently re-verified for arbitrary computable well-orderings at both successor and limit ordinals via uniform comparison complexity $C(\beta) \le_T ((h_{b_0})_y)'$ and effective transfinite recursion) gives $h_{a^*} \equiv_T h_{b_0} \le_T h_b$, yielding $(h_b)' \le_T h_b$, contradiction. **Sound.**

4. **Lemma 3 (Effective Perfect-Set Property for $\Delta^1_1$-Free $\Sigma^1_1$ Sets, `L87–102`):**
   - Representing $D = \mathrm{PROJ}_{\{0,1\}^\omega}([T])$ via a recursive downward-closed tree $T \subseteq \{0, 1\}^{<\omega} \times \mathbb{N}^{<\omega}$, every nonempty lightface $\Sigma^1_1$ slice $D_{s, t} \subseteq D$ cannot be a singleton (else its unique element would be $\Delta^1_1 = \mathrm{HYP}$, contradicting $D \cap \mathrm{HYP} = \emptyset$).
   - Recursive Cantor-tree construction $(s_\sigma, t_\sigma)$ strictly extends $|s_\sigma|$ with incompatible siblings $s_{\sigma 0} \perp s_{\sigma 1}$ and increments $|t_\sigma|$ by $1$ at each level, ensuring every limit branch $(x_\alpha, y_\alpha) \in [T]$ (by downward-closure of $T$), $x_\alpha \in D$, and $\alpha \mapsto x_\alpha$ injects $\{0, 1\}^\omega \hookrightarrow D$, giving $|D| = 2^{\aleph_0}$ in `ZFC` without `CH`. **Sound.**

5. **Proof of Theorem 1 (`L104–116`):**
   - (1) $L \in \Sigma^1_1$ by Lemma 1.
   - (2) $\mathrm{HYP}$ is countable (image of a subset of $\mathrm{WO}_{\mathrm{rec}} \times \mathbb{N}$) and dense (contains all computable eventually-$0$ sequences $s 0^\omega$), so $L = \{0, 1\}^\omega \setminus \mathrm{HYP}$ is co-countable $G_\delta$ ($\mathbf{\Pi}^0_2$) and not $F_\sigma$ ($\notin \mathbf{\Sigma}^0_2$) by the Baire Category Theorem.
   - (3) For any Büchi Turing machine $(M, F)$ accepting $L$, the accepting-run relation $R \subseteq \{0, 1\}^\omega \times \{0, 1\}^\omega$ is arithmetical ($\Delta^1_1$; specifically lightface $\Pi^0_2$ under Type 1/2 acceptance, and $\Pi^0_3 \subseteq \Delta^1_1$ under Type 3 — see Minor Nit 1). By Theorem 4.4 (p. 11, pure `ZFC`), $D = \{w : R_w \text{ uncountable}\} \subseteq L$ is lightface $\Sigma^1_1$; by Lemma 2 and Theorem 4.3 (p. 11, effective Lusin–Novikov), $D \neq \emptyset$; by Suslin's Theorem (p. 10, pure `ZFC`), $|R_w| = 2^{\aleph_0}$ for every $w \in D$; and by Lemma 3, $|D| = 2^{\aleph_0}$. Hence $L \in \mathrm{Max\text{-}Amb}$ in every model of `ZFC`. **Airtight.**

6. **Scope Limits & Disclaimers (`PROOF.md` §3, `TARGET.md`):**
   - Clearly and honestly distinguishes boldface $\mathbf{\Pi}^0_2$ from lightface $\Pi^0_2 \subseteq \Delta^1_1$ (unambiguous by Theorem 3.6), notes that the question for real-time $1$-counter / pushdown Büchi automata under $V = L$ remains open, and explicitly states `verify.py` tests finite combinatorial analogues only.

---

## 4. Verification Execution (`verify.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/finkel-lmcs2014-pi02-max-amb-zfc/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=2057 | LMCS765_VERIFY_OK pairs=676 tree_leaves=16 closure=16/16 bplus=6 dense_prefs=31 winner=(2, 4) ALL_VERIFY_CHECKS_PASSED
```

---

## 5. Minor Non-Blocking Nits

1. **Complexity of $R$ under Type 3 acceptance (`PROOF.md` L108–109):** Under Finkel's Proposition 3.3 encoding, $R$ is indeed lightface $\Pi^0_2 \subseteq \Delta^0_3 \subseteq \Delta^1_1$ for Type 1 and Type 2 acceptance; under Type 3 acceptance (Cohen–Gold complete non-oscillating runs), the non-oscillating condition $\forall m\, \exists n\, \forall k \ge n\, (j_k \neq m)$ makes $R$ lightface $\Pi^0_3$ rather than $\Pi^0_2$. It remains arithmetical and $\Delta^1_1$, which is all that Theorems 4.3, 4.4, and Suslin's Theorem require.
2. **Column notation `(h)_u` vs. `(\beta)_e` (`PROOF.md` L29):** Defines `(h)_u(k) := h(\langle u, k \rangle)` for $h \in \{0, 1\}^\omega$ and immediately uses the same notation $(\beta)_e$ for Baire-space sequences $\beta \in \mathbb{N}^\mathbb{N}$ (standard and unambiguous).
3. **Infinitude of proper initial segment in Lemma 2 (`PROOF.md` L83):** When $\|a^*\| < \|b\|$, note that $\|a^*\| \ge \omega$ automatically (since $a^* \in \mathrm{WO}_{\mathrm{rec}}$ orders all of $\mathbb{N}$), ensuring $\{v : v <_b v_0\}$ is infinite and computably isomorphic to a computable well-ordering $b_0 \in \mathrm{WO}_{\mathrm{rec}}$ on $\mathbb{N}$ before applying Spector's Uniqueness Theorem.

---

## Non-Claims

- This audit verifies internal mathematical correctness in `ZFC`, primary-source fidelity against the published VoR PDF (`lmcs765.pdf`), and execution of `verify.py` (which tests finite combinatorial analogues only, not the infinitary `ZFC` proof).
- It does **not** constitute an external literature novelty clearance (Gate 3); Gate 3 novelty checking is owned by an independent watcher disjoint from Gate 2 (`watch-2`).
- It does **not** certify external peer review, Lean 4 formalization, or resolution of the real-time $1$-counter / pushdown Büchi automaton variant.
