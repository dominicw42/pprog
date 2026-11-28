movie_title = 'Inception'
director = 'Christopher Nolan'
lead_actor = 'Leonardo DiCaprio'
with open('movie_details.txt', 'w', encoding='utf-8') as file:
    file.write(f'Movie Title: {movie_title}\n')
    file.write(f'Director: {director}\n')
    file.write(f'Lead Actor: {lead_actor}\n')
print('Movie details have been written to movie_details.txt.')
