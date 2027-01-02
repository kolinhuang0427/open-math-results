# Independent Blind Audit (Pass 1) — Lee–Luttik (EPTCS 2016: UPD for Finite $\pi$-Calculus Modulo Strong Full Bisimilarity)

- **Verdict:** **`PASS`** (`0` blockers, `3` nits).
- **Audited Artifacts & Digests:**
  - [TARGET.md](TARGET.md) — `46` lines, `3,742` B, SHA-256 `2c0ef9d1f1661524ac930df776b510682374256c8cee9436fceadc3480ea46bd` (`sha8=2c0ef9d1`).
  - [PROOF.md](PROOF.md) — `152` lines, `26,382` B, SHA-256 `519eb3c6348bae6729b79d36caecbac5d4fbd4b13db9220efcfc0c031dfdd576` (`sha8=519eb3c6`).
  - [verify.py](verify.py) — `612` lines, `21,776` B, SHA-256 `c7f707e5393c489d6ae21d531c65ff52bd3c0b373ff1f7bb66e3db64551c80c2` (`sha8=c7f707e5`).

---

## 1. Executive Summary

The disproof in [PROOF.md](PROOF.md) resolves the open question of Matias David Lee and Bas Luttik (*EXPRESS/SOS 2016*, *EPTCS* **222**, Section 6 *Final Remarks*, p. 58) in the **negative (`NO`)**: unique parallel decomposition (UPD) fails for the finite (replication-free) $\pi$-calculus of Lee and Luttik (Section 3, Definition 5, p. 48, which includes the match operator $[x=y]\pi$) modulo strong full bisimilarity $\sim^c$, as well as modulo late strong full bisimilarity $\sim_\ell^c$ and open strong bisimilarity $\sim_o$.

