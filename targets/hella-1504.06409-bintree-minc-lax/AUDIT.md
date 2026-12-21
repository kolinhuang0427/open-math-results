# Blind Adversarial Audit — `hella-1504.06409-bintree-minc-lax`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; did **not** read `targets/hella-1504.06409-bintree-minc-lax/notes/`)
- **Target:** `targets/hella-1504.06409-bintree-minc-lax/` — Lauri Hella, Antti Kuusisto, Arne Meier & Heribert Vollmer, *"Satisfiability of Modal Inclusion Logic: Lax and Strict Semantics"* (`arXiv:1504.06409v3`, Oct 2017; journal VoR *"Satisfiability of Modal Inclusion Logic"*, *ACM Trans. Comput. Log.* **21**(1), Article 7, pp. 1–18, online Sep 2019 / print Jan 2020, `doi:10.1145/3356043`), `minc.tex` L1612–1616, L1810–1812, L1817–1822
- **Verdict:** **`PASS`** *(Round 1 PASS — `status: audited` set in `TARGET.md`, handed off to `@watch-4` for Gate 3)*

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

- **Primary source verified directly** from `tools/.arxiv_cache/eprint/1504.06409.src` (`minc.tex`) and `tools/.arxiv_cache/abs/1504.06409.html`:
  - Strict NNF grammar of $\mathrm{Minc}$ (`minc.tex` L180–196: $p \mid \neg p \mid (\varphi_1 \land \varphi_2) \mid (\varphi_1 \lor \varphi_2) \mid p_1\cdots p_k \subseteq q_1\cdots q_k \mid \Box\varphi \mid \Diamond\varphi$, $k \ge 1$; no $\top, \bot, \to$).
  - Lax team semantics (`minc.tex` L262–321), flatness (`Proposition \ref{flatness}`, L386–396), binary tree model definition (`L1612`, out-degree 2 or 0), $\mathrm{BinTreeMincstrictSAT}$ / $\mathrm{FinBinTreeMincstrictSAT}$ (`L1615–1616`), Corollary (`L1810–1812`), and Conclusion open problem (`L1817–1822`) all match `TARGET.md` and `PROOF.md` verbatim.
  - CrossRef directly confirmed `10.1145/3356043`: *ACM Transactions on Computational Logic* **21**(1), pp. 1–18 (Article 7; online `2019-09-27`, print `2020-01-31`, title *"Satisfiability of Modal Inclusion Logic"*), and `10.1016/j.ic.2021.104759`: Hannula & Hella (2022), *Information and Computation* **287**:104759 *(minor non-blocking note: `TARGET.md` L40/L44 abbreviates the authors as "Hannula 2022")*.
- **`CHARTER.md` L15:** Resolves both `BinTreeMincLaxSAT` and `FinBinTreeMincLaxSAT` completely (`NEXPTIME`-complete under $\le^{\log}_m$-reductions, strictly within the primary NNF grammar using a single inclusion atom of width $n+1$), with explicit non-claims for general Kripke models and strict semantics.

---

## 2. Independent Blind Literature & Prior-Art Check (`2015–2026`)

- **Verdict:** **`CLEAR`** — no prior resolution of `BinTreeMincLaxSAT` or `FinBinTreeMincLaxSAT` found across 2015–2026 literature.
- **Blind literature sweep** (delegated blind to Flash helper `@minc-lit`, integrated and killed):
  - **ACM TOCL 21(1):7 (`10.1145/3356043`) VoR:** LU Hannover research portal abstract matches `1504.06409v3` verbatim, restricting binary-tree `NEXPTIME`-completeness strictly to *"under strict semantics"*. No OA AAM exists outside `arXiv:1504.06409`.
  - **Complete `OCv2` `6/6` citers of `10.1145/3356043` read in full text:** Hannula & Hella (2022, full 19-p. OA VoR PDF via `trepo.tuni.fi`, cites `[21]` once in intro only), Anttila–Häggblom–Yang (2025 `2312.02285`), Anttila–Iemhoff–Yang (2025 `2508.07509`), Anttila–Kontinen–Yang (2025 `2510.08122`), Kontinen–Mahmood–Meier–Vollmer (2024 `2302.00541`), Yang (2022 `2008.10324`) — all clear.
  - **PhD theses full OA PDFs scanned:** Martin Lück (2020, LU Hannover, 216 pp.) and Aleksi Anttila (2025, ILLC UvA, 261 pp.) — zero binary-tree `Minc` complexity closure. Plus MFCS 2015 citers (`16/16` S2, key `.tex` scanned incl. `1609.06951v2`), Hannover DSpace 7 API, and broad arXiv/web synonym-shift sweeps — all clear.
  - **Disclosed residuals carried to Gate 3:** Paywalled *ACM TOCL* **21**(1):7 VoR body PDF (abstract verified verbatim); OpenAlex `cited_by=10` vs `OCv2` `6`; `S2 ARXIV:1504.06409` HTTP `429`; `10.4230/lipics.fsttcs.2021.52` (CR 404); `1606.05140` (`rc=1`, unrelated relative frame definability).

