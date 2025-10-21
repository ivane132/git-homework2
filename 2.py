def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

if __name__ == "__main__":
    word = input("შეიყვანე ტექსტი: ")
    print("შემოტრიალებული სტრინგი:", reverse_string(word))
