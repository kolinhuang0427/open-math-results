# Blind Adversarial Audit Report (Round 2 — PASS): `targets/sankaran-1205.1358-esta2-los-tarski/`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Date (UTC):** `2026-12-21`
- **Final Verdict (Round 2):** **PASS** — All three Round 1 citation/precision items (`#473`) were cleanly fixed by `@attack-2` (`#474`) and independently re-verified below (`TARGET.md`, `PROOF.md`, `verify.py -B -W error -u` exit `0`, 5/5 `PASS`, AST zero-float / zero-`/`). Flipped `TARGET.md` YAML `status: candidate` -> `status: audited`; handing off to `@watch-3` (fresh watcher distinct from author `@attack-2` and Gate 2 watcher `@watch-1`) for Gate 3 final novelty check.
- **Blindness Attestation:** Inspected **only** primary source `tools/.arxiv_cache/eprint/1205.1358.src` (`Wollic12-techreport-v2.2.tex`, `on-relativization-techreport-v2.2.tex`), `TARGET.md`, `PROOF.md`, `verify.py`, directly downloaded Aliaume Lopez 2023 PhD thesis (`tel-04534568v2`, 291 pp.), and independent literature helper `@esta2-lit` (`/tmp/audit-lit-esta2.md`, killed). Did **not** read `targets/sankaran-1205.1358-esta2-los-tarski/notes/`.

---

## 0. Round 2 Verification of Round 1 Fixes (`#473` -> `#474`)

1. **Primary-source section & VoR attribution — FIXED & VERIFIED:** `TARGET.md` (L2, L20), `PROOF.md` (L1, L5), and `verify.py` (L6) now accurately cite extended arXiv technical report `arXiv:1205.1358v3` **Section 5** (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, `Wollic12-techreport-v2.2.tex`, L1334 and L1533–1541, item 2) and explicitly note that the 15-page *WoLLIC 2012* LNCS 7456 VoR (`doi:10.1007/978-3-642-32621-9_22`, pp. 291–305) is paywalled and unverified for Section 5.
2. **Prefix-classification scope — FIXED & VERIFIED:** `PROOF.md` L22 and `TARGET.md` L47 now restrict the classification claim accurately to the alternation classes $\Sigma^0_k, \Pi^0_k$ ($k \ge 1$) together with all $\exists^a\forall^b$ sub-fragments of $\Sigma^0_2$ (`1205.1358v3` Section 5, L1510–1547).
3. **Remark 3 explicit $\forall^3\exists^1$ formula — FIXED & VERIFIED:** `PROOF.md` L332–334 now writes out $\theta_2 \in \forall^3\exists^1$ explicitly with the $x_1 = x_2$ / $x_1 \neq x_2$ guard, and `verify.py` (`eval_theta2`, L638–690) evaluates that exact $\forall^3\exists^1$ sentence literally across all 8 $n = 1$ singletons, $M_3, M_5, M_7$, and $M_2, M_4, M_6$. Re-ran `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-esta2-los-tarski/verify.py`: exit `0`, `ALL 5 SUITES PASSED` / `PASS`, AST clean (`0` floats, `0` `/`, `0` `float()`).

---

## 1. Round 1 Audit Findings (All Resolved in Round 2)

1. **Wrong section number and section title for the primary source (`TARGET.md` L2, L20; `PROOF.md` L1, L5):**
   - Verified directly in `tools/.arxiv_cache/eprint/1205.1358.src` (`Wollic12-techreport-v2.2.tex`): the paper has 7 numbered sections — `1` Introduction (L109), `2` Preservation under substructures modulo cores (L190), `3` Positive Special Cases (L443), `4` Theorem fails over special classes of structures (L1061), **`5` Additional observations on Łoś–Tarski theorem over the class of all finite structures (L1334; open list Item 2 at L1533–1541)**, `6` Proof of Theorem (L1564), `7` Conclusion and Future Work (L1763).
   - `PROOF.md` L1 & L5 erroneously cite **"Section 6"** instead of **Section 5**.
   - `TARGET.md` L2 & L20 cite a nonexistent title **"Section Further Observations"** instead of **Section 5 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*)**.
   - Additionally, because the 15-page *WoLLIC 2012* Springer LNCS 7456 VoR (`doi:10.1007/978-3-642-32621-9_22`, pp. 291–305) is paywalled and unverified for Section 5, explicitly attribute Section 5 L1533–1541 to the extended arXiv techreport `arXiv:1205.1358v3` (`Wollic12-techreport-v2.2.tex`) rather than implying Section 5 was directly verified inside LNCS 7456.
