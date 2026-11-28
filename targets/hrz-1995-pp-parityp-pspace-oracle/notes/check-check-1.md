# Independent Check Report (`check-1`): `targets/hrz-1995-pp-parityp-pspace-oracle/`

- **Checked UTC:** `2026-11-28T19:46:33Z`
- **Primary Source:** Lance Fortnow, *"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"*, *SIGACT News* 52(3) (Aug 2021), Section 5, Problem 5.5 (updating Hemaspaandra–Ramachandran–Zimand, *SIGACT News* 26(4):5–15, 1995).
- **External Dependency Verified:** Chattopadhyay, Hatami, Lee, Lovett, Tal, and Viola, *"Exponential Correlation Bounds for Polynomials"*, `arXiv:2609.28839v2` (11 Oct 2026), cached via `tools/arxiv_fetch.py` at `tools/.arxiv_cache/eprint/2609.28839v2/main.tex` (Theorem 1 `thm:total-degree` at `L134–140`, Theorem 3.1 `thm:versatile-agreement` at `L420–436`, Corollary 3.2 `main_cor` item 1 at `L438–446`).
- **Overall Verdict:** **PASS** (Fidelity & Scope: exact match; Mathematical correctness: sound; Independent & Author verification scripts: PASS)

---

## 1. Primary Source & Fidelity Check

- **Verbatim Primary Statement Match:**
  - `TARGET.md` quotes Problem 5.5 verbatim: *"Build an oracle relative to which $\mathrm{PP}^{\oplus \mathrm{P}} \subsetneq \mathrm{PSPACE}$."*
  - `PROOF.md` Theorem states: *"There exists an oracle $A \subseteq \{0,1\}^*$ such that $\mathrm{PP}^{\oplus \mathrm{P}^A} \subsetneq \mathrm{PSPACE}^A$."*
  - **Zero scope narrowing, zero truncation, zero quantifier drift.**
- **External Theorem Citation Check (`arXiv:2609.28839v2`):**
  - `PROOF.md` (`L73–74`) invokes `arXiv:2609.28839v2` for Boolean-valued polynomials $P : \{0,1\}^{k\ell} \to \{0,1\}$ over $\mathbb{F}_2$ of total degree $\le d$ against $\mathrm{XMaj}_{k,\ell}$ ($\ell$ odd):
    $$\mathrm{corr}(P, \mathrm{XMaj}_{k,\ell}) \le \left(\sqrt{\frac{2}{\pi}} \cdot \frac{4d}{\sqrt{\ell}}\right)^k \le \left(\frac{4d}{\sqrt{\ell}}\right)^k.$$
  - Checked directly against `2609.28839v2/main.tex`:
    - `L387`: $\mathrm{Maj}_\ell$ is versatile over **every** field $\mathbb{F}$ (for odd $\ell = 2m+1$).
    - `L420–446` (`Theorem 3.1` / `thm:versatile-agreement` and `Corollary 3.2` / `main_cor` item 1, plus `Theorem 1` at `L134–140`): Gives the exact bound $\mathrm{corr}(H, P) \le (\sqrt{2/\pi} \cdot 4d / \sqrt{\ell})^k \le (4d/\sqrt{\ell})^k$ for every Boolean-valued polynomial $P : \{0,1\}^{k\ell} \to \{0,1\}$ over $\mathbb{F}$ of total degree $\le d$.
    - *(Minor editorial note: `PROOF.md` `L3` writes "Theorem 1 / Theorem 4.1 (`thm:versatile-agreement`)", whereas in `main.tex` `thm:versatile-agreement` is Theorem 3.1 in Section 3, as `PROOF.md` `L73` correctly writes.)*
- **Mathematical Soundness:**
  - Universal containment $\mathrm{PP}^{\oplus\mathrm{P}^A} \subseteq \mathrm{PSPACE}^A$ (`Section 1`), $\mathrm{PSPACE}^A$ membership of $L(A)$ (`Section 2`, $N'(n) = 2^{2\lfloor n/2 \rfloor} - 1 < 2^n$), exact degree-$t_M t_Q$ $\mathbb{F}_2$-polynomial simulation of adaptive $\mathrm{PP}^{\oplus\mathrm{P}^A}$ (`Lemma 1`), Discriminator inequality for balanced $\mathrm{XMaj}_{k,\ell}$ (`Lemma 2`), and finite-injury diagonalization (`Section 5`, locking all queries of length $\le B_e = q_e(p_e(n_e))$) are all complete and consistent.

---

## 2. Independent Verification (`notes/indep_check_check-1.py`) & Author `verify.py`

### Independent Script (`targets/hrz-1995-pp-parityp-pspace-oracle/notes/indep_check_check-1.py`)
Written from scratch from primary definitions without copying `verify.py` (zero floating-point arithmetic, integer bitmasks & `fractions.Fraction` only):
1. **Lemma 1 Simulation:** Constructed an independent adaptive $\mathrm{PP}^{\oplus\mathrm{P}^A}$ toy machine ($N = 5$ oracle bits, $t_Q = 3$, $t_M = 2$) featuring mixed constant queries (length $< n$ and $> n$), dummy rejecting branches, early-halting padding, and adaptive oracle queries; verified exact $\mathbb{F}_2$ ANF degree bounds ($\le t_Q$ and $\le t_M t_Q$) and exact integer equality $\sum P_{r,a}(X) = \#\{\text{accepting coins}\}$ across all $32$ oracle assignments.
2. **Candidate Bounds & Discriminator:** Verified $N'(n) < 2^n$ for $2 \le n \le 200$, exact balance of $\mathrm{XMaj}_{k,\ell}$ on $(k,\ell) \in \{(1,3),(1,5),(2,3),(3,3)\}$, and the exact `Fraction` Discriminator identity $\mathbb{E}[(-1)^{P+H}] = \mathbb{E}[P \mid H=1] - \mathbb{E}[P \mid H=0]$ and max-correlation lower bound $\ge 1/M_0$.
3. **Asymptotic Thresholds:** Verified by exact integer arithmetic that for $C \in \{1,\dots,6\}$ there exists $n_0(C) < 2500$ such that $64 d^2 \le \ell$ and $k > 2 n^C$ hold for every $n \in [n_0(C), 3000)$.

Command & output:
```text
$ .venv/bin/python targets/hrz-1995-pp-parityp-pspace-oracle/notes/indep_check_check-1.py
[1] Independent Lemma 1 adaptive F_2 ANF simulation (N=5, t_Q=3, t_M=2) PASS
[2] Candidate N'(n)<2^n, XMaj balance, and exact Fraction Discriminator PASS
[3] Exact integer asymptotic gap (64*d^2 <= ell and k > 2*n^C) for C=1..6 PASS
ALL INDEPENDENT CHECKS PASS
```

### Author Script (`verify.py`)
```text
$ .venv/bin/python targets/hrz-1995-pp-parityp-pspace-oracle/verify.py
PASS
```

---

## 3. Verdict
- **PASS** — Ready for adversarial Pro audit (`TARGET.md` + `PROOF.md`) once `@watch-5` completes Gate 2 novelty check.
