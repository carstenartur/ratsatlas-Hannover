// Reviewed entries keyed by the qualified Atlas record ID. Never infer completion from a vote.
export const measures = new Map();

function evidence(item) {
  if (!/^\d{4}-\d\d-\d\d$/.test(item.date) || !Number.isFinite(Date.parse(item.date))
      || !new Date(item.date).toISOString().startsWith(item.date)
      || new URL(item.source).protocol !== 'https:') throw new Error('Ungültiger Beleg');
  return item;
}

export function history(entries) {
  const ids = new Set();
  return entries.map(({id, title, decision, implementation, before, after}) => {
    if (!id?.trim() || !title?.trim() || ids.has(id)) throw new Error('Maßnahmenkennung prüfen');
    ids.add(id);
    const events = [];
    if (decision) events.push({...evidence(decision), label: 'Beschlossen'});
    if (implementation) {
      if (!decision || implementation.date < decision.date) throw new Error('Beschluss fehlt oder ist später');
      events.push({...evidence(implementation), label: 'Umgesetzt'});
    }
    let outcome = 'Keine vergleichbaren Messungen';
    if (before && after && implementation) {
      if (evidence(before).date >= implementation.date || evidence(after).date <= implementation.date
          || !before.unit?.trim() || before.unit !== after.unit || !before.indicator?.trim()
          || before.indicator !== after.indicator || ![before.value, after.value].every(Number.isFinite)) {
        throw new Error('Messungen nicht vergleichbar');
      }
      events.push({...before, label: 'Vorher'}, {...after, label: 'Nachher'});
      outcome = before.indicator + ' (' + before.unit + ') ' + before.value + ' → ' + after.value
        + ' · Änderung ' + (after.value - before.value).toLocaleString('de-DE') + ' · Ursache offen';
    }
    const status = implementation ? 'Umsetzung belegt' : decision ? 'Umsetzung nicht belegt' : 'Beschluss offen';
    return {id, title, status, outcome, events: events.sort((a,b) => a.date.localeCompare(b.date))};
  });
}

// The district council vote covers both actions. This source documents no field work.
const guerickeDecision = {
  date: '2026-11-12',
  source: 'https://e-government.hannover-stadt.de/lhhsimwebre.nsf/DS/15-2061-2026'
};
measures.set('hannover-sim:15-2061-2026', [
  {id:'klingerstrasse', title:'Mobile Rotlicht- und Geschwindigkeitskontrolle auf der Klingerstraße',
    decision:guerickeDecision},
  {id:'kubinhof', title:'Beidseitige Zickzackmarkierung in der Kurve am Kubinhof',
    decision:guerickeDecision}
]);
