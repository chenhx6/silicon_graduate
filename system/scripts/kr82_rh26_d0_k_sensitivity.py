"""K-projection sensitivity of the 82Kr 716-keV E1 dipole moment."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'raw/papers/gpt/query/20261208-pado-se-response/rahaman-2026-82kr-article.pdf'
EXPECTED='a6fc184d77757abb26204817ea8bde8e335051176e34e5425c29887bbbcbb906'
def run():
 d=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
 if d!=EXPECTED: raise ValueError('RH26 source hash changed')
 base=.0683
 return {'input_sha256':d,'published_D0_e_fm':base,'published_projection':{'I':10,'K':4},'K_sensitivity':{str(k):base*4/k for k in (3,4,5)},'B_E1_Wu_times_1e4':1.33,'scope':'projection sensitivity only; no re-fit of B(E1) or K assignment'}
if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
