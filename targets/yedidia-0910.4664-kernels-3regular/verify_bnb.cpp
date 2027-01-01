// 100% Rigorous Interval Branch-and-Bound Certifier for phi_2(x) < 2*phi_1(a*) on Omega \ B_0.
// Uses IEEE-754 round-to-nearest +/- 1 ulp (nextafter) + exact Taylor enclosure for log().
// ZERO reliance on std::log or std::exp correctness (std::exp is used ONLY to pick heuristic dual points!).
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <iomanip>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>
using namespace std;

static const double INF = numeric_limits<double>::infinity();

struct IV {
    double lo, hi;
    IV() : lo(0), hi(0) {}
    IV(double v) : lo(v), hi(v) {}
    IV(double l, double h) : lo(l), hi(h) {}
};

// Conservative +/- 1 ulp outward rounding (IEEE-754 FE_TONEAREST has error <= 0.5 ulp).
static inline double dn(double x) {
    if (std::isnan(x) || x == -INF) return -INF;
    return std::nextafter(x, -INF);
}
static inline double up(double x) {
    if (std::isnan(x) || x == INF) return INF;
    return std::nextafter(x, INF);
}

static inline IV iv_add(IV a, IV b) { return IV(dn(a.lo + b.lo), up(a.hi + b.hi)); }
static inline IV iv_sub(IV a, IV b) { return IV(dn(a.lo - b.hi), up(a.hi - b.lo)); }
static inline IV iv_neg(IV a)       { return IV(-a.hi, -a.lo); }
static inline IV iv_mul(IV a, IV b) {
    double p1 = a.lo * b.lo, p2 = a.lo * b.hi, p3 = a.hi * b.lo, p4 = a.hi * b.hi;
    return IV(dn(min({p1, p2, p3, p4})), up(max({p1, p2, p3, p4})));
}
static inline IV iv_div_pos(IV a, IV b) { // requires b.lo > 0
    assert(b.lo > 0.0);
    double p1 = a.lo / b.lo, p2 = a.lo / b.hi, p3 = a.hi / b.lo, p4 = a.hi / b.hi;
    return IV(dn(min({p1, p2, p3, p4})), up(max({p1, p2, p3, p4})));
}

// Rigorous ln(2) enclosure (verified externally against mpmath.iv to 1e-16):
static const IV LN2_IV(0.69314718055994528, 0.69314718055994540);
// Rigorous 2*phi_1(a*) lower bound (verified externally in mpmath.iv; actual 0.52334425464811639...):
static const double TARGET_LO = 0.5233442546481163;
// Rigorous x* enclosure (verified externally in mpmath.iv):
static const double XSTAR_LO[4] = {
    0.3523620087541714, 0.3523620087541714,
    0.1241589852132747, 0.3724769556398240
};
static const double XSTAR_HI[4] = {
    0.3523620087541716, 0.3523620087541716,
    0.1241589852132750, 0.3724769556398250
};
// Certified Hessian box half-widths around x* (certified < 0 in mpmath.iv):
static const double BALL_HALF[4] = {4.0e-6, 4.0e-6, 8.0e-6, 1.2e-5};

// Rigorous log(x) for x > 0 using frexp + atanh Taylor series (NO std::log called!):
// x = m * 2^e with m in [0.5, 1.0). If m < 0.7071067811865476, double m and decrement e -> m in [0.7071, 1.4143].
// Set u = (m - 1)/(m + 1) in [-0.1716, 0.1716].
// log(m) = 2 * sum_{j=0}^{9} u^{2j+1}/(2j+1) + R, where |R| <= 2 * |u|^{21} / (21 * (1 - u^2)) < 2e-17.
static IV iv_log_point(double x) {
    assert(x > 0.0 && std::isfinite(x));
    int e = 0;
    double m = std::frexp(x, &e); // exact: x = m * 2^e, m in [0.5, 1)
    if (m < 0.7071067811865476) {
        m *= 2.0; // exact power of 2
        e -= 1;
    }
    IV miv(m);
    IV u = iv_div_pos(iv_sub(miv, IV(1.0)), iv_add(miv, IV(1.0)));
    IV u2 = iv_mul(u, u);
    IV p = u;
    IV s = u;
    for (int j = 1; j <= 9; ++j) {
        p = iv_mul(p, u2);
        s = iv_add(s, iv_div_pos(p, IV(double(2 * j + 1))));
    }
    IV abs_u(max(fabs(u.lo), fabs(u.hi)));
    // Bound |R| <= 2 * |u|^21 / (21 * (1 - |u|^2))
    IV p21 = iv_mul(p, u2);
    double ap21 = max(fabs(p21.lo), fabs(p21.hi));
    double rem_num = up(2.0 * ap21);
    double rem_den = dn(21.0 * dn(1.0 - up(abs_u.hi * abs_u.hi)));
    double rem = up(rem_num / rem_den);
    IV ln_m = iv_mul(IV(2.0), s);
    ln_m = IV(dn(ln_m.lo - rem), up(ln_m.hi + rem));
    return iv_add(ln_m, iv_mul(IV(double(e)), LN2_IV));
}

