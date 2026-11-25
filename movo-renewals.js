(() => {
  'use strict';
  const node = id => document.getElementById(id);
  const model = window.MOVO_PERFORMANCE;
  const data = model?.renewals_sheet;
  const status = model?.source_status || {};
  const clock = new Intl.DateTimeFormat('en-US', {timeZone:'America/Chicago', dateStyle:'medium', timeStyle:'short'});
  const day = new Intl.DateTimeFormat('en-US', {timeZone:'America/Chicago',year:'numeric',month:'2-digit',day:'2-digit'});
  const number = new Intl.NumberFormat('en-US');
  const count = value => value === null || value === undefined ? 'Not stated' : number.format(value);
  const label = cohort => cohort === 'All' ? 'Both deadlines' : cohort.endsWith('-11') ? 'November 30' : 'December 31';
  const carried = [];
  if (status.performance === 'carried-forward') carried.push('Performance');
  if (status.renewals_sheet === 'carried-forward' || (data && day.format(new Date(data.observed_at)) !== day.format(new Date()))) carried.push('Renewals Sheet');
  if (carried.length) node('performance-status').textContent += ` · Carried forward: ${carried.join(' and ')}. Original source dates retained.`;
  if (!data) {node('renewals-sheet-status').textContent = 'Renewals Sheet unavailable — values not stated. Performance above remains separate.'; return;}
  node('renewals-sheet-status').textContent = `Observed ${clock.format(new Date(data.observed_at))} Central · Sheet updated ${clock.format(new Date(data.source_updated_at))} Central · Data through ${data.data_through || 'not stated'}${carried.includes('Renewals Sheet') ? ' · Carried forward' : ''}`;
  function fill(id, rows) {
    node(id).replaceChildren(...rows.map(values => {
      const tr = document.createElement('tr');
      values.forEach(value => {const td=document.createElement('td');td.textContent=value;tr.append(td);});
      return tr;
    }));
  }
  const selected = cohort => node('renewals-sheet-cohort').value === 'All' || cohort.endsWith('-'+node('renewals-sheet-cohort').value);
  function render() {
    fill('renewals-sheet-total',data.total_due.filter(row => node('renewals-sheet-cohort').value==='All' || row.cohort!=='All' && selected(row.cohort)).map(row => [label(row.cohort),count(row.due),count(row.renewed),row.due ? `${(100*row.renewed/row.due).toFixed(1)}%` : 'Undefined',count(row.in_outreach),count(row.not_in_outreach),count(row.said_no),clock.format(new Date(row.observed_at))]));
    fill('renewals-sheet-districts',data.districts.filter(row=>selected(row.cohort)).map(row=>[label(row.cohort),row.district,...['due','renewed','said_no','undecided','not_reached'].map(key=>count(row[key]))]));
    fill('renewals-sheet-reasons',data.reasons.filter(row=>selected(row.cohort)).map(row=>[label(row.cohort),row.district,...['said_no','adults_said_no','youth_said_no','cost','lost_interest','aged_out','moved','unit_problem','other','no_reason'].map(key=>count(row[key]))]));
  }
  // Outreach replies are an explicitly combined Sheet population, not a cohort estimate.
  fill('renewals-sheet-outreach',data.outreach.map(row=>[row.district,...['due','messaged','not_messaged','replied','after_message','before_message'].map(key=>count(row[key]))]));
  node('renewals-sheet-cohort').addEventListener('change',render);
  render();node('renewals-sheet-content').hidden=false;
})();
