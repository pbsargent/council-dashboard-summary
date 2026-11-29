"""Read-only aggregate Renewals Sheet model; never combine its population with Performance."""
from datetime import date, datetime
import re
from build_renewal_outreach_v3_20261123 import parse_source, timestamp, require, CENTRAL
from movo_verification_v3_20261123 import verify_receipt
from build_movo_council_due import TOTAL_DUE_HEADERS, rate

TABS = ('Nov by district', 'Dec by district', 'Council totals', 'Outreach replies', 'Said-no reasons', 'Total due')
COUNT_FIELDS = {'due','adults_due','youth_due','renewed','adults_renewed','youth_renewed','said_no','undecided','not_reached','messaged','replied','not_messaged','after_message','before_message','adults_said_no','youth_said_no','cost','lost_interest','aged_out','moved','unit_problem','other','no_reason'}


def total_due(rows, today):
    require(rows and rows[0] == TOTAL_DUE_HEADERS and len(rows) == 4, 'Missing or malformed Total due')
    result = []
    for row in rows[1:]:
        row = list(row) + [None] * (9-len(row))
        require(len(row)==9, 'Unexpected Total due columns')
        combined = row[0]=='Both cohorts'
        if not combined:
            day=date.fromisoformat(row[1]); month=day.isoformat()[:7]
            require(row[0]==day.strftime('%B %Y') and day.month in (11,12) and day.day in (30,31), 'Invalid Total due cohort')
        else:
            require(row[1] in (None,''), 'Invalid combined Total due date'); month='All'
        clocks=row[8].split(' / ') if isinstance(row[8],str) else []
        require(len(clocks)==(2 if combined else 1), 'Missing Total due observation clock')
        for value in clocks:
            stamp=timestamp(value)
            require(stamp.astimezone(CENTRAL).date()==today and stamp<=datetime.now(CENTRAL), 'Stale Total due source')
        values=[]
        for value in (row[2],row[3],row[5],row[6],row[7]):
            if value is None or (isinstance(value,str) and value.strip().lower() in ('','not stated')):values.append(None)
            else:
                # Sheets can preserve a printed whole count as numeric text.
                if isinstance(value, str) and re.fullmatch(r'0|[1-9]\d*', value):
                    value = int(value)
                require(type(value) is int and value>=0, 'Invalid Total due count'); values.append(value)
        due,renewed,audience,outside,said_no=values
        require(due is not None and renewed is not None and renewed<=due, 'Missing Total due population')
        require(all(v is None or v<=due for v in values[2:]), 'Total due count exceeds population')
        if audience is not None and outside is not None:require(audience+outside==due, 'Total due outreach coverage mismatch')
        supplied=row[4]
        require(supplied in (None,'') if due==0 else supplied is not None and abs(float(supplied)-float(rate(renewed,due)))<=0.051, 'Total due rate mismatch')
        result.append(dict(cohort=month,observed_at=max(timestamp(v) for v in clocks).isoformat(),due=due,renewed=renewed,in_outreach=audience,not_in_outreach=outside,said_no=said_no))
    require([v['cohort'] for v in result[:2]]==[f'{today.year}-11',f'{today.year}-12'] and result[2]['cohort']=='All', 'Total due cohort coverage mismatch')
    for field in ('due','renewed','in_outreach','not_in_outreach','said_no'):
        parts=[v[field]for v in result[:2]];combined=result[2][field]
        if all(v is not None for v in parts) and combined is not None:require(sum(parts)==combined, 'Total due combined mismatch')
    return result


def build(source, receipt, today):
    require(set(source['tabs'])==set(TABS), 'Renewals Sheet needs all six tabs including Total due')
    core={k:source[k]for k in ('source_name','source_updated_at','captured_at')}
    core['tabs']={k:source['tabs'][k]for k in TABS[:-1]}
    require(timestamp(core['captured_at']).astimezone(CENTRAL).date()==today, 'Stale Renewals Sheet capture')
    verified=verify_receipt(receipt,core,today=today)
    import json
    evidence=json.loads(receipt.read_text())
    parsed=parse_source(core,source_type=evidence.get('source_type','ask_json'))
    payload=dict(observed_at=evidence['observed_at'],source_updated_at=core['source_updated_at'],
                 verified_at=verified['verified_at'],data_through=verified['data_through'],
                 council=parsed['council'],districts=parsed['rows'],outreach=parsed['outreach'],
                 reasons=parsed['reasons'],total_due=total_due(source['tabs']['Total due'],today))
    validate(payload)
    return payload


def validate(data):
    require(set(data)=={'observed_at','source_updated_at','verified_at','data_through','council','districts','outreach','reasons','total_due'}, 'Unexpected public Renewals fields')
    stamps={key:timestamp(data[key])for key in ('observed_at','source_updated_at','verified_at')}
    require(stamps['observed_at']<=stamps['verified_at']<=datetime.now(CENTRAL) and stamps['source_updated_at']<=stamps['verified_at'], 'Invalid public Sheet clocks')
    require(data['data_through'] is None or date.fromisoformat(data['data_through'])<=stamps['verified_at'].astimezone(CENTRAL).date(), 'Invalid Renewals data-through date')
    require(len(data['council'])==2 and all(re.fullmatch(r'\d{4}-(11|12)',k) for k in data['council']), 'Unexpected Renewals cohorts')
    for row in [*data['council'].values(),*data['districts'],*data['outreach'],*data['reasons']]:
        require(set(row)<=COUNT_FIELDS|{'district','cohort','due_date'}, 'Nonaggregate Renewals fields')
        for key,value in row.items():
            if key in COUNT_FIELDS:require(value is None or type(value)is int and value>=0, 'Invalid public Renewals count')
            elif key=='district':require(isinstance(value,str) and 0<len(value)<=80 and not any(c in value for c in '<>@\n\r'), 'Invalid district')
            elif key=='cohort':require(re.fullmatch(r'\d{4}-(11|12)',value), 'Invalid cohort')
            else:date.fromisoformat(value)
    require(len(data['total_due'])==3, 'Missing Total due rows')
    for row in data['total_due']:
        require(set(row)=={'cohort','observed_at','due','renewed','in_outreach','not_in_outreach','said_no'}, 'Unexpected Total due fields')
        require(row['cohort']=='All' or re.fullmatch(r'\d{4}-(11|12)',row['cohort']), 'Invalid Total due cohort')
        for key,value in row.items():
            if key=='observed_at':require(timestamp(value)<=stamps['verified_at'], 'Total due clock follows verification')
            elif key!='cohort':require(value is None or type(value)is int and value>=0,'Invalid Total due count')
    totals=data['total_due']
    require([row['cohort'] for row in totals]==[*sorted(data['council']),'All'], 'Total due cohort coverage mismatch')
    for row in totals:
        require(type(row['due'])is int and type(row['renewed'])is int and 0<=row['renewed']<=row['due'], 'Invalid public Total due population')
    for key in ('due','renewed','in_outreach','not_in_outreach','said_no'):
        values=[row[key]for row in totals]
        if all(v is not None for v in values):require(values[0]+values[1]==values[2], 'Public Total due combined mismatch')
    return data
