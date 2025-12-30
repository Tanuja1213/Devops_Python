import json

# read log file  
def read_log():
    with open("app.log","r") as file: # open file 
        return file.readlines()  # read file line by line

# check log if it present add in dict
def check_log(lines):
    log_count = {
        "INFO" : 0,
        "WARNING" : 0,
        "ERROR" : 0,
    }
    for line in lines:
        if "INFO" in line:
            log_count.update({"INFO": log_count["INFO"]+1})
        elif "WARNING" in line:
            log_count.update({"WARNING": log_count["WARNING"]+1})
        elif "ERROR" in line:
            log_count.update({"ERROR": log_count["ERROR"]+1})
        else:
            pass
    return log_count  
     
# Write count into file
def write_file():
    with open ("log_summary.json" , "w+") as file:
        json.dump(counts,file)  

lines = read_log()
counts = check_log(lines)
print("Logs Counts are:", counts)
write_file()