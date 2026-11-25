#This function gets the SUBJECT Names
def get_sub_name():    
    try:	
       sub_num = int(input ("Enter the number of subjects against which the student has to be ranked:"))
       sub_list = [" "] * sub_num

       for i in range(sub_num):			
           sub_list[i] = str(input(f"Enter the subject {i+1} name: "))

       return (sub_list)

    except Exception as e:
        print ("Error message: ", e) 

#The below function calculates grade
def get_stu_grade(x):
    stu_grade = " "
    try:
       if x >= 90 and x <= 100:
          stu_grade = "A"
       elif x >= 80 and x <= 89:
          stu_grade = "B"
       elif x >= 70 and x <= 79:
          stu_grade = "C"
       elif x >= 60 and x <= 79:
          stu_grade = "D"
       else:
          stu_grade = "E"
    except Exception as e:
          print ("Error while calculating grade ", e)

    return(stu_grade)

#The below function gets the students details
def get_stu_details(sub_list):

  with open ("Student.txt","w") as file:
    stu_dict = {}
    num_of_stu = int(input("Enter the class strength: "))
 

    for i in range(num_of_stu):
        stu_name = input("Enter name of the student: ")
        stu_dict["Name"] = stu_name

        stu_tot_marks = 0
        stu_avg_marks = 0
        sub_marks = 0

        for subject in sub_list:
            sub_marks = int(input(f"Enter marks for subject {subject}"))
            stu_dict[subject] = sub_marks
            stu_tot_marks +=  sub_marks

        stu_avg_marks = int(stu_tot_marks/len(sub_list))
        stu_dict["Average"] = stu_avg_marks
        stu_dict["Grade"] = get_stu_grade(stu_avg_marks)

        for key, value in stu_dict.items():
           file.write (f"{key}:{value}\n")

    file.close()

 #This displays the data in a Table form
def display_table():
   students = []
   student = {}

   with open("Student.txt", "r") as file:
      for line in file:
           line = line.strip()

           if not line:
              if student:
                 students.append(student)
                 student = {}
              continue

           key, value = line.split(":", 1)
           student[key] = value

        # Add the last student record
      if student:
         students.append(student)

    # Get all unique columns
   columns = []

   for student in students:
    for key in student.keys():
        if key not in columns:
            columns.append(key)

   # Print header

   for col in columns:
      print(f"{col:<15}", end="")
   print()

   print("-" * (15 * len(columns)))


   # Print rows
   for student in students:
       for col in columns:
           print(f"{str(student.get(col, '')):<15}", end="")
       print()

#This is the main function
def main():
    print ("Welcome to the Student's Grading System")
    sub_list = []
    sub_list= get_sub_name()
    print (sub_list)

    get_stu_details(sub_list)

    display_table()

main()      
