import threading
import time

"""def function_name():
    print("thread is running")
t1=threading.Thread(target=function_name)
t1.start()
t1.join()"""

"""def task(name): # with argumnets
    print(f"Hello {name}")
t1=threading.Thread(target=task,args=("Nagamani",))
t1.start()
t1.join()"""

"""def task(name):
    print(f"{name} is running") #mutiple-threading 
t1=threading.Thread(target=task,args=("Thread-1",))
t2=threading.Thread(target=task,args=("Thread-2",))

t1.start()
t2.start()

t1.join()
t2.join()"""

"""def task(n):
    print(f"Thread {n} running") #using loop
threads=[]
for i in range(5):
    t=threading.Thread(target=task,args=(i,))
    threads.append(t)
    t.start()
    for t in threads:
        t.join()"""

def task(name):
    print(f"{name} started") #thread with delay
    time.sleep(2)
    print(f"{name} finished")
t1=threading.Thread(target=task,args=("Thread-1",))
t2=threading.Thread(target=task,args=("Thread-2",))

t1.start()
t2.start()

t1.join()
t2.join()