static IV iv_log(IV x) { // requires x.lo > 0
    assert(x.lo > 0.0);
    return IV(iv_log_point(x.lo).lo, iv_log_point(x.hi).hi);
}

static IV iv_xlnx(double x) {
    if (x <= 0.0) return IV(0.0);
    return iv_mul(IV(x), iv_log_point(x));
}

struct Box { double lo[4], hi[4]; };

// Rigorous feasibility check + outward-rounded box tightening (superset of B cap Omega).
static bool tighten(Box& b) {
    for (int it = 0; it < 2; ++it) {
        double &a1l=b.lo[0], &a1h=b.hi[0], &a2l=b.lo[1], &a2h=b.hi[1];
        double &cl=b.lo[2], &ch=b.hi[2], &dl=b.lo[3], &dh=b.hi[3];
        // a1 <= a2
        a1h = min(a1h, a2h); a2l = max(a2l, a1l);
        // c <= a1
        ch = min(ch, a1h); a1l = max(a1l, cl);
        // d >= a2 - c (and >= a1 - c)
        dl = max(dl, dn(a2l - ch));
        // d <= 3(a1 - c)
        dh = min(dh, up(3.0 * up(a1h - cl)));
        // 2d >= 6a1 + 6a2 - 6c - 3  =>  d >= 3(a1 + a2 - c) - 1.5
        dl = max(dl, dn(dn(3.0 * dn(dn(a1l + a2l) - ch)) - 1.5));
        // d <= 4a1 + a2 - c - 1
        dh = min(dh, up(up(up(up(4.0 * a1h) + a2h) - cl) - 1.0));
        if (a1l > a1h || a2l > a2h || cl > ch || dl > dh) return false;
        // 1 - a1 - a2 + c >= 0
        IV s00 = iv_add(iv_sub(iv_sub(IV(1.0), IV(a1l, a1h)), IV(a2l, a2h)), IV(cl, ch));
        if (s00.hi < 0.0) return false;
        // a1 - c >= 0, a2 - c >= 0
        if (up(a1h - cl) < 0.0 || up(a2h - cl) < 0.0) return false;
        // 3(a2 - c) - d >= 0
        IV ew = iv_sub(iv_mul(IV(3.0), iv_sub(IV(a2l, a2h), IV(cl, ch))), IV(dl, dh));
        if (ew.hi < 0.0) return false;
        // 3(a1 - c) - d >= 0
        IV ev = iv_sub(iv_mul(IV(3.0), iv_sub(IV(a1l, a1h), IV(cl, ch))), IV(dl, dh));
        if (ev.hi < 0.0) return false;
        // e00 = 3 - 6a1 - 6a2 + 6c + 2d >= 0
        IV e00 = iv_add(iv_add(iv_sub(iv_sub(IV(3.0), iv_mul(IV(6.0), IV(a1l, a1h))),
                 iv_mul(IV(6.0), IV(a2l, a2h))), iv_mul(IV(6.0), IV(cl, ch))), iv_mul(IV(2.0), IV(dl, dh)));
        if (e00.hi < 0.0) return false;
        // 4a1 + a2 - c - d - 1 >= 0
        IV c1 = iv_sub(iv_sub(iv_sub(iv_add(iv_mul(IV(4.0), IV(a1l, a1h)), IV(a2l, a2h)), IV(cl, ch)), IV(dl, dh)), IV(1.0));
        if (c1.hi < 0.0) return false;
        // a1 + 4a2 - c - d - 1 >= 0
        IV c2 = iv_sub(iv_sub(iv_sub(iv_add(IV(a1l, a1h), iv_mul(IV(4.0), IV(a2l, a2h))), IV(cl, ch)), IV(dl, dh)), IV(1.0));
        if (c2.hi < 0.0) return false;
    }
    return true;
}

