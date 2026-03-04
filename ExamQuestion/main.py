# Answer
def InsertionSort(arr):
    for i in range(len(arr) - 1):
        curr_pos = i + 1
        curr_item = arr[curr_pos]
        prev_item = arr[curr_pos - 1]
        while curr_item < prev_item and curr_pos > 0:
            arr[curr_pos], arr[curr_pos - 1] = arr[curr_pos - 1], arr[curr_pos]
            curr_pos -= 1
            curr_item = arr[curr_pos]
            prev_item = arr[curr_pos - 1]


# Declare the array (Python list)
TheData = [20, 3, 4, 8, 12, 99, 4, 26, 4]
print("Before sorting:")
print(TheData)

# Call the procedure
InsertionSort(TheData)
print("After sorting:")
print(TheData)