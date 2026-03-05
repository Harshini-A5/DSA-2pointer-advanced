'''two pointer advanced

fast,slow
1 2 3 4 5 6 7 8 9
l               r
l+=1            r-=1
1 2 3 4 5 6 7 8 9
p1  
p2
for next iteration
1 2 3 4 5 6 7 8 9
  p1
      p2
for next iteratoion
1 2 3 4 5 6 7 8 9
    p1
        p2
for next iteration
1 2 3 4 5 6 7 8 9
      p1
             p2 
p1+=1
p2+=2
middle element
remove duplicates
floyds method->gives the optimized method 
sliding window 
partionong''' 

#code to find the middle element of an array using 2 pointer approach from left 
'''arr=list(map(int,input("enter the array").split()))
slow=0
fast=0
while fast<len(arr) and fast+1<len(arr):
    slow+=1
    fast+=2
print(arr[slow])'''
'''dry run
11 22 33 44 55 
slow=0
fast=0
fast<len(arr) and fast+1<len(arr) -> 0<5 and 1<5 -> true
slow=1
fast=2

11 22 33 44 55
slow=1
fast=2
fast<len(arr) and fast+1<len(arr) -> 2<5 and 3<5 -> true

11 22 33 44 55
slow=2
fast=4
fast<len(arr) and fast+1<len(arr) -> 4<5 and 5<5 -> false
print(arr[slow]) -> 33  '''


#code to remove duplicates elements in a array using 2 pointer approach from left 
'''arr=list(map(int,input("enter the array:").split()))
slow=0
for fast in range(1,len(arr)):
    if arr[slow]!=arr[fast]:
        slow+=1
        arr[slow]=arr[fast]
print(arr[:slow+1])'''



''''dry run
1 1 2 2 3 4 4 5 5 6
slow=0
for fast in range(1,7):
    fast=1
    if arr[slow]!=arr[fast]:
       arr[0]!=arr[1] -> 1!=1 -> false
    fast=2
    if arr[slow]!=arr[fast]:
       arr[0]!=arr[2] -> 1!=2 -> true
       slow=1
       arr[1]=arr[2] -> 1 2 2 2 3 4 4 5 5 6
    fast=3
    if arr[slow]!=arr[fast]:
       arr[1]!=arr[3] -> 2!=2 -> false
    fast=4
    if arr[slow]!=arr[fast]:
         arr[1]!=arr[4] -> 2!=3 -> true
         slow=2
         arr[2]=arr[4] -> 1 2 3 2 3 4 4 5 5 6
    fast=5
    if arr[slow]!=arr[fast]:
            arr[2]!=arr[5] -> 3!=4 -> true
            slow=3
            arr[3]=arr[5] -> 1 2 3 4 3 4 4 5 5 6
    fast=6
    if arr[slow]!=arr[fast]:
            arr[3]!=arr[6] -> 4!=4 -> false
    fast=7  
    if arr[slow]!=arr[fast]:
            arr[3]!=arr[7] -> 4!=5 -> true
            slow=4
            arr[4]=arr[7] -> 1 2 3 4 5 4 4 5 5 6
    fast=8
    if arr[slow]!=arr[fast]:
            arr[4]!=arr[8] -> 5!=5 -> false
    fast=9
    if arr[slow]!=arr[fast]:
            arr[4]!=arr[9] -> 5!=6 -> true
            slow=5
            arr[5]=arr[9] -> 1 2 3 4 5 6 4 5 5 6   
print(arr[:slow+1]) -> 1 2 3 4 5 6 '''


#code to remove duplicates elements in a array using 2 pointer approach from right
'''arr=list(map(int,input("enter the array:").split()))
k=int(input("enter the slide size:"))
slow=0
sum=0
maxlen=0
for fast in range(len(arr)):
    sum+=arr[fast]
    while sum>k:
        sum-=arr[slow]
        slow+=1
    maxlen=max(maxlen,fast-slow+1)
print(maxlen)'''

'''dry run
1 2 1 0 1 1 3
k=4
slow=0
sum=0
maxlen=0
for fast in range(7):
    sum+arr[fast]->0+1=1
    while sum>k -> 1>4 -> false
    maxlen=max(maxlen,fast-slow+1) -> max(0,0-0+1) -> 1
    sum+arr[fast]->1+2=3
    while sum>k -> 3>4 -> false
    maxlen=max(maxlen,fast-slow+1) -> max(1,1-0+1) -> 2
    sum+arr[fast]->3+1=4
    while sum>k -> 4>4 -> false
    maxlen=max(maxlen,fast-slow+1) -> max(2,2-0+1) -> 3
    sum+arr[fast]->4+0=4
    while sum>k -> 4>4 -> false
    maxlen=max(maxlen,fast-slow+1) -> max(3,3-0+1) -> 4
    sum+arr[fast]->4+1=5
    while sum>k -> 5>4 -> true
        sum-=arr[slow] -> 5-1=4
        slow+=1 -> 1
    maxlen=max(maxlen,fast-slow+1) -> max(4,4-1+1) -> 4
    sum+arr[fast]->4+1=5
    while sum>k -> 5>4 -> true
        sum-=arr[slow] -> 5-2=3
        slow+=1 -> 2
    maxlen=max(maxlen,fast-slow+1) -> max(4,5-2+1) -> 4
    sum+arr[fast]->3+3=6
    while sum>k -> 6>4 -> true
        sum-=arr[slow] -> 6-1=5
        slow+=1 -> 3
    while sum>k -> 5>4 -> true
        sum-=arr[slow] -> 5-0=5
        slow+=1 -> 4
    while sum>k -> 5>4 -> true
        sum-=arr[slow] -> 5-1=4
        slow+=1 -> 5
    maxlen=max(maxlen,fast-slow+1) -> max(4,6-5+1) -> 4
print(maxlen) -> 4 '''  
