from copy import deepcopy
from datetime import date
from pathlib import Path
from unittest.mock import patch
import unittest
from test_renewal_outreach import source_fixture
from build_movo_council_due import TOTAL_DUE_HEADERS
import build_movo_renewals as reader
DAY=date(2026,11,15)
def source():
    data=source_fixture();data['tabs']['Total due']=[TOTAL_DUE_HEADERS,
      ['November 2026','2026-11-30',10,2,20,8,2,1,'2026-11-15T06:00:00-06:00'],
      ['December 2026','2026-12-31',5,0,0,5,0,0,'2026-11-15T06:00:00-06:00'],
      ['Both cohorts','',15,2,13.3,13,2,1,'2026-11-15T06:00:00-06:00 / 2026-11-15T06:00:00-06:00']]
    return data
class RenewalsTests(unittest.TestCase):
    def test_total_due_separate_population_and_missing_stays_missing(self):
        data=source();data['tabs']['Total due'][1][7]=None
        rows=reader.total_due(data['tabs']['Total due'],DAY)
        self.assertIsNone(rows[0]['said_no']);self.assertEqual(rows[2]['due'],15)
    def test_whole_count_text_is_exact_but_other_text_refuses(self):
        rows=source()['tabs']['Total due']
        for row in rows[1:]:
            for i in (2,3,5,6,7):row[i]=str(row[i])
        self.assertEqual(reader.total_due(rows,DAY)[0]['due'],10)
        for bad in ('10.1','-1','1e1','private',True):
            trial=deepcopy(rows);trial[1][2]=bad
            with self.subTest(bad=bad),self.assertRaises(ValueError):reader.total_due(trial,DAY)

    def test_missing_stale_and_contradictory_total_due_refuse(self):
        for kind in ('missing','stale','combined','rate','private'):
            data=source()['tabs']['Total due']
            if kind=='missing':data.pop()
            if kind=='stale':data[1][8]='2026-11-14T06:00:00-06:00'
            if kind=='combined':data[3][2]+=1
            if kind=='rate':data[1][4]=99
            if kind=='private':data[1].append('private')
            with self.subTest(kind=kind),self.assertRaises(ValueError):reader.total_due(data,DAY)
    def test_public_model_rejects_private_fields_and_future_clocks(self):
        raw=source();parsed=reader.parse_source({k:raw[k]for k in ('source_name','source_updated_at','captured_at')}|{'tabs':{k:raw['tabs'][k]for k in reader.TABS[:-1]}})
        data=dict(observed_at='2026-11-15T06:00:00-06:00',source_updated_at='2026-11-15T06:01:00-06:00',verified_at='2026-11-15T06:02:00-06:00',data_through=None,council=parsed['council'],districts=parsed['rows'],outreach=parsed['outreach'],reasons=parsed['reasons'],total_due=reader.total_due(raw['tabs']['Total due'],DAY))
        reader.validate(data)
        bad=deepcopy(data);bad['reasons'][0]['member_id']='private'
        with self.assertRaises(ValueError):reader.validate(bad)
        bad=deepcopy(data);bad['verified_at']='2099-11-15T06:02:00-06:00'
        with self.assertRaises(ValueError):reader.validate(bad)

    def test_missing_sixth_tab_refuses_before_receipt_or_network(self):
        data=source();del data['tabs']['Total due']
        with self.assertRaisesRegex(ValueError,'six tabs'):reader.build(data,Path('not-read'),DAY)
if __name__=='__main__':unittest.main()
