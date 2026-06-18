
SECTORS = {
"🏦 Banking":["rbi","bank","hdfc","icici","sbi","axis","kotak"],
"💻 IT":["tcs","infosys","wipro","hcl","tech mahindra"],
"🚗 Auto":["maruti","tata motors","mahindra","hero","bajaj auto"],
"💊 Pharma":["sun pharma","cipla","dr reddy","lupin"],
"⚡ Energy":["reliance","ongc","ioc","bpcl","ntpc"],
"🏗️ Infrastructure":["construction","highway","metro","l&t"],
"🛒 FMCG":["itc","britannia","nestle","dabur"],
"📡 Telecom":["jio","airtel","vodafone","telecom","5g"],
"💰 Finance":["insurance","nbfc","lic","bajaj finance"],
"🏭 Metals":["steel","tata steel","jsw steel","hindalco"],
"🏠 Realty":["real estate","housing","dlf"],
"📈 Market":["sensex","nifty","ipo","results","earnings","dividend"]
}

def classify_news(news):
    result = {k: [] for k in SECTORS}
    for article in news:
        title = article["title"].lower()
        for sector, keywords in SECTORS.items():
            if any(k in title for k in keywords):
                result[sector].append(article)
    return result

def get_special_tabs(news):
    top, rbi, earnings, dividends = [], [], [], []
    for article in news:
        t = article["title"].lower()
        if any(k in t for k in ["ipo","results","earnings","rbi","merger"]):
            top.append(article)
        if any(k in t for k in ["rbi","repo","budget","government","gst"]):
            rbi.append(article)
        if any(k in t for k in ["earnings","results","profit","revenue"]):
            earnings.append(article)
        if any(k in t for k in ["dividend","bonus","split"]):
            dividends.append(article)

    return {
        "🔥 Top News": top,
        "🏛️ RBI & Government": rbi,
        "📅 Earnings": earnings,
        "💸 Dividends": dividends
    }
