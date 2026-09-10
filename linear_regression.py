import csv 
import math
import sys

class Data:
    def __init__(self, file="data.csv"):

        self.km = []
        self.price = []

        with open(file, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader: 
                self.km.append(float(row['km']))
                self.price.append(float(row['price']))

        self.m = len(self.km)
        self.average_km = sum(self.km) / self.m
        variance = sum(
            (km - self.average_km) ** 2
        for km in self.km
        ) / self.m
        self.std_km = math.sqrt(variance)
        self.scale_km = [(km - self.average_km) / self.std_km
            for km in self.km
        ]
        self.theta0_history = []
        self.theta1_history = []

def save_theta(theta0, theta1, average_km, std_km, file="theta.csv"):
    with open(file, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(["theta0", "theta1", "average_km", "std_km"])
        writer.writerow([theta0, theta1, average_km, std_km])

def calculate_gradient(data):

    iteration = 1000
    theta0 = theta1 = 0
    learningRate = 0.1

    
    for _ in range(iteration):

        #set up the gradient of the line
        estimatedPrice = [theta0 + km * theta1
                          for km in data.scale_km]
        #calculate difference between average result and real result
        error_rate = [(data.price[i] - estimatedPrice[i])
                      for i in range(data.m)
        ]
        #calculate distance between 
        tmp_t0 = -sum(error_rate) / data.m
        tmp_t1 = -sum(data.scale_km[i] * error_rate[i]
                      for i in range(data.m)
                      ) / data.m

        #update 
        theta0 = theta0 - learningRate * tmp_t0
        theta1 = theta1 - learningRate * tmp_t1

        data.theta0_history.append(theta0)
        data.theta1_history.append(theta1)
    return theta0, theta1


def print_precision(estimatedPrice, y):

    cost = (1/2) * sum([val ** 2 for val in (y - estimatedPrice)])
    print(cost)


def main():
    try:
        data = Data("data.csv")
        theta0, theta1 = calculate_gradient(data)
        save_theta(theta0, theta1, data.average_km, data.std_km)
        print("theta0:", theta0)
        print("theta1:", theta1)
    
    except Exception as e:
        print("Error while processing : {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()