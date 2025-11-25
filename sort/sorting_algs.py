import random

def bubble_sort(array):
    keepgoing = True
    end_check = len(array)
    while (keepgoing):
        keepgoing = False
        for i in range (0,end_check-1):
            if array[i]>array[i+1]:
                keepgoing = True
                temp = array[i]
                array[i] = array[i+1]
                array[i+1] = temp
        end_check -= 1
    return array

def selection_sort(array):
    beginning = 0
    len_array = len(array)
    while(beginning<len_array-1):
        smallest = beginning
        for i in range(beginning+1,len_array):
            if array[smallest] > array[i]:
                smallest = i
        temp = array[beginning]
        array[beginning] = array[smallest]
        array[smallest] = temp
        beginning += 1
    return array

def insertion_sort(array):
    len_array = len(array)
    last_sorted = 0
    while(last_sorted!=len_array-1):
        current_to_sort = last_sorted+1
        len_sorted_array = last_sorted+1
        if array[last_sorted] > array[current_to_sort]:
            for i in range (len_sorted_array-1, -1,-1):
                if array[current_to_sort] < array[i]:
                    temp = array[current_to_sort]
                    array[current_to_sort] = array[i]
                    array[i] = temp
                    current_to_sort = i
                else: 
                    current_to_sort = i
                    break
        last_sorted+=1
    return array

def main():
    n,m = 1000,10
    list1 = [random.randint(0,n) for _ in range (m)]
    #list1 = [6,4,5,1,3,2]
    print(f"Lista desordenada:\n {list1}")
    #list1 = bubble_sort(list1)
    #list1 = selection_sort(list1)
    list1 = insertion_sort(list1)
    print(f"Lista ordenada:\n{list1}")
main()