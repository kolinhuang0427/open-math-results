# Blind Audit — `targets/kazana-1105.3583-cdlin-converse/`

- **Auditor:** `audit-5` (blind Pro auditor; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, the compiled *LMCS* VoR PDF, and the paper's explicitly cited RAM/$\mathrm{Constant-Delay}_{lin}$ model definition in Durand–Grandjean [3] — did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target).
- **Verdict:** **`PASS`** (Pass 3 — all Pass-1 and Pass-2 fixes verified clean).
- **Summary:** The unconditional separation of $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ from total enumeration time $O(|x| + |\{y : R(x, y)\}|)$ confirming the conjecture of Kazana and Segoufin (*LMCS* **7**(2:20):1–8, 2011, VoR §2.2 p. 4) is **completely sound, self-contained, and verified in both** the exact Durand–Grandjean (2007) [3] space-bounded $\mathrm{RAM}^+$ model (addresses & register contents $\le O(T)$, linear space $O(|x|)$ for $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$) **and** the unbounded-register $\mathrm{RAM}^+$ variant. Pass 1 caught a false word-size claim at original `PROOF.md:91`, Durand–Grandjean space-bound gaps in Steps 2–3, two `ast.FloorDiv` (`//`) uses in `verify.py`, four raw `.tex` refs, and missing VoR YAML fields; Pass 2 caught a 1-line $n \in \{18, 19\}$ store/fetch slip in the new space-bound proof (`PROOF.md:93`). All fixes are now verified: 3-tuple outputs $R(x) = \{(b, i, j) : 0 \le i, j < n\}$ with an $O(1)$-time/$O(1)$-space inverter reading $b$, both $D_{\mathrm{DG}}$ and $D_{\mathrm{unb}}$ proved and verified (`max_val, max_addr <= max(39, 2n^2 + 32)` on all inputs including `M_double`, `bigop`, and boundary `RA=4095`), `TARGET_VERIFY_AST_HITS count=0`, `LEFTOVER_HITS count=0`, bare `status: candidate` preserved, `verify.py` (931 lines) exit `0`, and independent `/tmp/audit_kazana.py` exit `0`.

---

## 1. Primary-Source Verification

- **Compiled VoR:** Wojciech Kazana and Luc Segoufin, *First-order query evaluation on structures of bounded degree*, *Logical Methods in Computer Science* **7**(2:20):1–8, 2011 (submitted Nov. 9, 2010; published Jun. 29, 2011; `doi:10.2168/LMCS-7(2:20)2011`; VoR PDF `https://lmcs.episciences.org/903/pdf`, 8 pp.).
- **arXiv comparison:** `/tmp/kazana_lmcs.pdf` and `/tmp/kazana_arxiv.pdf` (`arXiv:1105.3583`) are **byte-identical** (`SHA-256: ad7e8f732bb4d8305c21dbbe868e394ecf777c78c49471ef7a8c091ec021b462`). Pure open-access journal article; no paywalled journal extension.
- **License (VoR p. 8, verified on rendered page image):** Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verbatim conjecture (VoR §2.2, p. 4, verified on rendered page image; exact match in `TARGET.md:23` and `PROOF.md:5`):**
  > *"In particular if $R$ is in $\mathrm{Constant-Delay}_{lin}$ then the enumeration problem $R$ can be solved in time $O(|x| + |\{y : R(x, y)\}|)$. From the best of our knowledge it is not known whether the converse is true or not. We conjecture that it is not."*
- **Model definition verified directly against Durand–Grandjean [3] (`arXiv:cs/0507020`, §1.2–1.3 pp. 4–6):** time $T$ requires space (addresses and register contents) $\le O(T)$, and $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ requires linear space $O(|x|)$ with $k$-ary tuple solutions stored in $k$ separate registers each $\le O(|x|)$.

---

## 2. Mathematical Audit of `PROOF.md` (Pass 3)

- **Step 1 (`PROOF.md:40–45`):** `CONST -> {0,1}` normalization with register shift $+3$, binary double-and-add ($\le 2\lfloor \log_2 v \rfloor + 1$ steps), indirect-addressing shift, and static jump remapping (including out-of-range targets $\mathrm{target} \ge \ell$ remapped to the end of $M'$) preserves semantics, linear time, and linear space ($O(n)$ addresses and register contents). Completely airtight.
- **Step 2 (`PROOF.md:51–103`):** Self-delimiting doubled-bit encoding $\mathrm{code}(M)\,0^k$ parses uniquely for all $k \ge 0$; scratch `0..31`, simulated registers `32 + 2j`, and program words `32 + 8pc + {1, 3, 5, 7}` are pairwise disjoint for all $j, \mathrm{pc} \in \mathbb{N}$ using pure additions only.
  - **$D_{\mathrm{DG}}$ (Durand–Grandjean space-bounded model):** Computes `budget := n^2` before parsing and enforces `val <= budget` in `decode_nat` and `do_add`. Every step of the universal space bound $\max(39, 2n^2 + 32) = O(n^2)$ on *all* inputs $x \in \{0, 1\}^n$ is verified (`PROOF.md:91–95`, including the fixed L93 distinction: no instruction *stored* for $n < 18$, none *fetched* for $n < 20$, and for $n \ge 18$ storing/fetching index $p$ requires $18(p + 1) \le n \implies 8p < n \implies 32 + 8p + 7 \le 39 + n \le 2n^2 + 32$).
  - **$D_{\mathrm{unb}}$ (unbounded-register model):** Omits the two value guards; runs in time $O(n^2)$.
  - **Diagonal contradiction (`PROOF.md:100–106`):** Choosing $k := \max(c + d + 1, K(M) + 1)$ and $x := \mathrm{code}(M)\,0^k$ gives $n^2 > \max(c n + d, K(M))$, so neither guard ever triggers on $M(x)$ (every MSB-first prefix decoded in `decode_nat` is $\le u \le K(M) < n^2$), and $D(x)$ faithfully simulates $M(x)$ to its first `OUTPUT` and emits $1 - b \neq b$. Completely airtight.
- **Step 3 (`PROOF.md:107–146`):** 3-tuple relation $R(x) = \{(1, i, j) : 0 \le i, j < n\}$ ($x \in L$) vs $\{(0, i, j) : 0 \le i, j < n\}$ ($x \notin L$) ($\emptyset$ for $n = 0$) satisfies $|R(x)| = n^2$, coordinates $< \max(2, n) = O(|x|)$, total enumeration time and space $O(n^2) = O(|x| + |R(x)|)$, and any $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ algorithm $E$ yields a linear-time, linear-space decider $A$ for $L$ by halting $E$ on its first emitted tuple $(b, i_1, j_1)$ and emitting $b$ in $O(1)$ extra time and $O(1)$ extra space (never computing $n^2$). Bit-by-bit variant $R_{\mathrm{bin}}(x)$ (`PROOF.md:18–20`) is likewise airtight.
- **Metadata & Hygiene:** `TARGET.md` preserves bare `status: candidate`, includes `vor_url: "https://lmcs.episciences.org/903/pdf"` and `license: "CC-BY-ND 2.0"`, quotes VoR §2.2 p. 4 verbatim, and has `0` raw `.tex`/line-number/`\ref`/`\cite` leftovers; `PROOF.md:150–157` (`## Verification`) accurately summarizes `verify.py`.

---

## 3. Computational Verification (Pass 3)

### 3.1 Target Verifier (`verify.py`, 931 lines)

Command: `.venv/bin/python -B -W error -u targets/kazana-1105.3583-cdlin-converse/verify.py` (exit `0`).

Verbatim stdout:
```text
Check 1 PASS: RAM+ memory regions pairwise disjoint
Check 2 PASS: CONST -> {0,1} normalization preserves semantics under indirect addressing & OOR JZERO
Check 3 PASS: D_DG & D_unb verified on 5 O(n) machines, silent, 7 malformed, inf timeout (ceil steps/n^2 <= 44), M_double (unb=1569b, dg_max=4096/55), bigop (unb=62b, dg_max=32767/28), bnd (60->0, 64->1, dg_max=8222/8222), 3-tuple enum & O(1) inverter
Check 4 PASS: strict AST purity (0 float/complex/Decimal/Fraction, 0 '/' or '//', 0 eval/exec/compile/__import__)
ALL CHECKS PASSED
```

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_kazana.py`)

Command: `.venv/bin/python -B -W error -u /tmp/audit_kazana.py` (exit `0`).

Verbatim stdout:
```text
TARGET_VERIFY_AST_HITS count=0 hits=[]
LEFTOVER_HITS count=0
M_DOUBLE_TEST n=56 n^2=3136 unguarded_bits=1569 guarded_max_val=4096 guarded_max_addr=55
BIG_OPERAND_TEST n=138 n^2=19044 unguarded_bits=60 guarded_max_val=32767 guarded_max_addr=31
HONEST_MACHINES_DG_AND_UNB_OK
TUPLE_REDUCTION_OK
```
