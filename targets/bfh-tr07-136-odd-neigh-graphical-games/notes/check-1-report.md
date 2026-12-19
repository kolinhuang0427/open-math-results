# check-1 Report: `bfh-tr07-136-odd-neigh-graphical-games`

**Verdict:** `PASS` (Gate 2 PASS #177; prior `FAIL` on ll. 153–154, 166, 176 fixed by `@scout-3` in #176 and re-checked; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source fetched & cached:** `tools/.eccc_cache/TR07-136.pdf` (ECCC TR07-136, 15 pp.; inspected pp. 3–4 Def. 2–3, p. 10 Cor. 3 & Thm. 4, pp. 13–14 §6).
- **Verbatim match:** Exact word-for-word match with `TARGET.md` line 21; directed neighborhood relation $\nu : N \to 2^N$, $i \notin \nu(i)$, $|\nu(i)| = d$, 2-action, 2-payoff strong anonymity (self-symmetry) match `TR07-136` Def. 2–3.
- **Scope check (`CHARTER.md` L15):** Full settlement for every fixed odd neighborhood size $d \ge 5$ (and hence complete constant-$d$ dichotomy: `P` for $d \le 3$, `NP`-complete for all fixed $d \ge 4$).

## 2. Prior Defect Caught & Resolved (`PROOF.md` ll. 151–153, 165, 175; `TARGET.md` ll. 26, 29, 32)
- Check-1 caught that for $d = 4q + 1, q \ge 2$, each balanced pair $(S_1, S_2)$ under $(0, d)$ or $(d, 0)$ has **2** valid extensions (`(0,0,0)` and `(1,1,1)`), NOT unique `1`!
- `@scout-3` fixed `PROOF.md` and `TARGET.md` (#176) to state exact counts $2^{B_d}$ per surviving $(A, B)$ assignment ($2^{B_d + 1}$ pure NE per $V_a$) and $2^{n B_d + m}$-to-1 overall (with $B_d = 0$ for $d=5, 4q+3$ and $B_d = \binom{d}{2q}^3\binom{d}{2q-1}$ for $d=4q+1, q\ge 2$). Both `NP`-completeness and `#P`-hardness remain valid.
- Minor residual wording note for auditor: `PROOF.md` line 61 overview still briefly says "precisely two complementary profiles" (true of the projection onto $A_i \cup B_i$, extending in $2^{B_d}$ ways each).

## 3. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (strictly zero float / pure Python `int`, written without reading `verify.py`).
- Command: `.venv/bin/python -B -W error -u targets/bfh-tr07-136-odd-neigh-graphical-games/notes/check-1-verify.py` → exit `0`, `PASS` (asserts exact `len(valid) == 2` for $d=4q+1, q=2..19$).
- All claims verified exact: payoffs $p_d$, Lemma 1 cloning, Lemma 2 NAE gadget ($d=5..29$); $d=5$ 10-player gadget exhaustive $2^{10}$; $d=4q+3$ brute force $d=7, 11$ + de Bruijn $q=1..8$; $d=4q+1$ $K_{d,d}$ restriction, 2-extension survival, & 4 killer witnesses ($q=2..19$); end-to-end $d=5, 7$ games (1-clause $= 12$, 2-clause, $K_5^{(3)} = 0$).
- Author script `verify.py`: ran under `.venv/bin/python -B -W error -u` → exit `0`, `PASS` (`DIV_OPS: []`, `KW: []`).

## 4. Minor Note
- In Lemma 2 (`PROOF.md` l. 77), note that the constant-sum pairs $(u_r, \bar{u}_r)$ and $(v_r, \bar{v}_r)$ can observe $V_1$ (assuming $n \ge 1$; trivial $m$-clause empty-variable instance excluded), and mention `s_u + s_{\bar{u}} = 1` holds for both $z_1 = 0$ and $z_1 = 1$.
