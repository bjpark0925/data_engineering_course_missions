from multiprocessing import Process

def print_continent(name="Asia"):
    print(f"The name of continent is : {name}")

if __name__ == "__main__":
    p0 = Process(target=print_continent)
    p0.start()
    p0.join()
    
    for name in ["America", "Europe", "Africa"]:
        p = Process(target=print_continent, args=(name,))
        p.start()
        p.join()
    