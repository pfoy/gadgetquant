import {readFileSync} from 'node:fs';
import {buildSync} from 'esbuild';
import {resolve} from 'node:path';

// Vite extracts common calculator functions when a second page uses them.
// Bundle the actual emitted client and its local imports for the VM fixture.
export function renderedModule(html,marker){
  for(const [,attrs,inline] of html.matchAll(/<script type="module"([^>]*)>(.*?)<\/script>/gs)){
    const src=attrs.match(/src="(\/_astro\/[^"]+)"/);
    const code=src?readFileSync('dist'+src[1],'utf8'):inline;
    if(!code.includes(marker)) continue;
    return buildSync({stdin:{contents:code,resolveDir:resolve('dist/_astro')},
      bundle:true,format:'iife',write:false}).outputFiles[0].text;
  }
  throw Error('Missing client for '+marker);
}
