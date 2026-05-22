from pathlib import Path
 
# ------------------------------showing Files using list-------------------------------------
def showFiles():
    print("-------------These are available files in your project directory------------")
    path=Path('')
    x=list(path.rglob('*'))
    for i,items in enumerate(x):
        print(f"{i+1} :{items} ")

# ------------------------------CREATING file function-------------------------------------
def createFile():
    try:
        showFiles()
        fileName=input("Please enter your new file name:")
        path=Path(fileName)
        if not path.exists():
            with open(path,"a") as cFile:
                data=input("Enter Your Data : ")
                cFile.write(data)
                print("file created successfully")
        else:
            print("This file already exists.")
        
    except Exception as err:
        print(f"An error occured as {err}")
        

# ------------------------------READING file function-------------------------------------
def readFile():
    try:
        showFiles()
        path=Path('')
        x=list(path.rglob('*'))
        fileNumber=int(input("Enter the number of which file you want to read: "))
        try:
            for i in x:
                if fileNumber==x.index(i)+1 and Path(i):
                    with open(Path(i),'r') as file:
                        print(file.read())
        except:
            print("This is not a file..this is a folder")
    except Exception as err:
        print(f"An error occured as {err}")

# ------------------------------UPDATING file function-------------------------------------
def updateFile():
    showFiles()



        
def main():
    showFiles()
    print("--------------CHoose your CRUD operation-------------------")
    print("1. Enter 1 for file Creation:")
    print("2. Enter 2 for file Read:")
    print("3. Enter 3 for file Update:")
    print("4. Enter 4 for file Delete:")

    choice= int(input("Enter Your Choice : "))


    match choice:
        case 1:
            createFile()
        case 2:
            readFile()
        case 3:
            updateFile()
    
main()

