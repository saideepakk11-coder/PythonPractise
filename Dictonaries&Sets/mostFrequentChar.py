text = input("Enter String: ")

mostFrequent = ""
freqeuncy = {}
maxCount = 0

for i in text:
    if i in freqeuncy:
        freqeuncy[i] +=1
    else:
        freqeuncy[i] = 1
        
    if freqeuncy[i] > maxCount:
        maxCount = freqeuncy[i]
        mostFrequent = i

print("Most Frequent Character: ",mostFrequent)
print("Frequency: ",maxCount)