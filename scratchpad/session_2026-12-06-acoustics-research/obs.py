import subprocess,json,sys
S='session_2026-12-06-acoustics-research'
def obs(ref,surf,lang,loc,quote):
    r=subprocess.run(['python3','scripts/db.py','observe-term','--ref-id',ref,'--surface-form',surf,'--language',lang,'--locator',loc,'--context-quote',quote,'--session',S],capture_output=True,text=True)
    out=r.stdout+r.stderr
    try: d=json.loads(out[out.index('{'):out.rindex('}')+1]); print(ref,surf,'->',d.get('observation_id'),d.get('created'))
    except Exception: print('ERR',ref,surf,out[-300:])
O=[
('REF-01048','reverberation time','EN','sec. 1.5.2, p.33','Table 6 contains the maximum mid-frequency reverberation time requirements.'),
('REF-01048','indoor ambient noise level','EN','sec. 1.1.1, p.19','Table 1 specifies upper limits for indoor ambient noise levels in terms of LAeq,30mins'),
('REF-01048','Sound absorption in corridors and stairwells','EN','sec. 1.7','The objective is to absorb sound in corridors, entrance halls and stairwells'),
('REF-01049','aire d’absorption équivalente','FR','p.18','La réglementation impose une aire d’absorption équivalente au moins égale au quart de la surface au sol'),
('REF-01049','temps de réverbération','FR','p.14','durée du temps de réverbération ni trop courte, ni trop longue'),
('REF-01050','efterklangstid','SV','2 kap. 9 §, p.8','De ljudegenskaper som ska beaktas är'),
('REF-00578','reverberation times (RTs)','EN','abstract (PMID 27244568)','listened in classroom RTs of 0.3, 0.6, and 0.9 s'),
('REF-00578','speech-to-noise ratios','EN','abstract (PMID 27244568)','across ranges of reverberation times (RTs) and speech-to-noise ratios'),
('REF-01044','reverberation','EN','abstract (PMID 22215040)','to evaluate reverberation and noise effects on speech recognition'),
('REF-01046','reverberation times (RT)','EN','Q2.6','high reverberation times (RT), low speech clarity (C50)'),
('REF-01046','speech clarity (C50)','EN','Q2.6','low speech clarity (C50)'),
('REF-01045','reverberation time','EN','abstract','target values of 0.6 – 0.7 s for the reverberation time in unoccupied state'),
('REF-01045','A-weighted background noise levels','EN','abstract','35 dBA for A-weighted background noise levels in classroom'),
('REF-01047','reverberation time','EN','sec. 3.1','The design of a space can have a big impact on'),
]
for o in O: obs(*o)
