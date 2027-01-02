# Blind Adversarial Audit (Pass-2): `beohar-cuijpers-eptcs2010-desync-wellposed`

**Verdict (Pass-2):** `PASS` (`blockers=0`, `nits=3`)

**Audited file SHAs (Pass-2):**
- [TARGET.md](TARGET.md): `8054c09b68bd617c8067376751b8565dd82363b8612661009f6466a155ceb4b1` (`sha8=8054c09b`, `41` lines, `3,866` B)
- [PROOF.md](PROOF.md): `064b77740c3defc40c0b53df697b8b6ff6f81c570cdda58511e4e5bcad546cf4` (`sha8=064b7774`, `97` lines, `19,514` B)
- [verify.py](verify.py): `92b4746efb05f00b4b5e12f6d625f86a4acbf3a58254b86f4b212d0dd6818b06` (`sha8=92b4746e`, `599` lines, `22,182` B, `4,600` AST nodes)

---

## 1. Resolution of Pass-1 Blockers and Nits

All three Pass-1 blockers (`B1–B3`) and all three Pass-1 nits (`N1–N3`) are cleanly resolved with zero regressions:

- **B1 (`RESOLVED` — [TARGET.md](TARGET.md) verbatim VoR quote & raw label removal):** Replaced raw source labels and BibTeX key across L28, L32, L34, and L36 with exact compiled VoR PDF (p. 112) text: `Definition 5.2`, `Definition 5.3`, `Definition 5.4`, and `[8]` (Fischer & Janssen, CONCUR '96).
- **B2 (`RESOLVED` — [TARGET.md](TARGET.md) L16 license accuracy):** Updated `license:` to accurately state `"Author copyright (PDF p. 1 prints © H.Beohar & P.J.L.Cuijpers); arXiv non-exclusive distribution license (http://arxiv.org/licenses/nonexclusive-distrib/1.0/)"`, matching VoR PDF p. 1 and the resolved `doi:10.4204/EPTCS.38.10` landing page.
- **B3 (`RESOLVED` — [PROOF.md](PROOF.md) L52 Proposition 1 VoR citation):** Replaced the nonexistent equation/page citation with the exact compiled VoR location: the unnumbered displayed equation $\rho_f(S) \leftrightarroweq \partial_H(P \parallel_\gamma S)$ at the bottom of Section 4, p. 106, with $f(!a) = f(?a) = \mathord{?!}a$ on p. 107.
- **N1–N3 (`RESOLVED`):**
  - **N1:** Fixed [PROOF.md](PROOF.md) L39 typo to $c \xrightarrow{x} c'$ (and $C \xrightarrow{wx} c'$).
  - **N2:** Added explicit underlying event-name disjointness $I_P^? \cap I_P^! = \emptyset$ (VoR pp. 104, 107–108) in [PROOF.md](PROOF.md) L11 and Lemma 1 (L19).
  - **N3:** Removed `age_years` from [TARGET.md](TARGET.md) YAML, updated YAML `published: "2010-10-27"`, and removed the timestamp from `## Resolution Summary (Conjecture 2 only)` (L38).
- **Updated §4 literature check ([PROOF.md](PROOF.md) L96):** Clean, self-contained summary of Harsh Beohar's 2013 TU Eindhoven PhD thesis (Chapters 3–4) and *SCP* 2014 leaving Conjecture 2 open; zero worker handles, zero HTTP codes, zero local links.

---

## 2. Mathematical Integrity & Verifier Summary

- **Compiled VoR PDF verified (all 16 pages, Pass-1 & Pass-2):** *EPTCS* **38** (`arXiv:1010.5572`, SHA-256 `88b2d1153c077c4d075afac8b646bf45a94713bd766e9dda7652b2bc32a8b585`) matches [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) on authors, title, venue, definitions, and verbatim Conjecture 2 scope (Conjecture 1 excluded).
- **Proof soundness ([PROOF.md](PROOF.md)):** Lemma 1, Theorem 1 (potential $\Phi(a) = (n - |\nu|) + |\mu|$ giving $\tau$-acyclicity and exact collapse of all equivalences between failure equivalence and unrooted branching bisimilarity for finite $n \in \mathbb{N}^+$, $m \in \mathbb{N}^+ \cup \{\infty\}$), Proposition 1 (unconditional trace equality under $\rho_f(S) \leftrightarroweq C$), and Theorem 2 (5-state $u.a.v + a.u.w$ counterexample satisfying well-posedness and reordering, failing only diamond, with exact deadlocks on trace `au` for all $m, n \in \mathbb{N}^+ \cup \{\infty\}$) are 100% airtight.
- **Verifier ([verify.py](verify.py), untouched `92b4746e`):** `599` lines, `22,182` B, `4,600` AST nodes, imports strictly `{ast, signal, sys}`, `0` `/`, `0` `//`, `0` `**`, `0` `float`, `signal.alarm(30)`, hardened `ast_self_audit()`, zero tautological stubs. Re-run with `.venv/bin/python -u -B -W error` under `PYTHONHASHSEED=1` and `2`: `RC=[0, 0]`, `DET=True`, empty stderr, `0.05–0.06`s, `NO_PYCACHE=OK`.
- **Hygiene & balance:** [TARGET.md](TARGET.md) (`0` display / `0` inline; only exempt YAML `status:`/`owner:`) and [PROOF.md](PROOF.md) (`14` display / `774` inline; `leaks={}`, `raw_L=[]`) have balanced math delimiters, relative links only, zero local paths or URIs, and `NO_PYCACHE=OK`.

---

## 3. Remaining Blockers & Minor Non-Blocking Nits

### Blockers (`0`)
None.

### Minor Non-Blocking Nits (`3`)
1. **Preprint vs. journal page number in [PROOF.md](PROOF.md) L96:** Cites `*Science of Computer Programming* **91**(A):45–69, 2014, p. 29` (`p. 29` is outside journal pagination `45–69`, likely referring to a preprint page).
2. **One-day date mismatch in [TARGET.md](TARGET.md) L17 vs. L26:** YAML L17 sets `published: "2010-10-27"` while body L26 prints `published 2010-10-26`.
3. **Code comment names in [verify.py](verify.py) L391, L400, L409:** Internal Python comments write `def-wellposed`, `def-reordering`, `def-diamond` (cosmetic comment strings only; semantics match Definitions 5.2–5.4 verbatim).
