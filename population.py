
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# POPULATION DATA VISUALIZER
# -----------------------------------

def load_data(filename):
    try:
        df = pd.read_csv(filename)

        required_columns = ["City", "Year", "Population"]

        for col in required_columns:
            if col not in df.columns:
                print(f"Error: Missing column {col}")
                return None

        # Convert data into numeric format
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
        df["Population"] = pd.to_numeric(
            df["Population"], errors="coerce"
        )

        # Remove invalid rows
        before = len(df)

        df = df.dropna(subset=required_columns)
        df = df[
            (df["Population"] > 0) &
            (df["Year"] > 0)
        ]

        skipped = before - len(df)

        print(f"\nRows skipped: {skipped}")
        print(f"Valid rows: {len(df)}")

        if df.empty:
            print("No valid data found!")
            return None

        df["Year"] = df["Year"].astype(int)
        df["Population"] = df["Population"].astype(int)
        df["City"] = df["City"].astype(str).str.strip()

        df = df[df["City"] != ""]

        return df

    except FileNotFoundError:
        print("Error: CSV file not found!")
        return None

    except Exception as e:
        print("Error loading file:", e)
        return None


# -----------------------------------
# CALCULATE CITY STATISTICS
# -----------------------------------

def analyze_population(df):

    # Latest population of every city
    latest = (
        df.sort_values("Year")
        .groupby("City")
        .tail(1)
        .set_index("City")
    )

    # Earliest population of every city
    earliest = (
        df.sort_values("Year")
        .groupby("City")
        .head(1)
        .set_index("City")
    )

    # Total population
    total_population = latest["Population"].sum()

    # Largest city
    largest_city = latest["Population"].idxmax()
    largest_population = latest.loc[largest_city, "Population"]

    # Calculate growth percentage
    growth = {}

    for city in latest.index:

        first = earliest.loc[city, "Population"]
        last = latest.loc[city, "Population"]

        if first > 0 and latest.loc[city, "Year"] != earliest.loc[city, "Year"]:
            percentage = ((last - first) / first) * 100
            growth[city] = percentage
        else:
            growth[city] = None

    return latest, total_population, largest_city, largest_population, growth


# -----------------------------------
# DISPLAY SUMMARY
# -----------------------------------

def display_summary(df):

    latest, total, largest, population, growth = analyze_population(df)

    print("\n========== POPULATION SUMMARY ==========")

    print("Total Population:", int(total))

    print("Largest City:", largest,
          f"({int(population)})")

    valid_growth = {
        city: value
        for city, value in growth.items()
        if value is not None
    }

    if valid_growth:
        fastest_city = max(valid_growth, key=valid_growth.get)

        print(
            f"Fastest Growing City: {fastest_city} "
            f"(+{valid_growth[fastest_city]:.2f}%)"
        )
    else:
        print("Growth: Not available (only one year of data)")

    print("\nLatest Population of Each City:")

    print(latest[["Year", "Population"]])


# -----------------------------------
# DISPLAY GROWTH
# -----------------------------------

def display_growth(df):

    latest, total, largest, population, growth = analyze_population(df)

    print("\n========== CITY GROWTH ==========")

    for city, percentage in growth.items():

        if percentage is None:
            print(f"{city}: Growth not available")
        else:
            print(f"{city}: {percentage:+.2f}%")


# -----------------------------------
# BAR CHART
# -----------------------------------

def plot_bar_chart(df):

    latest, total, largest, population, growth = analyze_population(df)

    plt.figure(figsize=(9, 5))

    plt.bar(
        latest.index,
        latest["Population"],
        color="skyblue",
        edgecolor="black"
    )

    plt.title("Population Growth by City")
    plt.xlabel("City")
    plt.ylabel("Population")

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.show()


# -----------------------------------
# LINE CHART
# -----------------------------------

def plot_line_chart(df):

    plt.figure(figsize=(9, 5))

    for city, city_data in df.groupby("City"):

        city_data = city_data.sort_values("Year")

        plt.plot(
            city_data["Year"],
            city_data["Population"],
            marker="o",
            label=city
        )

    plt.title("Population Trend")
    plt.xlabel("Year")
    plt.ylabel("Population")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# -----------------------------------
# MAIN MENU
# -----------------------------------

def main():

    filename = input("Enter CSV filename (population.csv): ").strip()

    if not filename:
        filename = "population.csv"

    df = load_data(filename)

    if df is None:
        return

    while True:

        print("\n================================")
        print("     POPULATION DATA VISUALIZER")
        print("================================")

        print("1. Summary")
        print("2. Growth and Charts")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            display_summary(df)

        elif choice == "2":

            display_growth(df)

            print("\nGenerating Bar Chart...")
            plot_bar_chart(df)

            print("\nGenerating Line Chart...")
            plot_line_chart(df)

        elif choice == "3":

            print("\nThank you for using Population Data Visualizer!")
            break

        else:

            print("Invalid choice! Please enter 1, 2 or 3.")


# -----------------------------------
# PROGRAM START
# -----------------------------------

if __name__ == "__main__":
    main()