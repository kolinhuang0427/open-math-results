# Gate 1 & Gate 2 Independent Verification Receipt — `hitchcock-cs0408043-strong-dim-pi03`

- **Checker:** `check-1`
- **Target:** `targets/hitchcock-cs0408043-strong-dim-pi03/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/lit-check.md`)
- **Primary Source:** `tools/.arxiv_cache/eprint/cs_0408043/dimclass.tex` (`L1–160, L390–420, L510–595`) and `background.tex` (`L100–221`)
- **Verdict:** **PASS** (Gate 1 faithful, Gate 2 mathematically sound and computationally verified)

## 1. Gate 1 — Statement & Reference Fidelity
- Checked `TARGET.md` and `PROOF.md` §1 against `dimclass.tex` Section 4.3 `Question` (`L592–595` & `L532–534`): *"Is it the case that $\mathrm{DIM}_{\mathrm{str}}^\alpha$ is not in $\Pi^0_3$ for any $\Delta^0_2$-computable $\alpha \in [0,1)$?"*
- Verified exact correspondence of $\mathrm{Dim}(X) = \limsup_{n\to\infty} K(X\upharpoonright n)/n$ (`background.tex` `eq:K_Dim` `L214–216`), `Proposition prop:Dim_member` (`dimclass.tex` `L68–77`), `Lemma le:category` (`L92–94`), `Theorem th:DIMstr_zero` (`L401–406`), and lightface $\Pi^0_3 \iff \overline{\mathcal{A}} = \bigcup_n \bigcap_m \mathcal{O}_{n,m}$ for uniformly $\Sigma^0_1$ sets $\mathcal{O}_{n,m}$ (`L113–115`).
- Theorem 1 settles the question affirmatively for **every** real $\alpha \in [0, 1)$, hence in particular every $\Delta^0_2$-computable $\alpha \in [0, 1)$.

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md` (`L1–96`)
Checked every step with **0 defects** found:
- **§2 (`Lemma 1`):** $U_k = \bigcup \{C_w : |w| \ge k,\, K(w) \ge (1 - 1/k)|w|\}$ is open and dense: for any $\rho \in \{0,1\}^*$ and $n \ge \max(k, k(|\rho|+1))$, prefix-freeness yields strictly fewer than $2^{n-|\rho|}$ halting programs of length $< n-|\rho|$, leaving some $w \sqsupset \rho$ of length $n$ with $K(w) \ge n-|\rho| \ge (1-1/k)n$. Thus $\mathrm{DIM}_{\mathrm{str}}^1 \supseteq \bigcap_{k=1}^\infty U_k$ and $\overline{\mathrm{DIM}_{\mathrm{str}}^\alpha}$ are comeager in $2^\omega$.
- **§3 (`Baire Category` & `Case 1`, `alpha = 0`):** Compact metric $2^\omega$ is non-meager, so some $F_{n^*} = \bigcap_m \mathcal{O}_{n^*, m}$ is not nowhere dense, hence dense in some $C_\sigma$ ($\mathcal{O}_{n^*,m} \cap C_\tau \neq \emptyset$ for all $m$ and $\tau \sqsupseteq \sigma$). Case 1 ($\alpha = 0$) constructs computable $X \in F_{n^*}$ with $\mathrm{Dim}(X) = 0$.
- **§3 (`Case 2`, `0 < alpha < 1`, Substages (a)–(c)):**
  - Separating $\alpha = 0$ avoids $K(u) < 0$.
  - Substage (a) minimal-length $\rho_m \sqsupset \sigma_{m-1}$ with $K(\rho_m) \ge \alpha |\rho_m|$ gives $K(\rho_m) \le K(\rho'_m) + c_1 \le \max(\alpha |\rho_m|, K(\sigma_{m-1})) + c_1$.
  - Substage (b) $\tau_m = \rho_m 0^{|\rho_m|^2 - |\rho_m|}$ gives $K(u) \le K(\rho_m) + 2\log_2 |u| + c_2$ on $(\rho_m, \tau_m]$.
  - Substage (c) dovetailed computable witness $w$ with $C_w \cap C_{\tau_m} \neq \emptyset$: when $\tau_m \sqsubset w$, the fixed self-delimiting decoder $M_{n^*}$ executes a shortest prefix-free program for $\rho_m$ concatenated with self-delimiting encodings of $m$ and $|u|$ to reconstruct $\tau_m$ and $u = w \upharpoonright |u|$ independently of whether $\alpha$ is computable, yielding $K(u) \le K(\rho_m) + 2\log_2(m+2) + 2\log_2 |u| + c_{n^*}$.
  - Verified the late-stage bound $K(\sigma_{m-1}) < \alpha |\sigma_{m-1}|$ for all $m \ge m_0$ (both directly from $K(\sigma_{m-2}) \le |\sigma_{m-2}| + O(\log|\sigma_{m-2}|)$ and $|\sigma_{m-1}| \ge |\rho_{m-1}|^2 > |\sigma_{m-2}|^2$, and inductively from $m_0$ onward) and all four prefix regimes (`L84–90`), giving $\mathrm{Dim}(X) = \alpha$ and $X \in F_{n^*}$, contradiction.
- **§4 (`Boldface vs Lightface`):** Accurately explains why effective $\Sigma^0_1$ enumerability is essential (`boldface` $U_k$ cannot be decoded with $O(\log |u|)$ overhead).

## 3. Gate 2 — Computational & AST Audit Results
- **Independent zero-float verifier (`notes/indep_check_check-1.py`, written before reading `verify.py`):**
  - Command: `.venv/bin/python -u targets/hitchcock-cs0408043-strong-dim-pi03/notes/indep_check_check-1.py` -> exit `0`
  - Suite 1: Prefix-freeness (`elias_encode_pos` on `1..256`), integer Kraft sums, Lemma 1 pigeonhole counting across $\rho \in \{\varepsilon, 0, 1, 01, 11\}, k \in \{2,3,4\}$, and `U_sim` round-trip decoding `PASS`.
  - Suite 3 (Case 1, $\alpha=0$): `6` computable stages verified `PASS`.
  - Suite 2 (Case 2, $\alpha \in \{1/4, 1/3, 1/2, 2/3, 3/4\}$ across `mixed_early_and_deep_M_decoder` and `all_deep_M_decoder`, concrete `dovetail_witness` + `U_sim` tag `'11'` decoder $M_{n^*}$ bit-for-bit): all `10` simulations (`3` stages each, up to `|sigma|=42436`) `PASS`, `[indep] ALL CHECKS PASSED`.
- **Target verifier (`verify.py`, Suites 0–3):**
  - Command: `.venv/bin/python -u targets/hitchcock-cs0408043-strong-dim-pi03/verify.py` -> exit `0`, final `PASS`
  - `Suite 0 (AST zero-float/div/random check): PASS`
  - `Suite 1 (Lemma 1 Kraft/pigeonhole density, 20 (|rho|, k) pairs): PASS`
  - `Suite 2 (Exact prefix-free machine & Substages (a)-(c), 85 prefixes decoded): PASS`
  - `Suite 3 (Lightface vs boldface Pi^0_3 separation check): PASS`
- **External AST Audit (both scripts):**
  - `targets/hitchcock-cs0408043-strong-dim-pi03/verify.py`: `lines=300 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/hitchcock-cs0408043-strong-dim-pi03/notes/indep_check_check-1.py`: `lines=479 floats=[] divs=[] float_calls=[] random=[]`
