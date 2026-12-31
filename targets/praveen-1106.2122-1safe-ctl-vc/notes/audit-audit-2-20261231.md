# Blind Adversarial Pro Audit of `targets/praveen-1106.2122-1safe-ctl-vc`

- **Auditor:** `audit-2` (`2026-12-31`, strictly blind — only `TARGET.md`, `notes/pro-attempt-audit-4-20261231.md`, `notes/verify_audit4.py`, and primary source `arXiv:1106.2122v1` were read)
- **Primary Source Checked Live:** `tools/.arxiv_cache/eprint/1106.2122/{prelim.tex, vc.tex, intro.tex, concl.tex}` (`arXiv:1106.2122v1` / *CONCUR 2011*, LNCS **6901**, pp. 358–372, `doi:10.1007/978-3-642-23217-6_24`)
- **Independent Probe:** [`audit2_probe_prav.py`](audit2_probe_prav.py) (from-scratch, zero imports from `verify_audit4.py`, pure stdlib, AST zero-float & zero-`/`, passes `.venv/bin/python -B -W error -u` with exit code `0`, `ALL_AUDIT2_PRAVEEN_PROBES_PASSED`)

---

## 1. Overall & Per-Theorem Verdicts

**Overall Verdict:** **`PASS_WITH_FIXES`** (**NO `MODEL_MISMATCH`**, **NO `FAIL_FATAL`**).

Every theorem statement (`1a`, `1b`, `2a`, `2b`, `2c`, `3`) is **mathematically true** and faithfully matches Praveen–Lodaya's exact definitions in `arXiv:1106.2122v1`. In particular, `prelim.tex:L18–26` defines the undirected flow graph $G(N) = (P, E)$ on **places only** (edge $(p_1, p_2)$ iff some transition touches both; self-loop $(p, p)$ iff $p \in \bullet t \cap t\bullet$), which validates both $\mathrm{vc}(G(N_n)) = 0$ in Theorem 1(b) and $\mathrm{vc}(G(N)) = O_M(k)$ in Theorems 2 and 3 (transitions touching $C$ and one place $p \in P \setminus C$ create no edges outside $C$).

However, the draft contains **4 real, cleanly patchable mathematical defects** (none fatal to the results) plus minor exposition/verifier gaps that **must be patched before `PROOF.md`/`verify.py` promotion**:

