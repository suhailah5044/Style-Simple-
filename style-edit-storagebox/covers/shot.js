// Screenshot each cover HTML at 1080x1920.
const {chromium}=require('playwright');
const [dir,out,...names]=process.argv.slice(2);
(async()=>{
 const b=await chromium.launch({args:['--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 for(const n of names){
  await p.goto(`file://${dir}/${n}.html`);
  await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({path:`${out}/${n}.jpg`,type:'jpeg',quality:92});
 }
 await b.close();
})();
