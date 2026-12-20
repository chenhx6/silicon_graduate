#!/usr/bin/env python3
"""Bound the TW2 1269/1271 keV line-separation scale using Digital INGA references.

This is a response-scale calculation only.  It does not estimate the mixture
fraction in the 82Kr data because the local peak shape, gate weights, and
covariance are unavailable.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REVIEW = ROOT / "raw/papers/gpt/query/20261208-pado-se-response/palit-dey-kundu-2025-digital-inga.pdf"
TW2 = ROOT / "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf"
TW2_SUPPLEMENT = ROOT / "raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-supplement.pdf"
SAHA = ROOT / "raw/papers/gpt/query/20261212-se-inga-angle-acceptance/saha-2016-iop.pdf"
OUTPUT = ROOT / "outputs/l4/20261220-kr82-digital-inga-resolution-boundary.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def gaussian_overlap(separation_kev: float, fwhm_kev: float) -> float:
    sigma = fwhm_kev / (2.0 * math.sqrt(2.0 * math.log(2.0)))
    return math.exp(-(separation_kev**2) / (4.0 * sigma**2))


def main() -> None:
    lower_kev = 1269.0
    upper_kev = 1271.1
    separation_kev = round(upper_kev - lower_kev, 1)
    reference_fwhm_kev = 2.4
    fwhm_cases = [2.2, 2.4, 2.8, 3.0]
    saha_a = 27.7
    saha_sigma_kev = math.sqrt((lower_kev + upper_kev) / 2.0) / saha_a
    saha_fwhm_kev = 2.0 * math.sqrt(2.0 * math.log(2.0)) * saha_sigma_kev

    result = {
        "analysis_type": "response-scale-boundary",
        "status": "conditional-proxy",
        "inputs": {
            "line_1_kev": lower_kev,
            "line_2_kev": upper_kev,
            "line_separation_kev": separation_kev,
            "digital_inga_typical_in_beam_fwhm_kev": reference_fwhm_kev,
            "fwhm_cases_kev": fwhm_cases,
        },
        "derived": {
            "separation_over_reference_fwhm": separation_kev / reference_fwhm_kev,
            "equal_gaussian_overlap_proxy_at_reference_fwhm": gaussian_overlap(
                separation_kev, reference_fwhm_kev
            ),
            "equal_gaussian_overlap_proxy_by_fwhm": {
                str(fwhm): gaussian_overlap(separation_kev, fwhm)
                for fwhm in fwhm_cases
            },
            "saha_2016_sigma_model_a_keV_minus_half": saha_a,
            "saha_2016_sigma_model_at_mid_energy_kev": saha_sigma_kev,
            "saha_2016_sigma_model_fwhm_at_mid_energy_kev": saha_fwhm_kev,
            "equal_gaussian_overlap_proxy_at_saha_2016_sigma_model": gaussian_overlap(
                separation_kev, saha_fwhm_kev
            ),
        },
        "interpretation": {
            "supports": [
                "The line spacing is of the same order as the cited typical in-beam resolution.",
                "A local two-peak response model is required before assigning 1271.1-keV area.",
            ],
            "does_not_establish": [
                "The Gaussian overlap proxy is not a measured contamination fraction.",
                "The cited typical resolution is not the 82Kr run-specific local FWHM.",
                "The Saha 2016 sigma(E) model is a detector-simulation proxy, not a TW2 run fit.",
                "No TW2 gate weight or peak-area covariance is inferred.",
            ],
        },
        "sources": {
            str(REVIEW.relative_to(ROOT)): sha256(REVIEW),
            str(TW2.relative_to(ROOT)): sha256(TW2),
            str(TW2_SUPPLEMENT.relative_to(ROOT)): sha256(TW2_SUPPLEMENT),
            str(SAHA.relative_to(ROOT)): sha256(SAHA),
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
