cities = {
    'Moscow': (550, 370),
    'London': (510, 510),
    'Paris': (480, 480),
}
distances = {}

moscow = cities['Moscow']
london = cities['London']
paris = cities['Paris']


distances['Moscow'] = {
    'London': ((moscow[0] - london[0]) ** 2 +
               (moscow[1] - london[1]) ** 2) ** 0.5,

    'Paris': ((moscow[0] - paris[0]) ** 2 +
              (moscow[1] - paris[1]) ** 2) ** 0.5
}


distances['London'] = {
    'Moscow': ((london[0] - moscow[0]) ** 2 +
               (london[1] - moscow[1]) ** 2) ** 0.5,

    'Paris': ((london[0] - paris[0]) ** 2 +
              (london[1] - paris[1]) ** 2) ** 0.5
}


distances['Paris'] = {
    'Moscow': ((paris[0] - moscow[0]) ** 2 +
               (paris[1] - moscow[1]) ** 2) ** 0.5,

    'London': ((paris[0] - london[0]) ** 2 +
               (paris[1] - london[1]) ** 2) ** 0.5
}

print(distances)

