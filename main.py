# """
# Automated Face Recognition Attendance System
# Main application with time-based attendance lock
# """
# import os
# import cv2
# import pickle
# import pandas as pd
# import face_recognition
# import numpy as np
# from datetime import datetime
# from config import (
#     ENCODINGS_FILE, STUDENTS_CSV, ATTENDANCE_CSV, ATTENDANCE_DIR,
#     WEBCAM_INDEX, ATTENDANCE_DEADLINE, TOLERANCE, SCALE_FACTOR,
#     WINDOW_NAME, FONT, FONT_SCALE, FONT_THICKNESS,
#     BOX_COLOR, TEXT_COLOR, LATE_COLOR, ATTENDANCE_CSV_HEADERS
# )


# class AttendanceSystem:
#     """
#     Automated Attendance System with Face Recognition
#     """
    
#     def __init__(self):
#         """Initialize the attendance system"""
#         self.known_encodings = {}
#         self.students_data = {}
#         self.marked_today = set()
#         self.load_encodings()
#         self.load_students_data()
#         self.ensure_attendance_file()
    
#     def load_encodings(self):
#         """Load face encodings from pickle file"""
#         if not os.path.exists(ENCODINGS_FILE):
#             print(f"ERROR: Encodings file not found: {ENCODINGS_FILE}")
#             print("Please run 'python encode_faces.py' first to generate encodings.")
#             exit(1)
        
#         try:
#             with open(ENCODINGS_FILE, 'rb') as f:
#                 self.known_encodings = pickle.load(f)
#             print(f"✓ Loaded encodings for {len(self.known_encodings)} students")
#         except Exception as e:
#             print(f"ERROR loading encodings: {str(e)}")
#             exit(1)
    
#     def load_students_data(self):
#         """Load student metadata from CSV"""
#         if not os.path.exists(STUDENTS_CSV):
#             print(f"ERROR: Students CSV not found: {STUDENTS_CSV}")
#             print("Please create students.csv with columns: roll_no,name,year,stream")
#             exit(1)
        
#         try:
#             df = pd.read_csv(STUDENTS_CSV)
#             for _, row in df.iterrows():
#                 self.students_data[row['roll_no']] = {
#                     'name': row['name'],
#                     'year': row['year'],
#                     'stream': row['stream']
#                 }
#             print(f"✓ Loaded data for {len(self.students_data)} students")
#         except Exception as e:
#             print(f"ERROR loading students data: {str(e)}")
#             exit(1)
    
#     def ensure_attendance_file(self):
#         """Create attendance directory and CSV if they don't exist"""
#         if not os.path.exists(ATTENDANCE_DIR):
#             os.makedirs(ATTENDANCE_DIR)
#             print(f"✓ Created attendance directory: {ATTENDANCE_DIR}")
        
#         if not os.path.exists(ATTENDANCE_CSV):
#             df = pd.DataFrame(columns=ATTENDANCE_CSV_HEADERS)
#             df.to_csv(ATTENDANCE_CSV, index=False)
#             print(f"✓ Created attendance CSV: {ATTENDANCE_CSV}")
    
#     def is_within_deadline(self):
#         """Check if current time is within attendance deadline"""
#         current_time = datetime.now().time()
#         return current_time <= ATTENDANCE_DEADLINE
    
#     def is_already_marked_today(self, roll_no):
#         """Check if student attendance is already marked today"""
#         if roll_no in self.marked_today:
#             return True
        
#         try:
#             df = pd.read_csv(ATTENDANCE_CSV)
#             today = datetime.now().strftime("%Y-%m-%d")
#             today_records = df[(df['roll_no'] == roll_no) & (df['date'] == today)]
#             return len(today_records) > 0
#         except Exception:
#             return False
    
#     def mark_attendance(self, roll_no, status):
#         """Mark attendance in CSV file"""
#         if roll_no not in self.students_data:
#             print(f"WARNING: Roll number {roll_no} not found in students.csv")
#             return False
        
#         student = self.students_data[roll_no]
#         now = datetime.now()
        
