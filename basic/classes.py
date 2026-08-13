"""
class Cat():
    def meow(self):
        return "meow meow"


my_cat = Cat()
your_cat = Cat()
y_cat=Cat()

print(my_cat.meow())


class what_isyourname():
    def what_isyourname(self):
        input_1 = input("Enter your name: ")
        input_2 = input("Enter your age: ")
        return f"Hello, {input_1}! You are {input_2} years old."
    
your_what = what_isyourname()
print(your_what.what_isyourname())
"""
class Post:
    def __init__(self, title, content, author, views):
        self.title = title
        self.content = content
        self.author = author
        self.views = views

    def __str__(self):
        return self.title

    def is_popular(self):
            if self.views > 1000:
                return True
            else:  
                return False


my_post = Post("My Post", "This is the content of my post.", "John wick", 1500)
print(my_post.is_popular())



## make a class for different things 

class market():
    def __init__(self, name, location, food):
        self.name = name
        self.location = location
        self.food = food

    def __str__(self):
        return self.name
        
    def admin(self):
            input_1 = input("what is the name of the market: ")
            self.name = input_1
            return f"The name of the market is {self.name}."

        
    def locationn(self):
        input_2 = input("Enter the location of the market: ")
        self.location = input_2
        return self.location
    
    def foodd(self):
        while True:
            input_3 = input("Enter the type of food sold in the market: ")
            if input_3 is None or input_3.strip() == "":
                print("No food type provided.")
                continue
            break
        self.food = input_3
        return self.food
                     
open_market = market("", "", "")
print(open_market, open_market.admin(), open_market.locationn(), open_market.foodd())

"""

"""

