import pandas as pd
import numpy as np
import tkinter as tk
from tkinter import messagebox

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# 1️⃣ Load Dataset
df = pd.read_csv(r"C:/Users/syedz/Desktop/AB_NYC_2019.csv")

print("Dataset Loaded Successfully")
print(df.head())
print(df.shape)
print(df.info())


# 2️⃣ Drop Unnecessary Columns
df = df.drop(columns=[
    'id',
    'name',
    'host_name',
    'last_review',
    'neighbourhood'   # High-cardinality column
])


# 3️⃣ Handle Missing Values
df = df.dropna()

print("\nMissing values handled")
print(df.isnull().sum())


# 4️⃣ Remove Extreme Outliers (Price)
df = df[df['price'] < 500]


# 5️⃣ Encode Categorical Columns
df = pd.get_dummies(
    df,
    columns=['room_type', 'neighbourhood_group'],
    drop_first=True
)

print("\nCategorical variables encoded")
print(df.head())


# 6️⃣ Split Features & Target
X = df.drop('price', axis=1)
y = df['price']


# 7️⃣ Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# 8️⃣ Train Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

print("\nModel trained successfully")


# 9️⃣ Make Predictions
y_pred = model.predict(X_test)


# 🔟 Evaluate Model
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\nModel Performance:")
print("MAE  :", round(mae, 2))
print("RMSE :", round(rmse, 2))
print("R²   :", round(r2, 3))


# 1️⃣1️⃣ Feature Importance (Coefficients)
coefficients = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': model.coef_
}).sort_values(by='Coefficient', ascending=False)

print("\nTop Features Affecting Price:")
print(coefficients.head(10))


print("\n✅ Airbnb Price Prediction Project Completed Successfully")


# Store column names for prediction
columns = X.columns.tolist()


def predict_price():
    try:
        # Validate and convert inputs
        try:
            lat_str = lat_entry.get().strip()
            lon_str = lon_entry.get().strip()
            min_nights_str = min_nights_entry.get().strip()
            availability_str = availability_entry.get().strip()
            
            if not all([lat_str, lon_str, min_nights_str, availability_str]):
                messagebox.showerror("Input Error", "Please fill in all fields with numeric values")
                return
            
            latitude = float(lat_str)
            longitude = float(lon_str)
            minimum_nights = int(float(min_nights_str))
            availability_365 = int(float(availability_str))
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values")
            return

        # Initialize user_data with all columns set to 0
        user_data = {col: 0 for col in columns}
        
        # Update with actual user inputs
        user_data['latitude'] = latitude
        user_data['longitude'] = longitude
        user_data['minimum_nights'] = minimum_nights
        user_data['availability_365'] = availability_365

        # Set room type encoding
        user_data['room_type_Private room'] = 1 if room_type.get() == "Private room" else 0
        user_data['room_type_Shared room'] = 1 if room_type.get() == "Shared room" else 0

        # Set neighbourhood group encoding
        user_data['neighbourhood_group_Brooklyn'] = 1 if neighbourhood.get() == "Brooklyn" else 0
        user_data['neighbourhood_group_Manhattan'] = 1 if neighbourhood.get() == "Manhattan" else 0
        user_data['neighbourhood_group_Queens'] = 1 if neighbourhood.get() == "Queens" else 0
        user_data['neighbourhood_group_Staten Island'] = 1 if neighbourhood.get() == "Staten Island" else 0

        # Create prediction dataframe with correct column order
        input_df = pd.DataFrame([user_data])[columns]
        
        # Make prediction
        prediction = model.predict(input_df)[0]

        # Display result in GUI
        result_text = f"💰 ${round(prediction, 2)} / night"
        result_label.config(text=result_text, fg=ACCENT_COLOR)
        
        # Auto-scroll to show result
        canvas.yview_moveto(1.0)  # Scroll to bottom

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")


# -------------------------------
# GUI Design - Premium Aesthetic
# -------------------------------

