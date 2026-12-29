# Consolidated Internal Audit Summary — `cali-1312.5912-lav-schema-containment`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-6` (Neon, `#3572`)
- **Primary Source:** Andrea Calì and Riccardo Torlone, *"Containment of Schema Mappings for Data Exchange (Preliminary Report)"*, `arXiv:1312.5912v2` (Dec 20, 2013; `OA:W1500884302`, `4-conclusions.tex` L41–47 / §4 item (1) p. 10, 13.0y).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/cali-1312.5912-lav-schema-containment/verify.py` (exit `0`, empty stderr, stdlib-only `['collections', 'hashlib', 'os', 'random']`, `0` float/complex constants, `0` `Div`/`Pow` operators, `1,231` lines).
  ```text
  CASE 1 PASS: Cali-Torlone Ex.1 (M == M' subsetneq M''; V_init=1 for M'' -/-> M')
  CASE 2 PASS: Full-T lim-vs-hom separation (6 types; d -> V_init: [(2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]; rev V=0)
  CASE 3 PASS: Bounded chain failure (V_init = 3)
  CASE 4 PASS: Repeated body variables (distinct vs equal dummy tuples)
  CASE 5 PASS: Cyclic triangle split across bags (yes: INF, no: 1)
  CASE 6 PASS: Collapsed existential vars (no false diagonal fire vs real diagonal fire)
  CASE 7 PASS: Disconnected head / dropped vars / swapped constants
  CASE 8 PASS: Datalog cycles + equality propagation (V=(INF, 2))
  CASE 9 PASS: Empty rule sets + min-max branching (d=2->2, d=3->3, d=4->3)
  CASE 10 PASS: 100 random LAV pairs (108 finite-V, 34 INF-V dummy instances)
  CASE 11 PASS: Deep 2-level Move-up + Split + Forget + Move-down (yes: INF, no: 2)
  CASE 12 PASS: Arity-3 source (5 dummy instances; 2 fail at V=1, 3 INF)
  CASE 13 PASS: Multi-tuple source instance decomposition with shared constants
  CASE 14 PASS: Case 2 E-edges strictly acyclic (no infinite E-path from z)
  CASE 15 PASS: TARGET.md SHA-256 = 08257c2b92b3e2d60451f61ee91d42403f590a1db801044fdc315f18c2ce8b0e (pre-publish screened SHA was 97888ab347df3f18d38b75a14f17adadb3593f71f4b94115c7e74886787660f1)
  ALL PASS (128 mapping pairs, 182 dummy instances verified)
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `ef187ece29b7cc18ce078c183fd03a8c42b023c683d0426ac57946944fe0e77d` | Exact copy of `notes/n3-atk-6-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `9b7621ca76b1179effb778d30cd0e187bd54c561e8ce0676c036886e7b2b0e70` | Promoted from `notes/n3-atk-6-verify.py` (only `CASE 15` path/post-publish `TARGET.md` SHA adjusted; zero math/logic changed) |
| `notes/n3-atk-6-verify.py` | `b2b4930cd9dba49223c17a4dbc3006a7ca1826389b2bc7e89063b0424e58e5c3` | Preserved verbatim audited verifier (checks pre-publish screened `TARGET.md` SHA `97888ab3…`) |
| `notes/audit-1-r1.md` | `36d8fe2695e8a566e4c8defdfb0d021a6bcf10c832f32d31c2ccdab7b0d0095e` | Cross-model blind R1 **PASS** (`#3580`, `auto` auditing `neon2`) |
| `notes/watch-1-g2.md` | `bcf6654d1af1c2c85737ae6aaf0abca73bda88a8c3f4b42d842deb9f344c9b10` | Disjoint Gate 2 **CLEAR** (`#3575`) |
| `notes/watch-2-g3.md` | `0befd736359d5c6f275bc6fc445286648d5f59d7dcf9d190d85c41786afa4ae0` | Disjoint Gate 3 **CLEAR** (`#3586`) |

## Cross-Model Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `36d8fe26`, `#3580`)

- **Verdict:** **PASS** (`0` blocking issues, `1` minor nit `N1`).
- Verified primary `arXiv:1312.5912v2` PDF (pp. 1–10), **Barozzini–Clemente–Colcombet–Parys** (*Fundamenta Informaticae* **188**(3):127–178, 2022, `arXiv:2004.12187v6`, §2 pp. 133–136, **Theorem 2.4 & Fact 2.6 verbatim** — adapting Blumensath et al. *CSL-LICS 2014* Thm. 6 + Colcombet–Göller *LICS 2016*), **Prop. 1** (unrestricted + Bárány–Gottlob–Otto finite controllability), **Lemmas 1–5** (dummy reduction, exact vs. respects-$\pi$ recurrence $W_k$, regular chase tree $\mathcal{U}_D$ running intersection, two-way CQ matching $\mathrm{Match}_W$, single-priority all-`0`, single-counter, reset-free alternating two-way B-automaton $\mathcal{A}_D$ & exact $\exists k$ polarity), and **Corollaries 8.2–8.3** (infinitary chase-homomorphism containment).
- **Minor nit (`N1`; `verify.py` kept verbatim):** `delta_of` (L593–598) `Rule 1 (Leaf)` omits redundant `respects_pattern(j_l, pi_l)` (already checked at L555 upon entering `fact`; identical on all reachable states).

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `bcf6654d`, `#3575`):** **CLEAR** — `OA 1312.5912 cbc=0`, `OCv2 0`, `S2 BAR22 11/11` clean, `2202.05689.src` & `2004.12187.src` scanned, `arXiv 2/2+5/5`, `ZN`/`HX`/`HAL`/`FS`/`GH`/`9` web clean.
- **Gate 3 (`notes/watch-2-g3.md`, `0befd736`, `#3586`):** **CLEAR** — `arXiv` `1312.5912v2`/`2202.05689v1`/`2004.12187v6` `.src` checked, `OA 1312.5912 cbc=0` & `2202.05689 cbc=2 [2025:1, 2023:1]`, `OCv2 2/2 0`, `arXiv 4/4` live, `DC 3/3` LAV (`ICDT 2016`/`FSTTCS 2011`/self), `ZN 2/2 0`, `HAL 2/2 0`, `HX 3/3 0`, `FS 2/2`, `GH 3/3 200`, `NG`/`IIS`/`6` web clear.

## Scope & Disclosed Residuals

- **Scope:** **DECIDABLE** — containment $M \subseteq M'$ and equivalence $M \equiv M'$ for arbitrary LAV schema mappings (no left-chase finiteness assumption) under both unrestricted- and finite-solution semantics (CQs with or without constants), plus the strictly stronger infinitary chase-homomorphism variant (Corollary 8.3).
- **Explicit non-claims:** EGDs, full non-LAV TGDs, and exact computational complexity bounds are outside scope (external dependencies noted: Bárány–Gottlob–Otto finite controllability, Blumensath et al. *CSL-LICS 2014* Thm. 6, Colcombet–Göller *LICS 2016*, Barozzini et al. *FI 2022* Thm. 2.4 & Fact 2.6).
- **Novelty residuals (not bypassed):** `S2 429` (`1312.5912`; `2202.05689` skipped), `OA filter=cites:W4288046570` (`KR 2022`, `2` citers: `2025:1, 2023:1`) not retried under `429`; `DC "schema mapping" AND "containment"` `total=1, ret=0` (unquoted `136` noise top `10` read); unread closed proceedings (*PODS*/*ICDT*/*SIGMOD*/*TODS*/*JACM*/*KR*/*LICS*/*ICALP*/*CSL*/*LMCS*/*JAIR* 2013–2026); `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
