import sys
import sysconfig

# Algorithm is ::

# 1. Define a function to accept an Integer and returns a list
# 2. if num is 5 then seq is: 0,1,1,2,3

result = list[int]
def fibonacci_seq(input_num: int) -> result:

    number = input_num

    if number<0:
        # fibonacci = f"Fibonacci can't be find for NEGATIVE Numbers"
        # print(fibonacci)
        return ValueError("Number less than 0: Fibonacci can't be find for negative numbers")

    elif number == 0:
        result = 0
        return result
    elif number == 1:
        result = [0,1]
        return result
    else:
        result=[0,1]
        for i in range(0, number-2):
            result.append(result[i]+result[i+1])
            
    return result
            
def main():
    # Accept the INPUT value
    input_num = int(input("Enter the Number :"))

    # Try Exception block to call fibonacci_seq function and fetch the result
    try:
        fibonacci = fibonacci_seq(input_num)
        print("Fibonacci is " + str(fibonacci))
    except ValueError as e:
        print(e)


if __name__ == '__main__':
    main()


    

