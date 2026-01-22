import mysql.connector
from mysql.connector.connection import MySQLConnectionAbstract



def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="classicmodels"
    )
    return conn


def create_table(mydb:MySQLConnectionAbstract):
    my_cursor = mydb.cursor()
    my_cursor.execute("""
    CREATE TABLE IF NOT EXIST weapons (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    weapon_id VARCHAR(50), 
                    weapon_name VARCHAR(50),
                    weapon_type VARCHAR(50), 
                    range_km INT,
                    weight_kg FLOAT,
                    manufacturer VARCHAR(50), 
                    origin_country VARCHAR(50), 
                    storage_location VARCHAR(50) ,
                    year_estimated INT, 
                    level_risk VARCHAR(50))""")

def insert(conn, data: dict):
    query = """
            INSERT INTO weather_records (
                weapon_id , 
                weapon_name ,
                weapon_type , 
                range_km ,
                weight_kg ,
                manufacturer , 
                origin_country , 
                storage_location  ,
                year_estimated , 
                level_risk 
        )   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["weapon_id"],
        data["weapon_name"],
        data["weapon_type"],
        data["range_km"],
        data["weight_kg"],
        data["manufacturer"],
        data["origin_country"],
        data["storage_location"],
        data["year_estimated"],
        data["level_risk"]

    )
    cursor = conn.cursor()
    cursor.execute(query, values)