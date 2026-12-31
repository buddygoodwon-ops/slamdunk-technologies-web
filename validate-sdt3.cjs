const fs = require('fs');
const h = fs.readFileSync('faq.html', 'utf8');
const re = /<script type="application\/ld\+json">([\s\S]*?)<\/script>/g;
let m, i = 0, ok = 0;
while ((m = re.exec(h)) !== null) {
  try {
    const j = JSON.parse(m[1]);
    console.log('block', i, 'OK', j['@type']);
    ok++;
  } catch (e) {
    console.log('block', i, 'PARSE ERROR:', e.message);
  }
  i++;
}
console.log('total blocks:', i, 'valid:', ok);
const sm = fs.readFileSync('sitemap.xml', 'utf8');
console.log('sitemap <loc> count:', (sm.match(/<loc>/g) || []).length);
console.log('sitemap has xml decl:', sm.startsWith('<?xml'));
const rb = fs.readFileSync('robots.txt', 'utf8');
console.log('robots lines:', rb.split('\n').length, 'has sitemap:', rb.includes('Sitemap: https://slamdunktechnologies.com/sitemap.xml'));
