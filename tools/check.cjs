// Veri ve değerlendirme denetimi: node tools/check.cjs
const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert');
const root=path.join(__dirname,'..'),ctx={console};ctx.window=ctx;vm.createContext(ctx);
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
for(const m of html.matchAll(/<script defer src="([^"?]+)/g)) if(!m[1].endsWith('app.js')) vm.runInContext(fs.readFileSync(path.join(root,m[1]),'utf8'),ctx);
const Q=ctx.QUESTION_DATA,C=ctx.QuizCore;let evals=0,graded=0;
assert.equal(new Set(Q.map(q=>q.id)).size,Q.length,'yinelenen kimlik');
for(const q of Q){
  assert(q.stem&&q.subject&&q.committee&&/^\d{4}-\d{4}$/.test(q.year)&&q.options.length>=2,q.id);
  for(const v of q.visuals) assert(fs.existsSync(path.join(root,v)),v);
  const key=C.gradingKey(q);if(key){graded++;assert(q.options.some(o=>o.label===key),q.id);}
  for(const o of q.options){const r=C.evaluate(q,o.label);evals++;assert.equal(r.result,key?(o.label===key?'correct':'wrong'):'review',q.id);}
}
console.log(`${Q.length} soru, ${graded} puanlı, ${evals} şık değerlendirmesi geçti`);
// AI desteği: kapsam, anahtar uyumu ve şık metni
const A=ctx.ARCHIVE_EXPLANATIONS,M=ctx.ARCHIVE_AI_MANIFEST;
if(A){
  const ex=new Set(M.excluded.map(x=>x.id)),aiYears=new Set(Q.filter(q=>A[q.id]).map(q=>q.year)),S=Q.filter(q=>aiYears.has(q.year)); // AI desteği yıl yıl eklenir
  for(const q of S){const d=A[q.id];assert.equal(!d,ex.has(q.id),'AI kapsamı '+q.id);if(!d)continue;
    assert(d.summary&&d.terms.length===2&&d.terms.every(t=>d.glossary[t]),q.id);
    assert.equal(d.options.length,q.options.length);
    d.options.forEach((o,i)=>{assert.equal(o.optionText,q.options[i].text,q.id);assert.equal(o.isCorrect,o.label===C.gradingKey(q),q.id);assert(o.reason,q.id);});}
  assert.equal(Object.keys(A).length+ex.size,S.length);
  console.log(`AI desteği: ${Object.keys(A).length} soru, ${ex.size} dışarıda, ${Q.length-S.length} soruda henüz yok`);
}
