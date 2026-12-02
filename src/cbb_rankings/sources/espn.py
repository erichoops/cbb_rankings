import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup


def get_espn_sor():
    espn_to_kenpom = {
        "Arizona Wildcats": "Arizona",
        "Purdue Boilermakers": "Purdue",
        "Michigan State Spartans": "Michigan St.",
        "Georgetown Hoyas": "Georgetown",
        "Nebraska Cornhuskers": "Nebraska",
        "Louisville Cardinals": "Louisville",
        "Alabama Crimson Tide": "Alabama",
        "Houston Cougars": "Houston",
        "Michigan Wolverines": "Michigan",
        "BYU Cougars": "BYU",
        "Santa Clara Broncos": "Santa Clara",
        "Oklahoma State Cowboys": "Oklahoma State",
        "Vanderbilt Commodores": "Vanderbilt",
        "SMU Mustangs": "SMU",
        "Utah State Aggies": "Utah St.",
        "UCF Knights": "UCF",
        "Iowa State Cyclones": "Iowa St.",
        "UConn Huskies": "Connecticut",
        "Indiana Hoosiers": "Indiana",
        "Florida Gators": "Florida",
        "Virginia Tech Hokies": "Virginia Tech",
        "Arkansas Razorbacks": "Arkansas",
        "Kansas Jayhawks": "Kansas",
        "Maryland Terrapins": "Maryland",
        "Texas Longhorns": "Texas",
        "Marquette Golden Eagles": "Marquette",
        "Oregon Ducks": "Oregon",
        "TCU Horned Frogs": "TCU",
        "LSU Tigers": "LSU",
        "Missouri Tigers": "Missouri",
        "Saint Mary's Gaels": "Saint Mary's",
        "Washington State Cougars": "Washington St.",
        "Colorado Buffaloes": "Colorado",
        "Northwestern Wildcats": "Northwestern",
        "Illinois Fighting Illini": "Illinois",
        "Wake Forest Demon Deacons": "Wake Forest",
        "Iowa Hawkeyes": "Iowa",
        "Rutgers Scarlet Knights": "Rutgers",
        "Penn State Nittany Lions": "Penn St.",
        "Texas A&M Aggies": "Texas A&M",
        "Providence Friars": "Providence",
        "Clemson Tigers": "Clemson",
        "Duke Blue Devils": "Duke",
        "Gonzaga Bulldogs": "Gonzaga",
        "North Carolina Tar Heels": "North Carolina",
        "UCLA Bruins": "UCLA",
        "Tennessee Volunteers": "Tennessee",
        "Kentucky Wildcats": "Kentucky",
        "San Diego State Aztecs": "San Diego St.",
        "Florida Atlantic Owls": "Florida Atlantic",
        "Mississippi State Bulldogs": "Mississippi St.",
        "NC State Wolfpack": "N.C. State",
        "Baylor Bears": "Baylor",  # already mapped, skip
        "Florida State Seminoles": "Florida St",
        "Virginia Cavaliers": "Virginia",
        "Dayton Flyers": "Dayton",
        "Boise State Broncos": "Boise St",
        "Creighton Bluejays": "Creighton",  # already mapped, skip
        "Saint Louis Billikens": "Saint Louis",
        "Richmond Spiders": "Richmond",
        "Memphis Tigers": "Memphis",
        "Drake Bulldogs": "Drake",
        "St. John's Red Storm": "St. John's",
        "Wisconsin Badgers": "Wisconsin",
        "Auburn Tigers": "Auburn",
        "USC Trojans": "USC",
        "Texas Tech Red Raiders": "Texas Tech",
        "Ohio State Buckeyes": "Ohio St.",
        "Ole Miss Rebels": "Mississippi",
        "Akron Zips": "Akron",
        "Georgia Bulldogs": "Georgia",
        "Villanova Wildcats": "Villanova",
        "Miami Hurricanes": "Miami FL",
        "VCU Rams": "VCU",
        "Oklahoma Sooners": "Oklahoma",
        "Washington Huskies": "Washington",
        "Seton Hall Pirates": "Seton Hall",
        "Butler Bulldogs": "Butler",
        "Notre Dame Fighting Irish": "Notre Dame",
        "George Mason Patriots": "George Mason",
        "Arizona State Sun Devils": "Arizona St.",
        "California Golden Bears": "California",
        "Miami (OH) RedHawks": "Miami OH",
        "Tulsa Golden Hurricane": "Tulsa",
        "UC San Diego Tritons": "UCSD",
        "New Mexico Lobos": "New Mexico",
    }

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    espn_url = "https://www.espn.com/mens-college-basketball/bpi/_/view/resume"
    # resp = req.get(espn_url)
    # options=options
    driver = webdriver.Chrome()
    driver.get(espn_url)
    time.sleep(5)
    html = driver.page_source

    soup = BeautifulSoup(html, "html.parser")

    table = soup.find("table")  # or find_all for multiple tables

    df = pd.read_html(str(table))[0]

    df["sor_rank"] = df.index + 1

    df["School"] = df["Team"].map(espn_to_kenpom)

    return df
