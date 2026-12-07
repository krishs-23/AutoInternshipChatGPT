const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
// Expose the actual pure matching function in an isolated VM, without changing the extension API.
const source = fs.readFileSync(path.join(__dirname, '../autointernship/autofill.js'), 'utf8').replace(
  'globalThis.__autointernship = { fill, clear: clearMarks };',
  'globalThis.testExports = { pickOption };'
);
const context = {};
vm.createContext(context);
vm.runInContext(source, context);
const pick = (value, texts) => context.testExports.pickOption(texts.map((text, i) => ({text, val: String(i)})), {value, rule: {exactGraduation: true}});
test('does not pick a neighboring graduation year', () => assert.equal(pick('2029', ['2027', '2028']), null));
test('does not fuzzy-match the same month in a wrong year', () => assert.equal(pick('December 2029', ['December 2028']), null));
test('keeps exact graduation year', () => assert.equal(pick('2029', ['2028', '2029']).text, '2029'));
test('accepts equivalent month abbreviation', () => assert.equal(pick('Dec 2029', ['December 2029']).text, 'December 2029'));
test('leaves ambiguous ranges for review', () => assert.equal(pick('December 2029', ['2028–2029']), null));
test('ordinary yes/no remains supported', () => assert.equal(context.testExports.pickOption([{text:'Yes',val:'yes'},{text:'No',val:'no'}], {yesno:'no',value:'No'}).text, 'No'));
