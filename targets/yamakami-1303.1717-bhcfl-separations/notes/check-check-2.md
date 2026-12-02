# Independent Gate 1 + Gate 2 Check (`check-2`): `yamakami-1303.1717-bhcfl-separations`

**Verdict:** **PASS**

## Gate 1: Primary-Source & Novelty Audit

1. **Primary source fidelity (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`):**
   - Verified verbatim against `WEB-posting-CFL-hierarchy-II-2015.tex`:
     - Section 2.1 (`L515`), Section 2.2/3.1 (`L522–601`), `Example \ref{ex:CFL(k)}` (`L631–635`), `Proposition \ref{first-level-equal}` (`L916–921`), `Theorem \ref{manyone-btt-equiv}` (`L986`), `Proposition \ref{BHCFL-in-second-level}` & `Claim \ref{CFL-decomposition}` (`L1324–1358`), Wotschke citation & `Proposition \ref{CFL(omega)-in-Pi2}` (`L1362–1380`), `Theorem \ref{Sigmap-k-Boolean-eq}` (`L1779`), and Section 7 Open Problem 5 (`L1967–1968`).
   - Scope accurately separates Sentence 1 (Kadin-style $\Sigma_{k,e}^{\mathrm{CFL}} = \Sigma_{k,e+1}^{\mathrm{CFL}} \implies \Sigma_{k+1}^{\mathrm{CFL}} = \Sigma_{k+2}^{\mathrm{CFL}}$ for $k \ge 2$, left explicitly open/out of scope) from Sentence 2 (all three inequalities settled here, with $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ explicitly credited to Wotschke 1978 per `L1362`).
2. **Novelty & prior-art checks (`notes/lit-check.md`):**
   - Ran `.venv/bin/python tools/isitsolved_watch.py query "bhcfl"` (`counts={}`), `.venv/bin/python tools/novelty_grep.py "1007.2678"` / `"bhcfl"` (only `watch/snapshots/arxiv/` citation metadata for this candidate slug), and `ls targets/` (no duplicate or prior resolution of $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ or $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$).

## Gate 2: Line-by-Line Mathematical Proof Audit (`PROOF.md` `L1–91`)

- **Lemma 2 (`PROOF.md L28–36`):** Unary regularity of $\mathrm{BH}(\mathrm{CFL}) \cap \mathcal{P}(\{0\}^*)$ via Parikh's theorem + Boolean closure of $\mathrm{REG}$ and pumping contradiction on $\{0\}^* \setminus Comp$ (`0^{q(1+|v|)} \in Comp`) are completely sound. Semilinearity of $E(L) = \Psi(L \cap 0^* 1^*)$ via `Claim \ref{CFL-decomposition}`, $\mathrm{REG}$-intersection closure, Parikh's theorem, and Ginsburg–Spanier Boolean closure of semilinear sets in $\mathbb{N}^2$, followed by `(x_0 + t a)^2 = x_0^2 + t b` excluding $Sq$, is airtight.
- **Lemma 3 (`PROOF.md L42–51`):** Parity-clean `A_sq` / `N_sq` construction (`E` even `2t = i`, `O` odd `3 + 2(t-1) = 2t+1 = i` with `@` separator, `Y` for `01`, `N` dummy for `ACC != \emptyset`) and `Comp` construction (`k \ge 2` blocks of size `\ge 2`, `N_comp` checking `j_{2s} = j_{2s+1}`, `A_comp` checking `j_{2s-1} = j_{2s}` for `1 \le s \le \lfloor k/2 \rfloor`) both satisfy well-behavedness at $\cent, \dollar$, linear time, and exact `m`-reduction semantics.
- **Lemma 4 (`PROOF.md L55–85`):** `A = B_1 \cap \overline{B_2} \in \mathrm{CFL}_2` with explicit `B_1, B_2 \in \mathrm{CFL}` and `N` covering all cases: `x \notin 0^+ 1^+`, `0 1^j` (`j \ge 2`), `0^i 1^j` (`1 \le j < i`), `i \ge 2, i \le j < i^2` (`L1, LE, LO` with `k \le i - 1` and `0 \le r < i`), `i \ge 2` even and `j > i^2` (`GE` with `k = i, r \ge 1`), and `i \ge 3` odd and `j > i^2` (`GO` with `k = i - 1, r > i`). Case `x = 01` is properly rejected by all tags (`i \ge 2` in `L1`, `k \ge 2` or `k+1 \le i` in `LE/LO/GE/GO`).
- **Section 3 (`PROOF.md L89–91`):** Cleanly combines Wotschke's `CFL(\omega) \subsetneq BH(CFL)` (with explicit `Dup_2 \in coCFL \setminus CFL(\omega)` verification) with Lemmas 2–4 to establish all three strict separations in Theorem 1.
- **Blocking defects found:** `0`.

## Independent & Target Verification Execution

1. **Blind independent verification (`notes/indep_check_check-2.py`):**
   - Written from `PROOF.md` and `1303.1717` TeX definitions before reading `verify.py`.
   - Command: `.venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED`), `0.32s` real, `23,085,056` bytes (`~22.0 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
   - Verified: exhaustive `N_sq`/`A_sq` on `{0,1}^{\le 8}` plus `i=3,4` boundaries; exhaustive `N_comp`/`A_comp` on `0^0..0^{16}`; exhaustive `N/(B_1 \setminus B_2)` on `{0,1}^{\le 7}` plus `i=2,3,4` square boundaries; Lemma 2 pumping + `co-Dup_2` on `{0,1}^{\le 8}`; and zero 3-term arithmetic progressions in `\{(n, n^2)\}` (`x_0 \in [1,14], a \in [0,9], b \in [0,19]`).
2. **Target script verification (`verify.py`):**
   - Read in full (`L1–887`).
   - Command: `.venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS`: Suites `0–3`), `1.38s` real, `32,915,456` bytes (`~31.4 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[795, 863, 863] float_calls=[] random=[]`.
