import random
 
class Chef:
    def __init__(self, name, skill, speed, creativity):
        self.name = name
        self.skill = skill
        self.speed = speed
        self.creativity = creativity
        self.score = 0
        self.active = True

    def compete(self, opponent):
        points = self.skill + self.creativity - opponent.speed
        if points < 1:
            points = 1

        print(self.name, "takes", points, "points")
        self.score += points
        opponent.take_points(points)

    def take_points(self, points):
        self.score -= points
        if self.score < 0:
            self.score = 0
            self.active = False
            print(self.name,"has been eliminated!")

    def is_active(self):
        return self.active

    def show_stats(self):
        print("Name:", self.name)
        print("Skill:", self.skill)
        print("Speed:", self.speed)
        print("Creativity:", self.creativity)
        print("Score:", self.score)
        print("Active:", self.active)
    


class CookingContest:
    def __init__(self):
        self.chefs = []

    def add_chef(self, chef):
        self.chefs.append(chef)

    def get_active_chefs(self):
        active_chefs = []
        for chef in self.chefs:
            if chef.is_active():
                active_chefs.append(chef)
        return active_chefs

    def start_contest(self):
        print("Contest started!")

        while len(self.get_active_chefs()) > 1:
            active = self.get_active_chefs()

            chef1 = random.choice(active)
            chef2 = random.choice(active)

            while chef1 == chef2:
                chef2 = random.choice(active)

            print("Chef", chef1.name, "competes with", chef2.name)
            chef1.compete(chef2)

            if chef2.is_active():
                print("Chef", chef2.name, "competes with", chef1.name)
                chef2.compete(chef1)

            print("Current stats:")
            for chef in self.chefs:
                chef.show_stats()

    def show_winner(self):
        for chef in self.chefs:
            if chef.is_active():
                print("Winner:", chef.name, )
                return
            


chef1 = Chef("Bob",10, 8, 6)
chef2 = Chef("Alice", 8, 6, 5)
chef3 = Chef("Carol", 12, 4, 6)

contest = CookingContest()
contest.add_chef(chef1)
contest.add_chef(chef2)
contest.add_chef(chef3)

contest.start_contest()
contest.show_winner()


 

               
                  
      




