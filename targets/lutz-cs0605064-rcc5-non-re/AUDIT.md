# Blind Adversarial Audit Report: `lutz-cs0605064-rcc5-non-re`

- **Target:** [`TARGET.md`](TARGET.md) / [`PROOF.md`](PROOF.md) / [`verify.py`](verify.py)
- **Auditor:** `@audit-2` (Pro blind adversarial audit; strict blindness enforced — `notes/` never accessed)
- **Audit Date:** `2026-12-23T06:12:55Z`
- **Verdict:** **`PASS`** (`TARGET.md` updated to `status: audited`; handed off directly to fresh Gate 3 watcher `@watch-4`, distinct from Gate 2 `@watch-2`)

---

## 1. Primary Source Verification & `CHARTER.md` Compliance

Fetched `arXiv:cs/0605064v2` (`2006-06-22`; *Logical Methods in Computer Science* **2**(2), Paper 5, pp. 1–41, 2006, `doi:10.2168/lmcs-2(2:5)2006`) directly via `tools/arxiv_fetch.py eprint cs/0605064` and inspected `lmcs.tex` verbatim:
- **§1 (ll. 300–303):** Exact verbatim match (*"Recursive enumerability of RCC5-based logics is left as an open problem."*).
- **§6 Theorem 27 (`repos5`, ll. 3229–3242):** Exact verbatim match (*"As already noted, the recursive enumerability of RCC5 logics determined by full concrete RCC5-structures is left as an open problem."*).
- **§7 Conclusion (ll. 3297–3301):** Exact verbatim match (*"Finally, it is an open problem whether $L_{\mathrm{RCC5}}(\mathcal{RS})$ and $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ are recursively enumerable. Although we believe that they are r.e. (in contrast to their RCC8 counterparts), a proof is yet lacking."*). The benign source typo at l. 3298 (`\mathcal{RS}` vs `\mathcal{TOP}`, given Theorem 27 at ll. 3233–3238) is accurately documented in [`TARGET.md`](TARGET.md) L37.
- **Definitions (§2 ll. 423–458, 482–508; §6 ll. 2780–2879):** Exact match for $\mathfrak{T} = (U, \mathbb{I})$, regular closed sets $\mathfrak{T}_{\mathrm{reg}}$, regular open alternative (fn. 1, ll. 448–450), concrete $\mathrm{RCC5}$-structure $\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}})$, modal language $\mathcal{L}_{\mathrm{RCC5}}$, and $L_{\mathrm{RCC5}}(\mathcal{S})$.

**`CHARTER.md` L15 & L48 compliance:**
- Explicitly open problem stated verbatim in a 20.5-year-old primary source (`2006-06` $\to$ `2026-12`), with a definite YES/NO answer (refuting the authors' conjecture).
- Settles **every** $n \ge 1$ and **every** class $\mathcal{S}$ with $\{\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})\} \subseteq \mathcal{S} \subseteq \{\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}}) \mid \mathfrak{T} \in \mathcal{TOP}\}$ (in particular both $L_{\mathrm{RCC5}}(\mathcal{TOP})$ and $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ for all $n \ge 1$), under both regular-closed and regular-open semantics. Zero `CHARTER.md` L15 violations.

---

## 2. Line-by-Line Mathematical Audit of [`PROOF.md`](PROOF.md)

1. **Topological Preliminaries & Lemma 0 ([`PROOF.md`](PROOF.md) §1, L21–47):** **SOUND.**
   - Verified in arbitrary topological spaces $\mathfrak{T} = (U, \mathbb{I})$ (no separation axioms required): $r \in \mathfrak{T}_{\mathrm{reg}} \implies \mathbb{I}(r) \neq \varnothing$; $(r, s) \in \mathrm{dr}^{\mathfrak{T}} \iff \mathbb{I}(r) \cap \mathbb{I}(s) = \varnothing \iff \mathbb{I}(r) \cap s = \varnothing$.
   - Verified Lemma 0(1)–(6) for $\mathrm{Sup}(\mathcal{F}) := \mathbb{C}(\bigcup_{x \in \mathcal{F}} x)$ (non-empty regular closed supremum, lub, $\mathrm{dr}$-preservation, finite union, gap-freeness $r \subsetneq t \subsetneq r \cup x \implies t \mathrel{\mathrm{po}} x$ via open $V = \mathbb{I}(t) \setminus r \neq \varnothing$, and pairwise-$\mathrm{dr}$ membership characterization), as well as the regular-open remark at L47 ($\mathrm{Sup}(\mathcal{F}) = \mathbb{I}\mathbb{C}(\bigcup \mathcal{F})$ and $V = t \setminus \mathbb{C}(r)$).
