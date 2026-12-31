"""Instrument positivity, both marginal tests and corrected full Choi matrices."""
import numpy as np
from numpy.testing import assert_allclose
from math import log2

X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)


def distance(a, b):
    return abs(np.linalg.eigvalsh(a - b)).sum() / 2


def tr_out(J):
    return np.einsum('iaja->ij', J.reshape(2, 2, 2, 2))


def block(i, j, op):
    return op[2*i:2*i+2, 2*j:2*j+2]


def entropy(a):
    return -sum(x * log2(x) for x in np.linalg.eigvalsh(a) if x > 1e-14)


def verify(s, c):
    t = (1 - s*s)**.5
    x = ((1 + t)/2)**.5
    y = s / (2*x)
    U = np.array([[x, -y], [y, x]])
    V = X @ U
    lam = c * s*s
    L = np.diag([(1 - lam)**.5, lam**.5])
    R = (U @ L @ L @ U.T, V @ L @ L @ V.T)
    r = 2*t * (lam*(1 - lam))**.5
    k = (s*s - r*r)/(s*s + r*r)
    v = (1 - k*k)**.5
    D = U @ L @ np.array([[k, v], [v, -k]]) @ L @ V.T
    flags = {b: np.block([[R[0], b*D], [b*D.T, R[1]]])/2 for b in (1, -1)}
    for b, J in flags.items():
        assert np.linalg.eigvalsh(J).min() > -1e-12
        assert_allclose(tr_out(J), (I + b*s*X)/2, atol=1e-12, rtol=0)
    C = sum(flags.values())
    assert_allclose(tr_out(C), I, atol=1e-12, rtol=0)
    for j in (0, 1):
        target = (I + s*X + (-1)**j*t*Z)/2
        assert abs(distance(block(j, j, C), target) - lam) < 1e-12
    assert_allclose(block(0, 1, C), np.zeros_like(X), atol=1e-12, rtol=0)
    kstar = (1 - 4*c)/(1 + 4*c)
    target = np.array([[1., 0., 0., kstar], [0., 0., 0., 0.],
                       [0., 0., 0., 0.], [kstar, 0., 0., 1.]])
    corr = np.kron(I, Z)
    corrected = flags[1], corr @ flags[-1] @ corr.T
    residual = max(np.linalg.norm(J - target/2) for J in corrected)
    assert residual < 2*s
    # Coherent information at I/2 directly from output and reference blocks.
    ci = sum(entropy((block(0, 0, J) + block(1, 1, J))/2) - entropy(J/2)
             for J in corrected)
    if c == 0:
        assert abs(ci - entropy(np.diag([(1 + s)/2, (1 - s)/2]))) < 1e-12
    return k, residual, ci


for c in (0, 1/16, 1/8, 1/4):
    for s in (.4, .1, .01, .0001):
        k, residual, ci = verify(s, c)
    p = 4*c/(1 + 4*c)
    limit = 1 - entropy(np.diag([p, 1 - p]))
    assert abs(ci - limit) < 1e-6
    print(c, round(k, 8), round(residual, 9), round(ci, 7))

for s in (.2, .4, .8):
    t = (1 - s*s)**.5
    effects = {(b, a): (I + b*s*X + a*t*Z)/4 for b in (1, -1) for a in (1, -1)}
    assert all(np.linalg.eigvalsh(E).min() > -1e-12 for E in effects.values())
    assert_allclose(sum(effects.values()), I, atol=1e-12, rtol=0)
    for b in (1, -1):
        assert_allclose(effects[b, 1] + effects[b, -1], (I + b*s*X)/2)
    for j in (0, 1):
        output = sum(E[j, j] * (I + s*X + a*t*Z)/2 for (b, a), E in effects.items())
        target = (I + s*X + (-1)**j*t*Z)/2
        assert abs(distance(output, target) - t*(1 - t)/2) < 1e-12
        assert distance(output, target) <= s*s/4
print("Measure-and-prepare marginals passed.")