app = tk.Tk()
app.title("Airbnb Price Predictor | AI-Powered Rental Estimation")
app.geometry("700x900")
app.resizable(True, True)
app.minsize(500, 700)

# Dynamic font scaling based on window width
def get_scaled_font(base_size):
    width = app.winfo_width()
    if width < 600:
        scale = 0.8
    elif width < 800:
        scale = 1.0
    else:
        scale = 1.1
    return int(base_size * scale)

# Modern color palette
BG_COLOR = "#0F0F23"
CARD_BG = "#1A1A3E"
ACCENT_COLOR = "#00D9FF"
BUTTON_COLOR = "#FF6B6B"
TEXT_PRIMARY = "#FFFFFF"
TEXT_SECONDARY = "#A0A0C0"
INPUT_BG = "#2A2A4E"
BORDER_COLOR = "#3A3A5E"

app.configure(bg=BG_COLOR)

# Configure app grid for responsiveness
app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(0, weight=1)

# Create a canvas with scrollbar for scrollable content
canvas = tk.Canvas(app, bg=BG_COLOR, highlightthickness=0)
scrollbar = tk.Scrollbar(app, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg=BG_COLOR)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")

# Bind mousewheel to scroll
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# Main container - simple approach
main_container = tk.Frame(scrollable_frame, bg=BG_COLOR)
main_container.pack(fill="both", expand=True)

scrollable_frame.columnconfigure(0, weight=1)

# Header Section
header_frame = tk.Frame(main_container, bg=BG_COLOR)
header_frame.pack(fill="x", pady=(30, 15), padx=40, expand=False)

header_title = tk.Label(
    header_frame,
    text="🏠 Airbnb Price Predictor",
    font=("Segoe UI", 24, "bold"),
    fg=ACCENT_COLOR,
    bg=BG_COLOR
)
header_title.pack(anchor="w", fill="x")

header_subtitle = tk.Label(
    header_frame,
    text="AI-Powered Rental Price Estimation",
    font=("Segoe UI", 12),
    fg=TEXT_SECONDARY,
    bg=BG_COLOR
)
header_subtitle.pack(anchor="w", pady=(5, 0), fill="x")

# Divider
tk.Frame(header_frame, height=2, bg=BORDER_COLOR).pack(fill="x", pady=(15, 0))

# Card with shadow effect
card = tk.Frame(main_container, bg=CARD_BG, relief="flat", borderwidth=0)
card.pack(fill="both", expand=True, padx=40, pady=(0, 30))
card.columnconfigure(0, weight=1)

# Input section
input_frame = tk.Frame(card, bg=CARD_BG)
input_frame.pack(fill="both", expand=True, padx=25, pady=(25, 18))

# Location Section
tk.Label(
    input_frame,
    text="📍 Location",
    font=("Segoe UI", 12, "bold"),
    fg=TEXT_PRIMARY,
    bg=CARD_BG
).pack(anchor="w", pady=(0, 10))

location_frame = tk.Frame(input_frame, bg=CARD_BG)
location_frame.pack(fill="x", pady=(0, 15), expand=False)

def create_input_field(parent, label, var_name, default_value):
    field_frame = tk.Frame(parent, bg=CARD_BG)
    field_frame.pack(fill="x", pady=8, expand=False)
    
    tk.Label(
        field_frame,
        text=label,
        font=("Segoe UI", 10),
        fg=TEXT_SECONDARY,
        bg=CARD_BG
    ).pack(anchor="w", pady=(0, 5))
    
    entry = tk.Entry(
        field_frame,
        font=("Segoe UI", 11),
        bg=INPUT_BG,
        fg=TEXT_PRIMARY,
        relief="flat",
        borderwidth=0,
        insertbackground=ACCENT_COLOR
    )
    entry.insert(0, default_value)
    entry.pack(fill="x", ipady=10, padx=12, expand=False)
    
    return entry

lat_entry = create_input_field(location_frame, "Latitude", "latitude", "40.76")
lon_entry = create_input_field(location_frame, "Longitude", "longitude", "-73.98")

