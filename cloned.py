from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.nba.com/games")

teams = driver.find_elements(By.CLASS_NAME, "MatchupCardTeamName_teamName__9YaBA")
record = driver.find_elements(By.CLASS_NAME, "MatchupCardTeamRecord_record__20YHe")

for i in range(len(teams)):
    print(f"{teams[i].text}: {record[i].text}")
        

driver.quit()