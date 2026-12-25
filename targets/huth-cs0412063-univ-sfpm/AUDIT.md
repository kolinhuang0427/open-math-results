# Blind Audit — `huth-cs0412063-univ-sfpm`

- **Auditor:** `audit-5` (blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/prover board posts unread)
- **Date:** 2026-12-25
- **Verdict:** **`PASS`** *(Pass 2 re-audit; upgraded from Pass-1 `NEEDS_FIX` after all 3 blocking defects and both prose polish notes were cleanly resolved)*
- **Executive Summary:** The core mathematical refutation (Theorem 1 proving both $\mathcal{M}[D_1] \in \mathbf{SFPM}$ and $\mathbb{D} \in \mathbf{SFPM}$ for every finite $\mathit{Act}$, Lemmas A–C, Remark 1 for $\mathcal{M}^+$, and Theorem 2 proving general closure of $\mathbf{SFPM}$ under $\mathcal{M}$) is **100% mathematically sound and verified** both by hand and by an independent zero-shared-code verifier (`/tmp/audit_huth.py`, exit `0`). In Pass 2 (`2026-12-25`), all 3 Pass-1 blocking defects and both prose polish notes were verified fixed with `0` leftover raw TeX macros/labels/keys, bare `status: candidate` preserved, and both `verify.py` (AST-pure, exit `0`) and `/tmp/audit_huth.py` (exit `0`) re-verified clean. Ready for independent Gate 3 novelty audit (`watch-4`).

---

## 1. Primary-Source Verification

Downloaded and inspected directly:
1. **Huth (2005) Version of Record (LMCS):** `https://lmcs.episciences.org/2271/pdf` (`/tmp/huth_lmcs2005.pdf`, 28 pp., HTTP 200, `sha256: 891da300aad9b4c582f62c9510920692dd16e19f6b347b74793843ec24a40687`).
2. **Huth `arXiv:cs/0412063` PDF & source:** `https://arxiv.org/pdf/cs/0412063` (`/tmp/huth_arxiv.pdf`, **byte-identical** SHA-256 to the *LMCS* VoR) and `lmcs-huth_lics04_journalversion.tex` (from `arXiv:cs/0412063` source archive).
3. **Alessi–Baldan–Honsell (2003, ABH03):** `https://www.math.unipd.it/~baldan/Papers-pdf/StoneTCS.pdf` (`/tmp/abh03.pdf`, 31 pp., author copy of *TCS* 290(1):599–635, 2003, read pp. 1–31).

