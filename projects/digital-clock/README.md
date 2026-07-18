# 🕐 Digital Clock with Multiple Time Zones

A Python application that displays the current time in different time zones around the world.

---

## ✨ Features

✅ **Display all time zones** - View current time in 13+ major cities
✅ **View specific timezone** - Get detailed info for any timezone
✅ **List available zones** - See all configured timezones
✅ **Add custom timezone** - Add your own timezones dynamically
✅ **Clean formatting** - Easy to read display
✅ **Date & Time** - Shows both date and time
✅ **UTC Offset** - Display timezone offset from UTC

---

## 🗺️ Pre-configured Time Zones

- **UTC** - Coordinated Universal Time
- **US Zones:**
  - Eastern (New York)
  - Central (Chicago)
  - Mountain (Denver)
  - Pacific (Los Angeles)
- **Europe:**
  - London
  - Paris
- **Asia:**
  - Tokyo
  - Dubai
  - Singapore
  - Hong Kong
  - India (Delhi)
- **Australia:**
  - Sydney

---

## 🚀 Installation

### Step 1: Install Python (if not already installed)
```bash
python3 --version
```

### Step 2: Install Required Package
```bash
pip install pytz
```

Or using requirements.txt:
```bash
pip install -r requirements.txt
```

---

## 💻 Usage

### Run the Clock
```bash
python3 clock.py
```

### Menu Options

**Option 1: Display all time zones**
```
Enter your choice: 1
```
Shows current time in all configured timezones simultaneously

**Option 2: Display specific time zone**
```
Enter your choice: 2
Enter timezone code: US/Eastern
```
Shows detailed info for a specific timezone

**Option 3: Show available time zones**
```
Enter your choice: 3
```
Lists all timezone codes and names

**Option 4: Add custom time zone**
```
Enter your choice: 4
Enter timezone code (e.g., Asia/Bangkok): Asia/Bangkok
Enter timezone name (e.g., Bangkok): Bangkok
```
Adds a new timezone to the clock

**Option 5: Exit**
```
Enter your choice: 5
```
Exit the application

---

## 📋 Example Output

```
============================================================
           DIGITAL CLOCK - WORLD TIME
============================================================
Eastern (New York)   | 14:30:45 | 2024-07-18
Central (Chicago)    | 13:30:45 | 2024-07-18
Mountain (Denver)    | 12:30:45 | 2024-07-18
Pacific (Los Angeles)| 11:30:45 | 2024-07-18
London               | 19:30:45 | 2024-07-18
Paris                | 20:30:45 | 2024-07-18
Tokyo                | 03:30:45 | 2024-07-19
Dubai                | 22:30:45 | 2024-07-18
Singapore            | 02:30:45 | 2024-07-19
Hong Kong            | 02:30:45 | 2024-07-19
Sydney               | 04:30:45 | 2024-07-19
India (Delhi)        | 00:00:45 | 2024-07-19
UTC                  | 18:30:45 | 2024-07-18
============================================================
```

---

## 🛠️ How It Works

### Class Structure

**DigitalClock Class:**
- `__init__()` - Initialize with common timezones
- `display_clock()` - Show all timezones
- `display_single_timezone()` - Show specific timezone
- `display_available_zones()` - List all timezones
- `add_timezone()` - Add custom timezone

### Key Functions

```python
# Create clock instance
clock = DigitalClock()

# Display all times
clock.display_clock()

# Get specific timezone
clock.display_single_timezone('US/Eastern')

# Add new timezone
clock.add_timezone('Asia/Bangkok', 'Bangkok')
```

---

## 📚 Common Timezone Codes

### Americas
- `US/Eastern` - Eastern Time
- `US/Central` - Central Time
- `US/Mountain` - Mountain Time
- `US/Pacific` - Pacific Time
- `America/Toronto` - Toronto
- `America/Mexico_City` - Mexico City
- `America/Argentina/Buenos_Aires` - Buenos Aires

### Europe
- `Europe/London` - London
- `Europe/Paris` - Paris
- `Europe/Berlin` - Berlin
- `Europe/Moscow` - Moscow
- `Europe/Athens` - Athens

### Asia
- `Asia/Tokyo` - Tokyo
- `Asia/Shanghai` - Shanghai
- `Asia/Hong_Kong` - Hong Kong
- `Asia/Singapore` - Singapore
- `Asia/Bangkok` - Bangkok
- `Asia/Dubai` - Dubai
- `Asia/Kolkata` - India

### Australia & Pacific
- `Australia/Sydney` - Sydney
- `Australia/Melbourne` - Melbourne
- `Australia/Brisbane` - Brisbane
- `Pacific/Auckland` - New Zealand

---

## 🔧 Customization

### Add More Timezones

Edit the `__init__` method in `clock.py`:

```python
self.timezones = {
    'UTC': 'UTC',
    'US/Eastern': 'Eastern (New York)',
    'Your/Timezone': 'Your City Name',  # Add here
}
```

### Modify Time Format

Edit the time format strings:

```python
time_str = current_time.strftime("%H:%M:%S")  # Change format here
date_str = current_time.strftime("%Y-%m-%d")  # Or here
```

### Formats:
- `%H:%M:%S` - 14:30:45 (24-hour)
- `%I:%M:%S %p` - 02:30:45 PM (12-hour)
- `%Y-%m-%d` - 2024-07-18
- `%A, %B %d, %Y` - Thursday, July 18, 2024

---

## 🧪 Testing

### Test 1: Display All Times
```bash
python3 clock.py
# Select option 1
```

### Test 2: Check Specific Timezone
```bash
python3 clock.py
# Select option 2
# Enter: US/Pacific
```

### Test 3: Add New Timezone
```bash
python3 clock.py
# Select option 4
# Enter: Asia/Bangkok and Bangkok
```

---

## 📦 Dependencies

- **Python 3.6+**
- **pytz** - Python timezone library

```bash
pip install pytz
```

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pytz'"
**Solution:**
```bash
pip install pytz
```

### Issue: "Invalid timezone code"
**Solution:**
Make sure you use valid IANA timezone codes from the list above.
Check: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones

### Issue: Time shows wrong offset
**Solution:**
Your system time might be set incorrectly. Check system time settings.

---

## 🎯 Learning Outcomes

After completing this project, you'll learn:
- ✅ Working with Python datetime module
- ✅ Using pytz for timezone handling
- ✅ Object-oriented programming (classes, methods)
- ✅ User input and menu systems
- ✅ String formatting and display
- ✅ Error handling
- ✅ Dictionary data structures

---

## 🚀 Enhancements

Try adding:
1. **GUI Interface** - Use Tkinter or PyQt
2. **Alarm Feature** - Set alarms for different timezones
3. **World Map** - Display times on a world map
4. **File Saving** - Save timezone configurations
5. **Time Difference** - Calculate time differences between zones
6. **24-hour Format Toggle** - Switch between 24/12-hour format

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

Created as a learning project for Python beginners.

---

## 📞 Support

If you encounter any issues:
1. Check the Troubleshooting section
2. Verify your Python and pytz versions
3. Check timezone code spelling
4. Open an Issue on GitHub

---

**Happy coding! ⏰**
