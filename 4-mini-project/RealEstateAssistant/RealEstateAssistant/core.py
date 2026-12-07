import json
import re
import pandas as pd

COLS = ['listing_id','locality','bhk','area_sqft','price_lakhs','furnishing','amenities']

def load_data(source):
    df = pd.read_csv(source, dtype={'listing_id':str}, keep_default_na=False)
    if df.empty or not set(COLS).issubset(df.columns):
        raise ValueError('CSV is empty or missing columns: '+', '.join(set(COLS)-set(df.columns)))
    df = df[COLS].copy()
    for c in ['bhk','area_sqft','price_lakhs']:
        df[c] = pd.to_numeric(df[c], errors='raise')
    if not df.bhk.isin([1,2,3,4]).all() or not ((df.area_sqft>0)&(df.price_lakhs>0)&(df.area_sqft<float('inf'))&(df.price_lakhs<float('inf'))).all():
        raise ValueError('Invalid BHK, area or price.')
    for c in ['listing_id','locality','furnishing','amenities']:
        df[c]=df[c].astype(str).str.strip()
    if df.listing_id.duplicated().any() or df.listing_id.eq('').any() or df.locality.eq('').any() or not df.furnishing.isin(['Unfurnished','Semi','Full']).all():
        raise ValueError('IDs must be unique and nonempty; locality and furnishing must be valid.')
    df['price_sqft']=df.price_lakhs*100000/df.area_sqft
    df['locality_avg']=df.groupby(df.locality.str.casefold()).price_sqft.transform('mean')
    return df

def amenities(row):
    return [x.strip() for x in row['amenities'].split(';') if x.strip()]

def parse_filters(raw):
    f=json.loads(raw)
    if not isinstance(f,dict) or set(f)-{'locality','bhk','max_price_lakhs','min_area_sqft','furnishing','amenities','unsupported'}: raise ValueError('Invalid filter fields')
    if f.get('unsupported'): raise ValueError('Unsupported requirement: '+str(f['unsupported']))
    for k in ['max_price_lakhs','min_area_sqft']:
        if f.get(k) is not None and (type(f[k]) not in [int,float] or not 0<=f[k]<float('inf')): raise ValueError('Invalid numeric filter')
    if f.get('bhk') is not None and (type(f['bhk']) is not int or f['bhk'] not in [1,2,3,4]): raise ValueError('Invalid BHK')
    for k in ['locality','furnishing']:
        if f.get(k) is not None and not isinstance(f[k],str): raise ValueError('Invalid text filter')
    if f.get('furnishing') is not None and f['furnishing'] not in ['Full','Semi','Unfurnished']: raise ValueError('Invalid furnishing')
    if f.get('amenities') is not None and (not isinstance(f['amenities'],list) or not all(isinstance(a,str) and a.strip() for a in f['amenities'])): raise ValueError('Invalid amenities')
    return f

def filter_data(df,f):
    out=df.copy()
    for k,c in [('locality','locality'),('furnishing','furnishing')]:
        if f.get(k): out=out[out[c].str.casefold()==f[k].strip().casefold()]
    if f.get('bhk') is not None: out=out[out.bhk==f['bhk']]
    if f.get('max_price_lakhs') is not None: out=out[out.price_lakhs<=f['max_price_lakhs']]
    if f.get('min_area_sqft') is not None: out=out[out.area_sqft>=f['min_area_sqft']]
    for a in f.get('amenities') or []:
        out=out[out.amenities.map(lambda s:a.strip().casefold() in [x.strip().casefold() for x in s.split(';')])]
    return out

# Constrained language: AI selects a style and amenity names, never supplies arbitrary claims.
STYLES={'direct':'Explore this','warm':'Take a look at this','formal':'Consider this'}
def description(row, raw):
    obj=json.loads(raw)
    if not isinstance(obj,dict) or set(obj)!={'style','amenities'} or obj['style'] not in STYLES or not isinstance(obj['amenities'],list): raise ValueError('Invalid description response')
    allowed=amenities(row)
    if any(not isinstance(a,str) or a not in allowed for a in obj['amenities']) or len(set(obj['amenities']))!=len(obj['amenities']): raise ValueError('AI added or repeated an amenity; description rejected.')
    if set(obj['amenities'])!=set(allowed): raise ValueError('AI omitted an amenity; please retry.')
    furnishing={'Full':'fully furnished','Semi':'semi-furnished','Unfurnished':'unfurnished'}[row['furnishing']]
    text=f"{STYLES[obj['style']]} {int(row['bhk'])} BHK property in {row['locality']}, with a built-up area of {row['area_sqft']:g} square feet. Listed at ₹{row['price_lakhs']:g} lakhs, the property is {furnishing}. "
    text+=('Listed amenities include '+', '.join(obj['amenities'])+'. ') if allowed else 'No amenities are specified in the listing. '
    n=70-len(text.split())
    if n<8: raise ValueError('Listing facts too long for a 70-word description.')
    # Use a neutral complete sentence plus exact-length optional phrase built from safe tokens.
    if n>=8:
        lead='Review the listed details'.split(); end='before making a decision.'.split()
        extra=n-len(lead)-len(end)
        options=['carefully','thoroughly','personally','independently','closely']
        phrases=['in light of your needs','with your budget in mind','alongside other listings','against your own requirements','at your own pace','with attention to the stated price','with attention to the stated area','with attention to the furnishing status','using the information provided here']
        # subset sum of distinct neutral phrases, plus at most two adverbs
        choices={0:[]}
        for p in options[:2]+phrases:
            for size, seq in list(choices.items()):
                choices.setdefault(size+len(p.split()),seq+[p])
        if extra not in choices: raise ValueError('Cannot fit listing into 70 words safely.')
        result=text+' '.join(lead+choices[extra]+end)
    assert len(result.split())==70
    return result

def comparison(row):
    p,a=row['price_sqft'],row['locality_avg']
    status='equal to' if abs(p-a)<0.005 else 'above' if p>a else 'below'
    return {'price_sqft':round(p,2),'locality_avg':round(a,2),'status':status,'difference_pct':round((p-a)/a*100,2)}
