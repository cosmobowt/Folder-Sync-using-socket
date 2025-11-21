# 📁 Folder Sync (Simple Socket-Based Sync) 

This is a very minimal two-folder sync tool using Python sockets.
It keeps two folders (**alpha** and **beta**) in sync by detecting newly added files in one folder and creating them in the other.

This version focuses only on adding files, keeping the code extremely simple (no watchdog, no file contents, just empty file creation).

## ▶️ How to Run

1. Create two folders:
    ```sh
    mkdir alpha
    mkdir beta
    ```
2. Copy the same sync.py into both folders.
3. Open two terminals:
    ### Terminal 1
    ```sh
    cd alpha
    python sync.py alpha
    ```
    ### Terminal 2
    ```sh
    cd beta
    python syc.py beta
    ```


## 🚀 How It Works

1. Detects whether it’s running in folder alpha or beta.
2. Assigns fixed ports:
    - alpha → port 9001
    - beta → port 9002
3. Starts a server thread to receive file names.
4. Polls the current directory every second to detect new files.
5. When a new file is added:
    - Sends the file name to the other folder.
    - The other folder creates an empty file with the same name.

## 📂 Project Structure

```
alpha/
    sync.py
beta/
    sync.py
```