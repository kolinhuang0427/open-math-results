"""Independent zero-float verifier for Fremont (2012/2013) & Jaax-Kiefer (2019/2020)
PSPACE-completeness of stateless AffineReach_Z, AffineReach_N, and UT[A_22=1]
vector reachability in targets/fremont-1304.2639-affine-reach-z/PROOF.md.

Written strictly from primary sources (1304.2639v1, 1905.05114v3) and PROOF.md
without reading the author's verify.py or scratch notes. Zero floats, zero '/'.
"""

from __future__ import annotations

import ast
from collections import deque
from itertools import product
import random
import sys
from typing import Dict, List, Set, Tuple


# ---------------------------------------------------------------------------
# Lemma 1: Head-encoded clean-up LBA
# ---------------------------------------------------------------------------

def lba_to_m1(
    q0_states: int,
    sigma: int,
    L0: int,
    delta0: Dict[Tuple[int, int], Tuple[int, int, int]],
    q_init: int,
    q_acc: int,
    word: Tuple[int, ...],
):
    assert L0 >= 1 and len(word) == L0 and sigma >= 2
    L = max(L0, 2)
    w_pad = word + (0,) * (L - L0)

    q_id: Dict[Tuple, int] = {}
    def get_id(tag: Tuple) -> int:
        if tag not in q_id:
            q_id[tag] = len(q_id)
        return q_id[tag]

    for q in range(q0_states):
        if q == q_acc:
            continue
        for h in range(L0):
            get_id(("sim", q, h))
    for h in range(L):
        get_id(("right", h))
    for h in range(L):
        get_id(("wipe", h))
    s_acc = get_id(("acc",))
    s_init = get_id(("right", 0) if q_init == q_acc else ("sim", q_init, 0))
    assert s_init != s_acc

    delta1: Dict[Tuple[int, int], Tuple[int, int, int]] = {}
    for (q, sym), (qp, symp, mu) in delta0.items():
        if q == q_acc:
            continue
        for h in range(L0):
            hp = h + mu
            if 0 <= hp < L0:
                src = get_id(("sim", q, h))
                dst = get_id(("right", hp) if qp == q_acc else ("sim", qp, hp))
                delta1[(src, sym)] = (dst, symp, mu)
    for h in range(L):
        for sym in range(sigma):
            if h < L - 1:
                delta1[(get_id(("right", h)), sym)] = (get_id(("right", h + 1)), sym, 1)
            else:
                delta1[(get_id(("right", h)), sym)] = (get_id(("wipe", L - 1)), sym, 0)
    for h in range(L):
        for sym in range(sigma):
            if h > 0:
                delta1[(get_id(("wipe", h)), sym)] = (get_id(("wipe", h - 1)), 0, -1)
            else:
                delta1[(get_id(("wipe", 0)), sym)] = (s_acc, 0, 0)

    assert len(q_id) <= (q0_states + 2) * L + 1
    return len(q_id), sigma, L, delta1, s_init, s_acc, w_pad


def sim_lba_accepts(delta0, L0, q_init, q_acc, word, max_steps=2000) -> bool:
    tape = list(word)
    q, h = q_init, 0
    seen = set()
    for _ in range(max_steps):
        if q == q_acc:
            return True
        cfg = (q, h, tuple(tape))
        if cfg in seen:
            return False
        seen.add(cfg)
        key = (q, tape[h])
        if key not in delta0:
            return False
        qp, sp, mu = delta0[key]
        nh = h + mu
        if not (0 <= nh < L0):
            return False
        tape[h] = sp
        q, h = qp, nh
    raise AssertionError("LBA exceeded step cap")


# ---------------------------------------------------------------------------
# Lemma 2: Head-encoded LBA -> 1-way CSA
# ---------------------------------------------------------------------------

def m1_to_csa(q1_n: int, sigma: int, L: int, delta1, s_init: int, s_acc: int):
    assert L >= 2
    def cid(p: int, r: int) -> int:
        return p * L + r

    m = q1_n * L
    edges: List[Tuple[int, int, int, int]] = []  # (q, sym, q', sym')
    for (p, sym), (pp, symp, mu) in delta1.items():
        if mu == 1:
            r_dst = 0
        elif mu == 0:
            r_dst = L - 1
        else:
            assert mu == -1
            r_dst = L - 2
        edges.append((cid(p, 0), sym, cid(pp, r_dst), symp))
    for p in range(q1_n):
        for r in range(1, L):
            for tau in range(sigma):
                edges.append((cid(p, r), tau, cid(p, r - 1), tau))
    assert len(edges) <= m * sigma
    assert cid(s_init, 0) != cid(s_acc, 0)
    assert all(q != cid(s_acc, 0) for q, _, _, _ in edges)
    return m, sigma, L, edges, cid(s_init, 0), cid(s_acc, 0)


