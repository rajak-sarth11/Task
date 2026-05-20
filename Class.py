class SLN:
    def second(self, arr):
        self.arr = arr
        first_largest = 0
        second_largest = 0
        for i in range(0, len(arr)):
            if first_largest < arr[i]:
                second_largest = first_largest
                first_largest = arr[i]
            elif second_largest < arr[i] and first_largest != arr[i]:
                second_largest = arr[i]
        return second_largest


a = SLN()
print((a.second([12, 14, 11, 11, 11, 1, 2, 4, 6, 7, 7, 7, 8, 6, 9, 3])))

