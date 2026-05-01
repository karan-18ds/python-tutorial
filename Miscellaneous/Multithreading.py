#import 
import threading
import time 


#Define Task

def task(name):
    print(f"Starting {name}")
    time.sleep(1)
    print(f"Ending {name}")

#create thread

t1 = threading.Thread(target=task , args=("Thread 1",))
t2 = threading.Thread(target=task , args=("Thread 2",)) 

t1.start()
t2.start()


t1.join()
t2.join()



