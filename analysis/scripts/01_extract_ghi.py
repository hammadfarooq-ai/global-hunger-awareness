"""Extract GHI Table 1.1 (by word coordinates) and Appendix B, then recompute every score.
GHI = 1/3 PoU/80 + 1/6 stunting/70 + 1/6 wasting/30 + 1/3 U5MR/35 (x100)  [GHI 2026, Appendix A]"""
import re, pathlib, shutil, subprocess, sys, pandas as pd, numpy as np, fitz
from registry import GHI_PDF
R=pathlib.Path(__file__).resolve().parents[2]; raw=R/'data/raw'; out=R/'data/processed'; Y=[2000,2006,2012,2018,2026]
out.mkdir(parents=True,exist_ok=True)
if not GHI_PDF: sys.exit('2026.pdf not found: put it in data/raw/ghi_2026/ (free download from globalhungerindex.org)')
for f,a,b in (('ghi_appendix_b',48,51),('ghi_appendix_c',52,52),('ghi_table_1_1',14,14)):  # page text, made once
    if (raw/f'{f}.txt').exists(): continue
    if not shutil.which('pdftotext'): sys.exit('pdftotext is needed (included in Git for Windows: run this in Git Bash)')
    subprocess.run(['pdftotext','-layout','-enc','UTF-8','-f',str(a),'-l',str(b),str(GHI_PDF),str(raw/f'{f}.txt')],check=True)
cl=lambda s:s.replace('\u00ad','')
B={}
def cell(x):
    x=x.replace('< ','<').strip()
    est='**' if x.endswith('**') else '*' if x.endswith('*') else ''
    x=x.rstrip('*')
    return (None,est) if x=='—' else ((2.5,'<2.5') if x=='<2.5' else (float(x),est))
C=r'(?:<\s?2\.5|—|\d+\.\d)\*{0,2}'
page=-1
for l in cl((raw/'ghi_appendix_b.txt').read_text(encoding='utf8')).split('\n'):
    if '\f' in l: pass
    if 'Child stunting' in l: block=('stunting','mortality')
    if 'Undernourishment' in l and 'wasting' in l: block=('undernourishment','wasting')
    m=re.match(rf'\f?\s*(.+?)\s+((?:{C}\s+){{9}}{C})\s*$',l)
    if m:
        v=[cell(x) for x in re.findall(C,m[2])]; d=B.setdefault(m[1].strip(),{})
        for k,b in enumerate(block):
            for i,y in enumerate(Y): d[(b,y)]=v[k*5+i]
print('Appendix B countries',len(B),'complete',sum(len(d)==20 for d in B.values()))
def calc(n,y,lo=False):
    d=B[n]; q=[d[(k,y)] for k in('undernourishment','stunting','wasting','mortality')]
    if any(a[0] is None for a in q): return None
    p=q[0][0]*(0.5 if q[0][1]=='<2.5' else 1)   # midpoint of 0-2.5 for censored cells
    return round((p/80/3+q[1][0]/70/6+q[2][0]/30/6+q[3][0]/35/3)*100,2)
# Table 1.1 published values: the text stream is row-ordered (rank+country, then five values)
txt=cl(fitz.open(GHI_PDF)[13].get_text('text')); (raw/'ghi_table_1_1_raw.txt').write_text(txt,encoding='utf8')
L=[l.strip() for l in txt.split('\n') if l.strip()]
V=re.compile(r'(<\s?5|—|≤ ?9\.9\*|\d+\.\d|10–19\.9\*|20–34\.9\*|35–49\.9\*)$')
pub={}; i=0
while i<len(L)-5:
    if not V.match(L[i]) and all(V.match(x) for x in L[i+1:i+6]):
        m=re.match(r'(?:(\d+|\*)\s+)?(.+)',L[i]); pub[m[2]]=(m[1],L[i+1:i+6]); i+=6
    else: i+=1
print('Table 1.1 rows',len(pub))
T=[]
for n in B:
    T.append([n]+[calc(n,y) for y in Y])
calcdf=pd.DataFrame(T,columns=['country']+[f'calc_{y}' for y in Y]).set_index('country')
alias={'Slovakia':'Slovakia'}
REG={}
def reg(name,txt):
    for c in txt.split('|'): REG[c.strip()]=name