def sim_csa_reaches(m, sigma, L, edges, s_init, s_acc, w_init, max_steps=50000) -> bool:
    adj: Dict[Tuple[int, int], List[Tuple[int, int]]] = {}
    for q, sym, qp, symp in edges:
        adj.setdefault((q, sym), []).append((qp, symp))
    start = (s_init, tuple(w_init))
    target = (s_acc, (0,) * L)
    seen = {start}
    dq = deque([start])
    while dq:
        q, buf = dq.popleft()
        if (q, buf) == target:
            return True
        for qp, symp in adj.get((q, buf[0]), ()):
            nxt = (qp, buf[1:] + (symp,))
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
        if len(seen) > max_steps:
            raise AssertionError("CSA BFS exceeded cap")
    return False


# ---------------------------------------------------------------------------
# Lemma 3: Uniform-slope band-escape affine encoding + Step 6 bit emission
# ---------------------------------------------------------------------------

def bin_k(val: int, k: int) -> str:
    assert 0 <= val < (1 << k)
    return format(val, f"0{k}b")


def encode_csa(m: int, s: int, L: int, edges: List[Tuple[int, int, int, int]], s_init: int, s_acc: int, w_init: Tuple[int, ...]):
    assert m >= 2 and s >= 2 and L >= 2 and s_init != s_acc
    D = m + 2
    target_val = (s + 1) * D
    k = (target_val - 1).bit_length()
    a = 1 << k
    assert a >= target_val and a < 2 * target_val and a >= 16
    W = 1 << (k * L)

    def c(sym: int) -> int:
        return D * sym

    def enc(q: int, buf: Tuple[int, ...]) -> int:
        val = q * W
        for j, d in enumerate(buf):
            # buf[0] is top d_{L-1}, buf[L-1] is bottom d_0
            val += c(d) * (1 << (k * (L - 1 - j)))
        return val

    x = enc(s_init, w_init)
    y = enc(s_acc, (0,) * L)
    assert x != y and 0 <= x < m * W and 0 <= y < m * W

    # Verify Step 6 streaming binary emission for x and y
    x_bits = format(s_init, "b") + "".join(bin_k(c(sym), k) for sym in w_init)
    assert int(x_bits, 2) == x
    y_bits = format(s_acc, "b") + ("0" * (k * L))
    assert int(y_bits, 2) == y

    F: List[Tuple[int, int]] = []
    for q, sym, qp, symp in edges:
        Ae = q * a + c(sym) - qp
        be = -Ae * W + c(symp)
        # Verify Step 6 streaming binary emission for b_e
        cs = c(symp)
        if Ae == 0:
            bs = format(cs, "b") if cs > 0 else "0"
        elif Ae < 0:
            bs = format(-Ae, "b") + ("0" * (k * (L - 1))) + bin_k(cs, k)
        elif cs == 0:
            bs = "-" + format(Ae, "b") + ("0" * (k * L))
        else:
            pref = "" if Ae == 1 else format(Ae - 1, "b")
            bs = "-" + pref + ("1" * (k * (L - 1))) + bin_k(a - cs, k)
        assert int(bs, 2) == be, f"b_e streaming mismatch: {int(bs, 2)} != {be}"
        assert -((m - 1) * a + (s - 1) * D) * W <= be < m * W
        # Trap invariance on exact boundary points -W and (m+1)*W
        assert a * (-W) + be < -W
        assert a * ((m + 1) * W) + be > (m + 1) * W
        F.append((a, be))

    return a, W, D, enc, x, y, F


def exact_affine_reach(x: int, y: int, F: List[Tuple[int, int]], nonneg: bool) -> Tuple[bool, bool]:
    """Exact BFS inside Fremont's [-R, R] preimage bound for |a_i| >= 2.
    Returns (monoid_reachable, semigroup_reachable).
    """
    max_b = max(abs(b) for _, b in F)
    R = max(1 + max_b, abs(y))
    lo = 0 if nonneg else -R
    hi = R
    seen_pos: Set[int] = set()
    dq: deque = deque()
    for a, b in F:
        z1 = a * x + b
        if lo <= z1 <= hi and z1 not in seen_pos:
            seen_pos.add(z1)
            dq.append(z1)
    while dq:
        z = dq.popleft()
        if z == y:
            return True, True
        for a, b in F:
            nz = a * z + b
            if lo <= nz <= hi and nz not in seen_pos:
                seen_pos.add(nz)
                dq.append(nz)
    return (x == y), False