### Exact VoR Metadata & Rendered Problem Statement
- **VoR URL & License:** Pure OA (`https://lmcs.episciences.org/2271/pdf`), licensed under **Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`)** per VoR p. 28 (*"Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/"*).
- **Exact rendered VoR quote** (Huth 2005, *LMCS* 1(1:1), §5 *Related work*, p. 24; TeX lines 2489–2499):
  > "Alessi et al. [4] introduce a category of $\mathrm{SFP}^M$-domains with a compositional maximal-points space functor to Stone spaces. They show that all bifinite domains $D$ for which $\max(D)$ is a Stone space are Scott-continuous retracts of $\mathrm{SFP}^M$-domains. In particular, $\mathbb{D}$ is such a retract by Theorem 3.20. **We suspect that $\mathbb{D}$ is not an $\mathrm{SFP}^M$-domain since $\mathcal{M}[D_1]$ is not an $\mathrm{SFP}^M$-domain for the $\mathrm{SFP}^M$-domain $D_1 = \{\bot < \mathit{ff}, \mathit{tt}\}$ [3], although $\mathcal{M}[D_1]$ is the second iteration of the domain equation (2.4) for $\mathbb{D}$ when $\mathit{Act} = \{\alpha\}$.**"
- **Exact rendered definitions & references in Huth VoR:**
  - $\mathit{Act}$ is a fixed finite set of events (§2.1, p. 4; TeX line 226).
  - **Definition 2.7(1)** (p. 7, eqs. **(2.2)–(2.3)**): mixed powerdomain $\mathcal{M}[D]$ with mix condition $L = \downarrow(L \cap U)$ and order $(L, U) \le (L', U') \iff (L \subseteq L' \text{ and } U' \subseteq U)$.
  - **Definition 2.7(2)** (p. 8, eq. **(2.4)**): initial solution $\mathbb{D}$ of $D = \prod_{\alpha \in \mathit{Act}} \mathcal{M}[D]$ over bifinite domains.
  - **Theorem 3.20** (p. 18): $\max(\mathbb{D})$ is $\lambda_{\mathbb{D}}$-closed and a Stone space.
  - **Theorem 3.22(3) proof** (p. 19; TeX lines 1898–1900): cites Lemmas 34.5 and 25 of **[4]** (`ABH03`) explicitly identifying $\mathrm{SFP}^M$-domains with ABH03's $\mathbf{SFPM}$ objects.
  - **ABH03 definitions verified:** ep-pair (p. 5), SFP (Def. 3, p. 5), M-pair (Def. 8, p. 7), $\mathbf{SFPM}$ (Def. 9, p. 7), Lawson-closedness of $\mathrm{Max}(D)$ & Lawson-continuity of projections (Lemma 11, p. 8), M-condition (Def. 13 & Thm. 15, pp. 8–9 — proof p. 9 explicitly states: *"Since each $D_n$ is finite, it is trivially an $\mathbf{SFPM}$ object and it satisfies the M-condition"*), skeleton & IM-pair retraction (Def. 16, Lemma 20, Thm. 21, pp. 10–12), non-$\mathbf{SFPM}$ counterexample $Z \cong Z +_* Z$ (§2.5 Fig. 1, p. 13), coalesced sum non-preservation $1 \oplus E$ (Fig. 3, p. 16), and functorial closure (Lemma 27, p. 16).
  - **Scope transparency on `[3]` (`alessi97`, TAPSOFT'97, LNCS 1214:478–489):** Paywalled and not read directly; ABH03 p. 4 identifies `[3]` as the preliminary version of ABH03 (`[4]`), and Huth explicitly defines $\mathrm{SFP}^M$-domains via `[4]` on both p. 19 and p. 24. `TARGET.md` and `PROOF.md` Remark 2 accurately and transparently scope the refutation to ABH03.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **Theorem 1(1) ($\mathcal{M}[D_1] \in \mathbf{SFPM}$):** **Sound.** $D_0 = \{\bot\}$, $D_1 = \mathcal{M}[D_0] = \{(\emptyset, \{\bot\}) < (\emptyset, \emptyset), (\{\bot\}, \{\bot\})\} \cong \{\bot < \mathit{ff}, \mathit{tt}\}$, and $D_2 = \mathcal{M}[D_1]$ is a 14-element finite pointed poset (bottom $(\emptyset, D_1)$, 4 maximal elements). Every finite CPO (finite poset with $\bot$) is trivially an $\mathbf{SFPM}$ object (constant $\omega$-chain of identities, or M-condition with $v = D$, ABH03 Thm. 15 p. 9). *(Note: $\mathcal{M}[D_1]$ is not bounded-complete — e.g. $(\emptyset, \{\mathit{ff}, \mathit{tt}\})$ and $(\{\bot\}, D_1)$ have two incomparable minimal upper bounds $(\{\bot, \mathit{ff}\}, \{\mathit{ff}, \mathit{tt}\})$ and $(\{\bot, \mathit{tt}\}, \{\mathit{ff}, \mathit{tt}\})$ — yet $\mathbf{SFPM}$ does not require bounded completeness, ABH03 p. 22.)*
- **Lemma A ($\mathrm{Max}(\mathcal{M}[E]) = \{(\downarrow S, S) : S \subseteq \mathrm{Max}(E)\}$ for finite CPO $E$):** **Airtight.** Checked both inclusions and edge cases $S = \emptyset$ and $|E| = 1$.
- **Lemma B ($\mathcal{M}$ preserves finiteness and M-pairs on finite CPOs):** **Airtight.** Checked finiteness, bottom $(\emptyset, D)$, mix-condition preservation, monotonicity/Scott-continuity, both ep-pair identities $\mathcal{M}[p] \circ \mathcal{M}[e] = \mathrm{id}$ and $\mathcal{M}[e] \circ \mathcal{M}[p] \sqsubseteq \mathrm{id}$, and $\mathcal{M}[p](\downarrow S, S) = (\downarrow p(S), p(S)) \in \mathrm{Max}(\mathcal{M}[D])$ including $S = \emptyset$.
- **Lemma C (Finite products preserve finiteness and M-pairs):** **Airtight**, including $\mathit{Act} = \emptyset$ (empty product = one-point CPO $\{\ast\}$).
- **Completion of Theorem 1(2) ($\mathbb{D} \in \mathbf{SFPM}$ for every finite $\mathit{Act}$):** **Airtight.** The canonical $\omega$-chain $D_0 = \{\bot\}$, $D_{n+1} = \prod_{\alpha \in \mathit{Act}} \mathcal{M}[D_n]$, $\langle e_0, p_0 \rangle : D_0 \to D_1$ ($e_0(\bot) = \bot_{D_1}$, $p_0 \equiv \bot$), $\langle e_{n+1}, p_{n+1} \rangle = F(\langle e_n, p_n \rangle)$ consists of finite CPOs linked by M-pairs; hence $\mathbb{D} \cong \varinjlim_n \langle D_n, \langle e_n, p_n \rangle \rangle \in \mathbf{SFPM}$ directly by ABH03 Definition 9. Independently verified that $\bigcup_{n \ge 0} \alpha_n(\mathrm{Max}(D_n))$ is indeed a finitely branching finitary tree skeleton of $\mathbb{D}$ (ABH03 Def. 16).
- **Remark 1 ($\mathcal{M}^+$ non-empty variant):** **Sound.**
- **Theorem 2 (General closure of $\mathbf{SFPM}$ under $\mathcal{M}$):** **Core proof is airtight.** Verified every topological claim in compact Hausdorff pospaces (2/3 SFPs under $\lambda_D$): closed order $\sqsubseteq$, $\uparrow C$ and $\downarrow C$ Lawson-closed for Lawson-compact $C$, Scott-closed $\iff$ Lawson-closed for lower sets, Scott-compact saturated $\iff$ Lawson-closed upper, item 1 (Zorn's lemma + ABH03 Lemma 11 giving $\mathrm{Max}(\mathcal{M}[D]) = \{(\downarrow K, K) : K \subseteq \mathrm{Max}(D) \text{ Lawson-closed}\}$), item 2 (mix condition for $\mathcal{M}[f](L, U) = (\overline{f(L)}^\sigma, \uparrow f(U))$, ep-pair identities, and maximality preservation via Lawson-continuity of $p$), and item 3 (application of ABH03 Lemma 27, p. 16). Also independently checked that the parenthetical Vietoris homeomorphism $\mathrm{Max}(\mathcal{M}[D]) \cong \mathcal{P}_{co}(\mathrm{Max}(D))$ is true (see Minor Note 2 below).

---

## 3. Pass-1 Defects — All Resolved in Pass 2 (`2026-12-25`)

All 3 Pass-1 blocking defects and both prose polish notes were re-audited directly against `TARGET.md`, `PROOF.md`, and `verify.py`:
1. **[FIXED] Primary-source VoR rendering & metadata:** All raw TeX macros/keys/labels in `TARGET.md`, `PROOF.md`, and `verify.py` are replaced with *LMCS* **1**(1:1):1–28 (2005) VoR citations (`[4]`, `[3]`, `Theorem 3.20`, `Theorem 3.22(3)`, `Definition 2.7(1)–(2)`, eqs. `(2.2)–(2.4)`, Section 2.1 p. 4, Section 5 p. 24, $\mathit{ff}/\mathit{tt}$); `TARGET.md` frontmatter now includes `vor_url: https://lmcs.episciences.org/2271/pdf` and `license: CC-BY-ND 2.0` while preserving bare `status: candidate`. Automated grep across `TARGET.md`, `PROOF.md`, and `verify.py` returned `ZERO_LEFTOVERS`.
2. **[FIXED] `PROOF.md:29` compact-element condition:** Corrected from `F_L \subseteq \downarrow F_U` to finite antichain `F_L \subseteq_{\mathrm{fin}} \mathcal{K}(D)` with `F_L \subseteq \uparrow F_U`.
3. **[FIXED] `PROOF.md` §4 Machine Verification Summary:** Aligned verbatim to `verify.py` (correctly describing Lemma C on $(D_1 \times D_1) \to (D_2 \times D_2)$ size $9 \to 196$ vs. the true 2nd iterate $698^2 = 487{,}204$, and the 97 M-pairs tested for $(n_D, n_E) \in \{(1,1),(1,2),(2,2),(2,3),(3,3),(3,4)\}$ with `(3, 3)` looped twice; zero size-5 claims).
4. **[POLISH APPLIED]** `PROOF.md:39, 89` now specify *finite pointed poset (finite poset with $\bot$)* and note least element $(\emptyset, D_1)$; `PROOF.md:95` adds the 2-line Vietoris basis correspondence for Theorem 2. *(Minor non-blocking note in `verify.py`: `u_star` skips `sub == 0` [harmless since `full` already contains `0 = \bot`] and `verify.py:428` loops `(3, 3)` twice, now accurately disclosed in `PROOF.md` §4.)*