reg('West Asia & North Africa',"Algeria|Bahrain|Egypt|Iran (Islamic Republic of)|Iraq|Jordan|Kuwait|Lebanon|Libya|Morocco|Oman|Qatar|Saudi Arabia|Syrian Arab Republic|Tunisia|Türkiye|United Arab Emirates|Yemen")
reg('Africa South of the Sahara',"Angola|Benin|Botswana|Burkina Faso|Burundi|Cabo Verde|Cameroon|Central African Republic|Chad|Comoros|Congo (Republic of)|Côte d'Ivoire|Dem. Rep. of the Congo|Djibouti|Equatorial Guinea|Eritrea|Eswatini|Ethiopia|Gabon|Gambia|Ghana|Guinea|Guinea-Bissau|Kenya|Lesotho|Liberia|Madagascar|Malawi|Mali|Mauritania|Mauritius|Mozambique|Namibia|Niger|Nigeria|Rwanda|Senegal|Sierra Leone|Somalia|South Africa|South Sudan|Sudan|Tanzania (United Rep. of)|Togo|Uganda|Zambia|Zimbabwe")
reg('South Asia',"Afghanistan|Bangladesh|Bhutan|India|Maldives|Nepal|Pakistan|Sri Lanka")
reg('East & Southeast Asia',"Cambodia|China|Fiji|Indonesia|Korea (DPR)|Lao PDR|Malaysia|Mongolia|Myanmar|Papua New Guinea|Philippines|Solomon Islands|Thailand|Timor-Leste|Viet Nam")
reg('Latin America & Caribbean',"Argentina|Bolivia (Plurinat. State of)|Brazil|Chile|Colombia|Costa Rica|Dominican Republic|Ecuador|El Salvador|Guatemala|Guyana|Haiti|Honduras|Jamaica|Mexico|Nicaragua|Panama|Paraguay|Peru|Suriname|Trinidad & Tobago|Uruguay|Venezuela (Boliv. Rep. of)")
PROV={'Slovakia':'Low','Nicaragua':'Moderate','Korea (DPR)':'Serious','Lesotho':'Serious','Burundi':'Alarming','South Sudan':'Alarming','Sudan':'Alarming','Yemen':'Alarming'}
sev=lambda v:'Low' if v<10 else 'Moderate' if v<20 else 'Serious' if v<35 else 'Alarming' if v<50 else 'Extremely alarming'
rows=[];long=[];bad=[]
for n in B:
    rk,v=pub.get(n,(None,['—']*5)); r=dict(country=n,region=REG.get(n,'Europe & Central Asia'))
    r['rank_2026']='1-24' if rk is None and v[4] in('<5','< 5') else (rk if rk and rk!='*' else '')
    for y,x in zip(Y,v):
        num=float(x) if re.fullmatch(r'\d+\.\d',x) else None
        r[f'ghi_{y}']=x; r[f'ghi_{y}_num']=num
        c=calcdf.loc[n,f'calc_{y}']
        if num is not None and pd.notna(c) and abs(num-c)>0.2: bad.append((n,y,num,c))
        if x.replace(' ','')=='<5' and pd.notna(c) and c>5.05: bad.append((n,y,x,c))
    r['severity_2026']=sev(r['ghi_2026_num']) if r['ghi_2026_num'] is not None else 'Low' if r['rank_2026']=='1-24' else PROV.get(n,'Not designated')
    r['provisional']=n in PROV; a,b=r['ghi_2018_num'],r['ghi_2026_num']; z=r['ghi_2000_num']
    r['change_2018_2026']=round(b-a,1) if a is not None and b is not None else None
    r['change_2000_2026']=round(b-z,1) if z is not None and b is not None else None
    rows.append(r)
    for (k,y),(val,f) in B[n].items(): long.append(dict(country=n,region=r['region'],indicator=k,reference_year=y,value=val,flag={'':'','*':'GHI estimate','**':'survey value','<2.5':'censored: below 2.5'}[f]))
df=pd.DataFrame(rows); df.to_csv(out/'ghi_scores_2026_edition.csv',index=False,encoding='utf-8-sig')
pd.DataFrame(long).to_csv(out/'ghi_indicators_long.csv',index=False,encoding='utf-8-sig')
calcdf.to_csv(R/'analysis/statistical_analysis/ghi_recomputed_scores.csv',encoding='utf-8-sig')
RG={'World':[28.2,25.1,20.1,17.6,18.1],'Africa South of the Sahara':[40.7,35.5,29.0,26.9,27.5],'South Asia':[37.5,34.2,29.0,24.7,23.5],'West Asia & North Africa':[18.1,15.3,13.5,11.9,12.5],'Latin America & Caribbean':[13.2,10.7,8.4,8.1,7.4],'Europe & Central Asia':[13.8,9.9,6.5,5.0,5.0],'East & Southeast Asia':[18.5,15.3,10.7,8.3,8.1]}
pd.DataFrame(RG,index=Y).T.rename_axis('region').to_csv(out/'ghi_regional_scores.csv',encoding='utf-8-sig')
print('unmatched',[n for n in pub if n not in B]); print('missing',[n for n in B if n not in pub])
print('scores >0.2 from recomputation:',bad)
print(df.severity_2026.value_counts().to_dict(), df.region.value_counts().to_dict(), df.ghi_2026_num.notna().sum())
u=df[(df.change_2018_2026.notna())]
print(u.nlargest(10,'change_2018_2026')[['country','change_2018_2026']].values.tolist()); print(u.nsmallest(10,'change_2018_2026')[['country','change_2018_2026']].values.tolist())
print('rose 2018-26 (score>5):',(u.change_2018_2026>0).sum())
