const {chromium}=require('playwright-core')
const fs=require('node:fs')
const assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME || '/usr/bin/google-chrome'})
 try{
 const page=await browser.newPage({viewport:{width:960,height:1292},reducedMotion:'reduce',deviceScaleFactor:1.5})
 for(const file of fs.readdirSync('assets').filter(f=>f.endsWith('.svg'))){
  await page.setContent('<style>body{margin:0}</style>'+fs.readFileSync('assets/'+file,'utf8'))
  const check=await page.evaluate(()=>{
   const root=document.querySelector('svg')
   if(root.localName!=='svg'||document.querySelector('script,a,image,foreignObject,parsererror'))throw Error('Invalid SVG')
   const {width,height}=root.viewBox.baseVal
   for(const t of document.querySelectorAll('text,rect')){
    const b=t.getBBox()
    if(b.x<0||b.x+b.width>width||b.y<0||b.y+b.height>height)throw Error('Text overflow '+t.textContent)
   }
   return document.getAnimations().length
  })
  assert.equal(check,0)
  if(file==='profile.svg'){
   await page.screenshot({path:'assets/profile.png'})
   await page.emulateMedia({reducedMotion:'no-preference'})
   assert.ok(await page.evaluate(()=>document.getAnimations().length>20))
   await page.waitForFunction(()=>document.getAnimations().length===0,null,{timeout:4500})
   await page.emulateMedia({reducedMotion:'reduce'})
  }
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
