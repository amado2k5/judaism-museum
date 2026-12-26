#!/usr/bin/env node
// Builds the step 1 prototype into prototype/site/. Plain HTML, no dependency, no network, no clock.
//   node prototype/build.mjs
// It needs the repository religions-engine beside this one (for prototype-kit/ and ui/). The built site is
// committed, so that serving it needs nothing else.
import { readdirSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { writeSite, readJSON, searchIndex, copyTree } from '../../religions-engine/prototype-kit/kit.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const engine = join(here, '..', '..', 'religions-engine');
const content = (name) => readJSON(join(here, 'content', name + '.json'));
const pictures = existsSync(join(here, 'content', 'pictures.json')) ? Object.fromEntries(content('pictures').map((p) => [p.id, p])) : {};
const ctx = { content, pictures, here, engine };

const pages = {}, records = [];
for (const f of readdirSync(join(here, 'src', 'pages')).filter((n) => n.endsWith('.mjs') && !n.startsWith('._')).sort()) {
  const mod = await import(pathToFileURL(join(here, 'src', 'pages', f)).href);
  const out = mod.default(ctx);
  for (const [p, make] of Object.entries(out.pages || {})) { if (pages[p]) throw new Error(`two pages at ${p}`); pages[p] = make; }
  records.push(...(out.records || []));
}
ctx.records = records; // pages are made at write time, so a list page sees every record

const site = join(here, 'site');
const { written, placeholders } = writeSite(site, pages, { copy: [[join(here, 'assets'), 'assets'], [join(engine, 'ui'), 'ui']] });
copyTree(join(here, 'assets'), join(site, 'assets'));
writeFileSync(join(site, 'search-index.json'), JSON.stringify(searchIndex(records)));
writeFileSync(join(here, 'placeholders.json'), JSON.stringify(placeholders, null, 1) + '\n');
console.log(`${written.length} pages written, ${records.length} records in the search list, ${placeholders.length} placeholders (prototype/placeholders.json)`);
