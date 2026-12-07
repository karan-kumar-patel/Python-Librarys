import pandas as pd
df=pd.DataFrame({
    "peak":["a","b","c","d"],
    "name":["karan","aacrati","kunal","sradha"],
    "price":[12,20,23,24]
})
print(df)
a=df[df["price"]>=20]
print(a)
b=df.query("price<20")
print(b)
#csv files per kam karn ha 
file=df.to_csv("price.csv")
file=pd.read_csv("price.csv")
print(file)
import pandas as pd
data={
    "num":[1,2,3,4],
    "age":[20,21,22,23]
}
df=pd.DataFrame(data)
print(df)
print(df.loc[0])
ind=pd.DataFrame(data,index=["A","B","C","D"])
print(ind)
import pandas as pd
df =pd.read_csv('price.csv')
print(df.to_string())
df =pd.read_csv('price.csv')#front e 5 element ka data and back se 5 ka data 
print(df)
print(pd.options.display.max_rows)
pd.options.display.max_rows=9999
df=pd.read_csv('price.csv')#agar hhamko apni price.csv ka maximum values ko change karna h o to use hoga 
print(df)

#data cleaning and preprocessing 
#missing data(NOne values ) in pd
sales=pd.Series([1,2,None,5])
print(sales)

print(sales.dropna())
print(sales.fillna(4))
print(sales.ffill())#none ke pahle bale element ki value ko fill kar deta ha in None plase
print(sales.bfill())#none ke bad bale element ki value ko fill kar deta ha in None plase

#methodes in this we use
print(sales.mean())
print(sales.max())
print(sales.min())
print(sales.sum())
print(sales.var())
print(sales.std())

#remove dulicates values in pandas pd

s1=pd.Series([1,2,3,1,4])
s2=([1,20,30,1,50])
data=pd.DataFrame({'c1':s1,'c2':s2})
print(data)
remove=data.drop_duplicates()
print(remove)
replace=data.replace(1,100)
print(replace)

#we can also replace data type 
data['c1']=data['c1'].astype(float)#syntex=data['colunm name]=data['colunm name.astype(datatype)]
data['c2']=data['c2'].astype(float)
print(data)
data['c3']=['karan','prachi','Pramanshu','Sachin','neha']
print(data)

#some strring operation in pandas pd
str=data['c3'].str.upper()
print(str)
str=data['c3'].str.lower()
print(str)
str=data['c3'].str.capitalize()
print(str)
str=data['c3'].str.replace('karan','shanti')
print(str)
str=data['c3'].str.islower()
print(str)
str=data['c3'].str.isupper()
print(str)
str=data['c3'].str.split()
print(str)

#gruping and data aggragation
s1=pd.Series(['A','B','A','B','C'])
s2=([1,20,30,18,50])
df=pd.DataFrame({'c1':s1,'c2':s2})
print(df)
gruped=df.groupby('c1')
print(gruped.sum())
g=gruped['c2'].mean()
print(g)
min=gruped['c2'].min()
print(min)
min=gruped['c2'].max()
print(min)


