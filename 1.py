def x(q):
    seen = set()
    for char in q:
        if char in seen:
            return False
        seen.add(char)
    return True
        

if __name__ == '__main__':
    w = input('sheiyvane:')
            
print("meordeba?", x(w))
