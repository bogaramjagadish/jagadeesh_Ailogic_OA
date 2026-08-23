def longestsub_array(s):
    d={}
    l = answer = 0
    
    for r,c in enumerate(s):
        if c in d and d[c] >=l:
            l = d[c] + 1
        d[c] = r
        answer = max(answer, r -l +1)
    return answer
    
print(longestsub_array("abcabcbb"))    