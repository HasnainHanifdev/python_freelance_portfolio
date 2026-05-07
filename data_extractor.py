import requests
import csv

def fetch_and_save_data():
    # 1. Define the API endpoint (This is a free testing API)
    url = "https://jsonplaceholder.typicode.com/users"
    
    print("Fetching data from API...")
    # 2. Get the data
    response = requests.get(url)
    
    # Check if the request was successful
    if response.status_code == 200:
        # 3. Convert the JSON response into Python dictionaries
        users = response.json()
        
        # 4. Open a new CSV file to write into
        with open('client_data.csv', mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            # 5. Write the header row
            writer.writerow(['Name', 'Email', 'City', 'Company Name'])
            
            # 6. Loop through the users and extract only what we need
            for user in users:
                name = user['name']
                email = user['email']
                city = user['address']['city']
                company = user['company']['name']
                
                # Write the row to the CSV
                writer.writerow([name, email, city, company])
                
        print("Success! Data saved to 'client_data.csv'.")
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}")

# Run the function
if __name__ == "__main__":
    fetch_and_save_data()