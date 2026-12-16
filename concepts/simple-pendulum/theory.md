# Theory: Pendulum Oscillation

An ideal simple pendulum consists of a point mass m suspended at fixed length L > 0 from a frictionless pivot in a uniform gravitational field g > 0, swinging in a vertical plane. Its exact equation of motion is the nonlinear second-order ODE \ddot{\theta} + (g/L)\sin\theta = 0. Dimensionally, [\ddot{\theta}] = \mathsf{T}^{-2} = [g/L] = (\mathsf{L}\mathsf{T}^{-2})/\mathsf{L} while \theta and \sin\theta are dimensionless (rad = 1), giving [\sqrt{L/g}] = \mathsf{T} (s). For small amplitudes (|\theta| \ll 1 rad), \sin\theta \approx \theta yields simple harmonic motion with angular frequency \omega_0 = \sqrt{g/L} and small-angle period T_0 = 2\pi\sqrt{L/g}. Historically, following Galileo's early pendulum observations, Christiaan Huygens proved in Horologium Oscillatorium (1673) that a circular pendulum is only approximately isochronous at small arcs and derived T_0 = 2\pi\sqrt{L/g}, while Nelson and Olsson (1986) systematized finite-amplitude and real-pendulum corrections. Because \sin\theta < \theta for \theta > 0, the circular pendulum's restoring torque softens at large angles, making the exact period strictly increase with amplitude via the complete elliptic integral of the first kind K(k) (NIST DLMF Eq. 19.2.8), evaluated to machine precision via Gauss's Arithmetic–Geometric Mean identity K(k) = \frac{\pi}{2\,\operatorname{AGM}(1, \cos(\theta_0/2))}. For the rigid-rod model (a flexible string may go slack), the following benchmarks were recomputed with mpmath at 60 decimal digits for L = 1 m and standard g = 9.80665 m/s². Relative small-angle underestimation is (T - T0)/T.

| Amplitude | Exact period (s) | T/T0 | Small-angle error |
|---:|---:|---:|---:|
| 1° | 2.006447492 | 1.000019 | 0.001904% |
| 5° | 2.007364689 | 1.000476 | 0.047595% |
| 10° | 2.010235893 | 1.001907 | 0.190356% |
| 15° | 2.015038015 | 1.004301 | 0.428216% |
| 20° | 2.021796497 | 1.007669 | 0.761066% |
| 23° | 2.026805221 | 1.010165 | 1.006309% |
| 30° | 2.041338466 | 1.017409 | 1.711092% |
| 45° | 2.086612180 | 1.039973 | 3.843689% |
| 60° | 2.153242352 | 1.073182 | 6.819161% |
| 90° | 2.368246346 | 1.180341 | 15.278692% |
| 120° | 2.754560194 | 1.372881 | 27.160448% |
| 150° | 3.535701938 | 1.762204 | 43.252872% |
| 175° | 5.773770812 | 2.877664 | 65.249585% |

Small-angle error increases monotonically; approximate thresholds: 7.25° (0.1%), 22.93° (1%), 51.35° (5%).

Worked examples span horology, local gravity, and nonlinear numerical integration. At the beginner level, a seconds pendulum (T₀ = 2.0 s) at g_n = 9.80665 m/s² has length L = g_n / \pi^2 \approx 0.993621386 m. As an illustrative comparison only, lower assumed g increases the period; no measured site-specific gravity is asserted. For 60° the exact-period benchmark and a bounded Verlet run are included in the tests. The integration error depends on step size and duration; the test does not prove zero secular drift. RK4 comparison is outside this implementation. Physics education research identifies persistent misconceptions on pendulums and harmonic motion: assuming bob mass changes period in vacuum, treating period as strictly amplitude-independent even at large angles like 60°, thinking net acceleration vanishes at the lowest point (tangential acceleration is zero, but upward centripetal acceleration v^2/L requires tension T = mg + mv^2/L > mg), and confusing full-cycle travel distance (4A) with 2A. Applications include precision gravimetry, skyscraper tuned-mass dampers, horology, and seismometry. As the Tier 7 Capstone, simple-pendulum integrates newtons-second-law, energy-conservation, right-triangles, derivative-intro, and si-units.
