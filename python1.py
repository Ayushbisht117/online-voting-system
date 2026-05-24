'''
print("hello world");


#program to print the output if the airthmetic operator 
a=int(input("enter the value of a: "));
b=int(input("enter the value of a: "));
c=a+b;
d=a-b;
e=a/b;
f=a*b;
print(c);
print(d);
print(e);
print(f);


# WAP to user entered a name followed by good afternoon
name=input("enter your name:");
print("good afternoon "+name);


#append string
a="hello";
b=" world";
c=a+b;
print(c);
'''

'''
Create a string made of the first, middle, and last character
Practice Problem: Write a program to create a new string made of an input string’s first, middle, and last characters.

Exercise Purpose: This exercise teaches the fundamentals of String Indexing. Accessing specific positions, especially the middle that requires calculating length, is a foundational skill for data parsing and text manipulation.

Given Input: str1 = "James"

Expected Output: Jms

str1="Aman";
first=str1[0];
middle=str1[(len)(str1)//2];
last=str1[-1];
print(first+middle+last);


Practice Problem: Write a program to create a new string made of the middle three characters of an input string of odd length.

Exercise Purpose: This builds on indexing by introducing String Slicing. Slicing is a powerful Python feature that lets you extract entire “chunks” of data efficiently.

Given Input: str1 = "JhonDipPeta"

Expected Output: Dip

str1="johndippeta";
a=str1[len(str1)//2-1];
b=str1[len(str1)//2];
c=str1[len(str1)//2+1];
print(a+b+c);

Practice Problem: Given two strings, s1 and s2, create a new string by appending s2 in the middle of s1.

Exercise Purpose: This exercise introduces String Partitioning and Concatenation. In programming, you often need to “inject” data into a template or modify strings at specific locations.

Given Input: s1 = "Ault" s2 = "Kelly"

Expected Output: AuKellylt

 s1="ault"
 s2="kelly"
 m=len(s1)//2
 s3=s1[:m]+s2+s1[m:]
 print(s3)
 

Practice Problem: Write a program to reverse a given string.

Exercise Purpose: Reversing a string is a classic logic-building exercise. In Python, this is most efficiently done via Slicing, demonstrating the language’s ability to manipulate sequences using “steps.” It is a prerequisite for solving problems like palindrome detection.

Given Input: str1 = "PYnative"

Expected Output: evitanYP


s1="pynative"
#s2=s1[-1::-1]
#print(s2)

Practice Problem: Create a function that takes a list and an integer N, and breaks the list into smaller sublists, each of length N. The last chunk may be shorter if the list length isn’t perfectly divisible by N.

Exercise Purpose: Batch processing is essential when dealing with large datasets or API limits (e.g., “send 50 emails at a time”). This exercise demonstrates the use of the Step Parameter in the range() function.

Given Input:

List: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
N: 3
Expected Output:

Chunks: [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]
list ke anadar list ke liye append karenge ek kahli list ke ander

def ls(lst,n):
    l1=[]
    for i in range(0,len(lst),n):
        l1.append([lst[i:i+n])
        
lst=[1,2,3,4,5,6,7,8,9,10]
n=3
ls(lst,3);


Practice Problem: Given a list of numbers, push all zeros to the end of the list while maintaining the relative 
order of all non-zero elements. This must be done efficiently.

Exercise Purpose: This “Stable Partitioning” problem is a favorite in technical interviews. It tests your ability 
to filter data based on a specific criterion while preserving the integrity of the remaining sequence.

Given Input: List: [0, 1, 0, 3, 12]

Expected Output: Result: [1, 3, 12, 0, 0]

lst=[0,1,0,3,12]
def move_zero(lst):
    for i in range(0,len(lst),1):
        if lst[i]==0:
            lst.append(0)
            lst.pop(i)
move_zero(lst);
print(lst)
'''
def ls(lst,n):
    l1=[]
    for i in range(0,len(lst),n):
        b=lst[i:i+n]
        l1.append(b)
    
    print(l1)
        
lst=[1,2,3,4,5,6,7,8,9,10]
n=3

ls(lst,3);
              

