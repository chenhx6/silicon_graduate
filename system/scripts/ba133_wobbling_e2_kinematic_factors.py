"""Kinematic E^5 factors for selected 133Ba wobbling links."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'raw/papers/2021_Rojeeta Devi et al_Observation of multiphonon transverse wobbling in 133Ba.pdf'
EXPECTED='FB6EA8474676875752CA83399E8F27AA792AA07643C5FA962FE44CAB1AE0697B'.lower()
def run():
 d=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
 if d!=EXPECTED: raise ValueError('133Ba source hash changed')
 pairs={'457.6_vs_646.6':(646.6,457.6),'743.4_vs_600.0':(600.0,743.4),'812.0_vs_650.0':(650.0,812.0)}
 return {'input_sha256':d,'factors':{k:(a/b)**5 for k,(a,b) in pairs.items()},'unmeasured_links_keV':[146.3,219.2],'scope':'kinematic E^5 factor only; no claim about intrinsic matrix elements'}
if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
