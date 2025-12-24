import psutil

def check_cpu_threshould ():
    user_cpu = int(input(" Enter CPU Threshould"))

    current_cpu= psutil.cpu_percent(interval=1)
    print ("Current CPU % ", current_cpu)
    if current_cpu > user_cpu:
        print ("send mail cpu is high")
    else:
        print ("CPU is safe state...")

check_cpu_threshould ()