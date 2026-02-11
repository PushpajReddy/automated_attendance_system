# Automated Attendance System using Face Recognition

A complete, production-ready automated attendance system that uses face recognition with strict time-based attendance locking. Built with Python, OpenCV, and the face_recognition library.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [System Workflow](#system-workflow)
4. [Technologies Used](#technologies-used)
5. [Folder Structure](#folder-structure)
6. [Dataset & Metadata Format](#dataset--metadata-format)
7. [Installation Instructions](#installation-instructions)
8. [How to Run the Project](#how-to-run-the-project)
9. [Attendance Rules](#attendance-rules)
10. [Common Errors & Fixes](#common-errors--fixes)
11. [Future Enhancements](#future-enhancements)

---

## 🎯 Project Overview

This system automates the attendance marking process using facial recognition technology. It captures live video from a webcam, detects and recognizes student faces, and marks attendance only if the student arrives before a predetermined deadline.

**Key Highlights:**
- Real-time face detection and recognition
- Time-based attendance lock (09:10 AM deadline)
- Automatic logging to CSV with complete student metadata
- Prevention of duplicate attendance entries
- Status tracking (Present/Late)

---

## ✨ Features

### Core Features
- ✅ **Live Face Recognition**: Real-time face detection and recognition via webcam
- ✅ **Time-Based Lock**: Attendance only accepted before 09:10 AM deadline
- ✅ **Student Metadata**: Fetches roll number, name, year, and stream from CSV
- ✅ **Duplicate Prevention**: Prevents marking attendance multiple times per day
- ✅ **CSV Logging**: Saves attendance with date, time, and status
- ✅ **Visual Feedback**: On-screen display of recognition status
- ✅ **Late Detection**: Logs "Late - Attendance Denied" after deadline

### Technical Features
- ⚙️ **Configurable Settings**: Easy configuration via config.py
- 🔒 **Robust Error Handling**: Comprehensive error messages and validation
- 💾 **Persistent Storage**: Face encodings stored in pickle format
- 🖥️ **Windows Compatible**: Tested on Windows 10/11
- 📊 **Scalable**: Supports multiple students with multiple images per student

---

## 🔄 System Workflow

### Step-by-Step Process

#### Phase 1: Setup & Encoding
1. **Dataset Preparation**
   - Create folders named with student roll numbers
   - Add multiple face images (JPG/PNG) in each folder

2. **Face Encoding Generation**
   - Run `encode_faces.py`
   - System loads all student images
   - Detects faces in each image
   - Generates 128-dimensional face encodings
   - Saves encodings to `encodings.pkl`

#### Phase 2: Attendance Marking
1. **System Initialization**
   - Run `face_recognition_attendance.py`
   - Loads pre-generated face encodings
   - Loads student metadata from `students.csv`
   - Starts webcam capture

2. **Real-Time Processing**
   - Captures video frames continuously
   - Detects faces in each frame (using HOG algorithm)
   - Generates encodings for detected faces
   - Compares with known encodings (tolerance: 0.6)

3. **Attendance Decision**
   ```
   IF face_recognized AND not_already_marked:
       IF current_time <= 09:10 AM:
           Status = "Present"
           Mark attendance in CSV
           Display: "Roll_No - Present"
       ELSE:
           Status = "Late"
           Do NOT mark attendance
           Display: "Roll_No - LATE (Denied)"
   ELSE IF already_marked:
       Display: "Roll_No - Already Marked"
   ELSE:
       Display: "Unknown"
   ```

4. **Data Logging**
   - Attendance record includes:
     - Roll Number
     - Name
     - Year
     - Stream
     - Date (YYYY-MM-DD)
     - Time (HH:MM:SS)
     - Status (Present/Late)

---

## 🛠️ Technologies Used

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.9+ | Core programming language |
| **OpenCV** | 4.8.1 | Video capture and image processing |
| **face_recognition** | 1.3.0 | Face detection and recognition |
| **dlib** | 19.24.2 | Face detection models (HOG) |
| **NumPy** | 1.24.3 | Numerical operations on face encodings |
| **Pandas** | 2.0.3 | CSV operations and data management |
| **CMake** | 3.27.0 | Building dlib (required dependency) |

---

## 📁 Folder Structure

```
project/
│
├── dataset/                          # Student face images
│   ├── 23241A66D5/                  # Roll number folder
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── img3.jpg
│   ├── 23241A66D6/
│   │   ├── img1.jpg
│   │   └── img2.jpg
│   └── ...
│
├── attendance/                       # Attendance records
│   └── attendance.csv               # Daily attendance log
│
├── students.csv                      # Student metadata database
├── encodings.pkl                     # Saved face encodings (generated)
│
├── config.py                         # System configuration
├── encode_faces.py                   # Face encoding generator
├── face_recognition_attendance.py    # Main attendance system
│
├── requirements.txt                  # Python dependencies
└── README.md                         # Documentation (this file)
```

### File Descriptions

**config.py**
- Centralized configuration management
- Paths, deadlines, webcam settings
- Face recognition parameters
- Display settings

**encode_faces.py**
- Loads student images from dataset
- Detects faces using HOG model
- Generates 128-D face encodings
- Saves encodings to pickle file
- Error handling for missing/invalid images

**face_recognition_attendance.py**
- Main application entry point
- Webcam capture and frame processing
- Face detection and recognition
- Time validation and attendance marking
- Real-time visual feedback
- CSV logging

**students.csv**
- Student metadata database
- Maps roll numbers to personal information
- Columns: roll_no, name, year, stream

**attendance/attendance.csv**
- Attendance records (auto-generated)
- Columns: roll_no, name, year, stream, date, time, status
- One record per attendance entry

**encodings.pkl**
- Binary file storing face encodings
- Generated by encode_faces.py
- Loaded by face_recognition_attendance.py

---

## 📊 Dataset & Metadata Format

### Dataset Structure

```
dataset/
├── 23241A66D5/          ← Folder name = Roll Number
│   ├── img1.jpg        ← Multiple images per student
│   ├── img2.jpg
│   └── img3.jpg
├── 23241A66D6/
│   ├── photo1.jpg
│   └── photo2.png
└── ...
```

**Dataset Guidelines:**
- ✅ Folder name MUST be the student's roll number
- ✅ Use 3-10 images per student for better accuracy
- ✅ Supported formats: JPG, JPEG, PNG
- ✅ Images should be clear, well-lit, front-facing
- ✅ Avoid multiple faces in one image
- ✅ Varied angles improve recognition accuracy

### Students Metadata (students.csv)

**Format:**
```csv
roll_no,name,year,stream
23241A66D5,Pushpaj Reddy,3,AIML
23241A66D6,Rahul Kumar,3,AIML
23241A66D7,Priya Sharma,3,CSE
```

**Rules:**
- ✅ First row MUST be headers
- ✅ `roll_no` must match dataset folder names
- ✅ All fields are required (no empty cells)
- ✅ Use commas as separators (CSV format)
- ✅ No quotes needed unless data contains commas

### Attendance Output (attendance/attendance.csv)

**Format:**
```csv
roll_no,name,year,stream,date,time,status
23241A66D5,Pushpaj Reddy,3,AIML,2025-01-30,09:05:32,Present
23241A66D6,Rahul Kumar,3,AIML,2025-01-30,09:15:10,Late
```

**Columns:**
- `roll_no`: Student roll number
- `name`: Student name (from students.csv)
- `year`: Academic year
- `stream`: Course/stream
- `date`: Attendance date (YYYY-MM-DD)
- `time`: Attendance time (HH:MM:SS)
- `status`: Present or Late

---

## 📥 Installation Instructions

### Prerequisites

- **Operating System**: Windows 10 or Windows 11
- **Python**: Version 3.9 or higher
- **Webcam**: Built-in or USB webcam
- **Administrator Access**: For installing Visual Studio Build Tools

### Step-by-Step Installation

#### Step 1: Install Python

1. Download Python from: https://www.python.org/downloads/
2. Run the installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
   ```bash
   python --version
   ```

#### Step 2: Install Visual Studio Build Tools (Required for dlib)

dlib requires C++ compiler tools:

1. Download: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Install "Desktop development with C++"
3. Restart your computer after installation

#### Step 3: Install CMake

1. Download from: https://cmake.org/download/
2. Run installer
3. Select "Add CMake to system PATH for all users"
4. Verify:
   ```bash
   cmake --version
   ```

#### Step 4: Create Project Directory

```bash
mkdir AttendanceSystem
cd AttendanceSystem
```

#### Step 5: Copy Project Files

Place all provided Python files in the project directory:
- config.py
- encode_faces.py
- face_recognition_attendance.py
- requirements.txt
- students.csv

#### Step 6: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note**: This may take 10-15 minutes as dlib needs to be compiled.

#### Alternative: Install packages individually
```bash
pip install cmake
pip install dlib
pip install opencv-python
pip install face-recognition
pip install numpy
pip install pandas
```

#### Step 7: Create Required Directories

```bash
mkdir dataset
mkdir attendance
```

#### Step 8: Setup Dataset

1. Create folders in `dataset/` with roll numbers as names:
   ```bash
   mkdir dataset/23241A66D5
   mkdir dataset/23241A66D6
   ```

2. Add student images:
   - Place 3-10 clear photos in each folder
   - Name doesn't matter (img1.jpg, photo.png, etc.)
   - Ensure only one face per image

#### Step 9: Update students.csv

Edit `students.csv` with your student data:
```csv
roll_no,name,year,stream
23241A66D5,Pushpaj Reddy,3,AIML
23241A66D6,Your Name,3,CSE
```

---

## 🚀 How to Run the Project

### Complete Workflow

#### Phase 1: Generate Face Encodings (One-time setup)

```bash
python encode_faces.py
```

**Expected Output:**
```
============================================================
FACE ENCODING GENERATOR
============================================================

Found 4 student folders
------------------------------------------------------------

Processing: 23241A66D5
  Images found: 3
  ✓ Encoded: img1.jpg
  ✓ Encoded: img2.jpg
  ✓ Encoded: img3.jpg
  Total encodings for 23241A66D5: 3

...

============================================================
SUMMARY:
  Total students processed: 4
  Students with valid encodings: 4
  Total images processed: 12
  Successful encodings: 12
============================================================

✓ Encodings saved successfully to: encodings.pkl
```

**Troubleshooting Encoding Issues:**
- If "No face detected": Ensure images are clear and front-facing
- If "Multiple faces detected": Use images with only one person
- If "No images found": Check image format (JPG, PNG only)

#### Phase 2: Run Attendance System

```bash
python face_recognition_attendance.py
```

**Expected Output:**
```
============================================================
AUTOMATED FACE RECOGNITION ATTENDANCE SYSTEM
============================================================
Attendance Deadline: 09:10
Webcam Index: 0

Starting camera... Press 'q' to quit
============================================================

✓ Camera started successfully

✓ Attendance Marked: 23241A66D5 - Pushpaj Reddy (AIML - Year 3)
```

**Using the System:**
1. Stand in front of the webcam
2. Wait for face detection (green box appears)
3. System recognizes face and displays roll number
4. If before 09:10 AM: "Present" status, attendance marked
5. If after 09:10 AM: "LATE (Denied)" status, no attendance
6. Press 'q' to quit

#### Checking Attendance Records

```bash
# View attendance file
type attendance\attendance.csv        # Windows CMD
cat attendance/attendance.csv         # Git Bash / Linux

# Or open in Excel / Text Editor
```

### Command Reference

```bash
# Generate encodings (run once, or when adding new students)
python encode_faces.py

# Start attendance system
python face_recognition_attendance.py

# Check Python version
python --version

# List installed packages
pip list

# Update a package
pip install --upgrade package_name
```

---

## ⏰ Attendance Rules

### Time-Based Rules

| Current Time | System Behavior | Status | Attendance Marked? |
|--------------|----------------|--------|-------------------|
| ≤ 09:10 AM | Accepts attendance | Present | ✅ Yes |
| > 09:10 AM | Rejects attendance | Late | ❌ No |

### Configuration

Edit `config.py` to change times:
```python
CLASS_START_TIME = time(9, 0)      # 09:00 AM
ATTENDANCE_DEADLINE = time(9, 10)  # 09:10 AM
```

### Attendance Policies

1. **One Attendance Per Day**
   - Each student can mark attendance only once per day
   - Subsequent attempts show "Already Marked"

2. **Real-time Deadline Check**
   - System checks current time for each recognition
   - Deadline enforced at second-level precision

3. **Late Policy**
   - Late arrivals are logged in console
   - NOT saved to attendance.csv
   - Prevents grade manipulation

4. **Unknown Face Policy**
   - Unrecognized faces show "Unknown"
   - No attendance marked
   - No error logs

### Status Definitions

| Status | Meaning | Recorded? |
|--------|---------|-----------|
| **Present** | On time (≤ deadline) | ✅ Yes |
| **Late** | After deadline | ❌ No |
| **Already Marked** | Duplicate attempt | ❌ No |
| **Unknown** | Face not recognized | ❌ No |

---

## 🔧 Common Errors & Fixes

### Installation Errors

#### Error: "No module named 'face_recognition'"
**Cause**: Package not installed
**Solution**:
```bash
pip install face-recognition
```

#### Error: "dlib installation failed"
**Cause**: Missing Visual Studio Build Tools or CMake
**Solution**:
1. Install Visual Studio Build Tools (C++ components)
2. Install CMake
3. Restart computer
4. Try: `pip install dlib`

#### Error: "Microsoft Visual C++ 14.0 is required"
**Cause**: Missing C++ compiler
**Solution**: Install Visual Studio Build Tools from:
https://visualstudio.microsoft.com/visual-cpp-build-tools/

### Runtime Errors

#### Error: "Could not open webcam (index: 0)"
**Cause**: Wrong webcam index or camera in use
**Solution**:
1. Edit `config.py`:
   ```python
   WEBCAM_INDEX = 1  # Try 1, 2, or 3
   ```
2. Close other apps using the camera
3. Check camera permissions in Windows Settings

#### Error: "Encodings file not found"
**Cause**: Haven't run `encode_faces.py` yet
**Solution**:
```bash
python encode_faces.py
```

#### Error: "Students CSV not found"
**Cause**: Missing students.csv file
**Solution**:
Create `students.csv` in project root:
```csv
roll_no,name,year,stream
23241A66D5,John Doe,3,CSE
```

#### Error: "No face detected in img1.jpg"
**Cause**: Poor image quality or no face visible
**Solution**:
- Use clear, well-lit, front-facing photos
- Ensure face is clearly visible
- Remove sunglasses/masks
- Use images with only one person

### Recognition Issues

#### Problem: System shows "Unknown" for known students
**Causes & Solutions**:
1. **Low-quality dataset images**
   - Use 5+ clear images per student
   - Include varied angles and lighting

2. **Tolerance too strict**
   - Edit `config.py`:
     ```python
     TOLERANCE = 0.7  # Increase from 0.6
     ```

3. **Different appearance**
   - Update dataset with recent photos
   - Re-run `encode_faces.py`

#### Problem: Wrong student recognized
**Causes & Solutions**:
1. **Similar faces in dataset**
   - Use more images per student (8-10)
   - Ensure images are distinct

2. **Tolerance too loose**
   - Edit `config.py`:
     ```python
     TOLERANCE = 0.5  # Decrease from 0.6
     ```

#### Problem: Slow performance
**Causes & Solutions**:
1. **Low-end hardware**
   - Reduce SCALE_FACTOR in `config.py`:
     ```python
     SCALE_FACTOR = 0.5  # Increase from 0.25
     ```

2. **High-resolution webcam**
   - Use lower resolution in webcam settings

### Data Issues

#### Problem: Attendance not saving
**Cause**: Permission issues or disk full
**Solution**:
1. Run as Administrator
2. Check disk space
3. Verify attendance directory exists

#### Problem: Duplicate entries in CSV
**Cause**: Bug or manual CSV editing
**Solution**:
1. System prevents duplicates automatically
2. If manual editing needed, delete duplicates
3. Restart attendance system

---

## 🚀 Future Enhancements

### Planned Features

1. **Database Integration**
   - Replace CSV with SQLite/MySQL
   - Better query performance
   - Relational data management

2. **Web Dashboard**
   - Flask/Django web interface
   - Real-time attendance monitoring
   - Attendance reports and analytics
   - Export to PDF/Excel

3. **Multi-Camera Support**
   - Multiple entry points
   - Concurrent recognition
   - Load balancing

4. **Mobile App**
   - Android/iOS attendance app
   - Push notifications
   - Remote monitoring

5. **Advanced Analytics**
   - Attendance percentage calculation
   - Late arrival patterns
   - Monthly/semester reports
   - Graphical visualizations

6. **Cloud Integration**
   - AWS/Azure deployment
   - Cloud storage for images
   - Scalable architecture

7. **Email/SMS Notifications**
   - Automated attendance confirmations
   - Late arrival alerts
   - Absence notifications to parents

8. **Anti-Spoofing**
   - Liveness detection
   - 3D face verification
   - Anti-photo spoofing

9. **Multiple Class Support**
   - Different deadlines per class
   - Subject-wise attendance
   - Room/location tracking

10. **Export Features**
    - PDF reports
    - Excel exports
    - API endpoints

### Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly on Windows
5. Submit a pull request

### Known Limitations

- **CPU-only processing**: No GPU acceleration (slower on large datasets)
- **Single camera**: One webcam at a time
- **Windows-focused**: Primary testing on Windows OS
- **Manual deadline**: Requires code change to update times

---

## 📞 Support

For issues or questions:
1. Check "Common Errors & Fixes" section
2. Verify all installation steps completed
3. Check Python and package versions
4. Review console error messages

---

## 📄 License

This project is provided as-is for educational purposes.

---

## 🙏 Acknowledgments

- **face_recognition library**: Based on dlib's state-of-the-art face recognition
- **OpenCV**: Computer vision and video processing
- **dlib**: Face detection models

---

**Version**: 1.0.0  
**Last Updated**: January 2025  
**Compatible OS**: Windows 10/11  
**Python Version**: 3.9+

---

**Note**: This system is designed for educational institutions. Ensure compliance with local privacy laws and obtain necessary permissions before deployment.