"""Puts the saved text of REF-01018 together from tgd.txt (pages.py): doubtful OCR lines corrected against the page picture (FIX), the drawings' labels by eye (diagrams.txt)."""
import re, sys
Q="/tmp/claude-0/s/270341089238/scratchpad/"; W=__file__.rsplit("/",1)[0]
FIX=[("or ina\n","or in a\n"),("Protected Structure’;","Protected Structure9;"),("(lI) The going","(l) The going"),("(0) ","(o) "),("ILS. EN 1991-1- 1","I.S. EN 1991-1-1"),("level'* ","level14 "),("level’? ","level13 "),("If aglass","If a glass"),
 ("0°(the","0° (the"),("to 30°open","to 30° open"),("30°to 60°degrees","30° to 60° degrees"),('cycle"®','cycle15'),("Atleast one","At least one"),("(i) Ona major","(i) On a major"),("200 m?","200 m2"),("Aclear area","A clear area"),("(I) ","(l) "),("(Il) ","(l) "),("27(c)'®","27(c)18"),
 ("basin’?","basin19"),("bench’?","bench19"),("1.1.3.5 |","1.1.3.5"),("1.1.3.6 |","1.1.3.6"),("fora\n","for a\n"),("6440:19997\"","6440:199921"),("wnen","when"),("and160","and 160"),("to1600","to 1600"),("Aclearly","A clearly"),("Araised","A raised"),("AWC is","A WC is"),("centre®","centre3"),("On-Site","On–Site"),("left- hand","left-hand"),
 ("(f) preferable to have","(f) It is preferable to have"),("(c) clear manoeuvring space","(c) A minimum clear manoeuvring space"),("1.1.3.4 Access Routes","1.1.3.4 Ramped Access Routes"),("within the building and use the facilities;","within the building and use the building’s facilities;"),("institutional place of assembly® , shop’","institutional building5, place of assembly6, shop7"),("should be firm, durable, reasonably","should be firm, level13, durable, reasonably"),("ramp is greater than 2000 mm. A platform lift should conform to\nBS\n","ramp is greater than 2000 mm. A platform lift should conform to\nBS 6440:199912.\n"),("4:1989","4:1989"),("a Clear knee","a clear knee"),("a Stairway","a stairway")]
t=open(Q+"tgd.txt").read(); p=re.split(r"\[PDF page (\d+) of 180\]\n",t); P={int(p[i]):p[i+1].rstrip("\n") for i in range(1,len(p),2)}
blocks=[]
for l in open(W+"/diagrams.txt"):
    m=re.match(r"(\d+) (Diagram [\d()a-c]+)\|(.*)",l)
    if m: blocks.append([int(m[1]),m[2],m[3].strip(),""])
    else: blocks[-1][3]+=l
for n,d,res,txt in blocks:
    ls=P[n].split("\n"); i=[k for k,l in enumerate(ls) if l.startswith(d) and " are acceptable" not in l][-1]; print(n,ls[i][:60], sum(l.startswith(d) for l in ls))
    title=[ls[i]]+([ls[i+1]] if not ls[i+1].startswith("¦") and i+1<len(ls) and not re.match(r"[\d*]",ls[i+1]) else [])
    j=next((k for k in range(i+1,len(ls)) if ls[k].lstrip("¦? ").startswith(res)),None)
    if j is None: sys.exit(f"resume not found {n} {res}")
    P[n]="\n".join(ls[:i]+[re.sub(r"¦\??_? ?","",x) for x in title]+["[Labels of "+d+", read by eye from the page picture:]",txt.rstrip("\n"),"[End of "+d+"]"]+ls[j:])
out="\n\n".join(f"[PDF page {n} of 180]\n{P[n]}" for n in range(1,181))
out=re.sub(r"¦\?? ?","",out)
for a,b in FIX:
    if a not in out: print("unused fix",a)
    out=out.replace(a,b)
open(Q+"e6042db0542ad404-page-text.txt","w").write(out+"\n"); print(len(out))
