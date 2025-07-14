from multiprocessing import Pool
import time

def work_log(task):
    name, duration = task
    print(f"Process {name} waiting {duration} seconds")
    time.sleep(duration)
    print(f"Process {name} Finished.")

if __name__ == "__main__":
    work = [('A',5), ('B',2), ('C',1), ('D',3)]
    with Pool(processes=2) as pool:
        pool.map(work_log, work)