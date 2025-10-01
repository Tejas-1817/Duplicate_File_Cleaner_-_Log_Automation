#########################################################################################
# Required Python packages
#########################################################################################
import os
import sys
import time 
import hashlib

#########################################################################################
# Function Name : CalculateCheckSum
# Description   : Calculate MD5 Checksum of given file to uniquely identify its contents
# Input         : File path (path), Block size for reading data (BlockSize)
# Output        : Returns MD5 checksum string of the file
# Author        : Tejas Khandu Vatane
# Date          : 29/09/2025
#########################################################################################
def CalculateCheckSum(path, BlockSize = 1024):
    fobj = open(path,"rb")

    hobj = hashlib.md5()

    buffer = fobj.read(BlockSize)
    while(len(buffer) > 0):
        hobj.update(buffer)
        buffer = fobj.read(BlockSize)

    fobj.close()

    return hobj.hexdigest()


#########################################################################################
# Function Name : DirectoryWatcher
# Description   : Traverse given directory and calculate checksum of each file
# Input         : DirectoryName (default "Marvellous")
# Output        : Prints file name with its checksum, creates log file with details
# Author        : Tejas Khandu Vatane
# Date          : 29/09/2025
#########################################################################################
def DirectoryWatcher(DirectoryName = "Marvellous"):

    flag = os.path.isabs(DirectoryName)

    if(flag == False):
        DirectoryName = os.path.abspath(DirectoryName)

    flag = os.path.exists(DirectoryName)

    if(flag == False):
        print("The path is invalid")
        exit()

    flag = os.path.isdir(DirectoryName)

    if(flag == False):
        print("Path is valid but target is not a directory")
        exit()
    
    for FolderName , SubFolderNames, FileNames in os.walk(DirectoryName):
        for fname in FileNames:
            fname = os.path.join(FolderName,fname)
            checksum = CalculateCheckSum(fname)
            print("File name : ",fname)
            print("Checksum : ",checksum)
            print()

    timestamp = time.ctime()

    filename = "MarvellousLog%s.log" %(timestamp)
    filename = filename.replace(" ","_")
    filename = filename.replace(":","_")

    fobj = open(filename,"w")

    Border = "-"*54

    fobj.write(Border+"\n")
    fobj.write("This is a log file of Marvellous automation script\n")
    fobj.write("This is a Directory cleaner script \n")
    fobj.write(Border+"\n")
    fobj.write(Border+"\n")
    fobj.write("This is created at:\n"+timestamp+"\n")
    fobj.write(Border+"\n")


#########################################################################################
# Function Name : FindDuplicate
# Description   : Find duplicate files in given directory based on checksum
# Input         : DirectoryName (default "Marvellous")
# Output        : Dictionary containing checksums as keys and list of files as values
# Author        : Tejas Khandu Vatane
# Date          : 29/09/2025
#########################################################################################
def FindDuplicate(DirectoryName = "Marvellous"):

    flag = os.path.isabs(DirectoryName)

    if(flag == False):
        DirectoryName = os.path.abspath(DirectoryName)

    flag = os.path.exists(DirectoryName)

    if(flag == False):
        print("The path is invalid")
        exit()

    flag = os.path.isdir(DirectoryName)

    if(flag == False):
        print("Path is valid but target is not a directory")
        exit()
    
    Duplicate = {}

    for FolderName , SubFolderNames, FileNames in os.walk(DirectoryName):
        for fname in FileNames:
            fname = os.path.join(FolderName,fname)
            checksum = CalculateCheckSum(fname)

            if checksum in Duplicate:
                Duplicate[checksum].append(fname)
            else:
                Duplicate[checksum] = [fname]

    return Duplicate


#########################################################################################
# Function Name : DisplayResult
# Description   : Display list of duplicate files found
# Input         : Dictionary with checksums as keys and list of file paths as values
# Output        : Prints duplicate file names on console
# Author        : Tejas Khandu Vatane
# Date          : 29/09/2025
#########################################################################################
def DisplayResult(MyDict):
    Result = list(filter(lambda X : len(X) > 1, MyDict.values()))

    count = 0

    for value in Result:
        for subvalue in value:
            count = count + 1
            print(subvalue)
        print("---------------------------------------")
        print("Value of count is : ",count)
        print("---------------------------------------")
        count = 0


#########################################################################################
# Function Name : DeleteDuplicate
# Description   : Delete duplicate files keeping only one copy of each
# Input         : Dictionary with checksums as keys and list of file paths as values
# Output        : Prints deleted file names and total count
# Author        : Tejas Khandu Vatane
# Date          : 29/09/2025
#########################################################################################
def DeleteDuplicate(MyDict):
    Result = list(filter(lambda X : len(X) > 1, MyDict.values()))

    count = 0
    cnt = 0

    for value in Result:
        for subvalue in value:
            count = count + 1
            if(count > 1):
                print("Deleted file : ",subvalue)
                os.remove(subvalue)
                cnt = cnt + 1
        count = 0
    print("Total deleted files : ",cnt)


#########################################################################################
# Function Name : main
# Description   : Entry point of application. Handles command line arguments,
#                 performs duplicate file search and deletion.
# Input         : Command line arguments (sys.argv)
# Output        : Help, Usage information or performs duplicate deletion
# Author        : Tejas Khandu Vatane
# Date          : 29/09/2025
#########################################################################################
def main():
    Border = "-"*54
    print(Border)
    print("-----------------Marvellous Automation----------------")
    print(Border)

    if(len(sys.argv)== 2):
        if((sys.argv[1]== "--h") or (sys.argv[1]== "--H")):
            print("This application is used to perform directory cleaning")
            print("This is a directory automation script")

        elif((sys.argv[1]== "--u") or (sys.argv[1]== "--U")):
            print("Use the given script as ")
            print("Scriptname.py NameOfDirectory")
            print("Please provide valid absolute path")
        
        else:
            Result = FindDuplicate(sys.argv[1])
            DeleteDuplicate(Result)

    else:
        print("Invalid number of command line arguments")
        print("Use the given flags as :")
        print("--h Used to display the help")
        print("--u Used to display usage")

    print(Border)
    print("-------------Thanks for using our script--------------")
    print("---------------Marvellous Infosystem------------------")
    print(Border)


#########################################################################################
# Application Starter
#########################################################################################
if __name__ == "__main__":
    main()
