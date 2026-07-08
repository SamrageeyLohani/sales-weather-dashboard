# Import the libraries we need
from faker import Faker
import pandas as pd
import random
from datetime import datetime

# Initialize the Faker generator
fake = Faker()

# Define our main function
def generate_daily_sales():
    """
    This function generates 200 fake sales records and saves them to a CSV file.
    Each record includes: Order ID, Store Location, Product, Amount, and Time.
    """
    
    # Create an empty list to hold all our sales records
    data = []
    
    # We'll use a 'for loop' to create 200 sales
    for _ in range(200):
        
        # Create one single sale record (a dictionary)
        sale = {
            # fake.uuid4() creates a unique random ID
            "Order_ID": fake.uuid4(),
            
            # random.choice() picks one item from the list
            "Store_Location": random.choice(["NYC", "LA", "Chicago", "Austin"]),
            
            # Products our store sells
            "Product": random.choice(["Laptop", "Mouse", "Monitor", "Keyboard", "Headphones"]),
            
            # Random price between $10-$1500 with 2 decimal places
            "Amount": round(random.uniform(10, 1500), 2),
            
            # fake.time() generates a random time like "14:32:18"
            "Time_of_Sale": fake.time()
        }
        
        # Add this sale record to our data list
        data.append(sale)
    
    # Convert our list of dictionaries into a pandas DataFrame
    df = pd.DataFrame(data)
    
    # Create a filename with today's date
    today = datetime.today().strftime('%Y-%m-%d')
    filename = f"sales_{today}.csv"
    
    # Save the DataFrame to a CSV file
    df.to_csv(filename, index=False)
    
    # Print a success message
    print(f"Sales data generated! Saved as {filename}")
    print(f"Created {len(df)} sales records")
    
    # Show the first 5 rows as a preview
    print("\n Preview of the data:")
    print(df.head())

# This runs the function when we execute the file
if __name__ == "__main__":
    generate_daily_sales()