#hunt the log
with open("log.txt", "r") as file:
    for line in file:
       if "Failed login attempt" in line:
           print(line.strip())    