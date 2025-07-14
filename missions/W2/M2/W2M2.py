from multiprocessing import Process

def print_continent(name="Asia"):
    print(f"The name of continent is : {name}")

if __name__ == "__main__":
    p1 = Process(target=print_continent, args=("America",))
    p2 = Process(target=print_continent, args=("Europe",))
    p3 = Process(target=print_continent)
    p4 = Process(target=print_continent, args=("Africa",))

    p1.start()
    p2.start()
    p3.start()
    p4.start()

    # 프로세스가 끝날 때까지 대기
    p1.join()
    p2.join()
    p3.join()
    p4.join()