'''
Find the  averages value of a contiguous subarray of given length k.
Input: Array: [1, 3, 2, 6, -1, 4, 1, 8, 2], K=5
'''

#effecient approach
def find_averages(arr,k):
    average=[]
    window_sum = 0
    left = 0

    for right in range(len(arr)):
        window_sum += arr[right]
        if right - left+1 == k:
            average.append(window_sum/k)
            window_sum -= arr[left]
            left += 1
    return average
print(find_averages([1, 3, 2, 6, -1, 4, 1, 8, 2],5))


#Brute Force Approach
def find_average_subarray(arr,k):
    averages =[]
    for start in range(len(arr)-k+1):
        window_sum = 0

        for i in range(start, start+k):
            window_sum += arr[i]
        averages.append(window_sum/k)
    return averages

print(find_average_subarray([1, 3, 2, 6, -1, 4, 1, 8, 2],5))

