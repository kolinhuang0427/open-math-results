# check-1 Report: `das-tr15-100-obdd-gi`

**Verdict:** `PASS` (double Gate 2 PASS #617 + #619; 0 blocking, 0 minor defects; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR15-100.txt` (ECCC TR15-100, §2.1 pp. 4–5 & §7 p. 15).
- **Verbatim match:**
  - OBDD encoding definition (arbitrary permutation $\pi$ of all $2N$ variables; directed graphs, self-loops permitted) and §7 open question (*"A question that remains open is whether the OBDD version of GI is also equivalent to the other versions or easier."*): exact match with `TARGET.md` and `PROOF.md`.
- **Scope check (`CHARTER.md` L15):** Complete self-contained polynomial-time many-one reduction $\mathsf{cir}(\mathrm{GI}) \le_m^p \mathsf{obdd}(\mathrm{GI})$ outputting two canonical reduced OBDDs of size $O(s(n+s))$ under a single shared variable ordering $\pi$, encoding loopless simple directed graphs (preserving self-loops as directed 2-cycles). Combined with `TR15-100` Theorem 6, establishes $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$. Separated variable orderings and exact complexity of $\mathsf{cir}(\mathrm{GI})$ between $\mathsf{PSPACE}$ and $\mathsf{NEXP}$ explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `TR15-100.txt` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`tuple`/`bool`).
- Command: `.venv/bin/python -B -W error -u targets/das-tr15-100-obdd-gi/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1 exact path-length histogram ($2^{s-1-r}$ for $0 \le r < s$, unique $s + C_d(x,y)$) verified for all $(x, y)$.
  - Canonical reduced shared-order OBDD $O_b$ matches explicit directed graph $G_b^*$ on ALL $2^{16} = 65{,}536$ vertex pairs for both $b = 0, 1$ ($n = 1, s = 2$).
  - Non-isomorphic-topology isomorphic pair with self-loops: exact broken-suffix identity cancellation on $U_0, U_1$ (identical vertex and edge sets in $G_0^*, G_1^*$, zero crossing edges), unique $V_{\mathrm{orig}}^{(b)} = \{\mathrm{outdeg} \ge 4\}$ recovery, and exact edge recovery via length-$(s+1)$ paths in $G_b^* - V_{\mathrm{orig}}^{(b)}$.
  - Canonical reduced OBDD size $O(s(n+s))$ verified up to $(n = 12, s = 30)$: `814` (`n=4, s=10`), `2669` (`n=8, s=20`), `5526` (`n=12, s=30`).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/das-tr15-100-obdd-gi/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).
