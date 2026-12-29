from dataclasses import dataclass
@dataclass
class people:
    height: float = 0.0
    weight:float = 0.0
    BMI:float = 0.0
person = [people() for index in range(5)]
person[0].height = 1.75
person[0].weight = 70.5
person[0].BMI = person[0].weight/person[0].height**2

person[1].height = 1.62
person[1].weight = 55.8
person[1].BMI = person[1].weight/person[1].height**2

person[2].height = 1.88
person[2].weight = 95.2
person[2].BMI = person[2].weight/person[2].height**2

person[3].height = 1.70
person[3].weight = 82.3
person[3].BMI = person[3].weight/person[3].height**2

person[4].height = 1.80
person[4].weight = 68.0
person[4].BMI = person[4].weight/person[4].height**2

for index in range(len(person)):
    print(person[index])
