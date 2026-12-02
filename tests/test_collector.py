import datetime as dt
import json
import unittest
from collector import (parse_date, decode_records, extract_twse_stocks, extract_twse_index,
    extract_futures, validate_etf_premium, source_result, fetch_stooq, number)

REF = dt.date(2026,12,2)

class CollectorTests(unittest.TestCase):
    def test_roc_dates_and_invalid(self):
        self.assertEqual(parse_date('1151201'),'2026-12-01')
        self.assertEqual(parse_date('20261201'),'2026-12-01')
        self.assertEqual(parse_date('115/12/1'),'2026-12-01')
        self.assertIsNone(parse_date('1150230'))
    def test_html_http_200_is_not_data(self):
        with self.assertRaisesRegex(ValueError,'html_instead_of_api_data'):
            decode_records(b'<!doctype html><html><body>Swagger</body></html>','text/html')
    def test_csv_fallback(self):
        rows=decode_records('Date,Contract,Last\n20261201,TX,40123'.encode(),'text/csv')
        self.assertEqual(rows[0]['Last'],'40123')
    def test_json_latest_stock(self):
        raw=[{'Date':'1151201','Code':'00918','ClosingPrice':'30.23','TradeVolume':'2,000,000'},
             {'Date':'1151101','Code':'00922','ClosingPrice':'30.00'}]
        found=extract_twse_stocks(raw,REF)
        self.assertEqual(found['00918']['volume_shares'],2000000)
        self.assertNotIn('00922',found)
    def test_index_date(self):
        rows=[{'Date':'1151201','TAIEX':'41,000.99','Change':'-20.30','TradeValue':'9,000'}]
        self.assertEqual(extract_twse_index(rows,REF)['taiex'],41000.99)
    def test_futures_night_month(self):
        rows=[{'Date':'20261201','Contract':'TX','ContractMonth(Week)':'202612',
               'TradingSession':'盤後','Open':'40000','High':'40500','Low':'39900','Last':'40100'},
              {'Date':'20261201','Contract':'TX','ContractMonth(Week)':'202701',
               'TradingSession':'一般','Open':'40000','High':'40500','Low':'39900','Last':'40100'}]
        out=extract_futures(rows,REF)
        self.assertEqual(len(out),1)
        self.assertEqual(out[0]['session_class'],'night')
        self.assertFalse(out[0]['session_end_verified'])
    def test_bad_future_candle_rejected(self):
        rows=[{'Date':'20261201','Contract':'TX','TradingSession':'盤後',
               'Open':'40000','High':'39900','Low':'39800','Last':'40050'}]
        self.assertFalse(extract_futures(rows,REF))
    def test_premium_rejects_mismatch_and_estimate(self):
        self.assertIsNone(validate_etf_premium('2026-12-01',30,'2026-11-30',29.9))
        self.assertIsNone(validate_etf_premium('2026-12-01',30,'2026-12-01',29.9,'estimated'))
        self.assertAlmostEqual(validate_etf_premium('2026-12-01',30,'2026-12-01',29.9),0.33445,places=4)
    def test_source_html_classified_as_error(self):
        def fake_loader(url):
            return b'<html>site</html>','text/html',200
        result,rows=source_result('test','https://example.test',REF,fake_loader)
        self.assertEqual(result['status'],'error')
        self.assertEqual(rows,[])
    def test_date_unknown_cannot_be_ok(self):
        def fake_loader(url):
            return json.dumps([{'Code':'00918','ClosingPrice':'30'}]).encode(),'application/json',200
        result,_=source_result('test','https://example.test',REF,fake_loader)
        self.assertEqual(result['status'],'unverified_date')
    def test_stooq_expired_not_verified(self):
        def fake_loader(url):
            return b'Date,Open,High,Low,Close,Volume\n2026-10-01,2,3,1,2.5,100','text/csv',200
        src,quote=fetch_stooq('nvda.us',REF,fake_loader)
        self.assertEqual(src['status'],'unverified_date')
        self.assertIsNone(quote)
    def test_number_conventions(self):
        self.assertEqual(number('−1,234.5'),-1234.5)
        self.assertIsNone(number('未結出'))

if __name__=='__main__': unittest.main()

class CarryForwardTests(unittest.TestCase):
    def test_prior_data_separate_not_latest(self):
        from collector import attach_prior_verified
        cur={'market':{'taiex':None,'taiwan_prices':{}}}
        old={'generated_at_taipei':'2026-12-01T20:00:00+08:00','market':{'taiex':{'date':'2026-12-01','taiex':41000},'taiwan_prices':{'00918':{'close':30}}}}
        out=attach_prior_verified(cur,old)
        self.assertIsNone(out['market']['taiex'])
        self.assertEqual(out['historical_fallback_not_current']['values']['taiex']['date'],'2026-12-01')