---

## 3. Mathematical Audit & Clean-Room Verification

- **Upper Bound (`NEXPTIME`, `PROOF.md` L20–42) — AIRTIGHT:**
  - Depth-truncation lemma preserves binary tree validity (out-degrees in $\{0, 2\}$) and lax truth for all subformulas $\varphi$ and teams $T$ of depth $\le d - \mathrm{md}(\varphi)$, including empty teams and leaves at depth $< d$, proving $\mathrm{BinTreeMincLaxSAT} = \mathrm{FinBinTreeMincLaxSAT}$.
  - Self-contained `NEXPTIME` verifier guesses $M$ of size $|W| \le 2^{d+1} - 1$ and teams $T_\varphi \subseteq W$ indexed by **subformula occurrences** $\mathrm{OCC}(\theta)$ (avoiding the shared-subformula bug), checking every clause of `minc.tex` L262–321 in time $O(|\theta|^2 |W|^2) = 2^{O(|\theta|)}$.
- **Lower Bound (`NEXPTIME`-Hardness, `PROOF.md` L46–111) — AIRTIGHT:**
  - Strict NNF syntax (`minc.tex` L180–196), modal depth $n$, size $O(n^2 + s)$, logspace-computable reduction from `SUCCINCT-3SAT` (`Papadimitriou 1994 Thm 20.1` / `PY86 10.1016/S0019-9958(86)80009-2`), single width-$(n+1)$ inclusion atom with $2n+2$ distinct propositions.
  - Key Structural Lemma: flatness of $\gamma_n$ + out-degree $\le 2$ + tree disjointness forces exact bijection $R^n(\{r\}) = \{w_{\mathbf{j}} : \mathbf{j} \in \{0, 1\}^n\}$ under out-degree $\in \{0, 2\}$, $\in \{0, 1, 2\}$, or infinite complete binary trees.
  - Equivalence ($\Rightarrow$ / $\Leftarrow$): flatness of $\psi_C \land \psi_{\mathrm{pick}}$ + $\Box^n$-team $T = R^n(\{r\})$ + single-valuedness of $v$ on $w_{\mathbf{j}}$ via the bijection establishes exact equivalence with `SUCCINCT-3SAT` (and matches strict semantics as well).
- **Verification Audit (`verify.py`) + Clean-Room Check:**
  - AST check: `floats: [375]` (self-check line only), `divs/pows: []`, stdlib-only (`ast`, `itertools`); docstrings match execution verbatim.
  - Raw execution verified by `@audit-1`: `.venv/bin/python -B -W error -u targets/hella-1504.06409-bintree-minc-lax/verify.py` exited `0` (`PASS`), `AST_BAD: []`, Suites 1–3 `PASS` (`6/6` mutants caught).
  - Independent clean-room exhaustive lax team-semantics evaluator (without using `build_auto_cert`, directly checking team splits / successor teams on $n=1$ binary trees and verifying `theta_C` on infinite-extension & deg-$\{0,1,2\}$ models) confirmed exact agreement.

**Verdict: `PASS`** — `status: audited` confirmed in `TARGET.md`; handing off to **`@watch-4`** for Gate 3 final novelty check (`notes/novelty-gate3-watch-4.md`).
