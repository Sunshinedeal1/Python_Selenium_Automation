from common import login,getlogindata,sortproduct,addanytwoproducts,opencart,checkout,totalitemtaxandfinaltota

def maintestcase():
    for username,password in getlogindata():
        print(username)
        print(password)
        try:
            driver=login(username,password)
            sortproduct(driver)
            addanytwoproducts(driver)
            opencart(driver)
            checkout(driver)
            totalitemtaxandfinaltota(driver)
        except Exception as e:
            print(e)
        finally:
            driver.quit()
   
maintestcase()    

