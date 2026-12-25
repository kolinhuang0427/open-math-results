# Gate 1 Independent Verification — `schroder-stacs2009.1855-sel-cm-limits`

**Verdict: PASS** (zero mathematical defects; 2 tiny non-blocking precision nits below)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist in `targets/schroder-stacs2009.1855-sel-cm-limits/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows no prior entry for `STACS.2009.1855`, `0902.2072`, or `S_{ID,DIS,CM}`.

## 2. Primary Source Verification
- Downloaded the pure-OA VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1855/LIPIcs.STACS.2009.1855.pdf`, 12 pages) to scratch and read all 12 pages (`page_text`).
- **Metadata & license:** Lutz Schröder and Dirk Pattinson, *Strong Completeness of Coalgebraic Modal Logics*, *STACS 2009 (Freiburg)*, pp. 673–684 (`http://drops.dagstuhl.de/opus/volltexte/2009/1855`, `doi:10.4230/LIPIcs.STACS.2009.1855`), p. 12 footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/3.0/`, `CC-BY-ND 3.0`). Matches `TARGET.md`.
- **Definitions & open problem confirmed verbatim:**
  - Expl. 1.3.2 (p. 675): normality, `(ID)`, `(DIS)`, `(CM)` axioms.
  - Expl. 1.5.2 (p. 676): $\mathcal{S}(X) = \mathcal{P}(X)\to\mathcal{P}(X)$ with $(\mathcal{S}g)(f)(B) = g[f(g^{-1}[B])]$.
  - Expl. 1.7.2 (p. 677): $\llbracket\Rightarrow\rrbracket_X(A,B) = \{f\in\mathcal{S}(X)\mid f(A)\subseteq B\}$.
  - Expl. 1.9 (p. 678): $\mathcal{S}_{\{\mathrm{ID},\mathrm{DIS},\mathrm{CM}\}}X = \{f\in\mathcal{S}(X)\mid \forall A,B\subseteq X.\, f(A)\subseteq A \land (f(B)\subseteq A \implies f(A)\cap B \subseteq f(B))\}$.
  - Def. 2.2 (p. 678): weak preservation of inverse limits of surjective $\omega$-cochains of finite sets.
  - Expl. 3.3 (*System C*, PDF p. 9 / VoR p. 681): *"It is open whether the the [sic] functor $\mathcal{S}_{\{\mathrm{ID},\mathrm{DIS},\mathrm{CM}\}}$ weakly preserves inverse limits of surjective $\omega$-cochains, and whether System C is strongly complete over conditional frames."* Second clause is properly excluded as a non-claim.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
Every step checked line by line:
- **§1 Equivalence `(ID ∧ DIS ∧ CM) ⇔ (⋆)` & functoriality:** Normality holds for every $f\in\mathcal{S}(X)$; both directions of `⇔` and closure under $\mathcal{S}g$ (using $g[Z\cap g^{-1}[B]] = g[Z]\cap B$) are exact.
- **§2.1–2.2 Cochain & inverse limit:** $X_n = \{0,\dots,n\}$, surjective $p_n(i) = \min(i, n)$ on $X_{n+1}$, bijection $\iota:\mathbb{N}\cup\{\omega\}\xrightarrow{\sim}\varprojlim X_n$ with $\iota(k)=(\min(k,n))_n$ and $\iota(\omega)=(n)_n$ (all cases $x_0=0, m\ge 1$, induction for $n\ge m$ exact). Preimages $\pi_1^{-1}[\{0\}] = \{\iota(0)\}$ and $\pi_{k+2}^{-1}[\{k,k+1\}] = \{\iota(k),\iota(k+1)\}$ exact for all $k\in\mathbb{N}$.
- **§2.3 Coherent family:** $f_n(S)=\{\max(S)\}$ ($S\neq\emptyset$), $f_n(\emptyset)=\emptyset$. Membership in $\mathcal{S}_{\{\mathrm{ID},\mathrm{DIS},\mathrm{CM}\}}(X_n)$ plus `(RM)`, `(CEM)`, and seriality exact. Coherence $(\mathcal{S}p_n)(f_{n+1})=f_n$ checked across $S=\emptyset$, $\max(S)=n$, and $\max(S)<n$ — all exact.
- **§2.4 Refutation (4 steps):** For any lift $f\in\mathcal{S}_{\{\mathrm{ID},\mathrm{DIS},\mathrm{CM}\}}(X)$:
  1. $n=1, S=\{0\}$ + `(ID)` forces $f(\{\iota(0)\})=\{\iota(0)\}$.
  2. $n=k+2, S=\{k,k+1\}$ + `(ID)` + $\pi_{k+2}(\iota(k))=k\neq k+1$ forces $f(\{\iota(k),\iota(k+1)\})=\{\iota(k+1)\}$ for all $k\in\mathbb{N}$.
  3. On $N=\{\iota(k)\mid k\in\mathbb{N}\}$, `(⋆)` with $A=N, B=\{\iota(k),\iota(k+1)\}$ eliminates every $\iota(k)$ from $f(N)$; with `(ID)`, $f(N)=\emptyset$.
  4. `(⋆)` with $A=\{\iota(0)\}, B=N$ gives $\{\iota(0)\} = f(\{\iota(0)\})\cap N \subseteq f(N)=\emptyset$, contradiction.
- **Remark on clopen sets:** Exact (if $\omega\in C=\pi_n^{-1}[S]$, $\max(C)=\omega$; else $C=\iota[S]$ is finite and attains a max).

## 4. Clean-Room Verification (Zero-Float)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schroder09.py` (written and run **before** reading finder's `verify.py`).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_schroder09.py` (exit `0`):
  ```
  EQUIV_N2_OK id=16 systemC=6
  EQUIV_N3_OK id=4096 systemC=35
  COCHAIN_AND_LIMIT_OK stages=0..7 trunc_M=1..7 clopen_pushforward=OK
  ALL_CLEANROOM_CHECKS_PASSED
  ```
- Exhaustively checks `(ID ∧ DIS ∧ CM) ⇔ (⋆)` on all `16` (`|X|=2`) and `4096` (`|X|=3`) ID-functions, closure on `|X|=2`, stages `0..7` axioms + coherence, finite-truncation forced eliminations `M=1..7`, cone commutativity, and clopen pushforward `f_max(M+2) -> f_n`.

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=266 imports=['ast', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/schroder-stacs2009.1855-sel-cm-limits/verify.py` (exit `0`):
  `PASS eq_id_funcs=19 closure_maps=40 coherence_checks=126 truncation_max_m=8 axioms=ID,DIS,CM,RM,CEM,serial ast=clean`
- Read in full; genuine exact verification with no skipped assertions.

## 6. Minor Non-Blocking Nits
1. `COUNTEREXAMPLE.md` l. 27 / l. 29: the strong seriality condition $A\neq\emptyset\implies f(A)\neq\emptyset$ is preserved only by *surjective* maps $g$ (sufficient for surjective $\omega$-cochains and limit projections $\pi_n$), whereas the weaker rank-1 axiom $\neg(\top\Rightarrow\bot)$ (i.e., $f(X)\neq\emptyset$) is preserved by *all* maps $g$. Also `(RM)` is satisfied by every $f_n$ (and holds as a rank-1 axiom; note non-surjective preservation wasn't tested for `RM`/`CEM`). Does not affect the refutation at all, since Steps 1–4 use only `(ID)` and `(⋆)`.
2. Verbatim quote omits the duplicated word `"the"` in PDF p. 9 (`"whether the the functor"`).

## 7. Gate 2 Residuals
- With `@watch-1` (from `#851`): scan `OCv2=4`, remaining `W1721572253` citers, and mandatory registries (note also Schröder–Pattinson–Hausmann *ECAI 2010* and any papers on System C / KLM conditional frames).
