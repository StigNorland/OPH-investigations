"""Verify the OPH three-body upper spectral bound at q=(pi/2,pi/2,pi/2).

Run: python oph30_verify.py
Dependencies: Python 3, NumPy, mpmath. Use IEEE-754 binary64, round-to-nearest.
Optional arguments: energy subdivisions per octave, angular cells per axis.
"""
import argparse
import math
from fractions import Fraction

import numpy as np
from mpmath import iv

iv.dps = 45
EPSILON = 2.0**-20
SPLIT = 0.125
TAIL_DENSITY = 59 / 64


def up(x):
    return np.nextafter(x, np.inf)


def down(x):
    return np.nextafter(x, -np.inf)


def upper(x):
    return up(float(x.b))


def lower(x):
    return down(float(x.a))


def sum_upper(x):
    # All terms are nonnegative. This covers any binary summation order.
    return up(up(np.sum(x)) / down(1 - len(x) * 2.0**-52))


def sum_lower(x):
    return down(down(np.sum(x)) / up(1 + len(x) * 2.0**-52))


def p_interval(lo, hi):
    def low(e):
        return down(down(e * down(6 - e)) / 3)

    def high(e):
        return up(up(e * up(6 - e)) / 3)

    pmin = np.maximum(0, np.minimum(low(lo), low(hi)))
    pmax = np.where((lo <= 3) & (hi >= 3), 3, np.minimum(3, np.maximum(high(lo), high(hi))))
    return pmin, pmax


def kernel_upper(e, pmin, pmax, s, qmin, qmax):
    # e,s are lower energy endpoints. p and q enclose P on the entire cells.
    mix = down(down(pmin + qmin) - up(2 * up(pmax * qmax)))
    z = np.maximum(0, np.maximum(mix, np.maximum(down(pmin - qmax), down(qmin - pmax))))
    total = down(e + s)
    denom = down(total * down(total + 6))
    scalar = up(4.5 / down(down(np.sqrt(3.0)) * down(total + 3)))
    second = np.maximum(up(scalar / denom), up(1 / down(denom + down(6 * z))))
    return up((up(np.sqrt(3.0)) / 2) * up(up(1 / denom) + second))


def energy_grid(subdivisions):
    return np.array([
        2.0**k * (1 + j / subdivisions)
        for k in range(-20, 3)
        for j in range(subdivisions)
        if 2.0**k * (1 + j / subdivisions) < 6
    ] + [6.0])


def angular_counts(grid, n):
    """Cover both bands, retaining a whole cell for an upper sum at a cut."""
    scale = 1 << 42
    sin_sq = [iv.sin(iv.pi * j / (2 * n))**2 * scale for j in range(n + 1)]
    left = np.array([max(0, math.floor(float(y.a)) - 1) for y in sin_sq], dtype=np.int64)
    right = np.array([min(scale, math.ceil(float(y.b)) + 1) for y in sin_sq], dtype=np.int64)

    edges = np.unique(np.r_[0, grid, 3.0])
    bands = [edges[edges <= 3], edges[edges >= 3][::-1]]
    thresholds = []
    for band in bands:
        p = [Fraction(float(t)) * (6 - Fraction(float(t))) * scale / 3 for t in band]
        thresholds.append((np.array([math.ceil(x) for x in p]), np.array([math.floor(x) for x in p])))

    cut = math.ceil(Fraction(SPLIT) * (6 - Fraction(SPLIT)) * scale / 3)
    num = len(grid) - 1
    upper_count = np.zeros(num, dtype=np.int64)
    end_index = np.zeros(num, dtype=np.int64)
    lower_count = np.zeros(num + 1, dtype=np.int64)
    total_count = 0
    for i in range(n):
        j, k = np.triu_indices(n - i)
        j, k = j + i, k + i
        multiplicity = np.where((i == j) & (j == k), 1, np.where((i == j) | (j == k), 3, 6))
        total_count += int(multiplicity.sum())
        p_low = left[i] + left[j] + left[k]
        p_high = right[i + 1] + right[j + 1] + right[k + 1]
        for branch, (band, (ceil_p, floor_p)) in enumerate(zip(bands, thresholds)):
            il = np.clip(np.searchsorted(ceil_p, p_low, 'right') - 1, 0, len(band) - 1)
            ih = np.clip(np.searchsorted(floor_p, p_high, 'left'), 0, len(band) - 1)
            lo, hi = (band[il], band[ih]) if branch == 0 else (band[ih], band[il])
            meets = (p_high >= cut) if branch == 0 else np.ones(len(j), dtype=bool)
            inside = (p_low >= cut) if branch == 0 else meets
            ix = np.clip(np.searchsorted(grid, np.maximum(lo, SPLIT)), 0, num - 1)
            jx = np.searchsorted(grid, hi)
            # Weights and their sums are integers less than 2^53.
            upper_count += np.bincount(ix[meets], weights=multiplicity[meets], minlength=num).astype(np.int64)
            np.maximum.at(end_index, ix[meets], jx[meets])
            lower_count += np.bincount(jx[inside], weights=multiplicity[inside], minlength=num + 1).astype(np.int64)
    assert total_count == n**3
    return upper_count, end_index, lower_count


