---
type: experiment
title: "CIAE HI-13 97Mo(11B,4n)104Ag experiment"
aliases: [104Ag HI-13 50 MeV experiment]
created: 2026-08-11
updated: 2026-08-11
status: active
review_status: unreviewed
experiment_id: ciae-hi13-104ag-b11-50mev
facility: CIAE HI-13 Tandem Accelerator
beam: 11B
target: 97Mo
beam_energy: 50 MeV
reaction: 97Mo(11B,4n)104Ag
evaporation_channel: 4n
residual_nuclei: [104ag]
detector_array: 13 Compton-suppressed HPGe detectors
data_status: published
sources: [wang-2013-high-spin-104ag]
tags: [fusion-evaporation, gamma-gamma-coincidence, ado, a100]
---

# CIAE HI-13 `97Mo(11B,4n)104Ag` Experiment

## Identity

Wang 2013 γ-γ/ADO experiment used to revise the `104Ag` A-F high-spin scheme.

## Beam, Target and Reaction

- `11B` beam at `50 MeV`;
- `2.0 mg/cm²`, `94.25%` enriched `97Mo` on `8.0 mg/cm²` natural Pb;
- `97Mo(11B,4n)104Ag`.

## Detector Configuration

Thirteen Compton-suppressed HPGe detectors at forward, `90°` and backward angles. Standard `60Co`, `133Ba` and `152Eu` sources calibrated energy/efficiency.

## Trigger and Coincidence Conditions

At least two suppressed detectors within an `80 ns` prompt window. The experiment recorded `1.5×10^8` events and sorted a symmetric γ-γ matrix plus asymmetric all-angle/angle matrices.

## ADO Calibration

`R_ADO=Iγ(40° or 140°)/Iγ(90°)` with all-angle gates. Typical values are `1.2` for stretched quadrupole and `≈0.8` for pure dipole transitions.

## Data Products

- revised A-F scheme with more than 40 new transitions;
- coincidence/intensity/energy-sum placements;
- ADO multipolarities and spin-parity assignments;
- energy, `S(I)`, ratio and alignment comparisons.

## Known Limitations

No polarization or lifetime measurement. Weak transitions give uncertain ADO values and several parenthesized spin/parity assignments. Configuration/chirality conclusions rely on earlier calculations and neighboring systematics.

## Sources

- [[wang-2013-high-spin-104ag]] W13-1 to W13-15; PDF pp.1-8.

## Evolution Log

- 2026-08-11: created from Wang 2013 experiment details.

## 相关研究与核验线索

- **¹⁰⁴Ag 的 ADO 标定与带指认**　学位论文给出 50 MeV ¹¹B 束实验的角组和 ¹⁰⁴Ag 各带指认。复核 A、B 带跃迁时，应使用银核数据对应的 ADO 标定值，避免混用同文的锆核参照值。 [[wang-2014-high-spin-104ag-91-92zr|王志刚（2014）]]
