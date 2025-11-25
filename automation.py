import csv
from datetime import datetime

# File path for attendance
attendance_file = 'attendance.csv'

def mark_attendance(employee_id):
    now = datetime.now()
    timestamp = now.strftime('%Y-%m-%d %H:%M:%S')
    status = 'Present'

    # Check if file exists, else create with headers
    try:
        with open(attendance_file, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['EmployeeID', 'Timestamp', 'Status'])
    except FileExistsError:
        pass

    # Append attendance record
    with open(attendance_file, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([employee_id, timestamp, status])
    print(f'Attendance marked for Employee {employee_id} at {timestamp}')

# Example of marking attendance
employee_id = input('Enter Employee ID: ')
mark_attendance(employee_id)
