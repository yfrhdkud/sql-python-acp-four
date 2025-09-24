import sqlite3 as sql
import pandas as pd

database = 'database.sqlite'

conn = sql.connect(database)
print("Oppenend data succesfully")

tables = pd.read_sql(
    """SELECT * FROM sqlite_master WHERE type = 'table';""", conn
)

conn.execute("DROP TABLE IF EXISTS Wargate_Guards;")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS Wargate_Guards(
    SNO INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Rank TEXT NOT NULL,
    Age INT DEFAULT(15),
    Gender TEXT NOT NULL,
    Email TEXT NOT NULL UNIQUE,
    Sector_Position TEXT NOT NULL

    );
    """
)

conn.execute(
    """
INSERT INTO Wargate_Guards (Name, Rank,Age, Gender, Email, Sector_Position)VALUES 
    ('Allen', 'Private', 18, 'Male', 'allen@gmail.com', 'Storage_A'),
    ('Jeff', 'Corporal', 19, 'Male', 'mynamesjeff@gmail.com', 'cafetaria'),
    ('Aisha', 'Private', 20, 'Female', 'aisha@gmail.com', 'Storage_A'),
    ('Marcus Hale', 'Sergeant', 21, 'Male', 'marcus.hale@gmail.com', 'storage_entrance'),
    ('Lydia Frost', 'Lieutenant', 22, 'Female', 'lydia.frost@gmail.com', 'storage_entrance'),
    ('Derek Shaw', 'Private', 18, 'Male', 'derek.shaw@gmail.com', 'cell_blocks'),
    ('Sophie Lane', 'Corporal', 19, 'Female', 'sophie.lane@gmail.com', 'cafetaria'),
    ('Ethan Cole', 'Sergeant', 20, 'Male', 'ethan.cole@gmail.com', 'Main_Office'),
    ('Nina Park', 'Lieutenant', 21, 'Female', 'nina.park@gmail.com', 'Main_Office'),
    ('Julian Knox', 'SC Commander', 42, 'Male', 'julian.knox@gmail.com', 'Main_Office'),
    ('Clara Voss', 'Corporal', 19, 'Female', 'clara.voss@gmail.com', 'cafetaria'),
    ('Leo Briggs', 'Sergeant', 20, 'Male', 'leo.briggs@gmail.com', 'Main_Office'),
    ('Maya Quinn', 'Lieutenant', 21, 'Female', 'maya.quinn@gmail.com', 'Main_Office'),
    ('Owen Reid', 'Private', 18, 'Male', 'owen.reid@gmail.com', 'Storage_A'),
    ('Zara Khan', 'Corporal', 19, 'Female', 'zara.khan@gmail.com', 'cafetaria'),
    ('Finn Harper', 'Sergeant', 20, 'Male', 'finn.harper@gmail.com', 'Main_Office'),
    ('Ivy Lane', 'Lieutenant', 21, 'Female', 'ivy.lane@gmail.com', 'Main_Office'),
    ('Kai Summers', 'Private', 22, 'Male', 'kai.summers@gmail.com', 'Storage_A')
    """
)

conn.commit()

Wargate_Guards = pd.read_sql(
    """ 
    SELECT * FROM Wargate_Guards;
    """,conn
)

print(Wargate_Guards)