2. **Reduction & Formula $\Psi_{\mathcal{D}} = \Box_u \chi$ ([`PROOF.md`](PROOF.md) §2, L51–104):** **SOUND.**
   - Harel's recurrent $\mathbb{N} \times \mathbb{N}$ domino problem (distinguished tile $D_1$ occurring infinitely often in the first row $\{u \in \mathbb{N} \mid t(u, 0) = D_1\}$, equivalent by coordinate swap to the first-column formulation cited in `lmcs.tex` ll. 2300–2305 from `[Harel-85]`) is $\Sigma^1_1$-complete, so its complement is $\Pi^1_1$-complete.
   - Confirmed $\Psi_{\mathcal{D}}$ uses strictly $\mathcal{L}_{\mathrm{RCC5}}$ syntax (`[dr], [eq], [pp], [ppi], [po]` + Booleans, $49 + m$ variables, size $O(m^2 + |H| + |V|)$, empty disjunction $\bot$, empty conjunction $\top$).
3. **Helper Lemma 1 ([`PROOF.md`](PROOF.md) §3, L110–119):** **SOUND.**
   - Both directions of Lemma 1(1) (exact characterization of 2-element suprema $\mathrm{Sup}(\{x, y\})$ for disjoint $X, Y$ with pairwise-$\mathrm{dr}$ $X \cup Y$, and uniqueness of $(x, y)$) and Lemma 1(2) ($\neg\mathrm{po}$ on $E$ forces partial bijection) verified without gap.
4. **Soundness ([`PROOF.md`](PROOF.md) §4, L122–150):** **SOUND.**
   - Checked $\mathfrak{M}$ over $\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ ($w_{1,k} = [2k, 2k+1] \times [0,1]^{n-1}$, $w_{2,k} = [-2k-2, -2k-1] \times [0,1]^{n-1}$) at **every** arbitrary regular closed region $r \in \mathbb{R}^n_{\mathrm{reg}}$ (including regions with extra dust, boundary-touching regions, and partial overlaps).
   - Connectedness axiom (L82) verified against arbitrary dust regions: if $r \models \langle\mathrm{ppi}\rangle z_c \wedge [\mathrm{po}]\neg\mathrm{succ}_c \wedge [\mathrm{po}]\neg a_c$, induction on $k$ forces $w_{c,k} \subseteq r$ for all $k \in \mathbb{N}$ (at $k = 0$, $w_{c,0} \subsetneq r \subsetneq w_{c,0} \cup w_{c,1}$ is ruled out by Lemma 0(5) + $[\mathrm{po}]\neg a_c$; at $k \ge 1$, $r \subsetneq e_k$ is ruled out by $w_{c,0} \mathrel{\mathrm{dr}} e_k$), so $r \models [\mathrm{dr}]\neg a_c$.
   - Exactness of $d_{ij}, h_{ij}, v_{ij}$ (both directions for arbitrary $r \in \mathbb{R}^n_{\mathrm{reg}}$) and $\chi_{\mathrm{inf}}, \chi_{\mathcal{D}}$ verified verbatim.
