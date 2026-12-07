import unittest,json,io
from pathlib import Path
from core import *
D=load_data(Path(__file__).parent/'data/property_listings.csv')
class Tests(unittest.TestCase):
    def test_count(self): self.assertEqual(len(D),100)
    def test_empty(self):
        with self.assertRaises(ValueError): load_data(io.StringIO(','.join(COLS)+'\n'))
    def test_columns(self):
        with self.assertRaises(ValueError): load_data(io.StringIO('a,b\n1,2'))
    def test_budget(self): self.assertTrue(filter_data(D,{'max_price_lakhs':1}).empty)
    def test_bhk(self): self.assertTrue(filter_data(D,{'bhk':2}).bhk.eq(2).all())
    def test_locality(self): self.assertTrue(filter_data(D,{'locality':'adyar'}).locality.eq('Adyar').all())
    def test_amenity(self): self.assertTrue(filter_data(D,{'amenities':['Parking']}).amenities.str.contains('Parking').all())
    def test_price(self): self.assertAlmostEqual(D.iloc[0].price_sqft,D.iloc[0].price_lakhs*100000/D.iloc[0].area_sqft)
    def test_average(self): self.assertAlmostEqual(D.iloc[0].locality_avg,D[D.locality==D.iloc[0].locality].price_sqft.mean())
    def test_no_amenities(self): self.assertIn('No amenities are specified',description(D.iloc[0],'{"style":"direct","amenities":[]}'))
    def test_hallucination(self):
        with self.assertRaises(ValueError): description(D.iloc[0],'{"style":"direct","amenities":["Pool"]}')
    def test_bad_json(self):
        with self.assertRaises(ValueError): parse_filters('not JSON')
    def test_bad_filter(self):
        with self.assertRaises(ValueError): parse_filters('{"bhk":9}')
    def test_word_count(self):
        for _,r in D.iterrows():
            for style in STYLES: self.assertEqual(len(description(r,json.dumps({'style':style,'amenities':amenities(r)})).split()),70)
    def test_comparison(self):
        for _,r in D.iterrows(): self.assertEqual(comparison(r)['status'],'above' if r.price_sqft-r.locality_avg>=.005 else 'below' if r.locality_avg-r.price_sqft>=.005 else 'equal to')
if __name__=='__main__': unittest.main(verbosity=2)