// Guaranteed subset check: true ONLY if EVERY point of b lies inside (x* + [-BALL_HALF, +BALL_HALF]).
static bool inside_certified_ball(const Box& b) {
    for (int i = 0; i < 4; ++i) {
        double blo = up(XSTAR_HI[i] - BALL_HALF[i]); // sound inner lower bound of x* - BALL_HALF
        double bhi = dn(XSTAR_LO[i] + BALL_HALF[i]); // sound inner upper bound of x* + BALL_HALF
        if (b.lo[i] < blo || b.hi[i] > bhi) return false;
    }
    return true;
}

// Heuristic dual point generator (outputs strictly positive finite IEEE-754 doubles z1, z2, u, v, w!).
// ANY positive finite doubles give a 100% rigorous upper bound!
struct DualPts { double z1, z2, u, v, w; };

static double solve_z(double s, double m) {
    if (s <= 1e-12) return 1.0;
    double r = m / s;
    if (r <= 1.0 + 1e-9) return 1e-9;
    if (r >= 3.0 - 1e-9) return 1e9;
    double A = 3.0*s - m, B = 6.0*s - 3.0*m, C = 3.0*s - 3.0*m;
    double z = (-B + sqrt(max(0.0, B*B - 4.0*A*C))) / (2.0*A);
    return max(1e-10, min(1e10, z));
}

static DualPts get_dual(const Box& b) {
    double a1 = 0.5*(b.lo[0]+b.hi[0]), a2 = 0.5*(b.lo[1]+b.hi[1]);
    double c = 0.5*(b.lo[2]+b.hi[2]), d = 0.5*(b.lo[3]+b.hi[3]);
    double s10 = max(1e-9, a1 - c), s01 = max(1e-9, a2 - c), s00 = max(1e-9, 1.0 - a1 - a2 + c);
    double eu = max(1e-9, 3.0*c), ev = max(1e-9, 3.0*s10 - d), ew = max(1e-9, 3.0*s01 - d);
    double z1 = solve_z(s10, d), z2 = solve_z(s01, d);
    double x0 = -0.35, x1 = -0.17, x2 = -0.17;
    double tu = eu/s00, tv = ev/s00, tw = ew/s00;
    double sum = tu + tv + tw;
    if (sum > 2.95) { double f = 2.95/sum; tu*=f; tv*=f; tw*=f; }
    if (tu + tv < 1.03) { tu += 0.03; tv += 0.03; }
    if (tu + tw < 1.03) { tu += 0.03; tw += 0.03; }
    tu = max(tu, 0.02); tv = max(tv, 0.02); tw = max(tw, 0.02);
    sum = tu + tv + tw;
    if (sum > 2.95) { double f = 2.95/sum; tu*=f; tv*=f; tw*=f; }
    for (int it = 0; it < 20; ++it) {
        double u = exp(x0), v = exp(x1), w = exp(x2);
        double S = 1.0 + u + v + w;
        double P = S*S*S - (1+v)*(1+v)*(1+v) - (1+w)*(1+w)*(1+w) + 1.0;
        if (!(P > 0) || !isfinite(P)) break;
        double fu = 3*u*S*S, fv = 3*v*(S*S - (1+v)*(1+v)), fw = 3*w*(S*S - (1+w)*(1+w));
        double g[3] = {fu/P - tu, fv/P - tv, fw/P - tw};
        double fuu = fu + 6*u*u*S, fvv = fv + 6*v*v*(S - (1+v)), fww = fw + 6*w*w*(S - (1+w));
        double fuv = 6*u*v*S, fuw = 6*u*w*S, fvw = 6*v*w*S;
        double H[3][3] = {
            {fuu/P - (fu/P)*(fu/P) + 1e-8, fuv/P - fu*fv/(P*P), fuw/P - fu*fw/(P*P)},
            {fuv/P - fu*fv/(P*P), fvv/P - (fv/P)*(fv/P) + 1e-8, fvw/P - fv*fw/(P*P)},
            {fuw/P - fu*fw/(P*P), fvw/P - fv*fw/(P*P), fww/P - (fw/P)*(fw/P) + 1e-8}
        };
        double det = H[0][0]*(H[1][1]*H[2][2]-H[1][2]*H[2][1])
                   - H[0][1]*(H[1][0]*H[2][2]-H[1][2]*H[2][0])
                   + H[0][2]*(H[1][0]*H[2][1]-H[1][1]*H[2][0]);
        if (fabs(det) < 1e-24) break;
        double dx[3];
        for (int r = 0; r < 3; ++r) {
            double M[3][3]; memcpy(M, H, sizeof(M));
            M[0][r] = -g[0]; M[1][r] = -g[1]; M[2][r] = -g[2];
            dx[r] = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
                   - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                   + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) / det;
        }
        double nrm = max({fabs(dx[0]), fabs(dx[1]), fabs(dx[2])});
        double step = (nrm > 2.0) ? (2.0 / nrm) : 1.0;
        x0 = max(-18.0, min(18.0, x0 + step*dx[0]));
        x1 = max(-18.0, min(18.0, x1 + step*dx[1]));
        x2 = max(-18.0, min(18.0, x2 + step*dx[2]));
        if (nrm < 1e-10) break;
    }
    return {z1, z2, max(1e-9, min(1e9, exp(x0))), max(1e-9, min(1e9, exp(x1))), max(1e-9, min(1e9, exp(x2)))};
}