5. **Completeness ([`PROOF.md`](PROOF.md) §5, L154–200):** **SOUND.**
   - **Claim 1:** Pairwise-$\mathrm{dr}$ $W_1 \cup W_2$, unique $z_c^{\mathfrak{M}} = \{w_{c,0}\}$, bijection $S_c : W_c \to W_c \setminus \{w_{c,0}\}$, and $W_c = I_c$ proved cleanly by evaluating the connectedness axiom at the infinite supremum $t := \mathrm{Sup}(I_c) \in \mathfrak{T}_{\mathrm{reg}}$ (which exists in every full concrete $\mathfrak{T}_{\mathrm{reg}}$ by Lemma 0(1) — precisely isolating why full concrete structures fail r.e. while substructures are r.e. per Theorem 27!).
   - **Claim 2:** $S_3 : A_3 \to A_3 \setminus z_3^{\mathfrak{M}}$ is a bijection with $z_3^{\mathfrak{M}} \neq \varnothing$ (valid even if $|z_3^{\mathfrak{M}}| \ge 2$), so $\{S_3^r(u_0) : r \in \mathbb{N}\}$ are pairwise distinct in $A_3 \subseteq g^{\mathfrak{M}}$, proving $g^{\mathfrak{M}}$ is Dedekind-infinite.
   - **Claim 3:** Exact identification of $d_{ij}^{\mathfrak{M}}, h_{ij}^{\mathfrak{M}}, v_{ij}^{\mathfrak{M}}$ in general $\mathfrak{T}_{\mathrm{reg}}$, uniqueness of horizontal/vertical witness triples $\eta_{u,v}, \nu_{u,v}$ via Lemma 0(6) and mod-3 disjointness, extraction of compatible $t : \mathbb{N} \times \mathbb{N} \to D$, and infinitude of $\{u \in \mathbb{N} \mid t(u, 0) = D_1\}$ via Claim 2 and L101.

