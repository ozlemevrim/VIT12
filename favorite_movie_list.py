"""
Practice lists, input, and string basics.

Ask the user for 3 favorite movies.

Save them in a list.

Print:

Full list
First movie
Last movie
Number of movies
"""

# Favorite movies list
favorite_movies = []

# Get user input for favorite movies
for i in range(3):
    movie = input(f"Enter favorite movie {i + 1}: ")
    favorite_movies.append(movie)

# Print the results
# Print the full list of favorite movies
print("Full list:", favorite_movies)
# Print the first movie.
print("First movie:", favorite_movies[0])
# Print the last movie.
print("Last movie:", favorite_movies[-1])
# Print the number of movies in the list.
print("Number of movies:", len(favorite_movies))