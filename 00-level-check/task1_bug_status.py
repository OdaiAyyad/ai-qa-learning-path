bugs = ["Login button not working", "Typo on homepage", "Crash on upload", "Slow search"]
fixed = ["Typo on homepage", "Slow search"]

for i in range(len(bugs)):
    for j in range(len(fixed)):
        if(i != j):
            (print(f"[OPEN] {bugs[int(i)]} \n [FIXED] {fixed[int(j)]}"))