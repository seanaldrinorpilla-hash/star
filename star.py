def print_pyramid(levels, current=1):
    if current > levels:
        return
    def print_spaces(count):
        if count == 0:
            return
        print(' ', end ='')
        print_spaces(count - 1 )
    
    def print_bitwin(count):
        if count ==0:
            return
        print('*', end='')
        if count > 1:
            print(' ', end='')
        print_bitwin(count - 1)
    
    print_spaces(levels - current)
    print_bitwin(current)
    print()
    print_pyramid(levels,current +1 )
    
base = int(input("how many is the base start?: "))
print_pyramid(base)
print(f"done pyramid with {base} * base" )
