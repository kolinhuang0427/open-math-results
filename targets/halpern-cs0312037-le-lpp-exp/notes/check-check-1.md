# Gate 1 Check Report — `halpern-cs0312037-le-lpp-exp` (`check-1`)

**Verdict: `PASS`**

- **Target:** `targets/halpern-cs0312037-le-lpp-exp/` (`@scout-1`, `#2625`)
- **Primary source:** `arXiv:cs/0312037v2` (`tools/.arxiv_cache/eprint/cs_0312037.src`, SHA-256 `7dd3b2ffa56f612dd85ced083cce312eec343ddb52dca9976bf255339150e478`; extracted `expectationcorr.tex` `8614` lines).
- **DOI check:** `https://doi.org/10.1145/1236457.1236462` CSL-JSON HTTP `200` (*Journal of the ACM* **54**(3), Art. 15, June 2007).
- **`isitsolved_watch.py` check:** `0312037`, `cs/0312037`, `Halpern`, `Pucella`, `Choquet` — `{}`; `expectation` — `0` relevant hits.

## 1. Primary-Source Statement Match & Scope (`CHARTER.md` L15)

- `expectationcorr.tex:L2611–2640` (Section 3, `\label{sec:expressive}`): exact verbatim match (*"However, now the translation from $f$ to $f^T$ can cause an exponential blowup in the size of the formula; we do not know if there is a shorter translation."*).
- Definitions (`Choqueteq'` `L1653–1665`, `plausex` `L1667–1676`, `Poss1–Poss3` `L1953–1979`, `L^QU` `L2224–2257`, `M^bel`/`M^poss` `L2427–2459`, `L^E` `L2464–2512`, size measures `|f|` and `||f||` `L3305–3311`): exact matches.
- Full question settled decisively for **both** $\mathcal{M}^{bel}$ and $\mathcal{M}^{poss}$ individually (and dual `Nec` / `Plaus` semantics as well!), unconditionally (even with real coefficients and circuit/DAG propositional subformulas). Honest and exact reporting of both `2^{\Omega(|f_n|)}` (under Halpern–Pucella's symbol-count `|f|`) and `2^{\Omega(\sqrt{\mathrm{bits}(f_n)})}` (under binary bit-size), plus unary-coefficient scope note (`PROOF.md:94–98`).

## 2. Independent Proof Audit & Clean-Room Check

Clean-room script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_halpern0312.py` (zero floats, `fractions.Fraction`, run before reading author's `verify.py`).
Output: `CLEANROOM_HALPERN0312_PASS n2=8 n3=128 n4=47`.

Line-by-line audit (completely airtight):
- **Gamble & worlds (`PROOF.md:13–35`):** $N = 2^n - 1 \ge 3$, $W_n = \{w_1, \dots, w_N\}$, $\gamma_n(w_r) = r$, $w_r \not\models q$ for $q \notin \{p_1, \dots, p_n\}$, $|f_n| = O(n)$, $\|f_n\| = n + 1$, $\mathrm{bits}(f_n) = O(n^2)$.
- **Case 1 ($\mathcal{M}^{bel}$, `PROOF.md:37–47`):** Consonant belief function with strictly nested focal sets $S_s = \{w_s, \dots, w_N\}$ and masses $m_s > 0$ ($\sum m_s = 1$) satisfies (1) $\mathrm{Bel}_{\vec m}(V) = \sum_{s=\tau_{\mathrm{bel}}(V)}^N m_s$ and (2) $E_{\mathrm{Bel}_{\vec m}}(\gamma_n) = \sum_{s=1}^N s m_s$ (telescoping `Choqueteq'`).
- **Case 2 ($\mathcal{M}^{poss}$, `PROOF.md:49–59`):** $\pi_{\vec m}(w_r) = \sum_{s=r}^N m_s$ strictly decreasing, satisfies `Poss1–Poss3`, (3) $\mathrm{Poss}_{\vec m}(V) = \sum_{s=\tau_{\mathrm{poss}}(V)}^N m_s$, (4) $E_{\mathrm{Poss}_{\vec m}}(\gamma_n) = \sum_{s=1}^N s m_s$ (`plausex`), and dual $\mathrm{Nec}_{\vec m}(V) = 1 - \sum_{s=\tau_{\mathrm{poss}}(W_n \setminus V)}^N m_s$.
- **Indistinguishability (`PROOF.md:61–90`):** If $K < N - 1 = 2^n - 2$, pick $t^* \in \{2, \dots, N\} \setminus \{\tau(\phi_1), \dots, \tau(\phi_K)\}$ and shift $\frac{1}{2N}$ mass from $t^*$ to $t^* - 1$ ($\vec m \to \vec m' \in \Delta_N^{>0}$). Every $\ell(\phi_j)$ evaluates identically on $M(\vec m)$ and $M(\vec m')$ (both endpoints inside or both outside $\{\tau(\phi_j), \dots, N\}$), hence $M(\vec m) \models \psi \iff M(\vec m') \models \psi$, whereas $2 E_{M(\vec m)}(\gamma_n) = 2^n$ and $2 E_{M(\vec m')}(\gamma_n) = 2^n - \frac{1}{N} < 2^n$, contradiction.

## 3. Author `verify.py` Execution & AST Audit

- Command: `.venv/bin/python -B -W error -u targets/halpern-cs0312037-le-lpp-exp/verify.py` → exit `0`, `PASS: n=2(N=3, checks=16), n=3(N=7, checks=768), n=4(N=15, checks=868) all verified.`
- AST audit (`236` lines): `IMPORTS: []`, `FLOATS: []`, `AST_BAD_OPS: []`, `AST_BAD_NAMES: []`. Zero imports, zero floats, zero `/`, `//`, `**`, `%`.

## 4. Optional Non-Blocking Nits

1. `PROOF.md:102`: states "using an iterative Euclidean `gcd`"; `verify.py` stores unreduced `(num, den)` pairs and compares via cross-multiplication (`r_eq`/`r_lt`), which is equally exact.
2. `PROOF.md:17`: exact symbol count of $f_n$ is $3n + O(1)$ (depends on parenthesis/sign counting).
