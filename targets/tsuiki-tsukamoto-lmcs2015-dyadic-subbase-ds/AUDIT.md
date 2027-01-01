# Independent Blind Audit: Tsuiki–Tsukamoto Proposition 4.5 Analogue for $D_S$

- **Target:** [TARGET.md](TARGET.md)
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py)
- **Pass-1 Verdict:** `NEEDS_REVISION` (core mathematical refutation and verifier sound; 3 wrong compiled VoR proposition numbers and 4 off-by-one `0revise6.tex` line ranges in [PROOF.md](PROOF.md))
- **Pass-2 Verdict:** **`PASS`** (all Pass-1 citation/line-range items `C1–C2` and the L127 polish cleanly resolved; zero blocking or mathematical defects remaining)

## Executive Summary

The mathematical refutation of Item (1) of the admissibility analogue of Proposition 4.5 for $D_S$ via Example 5.6 ($A = P \cup \mathbb{N}^+$, $S^A$) in [PROOF.md](PROOF.md) Sections 2–3 is **100% mathematically sound, complete, and self-contained**, and every Pass-1 revision item has been verified in Pass 2:

1. **Primary-source citations resolved (`C1–C2`):** All three compiled *LMCS* VoR proposition numbers (`Proposition 2.7` [`ppp1`, VoR p. 7] at L24/L67; `Proposition 5.5` [`prop:urysohn`, VoR p. 12] at L138; `Proposition 3.4` [`p:1234`, VoR pp. 8–9] at L138) and all four `0revise6.tex` line ranges (`L227–256` + VoR p. 3 / `L349` at L23; `L439–651` at L24; `L420–425` at L30/L75/L140; `L470–485` at L78) now match the compiled published *LMCS* VoR PDF and `0revise6.tex` verbatim.
2. **Core refutation & Step 4 polish:** Lemma 1, Section 3 Steps 1–4 (including the explicit $n \ge k + 3$ step now added at L127), Section 4 remarks, and open scope for Item (2) (regular $X$) are completely airtight.
3. **Verifier unchanged & passing:** [verify.py](verify.py) retains identical SHA-256 `dcfb2b9394859c3384637b8dd557b1396698fce67cfda7386df1962a9126c7ff` (prefix `dcfb2b93`), `4500` AST nodes, `ast`/`signal`-only imports, `signal.alarm(30)`, `RC=0` with `-W error`, deterministic output across `PYTHONHASHSEED=1, 2`, and zero `__pycache__`/`.pyc` artifacts.

---

## 1. Primary-Source Verification (*LMCS* VoR PDF & `0revise6.tex`)

Verified directly against the compiled published *LMCS* Version of Record PDF (`https://lmcs.episciences.org/1175/pdf`, 19 pp., SHA-256 `fa29ac0a62c2273151ee87ed69b03b1525bcc38165da65bd36bf05f3cd6dc8eb`, byte-for-byte identical to `arXiv:1401.1393`) and `0revise6.tex` (1837 lines, archive SHA-256 `f8944ef1b6a310b512b6aa411dcfc50b66d329acfc50d6ef83e844688776bae6`):

- **Metadata & verbatim excerpt (PASS):** Authors (Hideki Tsuiki, Yasuyuki Tsukamoto), title (*Domain Representations Induced by Dyadic Subbases*), venue (*Logical Methods in Computer Science*, Vol. **11**(1:17), pp. 1–19, 2015, published Mar. 31, 2015), DOI (`10.2168/LMCS-11(1:17)2015`), `arXiv:1401.1393`, and the verbatim open-question excerpt on VoR p. 11 (`0revise6.tex:L1068–1070`) match the compiled VoR PDF.
- **Pass-2 verification of `C1` (PASS):**
  - L24 & L67: `Proposition 2.7` (`ppp1`, VoR p. 7; `0revise6.tex:L649`).
  - L138: `Proposition 5.5` (`prop:urysohn`, VoR p. 12; `0revise6.tex:L1232`).
  - L138: `Proposition 3.4` (`p:1234`, VoR pp. 8–9; `0revise6.tex:L817–823`).
- **Pass-2 verification of `C2` (PASS):**
  - L23: `0revise6.tex:L227–256`, VoR p. 3 / `L349` for $K(\mathbb{T}^\omega) = \mathbb{T}^*$.
  - L24: `0revise6.tex:L439–651`.
  - L30, L75, L140: `0revise6.tex:L420–425`.
  - L78: `0revise6.tex:L470–485`.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Domain embedding & Lemma 4.7(1) (L26–L29, PASS):** Injectivity, order-embedding, preservation of directed suprema of $\iota : D_S = \mathrm{Idl}(K_S) \hookrightarrow \mathbb{T}^\omega$, Scott-continuity of coordinate projections $p \mapsto p(i)$ on $D_S$, equality of subspace topologies on $\widetilde{A}$ in $D_{S^A}$ and $\mathbb{T}^\omega$, and Lemma 4.7(1) ($p|_n \in K_S$) are independently verified.
