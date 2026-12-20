import test from 'node:test';
import assert from 'node:assert/strict';
import {history, measures} from '../site/measures.js';

const source = 'https://example.org/synthetic';
const decision = {date:'2024-01-01',source};
const implementation = {date:'2024-06-01',source};
const before = {date:'2024-02-01',indicator:'Verkehr',unit:'Kfz/h',value:100,source};
const after = {...before,date:'2024-09-01',value:81};
const a = {id:'a',title:'Querung',decision,implementation,before,after};
test('Zwei Maßnahmen desselben Vorgangs haben unabhängige Nachweise', () => {
  const [first, second] = history([a,{id:'b',title:'Markierung',decision}]);
  assert.match(first.outcome, /-19/);
  assert.equal(second.status,'Umsetzung nicht belegt');
  assert.equal(first.events[1].label,'Vorher');
  assert.throws(() => history([a,a]));
  assert.throws(() => history([{...a,decision:null}]));
  assert.throws(() => history([{...a,decision:after}]));
  assert.throws(() => history([{...a,after:{...after,unit:'km'}}]));
  assert.throws(() => history([{...a,decision:{...decision,source:''}}]));
});

test('Guerickestraße dokumentiert zwei beschlossene Maßnahmen ohne Umsetzungsbehauptung', () => {
  const pilot = history(measures.get('hannover-sim:15-2061-2026'));
  assert.equal(pilot.length, 2);
  for (const item of pilot) {
    assert.equal(item.events.length, 1);
    assert.equal(item.events[0].date, '2026-11-12');
    assert.equal(item.status, 'Umsetzung nicht belegt');
  }
});
