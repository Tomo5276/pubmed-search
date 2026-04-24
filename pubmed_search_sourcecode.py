
from Bio import Entrez
import requests

#メールアドレス取得
Entrez.email = "your_mailaddress"

#Slack Webhook URLを取得
webhook_url = "your_webhook_url"

#キーワードの設定
keywords = "your_search_keywards"

#検索結果取得
setting = Entrez.esearch(db = "pubmed",
                         sort = "relevance",
                         term = keywords
                         )
results = Entrez.read(setting)

#取得件数表示
print(results["Count"] + "件取得しました")

#検索で取得したIDからサマリーを取得
handle = Entrez.esummary(db = "pubmed",id = ",".join(results["IdList"]))
id_results = Entrez.read(handle)

#Slackにサマリー、URLを送信
messages = []

for i, title in enumerate(id_results):
    
    url = f"https://pubmed.ncbi.nlm.nih.gov/{results['IdList'][i]}/"

    messages.append(f"*{title['Title']}*\n{url}")

requests.post(webhook_url, json={
    "text": "\n\n".join(messages)
})

