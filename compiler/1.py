def is_valid_string(input_string):
    
    accepting_states = {0, 1, 2}
    
    state = 0 
    
    for char in input_string:
        if state == 0:
            if char == 'a':
                state = 1
            elif char == 'b':
                state = 4
            
        elif state == 1:
            if char == 'a':
                state = 1
            elif char == 'b':
                state = 2
            
        elif state == 2:
            if char == 'a':
                state = 3
            elif char == 'b':
                state = 2
            
        elif state == 3:
            if char == 'a':
                state = 4
            elif char == 'b':
                state = 2
            
        elif state == 4:
            state = 4
            
        else:
            return False
            
    return state in accepting_states


input1 = input("Enter string: ")

print(is_valid_string(input1))