#Count frequency of each character in a string

def CountFrequency(S):
    frequency = {}
    for i in S:
        if i in frequency:
            frequency[i] = frequency[i] + 1
        else:
            frequency[i]= 1
    return frequency
print(CountFrequency('aaaaddbb'))


# Reverse a string without slicing

def StringReverse(S):
    S=list(S)
    start = 0
    end = len(S)-1
    while start < end:
        S[start],S[end] = S[end],S[start]
        start += 1
        end -= 1
    return ''.join(S)
print(StringReverse('python'))


# Check if a string is a palindrome,
def StringPalindrom(S):
    start = 0
    end = len(S)-1
    while start < end:
        if S[start] != S[end]:
            return False

        start += 1
        end -= 1
    return True

print(StringPalindrom('atta'))
print(StringPalindrom('att'))


# Remove duplicates from a list without using set()
def RemoveDuplicates(lis):
    new_lis = []
    for i in lis:
        if i in new_lis:
            continue
        else:
            new_lis.append(i)
    return new_lis
print(RemoveDuplicates([1,1,1,2,3,4,4,3,5,7]))

# Rotate a list by k positions (left & right)
def Rotate_lis(lis,k,side):
    k=k%len(lis)
    if side == 'left':
        return  lis[k:] + lis[:k]
    else:
        return lis[-k:] + lis[:-k]
print(Rotate_lis([1,2,3,4,5],2,'left'))
print(Rotate_lis([1,2,3,4,5],2,'right'))




# Find 2nd largest number in a list without built-in max() twice
def max_second(lis):
    '''
    if lis[0] > lis[1]:
        max1=lis[0]
        max2=lis[1]
    else:
        max1=lis[1]
        max2=lis[0]
    for i in range(2,len(lis)):
        if max1 > lis[i] and max2 < lis[i]:
            max2 = lis[i]
        elif max1 < lis[i]:
            max2 = max1
            max1 = lis[i]
    return max2'''
    max1=max2=float('-inf')
    for n in lis:
        if n > max1:
            max1,max2=n,max1
        elif max1 > n > max2 :
            max2 = n
    return max2 if max2 != float('-inf') else None


print(max_second([1,2,34,5,6,73,45,73]))

# Print elements common in two lists without using sets
def Commonele(lis1,lis2):
    new_lis = []
    for i in lis1:
        if i in lis2 and i not in new_lis:
            new_lis.append(i)
            
    return new_lis
print(Commonele([1,2,3,4,5],[5,4,3,21,1]))
