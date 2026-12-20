# import pandas as pd
# df=pd.read_csv('price.csv')
# data=df['date']=pd.to_datetime(df['date'])
# print(data)
# print(df)
# set=df.set_index('date',inplace=True)
# print(df)#date ko as a index print karne ke liye
# time=pd.to_datetime('2003-08-29')
# print(time)#timestamp
# #resampling
# res=df.resample('ME').sum()#month ke end se deta
# print(res)
# res=df.resample('MS').sum()#month ke start  se deta
# print(res)
# # res=df.resample('A').sum()#month ke start  se deta
# # print(res)
# #shifting /lagging in pandas pd
# df['previous Price']=df['Price'].shift(1)
# print(df)
# #rolling calculation
# df['rolling average']=df['Price'].rolling(window=2).mean()
# print(df)#window 2 likhne se do values ka mean nikal ke dega and ye move hote jayega

# #data visulozation
# df['Price'].plot(kind='line')
# print(df)
import pandas as pd
df=pd.read_csv('price.csv')
print(df.to_string())
new_df=df.dropna()
print(new_df.to_string())
data=df['date']=pd.to_datetime(df['date'])#agar kebal date ko price.csv file se retribe karna ho to baha par ham iska use karte ha 
print(data)
set=df.set_index('date',inplace=True)
print(set)
time=pd.to_datetime('2026-05-01')
print(time)
res=df.resample('ME').sum()#month ke end se deta
print(res)
res=df.resample('MS').sum()#month ke start  se deta
print(res)
res=df.resample('Agit').sum()#month ke start  se deta
print(res)


