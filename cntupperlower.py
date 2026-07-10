def count_characters(s):
    upper = lower = digit = special = 0
    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digit += 1
        else:
            special += 1
            print("Uppercase:", upper,", Lowercase:", lower,", Digits:", digit,", Special:", special)
text = "PyTh0n@123"
count_characters(text)
