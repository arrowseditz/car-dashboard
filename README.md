# 🚗 Car Sales Dashboard FY2024

A comprehensive interactive sales dashboard for analyzing car sales data using Python and Streamlit.

## Features

- **Real-time KPI Metrics**: Total sales, average price, ratings, mileage, and power
- **Interactive Filters**: Filter by brand and price range
- **Visualizations**:
  - Sales by brand (bar chart)
  - Price vs Sales volume (scatter plot)
  - Rating distribution by brand (box plot)
  - Mileage vs Price analysis
  - Power vs Price analysis
  - Sales distribution by price category (pie chart)
  
- **Top Performers**: View top 10 cars by sales volume
- **Detailed Data Table**: Complete dataset with formatting
- **Summary Statistics**: Quick brand, sales, and quality metrics

## Installation

1. Install Python 3.8 or higher

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

Run the dashboard:
```bash
streamlit run dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`

## Data Source

Data file: `d:\download\archive\final_cars_dataset.csv`

### Dataset Columns:
- **Brand**: Car manufacturer (Maruti Suzuki, Mahindra, Tata, Hyundai, etc.)
- **Car_Name**: Model name
- **Price_Lakhs**: Price in Indian Lakhs (₹)
- **Rating**: Customer rating (out of 5)
- **Safety_Stars**: Safety rating
- **Mileage_kmpl**: Fuel efficiency (km per liter)
- **Power_BHP**: Engine power (Brake Horse Power)
- **Sales_FY2024**: Sales units for FY2024

## Features Explained

### Sidebar Filters
- **Select Brands**: Choose one or multiple car brands to analyze
- **Price Range**: Filter cars by price range using a slider

### Key Metrics (KPI Cards)
- **Total Sales**: Sum of all sales units for selected filters
- **Avg Price**: Average price of selected cars
- **Avg Rating**: Average customer rating
- **Avg Mileage**: Average fuel efficiency
- **Avg Power**: Average engine power

### Charts

1. **Sales by Brand**: Bar chart showing total sales units for each brand
2. **Price vs Sales**: Scatter plot correlating car price with sales volume
3. **Rating Distribution**: Box plot showing rating ranges by brand
4. **Mileage vs Price**: Scatter plot showing relationship between fuel efficiency and price
5. **Power vs Price**: Scatter plot analyzing engine power against price
6. **Price Category Distribution**: Pie chart showing sales distribution across price segments

### Data Table
Complete dataset view with:
- Sorting capabilities
- Formatted numbers (currency, decimals)
- All car specifications
- Scrollable and resizable columns

## Requirements

- streamlit==1.28.0
- pandas==2.0.3
- plotly==5.17.0
- numpy==1.24.3

## Project Structure

```
cars_dashboard/
├── dashboard.py          # Main dashboard application
├── data_analyzer.py      # Data analysis utilities
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Tips

1. Use the brand filter to compare specific manufacturers
2. Adjust the price range to focus on a market segment
3. Hover over charts to see detailed information
4. Click legend items to toggle data series visibility
5. Use the data table to sort by any column

## Future Enhancements

- Add year-over-year comparison analysis
- Export data to CSV/PDF reports
- Add predictive analytics for sales forecasting
- Implement trend analysis and growth metrics
- Add comparison mode between multiple brands

## Author

Created with Streamlit for interactive data visualization

## License

MIT License - Feel free to use and modify
