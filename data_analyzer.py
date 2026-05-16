"""
Data analyzer module for cars dataset
Provides utility functions for data analysis and insights
"""

import pandas as pd
import numpy as np

class CarsDataAnalyzer:
    def __init__(self, csv_path):
        """Initialize the analyzer with CSV file"""
        self.df = pd.read_csv(csv_path)
        self.clean_data()
    
    def clean_data(self):
        """Clean and prepare data"""
        # Remove rows with missing sales data
        self.df_clean = self.df[self.df['Sales_FY2024'].notna()].copy()
    
    def get_brand_stats(self):
        """Get statistics by brand"""
        stats = self.df_clean.groupby('Brand').agg({
            'Sales_FY2024': 'sum',
            'Price_Lakhs': ['mean', 'min', 'max'],
            'Rating': 'mean',
            'Car_Name': 'count'
        }).round(2)
        stats.columns = ['Total_Sales', 'Avg_Price', 'Min_Price', 'Max_Price', 'Avg_Rating', 'Car_Count']
        return stats.sort_values('Total_Sales', ascending=False)
    
    def get_top_cars(self, n=10):
        """Get top N cars by sales"""
        return self.df_clean.nlargest(n, 'Sales_FY2024')[
            ['Brand', 'Car_Name', 'Price_Lakhs', 'Rating', 'Sales_FY2024']
        ]
    
    def get_price_segments(self):
        """Segment cars by price range"""
        bins = [0, 10, 15, 20, 30]
        labels = ['0-10L', '10-15L', '15-20L', '20L+']
        self.df_clean['Price_Segment'] = pd.cut(self.df_clean['Price_Lakhs'], bins=bins, labels=labels)
        segment_stats = self.df_clean.groupby('Price_Segment', observed=True).agg({
            'Sales_FY2024': 'sum',
            'Car_Name': 'count',
            'Rating': 'mean'
        }).round(2)
        segment_stats.columns = ['Total_Sales', 'Car_Count', 'Avg_Rating']
        return segment_stats
    
    def get_correlation_analysis(self):
        """Get correlation between numeric columns"""
        numeric_cols = ['Price_Lakhs', 'Rating', 'Mileage_kmpl', 'Power_BHP', 'Sales_FY2024']
        return self.df_clean[numeric_cols].corr().round(3)
    
    def get_brand_comparison(self, brands):
        """Compare specific brands"""
        filtered = self.df_clean[self.df_clean['Brand'].isin(brands)]
        return filtered.groupby('Brand').agg({
            'Sales_FY2024': ['sum', 'mean'],
            'Price_Lakhs': 'mean',
            'Rating': 'mean',
            'Car_Name': 'count'
        }).round(2)
    
    def get_high_performers(self, sales_threshold=100000):
        """Get cars with sales above threshold"""
        return self.df_clean[self.df_clean['Sales_FY2024'] >= sales_threshold].sort_values(
            'Sales_FY2024', ascending=False
        )
    
    def get_summary_report(self):
        """Generate summary report"""
        report = {
            'Total_Brands': self.df_clean['Brand'].nunique(),
            'Total_Cars': len(self.df_clean),
            'Total_Sales': self.df_clean['Sales_FY2024'].sum(),
            'Avg_Price': self.df_clean['Price_Lakhs'].mean(),
            'Avg_Rating': self.df_clean['Rating'].mean(),
            'Avg_Mileage': self.df_clean[self.df_clean['Mileage_kmpl'].notna()]['Mileage_kmpl'].mean(),
            'Avg_Power': self.df_clean['Power_BHP'].mean()
        }
        return {k: round(v, 2) for k, v in report.items()}


# Example usage
if __name__ == "__main__":
    analyzer = CarsDataAnalyzer('final_cars_dataset.csv')
    
    print("=" * 50)
    print("BRAND STATISTICS")
    print("=" * 50)
    print(analyzer.get_brand_stats())
    
    print("\n" + "=" * 50)
    print("TOP 10 CARS BY SALES")
    print("=" * 50)
    print(analyzer.get_top_cars())
    
    print("\n" + "=" * 50)
    print("PRICE SEGMENTS")
    print("=" * 50)
    print(analyzer.get_price_segments())
    
    print("\n" + "=" * 50)
    print("SUMMARY REPORT")
    print("=" * 50)
    print(analyzer.get_summary_report())
