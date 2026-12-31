// node shots.mjs ENTRY COMP frame frame ... -> shots/*.png and thumb.png (set BR to headless Chromium)
import {bundle} from '@remotion/bundler';import {selectComposition,renderStill} from '@remotion/renderer';import {mkdirSync} from 'fs';
const [entry,id,...fr]=process.argv.slice(2);mkdirSync('shots',{recursive:true});
const u=await bundle({entryPoint:entry});const b=process.env.BR;
const c=await selectComposition({serveUrl:u,id,browserExecutable:b});
for(const f of fr.map(Number))await renderStill({composition:c,serveUrl:u,frame:f,output:`shots/${String(f).padStart(4,'0')}.png`,browserExecutable:b,scale:.4});
const t=await selectComposition({serveUrl:u,id:'Thumb',browserExecutable:b});await renderStill({composition:t,serveUrl:u,output:'thumb.png',browserExecutable:b});console.log(c.durationInFrames);