The counterexample $F_1 \mid F_2 \mid F_3 \sim^c G \mid G \mid H'$ (with $H' \sim^c H$ avoiding nested matches) is **mathematically complete, elementary, and airtight**:
- All six processes are syntactically valid, finite, replication-free, prefix-guarded terms of Definition 5 (p. 48), hence belong to $\Pi_{\mathrm{fin}}$ (and to $\Pi_f$ under every substitution).
- Equivalence across all substitutions reduces cleanly to the $B_3 = 5$ partitions of $\{a, b, c\}$ via the Boolean-sum identity $(p \lor q) + (q \lor r) + (r \lor p) = 2(p \lor q \lor r) + (p \land q \land r)$, which holds on every equivalence partition because transitivity of equality excludes having exactly two of $a=b, b=c, a=c$ true.
- Universal $\sim^c$-indecomposability across the **entire** calculus $\Pi$ (including processes with replication, input, output, and restriction) is rigorously established by the mismatch-free $\rho$-Preservation Lemma (Section 3.1) across all 13 printed + 4 omitted symmetric rules of Table 1 (p. 48).
- The extension to $\sim_\ell^c$ and $\sim_o$ (Section 5) is sound and was additionally cross-checked against an independent 439-state greatest-fixed-point open-bisimulation computation.
- Scope boundaries (reliance on the paper's match operator $[x=y]\pi$; match-free synchronous fragment and weak full bisimilarity $\approx^c$ remaining open) are disclosed transparently.

---

## 2. Primary Source, Verbatim Statement, License, and Prior-Art Check

- **Primary VoR PDF verified:** Matias David Lee and Bas Luttik, *Unique Parallel Decomposition for the $\pi$-calculus*, *EXPRESS/SOS 2016*, *EPTCS* **222**, pp. 45–59, 2016 (`doi:10.4204/EPTCS.222.4`, `arXiv:1608.03128`, published `2016-08-09` per Crossref). Verified PDF size `179,539` bytes, SHA-256 `8f717d120c7c7f87068ed69bbec3b6f12c36d2251494dd78c47d8e966f0353d6` — exact match to [TARGET.md](TARGET.md) L11 & L23.
- **Authors & order verified:** Matias David Lee, Bas Luttik (matches PDF p. 1 and Crossref).
- **License verified:** Author copyright, EPTCS non-exclusive open-access distribution (no CC badge on PDF p. 1 or p. 15; Crossref `license: None`; arXiv non-exclusive distribution license) — exact match to [TARGET.md](TARGET.md) L13.
- **Verbatim open problem quote verified:** [TARGET.md](TARGET.md) L29–L40 matches *EPTCS* **222** Section 6 (*Final Remarks*), p. 58 character-for-character (including citation `[20]`, Sangiorgi and Walker 2001, p. 59).
- **Internal paper citations verified:** Definition 5 (p. 48), Table 1 (p. 48, 13 printed rules plus 4 omitted symmetric rules, and the literal `(Mat)` print typo `P` vs `P'`), Convention 1 (p. 48), Definition 6 (p. 48), non-congruence discussion (p. 49), Definitions 8–9 (pp. 49–50), Definition 10 (p. 50), Lemma 8 (p. 52), Corollary 1 (p. 54), and Section 6 (p. 58) all match the compiled VoR PDF.
- **Brief prior-art / journal-version check:** Web, Crossref (`cited-by: 0`), and Semantic Scholar (`citationCount: 1`, an unrelated 2018 conference paper) checks found no journal version of Lee–Luttik (2016) and no prior resolution of UPD modulo strong full bisimilarity in this calculus. (Full literature gate runs separately.)

---

## 3. Adversarial Mathematical Verification of [PROOF.md](PROOF.md)

Every section of [PROOF.md](PROOF.md) was audited adversarially:

1. **Syntax & finiteness (Section 1, L29–L48): SOUND.**
   - Every factor $F_1, F_2, F_3, G, H', H$ conforms strictly to Definition 5 (p. 48). $H' = \nu z([a=b]\bar{z}a.0 \mid [b=c]z(w).0)$ uses no nested matches.
   - Syntactic size $\mathrm{sz}$ is invariant under $\alpha$-conversion and name substitution, strictly decreases along every transition on $\Pi_{\mathrm{fin}}$, and implies unweighted $\mathrm{depth}(U \mid V) = \mathrm{depth}(U) + \mathrm{depth}(V)$ on $\Pi_{\mathrm{fin}}$ (verified across `(Par-L/R)`, `(Comm-L/R)`, `(Close-L/R)`, `(Res)`, `(Open)`). Under the literal Table 1 `(Mat)` print typo, all six factors still have identical transitions because every guarded continuation is $0$ and $0\{y/w\} = 0$.
2. **Equivalence across all substitutions (Section 2, L50–L73): SOUND.**
   - Capture-avoiding substitution on $H'$ keeps $z, w \notin \{\sigma(a), \sigma(b), \sigma(c)\}$ with $z \neq w$; `(Res)` and `(Open)` block all visible transitions of $H'\sigma$, leaving only the internal `(Comm-L)` synchronization under `(Res)` when $\sigma(a) = \sigma(b) = \sigma(c)$ (target $\nu z(0 \mid 0) \sim 0$), proving $H' \sim^c H$.
   - Exhaustive check of all $B_3 = 5$ partitions of $(\sigma(a), \sigma(b), \sigma(c))$ confirms $(F_1 \mid F_2 \mid F_3)\sigma \sim (G \mid G \mid H')\sigma \sim (G \mid G \mid H)\sigma$ for every $\sigma$, hence $F_1 \mid F_2 \mid F_3 \sim^c G \mid G \mid H' \sim^c G \mid G \mid H$.
3. **$\rho$-Preservation Lemma & universal indecomposability (Section 3, L75–L119): SOUND.**
   - For any derivation $\mathcal{D}$ of $U\sigma \xrightarrow{\alpha} P'$, collecting all binding names (from $\nu z$, $x(z)$, and $\mathrm{bn}(\beta)$ throughout $\mathcal{D}$) into finite $B'$ and $\alpha$-converting $B'$ outside $\mathrm{fn}(U) \cup \sigma(\mathrm{fn}(U)) \cup \{a_0\}$ ensures that $\rho$ (fixing $B'$, mapping $\mathcal{V} \setminus B'$ to $a_0$) satisfies $\rho^{-1}(z) = \{z\}$ for every $z \in B'$.
   - Because $\rho^{-1}(z) = \{z\}$ and $\rho(z) = z$ for all $z \in B'$, $\rho$ commutes capture-free with every binder $z \in B'$ ($(x(z).P)\rho \equiv_\alpha \rho(x)(z).(P\rho)$ and $(\nu z(P))\rho \equiv_\alpha \nu z(P\rho)$) and preserves every negative side condition ($z \notin \mathrm{fn}(Q)$, $z \notin n(\beta)$, $z \neq x$). None of the 13+4 operational rules imposes any side condition on premise target processes, so the existential induction hypothesis ($\exists Q',\, P\rho \xrightarrow{\beta\rho} Q'$) goes through cleanly on all 13 printed and 4 symmetric rules (including `(Inp)` with arbitrary received name $y$, `(Open)`, `(Close-L/R)`, and all three replication rules).
   - At the root, $(U\sigma)\rho \equiv_\alpha U\sigma_*$, yielding the contradiction $U\sigma_* \to$.
   - Section 3.2 cleanly rules out any visible move on $U\sigma_*, V\sigma_*$ and simultaneous $\tau$-moves on both when $U\sigma_* \mid V\sigma_* \sim X\sigma_* \sim \tau.0$, forcing $U\sigma_* \not\to$ or $V\sigma_* \not\to$ and hence $U \sim^c 0$ or $V \sim^c 0$ over **all** $U, V \in \Pi$.
4. **Pairwise distinctness (Section 4, L121–L130): SOUND.**
   - Substitutions $\sigma_{ab}, \sigma_{bc}, \sigma_{ac}$ separate every pair among $\{F_1, F_2, F_3, G, H'\}$, so $\{F_1, F_2, F_3\}$ and $\{G, G, H'\}$ share no $\sim^c$-equivalent factors.
5. **Late strong full ($\sim_\ell^c$) and open strong ($\sim_o$) bisimilarity (Section 5, L132–L152): SOUND.**
   - All three basic open strong bisimilarities hold (including all three non-injective specializations of $H'$ and $H$, each reducing to $[x=y]\tau.0$ modulo $\sim_o$), making the union $\mathcal{R}$ of $\sim_o$ and the injective pairs a valid open strong bisimulation. Standard inclusions $\sim_o \subseteq \sim_\ell^c \subseteq \sim^c$ and identical deadlock characterization ($\forall \sigma, W\sigma \not\to \implies W \sim_o 0$) transfer non-triviality, indecomposability, and distinctness simultaneously to $\sim_\ell^c$ and $\sim_o$.

---

## 4. Verifier Audit ([verify.py](verify.py))

- **AST & purity inspection:** `612` lines, `21,776` B, `5,363` AST nodes. Imports strictly `['ast', 'signal', 'sys']` (`ImportFrom=[]`, zero aliases). `signal.alarm(30)` on L600 (`signal.alarm(0)` on L606). Zero `ast.Div`, zero `ast.FloorDiv` (`0` `//` ops), zero `ast.Pow`, zero `float`/`complex` constants, zero `random`, zero `sys.argv`, zero `eval`/`exec`/`compile`/`input`, single `open(__file__)`, zero bytecode cache artifacts. Hardened `ast_self_audit()` checks all of these internally.
- **Algorithmic soundness:** Clean-room implementation of finite $\pi$-calculus AST, capture-avoiding substitution `subst()`, early LTS `early_transitions()` matching Table 1 (including `(Open)`, `(Res)`, `(Par-L/R)`, `(Comm-L/R)`, `(Close-L/R)`), and exact greatest-fixed-point partition-refinement strong bisimilarity `strong_bisim()` — zero stubs or tautologies.
- **Internal metadata consistency:** [TARGET.md](TARGET.md) L46 and [PROOF.md](PROOF.md) L5 match the exact SHA-256 (`c7f707e5393c489d6ae21d531c65ff52bd3c0b373ff1f7bb66e3db64551c80c2`), line count (`612`), byte size (`21,776`), AST node count (`5,363`), and `0` `//` count.
- **Deterministic execution:** Executed `.venv/bin/python -u -B -W error targets/lee-luttik-eptcs2016-pi-upd-strong-full-bisim/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, empty stderr, byte-identical stdout (`DET=True`):
    ```text
    SUITE1_FULL_BISIM=PASS maps=27 table_rows=OK hp_no_vis=OK clash_zw=OK
    SUITE2_SZ_DEPTH_DIST=PASS sz_ok=6 depth_factor=1 depth_comp=3 sep_pairs=10
    SUITE3_OPEN_LATE=PASS basic_open=3 inj=6 noninj=21 late_no_free_inp=OK
    SUITE4_NEG=PASS nc1_no_hp=OK nc2_mismatch_split=27 nc3_g_vs_f1=OK nc4_weak_collapse=OK nc5_alpha=OK
    AST_AUDIT=PASS imports=ast,signal,sys nodes=5363 div=0 pow=0 float=0 cli=0
    OVERALL=PASS
    ```
- **Independent cross-check:** Executed an independent greatest-fixed-point **open strong bisimulation** refinement over the full 439-state transition-and-substitution closure of `LHS`, `RHS'`, `RHS`, and all six factors across all 27 substitutions on $\{a, b, c\}$ (`TRUE_OPEN_BISIM_GFP=PASS states=439`, confirming `LHS`, `RHS'`, `RHS` share block `0`, $\{F_1, F_2, F_3, G, H'\}$ occupy 5 distinct blocks, and $H', H$ share one block), plus an adversarial 9-process test zoo of the $\rho$-Preservation Lemma (`RHO_PRESERVATION_ZOO=PASS`).

---

## 5. Minor Nits (Non-Blocking)

1. **N1 ([PROOF.md](PROOF.md) L38 — bibliographic wording):** The parenthetical `"note the formal substitution-closure definition cited in an unprinted arXiv source remark does not appear in the compiled VoR PDF..."` is factually accurate and contains no filenames or line numbers, but citing Sangiorgi and Walker (2001) `[20]` directly without mentioning unprinted arXiv source material would be cleaner.
2. **N2 ([PROOF.md](PROOF.md) L26 — scope precision on parallel cancellation remark):** The side-remark on parallel cancellation ($P \mid R \sim^c Q \mid R \implies P \sim^c Q$) is valid on the replication-free (or substitution-closed finite) fragment $\Pi_{\mathrm{fin}}$ addressed by the Theorem, where $P\sigma, Q\sigma, R\sigma \in \Pi_f$ for every $\sigma$; explicitly qualifying `for replication-free P, Q, R ∈ Π_fin` would prevent confusion with raw Definition 10 $\Pi_f$, which is not closed under substitution (e.g., for $a \neq b$, $P = 0$, $Q = [a=b]\tau.0$, $R = [a=b]\tau.(!\tau.0)$ all lie in $\Pi_f$ with $P \mid R \sim^c Q \mid R$ yet $P \not\sim^c Q$).
3. **N3 ([verify.py](verify.py) L481–L535, L612 — minor polish):** `suite3_open_and_late()` verifies the three basic open equivalences and `strong_bisim` across all 27 maps (independently confirmed above by a direct 439-state GFP open-bisimulation check); guarding `sys.exit(main())` (L612) with `if __name__ == "__main__":` would allow importing helper functions without exiting.

---

## 6. Hygiene Check

- **Balanced math delimiters:** [TARGET.md](TARGET.md) (`0` display delimiters, `40` inline delimiters), [PROOF.md](PROOF.md) (`24` display delimiters, `1,040` inline delimiters) — all balanced.
- **Links & paths:** Only relative local links ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)); zero absolute filesystem paths, zero local file-URI schemes, zero raw TeX/source filenames or line numbers, zero sibling repository references, zero bytecode cache artifacts.
