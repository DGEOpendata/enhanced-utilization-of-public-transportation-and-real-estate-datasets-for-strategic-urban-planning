python
import pandas as pd

# Load public transportation data
transport_data = pd.read_csv('public_transport_usage.csv')

# Load real estate data
real_estate_data = pd.read_json('real_estate_trends.json')

# Analyze peak usage times in public transportation
peak_times = transport_data.groupby('time_period')['passenger_count'].sum().sort_values(ascending=False)
print('Peak Usage Times in Public Transportation:\n', peak_times.head())

# Analyze average property price trends
average_prices = real_estate_data.groupby('neighborhood')['average_price'].mean()
print('Average Property Prices by Neighborhood:\n', average_prices)

# Merge datasets to find correlation between transport accessibility and real estate prices
merged_data = pd.merge(transport_data, real_estate_data, left_on='neighborhood', right_on='neighborhood')
correlation = merged_data['passenger_count'].corr(merged_data['average_price'])
print('Correlation between transport accessibility and real estate prices:', correlation)
