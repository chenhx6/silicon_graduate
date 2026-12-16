---
type: concept
title: "Rotating Mean Field"
aliases: [rotating mean-field, rotating nuclear mean field]
created: 2026-07-13
updated: 2026-09-20
status: ai-draft
review_status: unreviewed
concept_type: high-spin-mean-field
confidence: low
tags: [rotating-nuclei, cranking, high-spin]
---

# Rotating Mean Field

## Definition

A rotating mean field is an intrinsic nuclear mean-field solution obtained in a frame rotating with angular frequency `omega`. It allows the density, currents, quasiparticle configuration and angular-momentum vector to be solved together rather than assuming a fixed laboratory rotor.

## Source-Level Boundary

Frauendorf 2001 uses the rotating mean field to connect cranking/Routhian solutions with semiclassically quantized rotational bands. The intrinsic solution is not itself a laboratory eigenstate; symmetry restoration or projection is needed for a quantum spectrum.

## Related Formalisms

- [[routhian]] and [[tilted-axis-cranking]]
- [[particle-rotor-model]] for a quantum core-plus-particle description
- [[random-phase-approximation]] for small-amplitude modes around a mean-field solution

## What It Can and Cannot Establish

It can organize deformation, quasiparticle alignment, rotational frequency and axis orientation. It does not by itself provide unique experimental configuration assignments, tunneling splittings, or transition strengths beyond the adopted semiclassical treatment.

## Necessary Assumptions

- A rotating-frame frequency and intrinsic frame are defined.
- Deformation, currents, quasiparticle configuration and angular-momentum orientation are solved consistently within the chosen approximation.

## Discriminating Observables

Routhians, moments of inertia, alignment trends, transition energies and electromagnetic strengths can be compared with the solution, subject to model assumptions.

## Supporting Evidence

- [[frauendorf-2001-spontaneous-symmetry-breaking-rotating-nuclei]]
- [[li-2024-144ba-octupole-cdf-3d-lattice]]
- [[frauendorf-2018-beyond-unified-model]]
- [[aberg-flocard-nazarewicz-1990-mean-field-shapes]]

[[aberg-flocard-nazarewicz-1990-mean-field-shapes]] provides the foundational HF/HFB and Nilsson–Strutinsky shape map: centrifugal stretching, decoupled-particle polarization, termination, noncollective rotation and superdeformation are rotating-frame model outputs. Intrinsic `β/γ` minima require observable and symmetry-restoration boundaries before being transferred to laboratory band labels.

## Counter-evidence and Competing Interpretations

Particle-rotor, shell-model, projection and RPA treatments can redistribute band mixing and transition strengths relative to a static mean field.

## Our Current Position

Keep the rotating mean field as an intrinsic theory layer and do not promote its orientations to direct laboratory observables.

## Sources

- [[frauendorf-2001-spontaneous-symmetry-breaking-rotating-nuclei]]

## Review Status

Li–Wang 2024 provides a concrete 3D-lattice cranking example: the intrinsic `β20/β30` evolution and semiclassical `B(E2)/B(E3)` mapping are useful model outputs, while parity splitting and laboratory partner bands remain outside the unprojected calculation. Self-audited; review pending.

## 相关研究与核验线索

- **¹⁵²Dy 旋转系中的时间奇平均场**　无配对推转计算通过开关核磁性，比较单粒子顺排、总角动量和转动惯量的变化。 [[afanasjev-ring-2000-time-odd-rotating-frame|A. V. Afanasjev（2000）]]
