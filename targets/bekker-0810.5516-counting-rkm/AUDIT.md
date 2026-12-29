# Audit Report — `bekker-0810.5516-counting-rkm`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/bekker-0810.5516-counting-rkm/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `0` non-blocking notes)
- **Verification label:** `written proof, internally audited` *(complete classification of regularity preservation for all four counting modality families and their backward counterparts, plus decidability of $\mathbf{K}_t(\Diamond^\infty)$ and PCP undecidability / $\Pi^0_1$-$\Sigma^0_1$-completeness of global model checking for $\mathbf{C}_t^0$ and $\mathbf{C}_t$; `verify.py` provides exact zero-import, zero-float finite verification of all transducer constructions)*
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-2` (`#2142`, excluded from G3); route Gate 3 novelty verification to a disjoint watcher (`watch-1`, `watch-3`, or `watch-4`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/bekker-0810.5516-counting-rkm/TARGET.md` | `5ff111c30d6cb46ae0511c43360429f411856c2ee24e59e36e8416dfca8dafc1` |
| `targets/bekker-0810.5516-counting-rkm/PROOF.md` | `c7a1e4fce657eb59c9e625a3e0f06137a7824b235aa691c23e723622c8f9cd57` |
| `targets/bekker-0810.5516-counting-rkm/verify.py` | `c65ae857f6cabea2dd88297427db62f9e101a45aa6487dc99b94407d85b86565` |
| Primary arXiv source archive (`tools/.arxiv_cache/eprint/0810.5516.src`, 1,161-line LaTeX source, 2008-10-30) | `23b7e85be7f9740b6bd1a2b28d61d67b5ab617fff453663c5901371253c01671` |

---

## 1. Primary-Source Fidelity Check

Extracted and directly inspected the primary LaTeX source inside `tools/.arxiv_cache/eprint/0810.5516.src` (Wilmari Bekker and Valentin Goranko, *Symbolic model checking of tense logics on rational Kripke models*, `arXiv:0810.5516v1`, 2008-10-30):

1. **Exact verbatim quotes verified (`L839–859` & `L875`):** Both the counting-modality definitions ($\Diamond^{\ge k}, \Diamond^{\le k}, \Diamond^k, \Diamond^\infty$, $\mathbf{C}_t$, $\mathbf{C}_t^0$) and the open question at `L875` match `TARGET.md:17–40` verbatim.
2. **Exact background definitions & propositions verified (`L71–72`, `L100–104`, `L142`, `L153–155`, `L289–292`, `L638–640`, `L861`):**
   - Rational transducer $\mathcal{T} = \langle Q, \Sigma, \Sigma, q_i, F, \rho \rangle$, rational graph $(S, E)$, rational Kripke model $\mathcal{M} = (S, R, V)$.
   - Global model checking & Requirement 2 (`L71–72`: effective assertional representation supporting decidable equivalence/emptiness), plus local model checking decidability for $\mathbf{C}_t^0$ (`L861`).
   - Rational relations closed under inverse (confirming all results transfer identically to backward counting modalities).
3. **Scope honesty:** Clearly disclaims `Conjecture \ref{conj}` (`L748–751`, non-elementary box-rank complexity), single fixed RKM undecidability, and non-standard run-counting semantics.

---

## 2. Line-by-Line Mathematical Verification

