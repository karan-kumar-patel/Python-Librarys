import pandas as pd
print("pandas is installed")
print(pd.__version__)
sales=pd.Series([2,4,5])
print(sales)
datas=pd.Series([2,4,5,6,8,2,4,3,2,4,65,7])
print(datas)
d=pd.Series([range(10)])
print(d)
print(sales[1])
print(datas[3])
print(sales[0])
print(datas[1:8])#slising in pandas
print(d[1:6])
#attributs in pandas
print(sales.index)
print(datas.index)
print(sales.values)
print(datas.values)
print(sales.dtype)
#methodes in pandas
print(sales.head(2))
print(sales.tail(1))#last se values ko print karne ke liye
# for sort the data 
print(datas.sort_values())
print(sales.count()) 
print(sales.isnull())#check in series having any element
print(sales.notnull())#check in series hving not any element
a=[1,2,3,4,5]
arr=pd.Series(a,index=['a','b','c','d','e'])
print(arr)
b=pd.Series([1,2,3,4])
print(b+1)
print(b-1)
print(b*3)
#mising values in pandas library
select_mising=pd.Series([1,None,5])
print(select_mising.isnull())
print(select_mising.notnull())
print(select_mising.fillna(3))#for filling a null index in a series verible
print(select_mising.ffill())
print(select_mising.bfill())

