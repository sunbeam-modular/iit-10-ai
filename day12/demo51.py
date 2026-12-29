# class members & type hinting demo

# class Movie:
#     def __init__(self, title, starcast, rating):
#         self.title = title
#         self.starcast = starcast
#         self.rating = rating

#     def display(self):
#         print(f"Movie: {self.title}\n{self.starcast}\nRating: {self.rating}")

class Movie:
    # class members -- fields (declared at class level)
    title: str
    starcast: list[str]
    rating: float = 0.0 # default value 0.0
    director: str
    # intializer
    def __init__(self, title:str, starcast:list, rating:float):
        self.title = title
        self.starcast = starcast
        self.rating = rating
    # other methods ...
    def display(self):
        print(f"Movie: {self.title}\n{self.starcast}\nRating: {self.rating}")

m1 = Movie("King", ["SRK"], 3.0)
m1.display()
