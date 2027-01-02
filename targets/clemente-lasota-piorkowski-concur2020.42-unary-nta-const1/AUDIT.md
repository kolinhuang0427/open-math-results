# Independent Adversarial Audit: `clemente-lasota-piorkowski-concur2020.42-unary-nta-const1`

- **Verdict:** **`PASS`** (`0` blocking defects, `0` nits; Pass-2 blind re-audit confirming all `3` Pass-1 blockers and `3` nits resolved)
- **Audited Artifacts (Pass-2):**
  - [TARGET.md](TARGET.md) — `49` lines, `5,409` B, SHA-256 `592fa92d9d135472be39a53bfb6b43d5ff8b9e75919aba616ed4c008a2caf24a` (`sha8=592fa92d`)
  - [PROOF.md](PROOF.md) — `163` lines, `31,912` B, SHA-256 `c5c9550a120c130986a4446ba64de7f20530597e11f1347232fbcefac2d369df` (`sha8=c5c9550a`)
  - [verify.py](verify.py) — `827` lines, `29,941` B, SHA-256 `1f18dbfc172e02c989017b9c632bcc26bc0f0262b4eb4fc1d1ae13918e46e86c` (`sha8=1f18dbfc`)
- **Primary VoR PDFs Verified:**
  - Lorenzo Clemente, Sławomir Lasota, and Radosław Piórkowski, *"Determinisability of One-Clock Timed Automata"*, *CONCUR 2020*, *LIPIcs* **171**, pp. `42:1–42:17` (`doi:10.4230/LIPIcs.CONCUR.2020.42`, `CC BY 3.0`). Official Dagstuhl VoR PDF verified byte-for-byte (`688,168` B, SHA-256 `6cf3c4c517bf9a228c63fcd8f50a96f843a9095bfe708b46fa64b48f8aa5b82d`, exact match to [TARGET.md](TARGET.md) L11 & L19; pp. `42:1`, `42:4`, `42:13–42:15` inspected visually).
  - Extended journal version: *"Determinisability of Register and Timed Automata"*, *Logical Methods in Computer Science* **18**(2:9), pp. `9:1–9:37`, 2022 (`doi:10.46298/lmcs-18(2:9)2022`, `CC-BY-4.0`, Crossref `cited=1`). Official VoR PDF (`816,092` B) inspected on pp. `9:1–9:5`, `9:30–9:37`.

---

## Executive Summary

