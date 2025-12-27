import multiprocessing
import time
import sys
import codecs
from queue import Empty

START_TIME = time.time()

def get_elapsed_ms():
    return int((time.time() - START_TIME) * 1000)

def log_message(process_name, message):
    elapsed = get_elapsed_ms()
    print(f"[{elapsed}ms] [{process_name}] {message}", file=sys.stderr, flush=True)

def process_a(q_main_to_a, q_a_to_b):
    log_message("Process A", "Started")
    message_queue = []
    last_send_time = time.time()
    while True:
        try:
            msg = q_main_to_a.get(timeout=0.1)
            if msg is None:
                log_message("Process A", "Received stop signal")
                q_a_to_b.put(None)
                break
            log_message("Process A", f"Received message: '{msg}'")
            message_queue.append(msg)
        except Empty:
            pass
        current_time = time.time()
        if message_queue and (current_time - last_send_time) >= 5.0:
            msg = message_queue.pop(0)
            lowered_msg = msg.lower()
            log_message("Process A", f"Sending to B: '{lowered_msg}'")
            q_a_to_b.put(lowered_msg)
            last_send_time = current_time
    log_message("Process A", "Stopped")

def process_b(q_a_to_b, q_b_to_main):
    log_message("Process B", "Started")
    while True:
        try:
            msg = q_a_to_b.get(timeout=0.1)
            if msg is None:
                log_message("Process B", "Received stop signal")
                q_b_to_main.put(None)
                break
            log_message("Process B", f"Received message: '{msg}'")
            encoded_msg = codecs.encode(msg, 'rot_13')
            print(encoded_msg, flush=True)
            q_b_to_main.put(encoded_msg)
        except Empty:
            continue
    log_message("Process B", "Stopped")

def main():
    global START_TIME
    
    log_message("Main", "Starting application")
    
    q_main_to_a = multiprocessing.Queue()
    q_a_to_b = multiprocessing.Queue()
    q_b_to_main = multiprocessing.Queue()
    
    proc_a = multiprocessing.Process(
        target=process_a,
        args=(q_main_to_a, q_a_to_b),
        name="Process-A"
    )
    proc_b = multiprocessing.Process(
        target=process_b,
        args=(q_a_to_b, q_b_to_main),
        name="Process-B"
    )
    
    proc_a.start()
    proc_b.start()
    
    log_message("Main", "Processes A and B started")
    log_message("Main", "Enter messages (Ctrl+D to stop):")
    
    try:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            
            log_message("Main", f"Sending to A: '{line}'")
            q_main_to_a.put(line)
            
            try:
                while True:
                    result = q_b_to_main.get_nowait()
                    if result is not None:
                        log_message("Main", f"Received from B: '{result}'")
            except Empty:
                pass
    
    except KeyboardInterrupt:
        log_message("Main", "Interrupted by user")
    except EOFError:
        log_message("Main", "EOF received")
    
    log_message("Main", "Sending stop signals to child processes")
    q_main_to_a.put(None)
    
    log_message("Main", "Receiving messages from B")
    while True:
        try:
            result = q_b_to_main.get(timeout=1.0)
            if result is None:
                break
            log_message("Main", f"Received from B: '{result}'")
        except Empty:
            break
    
    log_message("Main", "Waiting for processes to finish")
    proc_a.join(timeout=10)
    proc_b.join(timeout=10)
    
    if proc_a.is_alive():
        log_message("Main", "Force terminating Process A")
        proc_a.terminate()
    
    if proc_b.is_alive():
        log_message("Main", "Force terminating Process B")
        proc_b.terminate()
    
    log_message("Main", "Application stopped")


if __name__ == "__main__":
    main()