#         attendance_record = {
#             'roll_no': roll_no,
#             'name': student['name'],
#             'year': student['year'],
#             'stream': student['stream'],
#             'date': now.strftime("%Y-%m-%d"),
#             'time': now.strftime("%H:%M:%S"),
#             'status': status
#         }
        
#         try:
#             df = pd.DataFrame([attendance_record])
#             df.to_csv(ATTENDANCE_CSV, mode='a', header=False, index=False)
#             self.marked_today.add(roll_no)
#             return True
#         except Exception as e:
#             print(f"ERROR marking attendance: {str(e)}")
#             return False
    
#     def recognize_face(self, face_encoding):
#         """
#         Compare face encoding with known encodings
#         Returns: roll_no if match found, None otherwise
#         """
#         for roll_no, encodings_list in self.known_encodings.items():
#             for known_encoding in encodings_list:
#                 match = face_recognition.compare_faces(
#                     [known_encoding], face_encoding, tolerance=TOLERANCE
#                 )
#                 if match[0]:
#                     return roll_no
#         return None
    
#     def process_frame(self, frame):
#         """Process video frame for face detection and recognition"""
#         # Resize frame for faster processing
#         small_frame = cv2.resize(frame, (0, 0), fx=SCALE_FACTOR, fy=SCALE_FACTOR)
#         rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
#         # Detect faces
#         face_locations = face_recognition.face_locations(rgb_small_frame, model="hog")
#         face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
        
#         # Process each detected face
#         for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
#             # Scale back up face locations
#             top = int(top / SCALE_FACTOR)
#             right = int(right / SCALE_FACTOR)
#             bottom = int(bottom / SCALE_FACTOR)
#             left = int(left / SCALE_FACTOR)
            
#             # Recognize face
#             roll_no = self.recognize_face(face_encoding)
            
#             if roll_no:
#                 # Check if already marked today
#                 if self.is_already_marked_today(roll_no):
#                     label = f"{roll_no} - Already Marked"
#                     color = (255, 165, 0)  # Orange
                
#                 # Check time deadline
#                 elif not self.is_within_deadline():
#                     label = f"{roll_no} - LATE (Denied)"
#                     color = LATE_COLOR
#                     print(f"Late - Attendance Denied: {roll_no} - {self.students_data.get(roll_no, {}).get('name', 'Unknown')}")
                
#                 else:
#                     # Mark attendance
#                     if self.mark_attendance(roll_no, "Present"):
#                         student = self.students_data[roll_no]
#                         label = f"{roll_no} - Present"
#                         color = BOX_COLOR
#                         print(f"✓ Attendance Marked: {roll_no} - {student['name']} ({student['stream']} - Year {student['year']})")
#                     else:
#                         label = f"{roll_no} - Error"
#                         color = LATE_COLOR
#             else:
#                 label = "Unknown"
#                 color = LATE_COLOR
            
#             # Draw rectangle around face
#             cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            
#             # Draw label background
#             cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
            
#             # Draw label text
#             cv2.putText(frame, label, (left + 6, bottom - 6), 
#                        FONT, FONT_SCALE, TEXT_COLOR, FONT_THICKNESS)
        
#         return frame
    
#     def display_info(self, frame):
#         """Display system information on frame"""
#         current_time = datetime.now()
#         time_str = current_time.strftime("%H:%M:%S")
#         date_str = current_time.strftime("%Y-%m-%d")
        
#         # Check if within deadline
#         within_deadline = self.is_within_deadline()
#         deadline_str = ATTENDANCE_DEADLINE.strftime("%H:%M")
        
#         # Display date and time
#         cv2.putText(frame, f"Date: {date_str}", (10, 30), 
#                    FONT, 0.7, (255, 255, 255), 2)
#         cv2.putText(frame, f"Time: {time_str}", (10, 60), 
#                    FONT, 0.7, (255, 255, 255), 2)
        
#         # Display deadline status
#         if within_deadline:
#             status_text = f"Attendance Open (Deadline: {deadline_str})"
#             status_color = (0, 255, 0)
#         else:
#             status_text = f"Attendance Closed (Deadline: {deadline_str})"
#             status_color = (0, 0, 255)
        
