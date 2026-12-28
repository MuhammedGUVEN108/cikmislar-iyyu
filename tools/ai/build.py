"""AI desteği metinlerinden js/data/archive/ai-support-2025-2026-kurul-3.js üretir. Dış servis çağırmaz."""
import json,re,sys,pathlib
H=pathlib.Path(__file__).parent;S=H.parents[1]
raw=(S/'js/data/archive/questions-2025-2026-kurul-3.js').read_text('utf-8')
Q={(q['session'],q['number']):q for q in json.loads(raw[raw.index('['):raw.rindex(']')+1])}
X={(1,4):'Protein yetersizliğinin yaygınlığı da tartışmalı.',(1,19):'Reseptörün yeri steroid türüne göre değişir; glukokortikoid reseptörü sitoplazmadadır.',
(1,32):'C şıkkındaki eşleştirme de yanlış görünüyor.',(1,37):'C şıkkı da liraglutidi değil doğal GLP-1’i anlatıyor.',(1,41):'Güncel serilerde fundik gland polipleri de en sık olarak bildiriliyor.',
(1,51):'Hiperplastik polip ile tübüler adenomun sıklığı kaynağa göre değişiyor.',(2,10):'V. ifade serbest yaşayan patojen amipleri dışlıyor.',(2,19):'A ve D şıkları da uygunsuz ADH sendromuna uymuyor.',(2,21):'Diğer enzim eksiklikleri de aynı hastalığa yol açabilir.'}
E={}
for f in ('oturum1-a.txt','oturum1-b.txt','oturum2.txt'):
    for b in (H/f).read_text('utf-8').split('\n#'):
        L=b.strip().lstrip('#').split('\n');m=re.fullmatch(r'(\d)-(\d+) ([A-E])',L[0]);k=(int(m[1]),int(m[2]));q=Q[k]
        assert k not in E and k not in X,k
        assert q['sourceKeys']==[m[3]],(k,'anahtar uyuşmuyor')
        assert [l[0] for l in L[1:]]==list('SABCDETT') and all(l[1]==' ' and len(l)>12 for l in L[1:]),(k,L)
        g=dict(l[2:].split('=',1) for l in L[7:]);assert len(g)==2,k
        E[k]=dict(summary=L[1][2:],options=[dict(label=l[0],optionText=o['text'],isCorrect=l[0]==m[3],reason=l[2:]) for l,o in zip(L[2:7],q['options'])],terms=list(g),glossary=g)
miss=set(Q)-set(E)-set(X);assert not miss,sorted(miss)
assert set(X)<=set(Q)
man=dict(total=len(Q),supported=len(E),excluded=[dict(id=Q[k]['id'],reason=v) for k,v in X.items()])
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
(S/'js/data/archive/ai-support-2025-2026-kurul-3.js').write_text('// AI üretimi açıklamalar; kaynak soru ve anahtarları değiştirmez.\nwindow.ARCHIVE_EXPLANATIONS={\n'+',\n'.join(j(Q[k]['id'])+':'+j(E[k]) for k in sorted(E))+'\n};\nwindow.ARCHIVE_AI_MANIFEST='+j(man)+';\n','utf-8',newline='\n')
print(len(Q),'soru,',len(E),'destekli,',len(X),'dışarıda')
