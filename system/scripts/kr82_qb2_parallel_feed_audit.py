"""Audit the published evidence boundary for the 82Kr QB2 16+ feeders."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2024-82kr-antimagnetic-rotation.pdf'
EXPECTED='636b96d52f8f6df7bf03f52b7c826ab34711d22478f5f77690d61f599b104159'
def run():
 d=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
 if d!=EXPECTED: raise ValueError('QB2 source hash changed')
 lines=[1173.0,1354.0,1740.0,1853.0]; rdco=[.90,.88,.96,.86]; intens=[3.2,2.9,2.4,1.9]
 return {'input_sha256':d,'feeders_keV':lines,'relative_intensity_percent':intens,'RDCO':rdco,'published_relation':'four feeders are reported mutually non-coincident and coincident with the lower QB1 cascade','inference_boundary':['placement supports parallel feeding into the 16+ level','absence of mutual coincidence does not prove independent parent states','no per-feeder sidefeeding covariance or event counts are published'],'scope':'published coincidence statement and table audit only'}
if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
