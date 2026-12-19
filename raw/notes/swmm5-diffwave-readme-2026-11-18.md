# swmm5-diffwave

**EPA SWMM 5.2.4 with Diffusion Wave Routing**

A modified EPA SWMM 5.2.4 engine that adds `DIFFWAVE` as a new flow routing option — the diffusion wave approximation of the St. Venant equations.

## What It Does

The diffusion wave sits between kinematic wave and full dynamic wave:

| Model | Friction | Pressure/Gravity | Inertia (local) | Inertia (convective) |
|-------|----------|-------------------|------------------|----------------------|
| **STEADY** | ✓ | — | — | — |
| **KINWAVE** | ✓ | — | — | — |
| **DIFFWAVE** | ✓ | ✓ | — | — |
| **DYNWAVE** | ✓ | ✓ | ✓ | ✓ |

The diffusion wave keeps the pressure gradient term (`dy/dx`) so it **propagates backwater** — something kinematic wave cannot do.  It drops both inertia terms (`∂Q/∂t` and `v·∂A/∂x`), so it cannot propagate pressure waves or capture bore-like transients.

The momentum equation reduces to:

```
Sf = S0 − ∂y/∂x
```

(friction slope = bed slope − water surface slope)

## How It Works

The implementation is minimal and surgical:

1. **New enum value** `DIFFW` between `EKW` and `DW` in `enums.h`
2. **New keyword** `DIFFWAVE` in `text.h` / `keywords.c`
3. **Dispatch**: `DIFFW` routes through the full `dynwave_execute()` infrastructure — same iteration loop, same node depth solver, same surface area tracking, same Preissmann slot surcharge
4. **Key change**: in `dwflow_findConduitFlow()`, when `RouteModel == DIFFW`, the inertial damping factor `sigma` is forced to 0.0 unconditionally, which zeros out `dq3` (local acceleration) and `dq4` (convective acceleration)
5. **Upstream weighting**: `rho` is set to 1.0 (midpoint values) since there is no inertia to damp
6. **Everywhere else**: a macro `IS_DW_TYPE(m)` replaces `RouteModel == DW` checks so that DIFFW inherits all DW infrastructure (surcharge, force mains, orifices, weirs, pumps, Preissmann slot, etc.)

### Files Changed

- `enums.h` — added `DIFFW` to `RouteModelType`
- `text.h` — added `w_DIFFW` and `w_DIFFWAVE` keyword strings
- `keywords.c` — added keywords to `OldRouteModelWords[]` and `RouteModelWords[]`
- `consts.h` — added `IS_DW_TYPE(m)` macro
- `dwflow.c` — force `sigma = 0` and `rho = 1` when `RouteModel == DIFFW`; pass `RouteModel` to `link_getLossRate`
- `flowrout.c` — dispatch `DIFFW` to `dynwave_execute()`; init/close as DW; banner in report
- `link.c` — `IS_DW_TYPE()` in loss rate limiter
- `iface.c`, `inlet.c`, `node.c`, `project.c`, `qualrout.c`, `report.c`, `stats.c`, `statsrpt.c`, `street.c`, `toposort.c` — `IS_DW_TYPE()` macro in all DW checks
- `swmm5.c` — fixed pre-existing `realpath` buffer overflow (EPA bug, not diffusion-wave-related)

## Usage

In your `.inp` file, set:

```
[OPTIONS]
FLOW_ROUTING  DIFFWAVE
```

All other DW options work as usual (`SURCHARGE_METHOD`, `INERTIAL_DAMPING`, `VARIABLE_STEP`, `MAX_TRIALS`, etc.).

## When to Use It

- **Large dendritic collection systems** where you need backwater but don't need (or can't stabilize) full dynamic wave
- **Screening models** where the inertial terms are noise
- **Comparison studies** to see how much the inertia terms matter for a given network
- **Gravity sewer systems** that are mostly subcritical and don't have rapid transients

## When NOT to Use It

- Pressure transients or water hammer in force mains (you need the inertia terms)
- Rapidly filling storm sewers with bore-like fronts
- Systems where supercritical-to-subcritical transitions (hydraulic jumps) matter

## Building

```bash
mkdir build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release
make -j$(nproc)
```

## AI Use Disclosure

This modified engine was built with the assistance of Claude (Anthropic), which wrote the code changes, the test model, and this README under the direction of Robert Dickinson.

## License

EPA SWMM5 is in the public domain. This modification is released under the same terms.
