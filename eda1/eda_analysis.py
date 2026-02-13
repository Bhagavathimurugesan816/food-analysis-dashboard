import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output directory for plots
if not os.path.exists('output_plots'):
    os.makedirs('output_plots')

def save_plot(fig, filename):
    fig.savefig(os.path.join('output_plots', filename), bbox_inches='tight')
    plt.close(fig)

def perform_eda():
    print("Loading data...")
    df = pd.read_csv('food_delivery_data.csv')
    
    # 1. Data Understanding
    print("\n--- Data Understanding ---")
    print(f"Shape: {df.shape}")
    print("\nData Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    # 2. Data Cleaning
    print("\n--- Data Cleaning ---")
    # Convert datetime columns
    df['Order Time'] = pd.to_datetime(df['Order Time'])
    df['Delivery Time'] = pd.to_datetime(df['Delivery Time'])
    
    # Calculate Delivery Duration if not correct (though we generated it, let's recalculate to be safe)
    df['Calculated Duration'] = (df['Delivery Time'] - df['Order Time']).dt.total_seconds() / 60
    
    # Handle missing values (Simulation: fill missing ratings with mean)
    if df['Rating'].isnull().sum() > 0:
        df['Rating'] = df['Rating'].fillna(df['Rating'].mean())
        print("Filled missing ratings with mean.")

    # 3. Delivery Time Analysis
    print("\n--- Delivery Time Analysis ---")
    avg_delivery_time = df['Delivery Duration'].mean()
    print(f"Average Delivery Time: {avg_delivery_time:.2f} minutes")
    
    # Fastest and Slowest Restaurants
    restaurant_delivery = df.groupby('Restaurant Name')['Delivery Duration'].mean().sort_values()
    print("\nTop 3 Fastest Restaurants (Avg Delivery Time):")
    print(restaurant_delivery.head(3))
    print("\nTop 3 Slowest Restaurants (Avg Delivery Time):")
    print(restaurant_delivery.tail(3))
    
    # Visualizations: Histogram
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Delivery Duration'], bins=30, kde=True)
    plt.title('Distribution of Delivery Times')
    plt.xlabel('Delivery Duration (minutes)')
    save_plot(plt.gcf(), 'delivery_time_distribution.png')
    
    # Visualizations: Boxplot
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='Restaurant Name', y='Delivery Duration', data=df)
    plt.title('Delivery Time by Restaurant')
    plt.xticks(rotation=45)
    save_plot(plt.gcf(), 'delivery_time_by_restaurant.png')
    
    # 4. Peak Ordering Hours
    print("\n--- Peak Ordering Hours ---")
    df['Order Hour'] = df['Order Time'].dt.hour
    hourly_orders = df['Order Hour'].value_counts().sort_index()
    
    peak_hour = hourly_orders.idxmax()
    print(f"Peak Ordering Hour: {peak_hour}:00")
    
    # Visualization: Orders per Hour
    plt.figure(figsize=(12, 6))
    sns.lineplot(x=hourly_orders.index, y=hourly_orders.values, marker='o')
    plt.title('Orders by Hour of Day')
    plt.xlabel('Hour of Day')
    plt.ylabel('Number of Orders')
    plt.grid(True)
    plt.xticks(range(0, 24))
    save_plot(plt.gcf(), 'orders_by_hour.png')
    
    # 5. Restaurant Performance
    print("\n--- Restaurant Performance ---")
    restaurant_stats = df.groupby('Restaurant Name').agg({
        'Order ID': 'count',
        'Delivery Duration': 'mean',
        'Order Value': 'mean',
        'Rating': 'mean'
    }).rename(columns={
        'Order ID': 'Total Orders',
        'Delivery Duration': 'Avg Delivery Time',
        'Order Value': 'Avg Order Value',
        'Rating': 'Avg Rating'
    })
    
    print("\nRestaurant Performance Summary:")
    print(restaurant_stats.sort_values('Total Orders', ascending=False))
    
    # Visualization: Top Restaurants by Orders
    plt.figure(figsize=(12, 6))
    restaurant_stats['Total Orders'].sort_values(ascending=False).plot(kind='bar')
    plt.title('Total Orders by Restaurant')
    plt.ylabel('Number of Orders')
    plt.xticks(rotation=45)
    save_plot(plt.gcf(), 'total_orders_by_restaurant.png')
    
    # Visualization: Delivery Time vs Rating
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Delivery Duration', y='Rating', alpha=0.5)
    plt.title('Delivery Time vs Rating')
    save_plot(plt.gcf(), 'delivery_time_vs_rating.png')
    
    # Visualization: Avg Order Value by Restaurant
    plt.figure(figsize=(12, 6))
    restaurant_stats['Avg Order Value'].sort_values(ascending=False).plot(kind='bar', color='green')
    plt.title('Average Order Value by Restaurant')
    plt.ylabel('Currency')
    plt.xticks(rotation=45)
    save_plot(plt.gcf(), 'avg_order_value_by_restaurant.png')
    
    # Save Key Insights to text file
    with open('eda_insights.txt', 'w') as f:
        f.write("--- Key Insights ---\n")
        f.write(f"Average Delivery Time: {avg_delivery_time:.2f} minutes\n")
        f.write(f"Peak Ordering Hour: {peak_hour}:00\n")
        f.write("\nFastest Restaurants:\n")
        f.write(restaurant_delivery.head(3).to_string() + "\n")
        f.write("\nSlowest Restaurants:\n")
        f.write(restaurant_delivery.tail(3).to_string() + "\n")
        f.write("\nRestaurant Performance:\n")
        f.write(restaurant_stats.to_string() + "\n")
        
    print("\nAnalysis Complete. Plots saved to 'output_plots' and insights to 'eda_insights.txt'.")

if __name__ == "__main__":
    perform_eda()
