"""Conditional upper bound for an unobserved 142Sm IV-band cross-E2."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2014-142sm-article.pdf'
EXPECTED='d531e93c3a7aa434c26095d053fb4372131f6dfbc15e7da1be9bfff42c624a65'
def run():
 d=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
 if d!=EXPECTED: raise ValueError('142Sm source hash changed')
 wu=5.94e-6*142**(4/3); out=[]
 for tau in (1.08,0.82):
  b=0.0816/(1.121**5*tau);out.append({'tau_ps':tau,'B_E2_e2b2':b,'B_E2_Wu':b/wu})
 return {'input_sha256':d,'E_gamma_MeV':1.121,'rate_contract':'B(E2) <= 0.0816/(E^5 tau_ps) e2b2','B_Wu_e2b2':wu,'bounds':out,'reference_I_band_B_E2_Wu':194,'scope':'conditional upper bound, no branch detection significance'}
if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