All three Pass-1 blocking defects (`B1`–`B3`) and all three minor nits (`N1`–`N3`) have been cleanly and completely resolved across [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py), with zero regressions introduced. The proof rigorously establishes that **$m = 1$ is the exact minimal maximal constant** for undecidability of the $\mathrm{DTA}$ (and $\mathrm{DTA}_{-,m'}$, $m' \ge 1$) membership problem for unary ($\Sigma = \{a\}$) $\mathrm{NTA}_{1,m}$ without $\varepsilon$-transitions under weakly monotonic timestamps ($0 \le t_1 \le \dots \le t_n$, VoR p. `42:4`), resolving the open question of *CONCUR 2020* Remark 5.4 / Section 6 (pp. `42:14–42:15`).

---

## 1. Primary Literature & Scope Verification

1. **Verbatim statements (`LIPIcs.CONCUR.2020.42.pdf`, visual inspection):**
   - **p. `42:1`:** Confirmed title, authors, *CONCUR 2020*, *LIPIcs* **171**, pp. `42:1–42:17`, DOI `10.4230/LIPIcs.CONCUR.2020.42`, `CC-BY` license.
   - **p. `42:4`:** Confirmed verbatim weak monotonicity (*"which is monotonic, in the sense that the timestamps $t_i$'s satisfy $0 \le t_1 \le t_2 \le \dots \le t_n$"*), clock-constraint grammar ($\mathbf{x}_i - \mathbf{x}_j \sim z$, $\mathbf{x}_i \sim z$, $|z| \le m$), absence of $\varepsilon$-transitions, and reset-point semantics (initial $(p, \mathbf{0}, 0)$, $p \in I$; final $p \in F$).
   - **pp. `42:13–42:15`:** Confirmed 4-LCM definition and Theorem 5.1 (p. `42:13`), Corollary 5.3 citing `[37, Lemma 19]` (Ouaknine–Worrell 2004, Lemma 19) for $\mathrm{DTA}_{k,0} = \mathrm{DTA}_{1,0}$ (p. `42:13`), Remark 5.4 giving unary $\mathrm{NTA}_{1,6}$ undecidability (p. `42:14`), and Section 6 Conclusions verbatim (pp. `42:14–42:15`).
2. **Distinction from *LMCS* **18**(2:9) 2022 (`LMCS.2022.18.2.9.pdf`):** Confirmed that Theorem 1.3 (p. `9:4`) and Section 8.3.1 (p. `9:32`) prove constant-$1$ undecidability only over a **non-unary** alphabet and omit CONCUR 2020 Remark 5.4 and the unary minimal-$m$ open question in both Section 8.3.1 and Section 9 (p. `9:34`). Ouaknine–Worrell 2004 Lemma 19 is cited only for $\mathrm{DTA}_{k,0} = \mathrm{DTA}_{1,0}$, so [PROOF.md](PROOF.md) Theorem 1 ($\mathrm{NTA}_{1,0} = \mathrm{DTA}_{1,0}$) is a genuine, non-redundant self-contained proof.
3. **Prior-art check:** Web search and Crossref (`LMCS` 2022 `cited=1`) turned up no prior resolution of the unary minimal-$m$ question of Remark 5.4.

---

## 2. Verification of Theorem 1 and Theorem 2

### 2.1 Theorem 1 ($\mathrm{NTA}_{1,0} = \mathrm{DTA}_{1,0}$, [PROOF.md](PROOF.md) Section 2, L27–L55) — **VERIFIED**

- With $m = 0$ over $\mathbb{R}_{\ge 0}$, $\mathbf{x} - \mathbf{x} \sim 0$ is constant and $\mathbf{x} \sim 0$ depends solely on $\mathrm{eq} = \mathbf{1}[t = \mu]$.
- Verified across all edge cases: empty word $\varepsilon$ ($I \times \{1\}$ vs. $F \times \{0, 1\}$), simultaneous letters at $t = 0$ ($d_1 = 0, \mathrm{eq}_{\mathrm{mid}} = 1$), non-resetting transitions at $t_1 > 0$ followed by $t_2 = t_1$ ($d_1 = + \implies \mathrm{eq}_1 = 0$, $d_2 = 0 \implies \mathrm{eq}_{\mathrm{mid}} = 0$), and $I = \emptyset$.
- Powerset determinization yields a complete deterministic $\mathrm{DTA}_{1,0}$ (guards $\mathbf{x} = 0$ and $\mathbf{x} > 0$ partition $\mathbb{R}_{\ge 0}$, resetting $\mathbf{x}$ on every step, zero $\varepsilon$-transitions).

### 2.2 Theorem 2 (Unary $\mathrm{NTA}_{1,1}$ Undecidability, [PROOF.md](PROOF.md) Section 3, L59–L149) — **VERIFIED**

- **Burst encoding & soundness/completeness (Section 3.1, L63–L94):** The bijection $\ell(s, \mathrm{new}, \mathrm{dec}) = 4(s - 1) + 2\cdot\mathrm{new} + \mathrm{dec} + 1 \in \{1, \dots, 16\}$ and markers $\{17, \dots, R_{\max}\}$ ($R_{\max} = 16 + |Q| + |\Delta|$) are exact. Conditions (A)–(D) enforce exact reversed 4-LCM runs, including $i = 0$ ($\mathrm{op}_1 \neq c_s\text{--}$ when $n \ge 1$).
- **Four-component complement $\mathcal{A} = \mathcal{A}_A \cup \mathcal{A}_B \cup \mathcal{A}_C \cup \mathcal{A}_D$ (Section 3.2, L96–L117):** Uses only guards in $\{\mathbf{true}, \mathbf{x} = 0, \mathbf{x} > 0, 0 < \mathbf{x} < 1, \mathbf{x} = 1, \mathbf{x} > 1\}$ (constant $\le 1$) with zero $\varepsilon$-transitions. Every component is sound and complete under the clean case split on L117.
- **Finite $\mathrm{Reach}(M) \implies \mathcal{L}(\mathcal{A}) \in \mathrm{DTA}_{2K+3, 1}$ (Section 3.3 (⇒), L121–L134):** Clock bound $B = 2K + 3$ is verified sound (at most $2K$ completed entries if $t_{\mathrm{new}} \notin \mathbb{Z}$ and at most $K + 1$ if $t_{\mathrm{new}} \in \mathbb{Z}$, leaving at least one free clock after retirement). Guards classify active clocks over $\{0, 1\}$ only, initial state is non-accepting ($\varepsilon \notin \mathcal{L}(\mathcal{D})$), and marker/counter `matched_b` flags match (A)–(D) exactly.
- **Infinite $\mathrm{Reach}(M) \implies \mathcal{L}(\mathcal{A}) \notin \mathrm{DTA}$ (Section 3.3 (⇐), L136–L149):** For arbitrary complete $\mathcal{D}' \in \mathrm{DTA}_{k, M'}$ (including $k = 0$), choosing $(p_n, u_n)$ with $u_n(c_s) \ge k + 2$ ($n \ge 2$) yields $k + 1$ `new = 0` units $e_1, \dots, e_{k+1}$ in $u_n$. Avoiding the finite hyperplane family $\tau_j - \tau_{j'} = z$ and $\tau_j - t = z$ ($|z| \le M'$, $t \in T_{\mathrm{fix}} \ni 0, 1$) fixes both single-clock and diagonal ($\mathbf{x}_a - \mathbf{x}_b \sim z$) comparisons on the connected ball $B(\vec{\psi}, \varepsilon) \subseteq U$, yielding identical end configuration $(q, \mu, 1)$ via pigeonhole on $|X'| = k < k + 1$, while shifting $\psi_{j^*} \mapsto \psi_{j^*} + \varepsilon / 2$ violates condition (D) against $w_{\mathrm{suf}}(\vec{\psi})$.

