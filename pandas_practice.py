import pandas as pd

def analyze_books():
    # 1. Load the data
    df = pd.read_csv('book_data.csv')

    # 2. Clean the Price column
    df['Price'] = df['Price'].str.replace('£', '').astype(float)

    # 3. Filter for 5-Star books under £30
    cheap_five_star = df[(df['Rating'] == 'Five') & (df['Price'] < 30)]

    # 4. save the filtered data
    cheap_five_star.to_csv('cheap_five_star.csv', index=False)

    print(f"Analysis complete! Found {len(cheap_five_star)} books and saved them to cheap_five_star.csv")

if __name__ == '__main__':
    analyze_books()