const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const source = fs.readFileSync('characters2d.js', 'utf8');
const context = { console };
vm.createContext(context);
vm.runInContext(source, context);
const list = context.OXYGEN_2D_CHARACTERS;
assert.strictEqual(list.length, 70, 'expected 70 2D character presets');
assert.strictEqual(new Set(list.map(x => x.id)).size, 70, 'character IDs must be unique');
assert.strictEqual(list[0].id, 'oxygen2d_hero', 'main mascot must be the first preset');
for (const p of list) {
  assert.ok(p.palette.skin && p.palette.hair && p.palette.outfit, p.id);
  assert.ok(p.age_group && p.presentation && p.hair && p.outfit, p.id);
}
assert.strictEqual(typeof context.drawOxygenCharacter2D, 'function');
console.log('OXYGEN_2D_CHARACTER_LIBRARY_OK', list.length);
