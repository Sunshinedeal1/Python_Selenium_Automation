from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time 
import csv,math,random,os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))



product_prices = []

def login(user, pwd):
    driver=webdriver.Chrome()
    wait=WebDriverWait(driver,10)
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()

    wait.until(EC.visibility_of_element_located((By.ID,"user-name"))).send_keys(user)
           
    wait.until(EC.visibility_of_element_located((By.ID,"password"))).send_keys(pwd)
       
    wait.until(EC.visibility_of_element_located((By.ID,"login-button"))).click()

    try:
        wait.until(EC.url_contains("inventory"))
    except Exception:
        os.makedirs("screenshots", exist_ok=True)
        driver.save_screenshot(f"screenshots/login_failed_{user}.png")
        driver.quit()
        raise AssertionError(f"Login failed for user: {user}")
       
    return driver


def getlogindata():
    data = []
    with open(os.path.join(BASE_DIR, "logindata.csv")) as file:
      reader=csv.DictReader(file)
      for row in reader:
        data.append([row["username"], row["password"]])
    return data

        
def sortproduct(driver):
   
   wait=WebDriverWait(driver,20)
   wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"inventory_list")))

   products = driver.find_elements(By.CLASS_NAME,"inventory_item")

   if len(products) > 0:
        print("PASS: Product list loaded successfully.")
        print("Total products:", len(products))
   else:
        print("FAIL: Product list is empty.")
   wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "product_sort_container"))).click()

   dropdown=Select(driver.find_element(By.CLASS_NAME,'product_sort_container'))
   dropdown.select_by_index(2)
   totalnumberofprices=driver.find_elements(By.XPATH, "//div[@data-test='inventory-item-price']")
   print("Total prices:", len(totalnumberofprices))
   prices=[]

   for i in range(1, len(totalnumberofprices) + 1):
     price = driver.find_element(By.XPATH,f"(//div[@data-test='inventory-item-price'])[{i}]").text
     price = math.ceil(float(price.replace("$", "")))
     prices.append(price)

   print("prices:", prices)   
   sorted_prices = sorted(prices)
   print(sorted_prices)
   print("Sorted prices:", sorted_prices)
   
   if prices == sorted_prices:
    print("Passed!!..: Products are sorted from low to high.")
   else:
    print("Expected order:", sorted_prices)
    print("Actual order:", prices)
    raise AssertionError(f"FAIL: Products are NOT sorted correctly -> Expected: {sorted_prices}, Actual: {prices}")
   
def addanytwoproducts(driver):
  wait=WebDriverWait(driver,10)
  wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='inventory_item_name ']")))

  inventory_items = driver.find_elements(By.CLASS_NAME, "inventory_item")
  #product_prices = []
  for item in inventory_items[:2]:

        product_name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
        
        price = float(item.find_element(By.CLASS_NAME, "inventory_item_price").text.replace("$",""))

        product_prices.append(price)

        item.find_element(By.TAG_NAME, "button").click()

        print("Added product:", product_name)
        print("Product price:", price)
  cart_badge = wait.until(EC.visibility_of_element_located((By.XPATH,"//span[contains(@class,'shopping_cart_badge')]")))
  cart_count = int(cart_badge.text)
  print("Cart badge count:", cart_count)
  assert cart_count == 2, "Cart does not contain exactly 2 products!"
  print("PASS: Cart badge shows 2 items.")
  
def opencart(driver):
   wait=WebDriverWait(driver,10)
   driver.find_element(By.CLASS_NAME,'shopping_cart_link').click()
   wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"cart_list")))
   driver.find_element(By.ID,'checkout').click()

def checkout(driver):
   wait=WebDriverWait(driver,10)
   wait.until(EC.visibility_of_element_located((By.ID,"first-name"))).send_keys("Shamim")
   driver.find_element(By.ID,"last-name").send_keys("Ahmadkhan")
   driver.find_element(By.ID,"postal-code").send_keys("400001")
   driver.find_element(By.ID,"continue").click()

def totalitemtaxandfinaltota(driver):
   item_total_text = driver.find_element(By.XPATH,"//div[contains(@class,'summary_subtotal_label')]").text
   print(item_total_text)
   tax_text = driver.find_element(By.CLASS_NAME,'summary_tax_label').text
   print(tax_text)
   final_total_text = driver.find_element(By.CLASS_NAME,'summary_total_label').text
   print(final_total_text)
   item_total = float(item_total_text.split("$")[1])
   print(item_total)
   tax = float(tax_text.split("$")[1])
   print(tax)
   final_total = float(final_total_text.split("$")[1])

   expected_item_total = round(sum(product_prices), 2)
   expected_final_total = round(item_total + tax, 2)

   print("Product prices:", product_prices)
   print("Expected item total:", expected_item_total)
   print("Actual item total:", item_total)
   print("Tax:", tax)
   print("Expected final total:", expected_final_total)
   print("Actual final total:", final_total)
   assert round(item_total, 2) == expected_item_total, "Item total is incorrect!"
   print("PASS: Item total is correct.")
   assert round(final_total, 2) == expected_final_total, "Final total is incorrect!"
   print("PASS: Final total is correct.") 


      
   
  
