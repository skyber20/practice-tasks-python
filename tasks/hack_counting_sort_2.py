#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'countingSort' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def countingSort(arr):
    # Write your code here
    mn, mx = min(arr), max(arr)

    if mn == mx:
        return arr

    counts = [0] * (mx - mn + 1)

    for i in arr:
        counts[i - mn] += 1

    res_arr = []
    for ind, cnt in enumerate(counts, start=0):
        res_arr.extend([mn + ind] * cnt)

    return res_arr


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = countingSort(arr)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
