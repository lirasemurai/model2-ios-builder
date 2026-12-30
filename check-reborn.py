"""Check the iPhone Metal variant against the public Reborn source."""
import hashlib
from pathlib import Path
src=Path('shaders_gen.h').read_text()
s=src.split('static const char k_ps_poly_msl[] =',1)[1].split('\nstatic ',1)[0].strip()
s=s[:s.index('    "        if ((in.in_var_TEXCOORD2.x & 16777216u)')] + s[s.index('    "        if (((in.in_var_TEXCOORD2.x >> 2u)'):]
s=s.replace(', const device type_StructuredBuffer_uint& opponent_atlas [[buffer(3)]]','')
assert 'opponent_atlas' not in s and s.endswith(';')
import ast
msl=ast.literal_eval('(\n'+s[:-1]+'\n)').encode()
print('iOS polygon shader SHA256',hashlib.sha256(msl).hexdigest())
assert hashlib.sha256(msl).hexdigest()=='c065aea48180af943096525fb4544dce7d3c4e8b1b1f4a7fcb15e68db280a47b'
Path('iphone.metal').write_bytes(msl)
