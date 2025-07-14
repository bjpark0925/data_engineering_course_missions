from multiprocessing import Process, Queue
import time

def push(q, items):
    print("pushing items to queue:")
    for idx, color in enumerate(items, 1): # enumerate로 인덱스와 아이템을 함께 가져옴(인덱스는 1부터 시작)
        print(f"item no: {idx} {color}")
        q.put((idx, color))
        time.sleep(0.1) # 삽입 시 시간차를 둠

def pop(q):
    print("\npopping items from queue:")
    cnt = 0
    while True:
        try:
            item = q.get(timeout=1) # 1초 동안 아이템을 기다림
            print(f"item no: {cnt} {item[1]}")
            cnt += 1
        except:
            break

if __name__ == "__main__":
    q = Queue()
    colors = ["red", "green", "blue", "black"]

    p1 = Process(target=push, args=(q, colors))
    # q 상태: [(1, 'red'), (2, 'green'), (3, 'blue'), (4, 'black')]
    p2 = Process(target=pop, args=(q,))

    p1.start()
    time.sleep(1) # push가 먼저 시작되도록 대기
    p2.start()

    # 프로세스가 종료될 때까지 기다림
    p1.join()
    p2.join()
