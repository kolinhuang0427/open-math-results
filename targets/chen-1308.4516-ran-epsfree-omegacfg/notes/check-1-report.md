# check-1 Report: `chen-1308.4516-ran-epsfree-omegacfg`

**Verdict:** `PASS` (Gate 2 PASS #703; 0 blocking, 0 minor defects; ready for blind Pro audit; add `Zhe Chen` & `doi:10.3233/FI-2011-557` to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1308.4516/paper.txt` (Z. Chen, *Fundamenta Informaticae* **111**(2):119–145, 2011 / `arXiv:1308.4516v1`, Defs. 2.3 & 3.2, Lemma 5.2, Thm. 6.2, Thm. 6.5, Cor. 6.1(iii)).
- **Verbatim match:** Exact match with all three open items quoted in `TARGET.md` and `PROOF.md` (Lemma 5.2 open modes $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$, Theorem 6.5 equivalence $\omega\text{-CSG} = \omega\text{-CFG}$, and Corollary 6.1(iii) equivalence with $\omega\text{-PDA}$).
- **Scope check (`CHARTER.md` L15):** Complete affirmative resolution of all three open items (plus uniformly recovering $(\mathrm{ran}, \subseteq, l)$). Normal-derivation ($\pi = nl$) open items, $\omega\text{-CFG-V}$ for $(\mathrm{ran}, \rho)$, and optimality of $|N'| = |N_1| \cdot 4^{|P|}$ are all explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `paper.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`frozenset`/`tuple`).
- Command: `.venv/bin/python -B -W error -u targets/chen-1308.4516-ran-epsfree-omegacfg/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1 exact finite nonempty derivation correspondence verified on a 3-nullable-sibling grammar (`|N'_reach|=15, |P'|=21`, all 7 nonempty words exact) and a nested-nullable grammar (`|N'_reach|=18, |P'|=25`, all words length $\le 3$ exact).
  - Lemma 2 adversarial infinite-spine check (`S -> A B C, A -> eps, B -> b B | a, C -> eps | c C`): verified ZERO leakage of unreached trailing nullable `qC` into `Pro` along the entire `b^w` spine, even when `C` is nullable and carried inside `R`.
  - Strict $\epsilon$-production-freeness ($|\mathrm{rhs}| \ge 1$) asserted on every constructed production.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/chen-1308.4516-ran-epsfree-omegacfg/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Key Points for Blind Auditor
- Line-by-line review found **0 defects** across Claim 1, Lemmas 1–2, Theorem 1, and Corollary 1. Particularly clean spots to double-check during blind audit: (a) Lemma 2 ($\supseteq$) keeping all trailing indices $s_k + 1, \dots, \ell_k$ so $G_{\mathrm{end}}^{(k)} = \emptyset$ and $m'_k \le m_k$ guarantees $R_t^{(k)} = \emptyset$ for all $t < m'_k$; (b) Lemma 2 ($\subseteq$) ensuring $R_{q_k}^{(k)}$ is never emitted into $\mathrm{Pro}$ along the infinite spine; and (c) downward-closure of $\mathcal{H}$ for $\rho = {\subseteq}$ (l. 142).