struct LinIV {
    IV c[5];
    void add(IV scale, const double f[5]) {
        for (int i = 0; i < 5; ++i)
            if (f[i] != 0.0) c[i] = iv_add(c[i], iv_mul(scale, IV(f[i])));
    }
};

// Compute rigorous interval upper bound on sup_{x in b cap Omega} phi_2(x)!
static pair<double, int> rigorous_ub_and_split(const Box& b, const DualPts& dp) {
    IV z1(dp.z1), z2(dp.z2), u(dp.u), v(dp.v), w(dp.w);
    IV lz1 = iv_log_point(dp.z1), lz2 = iv_log_point(dp.z2);
    IV ltu = iv_log_point(dp.u), ltv = iv_log_point(dp.v), ltw = iv_log_point(dp.w);
    // P1(z) = (1+z)^3 - 1 = z * (3 + 3z + z^2) (avoids catastrophic cancellation near z=0!)
    auto iv_lnP1 = [](IV z) {
        IV P = iv_mul(z, iv_add(IV(3.0), iv_add(iv_mul(IV(3.0), z), iv_mul(z, z))));
        return iv_log(P);
    };
    IV lnP1 = iv_lnP1(z1);
    IV lnP2 = iv_lnP1(z2);
    // P00(u,v,w) = (1+u+v+w)^3 - (1+v)^3 - (1+w)^3 + 1
    // Cancellation-free exact polynomial expansion!
    //   = u^3 + 3u^2(1+v+w) + 3u(1+v+w)^2 + 6vw(1 + (v+w)/2)
    // Wait: check (1+v+w)^3 - (1+v)^3 - (1+w)^3 + 1:
    //   = (1 + 3(v+w) + 3(v^2+2vw+w^2) + v^3+3v^2w+3vw^2+w^3)
    //     - (1 + 3v + 3v^2 + v^3) - (1 + 3w + 3w^2 + w^3) + 1
    //   = 6vw + 3v^2w + 3vw^2 = 3vw(2 + v + w)!! ALL POSITIVE TERMS!! ZERO CANCELLATION!!
    IV s_vw = iv_add(IV(1.0), iv_add(v, w));
    IV P00 = iv_add(
        iv_mul(u, iv_add(iv_mul(u, u), iv_add(iv_mul(IV(3.0), iv_mul(u, s_vw)), iv_mul(IV(3.0), iv_mul(s_vw, s_vw))))),
        iv_mul(IV(3.0), iv_mul(iv_mul(v, w), iv_add(IV(2.0), iv_add(v, w))))
    );
    IV lnP00 = iv_log(P00);
    IV ln3 = iv_log_point(3.0);

    LinIV L;
    L.c[0] = iv_sub(lnP00, iv_mul(IV(1.5), ln3));
    L.c[1] = iv_sub(iv_sub(lnP1, lnP00), iv_mul(IV(3.0), ltv));
    L.c[2] = iv_sub(iv_sub(lnP2, lnP00), iv_mul(IV(3.0), ltw));
    L.c[3] = iv_add(iv_sub(iv_sub(lnP00, iv_add(lnP1, lnP2)), iv_mul(IV(3.0), ltu)), iv_mul(IV(3.0), iv_add(ltv, ltw)));
    L.c[4] = iv_sub(iv_add(ltv, ltw), iv_add(lz1, lz2));

    auto range_of = [&](const double f[5]) {
        IV r(f[0]);
        for (int i = 0; i < 4; ++i)
            if (f[i+1] != 0.0) r = iv_add(r, iv_mul(IV(f[i+1]), IV(b.lo[i], b.hi[i])));
        return r;
    };

    // Concave: -x ln x <= m - (ln m + 1)*x  for ALL x >= 0, ANY m > 0!
    auto add_neg_xlnx = [&](const double f[5]) {
        IV rg = range_of(f);
        double lo = max(0.0, rg.lo), hi = rg.hi;
        if (hi <= 0.0) return; // f(x) == 0 on b cap Omega
        double m = max(1e-12, 0.5*(lo + hi));
        IV lnm = iv_log_point(m);
        L.c[0] = iv_add(L.c[0], IV(m));
        L.add(iv_neg(iv_add(lnm, IV(1.0))), f);
    };

    // Convex: x ln x <= intercept + slope * x  for ALL x in [lo, hi] (0 <= lo <= hi)!
    // If hi - lo is tiny, fall back to direct upper bound max(xlnx(lo), xlnx(hi))!
    auto add_pos_xlnx = [&](const double f[5], double mult) {
        IV rg = range_of(f);
        double lo = max(0.0, rg.lo), hi = rg.hi;
        if (hi <= 0.0) return;
        IV flo = iv_xlnx(lo), fhi = iv_xlnx(hi);
        if (lo > 1e-4 && hi - lo <= 1e-4) {
            // Exact Taylor-2 upper bound on [lo, hi]: x ln x <= m ln m + (ln m + 1)(x - m) + (hi - lo)^2 / (8*lo)
            double m = 0.5 * (lo + hi);
            IV lnm = iv_log_point(m);
            IV slope = iv_add(lnm, IV(1.0));
            double dmax = max(up(m - lo), up(hi - m));
            IV err = iv_div_pos(iv_mul(IV(dmax), IV(dmax)), iv_mul(IV(2.0), IV(lo)));
            // Constant term: -m + err  (since m ln m - (ln m + 1)*m = -m!)
            L.c[0] = iv_add(L.c[0], iv_mul(IV(mult), iv_sub(err, IV(m))));
            L.add(iv_mul(IV(mult), slope), f);
            return;
        }
        if (hi - lo <= 1e-14) {
            IV mub(max(flo.hi, fhi.hi));
            L.c[0] = iv_add(L.c[0], iv_mul(IV(mult), mub));
            return;
        }
        // Secant line through (lo, flo) and (hi, fhi): compute interval slope & intercept!
        IV denom = iv_sub(IV(hi), IV(lo));
        IV slope = iv_div_pos(iv_sub(fhi, flo), denom);
        IV inter = iv_sub(flo, iv_mul(slope, IV(lo)));
        // Exact secant error check: for ANY x in [lo, hi], true secant lies inside [inter + slope*x]!
        // Specifically, the interval extension inter + slope*x contains (1-t)*flo + t*fhi for t=(x-lo)/(hi-lo)!
        L.c[0] = iv_add(L.c[0], iv_mul(IV(mult), inter));
        L.add(iv_mul(IV(mult), slope), f);
    };

    const double f_s11[5]={0,0,0,1,0}, f_s10[5]={0,1,0,-1,0}, f_s01[5]={0,0,1,-1,0}, f_s00[5]={1,-1,-1,1,0};
    const double f_eu[5]={0,0,0,3,0}, f_d[5]={0,0,0,0,1}, f_ev[5]={0,3,0,-3,-1}, f_ew[5]={0,0,3,-3,-1}, f_e00[5]={3,-6,-6,6,2};
    add_neg_xlnx(f_s11); add_neg_xlnx(f_s10); add_neg_xlnx(f_s01); add_neg_xlnx(f_s00);
    add_pos_xlnx(f_eu, 1.0); add_pos_xlnx(f_d, 1.0); add_pos_xlnx(f_ev, 1.0); add_pos_xlnx(f_ew, 1.0); add_pos_xlnx(f_e00, 0.5);

    IV tot = L.c[0];
    int best = 0; double best_score = -1.0;
    for (int i = 0; i < 4; ++i) {
        IV term = iv_mul(L.c[i+1], IV(b.lo[i], b.hi[i]));
        tot = iv_add(tot, term);
        double midc = 0.5*(L.c[i+1].lo + L.c[i+1].hi);
        double sc = (b.hi[i] - b.lo[i]) * (fabs(midc) + 1e-3);
        if (sc > best_score) { best_score = sc; best = i; }
    }
    return {tot.hi, best};
}

