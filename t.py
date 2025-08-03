

def generate_itinerary(destination, days, budget):
    return f"""
    ✈️ Travel Plan for {destination}
    Duration: {days} days
    Budget: ${budget}

    Day 1: Arrival and city tour.
    Day 2: Visit landmarks and try local food.
    Day 3: Shopping and return.

    Thank you for using Travel Planner Agent!
    """


if __name__ == "__main__":
    print(generate_itinerary("Paris", 3, 600))
