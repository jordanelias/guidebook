import json,os
W=os.environ['W']; f=set()
for n in ('B2','V2','N2','B3'): f|={v['extraction_id'] for v in json.load(open(f'{W}/row_ids_{n}.json')).values() if 'figure_role' in v}
f|={423,5355,5365,5371,5372,5406,5409,5412,5422,5453,5459,5460,5484,5493,5497,5504,5506,5508,5520,5535,5539,5549,5570,5572,5573,5574}
print(*sorted(f))
