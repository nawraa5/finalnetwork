import threading
import time

account = {'balance': 100}
lock = threading.Lock()  # one lock for this data


def withdraw(amount):
    with lock:  # one thread at a time
        current = account['balance']
        time.sleep(0.001)
        account['balance'] = current - amount


threads = [threading.Thread(target=withdraw, args=(10,))
           for _ in range(5)]

for t in threads:
    t.start()

for t in threads:
    t.join()

print('balance =', account['balance'], '(expected 50)')
