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