def mat2_mul(A, B):
    return (
        A[0] * B[0] + A[1] * B[2],
        A[0] * B[1] + A[1] * B[3],
        A[2] * B[0] + A[3] * B[2],
        A[2] * B[1] + A[3] * B[3],
    )


def check_all_mismatches_small() -> None:
    """Exhaustively test all (gamma, e) pairs for m=2, s=2, L=2 (16 configs x 16 edges)."""
    m, s, L = 2, 2, 2
    edges = [(q, sym, qp, symp) for q in range(m) for sym in range(s) for qp in range(m) for symp in range(s)]
    a, W, D, enc, _, _, F = encode_csa(m, s, L, edges, 0, 1, (0, 0))
    for q2 in range(m):
        for buf in product(range(s), repeat=L):
            z = enc(q2, buf)
            for (q, sym, qp, symp), (ae, be) in zip(edges, F):
                nz = ae * z + be
                if q2 == q and buf[0] == sym:
                    assert nz == enc(qp, buf[1:] + (symp,))
                    assert 0 <= nz < m * W
                else:
                    assert nz <= -W or nz >= (m + 1) * W, f"escape failed: {nz}"
                    # Check exact direction from Step 4!
                    if (q2 > q) or (q2 == q and buf[0] > sym):
                        assert nz >= (m + 1) * W
                    else:
                        assert nz <= -W


