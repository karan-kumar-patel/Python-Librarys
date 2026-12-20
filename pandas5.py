import pandas as pd
data={
    "name":['A','B','C','D','E'],
    "branch":['CSE','AIML','CSE','AIDS','AIML'],
    "marks":[80,56,83,80,67]
}
df=pd.DataFrame(data)
print(df)
table=pd.pivot_table(
df,
values="marks",
index="branch",
aggfunc="mean"
)
print(table)
table=pd.pivot_table(
    df,
    values="name",
    index="branch",
    aggfunc="count"
)
print(table)


#filtering in pandash
data={
    "age":[21,32,23,44,23]
}
df=pd.DataFrame(data)
print(df)

df=pd.DataFrame({
    "num":[23,44,45,67,64],
    "name":['karan','prachi','sachin','shanti','aanya'],
    "gender":['male','female','male','female','female']
})
df.set_index('num',inplace=True)
print(df)

df.reset_index(inplace=True)
print(df)

#multiple columns are used as a index like
df.set_index(["num","name"],inplace=True)
print(df)

#chose data yourself
data={
    "num":[23,44,45,67,64],
    "name":['karan','prachi','sachin','shanti','aanya'],
    "gender":['male','female','male','female','female']
}
df=pd.DataFrame(data,index=['r1','r2','r3','r4','r5'])
print(df)

#loc attritube in pandas (used for the row wish values printing )

df=pd.DataFrame(data)
print(df.loc[1])