// Update public contact details in checked-in static output at deployment.
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { resolve, extname } from 'node:path';

const oldAddress = 'wetakefwd@gmail.com';
const contactAddress = 'info@wetakefwd.online';
const extensions = new Set(['.html', '.js', '.txt', '.json', '.xml']);
const root = resolve(process.argv[2] || 'dist');
const homepage = resolve(root, 'index.html');
const originalHome = readFileSync(homepage, 'utf8');
if (!originalHome.includes('mailto:' + oldAddress) && !originalHome.includes('mailto:' + contactAddress)) {
  throw new Error('Contact address missing from homepage; check the static output.');
}

function update(directory) {
  let count = 0;
  for (const entry of readdirSync(directory, { withFileTypes: true })) {
    const path = resolve(directory, entry.name);
    if (entry.isDirectory()) {
      count += update(path);
    } else if (entry.isFile() && extensions.has(extname(entry.name))) {
      const before = readFileSync(path, 'utf8');
      if (!before.includes(oldAddress)) continue;
      writeFileSync(path, before.replaceAll(oldAddress, contactAddress), 'utf8');
      count++;
    }
  }
  return count;
}

console.log('Updated public contact text in ' + update(root) + ' static files.');
