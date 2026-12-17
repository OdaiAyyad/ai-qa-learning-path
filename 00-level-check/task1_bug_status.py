bugs = ["Login button not working", "Typo on homepage", "Crash on upload", "Slow search"]
fixed = ["Typo on homepage", "Slow search"]

for bug in bugs:
        counter = 0
        if(bug in fixed):
            print(f"[FIXED] {bug}")
        else:
            print(f"[OPEN] {bug}")
        counter+1
print(f"{counter} of {len(bugs)} bugs fixed {counter/len(bugs)*100}")