from init_db import creating_database
from read_csv import load_csv

def main():
    creating_database()
    load_csv()

if __name__ == '__main__':
    main()