### Minor Non-Blocking Editorial Note
- [`PROOF.md`](PROOF.md) L213 cites Harel (1985) *Ann. Discrete Math.* 24 (1985), 51–71 without its DOI; CrossRef confirms exact DOI `10.1016/S0304-0208(08)73075-5` and exact pages `51–71` (more accurate than `lmcs.tex` L3489's `51--72`).

---

## 3. Computational Verification & Independent Clean-Room Tests

1. **Author's [`verify.py`](verify.py) (606 lines):**
   - Executed `.venv/bin/python -B -W error -u targets/lutz-cs0605064-rcc5-non-re/verify.py`: exit `0`, `PASS` (49 + $|D|$ variable syntax validator, Lemma 0 on $N = 1..5$, full powerset truncated grids $(3,3),(4,4),(5,3)$ over 63/255 regions, adversarial mutations on 511 regions: $N + C_3$ cycle cheat caught by connectedness at $t = \{0,1,2\}$, non-singleton $z_1$, non-functional $\mathrm{succ}_{1,0}$, finite-$g$ impossibility, bad $g$-coupling, non-tileable $D_{\mathrm{bad1}}/D_{\mathrm{bad2}}$ all 512 colorings).
   - External AST audit: `IMPORTS = []`, `FLOATS = []`, `BAD_CALLS = []` (zero imports, zero floats/div/pow/mod).
   - `tools.gen_index.parse_target_md`: parses cleanly with `status: audited`.
2. **Independent Zero-Import Clean-Room Suite (`/tmp/audit_lutz_0605064/cleanroom_rcc5.py`):**
   - Ran `.venv/bin/python -B -W error -u /tmp/audit_lutz_0605064/cleanroom_rcc5.py`: exit `0`, `ALL 3 CLEANROOM SUITES PASS`:
     - **Test 1 (Non-discrete / non-Hausdorff topologies):** Verified exact interior/closure, `dr` equivalence, and Lemma 0(1)–(5) for **both** regular closed (`RC`) and regular open (`RO`) domains on Sierpiński space, 3-point indiscrete space, 4-point non-Hausdorff poset, and 5-point non-$T_0$ Alexandrov topology.
     - **Test 2 (Genuine 1D Euclidean $\mathbb{R}^1_{\mathrm{reg}}$ interval unions):** Tested Lemma 0(5), the connectedness axiom (L82), and $\chi_{\mathrm{grid}}$ minimality across 12 adversarial Euclidean regular closed sets with extra dust (`[0, 6]`), boundary-touching (`[0, 8]` touching `[8, 12]`), partial overlaps (`[0, 10]`), strict gap subregions (`[0, 4] \cup [8, 10]`), and dust-padded $h_{0,0}$.
     - **Test 3 (Claim 2 non-singleton $z_3$):** Confirmed Dedekind-infiniteness requires no uniqueness axiom on $z_3$.

---

## 4. Literature, Synonym-Shift, & Bibliography Audit (2006–2026)

Conducted blind 5-front sweep (with Flash helper `@lutz-audit-lit`, killed after integration, plus direct Pro verification of `lmcs.tex`, CrossRef DOIs `10.2168/lmcs-2(2:5)2006` and `10.1016/S0304-0208(08)73075-5`, OpenAlex `10.1017/s175502032200003x`, `tools/isitsolved_watch.py`, `tools/novelty_grep.py`, and `search_web`):

- **Post-reset OpenAlex `filter=cites:W2953192726` (HTTP `200`, `41/41` citers) + Semantic Scholar (`66/66` identical on `ARXIV:cs/0605064` & `DOI:10.2168/lmcs-2(2:5)2006`) + OpenCitations v2 (`17` LMCS + `3` AiML 2004):**
  - All `9/9` returned 2025–2026 OA citers inspected (6 full OA PDFs/`.src` + 2 abstracts + 1 handbook chapter) and all `32/32` 2003–2023 OA citers + unique S2 citers (incl. `arXiv:2004.14755` Vakarelov, `AiML 2008` Nenov–Vakarelov, `AiML 2010` Tinchev–Vakarelov, Nenchev 2011/2013, Shapirovsky 2006/2007, KPWZ 2008/2010/2013, Pagliarini–Sciavicco 2021) checked $\to$ **`0` prior settlements**.
  - **Closest related work — Li & Wang (2022), *Mereological Bimodal Logics*, *Rev. Symbolic Logic* 15(4):823–858 (`10.1017/s175502032200003x`):** Verified via CrossRef, OA, Cambridge Core snippets, and all 3 OCv2 2nd-hop citers (Wang–Wang *WoLLIC 2022* / *APAL 2025* `10.1016/j.apal.2025.103553`; Gruszczyński–Li *Studia Logica 2024/2025* `10.1007/s11225-024-10122-4`). Proves frame correspondences and incompleteness of `MGM` (via a Goranko formula), leaves decidability open, and does **not** prove non-r.e. / $\Pi^1_1$-hardness of $L_{\mathrm{RCC5}}$ or GEM bimodal logic.
- **Synonym-shift & registries:** Web/arXiv/OA sweeps across `RCC5`/`RCC-5`/`L_RCC5` + `mereological modal logic` / `complete Boolean algebra` / `general extensional mereology` / `regular closed` + `Pi^1_1` / `recursively enumerable`, plus `isitsolved_watch.py`, `novelty_grep.py` (0/462), DataCite, Zenodo, HAL, Figshare, GitHub (`1337isnot1337/solved-conjectures`=0, `LuminaBench/solved-conjectures`=0, `facebookresearch/atlas-lean#48687`=RCC8 only), Palomar CC0 (rev 3950), and HexagonMath: **`0` prior resolutions**.

---

## 5. Gate 3 Residuals

1. **OpenAlex unauthenticated daily budget exhausted** after retrieving `41/41` `filter=cites:W2953192726` (count gap: `cited_by_count=45` vs `41` returned, incl. 1 in 2025; `W4301230659` AiML 2004 `c=13` and OA `search=` returned HTTP `429`, partially mitigated by OCv2 `3/3` + S2 `66/66`).
2. **Transient API `429`s:** `arxiv_fetch.py query`, DataCite broad OR, and 3 secondary S2 queries hit HTTP `429` (mitigated via `search_web` `site:arxiv.org` and local `.src` scans).
3. **Paywalled VoRs / unreadable PDFs (abstracts/snippets verified, full text unread):** Li & Wang 2022 (`10.1017/s175502032200003x`), Wang & Wang 2025 (`10.1016/j.apal.2025.103553`), Milella et al. 2026 (`10.1016/j.knosys.2026.117432`), Cavina et al. 2026 (`10.1016/j.array.2026.100893`), Wolter & Özçep 2026 (`10.1515/9783111386690-012`), Morales Nicolás 2010 PhD (SSL error), and Weizmann Harel 1985 PDF (HTML interstitial, not bypassed).
