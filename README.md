# 🖥️ Task Manager Application

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![tkinter](https://img.shields.io/badge/GUI-tkinter-green.svg)](https://docs.python.org/3/library/tkinter.html)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](https://github.com/shivamraghuwanshi6/task-manager-app)

A cross-platform Task Manager application built with Python and tkinter that allows you to monitor and manage system processes with an intuitive GUI interface.

![Task Manager Preview](https://via.placeholder.com/800x500?text=Task+Manager+Application)

## ✨ Features

- 📊 **Real-time Process Monitoring**: View all running processes with PID, name, status, and memory usage
- 🔄 **Auto-refresh**: Update process list in real-time
- ❌ **Kill Tasks**: Terminate unwanted processes safely
- ▶️ **Run New Tasks**: Launch new applications directly from the task manager
- 💻 **Cross-Platform**: Works on Windows, macOS, and Linux
- 🎨 **Clean UI**: User-friendly interface built with tkinter
- 📈 **Memory Usage Display**: Monitor memory consumption of each process

## 🖼️ Screenshots

### Main Interface
The main window displays all running processes with their details:
- Process ID (PID)
- Process Name
- Status (Running/Sleeping/etc.)
- Memory Usage

## 🛠️ Tech Stack

- **Language**: Python 3.8+
- **GUI Framework**: tkinter
- **Process Management**: psutil
- **Platform Detection**: platform module
- **Subprocess Management**: subprocess module

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/shivamraghuwanshi6/task-manager-app.git
cd task-manager-app
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python task_manager.py
```

## 📦 Dependencies

Create a `requirements.txt` file with:
```
psutil>=5.9.0
```

*Note: tkinter comes pre-installed with Python*

## 💡 Usage

### Viewing Processes

1. Launch the application
2. All running processes are displayed in the table
3. Click on any process to select it

### Killing a Task

1. Select a process from the list
2. Click the **"Kill Task"** button
3. Confirm the action
4. The process will be terminated

### Running a New Task

1. Click the **"Run New Task"** button
2. Enter the name of the application to run:
   - **macOS**: Application name (e.g., "Safari", "TextEdit")
   - **Linux/Windows**: Executable name (e.g., "notepad", "gedit")
3. Click OK to launch the application

### Refreshing Process List

Click the **"Refresh"** button to manually update the process list.

## 🖥️ Platform-Specific Notes

### macOS
- Uses `open -a` command to launch applications
- Requires application name (not full path)
- Example: "Safari", "Google Chrome", "Terminal"

### Linux
- Uses direct executable names
- Example: "firefox", "gedit", "gnome-terminal"

### Windows
- Uses executable names
- Example: "notepad.exe", "calc.exe"

## 📁 Project Structure
```
task-manager-app/
├── task_manager.py      # Main application file
├── requirements.txt     # Python dependencies
├── README.md           # Documentation
└── screenshots/        # Application screenshots
```

## 🔧 Code Overview

### Main Components

1. **TaskManagerApp Class**: Main application logic
   - `setup_ui()`: Creates the GUI interface
   - `update_process_list()`: Fetches and displays running processes
   - `kill_task()`: Terminates selected process
   - `run_new_task()`: Launches new application
   - `start_task()`: Platform-specific task execution

2. **GUI Elements**:
   - Treeview widget for process display
   - Action buttons (Kill, Run, Refresh)
   - Status bar for feedback messages

### Key Features Implementation
```python
# Process monitoring with psutil
for proc in psutil.process_iter(['pid', 'name', 'status', 'memory_info']):
    # Display process information

# Cross-platform task launching
if platform.system() == "Darwin":  # macOS
    subprocess.Popen(["open", "-a", task])
else:
    subprocess.Popen([task])
```

## ⚠️ Important Notes

- **Permissions**: Some processes may require administrator/root privileges to terminate
- **Safety**: Be careful when killing system processes - it may cause system instability
- **Memory Values**: Displayed in KB for better readability
- **Error Handling**: Application handles process access errors gracefully

## 🐛 Troubleshooting

### "Access Denied" Error
- Run the application with elevated privileges
- Some system processes cannot be terminated by regular users

### Task Not Starting
- Ensure the application name/path is correct
- Check if the application is installed
- On macOS, use the exact application name from `/Applications`

### Memory Display Shows "N/A"
- Some processes may not expose memory information
- This is normal for certain system processes

## 🔐 Security Considerations

- The application uses `psutil` to interact with system processes
- Terminating critical system processes can cause system instability
- Use with caution and understand the implications
- Not recommended for production system administration

## 🎯 Future Enhancements

- [ ] Add sorting functionality for columns
- [ ] Implement process search/filter
- [ ] Add CPU usage monitoring
- [ ] Include network activity tracking
- [ ] Add process priority management
- [ ] Implement dark mode
- [ ] Add system resource graphs
- [ ] Export process list to CSV

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Shivam Raghuwanshi**
- GitHub: [@shivamraghuwanshi6](https://github.com/shivamraghuwanshi6)
- Email: raghuwanshishivam8120@gmail.com

## 🙏 Acknowledgments

- Built with Python's tkinter for GUI
- Process management powered by psutil
- Inspired by native system task managers

## 📧 Contact

For questions or suggestions, please open an issue or contact me directly.

---

⭐ **Star this repository if you found it helpful!**

🐛 **Found a bug? Please report it in the Issues section.**
