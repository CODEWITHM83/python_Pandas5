#  adding column ---------------------
import pandas as pd
data={
    "Name":['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi','Jagdish','Raj','Simran'],
    "Age":[28,34,22,30,29,40,25,32],
    "Salary":[50000,60000,45000,52000,49000,7000,40000,58000],
    "Performance Score":[85,90,78,92,88,95,88,89]

}
df=pd.DataFrame(data)
print(df)

# -1--add colum----Square brackets df["Column_Name"]=Some_data

df["Bonus"]=df['Salary'] * 0.1
print(df)


# -2---add colum -----using insrt() ----with specific index-------------
#  df. insert(loc."Column_Name",some_data)

df.insert(0,"Employee ID",[10,20,30,40,50,60,70,80])
# --we add data in '0' index 
print(df)