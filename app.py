data = [
    {"location": "RK Beach", "day": "weekday", "time": "morning", "crowd": "Low"},
    {"location": "RK Beach", "day": "weekday", "time": "evening", "crowd": "High"},
    {"location": "RK Beach", "day": "weekend", "time": "evening", "crowd": "Very High"},
    
    {"location": "Kailasagiri", "day": "weekday", "time": "morning", "crowd": "Low"},
    {"location": "Kailasagiri", "day": "weekend", "time": "afternoon", "crowd": "High"},
]

# Normalize text function
def normalize(text):
    return text.strip().lower()

def get_crowd(location):
    location = normalize(location)
    result = []
    for item in data:
        if normalize(item["location"]) == location:
            result.append(item)
    return result

priority = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Very High": 4
}

def analyze_crowd(data_list):
    if not data_list:
        return None

    best_time = None
    peak_time = None

    min_val = float("inf")
    max_val = float("-inf")

    for item in data_list:
        value = priority[item["crowd"]]

        if value < min_val:
            min_val = value
            best_time = item["time"]

        if value > max_val:
            max_val = value
            peak_time = item["time"]

    return best_time, peak_time


# 🚀 MAIN EXECUTION
place = input("Enter place: ")

result = get_crowd(place)

if not result:
    print("❌ No data found for this place")
else:
    best, peak = analyze_crowd(result)

    print("\n📊 Analysis:")
    print("Best time to visit:", best)
    print("Most crowded time:", peak)