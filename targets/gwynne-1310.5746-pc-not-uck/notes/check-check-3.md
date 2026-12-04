# Independent Gate 1+2 Check (`check-3`): `targets/gwynne-1310.5746-pc-not-uck/`

## Verdict: **PASS** (`0` blockers, `0` nits)

## 1. Statement & Proof Fidelity (`TARGET.md`, `PROOF.md`, Primary `tools/.arxiv_cache/eprint/1310.5746/main.tex`)
- Checked verbatim against Matthew Gwynne & Oliver Kullmann, *"Representing boolean functions by classes of clause-sets with good SAT-solving properties I: Hardness hierarchies, minimal premise sets, and doping"* (`arXiv:1310.5746v2` / `ECCC TR13-076`, `main.tex`):
  - **Conjecture:** `\con{con:pcuc}` (`main.tex L2978–2982`): $\forall k \in \mathbb{N}_0$, $\mathbf{PC}_k \nrightarrow \mathbf{UC}_k$ (`\Propc_k \nosim \Urefc_k`).
  - **Definitions & characterizations:** `\def{def:nosim}` (`L1830–1831`, polynomial-size reduction/non-simulatability allowing extra variables via `var(F') \supseteq var(F)` and equivalence up to those variables via $\mathrm{Mod}(F')$ / partial assignments), `\lem{lem:charachd}` (`L2015–2017`), `\def{def:UC}` (`L2021–2023`, $\mathbf{UC}_k$ via `hd(F) \le k`), `\def{def:phardness}` + Remark 4 (`L2049–2058`, $\mathbf{PC}_k$ via `phd(F) \le k` and `r_k` reduction on all prime implicates / `PI_0`), and `\thm{thm:separation}` (`L2874–2882`, `E_k^h` extremal trees $T_{k,h}$ with $\varepsilon = 0$, $F^1(T_h)$, and $D(F^1(T_h))$).
- Checked `PROOF.md` (`L1–105`) end-to-end:
  - **Lemma 0:** Soundness of `r_k` on satisfiable/falsifiable assignments.
  - **Case $k=0$:** $F_n = \{\{v_1,\dots,v_n\}\} \in \mathbf{UC}_0$, and any `vp`-equivalent representation $F'_n$ forces a literal of $v_1$ to appear in `lit(vp * F'_n)`, ruling out $\mathbf{PC}_0$.
  - **Case $k \ge 1$:** Guarding $F_h = D(F^1(T_h))$ ($T_h \in \mathcal{E}_k^h$, $\varepsilon=0$) by $\Psi_h := \{C \cup \{\neg x\} : C \in F_h\}$ yields Lemma 1 ($\Psi_h \in \mathbf{UC}_k \subseteq \mathbf{PC}_k$, with `phd(\pi(\Psi_h)) = 1`, i.e., in $\mathbf{UC}_0 \subset \mathbf{PC}_1 \subseteq \mathbf{PC}_k$, not $\mathbf{PC}_0$), Lemma 2 (for any equivalent $F'_h$ even with extra variables, every non-tautological prime implicate / clause under reduction preserves the guard literal $\neg x$), and Lemma 3 ($\langle x \mapsto 1 \rangle * \Psi'_h$ remains in $\mathbf{UC}_{k-1} \subseteq \mathbf{WC}_{k-1}$), together with exact unit-clause padding $\hat{\Psi}_n$ giving exponential lower bound $2^{\Omega(n^{1/k})}$ under `def:nosim`.

## 2. Independent Exact Verifier (`notes/indep_check_check-3.py`) & Author Verifier (`verify.py`)
- Both scripts run with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l` and audited via AST:
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/notes/indep_check_check-3.py) (`481` lines):
    - Output:
      - `Suite 0 (Lemma 0 & Case k=0): 86 checks PASS`
      - `Suite 1 (T_{k,h}, D(F^1), Psi, padded hat_Psi_n, exact hd/phd): 59 checks PASS`
      - `Suite 2 (Lemma 2 & Lemma 3 on real PC_k prime-implicate CNFs): 9 checks PASS`
      - `INDEP_CHECK_3_GWYNNE_1310_PC_NOT_UCK_PASS (1162 ms)`
    - Resources & AST: `1.27 real`, `45072384` bytes RSS, `exit 0`; AST `lines=481 floats=0 div=0 floordiv=0 random=0`.
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/verify.py) (`544` lines):
    - Output:
      - `PASS: k=0 verified for n=1..4 plus 1 exhaustive equivalent 2-var CNFs.`
      - `PASS: phardness(F_11..13)=1,2,2 -> Psi_11..13=(1,2) in UC_1\PC_1; F_22=(2,2) in PC_2 -> Psi_22=(2,3) in UC_2\PC_2.`
      - `PASS: Lemma 2, Lemma 3, dummy-var invariance, and |PI_0(Psi_{1,h})|=2^{h+1}-1 verified.`
      - `PASS: AST audit clean (floats=0, divs=0, floordivs=0, float_calls=0, random=0).`
      - `ALL VERIFICATION SUITES PASS (elapsed_ms=1284)`
    - Resources & AST: `1.34 real`, `32817152` bytes RSS, `exit 0`; AST `lines=544 floats=0 div=0 floordiv=0 random=0`.

## 3. Gate 2 Novelty Check
- [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/gwynne-1310.5746-pc-not-uck/notes/novelty-gate2-watch-6.md) already completed (`PASS (NOVEL / CLEAR)`): covers repo/tracker sweeps (`novelty_grep`, `isitsolved_watch`, `gh search code`, Zenodo) and literature/citation sweeps (`arXiv:1310.5746` `7/7` OpenAlex & `7/7` Semantic Scholar, `1406.7398` `6/6` S2, Kučera–Savický `2001.00819` only $k=1$).
