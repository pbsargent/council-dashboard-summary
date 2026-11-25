// Offline aggregate-only fixture: missing file fields must never render as zeros.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
function el() {
  return {children: [], textContent: '', value: '', hidden: true, handlers: {},
    append(...c) { this.children.push(...c); }, replaceChildren(...c) { this.children = c; },
    setAttribute() {}, addEventListener(n, f) { this.handlers[n] = f; },
    createTHead() { const e = el(); this.children.push(e); return e; },
    createTBody() { const e = el(); this.children.push(e); return e; },
    insertRow() { const e = el(); this.children.push(e); return e; }};
}
const nodes = {};
const source = {source_kind: 'movo_file', observed_end: '2026-11-23T06:02:00-06:00', posted_at: '2026-11-23T06:05:00-06:00',
  not_stated: ['All By program view', 'Joining all-councils comparisons'], not_checkable: ['Nov 30 trend endpoint (no Daily history row for the capture date)'],
  cohorts: ['Nov 30', 'Dec 31', 'All'].map(label => ({label, audience: [10, 2], council: [20, 3],
    history: label === 'All' ? [] : [['2026-11-22', null]],
    districts: [['Example', 10, 2]], programs: label === 'All' ? [] : [['Example', 10, 2, null, null, null, null]]})),
  approximate_status: [['Nov 30', null, null, null], ['Dec 31', null, null, null]],
  pin: [50, 40, 30], joining: [['National', 10, .5, null, .6, null], ['Council', 2, .5, null, .6, null]]};
const context = {window: {MOVO_PERFORMANCE: source}, document: {getElementById: id => nodes[id] ||= el(), createElement: el},
  Intl, Date, Option: function(label, value) { return {label, value}; }};
context.document.getElementById('performance-cohort').value = 'All';
const empty = () => ({district:'Example',cohort:'2026-11',due:20,renewed:3,said_no:2,undecided:5,not_reached:10});
source.renewals_sheet={observed_at:'2026-11-23T06:00:00-06:00',source_updated_at:'2026-11-23T06:01:00-06:00',data_through:null,
 total_due:[{cohort:'2026-11',observed_at:'2026-11-23T05:59:00-06:00',due:30,renewed:4,in_outreach:20,not_in_outreach:10,said_no:null}],
 districts:[empty()],outreach:[{district:'Example',due:20,messaged:15,not_messaged:null,replied:5,after_message:2,before_message:1}],
 reasons:[{district:'Example',cohort:'2026-11',said_no:2,adults_said_no:null,youth_said_no:null,cost:null}]};
source.source_status={performance:'fresh',renewals_sheet:'carried-forward'};
context.document.getElementById('renewals-sheet-cohort').value='All';
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../movo-performance.js'),'utf8'),context);
const primary=nodes['performance-kpis'].children;
vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../movo-renewals.js'),'utf8'),context);
const text=e=>typeof e==='string'?e:(e.textContent||'')+(e.children||[]).map(text).join(' ');
assert.match(text(nodes['renewals-sheet-total']),/30.*4.*20.*10.*Not stated/);
assert.match(text(nodes['renewals-sheet-outreach']),/15.*Not stated.*5/);
assert.match(text(nodes['renewals-sheet-reasons']),/Not stated/);
assert.match(nodes['performance-status'].textContent,/Carried forward: Renewals Sheet/);
assert.equal(nodes['performance-kpis'].children,primary);
assert.equal(nodes['renewals-sheet-content'].hidden,false);
nodes['renewals-sheet-cohort'].value='12';nodes['renewals-sheet-cohort'].handlers.change();
assert.equal(nodes['renewals-sheet-districts'].children.length,0);
console.log('Independent Sheet populations, missing values, carry notice and cohort filtering passed.');