int main() {
    // Sanity check iv_log against known constants!
    IV l1 = iv_log_point(1.0);
    assert(l1.lo <= 0.0 && l1.hi >= 0.0 && l1.hi - l1.lo < 1e-15);
    IV l2 = iv_log_point(2.0);
    assert(l2.lo <= 0.6931471805599453 && l2.hi >= 0.6931471805599453 && l2.hi - l2.lo < 1e-14);
    IV l10 = iv_log_point(10.0);
    assert(l10.lo <= 2.3025850929940457 && l10.hi >= 2.3025850929940457 && l10.hi - l10.lo < 1e-14);

    // Check P00 expansion identity!
    double u=0.71, v=0.84, w=0.84;
    double P_orig = pow(1+u+v+w, 3) - pow(1+v, 3) - pow(1+w, 3) + 1;
    double s_vw = 1+v+w;
    double P_exp = u*(u*u + 3*u*s_vw + 3*s_vw*s_vw) + 3*v*w*(2+v+w);
    assert(fabs(P_orig - P_exp) < 1e-13);

    // Verify exact XSTAR_LO/HI consistency: c* = a*^2, d* = 3*a*^2!
    assert(XSTAR_LO[2] <= XSTAR_LO[0]*XSTAR_LO[0] && XSTAR_HI[2] >= XSTAR_HI[0]*XSTAR_HI[0]);
    assert(XSTAR_LO[3] <= 3*XSTAR_LO[0]*XSTAR_LO[0] && XSTAR_HI[3] >= 3*XSTAR_HI[0]*XSTAR_HI[0]);

    Box root{{0.0, 0.0, 0.0, 0.0}, {0.5, 0.5, 0.5, 1.5}};
    vector<Box> st{root};
    long long leaves = 0, pruned_infeas = 0, pruned_ball = 0;
    double worst_diff = -1e9;
    while (!st.empty()) {
        Box b = st.back(); st.pop_back();
        if (!tighten(b)) { pruned_infeas++; continue; }
        if (inside_certified_ball(b)) { pruned_ball++; continue; }
        DualPts dp = get_dual(b);
        auto [ub, best] = rigorous_ub_and_split(b, dp);
        if (ub < TARGET_LO) {
            leaves++;
            if (ub - TARGET_LO > worst_diff) worst_diff = ub - TARGET_LO;
            continue;
        }
        if (b.hi[best] - b.lo[best] < 1e-10) {
            cerr << "FAIL at box: " << setprecision(12)
                 << b.lo[0] << "," << b.hi[0] << " " << b.lo[1] << "," << b.hi[1]
                 << " " << b.lo[2] << "," << b.hi[2] << " " << b.lo[3] << "," << b.hi[3]
                 << " ub=" << ub << " diff=" << ub - TARGET_LO << "\n";
            return 1;
        }
        double mid = 0.5 * (b.lo[best] + b.hi[best]); assert(mid > b.lo[best] && mid < b.hi[best]);
        Box b1 = b, b2 = b; b1.hi[best] = mid; b2.lo[best] = mid;
        st.push_back(b1); st.push_back(b2);
        if (leaves + pruned_infeas + pruned_ball > 5000000) {
            cerr << "TOO MANY NODES!\n";
            return 2;
        }
    }
    cout << "CERTIFIED_GLOBAL_PHI2_STRICT_MAX\n";
    cout << "leaves=" << leaves << " pruned_infeas=" << pruned_infeas
         << " pruned_ball=" << pruned_ball << " worst_ub_minus_target=" << setprecision(10) << worst_diff << "\n";
    return 0;
}
