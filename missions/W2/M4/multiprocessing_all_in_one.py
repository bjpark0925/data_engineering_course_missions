from multiprocessing import Process, Queue, current_process
import time
import queue # Queue 모듈의 Empty 예외 처리

# 각 프로세스가 처리할 작업 정의
def worker(tasks_to_accomplish, tasks_that_are_done):
    while True:
        try:
            task = tasks_to_accomplish.get_nowait()
        except queue.Empty:
            break
        print(f"Task no {task}")
        time.sleep(0.5) # 작업 수행 시간 시뮬레이션
        result = f"Task no {task} is done by {current_process().name}" # 현재 프로세스 이름 출력
        tasks_that_are_done.put(result)

if __name__ == "__main__":
    tasks_to_accomplish = Queue() # 작업 큐
    tasks_that_are_done = Queue() # 결과 큐

    # 10개의 작업을 큐에 추가
    for i in range(10):
        tasks_to_accomplish.put(i)

    processes = []
    for _ in range(4):  # 4개의 프로세스 생성
        p = Process(target=worker, args=(tasks_to_accomplish, tasks_that_are_done))
        processes.append(p)
        p.start()

    # 모든 프로세스가 종료될 때까지 기다림
    for p in processes:
        p.join()

    # 결과 출력
    while not tasks_that_are_done.empty():
        print(tasks_that_are_done.get())