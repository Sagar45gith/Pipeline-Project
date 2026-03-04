import pandas as pd
import boto3

print("Starting ETL Pipeline")
print("1. Extracting dirty data")
df = pd.read_csv(r"dirty_sales_data.csv")
print("2. Transforming and cleaning data")
df = df.drop_duplicates()
mean_sales = df['Sales'].mean()
df['Sales'] = df['Sales'].fillna(mean_sales)
df = df[df['Quantity'] >= 0]

cleanfile = "clean_sales_data.csv"   #cretinng another (because cant overwrite the original data(good practice to keep the raw data as it is))
df.to_csv(cleanfile, index=False) #why index = False? because we dont want to add an extra column for the index in the csv file, we just want the original columns to be there without any additional index column.
print(f"   -> Saved cleaned data locally to '{cleanfile}'.")

#loading into aws
print("3. Loading data to AWS S3...")
s3 = boto3.client('s3', region_name='ap-south-1')

# Using the exact bucket that i successfully created
bucket_name = 'sagar-data-project-23001' 

# Upload the newly cleaned file directly to the cloud
s3.upload_file(cleanfile, bucket_name, cleanfile)

print("Pipeline Complete! Clean data is ready.")
