print("Welcome to the pattern Generator and Number Analyzer!")

while True:
    print("\nSelect an option: ")
    print("1. Generate a Pattern ")
    print("2. Analyze a Range of Numbers")
    print("3. Exit ")

    choice=int(input("Enter your choice: "))

    if choice == 1:
       rows=int(input("Enter the number of rows for the pattern: "))
       print("\nPattern:")
       for i in range(1,rows+1):
         for j in range(i):
            print("*",end="")
         print()
        
    elif choice == 2:
          num1=int(input("\nEnter the start of the range: "))
          num2=int(input("Enter the end of the range:"))
          total=0
          for i in range(num1,num2+1):
              if i%2==0 :
                    print(f"Number {i} is Even")
              else:
                  print(f"Number {i} is Odd")
              total+=i
          print(f"Sum of all numbers from {num1} to {num2} is: {total} ")
    elif choice == 3:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalide choice")