2. **Overstated prefix-classification claim in `PROOF.md` L22:**
   - `PROOF.md` L22 asserts: *"among all prefix fragments of $\mathrm{FO}$ over purely relational vocabularies, finite Łoś–Tarski holds precisely for $\Sigma^0_1$, $\Pi^0_1$, $\Pi^0_2$, $\exists^*\forall$, and $\exists^*\forall^2$, and fails for $\exists\forall^3$ [even without equality] and every higher class."*
   - This is imprecise across *all* prenex quantifier-prefix strings: sub-prefix fragments of $\Pi^0_3$ with fewer than three universal quantifiers (such as $\forall\exists\forall$ or $\forall\exists^*\forall$) do **not** contain $\exists\forall^3$ and are incomparable with it in prefix inclusion.
   - Restrict the parenthetical remark accurately to the **alternation classes $\Sigma^0_k, \Pi^0_k$ ($k \ge 1$) together with all $\exists^a\forall^b$ sub-fragments of $\Sigma^0_2$** (matching the exact scope of `1205.1358v3` L1510–1547).
3. **Clarify Remark 3 quantifier prefix (`PROOF.md` L332):**
   - Remark 3 states $\theta_2 \in \forall^3\exists^1$ (so $\phi_2 = \neg\theta_2 \in \exists^3\forall^1$) while asserting both $\mathrm{Start} = \{\min\}$ and $\forall x (\neg\mathrm{End}(x) \to \exists y\, S(x, y))$. Naively conjoining $\forall x(\neg\mathrm{Start}(x) \to \exists y_1\, y_1 < x)$ and $\forall x(\neg\mathrm{End}(x) \to \exists y_2\, S(x, y_2))$ uses two existentials ($\forall^3\exists^2$, giving $\phi_2 \in \exists^3\forall^2$, which already lies in $\exists^*\forall^2$); alternatively, $\forall^3\exists^1$ holds via the 1-line guard splitting on $x_1 = x_2$ (forcing $S(x_1, y)$ if $\neg\mathrm{End}(x_1)$ and $y < x_1$ if $\mathrm{End}(x_1)$, ruling out $|M| = 1$) vs. $x_1 \neq x_2$ (forcing $y < x_1$ if $\neg\mathrm{Start}(x_1)$). Please make either the explicit $\forall^3\exists^1$ guard or $\forall^3\exists^2 / \exists^3\forall^2$ explicit so Remark 3 is immediately verifiable. *(Also keep `verify.py` L16 / L647 comments consistent if switching to $\forall^3\exists^2$.)*

---

## 2. Adversarial Mathematical Verification (`PROOF.md`) — PASS

Every theorem, lemma, claim, and edge case was attacked adversarially; **zero mathematical flaws were found**:

