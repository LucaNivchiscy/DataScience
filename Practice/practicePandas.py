import pandas as pd


#generalmente se van a usar archivos .csv o .xlsx para crear dataframes.
dic = {
    "area": [8515767, 17098246, 3287263, 9596961, 1221037],
    "capital": ["Brasília", "Moscow", "New Delhi", "Beijing", "Pretoria"],
    "country": ["Brasil", "Rusia", "India", "China", "Sudáfrica"],
    "population": [214000000, 144000000, 1428000000, 1412000000, 60300000]
}


brics = pd.DataFrame(dic)
brics.index = ["BR", "RU", "IN", "CH", "SA"]    
#print(brics)


# Pre-defined lists
#nombre de paises
# names = ['United States', 'Australia', 'Japan', 'India', 'Russia', 'Morocco', 'Egypt']
# #maneja por la derecha o Izquierda
# dr =  [True, False, False, False, True, True, True]
# #autos por cada 1000 personas
# cpc = [809, 731, 588, 18, 200, 70, 45]


# # Create dictionary my_dict with three key:value pairs: my_dict
# my_dict = {
#     'country':names,
#     'drives_right':dr,
#     'cars_per_cap':cpc
# }

# # Build a DataFrame cars from my_dict: cars
# cars = pd.DataFrame(my_dict)

# #  Print cars
# # print(cars)

# # Definition of row_labels
# row_labels = ['US', 'AUS', 'JPN', 'IN', 'RU', 'MOR', 'EG']

# # Specify row labels of cars
# cars.index = row_labels

# Print cars again
# print(cars)

cars = pd.read_csv("../datos/cars.csv", index_col=0)

# Print out country column as Pandas Series
#print(cars['country'])

# Print out country column as Pandas DataFrame
#print(cars[['country']])

# Print out DataFrame with country and drives_right columns
#print(cars[['country','drives_right']])

# print(cars[0:3])

# print(cars.loc[["RU"]])
# print(cars.iloc[[2]])

# print(cars.loc[["RU","MOR"]])
# print(cars.loc[["RU","MOR"],["country","drives_right"]])


print(cars.loc[:, ["country","drives_right"]])