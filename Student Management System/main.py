import student_operation

def main():
    
    
    while True:
        try:
        
            print("========== STUDENT MANAGEMENT SYSTEM ==========")
            print("\n 1. Add Student\n 2. View All Students\n 3. Search Student\n 4. Update Student\n 5. Delete Student\n 6. Exit\n")
                                    
            choice = int(input("Enter your choice: "))
            
            if choice not in range(1, 7):
                print("\nPlease choose between 1 to 6!")
                continue
        
            if choice == 1:
                student_operation.add_student()
            elif choice == 2:
                student_operation.view_students()
            elif choice == 3:
                student_operation.search_student()
            elif choice == 4:
                student_operation.update_student()
            elif choice == 5:
                student_operation.delete_student()
            elif choice == 6:
                print("Thankyou for using Student Management System!")
                break
        except ValueError:
            print("\nPlease enter a numerical value!\n")
            
if __name__ == "__main__":
    main()