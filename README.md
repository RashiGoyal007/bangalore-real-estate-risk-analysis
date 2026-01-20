# Bangalore Residential Real Estate Risk Analysis

## Overview
This project analyzes residential real estate data from Bangalore to assess pricing volatility and investment risk at the locality level.  
Rather than focusing solely on price prediction, the analysis emphasizes price stability, uncertainty, and market segmentation, which are more relevant for real-world decision-making.

The project follows an end-to-end workflow from raw data processing to interactive visualization.

---

## Problem Statement
Residential property prices in Bangalore vary significantly across localities due to differences in demand, infrastructure development, and market activity.  
Traditional price analysis often relies on point estimates, which fail to capture risk and volatility, critical factors for buyers, investors, and analysts.

This project aims to:
- Quantify price volatility across Bangalore localities
- Classify localities into risk categories
- Identify distinct real estate market segments
- Present insights through an interactive dashboard

---

## Data
- Primary dataset: Bangalore residential housing listings  
- Granularity: Individual property listings aggregated to locality level  
- Key attributes:
  - Property size (square feet)
  - Price
  - BHK configuration
  - Location

The dataset contains inconsistent formats, missing values, and outliers, requiring domain-aware preprocessing.

---

## Methodology

### Data Cleaning and Preprocessing
- Normalized property area values by resolving range-based entries and removing non-interpretable records
- Extracted numeric BHK values from textual size descriptions
- Removed unrealistic property configurations using domain constraints
- Consolidated rare localities to reduce noise

### Feature Engineering
- Computed price per square foot to normalize prices across different property sizes
- Aggregated property-level data to locality-level metrics
- Engineered a volatility index using normalized price dispersion

### Risk Classification
- Localities were categorized into Stable, Moderate, and High Risk groups using data-driven quantile thresholds
- This enabled interpretable and balanced risk segmentation

### Market Segmentation
- Applied unsupervised clustering (K-Means) to identify natural market segments
- Segments reflect differences in price levels, volatility, and listing activity

### Dashboard Preparation
- Created a curated locality-level dataset for presentation
- Ensured clear separation between analytical workflows and visualization layers

---

## Interactive Dashboard
An interactive dashboard was developed using Streamlit to explore locality-level real estate risk and pricing behavior.

The dashboard allows users to:
- Select a locality of interest
- View mean price per square foot and volatility index
- Understand risk category and market segment
- Compare volatility against other high-risk localities
- Explore all localities through a sortable table

---

## Running the Dashboard
From the project root directory, run:

```bash
streamlit run dashboard/app.py
