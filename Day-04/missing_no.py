arr=[2,1,3,0,5]

n=len(arr)
expected_sum=n*(n+1)//2
actual_sum=sum(arr)

missing_number=expected_sum-actual_sum

print("Missing_Number:",missing_number)