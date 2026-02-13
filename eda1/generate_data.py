import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Configuration
NUM_ORDERS = 1000
RESTAURANTS = ['Burger King', 'Pizza Hut', 'Dominos', 'Subway', 'KFC', 'Taco Bell', 'McDonalds', 'Starbucks']
LOCATIONS = ['Downtown', 'Suburbs', 'Uptown', 'City Center', 'Old Town']
DELIVERY_PARTNERS = [f'DP-{i:03d}' for i in range(1, 21)]

# Helper to generate random time
def random_time(start_date, end_date, peak_hours=True):
    time_delta = end_date - start_date
    random_seconds = random.randint(0, int(time_delta.total_seconds()))
    dt = start_date + timedelta(seconds=random_seconds)

    # Adjust for peak hours (Lunch: 11-14, Dinner: 18-21) to make data realistic
    if peak_hours and random.random() < 0.7:  # 70% chance to be in peak hours
        hour = random.choice(list(range(11, 14)) + list(range(18, 21)))
        dt = dt.replace(hour=hour, minute=random.randint(0, 59))
    
    return dt

def generate_data():
    np.random.seed(42)
    random.seed(42)
    
    data = []
    start_date = datetime.now() - timedelta(days=30)
    end_date = datetime.now()
    
    for i in range(1, NUM_ORDERS + 1):
        order_id = f'ORD-{i:05d}'
        customer_id = f'CUST-{random.randint(1, 200):04d}'
        restaurant = random.choice(RESTAURANTS)
        location = random.choice(LOCATIONS)
        delivery_partner = random.choice(DELIVERY_PARTNERS)
        
        # Order Time
        order_time = random_time(start_date, end_date)
        
        # Delivery Time Calculation
        # Base time + distance factor (location) + restaurant prep time + random variance
        prep_time_base = random.randint(10, 30) # min
        transit_time_base = random.randint(10, 40) # min
        
        # Add some outliers
        if random.random() < 0.05:
            transit_time_base += random.randint(30, 60)
            
        delivery_duration = prep_time_base + transit_time_base
        delivery_time = order_time + timedelta(minutes=delivery_duration)
        
        # Order Value
        order_value = round(random.uniform(10, 100), 2)
        
        # Rating
        # Higher duration -> Lower rating mostly
        if delivery_duration > 60:
            rating = random.choice([1, 2, 3])
        elif delivery_duration < 30:
            rating = random.choice([4, 5])
        else:
            rating = random.choice([3, 4, 5])
            
        # Introduce some missing ratings
        if random.random() < 0.1:
            rating = np.nan

        # Delay Reason
        delay_reason = "None"
        if delivery_duration > 45:
            reasons = ['Traffic', 'Weather', 'Restaurant Prep', 'No Rider', 'Busy Area', 'Accident']
            weights = [0.35, 0.2, 0.25, 0.1, 0.05, 0.05]
            delay_reason = random.choices(reasons, weights=weights, k=1)[0]

        data.append([
            order_id, customer_id, restaurant, order_time, delivery_time, 
            delivery_duration, order_value, location, delivery_partner, rating, delay_reason
        ])
        
    columns = [
        'Order ID', 'Customer ID', 'Restaurant Name', 'Order Time', 
        'Delivery Time', 'Delivery Duration', 'Order Value', 
        'Location', 'Delivery Partner ID', 'Rating', 'Delay Reason'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    
    # Save to CSV
    output_file = 'food_delivery_data.csv'
    df.to_csv(output_file, index=False)
    print(f"Generated {NUM_ORDERS} records and saved to {output_file}")
    
    # Display first few rows
    print(df.head())

if __name__ == "__main__":
    generate_data()