# Property Details Section
tk.Label(
    input_frame,
    text="🏘️ Property Details",
    font=("Segoe UI", 12, "bold"),
    fg=TEXT_PRIMARY,
    bg=CARD_BG
).pack(anchor="w", pady=(20, 10))

min_nights_entry = create_input_field(input_frame, "Minimum Nights", "min_nights", "3")
availability_entry = create_input_field(input_frame, "Availability (365 days)", "availability", "30")

# Preferences Section
prefs_frame = tk.Frame(input_frame, bg=CARD_BG)
prefs_frame.pack(fill="x", pady=(20, 0), expand=False)

tk.Label(
    prefs_frame,
    text="⚙️ Property Type & Location",
    font=("Segoe UI", 12, "bold"),
    fg=TEXT_PRIMARY,
    bg=CARD_BG
).pack(anchor="w", pady=(0, 15))

# Room Type
tk.Label(
    prefs_frame,
    text="Room Type",
    font=("Segoe UI", 10),
    fg=TEXT_SECONDARY,
    bg=CARD_BG
).pack(anchor="w", pady=(0, 8))

room_type = tk.StringVar(value="Entire home/apt")
room_menu = tk.OptionMenu(
    prefs_frame,
    room_type,
    "Entire home/apt",
    "Private room",
    "Shared room"
)
room_menu.config(
    bg=INPUT_BG,
    fg=TEXT_PRIMARY,
    activebackground=ACCENT_COLOR,
    activeforeground=BG_COLOR,
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    font=("Segoe UI", 10)
)
room_menu.pack(fill="x", ipady=8)

# Neighbourhood
tk.Label(
    prefs_frame,
    text="Neighbourhood Group",
    font=("Segoe UI", 10),
    fg=TEXT_SECONDARY,
    bg=CARD_BG
).pack(anchor="w", pady=(15, 8))

neighbourhood = tk.StringVar(value="Manhattan")
neigh_menu = tk.OptionMenu(
    prefs_frame,
    neighbourhood,
    "Manhattan",
    "Brooklyn",
    "Queens",
    "Staten Island"
)
neigh_menu.config(
    bg=INPUT_BG,
    fg=TEXT_PRIMARY,
    activebackground=ACCENT_COLOR,
    activeforeground=BG_COLOR,
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
    font=("Segoe UI", 10)
)
neigh_menu.pack(fill="x", ipady=8)

# Button Section
button_frame = tk.Frame(card, bg=CARD_BG)
button_frame.pack(fill="x", padx=25, pady=22, expand=False)

predict_btn = tk.Button(
    button_frame,
    text="🚀 Predict Price",
    command=predict_price,
    font=("Segoe UI", 13, "bold"),
    bg=BUTTON_COLOR,
    fg=TEXT_PRIMARY,
    activebackground="#FF5252",
    activeforeground=TEXT_PRIMARY,
    relief="flat",
    borderwidth=0,
    padx=20,
    pady=12,
    cursor="hand2"
)
predict_btn.pack(fill="x", expand=True, ipady=5)

# Result Section
result_frame = tk.Frame(card, bg=CARD_BG)
result_frame.pack(fill="x", padx=25, pady=(20, 30), expand=False)

result_label = tk.Label(
    result_frame,
    text="💰 Your Estimated Price",
    font=("Segoe UI", 20, "bold"),
    fg=ACCENT_COLOR,
    bg=CARD_BG,
    padx=20,
    pady=25,
    relief="flat"
)
result_label.pack(fill="x", expand=False)

# Footer
footer_frame = tk.Frame(main_container, bg=BG_COLOR)
footer_frame.pack(fill="x", pady=(5, 10))

tk.Label(
    footer_frame,
    text="Powered by Machine Learning | Python & Tkinter",
    font=("Segoe UI", 8),
    fg=TEXT_SECONDARY,
    bg=BG_COLOR
).pack()

app.mainloop()