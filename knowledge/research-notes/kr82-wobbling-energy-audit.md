---
type: research-note
title: "⁸²Kr TW1、SP 与 TW2 能谱摆动能量的非唯一性审计"
aliases: [82Kr Ewob energy audit, 82Kr TW1 SP TW2 energy]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rajbanshi-2025-82kr-two-neutron-wobbling]
created_from: "bounded energy-systematics audit"
promotion_target: kr82-critical-point-antimagnetic-rotation-and-wobbling
nuclei: [82Kr]
observables: [wobbling-energy, level-energy, band-spacing]
tags: [82kr, wobbling, energy-systematics, signature-partner]
---

# ⁸²Kr 的递减 wobbling energy 能否单独识别 TW2？

## Research Trigger

2025 年论文把 TW1、TW2 的 wobbling energy 递减作为横向多声子摆动的重要能谱判据。需要把 TW1 与竞争旋称伙伴 SP 用完全相同的 QB1 参照重算，检查递减是否具有唯一性。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| E82-1 | experimental-fact | direct | 2025 PRC 111 L061301 Fig.1 and Table II | QB1, TW1, SP and TW2 energies are listed in the same proposed level scheme. |
| E82-2 | our-inference | direct | `system/scripts/kr82_wobbling_energy_audit.py` | TW1 `E_wob` decreases 860.4→500.4 keV, but SP also decreases 976.2→931.1→963.5 keV. |
| E82-3 | our-inference | indirect | same script | TW2 same-spin offsets from QB1 decrease 1866.4→1539.4→1314.0 keV, but this is not the same odd-spin `E_wob` definition. |

## Provisional Reasoning

The decreasing TW1 sequence is compatible with transverse wobbling, but the SP sequence also changes with spin in the same broad direction. Therefore the energy trend is supportive only when combined with polarization-selected E2 links and relative electromagnetic strengths. TW2's even-spin offset is useful as a trend descriptor, but it cannot be directly compared to the odd-spin wobbling energy without a common model definition.

## Assumptions

The energy centers are taken from the published level scheme. No uncertainty propagation, band reordering or model fit is performed. QB1 is used as the zero-phonon reference for all sequences, with the published odd-spin and even-spin definitions kept separate.

## Competing Explanations

Rotational alignment, signature-partner spacing and configuration changes can produce decreasing level offsets. A decreasing energy difference alone cannot distinguish TW2 from SP mixing or another intrinsic sequence.

## Transfer Conditions

This audit transfers to ⁸²Kr level-systematics comparisons only. It does not transfer the numerical offsets to other nuclei or replace the electromagnetic evidence.

## Failure Conditions

If later level assignments, excitation energies or band identities change, all offsets must be recomputed. If an analysis uses a different wobbling-energy definition, the sequences cannot be compared directly.

## Open Questions

The next discriminator is a joint profile using polarization-selected E2 fractions, same-parent branching, absolute lifetime and the SP competing band.

## Falsification or Reverse Tests

A joint analysis that retains SP and TW1/TW2 as competing bands and uses polarization-selected electromagnetic branches can falsify the energy-only trend interpretation if the competing band explains the same offsets without wobbling-specific strength behavior.

## Promotion or Rejection History

2026-12-19，保留为 provisional energy-only audit. The decreasing trend supports but does not uniquely identify TW2.
