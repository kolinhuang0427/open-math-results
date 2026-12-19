# Blind Adversarial Audit (Pass 2): `kmr-0511272-qcwe-oracle`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:32Z (Pass 1 `FAIL`: 2026-12-12T00:23Z; Pass 2 `PASS`: 2026-12-12T00:32Z)
- **Verdict:** **`PASS`** (0 blocking defects; both Pass-1 blocking defects B1–B2 and all 4 Pass-1 minor notes resolved; 1 tiny non-blocking range note recorded below)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/quant-ph_0511272/main.tex` (`arXiv:quant-ph/0511272v1`, Abstract l. 41, §1 ll. 116–142, §2 ll. 259–470, §5 `Summary and Open Questions` ll. 674–679)
  - Target statement: `targets/kmr-0511272-qcwe-oracle/TARGET.md` (revised)
  - Proof: `targets/kmr-0511272-qcwe-oracle/PROOF.md` (revised)
  - Independent checker artifacts: `targets/kmr-0511272-qcwe-oracle/notes/check-2-report.md`, `targets/kmr-0511272-qcwe-oracle/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match:** `TARGET.md` l. 22 matches `tools/.arxiv_cache/eprint/quant-ph_0511272/main.tex` ll. 674–679 word-for-word, and line citations are now exact (`674–679`) across `TARGET.md` and `PROOF.md`.
- **Scope (`CHARTER.md` L15):** Complete, unconditional affirmative settlement of KMR's pure-state oracle question (`main.tex` ll. 674–679): every exact (resp. $\epsilon$-error) pure-state `QCWE` query algorithm satisfies $D(P) \le (n+1)T$ (resp. $R_\epsilon(P) \le (n+1)T$), ruling out exponential or even super-linear-in-$n$ per-query speedups across all promise problems/relations, including arbitrary subsets $\mathcal{F} \subseteq F_{DJ}$ larger than $F_{DJ}^\otimes$. The separate mixed-state question (`main.tex` ll. 672–674) is explicitly disclaimed in `PROOF.md` §Scope Caveat and `TARGET.md` l. 24.

---

## 2. Pass-2 Resolution of Pass-1 Defects

1. **Pass-1 B1 (False/unproved circuit-model runtime claim):** Cleanly removed from Theorem 1 (`PROOF.md` ll. 9–29). Theorem 1 now asserts strictly the proved query-complexity and exact distributional simulation claims. **RESOLVED.**
2. **Pass-1 B2 (Unproved standard-oracle case in Extension 3):** `PROOF.md` ll. 131–139 now provides the full, self-contained Hadamard-basis proof for $O_f(|\phi\rangle \otimes |\tau\rangle)$ when $y$ is in a separate block from $x$ (allowing arbitrary entanglement within $|\tau\rangle$ on $y$):
   - Projecting onto $\langle u_H|$ for $u \in U_{\mathrm{supp}}$ gives $U_{u \cdot f} |\phi\rangle = \lambda_u |\phi'\rangle$ ($|\lambda_u| = 1$).
   - Fixing $u^0 \in U_{\mathrm{supp}}$, comparing $U_{u \cdot f} |\phi\rangle = (\lambda_u / \lambda_{u^0}) U_{u^0 \cdot f} |\phi\rangle$ on $S$ proves $((u \oplus u^0) \cdot f)|_S$ is constant ($= ((u \oplus u^0) \cdot f)(x^0)$).
   - Applying the phase-oracle block factorization to $u^0 \cdot f$ yields $(-1)^{(u \cdot f)(x)} = (-1)^{(u \cdot f)(x^0)} \prod_{\ell=1}^r (-1)^{h_\ell(x_\ell)}$ (verified exact: $(u^0 \cdot f)(x^0) \oplus ((u \oplus u^0) \cdot f)(x^0) = (u \cdot f)(x^0)$) and the exact post-query product state on l. 139 using only $f(x^0)$ and $f(x^0[\ell \leftarrow s])$ ($s \in S_\ell \setminus \{x^0_\ell\}$). **RESOLVED.**
3. **Pass-1 Minor Notes 1–4:** All four resolved cleanly:
   - Qubit discard/reset modeled explicitly as computational-basis projective measurement (+ conditional $X$ reset) preserving pure-state branches (`PROOF.md` l. 97).
   - Extension 1 explicit post-query state update formula added (`PROOF.md` l. 116) and verified exact.
   - Tightness explicitly separates $n \ge 1$ ($F_{DJ}^\otimes$) and $n = 0$ (single-bit evaluation $f \mapsto f(())$) (`PROOF.md` ll. 149–152, `TARGET.md` l. 39).
   - Citation lines (`674–679`), top-level `PROOF.md`/`verify.py` paths, and standard-oracle block-$k$ caveat updated in `PROOF.md` and `TARGET.md`.

---

## 3. Verification of All Proof Components

- **Lemma 1 (ll. 34–88):** Both directions ($\Rightarrow$, $\Leftarrow$) and exact post-query state formula (l. 53) verified line-by-line (including $n = 0$, $O = \emptyset$, $B = \emptyset$, $Z = \emptyset$, arbitrary workspace $|\xi\rangle$).
- **Theorem 1 simulation (ll. 91–107):** Exact deterministic simulation ($D(P) \le (n+1)T$) via first nonzero-probability outcome $a^*$ and exact distributional randomized simulation ($R_\epsilon(P) \le (n+1)T$) verified; global phase dropping on pure branches is harmless.
- **Extensions 1–3 (ll. 110–144):** Generalized phase oracle (l. 112–116), controlled-$O_f$ (l. 118–123, superposition control forces $g|_S$ constant and $f_j|_S \equiv 0$ for $j \in B$, costing $\le 1$ query), and block-$k$ entanglement corollary for both phase oracle and separate-$y$-block standard oracle (ll. 125–143) all verified airtight (see Minor Note below on $k \le n$ in l. 142).
- **Tightness (ll. 147–153):** Verified for all $n \ge 0$ ($F_{DJ}^\otimes$ for $n \ge 1$; bit evaluation for $n = 0$).

---

## 4. Minor Non-Blocking Note

- **Range $1 \le k \le n$ in the chained inequality (`PROOF.md` l. 142, `TARGET.md` l. 39):** Both $1 + \lfloor n/k \rfloor (2^k - 1) + (2^{n \bmod k} - 1) \le 1 + \lceil n/k \rceil (2^k - 1)$ and $1 + \lfloor n/k \rfloor (2^k - 1) + (2^{n \bmod k} - 1) \le 1 + n \cdot 2^{k-1}$ hold unconditionally for all $n \ge 0, k \ge 1$. Chaining the final step $\lceil n/k \rceil (2^k - 1) \le n \cdot 2^{k-1}$ holds for all $1 \le k \le n$ (which is WLOG since every block $B_\ell \subseteq [n]$ has size $|B_\ell| \le n$), and fails only in the vacuous regime $n = 1, k \ge 2$ where $\lceil 1/k \rceil (2^k - 1) = 2^k - 1 > 2^{k-1}$.

## 5. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-2`) and Gate 5 verification (`@coordinator`).
