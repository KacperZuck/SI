import numpy as np
import matplotlib.pyplot as plt

from data import get_data, inspect_data, split_data

data = get_data()
inspect_data(data)

train_data, test_data = split_data(data)

# Simple Linear Regression
# predict MPG (y, dependent variable) using Weight (x, independent variable) using closed-form solution
# y = theta_0 + theta_1 * x - we want to find theta_0 and theta_1 parameters that minimize the prediction error

# We can calculate the error using MSE metric:
# MSE = SUM (from i=1 to n) (actual_output - predicted_output) ** 2

# get the columns
y_train = train_data['MPG'].to_numpy()
x_train = train_data['Weight'].to_numpy()   # teningowy - 80 %

y_test = test_data['MPG'].to_numpy()    # testowy - 20 %
x_test = test_data['Weight'].to_numpy()


x_sr = np.mean(x_train)   # ŚREDNIA arytmetyczna
y_sr = np.mean(y_train)
x_odchylenie = np.std(x_train) # Odchylenie
y_odchylenie = np.std(y_train)

x_train = (x_train - x_sr) / x_odchylenie
y_train = (y_train - y_sr) / y_odchylenie

x_test = (x_test - x_sr) / x_odchylenie
y_test = (y_test - y_sr) / y_odchylenie

# TODO: calculate closed-form solution
theta_best = [0, 0] #  inicjalizacja

macierz = x_train.size  # rozmiar danych wejsciowych treningowych 80%
x_matrix = np.concatenate((np.ones((macierz, 1)), x_train.reshape(-1, 1)), 1)
y_matrix = y_train.reshape(-1, 1)
theta_macierz = np.linalg.inv(x_matrix.T.dot(x_matrix)).dot(x_matrix.T).dot(y_matrix) # wzor
theta_best = theta_macierz.flatten()
print("C-FS \t", theta_best)

# TODO: calculate error
mse = np.mean(((theta_best[0] + theta_best[1]*x_test) - y_test)** 2)
print("MSE (C-FS)\t", mse)


# plot the regression line
x = np.linspace(min(x_test), max(x_test), 100)
y = float(theta_best[0]) + float(theta_best[1]) * x
plt.plot(x, y)
plt.scatter(x_test, y_test)
plt.xlabel('Weight')
plt.ylabel('MPG')
plt.show()

# TODO: standardization
x_sr = np.mean(x_train)   # średnia arytmetyczna
y_sr = np.mean(y_train)
x_odchylenie = np.std(x_train) # Odchylenie
y_odchylenie = np.std(y_train)

x_train = ( x_train - x_sr) / x_odchylenie
y_train = ( y_train - y_sr) / y_odchylenie
# koncowo zapisujemy wynik do macierzy -- przekopiowane z C-FS pkt.1
x_matrix = np.concatenate((np.ones((macierz, 1)), x_train.reshape(-1, 1)), 1)
y_matrix = y_train.reshape(-1, 1)

# TODO: calculate theta using Batch Gradient Descent

theta_best = np.random.rand(1, 2).reshape(-1, 1) # przypisanie losowej wartosci
training_rate = 0.0001
pow = 100000

for i in range(pow):
    gradient = (2/macierz) * x_matrix.T.dot(x_matrix.dot(theta_best) - y_matrix)    # macierze ze standaryzacji
    theta_best = theta_best - training_rate * gradient  # powtarzanie uczenia

theta_best = theta_best.flatten()   # wypłaszczenie
print("Gradient \t\t", theta_best)

# TODO: calculate error
x_str = (x_test - x_sr) / x_odchylenie        # standaryzacja
y_wynik = theta_best[0] + theta_best[1]* x_str # regresja liniowa
y_prep = (y_wynik * y_odchylenie) + y_sr                # przemnożenie do oryginalnej skali- przewidywane dane

mse = np.mean((y_prep - y_test)** 2) # zamiast regresji juz wyliczone dane -> (theta_best[0] + theta_best[1]*x_test)
print("MSE (C-FS) \t", mse)

# plot the regression line
x = np.linspace(min(x_test), max(x_test), 100)
x_serializowane = (x - x_sr) / x_odchylenie # standaryzacja - wyrównanie wartosci
y_serializowane = float(theta_best[0]) + float(theta_best[1]) * x_serializowane # x podmienione
y = (y_serializowane * y_odchylenie) + y_sr   # ustandaryzowane
plt.plot(x, y)
plt.scatter(x_test, y_test)
plt.xlabel('Weight')
plt.ylabel('MPG')
plt.show()