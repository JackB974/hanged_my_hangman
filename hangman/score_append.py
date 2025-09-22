import datetime

def score_append(n):
    date = datetime.datetime.now()
    attempt_str = str(n) 
    with open("score.txt", "a") as score:
        score.write(f"{attempt_str} attempts: {date}\n")