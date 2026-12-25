s = "swiss"
count = {}
letter = ""
for ch in s:
    if ch in count:
        count[ch] += 1 
    else:
        count[ch] = 1 
for se in s:
    if count[se] == 1:
        letter = se
        break
    
print(letter)
