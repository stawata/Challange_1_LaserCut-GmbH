# **README – LaserCut GmbH \| Challenge 1**

## **1\. Project Overview**

This project analyzes customer sales data and DXF design files from LaserCut GmbH. The main objectives are to clean and integrate the datasets, analyze customer ordering patterns, and explore geometric features related to cutting complexity. Exploratory Data Analysis (EDA) is used to identify patterns and relationships, including the evaluation of an additional feature: the number of vertices. The findings aim to support improvements to LaserCut's billing system.

## **2\. Project Structure**

* customers\_sales.csv – Original sales dataset  
* 10991360/ – DXF files  
* requirements.txt – Required Python packages  
* analyse\_and\_clean\_sales\_csv.ipynb \- Overview of sales csv and options to clean errors  
* customers\_sales\_cleaned.csv \- Cleaned sales dataset  
* customer\_structure\_analysis.ipynb \- Analysing customer structures (with visualizations)  
* fixed\_helpers.py \- A selection of functions to extract and analyse data from dxf files, all working correctly  
* additional\_feature.ipynb \- Additional feature implementation  
* sales\_with\_all\_features.csv \- Dataset with all features including number of vertices  
* extending\_data.ipynb \- Adds geometric features and extends the dataset  
* customers\_sales\_with\_bounds.csv \- Contains customer sales data with geometric features  
* LaserCut\_EDA\_Feature\_Exploration.ipynb \- Feature analysis following EDA steps

## **3\. Installation and Requirements**

**Requirements:**

* Python 3.14.10  
* Packages listed in requirements.txt

**Installation:**

```
%pip install -r requirements.txt
```

## 

## **4\. Execution Order**

### **Step 1 – Data Cleaning \- Linus**

* File: analyse\_and\_clean\_sales\_csv.ipynb  
* Input: customers\_sales.csv  
* Output: customers\_sales\_cleaned.csv  
* Instructions:   
  1.Analyse: Run sections 1–2 to load the original sales data and identify data quality issues.  
  2\. Adjust: Review the analysis results and modify the cleaning rules in section 3 if necessary.  
  3\. Clean and review: Apply the cleaning rules and review the cleaned data in section 4\.  
  4\. Export: Once satisfied with the results, run section 5 to generate the cleaned CSV.  
  The cleaning rules can be adjusted and reapplied at any time. Each cleaning iteration starts from the original sales data. Exporting again overwrites the previously generated cleaned CSV.


### **Step 2 – Customer Structure Analysis \- Lamar**

* File: customer\_structure\_analysis.ipynb   
* Input: customers\_sales\_cleaned.csv  
* Output: Statistical tables (DataFrames) and visualizations   
* Instructions: Open the notebook and run all cells in order. 

**Step 3 \- Analysis functions**

* File: fixed\_helpers.py  
* Input: Geometries from folder “10991360”  
* Output: Bounding box, cutting length, hole count  
* Instructions: In a separate python script or Jupiter notebook: Import functions via “from fixed\_helpers import \*” at the start of the script/notebook. Then call functions as needed via “\[function name\](\[relative DXF file path\]

### **Step 4 – Geometric Feature Analysis (EDA)**

#### Step 3.1 \- Extending the Dataset \- Trishna

* File: extending\_data.ipynb  
* Input: fixed\_helpers.py, customers\_sales\_cleaned.csv  
* Output: customers\_sales\_with\_bounds.csv  
* Instructions: This file should loads the functions for calculating the geometric features from fixed\_helpers.py and appends them to customers\_sales\_cleaned.csv file to create customers\_sales\_with\_bounds.csv 

  #### Step 3.2 \- Explorative Data Analysis \- Santiago

* File: LaserCut\_EDA\_Feature\_Exploration.ipynb  
* Input: customers\_sales\_with\_bounds.csv  
* Output: Data Analysis of the Geometric features using statistics and visualizations  
* Instructions: LaserCut\_EDA\_Feature\_Exploration.ipynb analyses the geometric features by calling onto the features of customers\_sales\_cleaned.csv.  
*  

### **Step 5 – Additional Feature Analysis \- Lamar**

* File: additional\_feature.ipynb  
* Input: fixed\_helpers.py, 10991360/, customers\_sales\_with\_bounds  
* Output: sales\_with\_all\_features.csv, visualizations  
* Instructions: Run all cells in order after the dataset extension step. 

## **5\. References**

https\://manuals.plus/m/382e20d38f18adc99bdfbb0d7f9e8a91717caeda0a804fc0d7217cf64db97321.pdf