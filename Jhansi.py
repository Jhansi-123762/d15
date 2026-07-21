def SumOfDigitsOfEachListElement(nums):
    total=0
    for num in nums :
       while num>0:
        last_digit=num%10
        total+=last_digit
        num=num//10
    return total



nums = [12,20,32,11,86]
print(SumOfDigitsOfEachListElement(nums))
print("bbbb")
    





    
