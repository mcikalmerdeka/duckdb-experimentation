import duckdb

# Create a persistent DuckDB database
con = duckdb.connect('data/meta_reviews.db')

# # Create a table from the CSV file
# con.execute("""
#     CREATE TABLE IF NOT EXISTS reviews AS 
#     SELECT * FROM read_csv_auto('meta_glasses_reviews.csv')
# """)

# # Verify the table was created
# print(f"Table created with {con.execute('SELECT COUNT(*) FROM reviews').fetchone()[0]} rows")

# Show first few rows
print("\nFirst 5 rows:")
print(con.execute('SELECT * FROM reviews LIMIT 5').df())

# Close connection
con.close()