def convolve(a, b):
    result = [Fraction(0)] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            result[j + k] += x * y
    return result


def nearest_lower(e):
    """Thirteen positive sinh terms. All coefficients start as rationals."""
    fac, order = math.factorial, 12
    one = [Fraction(math.comb(2*i, i), 4**i * fac(i)) for i in range(order + 2)]
    moments = convolve(convolve(one, one), one)
    terms = [Fraction(3**k * fac(k+1), 3 * fac(2*k+1)) * moments[k+1] for k in range(order+1)]
    coeff = [down(float(3 * v * fac(2*k+2))) for k, v in enumerate(convolve(terms, terms))]
    t = down(1 / up(6 + e))
    t2 = down(t * t)
    value = 0.0
    for c in reversed(coeff):
        value = down(c + down(value * t2))
    return down(value * down(t2 * t))


def diagonal_lower(energy, grid, count, n):
    v = grid[count > 0]
    w = down(count[count > 0].astype(float) / n**3)
    result = []
    for left in energy:
        e, s = iv.mpf(float(left)), iv.mpf(SPLIT)
        core = (2 / iv.pi**2 * iv.sqrt(e) * (1 + e/4) * iv.atan2(iv.sqrt(2*s), iv.sqrt(e))
                - iv.sqrt(2) * e * iv.sqrt(s) / (2 * iv.pi**2))
        rest = sum_lower(down(down(w * left) / up(4 * up(v * up(2*v + left)))))
        result.append(down(lower(core) + rest))
    return np.array(result)


def column_weight(lo, hi, grid, lower_count, n):
    pmin, pmax = p_interval(lo, hi)
    d = diagonal_lower(lo, grid, lower_count, n)
    nearest = nearest_lower(hi)
    tau = np.maximum(0, np.minimum(lo, down(6 - hi)))
    first = down(d + down(2 * down(nearest * tau)))
    min_cos = down(np.sqrt(np.maximum(0, down(1 - pmax))))
    others = down(first + down(4 * down(nearest * min_cos)))
    assert np.all(first > 0) and np.all(others > 0)
    a, b = up(1 / first), up(1 / others)
    delta = np.maximum(abs(down(a/2 - b)), abs(up(a/2 - b)))
    root = up(np.sqrt(up(up(delta * delta) + up(a * b)/2)))
    weight = np.minimum(up(a + b)/2, up(up(a/2 + b) + root)/2)
    return up(weight), pmin, pmax


def check_origin_density():
    e, s = iv.mpf(EPSILON), iv.mpf(SPLIT)
    # atan(x) >= pi/2 - 1/x. The resulting bound is uniform down to e=0.
    d_coeff = 1/iv.pi - 2/iv.pi**2 * iv.sqrt(e/(2*s)) - iv.sqrt(2*s*e)/(2*iv.pi**2)
    detuning = iv.mpf(float(nearest_lower(EPSILON))) * 4 * iv.sqrt(1-2*e)
    density = 4*iv.sqrt(2)/(iv.pi**2 * iv.sqrt(1-2*e))
    bound = density * (1/d_coeff + iv.sqrt(e)/detuning)/2
    assert upper(bound) < TAIL_DENSITY
    return upper(bound)


