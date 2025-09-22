def best_score_cal(x, n):
    with open("score.txt", 'r') as t:
        for line in t.readlines(): #==> read the all line as it is (str)
            try:    
                num_attempt = int(line.split(" ")[0])
            except ValueError:
                continue

            if  num_attempt < n:
                n = num_attempt
        
        if n == x:
            print("congrats, you have the best score!")
        else:
            print(f"The best score is {n}")
        return n