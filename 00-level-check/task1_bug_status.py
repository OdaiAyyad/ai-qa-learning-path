bugs = ["Login button not working", "Typo on homepage", "Crash on upload", "Slow search"]
fixed = ["Typo on homepage", "Slow search"]

counter = 0
for bug in bugs: 
        if(bug in fixed):
            counter+=1
            print(f"[FIXED] {bug}")
        else:
            print(f"[OPEN] {bug}")
print(f"{counter} of {len(bugs)} bugs fixed {counter/len(bugs)*100}")