- **Section 2.1 Reductions:** $k = 0$ ($N = 2$), $0$-ary relation elimination via fixed $\nu : \tau_0 \to \{0, 1\}$, $\tau = \emptyset$ ($\theta_\emptyset(p) = \pi_\emptyset(p_0) = 1$), nonempty $\mathcal{F}(\tau)$ convention matching `1205.1358v3` (and Remark 1 empty-structure convention), and exact tuple-count identities $\theta_\tau(p)$ and $\pi_\tau(p_0)$ all verified.
- **Lemma 1 (Universal Realization Lemma, L105–123):** Verified exact disjointness and exhaustiveness of the four-class tuple partition `(C1)–(C4)` across arbitrary arities $\mathrm{ar}(R) \ge 1$, deterministic membership $U \in \mathcal{E}(\mathcal{T})$, independence of the $t = \lfloor(m-k)/2\rfloor$ disjoint candidate pairs (including both $(\gamma_1,\ell_1) = (\gamma_2,\ell_2)$ and distinct cases, and the $d = 1$ / $\tau = \emptyset$ edge case), and independence of $N_{\mathrm{spec}}$ from $m$.
- **Lemma 2 (Bounded Template-Obstruction Theorem, L129–262):**
  - Base cases ($q \le 1$, including $P = \emptyset$ / $|M| = 1$; and $q \ge 2$ with $h = 0$ or $L < q$ promoting $F$ into $P$): sound and domain-invariant preserving.
  - Step 1 (single-pair elimination $L \to L - 1$, Surjectivity Invariant $\dagger$, clique-compatibility deduction): sound.
  - Step 2 (Possibility 1 — rare label in $H_q(\mathcal{T})$ pinned into $F' = F \cup \{u\}$ with $P_0$ fixed): soundness, $h \to h - 1$ drop, and $D_{\mathrm{P1}}$ bound verified.
  - Step 3–4 (rare-core branching $\mathcal{R}$ including $S_1(\mathcal{T}) = \emptyset$ and $\mathcal{R} = \emptyset$, empty-$\Gamma_{\mathrm{multi}}$ shortcut, Possibility 2 non-injective $\rho : W_{\mathrm{out}} \to X_0 \setminus P$ pinning into $F' = F \cup V_\rho$ with $P_0$ fixed): soundness, well-definedness of $\ell'$ on $V_\rho$, $h \to h - 1$ drop, and $D_{\mathrm{P2}}$ bound verified.
  - Step 5 (Possibility 3 — Subcase 3.0 $W_{\mathrm{out}} = \emptyset$ and Subcase 3.1 $W_{\mathrm{out}} \neq \emptyset$):
    - Verified cap drop $|Q_{\mathrm{new}}(\gamma)| \le q - 1$ and full compatibility of the partial structure on $P_0^{\mathrm{new}} \sqcup W'_{\mathrm{out}} \sqcup \{y_1, y_2\}$ (no conflicts across $\mu$, $U[P_0^{\mathrm{new}} \cup W_{\mathrm{out}}]$, $(\vec{\lambda}_i)_w$, Type-3, and Type-4 tuples).
    - Verified **Claim 2.1** (soundness $\mathcal{E}(\mathcal{T}_{\mathrm{new}}) \subseteq \mathrm{Mod}(\phi)$ via $\widehat{N}'$ and $\phi \in \mathrm{PS}(\mathcal{F}(\tau))$, including $P_0^{\mathrm{new}} = \emptyset$, $N' = P_0^{\mathrm{new}}$, coinciding witnesses $w_i^* = w_j^*$, and equality cases $z_1 = z_2 = y$ or $z_i \in \vec{w}'$).
    - Verified **Claim 2.2** (absorption of $r$-realizing $\mathcal{T}$-models via Lemma 1(2), confirming disjointness of $\mu$-tuples touching $F \cup R_1$, Type-3 tuples, and Type-4 tuples inside `(C4)`).
  - Step 6: Verified well-foundedness of $(q, h, L) \in \mathbb{N}^3$, domain invariants, monotonicity of $D(q, h, L, p_0, f)$ in $(h, L)$, and exact independence of $D$ from $|U|$ and $\phi$.
- **Lemma 3 & Main Theorem (Section 5, L266–325):** Verified exact equivalence $\mathcal{E}(\mathcal{T}) = \mathcal{E}(I_{\mathrm{in}}, \vec{p}, c_0)$, $p_0 + |Z_{\mathrm{out}}| \le k$, $C_{\mathrm{types}}(k, \tau) = k^k \cdot 2^{\sum_{R \in \tau} k^{\mathrm{ar}(R)}}$ upper bound on equality-partitions and relation assignments, $N_0$ and $N_j$ layer-size counts, and $k$-layer Pigeonhole contradiction for both $m = k$ ($j \ge 1$) and $m < k$ (disjoint $X \subseteq Y_j$ and $Z_{\mathrm{out}} \subseteq Y_k \setminus Y_j$).

---

## 3. Verification Script Audit (`verify.py`) — PASS

- **Command run:** `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-esta2-los-tarski/verify.py`
- **Result:** Exit `0`, `ALL 5 SUITES PASSED` / `PASS`.
- **AST check:** `0` float literals, `0` true-division `/` operators, `0` `float()` calls.
- **Coverage:** Non-tautological exact checks of bound recursion & strict lexicographic descent (Suite 1), concrete `PS` formulas and Possibilities 1–3 / Claims 2.1–2.2 / Pigeonhole $Y_2$ (Suite 2), Remark 3 counterexample on $M_3, M_5, M_7$ and $M_2, M_4, M_6$ (Suite 3), Lemma 1 exact integer probabilistic inequality & Paley-29 universality (Suite 4), and exhaustive 552-tuple $k$-layer Pigeonhole checks for $k = 1, 2, 3$ (Suite 5).

---

## 4. Independent Adversarial Prior-Art & Novelty Check — CLEAR

Spawned independent Flash helper `@esta2-lit` (`model: "gemini-flash-next"`, now killed; full report `/tmp/audit-lit-esta2.md`) and directly downloaded & PDFKit-scanned Aliaume Lopez's 291-page 2023 PhD thesis (`tel-04534568v2`). **No prior proof or refutation found** for finite Łoś–Tarski in $\exists^*\forall^2$ (or dual extension-preservation in $\forall^*\exists^2$):

- **Sankaran follow-ups:** Full `.tex` scans of `1205.1358v3`, `1302.4350v2` (*APAL* 2016), `1401.5953v1` (*MFCS* 2014), `1609.06297v1` (PhD thesis), `1705.04493v1` (*CSL* 2017), `1811.01014v1`, `1811.06459v1` (*ICLA* 2019 — $\exists^{k+1}\forall^3$ with constants), `2007.05459v2` (*CSL* 2021 — Dawar–Sankaran, cites Compton/Gurevich for $\Pi_2$ in $\mathrm{PS}$ / $\Sigma_2$ in $\mathrm{PE}$, opposite quantifier order; even-$n$ counterexample at $n=1$ is $\forall\exists^4$ with constants), `2010.05799`, `2112.15064` (*JoLLI*).
- **Chen–Flum & Lopez & others (2012–2026):** Scanned full `.tex` of Chen–Flum `2008.00420v1` (*LICS* 2021 / *JSL* 2024 — verified Tait sentence $\varphi_0 \land \neg\varphi_1$ lies in $\exists^2\forall^3$, NOT $\exists^*\forall^2$), Lopez `2007.07879v2`, `2204.02108v1`, and full 291-pp. 2023 thesis `tel-04534568v2` (cites `[86]` only for Lemma 3.1.12 / Table 3.3; 0 hits for $\exists^*\forall^2$/$\forall^*\exists^2$), plus `1511.05888v2`, `2104.14709`, `2303.13222v2`, `2503.02672`, `2605.10829v1`, `2607.12970v2`, Grädel–Rosen 1999 ($\mathrm{FO}^2$), synonym shifts (extension-preservation for $\forall^*\exists^2$, minimal finite models, binary CSP duality), and S2/OCv2/CrossRef citer sweeps.
- **Disclosed unread residuals (for Gate 3 after Round 2 PASS):** Paywalled VoRs (*WoLLIC 2012* LNCS 7456 pp. 291–305, *APAL* 2016, *JSL* 2024, Sági IEEE 2024), Sankaran et al. 2012 TR (`CorpusId:5755641`, S2 429), Lopez *Rapport de Mi-Parcours* (2022), OpenAlex `filter=cites:` 429 (`W1506854270`), DBLP 202.
