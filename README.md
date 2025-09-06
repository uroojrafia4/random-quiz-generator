# Capitals Quiz Generator  

This project automatically generates **35 randomized U.S. state capitals quizzes** along with their corresponding **answer keys**.  
It was built while learning from *Automate the Boring Stuff with Python* to practice:  
- ✅ File handling (`open`, `write`, `os.makedirs`)  
- ✅ Randomization with `random.shuffle()`  
- ✅ Working with dictionaries & loops  
- ✅ Automation mindset, reducing repetitive manual work  

---

## ✨ Features  
- Generates **35 quiz files** in the `quizzes/` folder.  
- Generates **35 answer key files** in the `answers/` folder.  
- Each quiz has randomized question order.  
- Multiple-choice options are randomized (with one correct answer + three distractors).  
- Automatically creates folders (`quizzes/` and `answers/`), old files are replaced on rerun.  

---

## 🚀 How to Run  
1. Clone this repo:  
   ```bash
   git clone https://github.com/uroojrafia4/random-quiz-generator.git
   cd random-quiz-generator
   ```
2. Run the script:
   ```bash
   python3 app.py
   ```
3. Check the generated quizzes/ and answers/ folders. 🎉

## 📸 Example Output

-Quiz file (quiz1.txt):
```
Name:

Date:

                              Capitals Quiz 1


1. What is the capital of California?

1. Austin
2. Sacramento
3. Denver
4. Albany
```
-Answer file (ans1.txt):
```                            
                             Answer keys for quiz 1

1. California: Sacramento
```
## 🔮 Why This Project?
This project shows how even simple scripts can:
- Automate boring/repetitive work
- Practice core programming concepts
- Build a foundation for bigger projects

It’s part of my learning journey 📚 documented here on GitHub.
