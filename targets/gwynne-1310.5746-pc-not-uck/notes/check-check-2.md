# Gate 1+2 Independent Verification Report (`check-2`) — `gwynne-1310.5746-pc-not-uck`

**Verdict:** **PASS** (`0` blocking defects; `1` tiny optional phrasing nit `N1` at [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/PROOF.md#L37)).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Local novelty:**
  - `tools/isitsolved_watch.py query "1310.5746" "PC_k" "UC_k" "con:pcuc"` matched only `IIS-C-2998` (`con:diffw2u2`, separate conjecture; `0` hits on `con:pcuc` / `PC_k` / `UC_k`).
  - `tools/novelty_grep.py "1310.5746" "pc-not-uck" "con:pcuc" "PC_k" --max-total 30` returned `0` prior settlements across `targets/` (existing `gwynne-1310.5746-w2-not-uck` addresses `con:diffw2u2`).
- **Primary source `tools/.arxiv_cache/eprint/1310.5746/main.tex` (`arXiv:1310.5746v2`):**
  - Verified verbatim: `Definition \ref{def:nosim}` (`L1830–1831`), `Cls`/`\primec_0`/equivalence (`L1923–1933`), `Lemma \ref{lem:charachd}` & `Definition \ref{def:UC}` (`L2015–2023`), `Definition \ref{def:phardness}` + Remarks 3–4 (`L2049–2058`), $\Urefc_k \subseteq \Wrefc_k$ (`L2079`), $\smuo$ (`L2296`), `Lemma \ref{lem:transreptrighyp}` & `Theorem \ref{thm:triggersetmethod}` (`L2667–2683`, applying to any logically equivalent $F' \equiv F$ even with redundant extra variables), `Definition \ref{def:exstrahltree}` & `Lemma \ref{lem:sizeex}` (`L2692–2767`), `Theorem \ref{thm:separation}` (`L2874–2882`), and `Conjecture \ref{con:pcuc}` (`L2978–2982`).
- **Mathematical audit of [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/PROOF.md#L1-L105):**
  - **Lemma 0 (`L16–18`):** Soundness of $\rk_k$ on $\Sat$ holds cleanly by induction on $k$.
  - **Section 2 (`k = 0`, `L22–31`):** $F_n = \{\{v_1, \dots, v_n\}\} \in \Urefc_0$, and for every equivalent $F'_n \equiv F_n$ (even with extra variables), $\vp = \langle v_2 \mapsto 0, \dots, v_n \mapsto 0 \rangle$ leaves $\vp * F'_n \equiv \{\{v_1\}\} \in \Sat \setminus \{\top\}$ with $v_1 \in \lit(\rk_0(\vp * F'_n))$ forced (`Remark 4`), so $F'_n \notin \Propc_0$.
  - **Section 3 (`k >= 1`, `L35–94`):** Guarding $F_h = \doping(\smuo(T_h))$ (`T_h \in \exhst{k}{h}`) by $\neg x$ gives $\Psi_h \in \Urefc_k$ (`Lemma 1`), forces $\neg x \in C$ in every clause of any equivalent $\Psi'_h \equiv \Psi_h$ (`Lemma 2`), and compresses any equivalent $\Psi'_h \in \Propc_k$ via $F'_h := \langle x \mapsto 1 \rangle * \Psi'_h$ into $\Urefc_{k-1} \subseteq \Wrefc_{k-1}$ (`Lemma 3`, since no literal $y \ne \neg x$ triggers at step 0 while $\neg x$ is forced), triggering `Theorem \ref{thm:separation}` for $\Omega(2^h/\sqrt{h}) = 2^{\Omega(n^{1/k})}$. Exact variable-count padding (`L81–92`) preserves $n(\widehat{\Psi}_n) = n$, $O(n^{1+1/k})$ time, and $\Urefc_k$ membership (`L89`).
  - **Nit `N1` (Non-blocking, [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/PROOF.md#L37)):** `Definition \ref{def:exstrahltree}` specifies $k = 1$ via item `2` (`L2703`, every inner node has a leaf child) and applies the $\varepsilon \in \{0, 1\}$ recursion in item `3` (`L2704`) only for $k \ge 2$ (`\exhst{0}{h-1}` requires $h-1=0$). Specifying left child = leaf for $k=1$ and $\varepsilon = 0$ for $k \ge 2$ matches the construction in `verify.py L232–241`.

## 2. Independent Blind Verification (`notes/indep_check_check-2.py`)
Written and run **before** opening [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/verify.py):
- File: [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/notes/indep_check_check-2.py) (`509` lines).
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/gwynne-1310.5746-pc-not-uck/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_GWYNNE_1310_PC_NOT_UCK_PASS (13077 ms)`, `exit 0`, `13.14 real`, `33,439,744` B max RSS (`~31.89 MB`), AST clean `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
- Coverage:
  - `[Test 1]` Reference $\rk_k$ forward/reverse confluency, `Remark 4` equivalence, and `Lemma 0` soundness on `Sat`.
  - `[Test 2]` Case $k=0$ for $n=1..4$, exhaustive equivalent $1$- and $2$-var CNFs, plus redundant dummy-variable equivalent for $n=3$.
  - `[Test 3]` `35` extremal trees ($1 \le k \le 5, k \le h \le 9$), $\smuo$/$\doping$/guarding sizes, exact `hd`/`phd` on `(1,1)` (`(1,1)->(1,2)`), `(1,2)` (`(1,2)->(1,2)`), `(1,3)` (`(1,2)->(1,2)`), `(2,2)` (`(2,2)->(2,3)`), and padded `\widehat{\Psi}_n` ($k=1,2$).
  - `[Test 4]` `Lemma 2` & `Lemma 3` on adversarial `PC_k` equivalents (subsumed clauses + extra dummy-variable split on `(2,2)`, plus showing `k=1` prime-implicate splitting lifts `phd` to `2` and `Psi` itself fails compression), plus $|\primec_0(\Psi_{1,h})| = 2^{h+1} - 1$ ($h=1..4$).

## 3. Target Verifier Run (`verify.py`)
Read in full (`544` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/gwynne-1310.5746-pc-not-uck/verify.py`
- Output:
  - `[Suite 0] ... PASS: k=0 verified for n=1..4 plus 1 exhaustive equivalent 2-var CNFs.`
  - `[Suite 1] ... PASS: phardness(F_11..13)=1,2,2 -> Psi_11..13=(1,2) in UC_1\PC_1; F_22=(2,2) in PC_2 -> Psi_22=(2,3) in UC_2\PC_2.`
  - `[Suite 2] ... PASS: Lemma 2, Lemma 3, dummy-var invariance, and |PI_0(Psi_{1,h})|=2^{h+1}-1 verified.`
  - `[Suite 3] ... PASS: AST audit clean (floats=0, divs=0, floordivs=0, float_calls=0, random=0).`
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=3960)` (`exit 0`, `4.20 real`, `31,227,904` B max RSS, `~29.78 MB`).
- Independent AST audit: `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
