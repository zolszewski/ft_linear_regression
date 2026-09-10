from estimate import predict, load_theta
from linear_regression import Data, calculate_gradient
import matplotlib.pyplot as plt 
import sys

def displayRegression(data):
    plt.figure(figsize=(10, 5))
    plt.title("Data and price estimation")
    plt.xlabel("Km")
    plt.ylabel("Price")
    plt.scatter(data.km, data.price, color="black")
    min_km = min(data.km)
    max_km = max(data.km)
    theta0, theta1 = load_theta()
    min_price = predict(theta0, theta1, min_km)
    max_price = predict(theta0, theta1, max_km)
    plt.plot(
        [min_km, max_km],
        [min_price, max_price]
    )
    plt.show()


def displayThetaHistory(data):
    #First graph : theta evolution
    plt.figure(figsize=(10, 5))
    plt.title("Evolution of theta0 and theta1 during training")
    plt.xlabel("Iterations")
    plt.ylabel("Theta")

    plt.plot(data.theta0_history, label="Theta0")
    plt.plot(data.theta1_history, label="Theta1")

    plt.legend()
    plt.grid()
    plt.show()


def displayRegressionHistory(data):

    plt.subplot(1, 2, 2)

    plt.title("Affine function")
    plt.xlabel("Mileage")
    plt.ylabel("Price")

    plt.scatter(
        data.scale_km,
        data.price,
        color="black"
    )

    min_km = min(data.scale_km)
    max_km = max(data.scale_km)

    for theta0, theta1 in zip(
        data.theta0_history,
        data.theta1_history
    ):

        min_price = theta0 + theta1 * min_km
        max_price = theta0 + theta1 * max_km

        plt.plot(
            [min_km, max_km],
            [min_price, max_price],
            color="green",
            alpha=0.1
        )

    plt.grid()

    plt.tight_layout()
    plt.show()


def main():
    try:
        data = Data()
        theta0, theta1 = calculate_gradient(data)
        displayRegressionHistory(data)

    except Exception as e:
        print(f"Error while processing : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()