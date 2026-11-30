# Adversarial Blind Audit Report — `targets/brodsky-cs0302028-kary-tree-classes/`

- **Auditor:** `audit-1` (blind audit `#1289`; Pass-2 `#1294`; Pass-3 `#1301`)
- **Pass-1 Verdict:** **FAIL** (`#1291`: false bound $2^{2^\mu}$ at `PROOF.md` L158, L263, L360)
- **Pass-2 Verdict:** **FAIL** (`#1298`: Pass-1 fixed, but 2 blocking statement errors at `PROOF.md` L340–341 and L263)
- **Pass-3 Verdict:** **PASS**
- **Primary Source:** Alex Brodsky & Nicholas Pippenger, *"The Boolean Functions Computed by Random Boolean Formulas or How to Grow the Right Function"*, `arXiv:cs/0302028v1` (`tools/.arxiv_cache/eprint/cs_0302028/body.tex`, §2 `L80–127`, §7 `L998–1016`; *Random Structures & Algorithms* **27**(4):490–519, Dec 2005, `DOI:10.1002/rsa.20095`).
- **Audited Artifacts:**
  - `targets/brodsky-cs0302028-kary-tree-classes/TARGET.md`
  - `targets/brodsky-cs0302028-kary-tree-classes/PROOF.md`
  - `targets/brodsky-cs0302028-kary-tree-classes/verify.py`

---

## 1. Resolution History (All Pass-1 & Pass-2 Defects Verified Fixed)

1. **Pass-1 defect (fixed in `#1293`, verified Pass-2/3):** The false bound $2^{2^\mu}$ at `PROOF.md` L158, L263, L360 (refuted at $\mu = 7$) was replaced with the proved bound **$2^{2^{2^\mu - 2}}$** ($\le 2^{2^{2^\mu}}$) at `PROOF.md` L158, L179, L263, L360 and `TARGET.md` L30.
2. **Pass-2 Defect A (fixed in `#1300`, verified Pass-3):** `PROOF.md` **L340–341** (Theorem 5(4)–(5)) moved $S_0 = \{x, \bar{x}, 1\}$ from item 5 ($\mathcal{F}_n$) to item 4 ($F_4^\infty(\{x, \bar{x}\})$, sizes $3, 9, 63$ for $n = 1, 2, 3$), leaving only $\{x, 0, 1\}$ and $\{x, \bar{x}, 0, 1\}$ in item 5. `verify.py` Suite 1 (`L222–268`) now explicitly asserts exact set equality across **all 8** standard bases for $n = 1, 2, 3$ (and $\{x\}, \{x,0\}, \{x,1\}$ through $n = 4$) for both `0b1101` ($\bar{a} \lor b$) and `0b1011` ($b \to a$).
3. **Pass-2 Defect B (fixed in `#1300`, verified Pass-3):** `PROOF.md` **L263** (Theorem 3, Regime C, Type III $T_0$) replaced `$Z(S_0)$` with `$Z(A_1)$ where $Z(A_1) = Z_{\mathrm{const}}(S_0)$` (and explicit $f(0^n) = f(1^n) = 0$ on $\{x\}$ for even $\alpha$). Grep confirmed `0` occurrences of `Z(S_0)` in `PROOF.md` and `TARGET.md`.
4. **Pass-2 non-blocking note (addressed in `#1300`):** `PROOF.md` **L332** aligned the binary implication truth-table bitmask to `0b1101` under LSB-first index $a + 2b$, matching `L81` and `verify.py`.

---

## 2. Full Verification Summary (ALL SOUND)

1. **Primary-source fidelity (`body.tex` §2 `L80–127`, §7 `L998–1016`):** Verbatim quote, 8 standard initial bases, $A_i = \Phi_\alpha(A_{i-1})$, $\mathrm{Supp}(S_0, \alpha)$, periodic orbits $(A_i)_{i \gg 0}$, and honest scope boundaries (`L359–362`) are 100% faithful.
2. **Lemma 2.1 (`L57–98`):** **SOUND.** Type-II self-dual subclone classification $\{I_2, L_4, S_6, M_4, S_3, T_0 \cap T_1\}$ with explicit $k \le 3$ realizations and Type-III/IV clone dichotomy $\{L_0, T_0\} \cup \{F_8^\mu : 2 \le \mu \le \infty\}$ (and dual) are airtight.
3. **Theorem 1 (`L102–125`):** **SOUND.** Universal period $p \in \{1, 2\}$ and four-type stabilization formulas verified across all $k \ge 1$, $\alpha \in \mathcal{F}_k$, $n \ge 1$, and nonempty $S_0 \subseteq \mathcal{F}_n$.
4. **Theorem 2 (`L140–180`):** **SOUND.** Exact closed forms for $L_0, T_0, F_8^\mu, F_8^\infty$ (and Type-IV duals), exact $Z(A_1) = Z_{\mathrm{const}}(S_0)$ and $\Pi(A_1)$ characterization on all 8 standard bases, $2^{2^{2^\mu - 2}}$ finite-$\mu$ bound, and complete 2-class $\mu = 2$ classification ($\mathcal{P}_2^{(a)}, \mathcal{P}_2^{(b)}$) are airtight.
5. **Lemmas 4.1–4.2 & Theorem 3 (`L185–264`):** **SOUND.** Helly collapse $F_8^2 \supsetneq \dots \supsetneq F_8^n = F_8^\infty$, single-connective Type-I generators, Regime-A exact counts (`7` on $\{x,\bar{x},0,1\}$, `10` on $\{x,0,1\}$), Regime-B exact count (`2n+8` on $\{x,\bar{x}\}$ for $n \ge 3$; `7` at $n = 1, 2$), and all Regime-C Type-I/II/III/IV evaluations/periods (all 13 checks at `L257`, all 13 at `L258`, all 6 Type-II period checks at `L260`, and fixed `L263`) are verified exact.
6. **Theorem 4 & Corollary 5.1 (`L268–319`):** **SOUND.** Graph-homomorphism embedding on $\{x\}, \{x,1\}$ (and duals), triangle-free non-bipartite cone embedding on $\{x,\bar{x},1\}$ (and dual $\{x,\bar{x},0\}$), Erdős high-girth/high-chromatic counting proof, and Kneser remark verified airtight.
7. **Theorem 5 (`L322–346`):** **SOUND.** Complete $k = 2$ classification, binary implication closed forms across all 8 bases (including fixed items 4–5), and exact counts `[11, 11, 11, 9, 9, 10, 10, 7]` for $n \ge 3$ verified exact.
8. **Computational verification (`verify.py`):** Directly executed `.venv/bin/python -u targets/brodsky-cs0302028-kary-tree-classes/verify.py`: exited `0`, Suites 1–6 `PASS`. Independent AST audit confirmed `floats: []`, `float_calls: []`, `divs: []`, pure deterministic stdlib (`ast`, `itertools`, `math`, `pathlib`).
