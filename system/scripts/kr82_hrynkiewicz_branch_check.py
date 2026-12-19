"""Reproduce the 2172-keV branch ratio from Hrynkiewicz et al. 1970."""
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
INPUT="raw/papers/gpt/query/20261220-kr82-hrynkiewicz-1970/hrynkiewicz-1970-82rb-decay.pdf"

def main():
    digest=hashlib.sha256((ROOT/INPUT).read_bytes()).hexdigest()
    if digest != "5a3fe48f3c27f801b48eee853308df25ac10ac929417b8f4c36a3fa256ee0d78":
        raise ValueError("unexpected Hrynkiewicz source version")
    # Hrynkiewicz Table I and pp.505-506. The 2.2 component is the
    # 696.9-keV 2172->1475 branch. The 10.0 component is the
    # 698.1-keV 1475->776 branch. The 1395.5 line is 2172->776.
    low_e, low_i, low_u = 696.9, 2.2, 0.7
    high_e, high_i, high_u = 1395.5, 37.8, 4.0
    ratio=(high_e/low_e)**5*low_i/high_i
    lows=(high_e/low_e)**5*max(0,low_i-low_u)/(high_i+high_u)
    highs=(high_e/low_e)**5*(low_i+low_u)/max(1e-12,high_i-high_u)
    return {
      "source": INPUT, "source_sha256": digest,
      "locators": ["PDF p.505 Table I", "PDF pp.505-506 Figs.4-5 and Sec.3.2.2"],
      "inputs": {"weak_696_9_keV": [low_e,low_i,low_u], "strong_1395_5_keV": [high_e,high_i,high_u], "relative_698_1_component": [10.0,1.0]},
      "ratio_definition": "B(E2;2172->1475)/B(E2;2172->776) = (1395.5/696.9)^5 * I(696.9)/I(1395.5)",
      "ratio": ratio, "marginal_endpoint_sensitivity": [lows, highs],
      "interpretation_boundary": "The weak and strong components are assigned by coincidence gates. No joint covariance or raw peak-fit inputs are available.",
    }
if __name__=="__main__": print(json.dumps(main(),indent=2,ensure_ascii=False))
