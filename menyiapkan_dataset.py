import pandas as pd
df = pd.read_csv("data/employee_data.csv", encoding='windows-1252')

from sqlalchemy import create_engine
 
URL = "postgresql://postgres:[DwkkPEwUPXF7b4bu]@db.hoydsasgczehvkvpsjsb.supabase.co:5432/postgres"
 
engine = create_engine(URL)
df.to_sql('orders', engine)