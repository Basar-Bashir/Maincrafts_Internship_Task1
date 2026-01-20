import pickle
import numpy as np

# Load the saved model
with open("linear_regression_model.pkl", "rb") as file:
    model = pickle.load(file)

print("✅ Model loaded successfully")

# ---- User Input Section ----
# Order must match California Housing dataset features:
# [MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude]

print("\nEnter house details:")

MedInc = float(input("Median Income: "))
HouseAge = float(input("House Age: "))
AveRooms = float(input("Average Rooms: "))
AveBedrms = float(input("Average Bedrooms: "))
Population = float(input("Population: "))
AveOccup = float(input("Average Occupancy: "))
Latitude = float(input("Latitude: "))
Longitude = float(input("Longitude: "))

# Combine inputs into a single array
input_data = np.array([[MedInc, HouseAge, AveRooms, AveBedrms,
                         Population, AveOccup, Latitude, Longitude]])

# Predict house price
predicted_price = model.predict(input_data)

price_usd = predicted_price[0] * 100000

print(" Predicted House Price: $", round(price_usd, 2))

