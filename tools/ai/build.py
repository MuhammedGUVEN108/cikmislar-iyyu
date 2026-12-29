"""AI desteği metinlerinden js/data/archive/ai-support-YIL-kurul-3.js dosyalarını üretir. Dış servis çağırmaz."""
import json,re,pathlib
H=pathlib.Path(__file__).parent;S=H.parents[1]
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
def load(y):
    raw=(S/f'js/data/archive/questions-{y}-kurul-3.js').read_text('utf-8')
    return {(q['session'],q['number']):q for q in json.loads(raw[raw.index('['):raw.rindex(']')+1])}
def build(y,files,X,same={},old=None):
    """same: bu yıldaki soru -> önceki yılda metni yazılmış aynı soru"""
    Q=load(y);E={};B={}
    for f in files:
        for b in (H/f).read_text('utf-8').split('\n#'):
            L=b.strip().lstrip('#').split('\n');m=re.fullmatch(r'(\d)-(\d+) ([A-E])',L[0]);k=(int(m[1]),int(m[2]))
            assert k not in B and k not in same,k
            B[k]=(m[3],L[1:])
    for k,o in same.items(): B[k]=old[o]
    for k,(key,L) in B.items():
        q=Q[k];assert k not in X,k
        assert q['sourceKeys']==[key],(k,'anahtar uyuşmuyor')
        assert [l[0] for l in L]==list('SABCDETT') and all(l[1]==' ' and len(l)>12 for l in L),(k,L)
        g=dict(l[2:].split('=',1) for l in L[6:]);assert len(g)==2,k
        E[k]=dict(summary=L[0][2:],options=[dict(label=l[0],optionText=o['text'],isCorrect=l[0]==key,reason=l[2:]) for l,o in zip(L[1:6],q['options'])],terms=list(g),glossary=g)
    miss=set(Q)-set(E)-set(X);assert not miss,sorted(miss)
    assert set(X)<=set(Q)
    man=dict(total=len(Q),supported=len(E),excluded=[dict(id=Q[k]['id'],reason=v) for k,v in X.items()])
    body='{\n'+',\n'.join(j(Q[k]['id'])+':'+j(E[k]) for k in sorted(E))+'\n}'
    if old is None: out='window.ARCHIVE_EXPLANATIONS='+body+';\nwindow.ARCHIVE_AI_MANIFEST='+j(man)+';\n'
    else: # ilk dosyadan sonra yüklenir, üzerine ekler
        out='Object.assign(window.ARCHIVE_EXPLANATIONS,'+body+');\n(m=>{const w=window.ARCHIVE_AI_MANIFEST;w.total+=m.total;w.supported+=m.supported;w.excluded.push(...m.excluded);})('+j(man)+');\n'
    (S/f'js/data/archive/ai-support-{y}-kurul-3.js').write_text('// AI üretimi açıklamalar; kaynak soru ve anahtarları değiştirmez.\n'+out,'utf-8',newline='\n')
    print(y,len(Q),'soru,',len(E),'destekli,',len(X),'dışarıda')
    return B
X25={(1,4):'Protein yetersizliğinin yaygınlığı da tartışmalı.',(1,19):'Reseptörün yeri steroid türüne göre değişir; glukokortikoid reseptörü sitoplazmadadır.',
(1,32):'C şıkkındaki eşleştirme de yanlış görünüyor.',(1,37):'C şıkkı da liraglutidi değil doğal GLP-1’i anlatıyor.',(1,41):'Güncel serilerde fundik gland polipleri de en sık olarak bildiriliyor.',
(1,51):'Hiperplastik polip ile tübüler adenomun sıklığı kaynağa göre değişiyor.',(2,10):'V. ifade serbest yaşayan patojen amipleri dışlıyor.',(2,19):'A ve D şıkları da uygunsuz ADH sendromuna uymuyor.',(2,21):'Diğer enzim eksiklikleri de aynı hastalığa yol açabilir.'}
X24={(1,23):'D vitamini de kalsiyum metabolizmasını etkiler; seçeneklerin hepsi etkilidir.',(1,40):'Güncel serilerde fundik gland polipleri de en sık olarak bildiriliyor.',
(1,53):'D ve E şıkları kaynakta aynı metindir.',(1,67):'C ve D şıkları kaynakta aynı metindir.',(1,69):'Von Meyenburg kompleksleri neoplazi değil duktal plak malformasyonu sayılır; B şıkkı daha uygun görünüyor.',
(2,47):'C şıkkındaki eğilim yaratan etkenlerin kaldırılması da birincil koruma sayılabilir.',(2,49):'Son sınıf öğrencilerinin programa katılımı kaynağa göre değişir.',(2,69):'V. ifade serbest yaşayan patojen amipleri dışlıyor.'}
SAME24={(1,21):(1,39),(1,39):(1,40),(1,41):(1,42),(1,42):(1,43),(1,51):(1,46),(2,58):(2,23),(2,64):(2,29),(2,68):(2,11),(2,70):(2,9),(2,72):(2,7),(2,75):(2,4)}
b25=build('2025-2026',('oturum1-a.txt','oturum1-b.txt','oturum2.txt'),X25)
build('2024-2025',('2024-2025-oturum1-a.txt','2024-2025-oturum1-b.txt','2024-2025-oturum2.txt'),X24,SAME24,b25)
if __name__=='__main__':
    a,b=load('2024-2025'),load('2025-2026')
    for k,o in SAME24.items():
        for x,z in zip(a[k]['options'],b[o]['options']):
            if x['text']!=z['text']: print('şık farkı',k,x['text'],'|',z['text'])
