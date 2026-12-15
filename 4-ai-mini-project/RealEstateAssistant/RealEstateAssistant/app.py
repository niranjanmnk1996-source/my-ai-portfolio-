from pathlib import Path
import os,json,hashlib
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from core import *
ROOT=Path(__file__).parent
load_dotenv(ROOT/'.env')
st.set_page_config(page_title='EstateLens',page_icon='🏡',layout='wide')
st.markdown('''<style>.stApp{background:#f5f7fa;color:#172b3b} [data-testid="stHeader"]{background:#f5f7fa} .block-container{max-width:1200px;padding-top:2rem} [data-testid="stMetric"]{background:white;padding:18px;border-radius:14px;border:1px solid #dce4eb} .stButton button{border-radius:10px} </style>''',unsafe_allow_html=True)
st.title('🏡 EstateLens | Real Estate Listing Assistant')
st.caption('Find your next property • Compare local prices • Create fact-only listing descriptions')
try: key=st.secrets.get('GROQ_API_KEY') or os.getenv('GROQ_API_KEY')
except Exception: key=os.getenv('GROQ_API_KEY')
model=os.getenv('GROQ_MODEL','llama-3.3-70b-versatile')
def ai(prompt,payload):
    if not key: raise ValueError('Add GROQ_API_KEY to .env or Streamlit Secrets to enable AI.')
    response=Groq(api_key=key,timeout=25,max_retries=1).chat.completions.create(model=model,messages=[{'role':'system','content':(ROOT/'prompts'/prompt).read_text()},{'role':'user','content':json.dumps(payload,default=str)}],temperature=0,response_format={'type':'json_object'})
    return response.choices[0].message.content
with st.sidebar:
    st.header('Property workspace')
    upload=st.file_uploader('Upload property_listings.csv',type=['csv'])
    st.caption('Using synthetic sample data' if upload is None else 'Using uploaded CSV')
    st.write('AI: '+('Configured' if key else 'API key required'))
try: df=load_data(upload if upload is not None else ROOT/'data/property_listings.csv')
except Exception as e: st.error(f'Invalid CSV: {e}'); st.stop()
signature=hashlib.sha256(df.to_csv(index=False).encode()).hexdigest()
if st.session_state.get('dataset_signature')!=signature:
    st.session_state.pop('desc',None); st.session_state.pop('filters',None)
    st.session_state['dataset_signature']=signature
a,b,c=st.columns(3); a.metric('Listings',len(df)); b.metric('Localities',df.locality.nunique()); c.metric('Average price / sq ft',f'₹{df.price_sqft.mean():,.0f}')
search,agent,data=st.tabs(['🔎 Buyer search','✍️ Listing studio','📊 Dataset'])
with search:
    query=st.text_input('Describe your ideal property',placeholder='2 BHK in Velachery under 80 lakhs with parking')
    if st.button('Extract requirements with AI',type='primary'):
        try:
            if not query.strip(): raise ValueError('Enter buyer requirements first.')
            f=parse_filters(ai('buyer_filter.txt',{'buyer_request':query,'localities':sorted(df.locality.unique().tolist()),'amenities':sorted({a for _,r in df.iterrows() for a in amenities(r)})}))
            st.session_state['filters']=f
        except Exception as e: st.session_state.pop('filters',None); st.error(f'Search failed: {e}')
    if st.button('Clear AI filters'): st.session_state.pop('filters',None)
    f=st.session_state.get('filters',{}); st.json(f) if f else None
    x,y,z=st.columns(3)
    loc=x.selectbox('Locality',['Any']+sorted(df.locality.unique().tolist())); bhk=y.selectbox('BHK',['Any',1,2,3,4]); budget=z.number_input('Maximum budget (lakhs; 0 = any)',min_value=0.0,value=0.0)
    out=filter_data(df,f); out=filter_data(out,{'locality':None if loc=='Any' else loc,'bhk':None if bhk=='Any' else bhk,'max_price_lakhs':budget or None})
    st.subheader(f'{len(out)} matching properties')
    if out.empty: st.info('No matching properties. Try a higher budget or fewer filters.')
    for start in range(0,min(len(out),30),3):
        columns=st.columns(3)
        for col,(_,r) in zip(columns,out.iloc[start:start+3].iterrows()):
            with col.container(border=True):
                st.subheader(f'{int(r.bhk)} BHK · {r.locality}'); st.write(f'**₹{r.price_lakhs:g} lakhs**'); st.write(f'{r.area_sqft:g} sq ft · {r.furnishing}'); st.caption(f'₹{r.price_sqft:,.0f} / sq ft'); st.write(r.amenities or 'No amenities listed'); st.caption(f'ID: {r.listing_id}')
    if len(out)>30: st.caption('First 30 cards shown; all matches below.')
    st.dataframe(out,use_container_width=True,hide_index=True)
with agent:
    selected=st.selectbox('Choose listing',df.listing_id.tolist(),format_func=lambda i:f'{i} — {df.loc[df.listing_id==i,"locality"].iloc[0]}')
    row=df.loc[df.listing_id==selected].iloc[0]; st.dataframe(pd.DataFrame([row[COLS]]),hide_index=True)
    if st.button('Generate 70-word description',type='primary'):
        try:
            result=description(row,ai('description.txt',row[COLS].to_dict())); st.session_state['desc']=(selected,result)
        except Exception as e: st.session_state.pop('desc',None); st.error(f'Description rejected: {e}')
    saved=st.session_state.get('desc')
    if saved and saved[0]==selected:
        st.code(saved[1],language=None); st.caption('70 words • Use the copy button in the text box.')
    stats=comparison(row); st.subheader('Locality price comparison'); st.write(f"₹{stats['price_sqft']:,.2f}/sq ft is **{stats['status']}** the locality average of ₹{stats['locality_avg']:,.2f}/sq ft ({stats['difference_pct']:+.2f}%).")
    if st.button('AI price explanation'):
        try:
            response=json.loads(ai('price_comparison.txt',stats))
            if response not in [{'style':'simple'},{'style':'detailed'}]: raise ValueError('Invalid AI explanation')
            st.info(f"This listing is {stats['status']} the average asking price per square foot in its locality. " + (f"The difference is {abs(stats['difference_pct']):.2f}%. " if response['style']=='detailed' else '')+'This comparison describes asking prices in the uploaded dataset, not a valuation or forecast.')
        except Exception as e: st.error(f'Comparison failed: {e}')
with data:
    st.subheader('CSV preview'); st.dataframe(df,use_container_width=True,hide_index=True)
    st.subheader('Mean price per square foot by locality'); st.bar_chart(df.groupby('locality').price_sqft.mean())
