import csv

# Open CSV file
file = open("student.csv", "w", newline="")
writer = csv.writer(file)

# Write header
writer.writerow(["RollNo", "Name", "Marks"])

# Loop to take 15 records input from user
for i in range(1, 16):
    print(f"\nEnter details for student {i}:")
    
    rollno = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))
    
    # Write record into CSV
    writer.writerow([rollno, name, marks])

file.close()

print("\nstudent.csv created successfully with 15 records.")
