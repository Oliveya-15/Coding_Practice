# Question 1 : Unexpected Demand

# Complete the 'filledOrders' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY order
#  2. INTEGER k
#

def filledOrders(order, k):
    # Write your code here
    s=sorted(order)
    a,c=0,0
    for i in s:
        a=a+i
        if a<=k:
            c=c+1
        else:
            break
    return c
            
            
    """if sum(order)<=k:
        return len(order)
    return 0"""

"""
Input : order[10,30] -> 2
        k = 40
Output : 2
"""

# Question 2 : Road Repair
# Complete the 'getMinCost' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY crew_id
#  2. INTEGER_ARRAY job_id
#

def getMinCost(crew_id, job_id):
    # Write your code here
    s=0
    c=sorted(crew_id)
    j=sorted(job_id)
    for i in range(len(c)):
        s=s+abs(c[i]-j[i])
    return s

"""
Input : Crews [5, 3, 1, 4, 6]
        Jobs  [9, 3, 1, 15, 8]
Output : 17
"""