---

## 3. Pass-2 Verification of Closed Blockers & Nits

| Pass-1 Item | Status | Verified Pass-2 Resolution |
|---|---|---|
| **B1:** Missing $i = 0$ ($\mathrm{op}_1 \neq c_s\text{--}$) in (C.4) & [verify.py](verify.py) | **CLOSED** | [PROOF.md](PROOF.md) L83–L86 explicitly scopes `new = 1` / $\mathrm{op}_i$ to $1 \le i \le n$ and `dec = 1` / $\mathrm{op}_{i+1}$ to $0 \le i < n$ (forcing $\mathrm{op}_1 \neq c_s\text{--}$ when $n \ge 1$); L106 notes $\mathcal{C}$ enforces $\mathrm{op}_1 \neq c_s\text{--}$. [verify.py](verify.py) L446–L447 adds `if bi == n_blocks - 2 and op_cur[0] == "dec": return False`, and L764–L791 adds the `q0_dec_n1` and `q0_dec_n3` regression tests on the 2-state 4-LCM (`q0 --c1-- --> q1`, `q1 --c1++ --> q1`), confirming both `bug_c(bw)` and `not dta_circular_buffer_accepts_enc(lcm_bug, bw)`. |
| **B2:** Bounded-buffer $\mathrm{DTA}$ marker `matched_b` contradiction | **CLOSED** | [PROOF.md](PROOF.md) L128 notes non-accepting initial state ($\varepsilon \notin \mathcal{L}(\mathcal{D})$), L129 adds `and mark matched_b = true` for matched markers, and L131 checks `matched_b = false` uniformly on retired markers and `new = 0` bursts. [verify.py](verify.py) L511 sets `b[3] = True` on marker match, removes the dead `q_gt_int` branch from `commit_cur`, and L534–L536 enforces `if not b[3]: return False` on retired markers. |
| **B3:** Fooling suffix $w_{\mathrm{suf}}(\vec{\psi})$ only updated $u_{n-1}$ | **CLOSED** | [PROOF.md](PROOF.md) L145 updates $w_{\mathrm{suf}}(\vec{\psi})$ to place each alive copy of $e_j$ ($1 \le j \le k + 1$) at $(n - i) + \psi_j$ across **all** blocks $u_i$ ($1 \le i \le n - 1$), preserving (C.3) and (D) for all $n \ge 3$ ($k \ge 1$) while preserving prefix/suffix separation and the perturbation violation at $1 + \psi_{j^*} + \varepsilon / 2$. |
| **N1:** $R_{\max}$ formula | **CLOSED** | [PROOF.md](PROOF.md) L75 corrected to $R_{\max} := 16 + |Q| + |\Delta|$. |
| **N2:** Test count reconciliation | **CLOSED** | [verify.py](verify.py) L803 returns `4 + len(bad_cases) + len(bug_words)` (`25`); [TARGET.md](TARGET.md) L38 and [PROOF.md](PROOF.md) L152 & L156 synced to `25` (`4` valid + `19` adversarial + `2` regression) and exact file receipts. |
| **N3:** L117 case split & L106 initial transition | **CLOSED** | [PROOF.md](PROOF.md) L117 states the clean non-circular (A)/(B)/(C)/(D) case split; L106 explicitly describes the accepting initial state and $\mathbf{true}$-guarded first-letter transition of $\mathcal{A}_C$. |

