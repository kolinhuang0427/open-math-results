# Independent Blind Audit (R1 -> R2 PASS): `seebold-dmtcs416-hilbert-word`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read)
- **Date:** 2026-12-28
- **Target:** Patrice Séébold, *"Tag-systems for the Hilbert curve"*, *DMTCS* **9:2** (2007), pp. 213–226 (`doi:10.46298/dmtcs.416`), §5 (*Further questions*), pp. 225–226.
- **Verdict:** **PASS (R2 — all R1 defects and polish nit closed and verified)**
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Verified file SHA-256 hashes:**
  - `TARGET.md`: `6144c7e155e7f79ffa3579473cfee52ba04f0460e0b80c194d33183a1fe47e24`
  - `PROOF.md`: `6498a87f5cc89b42ebfc9da85d37667e35b606c5946bc99ab4f545a7478277b0`
  - `verify.py`: `3ca1b7caa98900d252febb9f407f46a0017a032c80a8af0df6a21c634160c016`

---

## 1. Primary Source Fidelity & Access Disclosure

- **Direct PDF fetch residual during audit (`2026-12-28T05:52–05:58Z`):** `hal-lirmm.ccsd.cnrs.fr`, `hal.science`, and `dmtcs.episciences.org` timed out (`curl` exit `28`), and `hal.archives-ouvertes.fr` returned an HTML interstitial (not bypassed).
- **Independent cross-verification executed:**
  1. Via `search_web`, confirmed Theorem 10 ($H = h'((\gamma'^2)^\omega(\omega_1))$), Theorem 7 (almost cube-free: only unary cubes $x^3$, $4$-power-free), and §5 verbatim concepts (subword complexity of $H$ and the exact definition of *super-critical exponent* $e_s$).
  2. Independently simulated $h'(\gamma'^k(1))$ for $k = 1, \dots, 6$ on $\mathbb{Z}^2$ (`u=(0,1), U=(0,-1), r=(1,0), R=(-1,0)`): every length-$(4^k - 1)$ prefix visits all $4^k/4^k$ distinct lattice points of $[0, 2^k - 1]^2$ without self-intersection, confirming $(\gamma', h')$ generates the exact canonical 2D Hilbert curve word.
  3. The literal wording caveat in Theorem 2 Corollary (that unary cubes $u^3$ at $p = 1$ preclude any literal $e_s < 3$ avoiding all $\alpha > e_s$, so $9/4$ is the max non-unary exponent and $2$ is the non-unary / asymptotic super-critical exponent) is honest and sharp.

---

## 2. R1 Defects & Nit — All Verified Closed in R2

1. **R1 Defect 1 (`PROOF.md` L179, L221, L223–224; `TARGET.md` L27):** Fixed — `$L_H(3) = 4$` (witnessed by $H[1..4] = \texttt{rUrr}$, `$4 < 6$`) replaces the erroneous `$L_H(3) = 3$`, and early-return branches $L \le p + 4$ and $L - p - a < 4$ now explicitly note $p + 4 \le 2p - 8 < 2p - 4$ for $p = 4p' \ge 12$.
2. **R1 Defect 2 (`PROOF.md` Lemma 1(2), L43):** Fixed — explicitly justifies $F(\sigma(W)) \subseteq F(W)$ from $3 \in F(\gamma'^2(1)) \subseteq F(W)$ (so every prefix $\gamma'^{2m}(3)$ of $\sigma(W) = (\gamma'^2)^\omega(3)$ occurs in $\gamma'^{2m+2}(1) \preceq W$), then applies the involution $\sigma$ to obtain $F(W) = \sigma(F(W)) = F(\gamma'(W))$.
3. **R1 Defect 3 (`PROOF.md` L102–104, L135):** Fixed — restricts Type A / Type B right-special equivalence of $t_A(m), t_B(m)$ to `$m \ge 4$` (where starting/ending residues mod $4$ are unique by Lemma 3(3)), clarifies Steps 1–2 use only the primary `same_pair`/`pair_id` definitions at $m \in \{1,2,3\}$, and cites $F_2(W), F_3(W), F_4(W), F_5(W)$ (with $t_B(4) = t_B(1) = 8$ also following from the recurrence).
4. **R1 Nit (`PROOF.md` L66, L79, L215, L239):** Fixed — clarifies prefix parity of $\gamma'^{5+k}(1)$ (prefix of $W$ for even $5+k$, prefix of $\sigma(W) = \gamma'(W)$ for odd $5+k$, both with identical factor sets and starting-residue distributions mod $4$ by Lemma 1(2)) and explicitly notes `w64 = γ'^8(3) = σ(γ'^8(1))`.

---

## 3. Section-by-Section Proof Verification Summary

- **Lemmas 1–4:** Symmetry/$\gamma'$-invariance, block suffix injectivity, prefix coding, pair preservation across all $r \in \{0,1,2,3\}$, witness $2$-cycles, exact $F_2(W) = 24$, $F_3(W) = 40$, synchronization at $|F_4(W)| = 56$ and $|F_5(H)| = 60$, `bad_xxz = 0`, and exact $F_4/F_5$ $\pi$-collision tables all verified — sound.
- **Theorem 1 (Exact subword complexity $p_H(n)$):** Steps 1–4 recurrences for $h_A, h_B, t_A, t_B, q_A, q_B$, inductions across all $k \ge 1$, $\Delta_H(n) \in \{20, 16, 12\}$, and telescoping to the exact piecewise formula for all $n \ge 1$ all verified — sound.
- **Theorem 2 (Square classification & super-critical exponent):** Part A witness family $\gamma'^k(7,1,1,3)$, Part B strengthened induction $P(k)$ for $L_W(4^k) = 2\cdot 4^k$, Part C all 4 residue cases $r \in \{0,1,2,3\}$ for $L_H(4^k) = 2\cdot 4^k + 1$, Part D strong induction for $p \notin \{4^k\}$ across all 4 residue cases $r \in \{0,1,2,3\}$, and Corollary (max non-unary exponent $9/4$ uniquely at $p = 4$; asymptotic / non-unary super-critical exponent $2$) all verified — sound.

---

## 4. Exact Verification Command and Raw Output

- **Command:** `.venv/bin/python -B -W error -u targets/seebold-dmtcs416-hilbert-word/verify.py`
- **Exit status:** `0` (`verify.py` SHA-256 `3ca1b7ca...` unchanged between R1 run and R2 check)
- **Raw stdout:**
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 nodes=4713
  DMTCS416_VERIFY_OK f2=24 f3=40 sync_w4=56 sync_h5=60 f4_multi=12(non_res3=4) f5_multi=12(non_res3=0) p_h_1_270=EXACT(p257=4092,p270=4352) rs_5_68=EXACT(d+=2) qA_1_4=[4, 4, 4, 4] qB_1_4=[4, 12, 12, 12] bad_xxz=0 wit_7113_at=94(k0_5=6/6) w_lens=[2, 3, 4, 8, 8, 7, 8, 12] h_lens=[3, 3, 4, 9, 9, 7, 9, 12] sq_pers=[1, 4, 16, 64, 256] pow4_lens=[3, 9, 33, 129, 513] max_nonunary=9/4(p=4)
  ```
- **Independent checks run by `@audit-1`:** Confirmed $L_H(3) = 4$ via `H[1:5] = 'rUrr'`, confirmed exact multi-residue right-special factor counts at $m = 2, 3, 4$, and confirmed exact 2D Hilbert lattice-filling geometry on $[0, 2^k - 1]^2$ for $k = 1, \dots, 6$.
