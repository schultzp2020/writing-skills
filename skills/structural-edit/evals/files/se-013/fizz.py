def fizz(n):
    out=[]
    for i in range(1,n+1):
        if i % 15 == 0: out.append('Fizz')
        elif i % 3 == 0: out.append('Fizz')
        elif i % 5 == 0: out.append('Buzz')
        else: out.append(str(i))
    return '\n'.join(out)

assert fizz(15).splitlines()[-1] == 'FizzBuzz', 'bug'