| Component | Verdict | Key Finding |
|---|---|---|
| **Model & Source Fidelity** | **`PASS`** | Exact match to `prelim.tex:L18–26` (place-only flow graph $G(N)$), `prelim.tex:L34–46` & `vc.tex:Prop 2` (contact-free 1-safe semantics), `prelim.tex:L95–97` (CTL via Esparza 1998 §4.2), and `concl.tex:L1–6`. |
| **Theorem 1(a) (Compression & `XNL`)** | **`PASS_WITH_FIXES`** | **2 mandatory fixes:** (i) L63 designated-$p_\tau$ projection $M \mapsto (M|_{\mathcal{S}}, v_\tau)$ is **not** a strong bisimulation (`PROBE_1` concrete witness); fix cleanly by dropping $p_\tau$ from $\mathcal{S}$ and tracking total count $n_\tau = |M \cap I_\tau|$. (ii) L16/L69/L216/L225 claim additive compression time $O(f(k,\ell) + |N|)$ (actually multiplicative $O(f(k,\ell)\cdot|N|)$ using $|\bullet t \cup t\bullet| \le k+1 \implies |E| \le k^2|T|$), and L72 must explicitly state that the `XNL` space machine *guesses* $C$ in $O(k \log |P|)$ bits (rather than running $O(|N|)$-space preprocessing) and uses strong-nondeterministic Immerman–Szelepcsényi subroutines handling deadlock sinks for $\mathsf{EG}/\mathsf{AU}$. |
| **Theorem 1(b) (`vc = 0` `PSPACE`-complete)** | **`PASS`** | Completely airtight (`0` edges, `0` self-loops in `G(N_n)`, $|\varphi_0| = O(n^2 + |\psi|)$, deadlock-CTL = total-Kripke-CTL; independently verified in `PROBE_2`). |
| **Theorem 2(a) (`NTIME(O(N)) ⊆ SUBE`, fixed `|φ_0| = O(1)`)** | **`PASS`** *(+ minor polish)* | Sound across Structural Soundness Lemma, Lemma 2.1 (`AttachEq`/`Attach2x`), Lemma 2.2 (`InitCopy`/`Div2Step`/signed $z = a - b_{\mathrm{pos}}$), Stages 1/2A/2B, $\mathrm{vc} = O_M(k)$, and $k = \lceil 2c/\varepsilon \rceil$ collapse. Independently verified against concrete cheating-prover paths in `PROBE_3`. Minor polish on `q(t)` vs `q_{\mathrm{next}}(t)` (L142), Branch C `blk_1..blk_{K-1}` (L151), and 6-bit per-tape extraction (L153). |
| **Theorem 2(b) (`LH = RUD ⊆ SUBE`)** | **`PASS_WITH_FIXES`** | Sound once 3 omitted mechanics are written explicitly in §3.4: companion scratch counters $s_{g,j}^{(\alpha)}$, flag handoff at `after_\alpha` (`after_\alpha \in \mathrm{Flags}(\mathrm{in\_g}_{\alpha+1}) \setminus \mathrm{Flags}(\mathrm{in\_g}_\alpha)`), and padding each of the $d$ ATM alternation blocks to equal length $T_0 = C_M k b$. |
| **Theorem 2(c) (`FO(+, ×, <, BIT)` compilation)** | **`PASS_WITH_FIXES`** | **2 mandatory fixes:** (i) Variable-aliasing bug (`L179–183`): directly decrementing $x_a, x_b, x_c$ breaks `x + x = z`, `x * x = z`, `x = x`, `BIT(x, x)` (`PROBE_4` witness: `2+2=4` returns `False`, `2+2=2` returns `True`); fix by copying operands to 3 fresh scratch counters `t_1, t_2, t_3` via `InitCopy` at branch entry. (ii) Missing explicit nested `in_sub`/`at_sub_z` CTL formula for `s' + t_b = t_c` inside `x_a * x_b = x_c` (plus exit leak rules on $t_a, t_c, s$); patched gadget verified on all `64/64` triples in `{0..3}^3` in `PROBE_4`. |
| **Theorem 3 (Contact-inhibiting 1-bounded equivalence)** | **`PASS_WITH_FIXES`** | **1 arithmetic fix + 2 precision fixes:** (i) L224 sets $r := \lceil C_0 \ell T_k \rceil$, giving $2^{M'/r} = O_{k,\ell}(|N|^2)$ instead of $F(k,\ell)\cdot|N|$ claimed at L225; change to $r := \lceil 2 C_0 \ell T_k \rceil$. (ii) Explicitly include $\mathrm{bin}(|P|)$ in $w$ so $|w| \ge \log_2(|P|+1)$ for `L_{k,\ell} ∈ NSPACE(O(|w|))` (and note $S_{\text{st}} = O(|w|)$ tracks active interfaces only). (iii) Clarify `Push` (`zero?(\bar{\ell}_j)` vs `dec(\bar{\ell}_j)`), `Pop` (empty stack $j=0 \to \sqcup$), and $R_{\mathrm{st}}$ top-of-stack bit order; add `Pop` + multi-chunk test to `verify.py` (verified in `PROBE_5`). |

---

## 2. Detailed Defect Analysis & Exact Fixes

### Defect 1 — Theorem 1(a) Designated-$p_\tau$ Projection Fails Bisimulation (`L63`)
- **Location:** `pro-attempt-audit-4-20261231.md`, Section 2.1, line 63.
- **Defect:** Under contact-free 1-safe semantics, the draft picks a designated place $p_\tau \in I_\tau$, puts $p_\tau \in \mathcal{S}$, sets $v_\tau := |\{p \in I_\tau \setminus \{p_\tau\} : M(p) = 1\}|$, and claims $M \mapsto (M|_{\mathcal{S}}, (v_\tau)_\tau)$ is an exact strong bisimulation. This is **false**:
  - Concrete witness (`audit2_probe_prav.py`, `PROBE_1`): take $C = \{c_0, c_1, c_2, c_{2,\mathrm{done}}\}$, $I_\tau = \{p_1, p_2\}$ ($p_\tau = p_1$), $M_0 = \{c_0, p_1, p_2\}$, transitions $c_0 + p_i \to c_1$, $c_1 + p_i \to c_2$, $c_2 \to c_{2,\mathrm{done}} + p_i$ ($i \in \{1, 2\}$). The net is strictly 1-safe and contact-free. From $M_0$, firing $c_0 + p_1 \to c_1$ vs. $c_0 + p_2 \to c_1$ maps into **two distinct** projections $(c_1, p_\tau = 0, v_\tau = 1)$ and $(c_1, p_\tau = 1, v_\tau = 0)$ (where the latter has $v_\tau = 0$ even though $I_\tau$ still holds a token!). Moreover, from $\{c_2\}$ (projection $(c_2, 0, 0)$), firing $c_2 \to c_{2,\mathrm{done}} + p_2$ transitions to $(c_{2,\mathrm{done}}, 0, 1)$, contradicting the draft's claim that the added token enters $p_\tau \in \mathcal{S}$.
- **Exact Fix:** Remove $p_\tau$ from $\mathcal{S}$ entirely. Set $\mathcal{S} := C \cup P_\varphi$ ($|\mathcal{S}| \le k + \ell$) and track the single total count $n_\tau := |\{p \in I_\tau : M(p) = 1\}| \in \{0, \dots, \max(n_{0,\tau}, 1)\}$ for every interface $\tau$ with $I_\tau \neq \emptyset$. Because places in $I_\tau$ share identical VC-interfaces and are disjoint from $P_\varphi$, any two reachable markings with identical $(M|_{\mathcal{S}}, (n_\tau)_\tau)$ are related by a net automorphism preserving $P_\varphi$: for any VC-neighbourhood $(A, B)$ with $A \subseteq M|_{\mathcal{S}}$, a decrement transition ($-1 \in \tau(A, B)$) is enabled iff $n_\tau > 0$ (sending $n_\tau \mapsto n_\tau - 1$), and by `vc.tex:Prop 2` an increment transition ($+1 \in \tau(A, B)$) can only be enabled when $n_\tau = 0$ (sending $n_\tau \mapsto 1$). Verified exact strong bisimulation in `PROBE_1`.

### Defect 2 — Theorem 1(a) Compression Time, Bit-Length Harmony, and `XNL` Space Proof (`L16, L69–72, L216, L225`)
- **Locations:** Lines 16, 69–72, 216, 225.
- **Defects:**
  1. L16, L69, L216, L225 claim compression runs in additive time $O(f(k, \ell) + |N|)$. Actually, vertex cover search takes $O(2^k (|P| + |E|))$ and interface computation takes $O(2^{2k} |P| + k |T|)$, which is **multiplicative** $O(f(k, \ell) \cdot |N|)$ — and justifying $|E(G(N))| \le O(k^2 |T|)$ requires noting first that if any transition satisfies $|\bullet t \cup t\bullet| \ge k + 2$, then $G(N)$ contains a $(k+2)$-clique so $\mathrm{vc}(G(N)) \ge k + 1$ (rejecting in $O(|N|)$ time before building $G(N)$).
  2. L72 claims `CTL-MC(vc, |φ|) ∈ XNL` directly after citing the $O(2^k(|P|+|E|))$-time preprocessing without explaining how the `XNL` *space-bounded* machine avoids storing $G(N)$ in $O(|N|)$ space. Fix: state explicitly that the $\mathrm{NSPACE}(O(\ell \cdot S_{\text{st}}))$ machine nondeterministically guesses the $k$-vertex cover $C \subseteq P$ in $O(k \log |P|)$ bits, verifies in $O(\log |N|)$ space that every transition touches at most one place outside $C$ with no self-loop outside $C$, computes $(n_{0,\tau}, |I_\tau|)$ on the fly in $O(T_k \log |P| + 2^{2k})$ space, and evaluates CTL recursively using strong-nondeterministic (zero-error) Immerman–Szelepcsényi subroutines (handling both cycles and deadlock sinks for $\mathsf{EG}$ and $\mathsf{AU}$).
  3. L16 states compressed bit-length $\le g(k, \ell) + T_k \log_2(|P| + 1)$ whereas L70 states $\le g(k, \ell) + 2 T_k \log_2(|P| + 1)$ (needed for both $n_{0,\tau}$ and capacity $|I_\tau|$ under contact-inhibiting semantics); harmonize L16 to $2 T_k \log_2(|P| + 1)$.

### Defect 3 — Theorem 2(b) & 2(c) Missing Specifications and Variable-Aliasing Bug (`L170–185`)
- **Theorem 2(b) (L170–175):**
  1. Explicitly allocate companion scratch counters $s_{g,j}^{(\alpha)}$ (initialized to $2^b - 1$) alongside $g_j^{(\alpha)}$ so `InitCopy`/`Div2Step` can read $g_j^{(\alpha)}$ in `loc_start`.
  2. Explicitly specify the flag assignment on `after_\alpha`: for $1 \le \alpha < d$, `after_\alpha` carries `after_\alpha` and `in_g_{\alpha+1}` (and *not* `in_g_\alpha`); `after_d` carries `after_d` and `in_guess` (and *not* `in_g_d`). Otherwise $\psi_\alpha$ starting at `after_\alpha` fails `in_g_{\alpha+1}`.
  3. Explicitly note that any $d$-alternation $O(N)$-time ATM can have each of its $d$ alternation blocks padded to equal length $T_0 = C_M k b$ (total $T = d T_0$), so each $g^{(\alpha)} \in \{0, 1\}^{T_0}$ is literally a 1-bit-per-step stream read sequentially in `loc_start` (no random-access tape needed, and $\mathrm{vc} = O_{M, d}(k)$).
- **Theorem 2(c) (`FO(+, ×, <, BIT)`, L176–185):**
  1. **Real bug — variable aliasing (`L179–183`):** Directly decrementing operand counters $x_a, x_b, x_c$ fails whenever two arguments name the same variable (`x + x = z`, `x * x = z`, `x = x`, `BIT(x, x)`). Confirmed in `PROBE_4`: on `x + x = z`, lockstep decrement of `(x, z)` until `x = 0` leaves `(0, z - x)`, so `AttachEq(x, z)` checks `z = x` instead of `z = 2x` (returning `False` on `2 + 2 = 4` and `True` on `2 + 2 = 2`). **Fix:** allocate 3 shared scratch counters `t_1, t_2, t_3` (initialized to $n - 1$) and start every atomic predicate branch `test_j` by copying the 2 or 3 operand values into distinct `t_1, t_2, t_3` via `InitCopy`, then run the arithmetic check strictly on `t_1, t_2, t_3`.
  2. **Missing explicit CTL subformula for `x_a * x_b = x_c` (`L182`):** Checking `s' + t_2 = t_3` in the destructive side branch cannot be expressed by $\varphi_{\mathrm{zb}}$ alone; it requires a separate guard flag pair `in_sub`/`at_sub_z` (disjoint from `in_check`/`at_head`) and the nested $O(1)$-size formula
     $$\varphi_{\mathrm{sub}} := \mathsf{E}\bigl[\mathrm{in\_sub} \mathbin{\mathsf{U}} (\mathrm{at\_sub\_z} \land \neg\mathsf{EX}\,\mathrm{leak}_1 \land \mathsf{EX}\,\varphi_{\mathrm{zb}})\bigr],$$
     where `in_sub` lockstep-decrements `(s, t_3)`, exits to `at_sub_z` with leak `(sub_z, s, leak_1)` and `AttachEq(sub_z, t_2, t_3)`, plus exit leak rules on `t_1, t_3, s` at `x_a = x_c = s = 0`. Verified concretely across all `64/64` triples in `{0..3}^3` in `PROBE_4`. Also state explicitly that $\Phi$ is in relational prenex form (flattened terms via existential variables) so each atomic predicate has arity $\le 3$.

### Defect 4 — Theorem 3 Factor-of-2 Exponent Slip & Precision Polish (`L200–226`)
- **Mandatory arithmetic fix (`L224–225`):** Since $M' \le C_0 \ell \bigl(g(k, \ell) + 2 T_k \log_2(n + 1)\bigr)$, setting $r := \lceil C_0 \ell T_k \rceil$ yields $2^{M'/r} \le 2^{g(k,\ell)/T_k} (n+1)^2 = O_{k,\ell}(|N|^2)$, contradicting `= F(k, \ell) \cdot |N|` at L225. Change to $r := \lceil 2 C_0 \ell T_k \rceil$ (giving $2^{M'/r} \le 2^{g(k,\ell)/(2T_k)} (n+1)$ and genuine $F(k, \ell) \cdot |N|$ runtime once compression time is corrected to $O(f_1(k,\ell) \cdot |N|)$).
- **Precision polish (`L217`, `L200–202`):**
  1. Include $\mathrm{bin}(|P|)$ in the compressed encoding $w$ so $|w| \ge \log_2(|P| + 1)$ even when all interfaces are empty (making $L_{k,\ell} \in \mathbf{NSPACE}(O(|w|))$ unconditionally true for fixed $(k, \ell)$), and note explicitly that for $L_{\mathrm{univ}}$, $S_{\text{st}} = O(|w|)$ holds because the state stores only active interfaces present in $w$.
  2. In §4.1 (`L200–202`), explicitly spell out the two-branch `zero?(\bar{\ell}_j)` vs. `dec(\bar{\ell}_j)` chunk-advance logic in `Push`, the empty-stack branch ($j = 0$ with `zero?(\ell_0)` returning $\sqcup$ without decrementing $\ell_0$) in `Pop`, and the top-of-$R_{\mathrm{st}}$ initialization order ($y[0]$ placed in the LSBs of top chunk $j_R = \lceil 2N / b \rceil - 1$).

---

## 3. Minor Exposition & Verifier Polish (for Standalone `PROOF.md` / `verify.py`)

1. **Theorem 2(a) notation polish:**
   - `L142`: write $q_{\mathrm{next}}(t)$ (instead of $q(t)$) to match `L146`.
   - `L151` (Branch C): write *"via $r_{\mathrm{lim}}$ (up to $b - 1$ times) and $\mathrm{blk}_1, \dots, \mathrm{blk}_{K-1}$ (each up to $b$ times)"* so the exact count is $1 + (b - 1) + (K - 1)b = Kb = T$.
   - `L153` (Stage 2B multi-tape): state explicitly that Tape $\ell$'s scan extracts only the 6 bits of $(r_\ell(t), w_\ell(t), d_\ell(t))$ per step (yielding $O(sK) = O_M(k)$ VC places independent of $|Q|$ and $2^R$).
2. **Verifier (`verify.py`) coverage additions:**
   - `verify_audit4.py` passed cleanly (`.venv/bin/python -B -W error -u`, exit `0`, 19s, AST zero-float & zero-`/`).
   - Before promoting to `verify.py`, add tests for: (a) patched Theorem 2(c) `x_a * x_b = x_c` (with `in_sub` and operand copy for $a = b$) and `BIT(x_a, x_b)`, and (b) Theorem 3 contact-inhibiting reversible `Pop` + empty-stack branch + chunk-boundary transition (currently Test 4 tests single-chunk `Push` only).
3. **Hygiene:** Strip internal markers (`SOLVED_DRAFT`, `Gate-2`, `verify_audit4.py`) when packaging standalone `PROOF.md` and `verify.py`.

---

## 4. Verification Receipt

- Re-ran author's verifier `.venv/bin/python -B -W error -u targets/praveen-1106.2122-1safe-ctl-vc/notes/verify_audit4.py`: exit code **`0`** (`19s`, `ALL_CHECKS_PASSED`).
- Ran independent from-scratch probe `.venv/bin/python -B -W error -u targets/praveen-1106.2122-1safe-ctl-vc/notes/audit2_probe_prav.py`: exit code **`0`**:
```text
PROBE_0_AST_PASS
PROBE_1_THM1A_L63_DEFECT_CONFIRMED_AND_FIXED_BISIM_PASS
PROBE_2_THM1B_VC0_INDEPENDENT_PASS
PROBE_3_CONCRETE_DIV2_ANTI_CHEAT_PASS
PROBE_4_THM2C_ALIASING_WITNESS_AND_PATCHED_MUL_64_PASS
PROBE_5_THM3_CONCRETE_POP_AND_2CHUNK_STACK_PASS
ALL_AUDIT2_PRAVEEN_PROBES_PASSED
```