def schur_weight_upper(e):
    num = up(up(1 / down(np.sqrt(e))) + 28)
    den = down(down(1 + down(7 * down(np.sqrt(e)))) + down(7.25 * e))
    return up(num / den)


def schur_weight_lower(e):
    num = down(down(1 / up(np.sqrt(e))) + 28)
    den = up(up(1 + up(7 * up(np.sqrt(e)))) + up(7.25 * e))
    return down(num / den)


def verify(subdivisions, angular_n):
    if subdivisions < 2 or subdivisions & (subdivisions - 1):
        raise ValueError('Use a power of two for the energy subdivisions.')
    if not 1 <= angular_n <= 2048:
        raise ValueError('Angular resolution must lie between 1 and 2048.')
    assert np.finfo(float).nmant == 52
    grid = energy_grid(subdivisions)
    count, ends, lower_count = angular_counts(grid, angular_n)
    low = np.flatnonzero(grid[:-1] < SPLIT)
    lo, hi = grid[low], grid[low + 1]
    _, pmax = p_interval(lo, hi)
    pi = down(np.pi)
    numerator = up(up(4 / down(pi*pi)) * up(np.sqrt(pmax)))
    density = up(numerator / down(np.sqrt(down(1-pmax))))
    mass = up(density * up(hi-lo))

    occupied = np.flatnonzero(count > 0)
    lo, hi = np.r_[lo, grid[occupied]], np.r_[hi, grid[ends[occupied]]]
    mass = np.r_[mass, up(count[occupied].astype(float) / angular_n**3)]
    assert np.all(lo <= hi)
    weights, qmin, qmax = column_weight(lo, hi, grid, lower_count, angular_n)
    column = up(up(weights * mass) * schur_weight_upper(lo))
    origin_density = check_origin_density()
    tail_constant = up(up(up(np.sqrt(3.0)) * TAIL_DENSITY) / 6)

    regular = []
    for i, e in enumerate(grid[:-1]):
        pmin, pmax = p_interval(e, grid[i+1])
        kernel = kernel_upper(e, pmin, pmax, lo, qmin, qmax)
        tail = upper(2 * iv.atan2(iv.sqrt(EPSILON), iv.sqrt(float(e))) / iv.sqrt(float(e)))
        row = up(sum_upper(up(kernel * column)) + up(tail_constant * tail))
        regular.append(up(row / schur_weight_lower(grid[i+1])))

    origin = []
    for j in range(256):
        t, right = j/256, (j+1)/256
        e, hi = EPSILON * t*t, EPSILON * right*right
        pmin, pmax = p_interval(e, hi)
        kernel = kernel_upper(e, pmin, pmax, lo, qmin, qmax)
        tail = upper(2 * iv.atan2(1, iv.mpf(t)))
        far = up(up(right * up(np.sqrt(EPSILON))) * sum_upper(up(kernel * column)))
        origin.append(up(up(tail_constant * tail) + far))

    index = int(np.argmax(regular))
    cap = max(max(regular), max(origin))
    assert math.isfinite(cap)
    print(f'energy subdivisions {subdivisions}, angular cells per axis {angular_n}')
    print(f'regular intervals {len(regular)}, origin intervals {len(origin)}')
    print(f'origin weighted density <= {origin_density:.15g}')
    print(f'origin Schur ratios <= {max(origin):.15g}')
    print(f'regular Schur ratios <= {regular[index]:.15g} at [{grid[index]}, {grid[index+1]}]')
    print(f'overall enclosure <= {cap:.15g}')
    return cap


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('subdivisions', type=int, nargs='?', default=256)
    parser.add_argument('angular_n', type=int, nargs='?', default=512)
    args = parser.parse_args()
    raise SystemExit(0 if verify(args.subdivisions, args.angular_n) < 1 else 1)
