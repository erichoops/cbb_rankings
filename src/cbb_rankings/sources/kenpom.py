import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def get_kenpom():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    kp_url = "https://kenpom.com/index.php"
    # options=options
    driver = webdriver.Chrome()
    driver.get(kp_url)
    time.sleep(2)
    html = driver.page_source

    # soup = BeautifulSoup(html, "html.parser")

    # table = soup.find("table")  # or find_all for multiple tables

    df = pd.read_html(html)[0]

    # Use ONLY the last row of the MultiIndex header
    df.columns = df.columns.get_level_values(-1)

    # Remove columns that are duplicates
    df = df.loc[:, ~df.columns.duplicated()]

    # (Optional) clean up column names
    df.columns = df.columns.str.strip()

    df = df[["Rk", "NetRtg", "Team", "Conf"]]

    return df