#         cv2.putText(frame, status_text, (10, 90), 
#                    FONT, 0.7, status_color, 2)
        
#         # Display instructions
#         cv2.putText(frame, "Press 'q' to quit", (10, frame.shape[0] - 20), 
#                    FONT, 0.6, (255, 255, 255), 1)
        
#         return frame
    
#     def run(self):
#         """Run the attendance system"""
#         print("\n" + "=" * 60)
#         print("AUTOMATED FACE RECOGNITION ATTENDANCE SYSTEM")
#         print("=" * 60)
#         print(f"Attendance Deadline: {ATTENDANCE_DEADLINE.strftime('%H:%M')}")
#         print(f"Webcam Index: {WEBCAM_INDEX}")
#         print("\nStarting camera... Press 'q' to quit")
#         print("=" * 60 + "\n")
        
#         # Open webcam
#         video_capture = cv2.VideoCapture(WEBCAM_INDEX)
        
#         if not video_capture.isOpened():
#             print(f"ERROR: Could not open webcam (index: {WEBCAM_INDEX})")
#             print("Try changing WEBCAM_INDEX in config.py (0, 1, or 2)")
#             return
        
#         print("✓ Camera started successfully\n")
        
#         try:
#             while True:
#                 # Capture frame
#                 ret, frame = video_capture.read()
                
#                 if not ret:
#                     print("ERROR: Failed to capture frame from webcam")
#                     break
                
#                 # Process frame
#                 frame = self.process_frame(frame)
                
#                 # Display info
#                 frame = self.display_info(frame)
                
#                 # Show frame
#                 cv2.imshow(WINDOW_NAME, frame)
                
#                 # Check for quit
#                 if cv2.waitKey(1) & 0xFF == ord('q'):
#                     print("\nExiting attendance system...")
#                     break
        
#         except KeyboardInterrupt:
#             print("\n\nInterrupted by user")
        
#         except Exception as e:
#             print(f"\nERROR: {str(e)}")
        
#         finally:
#             # Cleanup
#             video_capture.release()
#             cv2.destroyAllWindows()
#             print("\n✓ Camera released and windows closed")
#             print(f"✓ Attendance saved to: {ATTENDANCE_CSV}")
#             print("\nThank you for using the Automated Attendance System!")


# def main():
#     """Main entry point"""
#     system = AttendanceSystem()
#     system.run()


# if __name__ == "__main__":
#     main()






















"""
Automated Face Recognition Attendance System
Main application with time-based attendance lock
"""

import os
import cv2
import pickle
import pandas as pd
import face_recognition
from datetime import datetime
from config import (
    ENCODINGS_FILE, STUDENTS_CSV, ATTENDANCE_CSV, ATTENDANCE_DIR,
    WEBCAM_INDEX, ATTENDANCE_DEADLINE, TOLERANCE, SCALE_FACTOR,
    WINDOW_NAME, FONT, FONT_SCALE, FONT_THICKNESS,
    BOX_COLOR, TEXT_COLOR, LATE_COLOR, ATTENDANCE_CSV_HEADERS
)


