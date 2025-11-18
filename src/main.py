from init_db import create_database
from read_csv import load_csv

def main():
    create_database()
    load_csv()

if __name__ == '__main__':
    main()