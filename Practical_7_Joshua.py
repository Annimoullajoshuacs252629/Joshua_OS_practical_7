print("Name : Joshua")
print("Roll no : S072")

import random
import threading
import time

# Buffer configuration
BUFFER_SIZE = 5
buffer = [None] * BUFFER_SIZE
in_idx = 0
out_idx = 0

# Synchronization primitives
empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)
mutex = threading.Lock()


def producer(prod_id):
    global in_idx
    for _ in range(5):
        item = random.randint(1, 100)  # Produce item

        empty.acquire()  # Wait for free slot
        with mutex:  # Critical section
            buffer[in_idx] = item
            print(f"Producer {prod_id}: Inserted item {item} at slot {in_idx}")
            in_idx = (in_idx + 1) % BUFFER_SIZE

        full.release()  # Signal full slot
        time.sleep(1)


def consumer(cons_id):
    global out_idx
    for _ in range(5):
        full.acquire()  # Wait for filled slot
        with mutex:  # Critical section
            item = buffer[out_idx]
            print(
                f"Consumer {cons_id}: Removed item {item} from slot {out_idx}"
            )
            out_idx = (out_idx + 1) % BUFFER_SIZE

        empty.release()  # Signal empty slot
        time.sleep(1)


if __name__ == "__main__":
    producers = []
    consumers = []

    # Create and start 2 producer and 2 consumer threads
    for i in range(1, 3):
        p = threading.Thread(target=producer, args=(i,))
        c = threading.Thread(target=consumer, args=(i,))
        producers.append(p)
        consumers.append(c)
        p.start()
        c.start()

    # Wait for all threads to complete
    for p in producers:
        p.join()
    for c in consumers:
        c.join()
