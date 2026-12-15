#import the file and read the data
import pandas as pd
df=pd.read_csv('C:\\Users\\acer\\OneDrive\\Desktop\\customer_shopping_behavior.csv')
print(df.head())  


# to find the information about the data types and null values in the datas
print(df.info())

#it well give the statistical summary of the data
print(df.describe())

#we can also include categorical data in the statistical summary by using the include parameter
print(df.describe(include='all'))


#we want to check for any missing values in the dataset, we can use the isnull()
# function along with sum() to get the count of missing values for each column
print(df.isnull().sum())

#to fill the missing values in the dataset, we can use the fillna() function.
# For example, we can fill the missing values in the 'review rating' column with the mean
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))


#update the missing values in the 'Review Rating' 
# column with the median value of the respective category.
print(df.isnull().sum())

#to covert the all coumns to lower case we can use the str.lower()
#  function along with the rename() function

df.columns =df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
print(df.isnull().sum())


#rename the coumn "purchase amount_usd" to "purchase_amount_"
df=df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
print(df.columns)

#creata a new age_group column based on the age 
labels=['young',"adult",'middle-aged','senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)

#finally, we can print the first 10 rows of the dataframe to see the new age_group column
print(df[['age', 'age_group']].head(10))

# create a new column purchase_frequency days
#using a Python dictionary and Pandas .map() function to convert purchase frequency into the number of days.
frequency_mapping={
  "Fortnightly":14,
  "Weekly":7,
  "Monthly":30, 
  "Biweekly":14,
  "Annually":365,
  "Every3Months":90,
 }
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
print(df[['purchase_frequency_days','frequency_of_purchases']].head(10))



#show two columns discount_applied and promo_code
print(df[['discount_applied','promo_code_used']].head(10))


# do we actually need both columns discount_applied and promo_code_used? 
# do the both columns provide the same information? if yes, we can drop one of them.

print((df['discount_applied']==df['promo_code_used']).all())

#drop the promo_code_used column from the dataframe
df=df.drop(columns=['promo_code_used'])

print(df.columns)

#step 1:connect to the PostgreSQL database using psycopg2 library
#replace the placeholders with your actual datails

from sqlalchemy import create_engine
username ="postgres" #default username for PostgreSQL
password ="post031"#the password you set during the installation of PostgreSQL
host ="localhost"#if running locally
port ="5432"#default port for PostgreSQL
database ="customer_shopping_behavior"#the database name you created in Pgadmin 

engine = create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')


#step 2 load the cleaned data into the PostgreSQL database 
table_name = 'customer_shopping_behavior' #the name of the table you want to create in the database
df.to_sql(table_name, engine, if_exists='replace', index=False)

print(f"Data successfully loaded into table '{table_name}' in  database '{database}'.")