### Theorem 1(a): Positive Regularity Preservation (`PROOF.md:20–56`)
- **Boundary cases:** $\Diamond^{\ge 0}\varphi \equiv \top$ ($S$), $\Diamond^{\ge 1}\varphi \equiv \langle R \rangle \varphi$ (regular by `modelcheckKt`), and $\Diamond^{\le 0}\varphi \equiv \Diamond^0\varphi \equiv \neg\langle R \rangle \varphi$ ($S \setminus [\![\langle R \rangle \varphi]\!]_\mathcal{M}$) are immediate and exact.
- **$\Diamond^\infty$ construction (Steps 1–5):**
  1. **Normalization:** $\varepsilon$-elimination on $\mathcal{A}$ (preserving single initial state $q_{\mathcal{A}}^0$) and single-step splitting of multi-letter transducer transitions preserve $X$ and $R$ exactly.
  2. **Output-restricted product $\mathcal{T}'$:** Recognizes $R' = R \cap (\Sigma^* \times X)$ exactly; since $X \subseteq S$, $L'(u) = R_\varphi(u)$ for every $u \in S$.
  3. **Productive $(\varepsilon, *)$-cycles $Q_\infty$:** SCCs of $G_\varepsilon$ containing an internal edge $(p, q) \in E_{\mathrm{out}}$ (including self-loops $p = q$ and excluding edges leaving an SCC). Equivalent to existence of a non-empty cycle $q^* \xrightarrow{\varepsilon, w} q^*$ in $G_\varepsilon$ with $|w| \ge 1$. Computable in polynomial time via Tarjan's SCC algorithm.
  4. **Flagged input-projection NFA $\mathcal{N}_\infty$:** Correctly initializes $f_0 = 1 \iff q'_0 \in Q_\infty$ (handling 0-step acceptance of $\varepsilon$ when $q'_0 \in F' \cap Q_\infty$) and transitions $f' = 1 \iff (f = 1 \lor q' \in Q_\infty)$, accepting $u$ iff $\mathcal{T}'$ has an accepting run on $(u, v)$ visiting $Q_\infty$.
  5. **Correctness & pigeonhole arithmetic:**
     - ($\Leftarrow$) Pumping the cycle $q^* \xrightarrow{\varepsilon, w} q^*$ ($|w| \ge 1$) $m \ge 0$ times yields $v_1 w^m v_2 \in R_\varphi(u)$ of strictly increasing lengths $|v_1| + |v_2| + m|w|$, proving $|R_\varphi(u)| = \infty$.
     - ($\Rightarrow$) Choosing $v \in R_\varphi(u)$ with $|v| \ge |Q'|(|u| + 1) + 1$ (valid since $\Sigma$ is finite and $|Q'| \ge 1$): the $|u|$ input-advancing steps output at most $|u|$ symbols, leaving at least $|v| - |u| \ge (|Q'| - 1)(|u| + 1) + 2$ transitions in $E_{\mathrm{out}}$ across the $|u| + 1$ constant-$i$ segments. Pigeonhole gives a segment $i^*$ with $m \ge |Q'|$ transitions in $E_{\mathrm{out}}$ at indices $t_1 < \cdots < t_m$, hence $m + 1 \ge |Q'| + 1$ states $r_{t_1}, \dots, r_{t_m}, r_{t_m + 1} \in Q'$; a repeated pair $r_a = r_b$ ($a < b$) forces $a = t_s$ ($1 \le s \le m$) and a closed walk in $G_\varepsilon$ beginning with $(r_{t_s}, r_{t_s + 1}) \in E_{\mathrm{out}}$, proving $r_{t_s} \in Q_\infty$ and $u \in L(\mathcal{N}_\infty)$. Intersecting with $S$ yields $[\![\Diamond^\infty \varphi]\!]_\mathcal{M}$ in polynomial time. Completely airtight.

### Theorem 1(b): Non-Regularity for $\Diamond^{\ge r}$ ($r \ge 2$), $\Diamond^{\le k}$ ($k \ge 1$), $\Diamond^k$ ($k \ge 1$) (`PROOF.md:58–82`)
- For any $k \ge 1$, $S_k = a^* b^* \cup c^* \cup \{d^j : 1 \le j \le k - 1\}$ is regular and $R_k = R^{(1)} \cup R^{(2)} \cup R^{(3)}_k \subseteq S_k \times S_k$ is rational.
- Note $\varepsilon = a^0 b^0 \in a^* b^* \cap c^*$ has $R_k(\varepsilon) = \{\varepsilon\} \cup \{d^1, \dots, d^{k-1}\}$ of exact size $k$, consistent with $n = m = 0$; every $u = a^n b^m \in a^* b^*$ has $|R_k(u)| = k$ iff $n = m$ and $k + 1$ iff $n \neq m$; every $u \in S_k \setminus a^* b^* = c^+ \cup \{d^1, \dots, d^{k-1}\}$ has $R_k(u) = \emptyset$.
- Intersecting $[\![\Diamond^k \top]\!]_{\mathcal{M}_k}$, $[\![\Diamond^{\le k} \top]\!]_{\mathcal{M}_k}$, and $[\![\Diamond^{\ge k+1} \top]\!]_{\mathcal{M}_k}$ with $a^* b^*$ gives $\{a^n b^n\}$ or $a^* b^* \setminus \{a^n b^n\}$, all non-regular by Myhill–Nerode. Completely airtight.

### Theorem 2: Global Model Checking (`PROOF.md:85–142`)
- **2(a) Decidable fragment:** Immediate by structural induction from Theorem 1(a) and `modelcheckKt`.
- **2(b) Upper bounds for $\mathbf{C}_t^0$:** Decidability of local model checking for $\mathbf{C}_t^0$ (`0810.5516v1` Prop. `L861`) and effective enumerability of regular $S$ immediately place universal validity in $\Pi^0_1$ and satisfiability in a model in $\Sigma^0_1$.
- **2(b) Lower bounds via binary PCP:**
  - Prefix-free code $I = \{a^i b : 1 \le i \le r\}$ uniquely factors every $w \in I^+$.
  - $S^{\mathcal{P}}_k = I^+ \cup \{0, 1\}^+ \cup \{a^j : 1 \le j \le k + 1\}$ is a disjoint union of three regular languages, and $R^{\mathcal{P}}_k = R_u \cup R_v \cup R_{\mathrm{pad}} \cup R_{\mathrm{ext}} \subseteq S^{\mathcal{P}}_k \times S^{\mathcal{P}}_k$ is computably rational (note $q_u \neq q'_u$ excludes $\varepsilon$).
  - Exact successor counts: $|R^{\mathcal{P}}_k(w)| = k$ if $w \in I^+$ is a PCP solution ($u(w) = v(w)$), and $k + 1$ for every other state $w \in S^{\mathcal{P}}_k$ (both non-solutions in $I^+$ and all dummy states in $S^{\mathcal{P}}_k \setminus I^+$).
  - For all three fixed proposition-free $\mathbf{C}_t^0$ formulas ($\Diamond^{\ge r}\top$ with $k = r - 1$, $\neg\Diamond^{\le k}\top$, $\neg\Diamond^k\top$), $[\![\varphi_c]\!] = S^{\mathcal{P}}_k \iff \mathcal{P}$ has no solution ($\Pi^0_1$-hard) and $[\![\neg\varphi_c]\!] \neq \emptyset \iff \mathcal{P}$ has a solution ($\Sigma^0_1$-hard), establishing $\Pi^0_1$/$\Sigma^0_1$-completeness for $\mathbf{C}_t^0$ and undecidability of global model checking for $\mathbf{C}_t^0$, $\mathbf{C}_t$, and every single-modality fragment $\mathbf{K}_t^0(\Diamond^c)$. Completely airtight.

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution
Command:
```text
.venv/bin/python -B -W error -u targets/bekker-0810.5516-counting-rkm/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
test1_Mk(k=1..4)=OK
test2_myhill_nerode(pairs=78)=OK
test3_PCP(k=1..3,yes+no1+no2)=OK
test4_diamond_inf(checks=279,T=8,F=271)=OK
test5_boundary=OK
PASS
```
Zero imports, zero floats, zero division/modulo/exponentiation operators.

### Independent Clean-Room Edge-Case Verification
Implemented an independent reachability-based $\Diamond^\infty$ verifier (without Tarjan SCC) and checked additional corner cases: (1) 0-step acceptance of $\varepsilon$ with a productive self-loop on $q'_0 \in F' \cap Q_\infty$; (2) infinite $R(\varepsilon) = a^* \cup \{b\}$ intersected with singleton $X = \{b\}$ correctly rejected; (3) infinite $R(\varepsilon) = a^* b$ intersected with $X = a^* b$ correctly accepted:
```text
CLEANROOM_BEKKER_COUNTING_OK selfloop_eps=True filtered_finite=True filtered_inf=True
```