---

## 4. Independent Computational & Hygiene Verification

- **Execution & purity ([verify.py](verify.py)):**
  - Ran `.venv/bin/python -u -B -W error verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: exit codes `[0, 0]`, empty stderr, deterministic output:
    ```text
    PASS ast_nodes=6702 floor_div_ops=0 open_calls=1 m0_tests=27 m1_tests=25 unit_bijection=16 rules=A,B,C,D dta_buffer=OK
    ```
  - Independent AST inspection: `6,702` nodes, imports strictly `['ast', 'signal', 'sys']`, `0` `ImportFrom`, `0` `/` (`Div`), `0` `//` (`FloorDiv`), `0` `**` (`Pow`), `0` float literals, `signal.alarm(30)` active, hardened `ast_self_audit()`.
- **Independent adversarial fuzzing (Pass-2):**
  - Re-tested the 2-state `q0 --c1-- --> q1` counterexample (`n = 1` and `n = 3`): confirmed `B1_FIX_VERIFIED=OK`.
  - Ran `500` randomized timed words plus explicit positive/negative tests on an extended 4-LCM (adding `q0 --c1-- --> q2` to `build_toy_lcm()`) against an independent specification oracle of (A)–(D): `0` mismatches for both $\mathcal{A}_A \cup \mathcal{A}_B \cup \mathcal{A}_C \cup \mathcal{A}_D$ and `dta_circular_buffer_accepts_enc`.
- **Hygiene:**
  - [TARGET.md](TARGET.md): `0` `$$`, `94` `$` (balanced), relative links only (`PROOF.md`, `verify.py`), zero unauthorized path/handle/format leaks (YAML `status:`/`owner:` preserved).
  - [PROOF.md](PROOF.md): `12` `$$`, `1,226` `$` (balanced), relative link only (`verify.py`), zero path/handle/format leaks.
  - [verify.py](verify.py): pure integer/AST logic, deterministic `RC=0`, zero cache artifacts.
