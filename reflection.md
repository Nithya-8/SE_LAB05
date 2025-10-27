## Reflection Questions

### 1. Which issues were easiest and hardest to fix?
The easiest ones were the style issues like missing blank lines or unused imports — quick fixes.  
The harder ones were handling exceptions properly and removing `eval()` safely, since I had to think about how to keep the program logic the same while making it secure.

---

### 2. Did any tools give false positives?
No, all the warnings made sense. Every issue pointed out by the tools helped me make the code better.

---

### 3. How would I use these tools in real projects?
I’d run these tools regularly, especially before committing code.  
I’d also set them up in a **CI/CD pipeline** on GitHub so they automatically check code whenever I push updates. That way, bad code never makes it to the main branch.

---

### 4. What changed after fixing the issues?
After applying all the fixes:
- The code looks a lot cleaner and easier to read.  
- It’s more secure since I removed risky stuff like `eval()`.  
- Logging made it easier to track what happens in the program.  
- My Pylint score even went up from **4.8/10 to 7.14/10**, which felt pretty good.
