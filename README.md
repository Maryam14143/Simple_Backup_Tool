# Automated Real-time Backup System with Bale Notifications

A robust Python application designed to automatically backup critical files from a source directory to a secure destination. The system monitors file modifications in real-time and organizes backups into date-stamped folders, ensuring data safety and availability.

##  Key Features
- Real-time File Monitoring: Utilizes the watchdog library to detect file modifications instantly.
- Dynamic Date-based Archiving: Automatically creates and organizes backup folders using the current date (e.g., 2023-10-25), preventing file overwrites.
- Secure Data Duplication: Employs shutil.copy2 to preserve file metadata (like timestamps) during the backup process.
- Instant Alert System: Integrated with the Bale Messenger API to send a confirmation notification once a backup is successfully completed.
- Automated Background Execution: Designed to run continuously as a background service.

##  Tech Stack
- Language: Python 3.x
- Libraries: 
  - watchdog: For event-driven file system monitoring.
  - shutil: For high-level file operations and metadata preservation.
  - requests: For communicating with the Bale Bot API.
  - datetime: For dynamic folder naming.

##  Logic Workflow
1. Observation: The system monitors a target directory for any on_modified events.
2. Date Generation: Upon detecting a change, it generates a folder name based on the current system date.
3. Safe Copy: The modified file is copied to the destination path using a non-destructive method.
4. Notification: The system triggers a POST request to the Bale API to notify the user that the backup was successful.

##  How to Run
1. Clone this repository.
2. Update the path, TOKEN, and CHAT_ID variables in the script.
3. Install requirements:
  
bash
   pip install watchdog requests
   
4. Run the application:
  
bash
   python backup_bot.py
