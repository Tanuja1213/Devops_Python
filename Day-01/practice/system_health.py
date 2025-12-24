import psutil

# Takes threshold values (CPU, disk, memory) from user input

cpu_threshold = float((input(" Enter CPU threshold :- ")))
disk_threshold = float((input(" Enter Disk threshold :- ")))
memory_threshold = float((input(" Enter Memory threshold :- ")))

def system_metric ():

    # For CPU
    current_cpu = psutil.cpu_percent(interval=1)
    print("currenyt cpu :- ",current_cpu)
    if current_cpu > cpu_threshold:
        print(f"Current CPU Usage is {current_cpu}, Mail has been Send.")
    else:
        print("*** CPU utilization is normal ***")

    # For Disk
    current_disk = psutil.disk_usage('/')
    print(f"Current disk:- {current_disk.percent}")
    if current_disk.percent > disk_threshold:
        print("High Disk Utilization, Mail has been send.")
    else:
        print("*** Disk utilization is normal ***")

    # For Memory
    current_memory = psutil.virtual_memory()
    print(f"Current Memory:-  {current_memory.percent}")
    if current_memory.percent > memory_threshold:
        print("High Memory Utilization, Mail has been send.")
    else:
        print("*** Memory utilization is normal ***")

print("system metric is:-")
system_metric()


