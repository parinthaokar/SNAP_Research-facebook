import os
from dotenv import load_dotenv

load_dotenv()

FB_EMAIL    = os.environ["FB_EMAIL"]
FB_PASSWORD = os.environ["FB_PASSWORD"]

KEYWORDS = ["snap ",
    "supplemental nutrition assistance program",
    "food stamps",
    "ebt ",
    "food assistance",
    "wic ",
    "food aid",
    "federal assistance programs",
    "welfare"]

TARGET_ACCOUNTS = [
    "https://www.facebook.com/RepSteveCohen","https://www.facebook.com/DesJarlaisTN04","https://www.facebook.com/RepChuckFleischmann","https://www.facebook.com/RepMarkGreenTN","https://www.facebook.com/RepDavidKustoff","https://www.facebook.com/RepAndrewOgles","https://www.facebook.com/RepJohnRose","https://www.facebook.com/RepColinAllred","https://www.facebook.com/RepJodeyArrington","https://www.facebook.com/RepBrianBabin","https://www.facebook.com/CongressmanBurgess","https://www.facebook.com/CongressmanJohnCarterTX31","https://www.facebook.com/JoaquinCastroTX","https://www.facebook.com/RepMichaelCloud","https://www.facebook.com/RepHenryCuellar","https://www.facebook.com/RepMonicaDLC","https://www.facebook.com/lloyddoggett","https://www.facebook.com/RepPatFallon","https://www.facebook.com/RepSylviaGarcia","https://www.facebook.com/RepTonyGonzales","https://www.facebook.com/RepVicenteGonzalez","https://www.facebook.com/RepAlGreen","https://www.facebook.com/RepWesleyHunt","https://www.facebook.com/SheilaJacksonLee","https://www.facebook.com/RepMcCaul","https://www.facebook.com/RepNatMoran","https://www.facebook.com/RepTroyNehls","https://www.facebook.com/RepAugustPfluger","https://www.facebook.com/chiproytx","https://www.facebook.com/RepKeithSelf","https://www.facebook.com/PeteSessions","https://www.facebook.com/RepSylvesterTurner","https://www.facebook.com/RepBethVanDuyne","https://www.facebook.com/TXRandy14","https://www.facebook.com/RepRogerWilliams","https://www.facebook.com/RepJohnCurtis","https://www.facebook.com/RepBurgessMaloy","https://www.facebook.com/RepBlakeMoore","https://www.facebook.com/RepBurgessOwens","https://www.facebook.com/RepBeccaBalint","https://www.facebook.com/RepDonBeyer","https://www.facebook.com/RepBenCline","https://www.facebook.com/GerryConnolly","https://www.facebook.com/RepBobGood","https://www.facebook.com/RepMorganGriffith","https://www.facebook.com/RepJenKiggans","https://www.facebook.com/RepJenniferMcClellan","https://www.facebook.com/RepAbigailSpanberger","https://www.facebook.com/RepJenniferWexton","https://www.facebook.com/RobWittman","https://www.facebook.com/RepDelBene","https://www.facebook.com/PramilaJayapal","https://www.facebook.com/RepDerekKilmer","https://www.facebook.com/RepRickLarsen","https://www.facebook.com/RepDanNewhouse","https://www.facebook.com/RepMGP","https://www.facebook.com/RepKimSchrier","https://www.facebook.com/RepAdamSmith","https://www.facebook.com/RepMarilynStrickland","https://www.facebook.com/RepCarolMiller","https://www.facebook.com/RepAlexMooney","https://www.facebook.com/RepScottFitzgerald","https://www.facebook.com/RepGlennGrothman","https://www.facebook.com/RepGwenMoore","https://www.facebook.com/repmarkpocan","https://www.facebook.com/RepBryanSteil","https://www.facebook.com/RepTomTiffany","https://www.facebook.com/RepDerrickVanOrden","https://www.facebook.com/RepHarrietHageman","https://www.facebook.com/JimmyPatronis","https://www.facebook.com/RandyFineFL"
]

SCROLL_ROUNDS = 150
SCROLL_DELAY  = 1.5

OUTPUT_DIR = "data"
OUTPUT_CSV = "data/matched_posts.csv"

HEADLESS = False

# Dedicated Chrome profile used only by the scraper. Kept entirely separate
# from your personal Chrome profiles — this folder is its own dedicated
# browser profile, created fresh, that persists login cookies between runs.
CHROME_PROFILE_DIR = "chrome_profile"