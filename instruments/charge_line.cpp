// Centered leapfrog evolution of a complex field with periodic boundary conditions.
// The driver supplies the initial and previous states as four native double arrays.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <vector>

using Field = std::vector<double>;

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    const int n = std::atoi(argv[1]);
    const int steps = std::atoi(argv[2]);
    const int stride = std::atoi(argv[3]);
    if (n < 4 || steps < 1 || stride < 1 || steps % stride) return 2;
    const double dx = 960.0 / n;
    const double dt = 400.0 / steps;
    const double r = dt * dt / (dx * dx);
    if (r >= 1) return 2;
    Field a(n+2), b(n+2), u(n+2), v(n+2);
    for (auto x : {&a, &b, &u, &v}) {
        if (!std::cin.read(reinterpret_cast<char*>(x->data()+1), n*sizeof(double))) return 3;
    }
    for (int j = 1; j <= steps; ++j) {
        a[0] = a[n]; a[n+1] = a[1];
        b[0] = b[n]; b[n+1] = b[1];
        for (int i = 1; i <= n; ++i) {
            const double t = 1.0 - a[i]*a[i] - b[i]*b[i];
            const double d = dt*dt*t*t;
            u[i] = 2*a[i] - u[i] + (r*(a[i+1]+a[i-1]-2*a[i])-d*a[i]);
            v[i] = 2*b[i] - v[i] + (r*(b[i+1]+b[i-1]-2*b[i])-d*b[i]);
        }
        a.swap(u);
        b.swap(v);
        if (j % stride == 0) {
            for (auto x : {&a, &b, &u, &v}) {
                if (!std::cout.write(reinterpret_cast<const char*>(x->data()+1),n*sizeof(double))) return 4;
            }
        }
    }
}
