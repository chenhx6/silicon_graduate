"""Conditional same-intrinsic-dipole ratio check for 79Se E1 branches."""
import hashlib
import json
from pathlib import Path
from itertools import product

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'raw/papers/gpt/query/20261208-pado-se-response/rajbanshi-2021-79se-article.pdf'
EXPECTED='f5fcc015a9aa8eaab31f248694214336e28722c8284e8c56e69070001f250da7'

def run():
    digest=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    if digest!=EXPECTED: raise ValueError('79Se source hash changed')
    i1,e1=1.1,0.2; i2,e2=16.1,1.4; e_low=691.0; e_high=1626.6
    center=i1/i2*(e_high/e_low)**3
    endpoints=[a/b*(e_high/e_low)**3 for a,b in product([i1-e1,i1,i1+e1],[i2+e2,i2,i2-e2])]
    expected_cg=33/26
    return {'input_sha256':digest,'I_691':[i1,e1],'I_1626':[i2,e2],'center_B_E1_ratio':center,'marginal_endpoint_range':[min(endpoints),max(endpoints)],'expected_angular_factor_ratio':expected_cg,'scope':'conditional pure-E1, common K and shared intrinsic dipole. Marginal endpoints do not include covariance.'}
if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
