# Blind Adversarial Audit: `ff-1208.2766-tree-ca-open`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1208.2766/paper.txt` (`arXiv:1208.2766` / *EPTCS* **90**:255–266, §§4–7 ll. 250–898), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`1208.2766/paper.txt` ll. 745–749, 843–845):** `TARGET.md` ll. 14–17 matches Fici & Fiorenzi §6 p. 264 and §7 p. 266 word-for-word:
  > *"In Proposition 36 [Prop. 37 in §6], we showed that right-closing CA of radius one are open. We believe that the result is generalizable to any radius."*
- **Definitions match (`paper.txt` Defs. 5, 26, 32, Cor. 28, Remark 33):** Full tree shift $A^{\Sigma^*}$, local rule $\mu : A^{\Delta_{r+1}} \to A$, right-closingness with witness $N \ge 1$ (`eq. (1)`), surjectivity for all $r \ge 1$ (Corollary 28 via Prop. 27 + Thm. 24), and cylinder openness match `PROOF.md` §1 verbatim.
- **Full settlement (`CHARTER.md` L15):** Completely generalizes Proposition 37 (and Remark 38) to **every** tree arity $k = |\Sigma| \ge 1$, **every** nonempty finite alphabet $A$, and **every** radius $r \ge 1$ on $A^{\Sigma^*}$ without recoding to radius $1$. Transparently disclaims non-full tree shifts (SFTs/sofic tree shifts) and §7's other exploratory topics.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 (Arbitrary-radius block extension property, ll. 23–70): SOUND.**
  - Verified base case ($t = 1$, $H_1 = rN$, $q^{(1)+} = q^+$) and inductive step ($t \to t + 1$, $D_t = H_t + 2r$, $H_{t+1} = D_t + rN$, both multiples of $r$).
  - Checked both exact depth boundaries: (i) for $w \in \Delta_{H_t + r}$, $w\Delta_{r+1} \subseteq \Delta_{H_t + 2r} = \Delta_{D_t}$ where $f_t = W_t$, and $|w| < H_t + r < H_{t+1}$, giving $q^{(t+1)+}|_{\Delta_{H_t + r}} = q^{(t)+}$; (ii) for $v \in \Sigma^{D_t}$ and $u \in \Delta_{r(N+1)}$, $f_t^v = W_0$ gives exact agreement with $q^+$ on $v\Delta_{r(N+1)}$.
  - Checked layer-by-layer induction ($j = 0, \dots, D_t / r$) applying right-closingness eq. (1) to $(g^x, f_t^x)$ for $x \in \Sigma^{jr}$ (noting $x\Delta_{rN} \subseteq \Delta_{D_t - r + rN} \subseteq \Delta_{H_{t+1}}$), yielding $g|_{\Delta_{D_t + r}} = f_t|_{\Delta_{D_t + r}}$, hence $g^v|_{\Delta_r} = p^{(0)}$ and $\tau(g^v)|_{\Delta_{r(N+1)}} = q^+$, contradicting $p^{(0)} \not\xrightarrow{\mu} q^+$. Surjectivity (Corollary 28) yields infinitely many pairwise distinct $p^{(t)} \in A^{\Delta_r}$, contradiction.
- **Theorem 1 (Openness for every $r \ge 1$ and $k \ge 1$, ll. 73–108): SOUND.**
  - Reducing any cylinder to a finite union of $C(p)$ with $p \in A^{\Delta_{tr}}$ ($t \ge 1$) is exact; setting $s = (t + N - 1) r$, $m_j = (t + j - 1) r \ge 0$, independent applications of Lemma 1 at all $v \in \Sigma^{m_j}$ build $F_{j+1}$ agreeing with $F_j$ on $\Delta_{(t+j)r}$ and with $\tau(F_{j+1})|_{\Delta_{s + (j+1)r}} = h|_{\Delta_{s + (j+1)r}}$ (verified both $|w| < m_j$ and $m_j \le |w| < s + (j+1)r$). Pointwise stabilized limit $\tilde{f} = \lim_j F_j$ satisfies $\tilde{f} \in C(p)$ and $\tau(\tilde{f}) = h$.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Applies to full tree shifts $A^{\Sigma^*}$ (matching Proposition 37 / Remark 38 of `arXiv:1208.2766`); non-full tree shifts (SFTs/sofic tree shifts) and §7's other exploratory topics (right-permutivity characterization, transitivity, mixing, density of periodic orbits) are not claimed.
- Written proof, internally audited and verified on tree partition identities and concrete nonlinear radius-$2$ and radius-$3$ right-closing CAs; not peer-reviewed and not yet Lean-formalized.
