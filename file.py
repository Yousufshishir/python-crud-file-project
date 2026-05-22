from pathlib import Path

# ------------------------------showing Files using dictionary-------------------------------------
def showFiles():
    print("-------------These are available files in your project directory------------")

    path=Path('')
    createDict={i+1: str(items) for i,items in enumerate(path.rglob("*"))}
    
    for key,value in createDict.items():
        print(f"{key}:{value}")
    return createDict
    
# ------------------------------CREATING file function-------------------------------------
def createFile():
    try:
        x=showFiles()
        fileName=input("Please enter your file name:")
        path=Path(fileName)
        if not path.exists():
            with open(path,"w") as cFile:
                data=input(f"Enter Your Data for {fileName} : ")
                cFile.write(data)
                print("!!!!!!!!!!!!!!!File created successfully!!!!!!!!!!!!\n")
                separator = "=" * max(40, len(data))
                print("***************Data in your file************** \n"+separator)
                print(data)  
                print(separator+"\n")
        else:
            print("This file already exists.")
    except Exception as err:
        print(f"An error occured as {err}")
        
# ------------------------------READING file function-------------------------------------
def readFile():
    try:
        r=showFiles()
        fileNumber=int(input("Enter the number of which file you want to read: "))
        for i in r:
            if i==fileNumber:
                path=Path(r[i])
        with open(path,'r') as fs:
            data=fs.read()
            separator = "=" * max(40, len(data))
            print("\n"+separator)
            print(data)
            print(separator+"\n")    
    except Exception as err:
        print(f"An error occured as {err}")
    
# ------------------------------UPDATING file function-------------------------------------
def updateFiles():
    try:         
        x=showFiles()
        choice=int(input("Enter which file you want to update :"))
        for i in x:            
            if i==choice:
                def onlyReadFile():
                    with open(x[i],'r') as fs:
                        data=fs.read()
                        separator = "=" * max(40, len(data))
                        print("\n"+separator)
                        print(data)
                        print(separator+"\n")
                print("---------------Choose your operation to perform here----------------")
                print("Enter 1 for changing file name.")
                print("Enter 2 for Updating whole data of the file")
                print("Enter 3 for Adding extra info in existing file.")
                choice2=int(input("Enter your choice : "))
                match choice2:
                    case 1:
                        name=input("Enter your name :")                       
                        p=Path(x[choice])
                        newName=p.rename(f'{name}')
                        print(f"file renamed successfully as {newName}")    
                    
                    case 2:
                        print("These are your existing data")
                        onlyReadFile()     
                        newData=input(f"Enter new data for your {x[i]} : ")   
                        with open(x[i],'w') as fs:
                            fs.write(newData)
                        print("File updated successfully. ")
                        print("New data is: ")
                        onlyReadFile()
                    case 3:
                        print("These are your existing data")
                        onlyReadFile()
                        newData=input(f"Enter more data for your {x[i]} :")   
                        with open(x[i],'a') as fs:
                            fs.write('\n'+ newData)
                        print("File updated successfully.")
                        onlyReadFile()
                                                                       
    except Exception as err:
        print(f"{err}")

# ------------------------------DELETING file function-------------------------------------
def deleteFiles():
    try:
        x=showFiles()
        choice=int(input("Enter which file you want to delete :"))
        for i in x:
            if i==choice:
                path=Path(x[i])
                path.unlink()
                print(f"{x[i]} deleted successfully")
    except Exception as err:
        print(f"An error occured as {err}")

def main():
    try:
        print("--------------CHoose your CRUD operation-------------------")
        print("1. Enter 1 for file Creation")
        print("2. Enter 2 for file Read")
        print("3. Enter 3 for file Update")
        print("4. Enter 4 for file Delete")
        print("5. Exit")
        
        choice= int(input("Enter Your Choice : "))
        match choice:
            case 1:
                createFile()
            case 2:
                readFile()
            case 3:
                updateFiles()
            case 4:
                deleteFiles()
            case 5:
                exit()  
    except Exception as err:
        print(f"Invalid choice.Error={err}")
main()
