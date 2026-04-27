import psycopg2
import sys


def main():
    conn = psycopg2.connect(database="free_05n4",
                            user="free_05n4_user",
                            password="fqVywXMbXjAHUBPtyK0H3nEBYa1fmL4X",
                            host="dpg-d7ng2vrbc2fs738phtsg-a.oregon-postgres.render.com",
                            port=5432)
    
print("Database connected successfully")