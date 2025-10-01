Project Title:- Directory Automation using Python (Duplicate File Remover)
This Project demonstrates Directory Automation using Python Scripting. It identifies duplicate files based on MD5 checksum and automatically removes redundant copies, keeping only one. It also generates a log file with details for reference.


Goal:
Traverse through the given directory and identify duplicate files.
Remove duplicate files to free up storage.
Maintain a log file for tracking.


Core Idea:
Use MD5 hashing to calculate a unique checksum for every file.
Files with the same checksum are considered duplicates.
Keep only one copy and delete all others.


Output:
Console prints showing:
   File name
   MD5 checksum
   Deleted duplicate file names
A log file with timestamped entries.


Description:
In this Project, Python is used to automate directory management by detecting and deleting duplicate files. The system scans all files in a given folder, calculates a checksum for each, and identifies duplicates. If duplicates are found, it deletes them while keeping one original copy.

This helps you understand:
   How hashing (MD5 checksum) works for file identification.
   How to traverse directories in Python using os.walk().
   How to build real-world automation scripts for cleaning and managing file systems.
   Command-line usage in Python (sys.argv).


Dependencies:
Before running the project, install required Python packages (though only standard libraries are used).
   os → For file & directory operations.
   sys → For command-line argument handling.
   time → For generating timestamps in log files.
   hashlib → For generating MD5 checksum.
All are built-in Python libraries, so no extra installation is needed.

Source Code:
import os
import sys
import time 
import hashlib

def CalculateCheckSum(path, BlockSize = 1024):
    fobj = open(path,"rb")
    hobj = hashlib.md5()
    buffer = fobj.read(BlockSize)
    while(len(buffer) > 0):
        hobj.update(buffer)
        buffer = fobj.read(BlockSize)
    fobj.close()
    return hobj.hexdigest()

def FindDuplicate(DirectoryName = "Marvellous"):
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

def main():
    if(len(sys.argv)== 2):
        Result = FindDuplicate(sys.argv[1])
        DeleteDuplicate(Result)
    else:
        print("Invalid number of command line arguments")

if __name__ == "__main__":
    main()


Explanation of Project & Workflow:
  CalculateCheckSum(path):
      Opens a file in binary mode.
      Reads it in chunks (default 1024 bytes).
      Updates an MD5 hash object with file data.
      Returns checksum string → unique identity of file contents.

FindDuplicate(DirectoryName):
  Uses os.walk() to traverse directory recursively.
  For each file → calculate checksum.
  Stores files in a dictionary where:
     Key = checksum
     Value = list of file paths with same checksum.


DeleteDuplicate(MyDict):
  From the dictionary, filters entries with more than one file.
  Deletes all but one copy.
  Prints deleted file names and total count.


main():
  Accepts command-line arguments (sys.argv).
  Handles help (--h) and usage (--u) flags.
  Runs duplicate detection and removal if a valid directory is given.


Important Concepts:
  MD5 Hashing: A hashing algorithm that generates a 32-character string unique for file contents. Used for file integrity and duplicate detection.
  Directory Traversal (os.walk): Scans all files in a directory, including subdirectories.
  Automation Script: A real-world example of Python automation for file system maintenance.
  Command-line Execution: Makes the script flexible for different directories.

Author

 Tejas Khandu Vatane
 Date: 29/09/2025
 Day: Monday