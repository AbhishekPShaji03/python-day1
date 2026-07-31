# import threading
# import time
# lock = threading.Lock()
# def work(name):
#     if lock:
#         for i in range(1,6):
#             print(name,i)
#             time.sleep(1)
# t1 = threading.Thread(target = work,args=("abhi",)) #create a thread
# t2 = threading.Thread(target = work,args=("mohan",))
# t1.start()# starts thread
# t2.start()
# t1.join()# wait before main program execution   
# t2.join()



# gil= global intrepreter lock

# multi processing


# from multiprocessing import Process
# import os
# x = 5
# def work():
#     global x
#     x = x * 10
#     print("am working", x)
#     print(os.getpid())

# p1 = Process(target=work)
# p2 = Process(target=work)
# if __name__ == "__main__":
#     print(x,"main process")
#     p1.start()
#     p1.join()
#     p2.start()
#     p2.join()



#  list comprehension
# a = [i for i in range(1,101)]   #list of 100 numbers
# print (a)

# a = [i for i in range(1,101) if i % 2 == 0] # list of even numbers
# print (a)

#create a list with numbers that are multiple os 3 and 5
# a = [i for i in range(1,101) if i % 3 == 0 and i % 5 == 0] 
# print (a)

# create a list of first 1000 numbers that has digit 6 in them

# a = [i for i in range (1,1001) if "6" in str(i)]
# print(a)



# regular expression
# import re 
# pattern = r"\d{4}-\d{4}-\d{4}-\d{4}"
# data = " my adhaar number is 4536-3434-5677-5443"
# print(re.search(pattern,data))

# \d - one decimal degit
# \w - alpha numeric
# \D - non deciml
# \W - not an alphanumeric ,(sympols)

import re

# pattern = r"([a-z][a-zA-Z0-9!#$%^&*()_]+)@([a-z]+).([a-z]+)"
# data = "my email is t25363257##%#$#SFDSYGDY@gmail.com , t25363257##%#$#SFDSYGDY@gmail.com,t25363257##%#$#SFDSYGDY@gmail.com"
# z = re.findall(pattern,data)
# z = re.search(pattern,data)
# print(z.group(2))
# for i in z:
#     print(i)
# print(re.search(pattern,data))

# find website pattern
import re 
pattern = r"[a-z]+://[a-z]+.[a-z]+.[a-z]+/"
data = " my website is https://www.google.com/"
print(re.search(pattern,data))
