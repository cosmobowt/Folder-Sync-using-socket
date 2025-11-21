import os
import socket
import time
import threading

POLL_INTERVAL = 1

# fixed ports
PORT_ALPHA = 9001
PORT_BETA  = 9002

def get_ports():
    cwd = os.getcwd()
    if cwd.endswith("alpha"):
        return PORT_ALPHA, PORT_BETA   # my_port, other_port
    else:
        return PORT_BETA, PORT_ALPHA

def server(my_port, folder):
    s = socket.socket()
    s.bind(("127.0.0.1", my_port))
    s.listen(5)
    print(f"Server listening on {my_port}")

    while True:
        conn, address = s.accept()
        filename = conn.recv(1024).decode()
        conn.close()

        if filename:
            path = os.path.join(folder, filename)
            if not os.path.exists(path):
                open(path, "w").close()   # create empty file
                print(f"[RECEIVED] Created file: {filename}")

def poll_and_send(folder, other_port):
    known = set(os.listdir(folder))

    while True:
        for fname in os.listdir(folder):
            if fname not in known:
                # new file detected -> send filename
                try:
                    s = socket.socket()
                    s.connect(("127.0.0.1", other_port))
                    s.send(fname.encode())
                    s.close()
                    print(f"[SENT] {fname}")
                except:
                    pass
                
                known.add(fname)

        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    folder = os.getcwd()
    my_port, other_port = get_ports()

    # Start server thread
    threading.Thread(target=server, args=(my_port, folder), daemon=True).start()

    print("Sync socket running...")
    poll_and_send(folder, other_port)
