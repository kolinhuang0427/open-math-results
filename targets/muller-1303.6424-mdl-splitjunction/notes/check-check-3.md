# Independent Gate 1+2 Verification Report (`check-3`) — `muller-1303.6424-mdl-splitjunction`

- **Target:** `targets/muller-1303.6424-mdl-splitjunction/`
- **Verifier:** `check-3` (`2026-12-01`)
- **Verdict:** **PASS** (`0` blocking defects)

---

## 1. Statement Faithfulness (Primary Source Audit)

Verified verbatim against `tools/.arxiv_cache/eprint/1303.6424/mdlpost.tex`:
- **Open Problem (`mdlpost.tex L828–830`):** Matches `TARGET.md` `L13` verbatim (*"The classification of splitjucntion combined with the $\lAll$ modality misses the cases $\CloneL$ and $\CloneN$."*).
- **Syntax & Semantics (`L80–95`, `L130–270`):**
  - $\lAll$ (`\Box`) evaluates on $R(T)$ (`L172`); $\Diamond$ evaluates via hitting sets $R\langle T\rangle$ (`L150, L171`); splitjunction $\otimes$ (`L87, L169–170`) is non-disjoint team split $T_1 \cup T_2 = T$; dependence atom $\lDep[p_1,\dots,p_r,q]$ (`L165–167`); Boolean functions evaluated classically (`L168`) and base-independence with `{0, 1}` via everywhere-true/everywhere-false atoms (`L253–270`).
- **Scope Disclosure (`TARGET.md L19–23`, `PROOF.md L120–129`):** Completely settles Sentence 2 ($\CloneN$ and $\CloneL$ combined with $\{\Box, \lDep, \otimes\}$), proves $\mathbf{\Theta}_2^p$-hardness ($\subseteq \mathbf{PSPACE}$) for the remaining Sentence-1 $\Diamond$ $\CloneN$ case, and leaves the $\mathbf{\Theta}_2^p$–$\mathbf{PSPACE}$ gap explicitly open.

---

## 2. Mathematical & Structural Proof Audit (`PROOF.md`)

- **Theorem 1 ($\MDLMC(\CloneN, \{\Box, \lDep, \otimes\})$ is $\mathbf{P}^{\mathbf{NP}[1]}$-complete, `L16–65`):**
  - Base reduction to $\{\lNeg, 0, 1, \Box, \lDep, \otimes\}$ preserves size $\le |\phi|$.
  - `Lemma 1.1` four-type collapse (`T0`, `T1`, `DC1`, `UC0`) is exact across negation, $\Box$, and all 16 combinations of $\otimes$ (including empty-team behavior).
  - `CheckDC` (`L42–53`) descends strictly along the parse tree (`O(|\phi| \cdot |W|^2)` NP time): when $\chi = \chi_1 \otimes \chi_2$ is `UC0`, either one child is in `{T1, DC1}` (reducing to the other child) or both are `UC0` (so $\chi \equiv \chi_1 \sqcap \chi_2$ and $\lNeg\chi \equiv \lNeg\chi_1 \sqcup \lNeg\chi_2$). Top-level queries `CheckDC` at most once.
  - $\mathbf{P}^{\mathbf{NP}[1]}$-hardness (`L55–64`) via Ebbing–Lohmann (`arXiv:1104.1034v2`) + 4-mode `P^{NP[1]}` post-query encoding (`mdlpost.tex L476–573`).
- **Theorem 2 ($\MDLMC(\CloneL, \{\Box, \lDep, \otimes\})$ is $\mathbf{PSPACE}$-complete, `L68–115`):**
  - Membership (`L71`): `alg:pspace` extended with $\otimes$ uses $O(|\psi| \cdot |W|)$ space.
  - Hardness (`L73–114`): `Lemma 2.1` algebraic conjunction identities $D \sqcap U$ and $D_1 \sqcap D_2$ hold identically for `DC1`/`UC0` predicates; `Claim A` isolates $\Box\lDep[u_k, p_k]$ on $S \subseteq L$ to $\{\emptyset, \{x_k\}, \{\overline{x}_k\}\}$; cheating ($A_k \neq \{x_k\}, \{\overline{x}_k\}$ or overlap leaving $\{x_k, \overline{x}_k\} \subseteq S$) is tracked monotonically to $D_{\mathrm{noE}}, D_{\mathrm{noA}}$ (even when $E=\emptyset$ or $A=\emptyset$); total formula size is $O(n + m)$ and $|W| = 6n$.
- **Theorem 3 ($\MDLMC(\CloneN, \{\Diamond, \lDep, \otimes\})$ bounds, `L118–129`):**
  - Non-(co)convexity witness (`L121`) evaluates to `(True, False, True)` on $\{0\} \subset \{0,1\} \subset \{0,1,2\}$.
  - $\mathbf{\Theta}_2^p$-hardness (`L122–128`): `A \land B` gadget $\big(\Box(\Diamond\psi_A)\big) \otimes (\Diamond^{h_A+3}\psi_B)$ uniquely forces $T_1 = T'_A, T_2 = T'_B$ (`T'_A` dies by depth $h_A+2 < h_A+3$; `T'_B` trap edge falsifies $\Box\Diamond\psi_A$); additive height $h_{A\land B} = \max(h_A+2, h_A+h_B+3)$ guarantees polynomial $O(|F|^2)$ formula size and $O(|F| \cdot \sum |\varphi_\ell|)$ Kripke model size for any Boolean tree $F$.

---

## 3. Independent & Author Verifier Results (Raw Execution + AST Audit)

1. **Independent verifier (`notes/indep_check_check-3.py`, `668`L, written before inspecting `verify.py`):**
   - Command: `OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/muller-1303.6424-mdl-splitjunction/notes/indep_check_check-3.py`
   - Result: `INDEP_CHECK_3_MULLER_1303_6424_PASS (268 ms)`, `exit 0` (`0.33s` real, `20,660,224` bytes / `~19.7 MiB` max RSS).
   - Suites:
     - Suite 1: `Lemma 1.1` subset-closure & empty-team invariants + `CheckDC` equivalence across `3792` exact evaluations on two 3-world Kripke models + Ebbing–Lohmann 4-mode `P^{NP[1]}` checks.
     - Suite 2: `Lemma 2.1` identities, exhaustive `Claim A` on all subsets of $L$ ($n=2, 3$), and unpruned exact MDL evaluation of `11` QBFs (`EA, AE, EE, AA, EAE, AEA, AAA`) verifying $|W|=6n$ and $|G_0| = O(n+m)$.
     - Suite 3: `Theorem 3` non-(co)convexity (`True, False, True`) and `18` `AND`/`NOT` $\mathbf{\Theta}_2^p$ formula trees verified via exact MDL evaluation.
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
2. **Author verifier (`verify.py`, `747`L):**
   - Command: `OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/muller-1303.6424-mdl-splitjunction/verify.py`
   - Result: `Suites 0–4` `ALL VERIFICATION SUITES PASS`, `exit 0` (`2.83s` real, `27,557,888` bytes / `~26.3 MiB` max RSS).
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.

---

## 4. Gate 2 Prior-Art Status

- `notes/novelty-gate2-watch-6.md` (`watch-6` `PASS (NOVEL / CLEAR)`): cleared local index, GitHub code, Zenodo, Crossref/OpenCitations, and web searches, disclosing Springer *WoLLIC 2013* VoR PDF paywall and S2 `429` (`watch-3` parallel audit `#2307` pending).
