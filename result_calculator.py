name=input("Enter Student Name: ")
roll=int(input("Enter Roll Number: "))
maths=float(input("Enter Maths Marks: "))
physics=float(input("Enter Physics Marks: "))
chemistry=float(input("Enter Chemistry Marks: "))
english=float(input("Enter English Marks: "))
computer=float(input("Enter Computer Marks: "))
total=maths+physics+chemistry+english+computer
average=total/5
percentage=(total/500)*100
print("\n========== STUDENT RESULT ==========")

print(f"Student Name: {name}")
print(f"Roll Number: {roll}")

print("------------------------------------")

print(f"Maths: {maths}")
print(f"Physics: {physics}")
print(f"Chemistry: {chemistry}")
print(f"English: {english}")
print(f"Computer: {computer}")

print("------------------------------------")

print(f"Total Marks: {total}/500")
print(f"Average: {average:.2f}")
print(f"Percentage: {percentage:.2f}%")

print("====================================")
