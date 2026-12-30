import {bundle} from '@remotion/bundler';import {selectComposition,renderStill,ensureBrowser} from '@remotion/renderer';
const u=await bundle({entryPoint:'./src/index.tsx'});const b=process.env.BR;
const c=await selectComposition({serveUrl:u,id:'Piano',browserExecutable:b});
for(const f of process.argv.slice(2).map(Number))await renderStill({composition:c,serveUrl:u,frame:f,output:`shots/${String(f).padStart(4,'0')}.png`,browserExecutable:b,scale:.4});
const t=await selectComposition({serveUrl:u,id:'Thumb',browserExecutable:b});await renderStill({composition:t,serveUrl:u,output:'thumb.png',browserExecutable:b});console.log(c.durationInFrames);
