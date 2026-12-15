import os
import sys

from estimate import predict, load_theta
from linear_regression import Data, calculate_gradient

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    print("Matplotlib is missing. Run 'make plot' to create the environment and install dependencies.")
    sys.exit(1)


PLOT_DIRECTORY = "plots"
AFFINE_PLOT_FILE = os.path.join(PLOT_DIRECTORY, "affine_function.png")
THETA_PLOT_FILE = os.path.join(PLOT_DIRECTORY, "theta_evolution.png")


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
    os.makedirs(PLOT_DIRECTORY, exist_ok=True)
    plt.savefig(THETA_PLOT_FILE, dpi=150, bbox_inches="tight")
    plt.close()


def displayRegressionHistory(data):

    plt.figure(figsize=(10, 5))
    plt.title("Affine function")
    plt.xlabel("Scaled mileage")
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
    os.makedirs(PLOT_DIRECTORY, exist_ok=True)
    plt.savefig(AFFINE_PLOT_FILE, dpi=150, bbox_inches="tight")
    plt.close()


def main():
    try:
        data = Data()
        theta0, theta1 = calculate_gradient(data)
        displayRegressionHistory(data)
        displayThetaHistory(data)
        print("Saved:", AFFINE_PLOT_FILE)
        print("Saved:", THETA_PLOT_FILE)

    except Exception as e:
        print(f"Error while processing : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()