def check_binary_counter_lba() -> None:
    """4-cell binary counter LBA exercising all 3 head moves {-1, 0, +1} (YES and NO)."""
    # States: 0=scan_right_to_end, 1=inc_left, 2=stay_accept_check, 3=acc
    # Increments 4-bit binary number from LSB (cell 3) to MSB (cell 0); accepts if all 1s overflow!
    delta0 = {
        (0, 0): (0, 0, 1),
        (0, 1): (0, 1, 1),
        (0, 2): (1, 2, -1),  # hit sentinel '2'? use sigma=3 with 2 as end marker!
    }
    # Better: L0=4, sigma=3 (0, 1, 2=sentinel at cell 3). Start word (0,0,0,2) -> NO; (1,0,1,2) -> NO; (1,1,1,2) -> YES?
    # Move 0..2 right until 2, stay/left incrementing:
    delta0 = {
        (0, 0): (0, 0, 1),
        (0, 1): (0, 1, 1),
        (0, 2): (1, 2, -1),  # back to cell 2
        (1, 0): (2, 1, 0),   # stay (mu=0)! flips 0->1 and transitions to state 2 (checks cell 0)
        (1, 1): (1, 0, -1),  # carry left (mu=-1)
        (2, 1): (2, 1, -1),
        (2, 0): (3, 0, 0),   # reach acc if hit 0? Test exact YES (0,1,1,2) -> flip to (1,0,0) then hit 1 -> wait:
    }
    # Cleaner: accept iff input starts with 1, has a 0 at cell 1, and 1 at cell 2 (tests +1, 0, -1):
    # State 0 at cell 0: read 1 -> (1, 0, +1)
    # State 1 at cell 1: read 0 -> (2, 1, 0) [STAY!]
    # State 2 at cell 1: read 1 -> (3, 1, +1)
    # State 3 at cell 2: read 1 -> (4, 0, -1) [LEFT!]
    # State 4 at cell 1: read 1 -> (acc, 0, 0)
    delta0 = {
        (0, 1): (1, 0, 1),
        (1, 0): (2, 1, 0),
        (2, 1): (3, 1, 1),
        (3, 1): (4, 0, -1),
        (4, 1): (5, 0, 0),
    }
    for word, exp in (((1, 0, 1, 0), True), ((1, 0, 0, 0), False), ((0, 0, 1, 0), False)):
        assert sim_lba_accepts(delta0, 4, 0, 5, word) == exp
        q1_n, s, L, d1, si1, sa1, wp = lba_to_m1(6, 2, 4, delta0, 0, 5, word)
        m, s, L, edges, si, sa = m1_to_csa(q1_n, s, L, d1, si1, sa1)
        assert sim_csa_reaches(m, s, L, edges, si, sa, wp) == exp
        a, W, D, enc, x, y, F = encode_csa(m, s, L, edges, si, sa, wp)
        # Check Corollary 1 matrix embedding on the matching path (if YES)
        rz = exact_affine_reach(x, y, F, False)
        rn = exact_affine_reach(x, y, F, True)
        assert rz == (exp, exp) and rn == (exp, exp)
        if exp:
            # Verify explicit matrix product M = [[a, b], [0, 1]] hits [y, 1]
            # Trace CSA run and multiply matrices
            adj = {(q, sym): (qp, symp, idx) for idx, (q, sym, qp, symp) in enumerate(edges)}
            q, buf = si, wp
            M = (1, 0, 0, 1)
            while (q, buf) != (sa, (0,) * L):
                qp, symp, ei = adj[(q, buf[0])]
                ae, be = F[ei]
                M = mat2_mul((ae, be, 0, 1), M)
                assert M[3] == 1
                q, buf = qp, buf[1:] + (symp,)
            assert M[0] * x + M[1] == y


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)
    check_all_mismatches_small()
    check_binary_counter_lba()

    # Edge cases: L0=1 (q_init==q_acc and q_init!=q_acc) and L0=2 (L-2==0)
    for q_init, q_acc, d0, w, exp in (
        (0, 0, {}, (1,), True),
        (0, 1, {(0, 1): (1, 0, 0)}, (1,), True),
        (0, 1, {(0, 0): (1, 0, 0)}, (1,), False),
        (0, 1, {(0, 1): (0, 0, 1), (0, 0): (1, 1, -1)}, (1, 0), True),
        (0, 1, {(0, 1): (0, 0, 1), (0, 0): (1, 1, -1)}, (0, 1), False),
    ):
        assert sim_lba_accepts(d0, len(w), q_init, q_acc, w) == exp
        q1_n, s, L, d1, si1, sa1, wp = lba_to_m1(2, 2, len(w), d0, q_init, q_acc, w)
        m, s, L, edges, si, sa = m1_to_csa(q1_n, s, L, d1, si1, sa1)
        assert sim_csa_reaches(m, s, L, edges, si, sa, wp) == exp
        _, _, _, _, x, y, F = encode_csa(m, s, L, edges, si, sa, wp)
        assert exact_affine_reach(x, y, F, False) == (exp, exp)
        assert exact_affine_reach(x, y, F, True) == (exp, exp)

    # 30 random small LBAs (exact BFS over Z and N!)
    rng = random.Random(13042639)
    yes_cnt = 0
    no_cnt = 0
    for _ in range(30):
        q0 = rng.randint(2, 3)
        L0 = rng.randint(1, 2)
        d0 = {}
        for q in range(q0 - 1):
            for sym in (0, 1):
                if rng.randrange(10) < 8:
                    d0[(q, sym)] = (rng.randrange(q0), rng.randrange(2), rng.choice((-1, 0, 1)))
        w = tuple(rng.randrange(2) for _ in range(L0))
        exp = sim_lba_accepts(d0, L0, 0, q0 - 1, w)
        q1_n, s, L, d1, si1, sa1, wp = lba_to_m1(q0, 2, L0, d0, 0, q0 - 1, w)
        m, s, L, edges, si, sa = m1_to_csa(q1_n, s, L, d1, si1, sa1)
        assert sim_csa_reaches(m, s, L, edges, si, sa, wp) == exp
        _, _, _, _, x, y, F = encode_csa(m, s, L, edges, si, sa, wp)
        assert exact_affine_reach(x, y, F, False) == (exp, exp)
        assert exact_affine_reach(x, y, F, True) == (exp, exp)
        if exp:
            yes_cnt += 1
        else:
            no_cnt += 1

    # 15 random nondeterministic CSAs (exact BFS over Z and N!)
    nd_yes = 0
    nd_no = 0
    for _ in range(15):
        m, s, L = 2, 2, 2
        edges = []
        for q in range(m):
            for sym in range(s):
                if q == 1:
                    continue
                for _k in range(rng.randint(0, 2)):
                    e = (q, sym, rng.randrange(m), rng.randrange(s))
                    if e not in edges:
                        edges.append(e)
        if not edges:
            continue
        w = (rng.randrange(s), rng.randrange(s))
        exp = sim_csa_reaches(m, s, L, edges, 0, 1, w)
        _, _, _, _, x, y, F = encode_csa(m, s, L, edges, 0, 1, w)
        assert exact_affine_reach(x, y, F, False) == (exp, exp)
        assert exact_affine_reach(x, y, F, True) == (exp, exp)
        if exp:
            nd_yes += 1
        else:
            nd_no += 1

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"mismatches_all=OK, binary_counter_and_mat2=OK, edges_L1_L2_qeq=OK, "
        f"random_lbas=({yes_cnt}Y,{no_cnt}N), nondet_csas=({nd_yes}Y,{nd_no}N)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
