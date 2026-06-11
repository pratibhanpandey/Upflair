#to find largest , smallest , and second largest no.
import heapq

lst= list (map(int, input("Enter numbers seperated by spaces").split()))
print(lst) 
max_item= max(lst)
print(max_item)
min_item= min(lst)
print(min_item)

second_max = heapq.nlargest(2, lst)[1]
print(second_max)