- **Lemma 1 — Example 5.6 ($A = P \cup \mathbb{N}^+$, $S^A$) (L35–L67, PASS):** Resolves the variable-capture typo in `0revise6.tex:L1255–1256` cleanly. Second-countable Hausdorff property, openness and mutual exterior property $\mathrm{ext}_A(S^A_{n,0}) = S^A_{n,1}$, tent-map orbit values $\varphi_{S^A}(x) = \varphi_G(x) \in \{0,1\}^\omega$ ($x \in P$) and $\varphi_{S^A}(m) = \bot^m 1 0^\omega$ ($m \in \mathbb{N}^+$), basic neighbourhoods at $x \in P$ and $m \in \mathbb{N}^+$, and independence (hence properness via Proposition 2.7) are completely rigorous.
- **Section 3 — Non-admissibility of $(D_{S^A}, \widetilde{A}, \varphi_{S^A}^{-1})$ (L71–L133, PASS):**
  - Invoking admissibility on $(\mathbb{T}^\omega, \widetilde{A}, \varphi_{S^A}^{-1})$ ($\widetilde{A}$ Scott-dense by independence; $\varphi_{S^A}^{-1}$ continuous since $\varphi_{S^A}$ is an embedding) forces a total Scott-continuous $\phi : \mathbb{T}^\omega \to D_{S^A}$ fixing $\widetilde{A}$ pointwise.
  - Step 1 (L90–L92): directed chain $q_k = \bot 1 0^k \bot^\omega \nearrow x_1 = \bot 1 0^\omega$ gives $k \ge 1$ with $\phi(q_k)(1) = 1$.
  - Step 2 (L94–L99): $q_k, x_{k+2} \sqsubseteq r_k = \bot 1 0^k 1 0^\omega$ give $\phi(r_k)(1) = \phi(r_k)(k+2) = 1$.
  - Step 3 (L101–L124): explicit dyadic-irrational witnesses $u_0, u_1 = 1/2 \mp (\varepsilon + \delta) \in P$ (with $\varepsilon = 2^{-(k+2)}(1 - 2^{-(m+2)})$, $\delta = \frac{1}{3 \cdot 2^{k+m+10}}$) satisfy $r_k^{(m)} \sqsubseteq \varphi_{S^A}(u_0), \varphi_{S^A}(u_1)$ and disagree at index $0$, forcing $\phi(r_k^{(m)})(0) = \bot$ for all $m \ge 0$ and hence $\phi(r_k)(0) = \bot$ by Scott-continuity.
  - Step 4 (L126–L133): $p^* = \phi(r_k) \in D_{S^A}$ has $p^*(0) = \bot$ and $p^*(1) = p^*(k+2) = 1$ ($k+2 \ge 3$); Lemma 4.7(1) gives $p^*|_{k+3} = \varphi_{S^A}(a)|_n \in K_{S^A}$, and L127 now explicitly notes $p^*(k+2) = 1 \neq \bot \implies n \ge k+3 \implies \varphi_{S^A}(a)|_{k+3} = p^*|_{k+3}$, contradicting both $a \in P$ and $a \in \mathbb{N}^+$.
- **Section 4 — Scope & remarks (L135–L140, PASS):** Item (2) (regular $X$) explicitly left open; regularity obstruction accurately cites Proposition 5.5 and Proposition 3.4; Example 4.6 incomparability verified; unread follow-ups (*MSCS* 2017, Tsukamoto 2016 PhD thesis) and lack of formalization/peer review honestly disclosed.

### Literature & Novelty Check

Checked all 4 OpenAlex citing works of `doi:10.2168/LMCS-11(1:17)2015` / `arXiv:1401.1393` (Pauly & Tsuiki `arXiv:1604.00258v3`; Tsukamoto & Tsuiki *MSCS* **27**(8):1625–1638, 2017 Crossref abstract; Tsukamoto 2016 Kyoto PhD thesis metadata; Tsukamoto *LMCS* **13**(1:18), 2017) as well as VoR p. 14 (`0revise6.tex:L1397–1402`). No published refutation of Item (1) for $D_S$ was found (with full texts of *MSCS* 2017 and Tsukamoto's thesis honestly noted as unread on L140).

---

## 3. Verifier Audit (`verify.py` — Pass 2)

Re-verified SHA-256 and executed `.venv/bin/python -u -B -W error targets/tsuiki-tsukamoto-lmcs2015-dyadic-subbase-ds/verify.py`:

- **SHA-256 & AST nodes (PASS):** `dcfb2b9394859c3384637b8dd557b1396698fce67cfda7386df1962a9126c7ff` (prefix `dcfb2b93`, unchanged) and `4500` AST nodes.
- **Execution & purity (PASS):** `RC=0` with zero warnings, deterministic across `PYTHONHASHSEED=1, 2`, `ast`/`signal`-only imports, zero `float`/`complex`/`/`/`**`/`pow`, `signal.alarm(30)`, self-AST audit, no CLI flags, zero `__pycache__`/`.pyc`, zero tautological stubs:
  ```text
  AST_AUDIT=PASS nodes=4500
  SUITE1_TENT_GRAY=PASS slopes=126 om=51 ir=210 ext=258
  SUITE2_DIST_AND_INDEP=PASS dist=525 indep=363
  SUITE3_REFUTATION_WITNESS=PASS km_pairs=42 reg_checks=20 ex46_incomp=OK
  ALL_CHECKS_PASSED
  ```

---

## 4. Formatting, Links, and Hygiene Audit (Pass 2)

- **[PROOF.md](PROOF.md) (140 lines, PASS):** Balanced math delimiters (`22` `$$`, `990` single-`$`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`; zero local-filesystem URI links or absolute home paths; zero internal pipeline leaks; zero stale Pass-1 citations.
- **Non-blocking note on [TARGET.md](TARGET.md):** Outside the mandatory YAML frontmatter keys on L4–L5 (not flagged), body lines L42, L52, L54 retain draft novelty-stage/status headings if [TARGET.md](TARGET.md) is later cleaned for external publication.
