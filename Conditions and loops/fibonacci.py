a, b = 0, 1   # starting values
count = 0     # counter for how many numbers printed

while count < 50:      # loop runs 50 times
    print(a, end=" ")  # print current value of 'a'
    
    # update values
    a, b = b, a + b    # (swap: new a = old b, new b = old a+old b)
    
    count += 1         # move to next number
