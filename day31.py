#PRACTICE FILE-20-12-2025-ARPAN SHANDILYA

#1
# my={x: x**2 for x in range(1, 6)}
# print(my)

#2
# d={1:2,2:4,3:9,4:16}
# d={k: (999 if k==3 else v) for k, v in d.items()}
# print(d)

#3
# grocery={'apple': 0.50, 'banana': 0.30}
# new= {**grocery, 'cherry': 0.75}
# print(new)

#4
# game_scores={'Kohli': 100, 'Sehwag': 250, 'Gambhir': 800}
# scores={k:(300 if k == 'Sehwag' else v) for k, v in game_scores.items()}
# print(scores)

#5
# b= {'The Hobbit': 5, '1984': 2, 'Gatsby': 0}
# f={k: v for k, v in b.items() if k != 'Gatsby'}
# print(f)

#6
# country={'France': 'Paris', 'Spain': 'Madrid', 'Japan': 'Tokyo','India':'New Delhi'}
# capital=country['Spain']
# print(f"The capital of Spain is {capital}")

#7
# day= {'Mon': 72, 'Tue': 75, 'Wed': 70}
# day1= [i for i in day.values()]
# print(day1)

#8
# ani= {'cat': 'meow', 'dog': 'boow', 'cow': 'moo'}
# {print(f"The {animal} does {sound}") for animal,sound in ani.items()}

#9
# morning= {'Arpan': 'Cashier', 'Vishnu': 'Stocker'}
# evening= {'Gladish': 'Manager', 'Kaushal': 'Supervisor'}
# full={k: v for d in [morning,evening] for k, v in d.items()}
# print(full)

#10
# dict1={'z': 26, 'a': 1, 'm': 13, 'c': 3}
# dict2= {k: v for k, v in sorted(dict1.items())}
# print(dict2)
# dict3={k: v for k, v in (sorted(dict1.items(),reverse=True))}
# print(dict3)
# 
# 
# 
# 
# 
# 






