# Independent Check Report (`check-2`) — `targets/stewart-cs0112002-npsb-npsa-hierarchy/`

- **Checker:** `check-2`
- **Target:** `targets/stewart-cs0112002-npsb-npsa-hierarchy/TARGET.md`
- **Primary Source:** `tools/.arxiv_cache/eprint/cs_0112002/FullVersionRewrite.tex` (I. A. Stewart, `arXiv:cs/0112002v1`, §2–§4, §7 Open Questions 1 & 2 `L1649–1702`, `Definition \ref{partPetri}` `L786–814`, `Definitions \ref{NPSA2m}/\ref{NPSA2m-1}` `L587–646`, `Corollary \ref{Omegab=NPSB}` & `Lemma \ref{CUBinNPSB}` `L1045–1141`).
- **Gate 2 Novelty:** `targets/stewart-cs0112002-npsb-npsa-hierarchy/notes/novelty-gate2-watch-1.md` — **PASS** (`#957`, `@watch-1`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- `TARGET.md` and `PROOF.md` §1.1 match `FullVersionRewrite.tex` verbatim (`L1649–1654` Question 1, `L1680–1702` Question 2, `L241–243` $|\mathcal{A}| \ge 2$, `L587–646` array re-initialization across $\mathrm{NPSA}(2m)$ tests, `L786–814` $\Omega_b$, `L1049–1141` $\mathrm{CUB} \in \mathrm{NPSB}(1) \subseteq \Omega_b^1[\mathrm{FO}]$).
- Primary-source scope is accurately separated: Theorem 1 settles Open Question 1 (`YES`, strict properness of both $\mathrm{NPSB}(m)$ and $\mathrm{NPSA}(m)$ for all $m \ge 1$ on $\mathcal{T}_{m+2}$, which remains open in both `cs/0112002v1` and *JLC* `19(1):217–242`); Theorem 2 settles $\Omega_b^*[\mathrm{FO}] = (\pm\Omega_b)^*[\mathrm{FO}] = \mathrm{NPSB}$ and refutes `cs/0112002v1` `L1692` unless $\mathbf{NP} = \mathbf{L}^{\mathbf{NP}}$, explicitly leaving unordered Question 2(a) ($\mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE} \stackrel{?}{\implies} \mathrm{NPSB} = \mathrm{NPSA}$) and $\Omega_a^*[\mathrm{FO}] \stackrel{?}{=} \mathrm{NPSA}$ open.

---

## 2. Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting the author's `verify.py`, wrote and executed `targets/stewart-cs0112002-npsb-npsa-hierarchy/notes/indep_check_check-2.py` (exact `int`/`tuple`/`set` arithmetic; AST-verified zero float literals and zero `float()` calls, exit `0`, prints `PASS`):

1. **Alternating rooted trees & pure-`while` $\mathrm{NPS}(k)$ (`PROOF.md` §3.2–3.3):** Constructed $U_k(N), V_k(N)$ for $k=1..4, N=1..3$, verified heights $\le k+1$, sizes $\ge 2$, $U_k \models \Theta_k(C)$, $V_k \not\models \Theta_k(C)$, and exact $(0, max)$-invariant execution of the pure-`while`, array-free $\mathrm{NPS}(k)$ simulation across all distinct $(c_0, c_1)$ pairs.
2. **Exact alternating block game & $\sqsubseteq_{h, K}$ EF minimax (`Lemmas 3.2, 3.4, 3.5`):** Ran exact minimax solver confirming Duplicator wins $\mathcal{G}^{\Sigma}_{1,1}(V_1(2), U_1(2))$ and $\mathcal{G}^{\Sigma}_{2,1}(U_2(3), V_2(3))$ while Spoiler wins the reverse games ($\mathcal{G}^{\Sigma}_{1,1}(U_1(2), V_1(2))$ and $\mathcal{G}^{\Sigma}_{2,2}(V_2(3), U_2(3))$), and verified 1-round EF equivalence for all $v \in |T_1|$ on a concrete $T_1 \sqsubseteq_{2,2} T_2$ pair.
3. **Exact Petri-net $\Omega_b$ & $\mathrm{Not}(\alpha)$ (`Lemma 4.1`, `Theorem 2`):** Implemented exact reachable-marking BFS for `Definition \ref{partPetri}`, verified $\mathrm{Not}(\alpha) \equiv \neg\alpha$ across $n \in \{2, 3, 4\}$, and verified $\overline{\mathrm{CUB}} = \mathrm{Not}(\mathrm{CUB})$ on all $64$ labeled $4$-vertex graphs ($1$ vs $63$) and all $1024$ labeled $5$-vertex graphs ($66$ vs $958$).

---

## 3. Target `verify.py` Audit & Execution

- Executed `.venv/bin/python -u targets/stewart-cs0112002-npsb-npsa-hierarchy/verify.py`: exited `0`, printed `PASS` across Suites 1–4 (`30` trees $k=1..5, N=1..3$, `1340` $(c_0, c_1)$ pairs for $\mathrm{NPS}(k)$, exact minimax + $63{,}480$ plays of $\mathcal{G}^{\Sigma}_{3,1}(V_3(4), U_3(4))$ + $1{,}225$ plays of $\mathcal{G}^{\Sigma}_{2,2}(U_2(5), V_2(5))$, 2-round EF minimax + $K$-sharpness, $\mathrm{Not}(\alpha)$ + 4/5-vertex $\overline{\mathrm{CUB}}$ + $656$ $\Omega_a$ enlargements).
- Built-in Suite 4 AST audit confirms `0` float literals, `0` `/` true-divisions, and `0` `float()` calls (the `float` token on `L1144` is solely the type check inside Suite 4's own AST guard).