class AttendanceSystem:

    def __init__(self):
        self.known_encodings = {}
        self.students_data = {}
        self.marked_today = set()
        self.load_encodings()
        self.load_students_data()
        self.ensure_attendance_file()

    def load_encodings(self):
        with open(ENCODINGS_FILE, "rb") as f:
            self.known_encodings = pickle.load(f)
        print(f"✓ Loaded encodings for {len(self.known_encodings)} students")

    def load_students_data(self):
        df = pd.read_csv(STUDENTS_CSV)
        for _, row in df.iterrows():
            self.students_data[row["roll_no"]] = {
                "name": row["name"],
                "year": row["year"],
                "stream": row["stream"]
            }
        print(f"✓ Loaded data for {len(self.students_data)} students")

    def ensure_attendance_file(self):
        if not os.path.exists(ATTENDANCE_DIR):
            os.makedirs(ATTENDANCE_DIR)

        if not os.path.exists(ATTENDANCE_CSV):
            df = pd.DataFrame(columns=ATTENDANCE_CSV_HEADERS)
            df.to_csv(ATTENDANCE_CSV, index=False)

    def is_within_deadline(self):
        return datetime.now().time() <= ATTENDANCE_DEADLINE

    def is_already_marked_today(self, roll_no):
        df = pd.read_csv(ATTENDANCE_CSV)
        today = datetime.now().strftime("%Y-%m-%d")
        return not df[(df["roll_no"] == roll_no) & (df["date"] == today)].empty

    def mark_attendance(self, roll_no, status):
        student = self.students_data[roll_no]
        now = datetime.now()

        new_row = {
            "roll_no": roll_no,
            "name": student["name"],
            "year": student["year"],
            "stream": student["stream"],
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "status": status
        }

        df = pd.read_csv(ATTENDANCE_CSV)
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(ATTENDANCE_CSV, index=False)

        self.marked_today.add(roll_no)
        return True

    def recognize_face(self, face_encoding):
        for roll_no, enc_list in self.known_encodings.items():
            matches = face_recognition.compare_faces(enc_list, face_encoding, TOLERANCE)
            if True in matches:
                return roll_no
        return None

    # def recognize_face(self, face_encoding):
    #     best_roll_no = None
    #     best_distance = 1.0  # higher than any valid match

    #     for roll_no, enc_list in self.known_encodings.items():
    #         distances = face_recognition.face_distance(enc_list, face_encoding)
    #         min_distance = distances.min()

    #         if min_distance < best_distance:
    #             best_distance = min_distance
    #             best_roll_no = roll_no

    #     if best_distance < TOLERANCE:
    #         return best_roll_no
    #     else:
    #         return None

    def process_frame(self, frame):
        small = cv2.resize(frame, (0, 0), fx=SCALE_FACTOR, fy=SCALE_FACTOR)
        rgb_small = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

        locations = face_recognition.face_locations(rgb_small)
        encodings = face_recognition.face_encodings(rgb_small, locations)

        for (top, right, bottom, left), encoding in zip(locations, encodings):
            top = int(top / SCALE_FACTOR)
            right = int(right / SCALE_FACTOR)
            bottom = int(bottom / SCALE_FACTOR)
            left = int(left / SCALE_FACTOR)

            roll_no = self.recognize_face(encoding)

            if roll_no:
                if self.is_already_marked_today(roll_no):
                    label = f"{roll_no} - Already Marked"
                    color = (0, 165, 255)
                elif not self.is_within_deadline():
                    if not self.is_already_marked_today(roll_no):
                        self.mark_attendance(roll_no, "Late")
                        print(f"Late Attendance Recorded: {roll_no}")

                    label = f"{roll_no} - Late"
                    color = LATE_COLOR
                else:
                    self.mark_attendance(roll_no, "Present")
                    label = f"{roll_no} - Present"
                    color = BOX_COLOR
            else:
                label = "Unknown"
                color = LATE_COLOR

            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.rectangle(frame, (left, bottom - 30), (right, bottom), color, cv2.FILLED)
            cv2.putText(frame, label, (left + 6, bottom - 6),
                        FONT, FONT_SCALE, TEXT_COLOR, FONT_THICKNESS)

        return frame

    def display_info(self, frame):
        now = datetime.now()
        cv2.putText(frame, f"Date: {now.strftime('%Y-%m-%d')}", (10, 30),
                    FONT, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Time: {now.strftime('%H:%M:%S')}", (10, 60),
                    FONT, 0.7, (255, 255, 255), 2)
        return frame

    def run(self):
        cap = cv2.VideoCapture(WEBCAM_INDEX)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = self.process_frame(frame)
            frame = self.display_info(frame)

            cv2.imshow(WINDOW_NAME, frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()
        print(f"\n✓ Attendance saved neatly to {ATTENDANCE_CSV}")


def main():
    AttendanceSystem().run()


if __name__ == "__main__":
    main()