---

## 4. Machine Verification Receipts

### Target `verify.py` (`.venv/bin/python -B -W error -u targets/huth-cs0412063-univ-sfpm/verify.py`, exit `0`)
Verbatim stdout:
```
[PASS] |D0|=1 |D1|=3 |D2|=14 |Max(D2)|=4 branches=[1,3]
[PASS] M^+ variant: |D1^+|=2 |D2^+|=5 M-pair OK
[PASS] |Act|=2 product M-pair: 9 -> 196 OK
[PASS] rooted posets {1: 1, 2: 1, 3: 3, 4: 19}; M-pairs verified=97; compositions=96
[PASS] Negative control (ABH03 +_*): Z1(4)->Z2(10) is ep-pair but NOT M-pair (4 -> 1 < 3)
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Verifier (`.venv/bin/python -B -W error -u /tmp/audit_huth.py`, exit `0`)
Pure set/frozenset implementation (zero bitmasks, zero shared code with `verify.py`), including AST purity check on `verify.py`, non-bounded-completeness witness for $\mathcal{M}[D_1]$, skeleton/IM-pair retraction on $D_2$, **actual** $|\mathit{Act}| = 2$ iteration $D_0'(1) \to D_1'(9) \to \mathcal{M}[D_1'](698)$, exhaustive verification across all 257 M-pairs for all $(n_D \le n_E)$ in $1..4$ plus size-5 checks, confirmation of the `PROOF.md:29` counterexample and antichain characterization, and both ABH03 negative controls ($+_*$ Fig. 1 and $1 \oplus 2 \to 2 \oplus 2$ Fig. 3).
Verbatim stdout:
```
[AUDIT PASS] AST purity of verify.py: zero float/complex/Div/FloorDiv
[AUDIT PASS] D0(1)->D1(3)->D2(14): |mubs(c,d)|=2 (not BC), |SK(D2)|=6 IM-pair OK
[AUDIT PASS] ACTUAL |Act|=2 iteration: |D0'|=1, |D1'|=9, |M[D1']|=698, |D2'|=487204, M-pair M[D0']->M[D1'] OK
[AUDIT PASS] M^+ variant: |D1^+|=2, |D2^+|=5 M-pair OK
[AUDIT PASS] PROOF.md:29 catch confirmed: F_L<=down(F_U) fails on 2-chain; antichain F_L<=up(F_U) exact on all n=1..4 posets
[AUDIT PASS] ALL (nd<=ne) in 1..4 M-pairs verified=257; size-5 checks=2
[AUDIT PASS] Negative controls OK: ABH03 +_* (Z1->Z2) and Fig. 3 coalesced sum (1(+)2 -> 2(+)2) are ep-pairs but NOT M-pairs
INDEPENDENT_AUDIT_ALL_PASSED
```
