"""Energy-only wobbling-energy audit for 82Kr TW1, SP and TW2."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2025-82kr-article.pdf'
EXPECTED='f2f4f7d0c0f4b38e7bb1f55f3e6675da4f3b581e1b2a5994bcd33f48648a7db3'
def run():
 d=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
 if d!=EXPECTED: raise ValueError('TW2 source hash changed')
 qb={8:3462.2,10:4610.0,12:5993.0,14:7487.3,16:8960.3}
 tw1={9:4896.5,11:6010.2,13:7342.2,15:8724.2}; sp={9:5012.3,11:6261.4,13:7671.2,15:9187.3}; tw2={10:6476.4,12:7532.4,14:8801.3}
 def wobble(band): return {i:band[i]-(qb[i-1]+qb[i+1])/2 for i in band}
 return {'input_sha256':d,'TW1_Ewob_keV':wobble(tw1),'SP_Ewob_keV':wobble(sp),'TW2_same_spin_offset_keV':{i:tw2[i]-qb[i] for i in tw2},'scope':'energy comparison only; different definitions for odd and even sequences are kept separate'}
if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
