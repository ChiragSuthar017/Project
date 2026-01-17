import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import matplotlib.pyplot as plt

#=============================
# get data using web scraping
#=============================
# for i in range(1, 51):
#     a = requests.get(f"https://books.toscrape.com/catalogue/page-{i}.html")
#     with open(f"htmls/page{i}.html","w",encoding="utf-8") as f:
#             f.write(a.text)
#             print(f"page {i} download successfully ")

#=================================
# convert html files to DataFrame 
#=================================
data = []
for i in range(1 , 51):
    file_path = f"htmls/page{i}.html"
    with open(file_path, "r", encoding="utf-8") as f:
         soup = BeautifulSoup(f, "lxml")
         books = soup.find_all("article", class_="product_pod")
    for book in books:

        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.replace("£", "").replace("Â", "")
        rating_class = book.find("p", class_="star-rating")["class"]
        rating = rating_class[1]
        availability = book.find("p", class_="instock availability").text.strip()
        data.append({
             "Title" :  title,
             "Price":  float(price),
             "Rating": rating,  
             "Availability": availability,
             "Page" : i
        })

df = pd.DataFrame(data)
# print(df,"\n")

#==============================
# create csv file of DataFarme
#==============================
df.to_csv("books_data.csv", index=False)
print("CSV saved with", len(df), "rows")
print("Total Books : ", len(df))
d = pd.read_csv("books_data.csv")
# print(d)

# copy the original data 
c_data = df.copy()
print(c_data,"\n")

#==================
# Clean messy data 
#==================
print("\n Null Values ")
print(c_data.isnull().sum())

print("\n Duplicate Values")
print(c_data.duplicated().sum())

rating_map = {
    "One" : 1,
    "Two" : 2,
    "Three" : 3,
    "Four" : 4,
    "Five" : 5
}
c_data["Rating"] = c_data["Rating"].map(rating_map)
print(c_data["Rating"].dtype)
print(c_data)

#========================================
# Derive Category using Price and Rating 
#========================================
def create_category(row):
    if row["Rating"] >= 4 and row["Price"] >= 50:
        return "High rating - Expensive"
    elif row["Rating"] >= 4 and row["Price"] < 50:
        return "High rating - Affordable"
    elif  row["Rating"] <=2:
        return "Low rating"
    else :
        return "Average"
c_data["Category"] = c_data.apply(create_category, axis=1)
print(c_data)

# find total books of average and count the books
print("/n Average Rating")
avg_rating = c_data[c_data["Category"] == "Average"]
print(avg_rating)
print("Total Average Rating books : ",avg_rating.shape[0])

# find total books of low rating and count the books
print("\n Low Rating")
low_rating = c_data[c_data["Category"] == "Low rating"]
print(low_rating)
print("Total Low Rating books : ",low_rating.shape[0])

# find total books of high rating expensive and count the books
print("\n High Rating Expensive")
High_exp_rating = c_data[c_data["Category"] == "High rating - Expensive"]
print(High_exp_rating)
print("Total High Rating Expensive books : ",High_exp_rating.shape[0])

# find total books of high rating affordable and count the books
print("\n High Rating Affordable")
High_aff_rating = c_data[c_data["Category"] == "High rating - Affordable"]
print(High_aff_rating)
print("Total High Rating Affordable books : ",High_aff_rating.shape[0])

# find total books of high rating affordable with maximum and minimum price and rating and count the books 
print("\nMaximum and Minimum price of High Rating Affordable books")
print("Maximum price of High Rating - Affordable Books : ",High_aff_rating["Price"].max())
print("Minimum price of High Rating - Affordable Books : ",High_aff_rating["Price"].min())

# find total books of high rating expensive with maximum and minimum price and rating and count the books
print("\nMaximum and Minimum price of High Rating Expensive books")
print("Maximum price of High Rating - Expensive Books : ",High_exp_rating["Price"].max())
print("Minimum price of High Rating - Expensive Books : ",High_exp_rating["Price"].min())

# find total books of low rating but expensive and count the books
print("\nLow Rating but Expensive")
low_rating_exp = low_rating[low_rating["Price"] >= 50]
print(low_rating_exp) 
print("Total Low Rating but Expensive books : ",low_rating_exp.shape[0])

# find and count books per rating (1-5)
print("1 star reating books: \n",c_data[c_data["Rating"] == 1])
print("Total books of 1 star reating : ",c_data[c_data["Rating"] == 1].shape[0])

print("2 star reating books: \n",c_data[c_data["Rating"] == 2])
print("Total books of 2 star reating : ",c_data[c_data["Rating"] == 2].shape[0])

print("3 star reating books: \n",c_data[c_data["Rating"] == 3])
print("Total books of 3 star reating : ",c_data[c_data["Rating"] == 3].shape[0])

print("4 star reating books: \n",c_data[c_data["Rating"] == 4])
print("Total books of 4 star reating : ",c_data[c_data["Rating"] == 4].shape[0])

print("5 star reating books: \n",c_data[c_data["Rating"] == 5])
print("Total books of 5 star reating : ",c_data[c_data["Rating"] == 5].shape[0])

# Create Price Buckets (Low / Medium / High) Low  → Price < 20  , Medium  → 20 ≤ Price < 50  , High   → Price ≥ 50
def price_bucket(Price):
    if Price < 20:
        return "Low"
    elif  Price <50:
         return "Medium"
    else :
        return "High"
c_data["price_bucket"] = c_data["Price"].apply(price_bucket)

low = c_data[c_data["price_bucket"]=="Low"]
print("Low price : \n", low)
print("\ntotal book of low price : ", low.shape[0])

medium = c_data[c_data["price_bucket"]=="Medium"]
print("medium price : \n", medium)
print("\ntotal book of medium price : ", medium.shape[0])

high = c_data[c_data["price_bucket"]=="High"]
print("high price : \n", high)
print("\ntotal book of high price : ", high.shape[0])

# Create Value Score (Combine Price & Rating) Value Score = Rating ÷ Price 
c_data["value_score"] = c_data["Rating"] / c_data["Price"]
print(c_data)

#====================
# Data Visualization
#====================

# create bar chart books per category
category_count = c_data["Category"].value_counts()
plt.bar(category_count.index,category_count, edgecolor='black')
plt.title("Number of Books per Category")
plt.xlabel("Category")
plt.ylabel("Number of Books")
plt.show()

# create histogram price distributions
plt.hist(c_data["Price"], edgecolor='black')
plt.title("Price Distribution of Books")
plt.xlabel("Price")
plt.ylabel("Number of Books")
plt.grid(True, linestyle='--',alpha=0.5)
plt.show()

# create box plot price by rating
c_data.boxplot(column="Price", by="Rating")
plt.title("Price Distribution by Rating ")
plt.suptitle("")
plt.xlabel("Rating")
plt.ylabel("Price")
plt.show()

# create bar chart for rating count 
rating_count = c_data["Rating"].value_counts()
plt.bar(rating_count.index, rating_count.values, edgecolor='black')
plt.title("Number of Books per Rating ")
plt.xlabel("Rating Bucket")
plt.ylabel("Number of Books")
plt.show()

# create scatter plot for price vs rating 
plt.scatter(c_data["Price"],c_data["Rating"])
plt.title("Price vs Rating")
plt.xlabel("Price")
plt.ylabel("Rating")
plt.show()

# Create csv file of final data 
c_data.to_csv("books_data_final.csv",index=False)