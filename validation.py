import os, csv, pandas as pd
from datetime import datetime as dt

def file_existence(file_path):
    file_exists = os.path.exists(file_path)
    if not file_exists:
        print(f"\n{file_path} doesnot exists")
        return False
    return True

def add_csv_header(file_path, fields):
    #file_exists = file_existence(file_path)
    with open (file_path, mode= "w" , newline= "") as file:
        header = csv.DictWriter(file, fieldnames= fields)
        #if not file_exists:
        header.writeheader()
        print(f"Header Successfully Written in file: {file}\n")
        #else:
        #    print(f"{file} already exists!!!\n")

def curr_date_time():
    date = dt.now().strftime("%Y-%m-%d")
    time = cur = dt.now().strftime("%H:%M")
    return date, time 

def game_id(path, column):
    with open(path, mode="r") as csv_file: 
        last_row = None
        id = csv.DictReader(csv_file)
        for row in id:
            if row:
                last_row = row #Checking the last row

    if last_row:
        last_sn = last_row[column]
        return int(last_sn)
    return 0

def writing_file(player1, player2, winner):
    csv_path = r"tictactoe_data.csv"
    header = ["SN","Player 1", "Player 2", "Conqueror", "Date", "Time"]
    exist = file_existence(csv_path)
    if not exist:
        add_csv_header(csv_path,header)
    with open(csv_path, mode="a+", newline="") as csv_file:
        write_file = csv.DictWriter(csv_file, fieldnames=header)
        date,time = curr_date_time()
        sn = game_id(csv_path, "SN")

        try: 
            game = {
                "SN": sn+1,
                "Player 1": player1,
                "Player 2": player2,
                "Conqueror" : winner,
                "Date" : date,
                "Time": time
            }

            write_file.writerow(game)
            print("Game Saved Successfully. \n")
        except Exception as e:
            print(f"Error while writing saving data.\n")
