import random, os, shutil

if os.path.exists("quizzes"):
    shutil.rmtree("quizzes")
if os.path.exists("answers"):
    shutil.rmtree("answers")

capitals = {'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona': 'Phoenix',
'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado': 'Denver',
'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida': 'Tallahassee',
'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise', 'Illinois':
'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines', 'Kansas':
'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge', 'Maine':
'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston', 'Michigan':
'Lansing', 'Minnesota': 'Saint Paul', 'Mississippi': 'Jackson', 'Missouri':
'Jefferson City', 'Montana': 'Helena', 'Nebraska': 'Lincoln', 'Nevada':
'Carson City', 'New Hampshire': 'Concord', 'New Jersey': 'Trenton', 'New Mexico': 'Santa Fe', 
'New York': 'Albany', 'North Carolina': 'Raleigh',
'North Dakota': 'Bismarck', 'Ohio': 'Columbus', 'Oklahoma': 'Oklahoma City',
'Oregon': 'Salem', 'Pennsylvania': 'Harrisburg', 'Rhode Island': 'Providence',
'South Carolina': 'Columbia', 'South Dakota': 'Pierre', 'Tennessee':
'Nashville', 'Texas': 'Austin', 'Utah': 'Salt Lake City', 'Vermont':
'Montpelier', 'Virginia': 'Richmond', 'Washington': 'Olympia', 'West Virginia': 'Charleston',
 'Wisconsin': 'Madison', 'Wyoming': 'Cheyenne'}

os.makedirs("quizzes")
os.makedirs("answers")
for quizNum in range(5):
    quizFile =  open(f"quizzes/quiz{quizNum+1}.txt", 'w')
    ansFile = open(f"answers/ans{quizNum+1}.txt", 'w')
    

    quizFile.write('Name:\n\nDate:\n\n')
    quizFile.write(" "*30 + f"Capitals Quiz {quizNum+1}\n\n")
    ansFile.write(" "*30 + f"Answer keys for quiz {quizNum+1}\n\n")

    states = list(capitals.keys())
    random.shuffle(states)
    for i, state in enumerate(states, start=1):
        ansFile.write(f"{i}. {state}: {capitals[state]}\n")
        quizFile.write(f"\n\n{i}. What is the capital of {state}?\n")
        values = list((capitals.values()))
        random.shuffle(values)
        options = [capitals[state]]
        for value in values:
            if value != capitals[state]:
                options.append(value)
            if len(options) == 4:
                break
        random.shuffle(options)
        for optNum, option in enumerate(options, start=1):
            quizFile.write(f"{optNum}. {option}\n")
       

    quizFile.close()
    ansFile.close()


            
                    