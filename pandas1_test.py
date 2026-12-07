#datafrem in pandas library 
"""datafram is most comenly used for big data saving like a table form it my have 
many coluns to save data"""
import pandas as pd
data= pd.DataFrame ({
"name":["karan","pramanshu"],
"age":[18,20]
})
print(data)
s1=pd.Series([1,2,3,4,5])
s2=pd.Series([10,20,30,40,50])
data=pd.DataFrame({'c1':s1,'c2':s2})
print(data)
#attributes in pandas labrary
print(s1.shape)
print(data.shape)
print(data.columns)
print(data.dtypes)
#accessing data in padas 
#using labels
num=pd.DataFrame({
    "names":["karan","pramanshu","prachi","princi"],
    "age":[18,19,17,17]
})
print(num)
print(num.loc[3,"names"])#uing colunm name we can print the values of the datafram(row ,colunm name)
print(num.iloc[1,0])#using matrix index and (row,colunm)
#methds in pandas datafram library
print(num.head(2))
print(num.tail(2))
print(num.info())#apne data ke numeric atributes ke regurding jitne bhi staticle mejor o sakte a unki brif information
print(num.describe())
print(num.sort_values)
print(num.count())
#filtering in pandas
values=pd.DataFrame({
    "fruts":["apple","orange","pinapple"],
    "price":[10,2,30]
})
print(values)
print(values[values["price"]>6])
print(values[values["price"]==2])
print(values[values["price"]<=6])#direct condition use ar  sakte hai
#adding,updat ,deleteing
values["tips"]=[1,2,4]
print(values)
del values["tips"]
print(values)
data=values.drop(columns=["price"])
print(data)
print(data.columns)

