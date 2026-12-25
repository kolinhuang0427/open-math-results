# Blind Audit — `seamone-dmtcs635-seq-irreg-conj3`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/` or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 `NEEDS_FIX` items verified resolved directly on disk; compiled DMTCS 15(1):15–28 (2013) VoR PDF verified word-for-word including rendered pp. 24–25 images; all three counterexamples ($C_4$, `bowtie`, $P_3 \cup K_3$) refuting Conjectures 3 & 4 are 100% mathematically sound; `TARGET.md` preserves bare YAML `status: candidate` & `owner: scout-2`; pure-integer `verify.py` (`180` lines, `AST_SELF_AUDIT=PASS`, `0` external AST hits, `0` `__pycache__`) and independent clean-room verifier `/tmp/audit_seamone.py` (`0` hygiene hits across all 3 files) both pass)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 14 pages of the compiled *DMTCS* Vol. 15, Issue 1 (2013) Version of Record directly from Episciences (`https://dmtcs.episciences.org/635/pdf` → `https://dmtcs.episciences.org/articles/635/download`), including direct visual inspection of the rendered page images of journal pp. `24–25` (PDF pp. `10–11`):
- **Direct VoR PDF (`vor_url`):** `https://dmtcs.episciences.org/635/pdf` (301 → `https://dmtcs.episciences.org/articles/635/download`; `305K` bytes; SHA-256 `5cb350dbed2d03e88014a41b588aa08fa7a643eaf1e93850b49ed306edaeb920`; 14 pages, journal pp. `15–28`, published 28 January 2013).
- **Exact OA license:** Pure diamond-OA journal *DMTCS* on Episciences/HAL (`hal-00990603v1`, HAL open-access distribution license `https://about.hal.science/hal-authorisation-v1`; PDF p. 1 footer `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; `arXiv:1211.0463v1` non-exclusive distribution license). *DMTCS* IS the published journal — no paywalled journal extension exists.
- **Exact Definitions & Verbatim Quotes Verified:** Simple/loopless/nice (§1, p. `15`), induced sequence colouring (§2, p. `17`, with Table 1 and eqs. (1)–(4), pp. `17–18`), $\mathrm{s}^e_{\sigma^*}(G)$, $\mathrm{s}^e_\sigma(G)$, $\mathrm{ls}^e_\sigma(G)$, $M_G$, and Conjectures 3 & 4 (§3, pp. `24–25`) all match `TARGET.md` verbatim.
- **YAML Frontmatter Format:** `TARGET.md` preserves exact bare YAML `status: candidate` and `owner: scout-2`.

---

## 2. Pass-1 → Pass-2 Resolution Checklist

1. **`TARGET.md` (`41` lines) — RESOLVED:** Preserved bare YAML `status: candidate` & `owner: scout-2`; added explicit `vor_url: "https://dmtcs.episciences.org/635/pdf"` and exact `license` field; stripped all 10 internal `Gates`/`@check-1`/`@watch-1`/`slice`/`tools/` leaks (`HYGIENE TARGET.md: count=0`); added `## Scope and Non-Claims`.
2. **`COUNTEREXAMPLE.md` (`57` lines) — RESOLVED:** Added matching `## Scope and Non-Claims` section (`HYGIENE COUNTEREXAMPLE.md: count=0`).
3. **`verify.py` (`180` lines) — RESOLVED:** Added internal `ast_self_audit()` guarding full forbidden set (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` + `decimal`/`fractions`/`cmath`/`math`), invoked from `main()` and printing `AST_SELF_AUDIT=PASS`; external AST & hygiene checks confirm `AST_HITS: count=0 hits=[]` and `HYGIENE verify.py: count=0`.

---

## 3. Mathematical Audit Summary

- **Primary counterexample ($C_4$):** Simple, loopless, connected, 2-regular, nice ($|V| = 4 \neq 2$), $M_{C_4} = \lceil 4^{1/2} \rceil = 2$. Under $e_1 = \{0,1\} \prec e_2 = \{1,2\} \prec e_3 = \{3,0\} \prec e_4 = \{2,3\}$, $c(0)=(w_1,w_3)$ and $c(1)=(w_1,w_2)$ share first coordinate $w_1$, forcing $c(2)=(w_2,w_4)$ and $c(3)=(w_3,w_4)$ to share first coordinate $3-w_1$ in any surjective $2$-weighting onto $\{1,2\}^2$, hence $w_2=w_3$ and $c(0)=c(1)$, contradiction. Exhaustive check over all $4! = 24$ orderings independently confirms: exactly $8/24$ orderings fail at $k=2$ (precisely those whose last edge is opposite the first edge), $16/24$ succeed at $k=2$ ($\mathrm{s}^e_{\sigma^*}(C_4)=2$), and $24/24$ succeed at $k=3$ ($\mathrm{s}^e_\sigma(C_4)=3 > 2 = M_{C_4}$). Identical lists $L_e=\{1,2\}$ immediately give $\mathrm{ls}^e_\sigma(C_4) \ge \mathrm{s}^e_\sigma(C_4) = 3 > 2 = M_{C_4}$. Both Conjectures 3 and 4 are disproved.
- **Additional counterexamples (`bowtie`, $P_3 \cup K_3$):** Both proofs verified line-by-line and confirmed exhaustively over all $64$ and $32$ edge $2$-weightings (and valid $3$-weightings exist for both).

---

## 4. Verbatim Verification Outputs (Pass 2)

### File Hygiene & `__pycache__`
- Line counts: `TARGET.md` (`41`), `COUNTEREXAMPLE.md` (`57`), `verify.py` (`180`).
- `find targets/seamone-dmtcs635-seq-irreg-conj3 -name '__pycache__'` → empty.
- External AST & hygiene checks: `AST_HITS: count=0 hits=[]`, `HYGIENE TARGET.md: count=0`, `HYGIENE COUNTEREXAMPLE.md: count=0`, `HYGIENE verify.py: count=0`.

### Target `verify.py`
Command: `.venv/bin/python -B -W error -u targets/seamone-dmtcs635-seq-irreg-conj3/verify.py` (exit code `0`, `0.02s`):
```text
PASS C_4 bad order [(0, 1), (1, 2), (3, 0), (2, 3)]: nice, degs=[2, 2, 2, 2], M_G=2, all 16 2-weightings collide
PASS C_4 all 24 orderings: fail_k2=8, ok_k2=16, ok_k3=24
  s^e_sigma*(C_4) = 2 via order=((0, 1), (1, 2), (2, 3), (3, 0)), w=(1, 2, 2, 1), seqs=[(1, 1), (1, 2), (2, 2), (2, 1)]
  s^e_sigma(C_4)  = 3; on bad order w=(1, 1, 2, 3), seqs=[(1, 2), (1, 1), (1, 3), (2, 3)]
PASS bowtie bad order [(0, 1), (1, 2), (0, 2), (2, 3), (2, 4), (3, 4)]: nice, degs=[2, 2, 4, 2, 2], M_G=2, all 64 2-weightings collide
PASS P_3 u K_3 bad order [(0, 1), (1, 2), (3, 4), (4, 5), (3, 5)]: nice, degs=[1, 2, 1, 2, 2, 2], M_G=2, all 32 2-weightings collide
AST_SELF_AUDIT=PASS
ALL CHECKS PASSED: Conjecture 3 (s^e_sigma(G) = M_G) and Conjecture 4 (ls^e_sigma(G) = M_G) are DISPROVED.
```

### Independent Clean-Room Verifier (`/tmp/audit_seamone.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit_seamone.py` (exit code `0`, `0.02s`):
```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE COUNTEREXAMPLE.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] C_4: M_G=2, fail_k2=8/24 (exact opp-last characterization), ok_k2=16/24, ok_k3=24/24
[INDEP PASS] bowtie: M_G=2, deg_counts={2: 4, 4: 1}, k=2 fails exhaustively (64), k=3 ok (e.g. (1, 1, 2, 1, 2, 3))
[INDEP PASS] P_3 u K_3: M_G=2, deg_counts={1: 2, 2: 4}, k=2 fails exhaustively (32), k=3 ok (e.g. (1, 2, 1, 3, 1))
INDEP_SEAMONE_COMPLETE
```
