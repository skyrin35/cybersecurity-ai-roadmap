# Getting Started - Your First Week

## Step 1: Set Up Your Environment (Day 1)

### Install VirtualBox
1. Go to [virtualbox.org](https://www.virtualbox.org)
2. Download for your OS (Windows/Mac/Linux)
3. Install (accept all defaults)

### Download Ubuntu
1. Go to [ubuntu.com](https://ubuntu.com/download/desktop)
2. Download Ubuntu 22.04 LTS (most stable)
3. Save the ISO file

### Install VS Code
1. Go to [code.visualstudio.com](https://code.visualstudio.com)
2. Download and install
3. Add Extensions:
   - Python (Microsoft)
   - Pylance
   - Git Graph

### Install Python
1. Go to [python.org](https://www.python.org/downloads/)
2. Download Python 3.11+
3. **IMPORTANT:** Check "Add Python to PATH"
4. Verify: Open terminal and run `python --version`

---

## Step 2: Create Linux Virtual Machine (Days 2-3)

### Create VM
1. Open VirtualBox
2. Click "New"
3. Name: "Ubuntu Learning"
4. Type: Linux, Version: Ubuntu (64-bit)
5. Memory: 4GB (4096 MB)
6. Hard disk: 20GB dynamically allocated

### Install Ubuntu
1. Start the VM
2. Select your Ubuntu ISO
3. Choose "Install Ubuntu"
4. Follow wizard (defaults work fine)
5. Create user and password
6. Wait for installation (~10 minutes)

### First Login
- Reboot when prompted
- Login with your credentials
- Take a screenshot! 🎉

---

## Step 3: Learn Linux Commands (Days 3-4)

### Open Terminal
Press `Ctrl + Alt + T`

### Essential Commands
```bash
# Navigation
pwd                  # Current directory
ls                   # List files
cd Downloads         # Change directory
cd ..                # Go up one level
mkdir my_folder      # Create folder

# File operations
touch file.txt       # Create file
cat file.txt         # View file
cp file.txt copy.txt # Copy file
rm copy.txt          # Delete file
mv file.txt new.txt  # Rename file

# Permissions
chmod 755 script.sh  # Change permissions
chown user file.txt  # Change owner

# System info
whoami               # Current user
df -h                # Disk usage
top                  # Running processes
```

### Practice
```bash
mkdir cybersec_practice
cd cybersec_practice
touch learning_log.txt
echo "Started cybersecurity!" >> learning_log.txt
cat learning_log.txt
```

---

## Step 4: Write Your First Python Script (Days 4-5)

### Create File
```bash
nano hello_security.py
```

### Type This:
```python
#!/usr/bin/env python3
# My first security script!

print("Welcome to Cybersecurity!")

name = input("What's your name? ")
print(f"Hello, {name}!")

print("\n--- Port Calculator ---")
port = int(input("Enter a port (1-65535): "))
if port < 1024:
    print(f"Port {port} is a system port")
elif port < 49152:
    print(f"Port {port} is a user port")
else:
    print(f"Port {port} is a dynamic port")

print("\n--- First 10 ports ---")
for p in range(1, 11):
    print(f"Port {p}")
```

### Save and Run
```bash
# Save: Ctrl + X, then Y, then Enter
python3 hello_security.py
```

---

## Step 5: Watch First Tutorial (Day 5)

### Video
[CompTIA Network+ Part 1](https://www.youtube.com/watch?v=qiQ0PsHxXDc) by Professor Messer (~30 min)

### Take Notes
Create `notes.txt` with:
- What is the OSI Model?
- Why is it important?
- 3 new things you learned

---

## Week 1 Checklist

- [ ] VirtualBox installed
- [ ] Ubuntu installed on VM
- [ ] VS Code with Python extension
- [ ] Python installed and verified
- [ ] 20+ Linux commands practiced
- [ ] First Python script works
- [ ] First tutorial watched
- [ ] Joined r/cybersecurity
- [ ] Created learning folder
- [ ] Started learning log

---

## Troubleshooting

### VirtualBox won't start
- Enable virtualization in BIOS
- Check disk space
- YouTube: "Enable VT-x in BIOS"

### Ubuntu stuck
- Close and try again
- Use different VM settings
- Search the error

### Python won't run
```bash
python3 --version      # Check installation
ls hello_security.py   # Check file exists
python3 /full/path     # Use full path
```

### Can't copy/paste in VM
- Install Guest Additions (VirtualBox menu)
- Restart VM

---

## You Did It! 🎉

You're ready for **Phase 1, Month 1: Networking Basics**

**Next:** Start learning the OSI Model!
