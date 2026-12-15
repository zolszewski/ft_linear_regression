import csv
import sys

def load_theta(file="theta.csv"):

    with open(file, "r", newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        row = next(reader)
        average_km = float(row["average_km"])
        std_km = float(row["std_km"])
        std_t1 = float(row["theta1"])
        std_t0 = float(row["theta0"])
        t1 = std_t1 / std_km
        t0 = std_t0 - (std_t1 * average_km) / std_km
    return t0, t1


def predict(t0, t1, km):
    estimatedPrice = t0 + (t1 * km)
    return estimatedPrice




def main():
    try :
        km = float(input("Enter km : "))
        theta0, theta1 = load_theta()
        price = predict(theta0, theta1, km)
        print("Estimated price:  ", price)
    except FileNotFoundError:
        print("theta.csv not found. Run python3 linear_regression.py first.")
        sys.exit(1)
    except ValueError:
        print("Invalid mileage: please enter a number.")
        sys.exit(1)
    except Exception as e:
        print(f"Error while processing : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()