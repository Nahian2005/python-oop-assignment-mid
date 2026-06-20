class StudentDatabase:
    student_list=[]

    def __init__(self,name):
       self.name=name
    
    @classmethod
    def add_student(self,student):
     self.student_list.append(student)




class Student:
    def __init__(self, student_id,name,department,is_enrolled):
        self.__student_id=student_id
        self.__name=name
        self.__department=department
        self.__is_enrolled=is_enrolled


    def get_id(self):
       return self.__student_id

    def get_name(self):
       return self.__name    



    def enroll_student(self):
        
        if self.__is_enrolled==True:
           print(f"Error: Student '{self.__name}' is already enrolled.")
        else:
           self.__is_enrolled=True 


       
    def drop_student(self):
       if self.__is_enrolled==False:
          print(f"Error: Student '{self.__name}' is not enrolled yet.")
       else:
          self.__is_enrolled=False
          print(f"Student '{self.__name}' has dropped out.")   

    def view_student_info(self):
       print(self.__student_id)
       print(self.__name)
       print(self.__department)           

student=Student('241','nahian','eee',True)

StudentDatabase.add_student(student)


while True:
    print("\n--- Menu ---")
    print("1. View All Students")
    print("2. Enroll Student")
    print("3. Drop Student")
    print("4. Exit")
   
    choice=input('Enter your choice(1-4): ')

    if choice=='1':
       print('Current Students: ')
       for s in StudentDatabase.student_list:
          s.view_student_info()

    elif choice=='2':
      id= input('Enter student ID:')

      for s in StudentDatabase.student_list:
        if s.get_id()==id:
           s.enroll_student()
           break   
        else:
         print('Error: Invalid Student ID')      
       
       

    elif choice=='3':

      id=input('Enter Student ID:')
      for s in StudentDatabase.student_list:
        if s.get_id()==id:
           s.drop_student()
           break 

        else:
          print('Error: Invalid Student ID')


    elif choice=='4':
       print("Goodbye!")

       break
       
        
    else:
      print('Wrong Choice!')      

    
  


       
       