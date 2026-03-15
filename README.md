# sql-datawarehouse-sales-pipeline
# SQL Data Warehouse Sales Pipeline

This project demonstrates a small ETL pipeline that loads transactional sales data into a relational database system.

The pipeline extracts data from a CSV dataset, performs transformations using Pandas, and loads the cleaned dataset into a MySQL or PostgreSQL database.

Technologies used

Python
Pandas
SQLAlchemy
MySQL / PostgreSQL

Pipeline stages

1 Extract sales data from CSV
2 Transform dataset
   normalize product and city names
   compute total order value
3 Perform analytics
4 Load dataset into SQL database

To run

pip install -r requirements.txt
python pipeline.py
