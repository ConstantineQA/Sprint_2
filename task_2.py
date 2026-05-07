class Movies():
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)
    
class Comedy(Movies):

    def add_movie(self, movie):
        super().add_movie(movie) #вызвал метод супер-класса, в котром добавляю значение в список
        return(f"Комедии: '{self.movies}'") #возвращаю строку со списком из супер-класса
    
class Drama(Movies):

    def add_movie(self, movie):
        super().add_movie(movie)
        return(f"Драмы: '{self.movies}'")
    
drama = Drama()
print(drama.add_movie('Оружейный барон'))

comedy = Comedy()
print(comedy.add_movie('Большой куш'))