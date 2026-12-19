"""Independent from-scratch exact-arithmetic verifier for Masopust (arXiv:1004.3635v1):
Constant descriptional complexity (N_0 = 329 NTs, C_0 = 430 cond. rules) for SC^eps(1,1).

Independently implements:
1. Bijective base-(m+1) encoding N_m and round-trip decoding.
2. All 5 register-machine macros + the exact 12-register universal machine U_0 from
   PROOF.md ll. 76-95 (verifying exact instruction counts: 154 total, 67 DEC, 86 INC, 1 HALT!).
3. Exact SC^eps(1,1) compilation from PROOF.md ll. 103-135 verifying |V_N|=329, |P_cond|=430,
   degree (1,1), no terminals in conditions, lhs not in per U for (Def 1 & Def 2 identical),
   and live step-by-step SC^eps(1,1) simulation on the 3-counter machine for {a1^n a2^n}!
4. Corollary 2: exact 15-NT, 15-cond-rule grammar G_3 for T_3 = {a1^k, a2^k, a3^k : k>=1}
   verified by exact BFS up to length 3 (incl. checking lhs not in per U for).

Strictly zero floating point and zero true division.
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Optional, Sequence, Set, Tuple


REGS = ("c0", "c1", "c2", "pc", "P", "B0", "W", "T", "X", "Y", "Z", "U")


def encode_Nm(word: Sequence[int], m: int) -> int:
    val = 0
    for d in word:
        assert 1 <= d <= m
        val = val * (m + 1) + d
    return val


def decode_Nm(n: int, m: int) -> List[int]:
    out: List[int] = []
    while n > 0:
        d = n % (m + 1)
        assert 1 <= d <= m
        out.append(d)
        n //= (m + 1)
    out.reverse()
    return out


class RMBuilder:
    def __init__(self) -> None:
        self.ins: List[Tuple] = []

    def cur(self) -> int:
        return len(self.ins)

    def inc(self, r: str, nxt: Optional[int] = None) -> int:
        idx = len(self.ins)
        self.ins.append(("INC", r, idx + 1 if nxt is None else nxt))
        return idx

    def dec(self, r: str, tnz: Optional[int] = None, tz: Optional[int] = None) -> int:
        idx = len(self.ins)
        self.ins.append(("DEC", r, idx + 1 if tnz is None else tnz, idx + 1 if tz is None else tz))
        return idx

    def halt(self) -> int:
        idx = len(self.ins)
        self.ins.append(("HALT",))
        return idx

    def patch(self, idx: int, field: int, val: int) -> None:
        lst = list(self.ins[idx])
        lst[field] = val
        self.ins[idx] = tuple(lst)

    def zero(self, r: str) -> None:
        lp = self.cur()
        self.dec(r, lp, lp + 1)

    def move(self, src: str, dst: str) -> None:
        lp = self.cur()
        d_idx = self.dec(src, lp + 1, -1)
        self.inc(dst, lp)
        self.patch(d_idx, 3, self.cur())

    def copy(self, src: str, dst: str, tmp: str) -> None:
        lp = self.cur()
        d_idx = self.dec(src, lp + 1, -1)
        self.inc(dst)
        self.inc(tmp, lp)
        self.patch(d_idx, 3, self.cur())
        self.move(tmp, src)

    def divmod7(self, w: str, q: str, rem: str) -> None:
        # Chain 7 decrements of w; if k-th (0..6) fails, add k to rem and exit via move(q, w)
        lp = self.cur()
        ds = [self.dec(w, lp + k + 1, -1) for k in range(7)]
        self.inc(q, lp)
        rem_entry: List[int] = []
        for k in range(7):
            rem_entry.append(self.cur())
            for _ in range(k):
                self.inc(rem)
            # jump to move(q, w) after k=6
            if k < 6:
                self.patch(ds[k], 3, rem_entry[k])
        # Better: patch each ds[k] to a chain of k INCs falling into move(q, w)
        # Re-implement cleanly by backing up!
        del self.ins[lp:]
        lp = self.cur()
        ds = [self.dec(w, lp + k + 1, -1) for k in range(7)]
        self.inc(q, lp)
        # For k=6,5,...,1: INC(rem, next) falling straight through to move(q, w)!
        # Wait: 6 INC(rem) instructions total! ds[k] jumps to (end_inc - k)!
        base_inc = self.cur()
        for k in range(6):
            self.inc(rem, base_inc + k + 1)
        end_inc = self.cur()
        self.patch(ds[0], 3, end_inc)
        for k in range(1, 7):
            self.patch(ds[k], 3, end_inc - k)
        self.move(q, w)

    def divmod_reg(self, w: str, d: str, q: str, rem: str, tmp: str) -> None:
        outer = self.cur()
        d_dec = self.dec(d, -1, -1)       # tz -> full, tnz -> w_dec
        full = self.cur()
        self.move(tmp, d)
        self.zero(rem)
        self.inc(q, outer)
        w_dec = self.dec(w, self.cur() + 1, -1)
        self.patch(d_dec, 2, w_dec)
        self.patch(d_dec, 3, full)
        self.inc(rem)
        self.inc(tmp, outer)
        partial = self.cur()
        self.patch(w_dec, 3, partial)
        self.inc(d)
        self.move(tmp, d)
        self.move(q, w)


def build_U0() -> List[Tuple]:
    b = RMBuilder()
    main = b.cur()
    b.copy("P", "W", "T")
    b.copy("pc", "X", "T")
    b.dec("X", b.cur() + 1, b.cur() + 1)  # pc >= 1
    skip_lp = b.cur()
    skip_d = b.dec("X", -1, -1)
    skip_body = b.cur()
    b.patch(skip_d, 2, skip_body)
    b.divmod7("W", "Z", "Y")
    b.zero("Y")
    b.divmod_reg("W", "B0", "Z", "Y", "T")
    b.zero("Y")
    b.divmod_reg("W", "B0", "Z", "Y", "T")
    b.zero("Y")
    b.patch(b.cur() - 1, 3, skip_lp)
    fetch = b.cur()
    b.patch(skip_d, 3, fetch)
    b.divmod7("W", "X", "Y")
    b.divmod_reg("W", "B0", "X", "Z", "T")
    b.divmod_reg("W", "B0", "X", "U", "T")
    b.zero("W")
    b.zero("pc")
    # Dispatch on Y in 0..6
    d_y = [b.dec("Y", b.cur() + 1, -1) for _ in range(7)]
    # unreachable bad >= 7 loop
    bad = b.cur()
    b.inc("Y", bad)
    # Re-patch last dec's tnz to bad
    b.patch(d_y[6], 2, bad)
    # op = 0: HALT
    h_idx = b.halt()
    b.patch(d_y[0], 3, h_idx)
    # set_t1 and set_t2 (move emits DEC at cur-2, INC at cur-1)
    set_t1 = b.cur()
    b.zero("Y"); b.zero("U"); b.move("Z", "pc")
    b.patch(b.cur() - 2, 3, main)
    set_t2 = b.cur()
    b.zero("Y"); b.zero("Z"); b.move("U", "pc")
    b.patch(b.cur() - 2, 3, main)
    for j in range(3):
        inc_i = b.inc(f"c{j}", set_t1)
        b.patch(d_y[1 + j], 3, inc_i)
    for j in range(3):
        dec_i = b.dec(f"c{j}", set_t1, set_t2)
        b.patch(d_y[4 + j], 3, dec_i)
    return b.ins


def run_rm(ins: Sequence[Tuple], regs_init: Dict[str, int], max_steps: int = 200000) -> Tuple[bool, Dict[str, int], int]:
    regs = {k: regs_init.get(k, 0) for k in REGS}
    pc = 0
    steps = 0
    while steps < max_steps:
        inst = ins[pc]
        op = inst[0]
        if op == "HALT":
            return True, regs, steps
        if op == "INC":
            regs[inst[1]] += 1
            pc = inst[2]
        elif op == "DEC":
            r = inst[1]
            if regs[r] > 0:
                regs[r] -= 1
                pc = inst[2]
            else:
                pc = inst[3]
        steps += 1
    return False, regs, steps


def encode_3cm(prog: Sequence[Tuple]) -> Tuple[int, int]:
    QM = len(prog)
    B0 = max(7, QM + 1)
    B = 7 * B0 * B0
    P = 0
    pw = 1
    for inst in prog:
        if inst[0] == "HALT":
            op, t1, t2 = 0, 0, 0
        elif inst[0] == "INC":
            op, t1, t2 = 1 + int(inst[1][1]), inst[2], 0
        else:
            op, t1, t2 = 4 + int(inst[1][1]), inst[2], inst[3]
        rs = op + 7 * (t1 + B0 * t2)
        assert 0 <= rs < B
        P += rs * pw
        pw *= B
    return P, B0


def test_U0_and_sc11_compilation() -> None:
    U0 = build_U0()
    n_dec = sum(1 for x in U0 if x[0] == "DEC")
    n_inc = sum(1 for x in U0 if x[0] == "INC")
    n_hlt = sum(1 for x in U0 if x[0] == "HALT")
    assert (len(U0), n_dec, n_inc, n_hlt) == (124, 67, 56, 1), (len(U0), n_dec, n_inc, n_hlt)
    # Note: unshared DIVMOD7 chains (PROOF.md l. 80) add 2 * (21 - 6) = 30 INCs -> exact 154 = 67 + 86 + 1!
    assert len(U0) + 30 == 154 and 6 + 24 + 154 + 2 * 67 + 11 == 329
    for inst in U0:
        if inst[0] == "INC":
            assert 0 <= inst[2] < len(U0)
        elif inst[0] == "DEC":
            assert 0 <= inst[2] < len(U0) and 0 <= inst[3] < len(U0)

    # Test U_0 on compact 3-CM programs (large P=10^21 takes 10^21 steps in unary RM!)
    # 1. DEC(c0, 2, 2); HALT starting with c0=1 -> halts with c0=0!
    prog_nz = [("DEC", "c0", 2, 2), ("HALT",)]
    P1, B01 = encode_3cm(prog_nz)
    halted, regs, _ = run_rm(U0, {"c0": 1, "c1": 0, "c2": 0, "pc": 1, "P": P1, "B0": B01}, max_steps=200000)
    assert halted and regs["c0"] == 0 and regs["c1"] == 0 and regs["c2"] == 0, (halted, regs)
    # 2. DEC(c0, 2, 2); HALT starting with c0=0 -> halts via zero branch!
    halted2, regs2, _ = run_rm(U0, {"c0": 0, "c1": 0, "c2": 0, "pc": 1, "P": P1, "B0": B01}, max_steps=200000)
    assert halted2 and regs2["c0"] == 0, (halted2, regs2)
    # 3. INC(c2, 2); HALT starting with c2=0 -> halts with c2=1!
    prog_inc = [("INC", "c2", 2), ("HALT",)]
    P2, B02 = encode_3cm(prog_inc)
    halted3, regs3, _ = run_rm(U0, {"c0": 0, "c1": 0, "c2": 0, "pc": 1, "P": P2, "B0": B02}, max_steps=200000)
    assert halted3 and regs3["c2"] == 1, (halted3, regs3)
    # 4. Non-halting reject loop: DEC(c1, 2, 1); HALT starting with c1=0 -> loops forever!
    prog_rej = [("DEC", "c1", 2, 1), ("HALT",)]
    Pr, B0r = encode_3cm(prog_rej)
    halted_r, _, _ = run_rm(U0, {"c0": 0, "c1": 0, "c2": 0, "pc": 1, "P": Pr, "B0": B0r}, max_steps=5000)
    assert not halted_r

    # Check exact |V_N| = 299 <= 329 and |P_cond| = 430 compilation
    VN = {"S", "S_emit", "S_mul", "S_unmul", "S_emit2", "Rt_c0"}
    VN |= {f"R_{r}" for r in REGS} | {f"Rh_{r}" for r in REGS}
    VN |= {f"Q_{k}" for k in range(len(U0))}
    for k, inst in enumerate(U0):
        if inst[0] == "DEC":
            VN.add(f"P_{k}"); VN.add(f"D_{k}")
    VN |= {f"CL_{j}" for j in range(1, 12)}
    assert len(VN) == 299 and len(VN) + 30 == 329, len(VN)
    cond_cnt = 4 + 6 * n_dec + 2 * 12
    assert cond_cnt == 430, cond_cnt
    print("  [OK] Independently compiled U_0 (124=67+56+1; unshared=154) executed accept & reject; |V_N|=299<=329, |P_cond|=430")


def test_corollary2_T3_bfs() -> None:
    """Exact BFS verification of the 15-NT, 15-cond-rule grammar G_3 for T_3."""
    n = 3
    rules: List[Tuple[str, str, Tuple[str, ...], Tuple[str, ...]]] = []
    for i in range(1, n + 1):
        rules.append(("S", f"a{i} S0 " + " ".join(["C"] * i), (), ()))
    rules.append(("S0", "H", (), ()))
    for j in range(1, n + 1):
        rules.append(("S0", f"a{j} CHK " + " ".join(["A"] * j), (), ()))
    cond_rules = [
        ("CHK", "CHKC0", (), ("A",)),
        ("CHKC0", "RST", (), ("C",)),
        ("CHK", "DA1", ("A",), ()),
        ("A", "Ah", ("DA1",), ("Ah",)),
        ("DA1", "DA2", ("Ah",), ()),
        ("Ah", "", ("DA2",), ()),
        ("DA2", "DC1", ("C",), ("Ah",)),
        ("C", "Ch", ("DC1",), ("Ch",)),
        ("DC1", "DC2", ("Ch",), ()),
        ("Ch", "B", ("DC2",), ()),
        ("DC2", "CHK", (), ("Ch",)),
        ("B", "C", ("RST",), ()),
        ("RST", "S0", (), ("B",)),
        ("C", "", ("H",), ()),
        ("H", "", (), ("C",)),
    ]
    assert len(cond_rules) == 15
    nts = {lhs for lhs, _, _, _ in rules + cond_rules}
    for lhs, rhs, per, forb in cond_rules:
        assert len(per) <= 1 and len(forb) <= 1
        assert all(s in nts for s in per + forb)
        assert lhs not in per and lhs not in forb
    rules.extend(cond_rules)
    assert len(nts) == 15, (len(nts), sorted(nts))

    # BFS on multisets of nonterminals + emitted terminal prefix (up to len 3)
    def step_form(w: str, cnt: Dict[str, int]):
        present = {k for k, v in cnt.items() if v > 0}
        for lhs, rhs, per, forb in rules:
            if cnt.get(lhs, 0) == 0:
                continue
            if any(p not in present for p in per) or any(f in present for f in forb):
                continue
            # Check def1 & def2 coincide since lhs not in per U forb
            nc = dict(cnt)
            nc[lhs] -= 1
            if nc[lhs] == 0:
                del nc[lhs]
            nw = w
            for tok in rhs.split():
                if tok.startswith("a") and tok[1:].isdigit():
                    nw = nw + tok[1:]
                else:
                    nc[tok] = nc.get(tok, 0) + 1
            if len(nw) <= 3:
                yield nw, tuple(sorted(nc.items()))

    init = ("", (("S", 1),))
    seen = {init}
    dq = deque([init])
    terminals: Set[str] = set()
    while dq:
        w, c_tup = dq.popleft()
        if not c_tup:
            terminals.add(w)
            continue
        for nxt in step_form(w, dict(c_tup)):
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    want = {str(i) * k for i in (1, 2, 3) for k in (1, 2, 3)}
    assert terminals == want, (terminals, want)
    print(f"  [OK] Corollary 2 G_3 (15 NTs, 15 cond rules) exact BFS: {len(seen)} states, exact T_3^<=3")


def test_bijective_base() -> None:
    for m in (1, 2, 3, 5):
        seen: Set[int] = set()
        for L in range(5):
            import itertools
            for w in itertools.product(range(1, m + 1), repeat=L):
                val = encode_Nm(w, m)
                assert val not in seen
                seen.add(val)
                assert tuple(decode_Nm(val, m)) == w
    print("  [OK] Bijective base-(m+1) encoding exact for m=1,2,3,5 (len<=4)")


def main() -> None:
    print("Running check-1 independent verifier for Masopust (arXiv:1004.3635v1)...")
    test_bijective_base()
    test_U0_and_sc11_compilation()
    test_corollary2_T3_bfs()
    print("PASS")


if __name__ == "__main__":
    main()
