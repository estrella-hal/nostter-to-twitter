import websocket
import json
import tweepy

url = "wss://yabu.me"
r= '["REQ","test",{"kinds":[1],"limit":0,"authors":[""]}]' #user open key
consumer_api_key = "" #twitter api key
consumer_api_secret = ""
bearer_token = ""
access_token = ""
access_token_secret = ""

client = tweepy.Client(
    bearer_token=bearer_token,
    consumer_key=consumer_api_key,
    consumer_secret=consumer_api_secret,
    access_token=access_token,
    access_token_secret=access_token_secret
)

auth = tweepy.OAuthHandler(consumer_api_key, consumer_api_secret)
auth.set_access_token(access_token, access_token_secret)
api = tweepy.API(auth)

print("認証ok")

def onmessage(ws,message):
    print("received:",message)
    tweettext=json.loads(str(json.loads(message)[2]).replace("'","\""))["content"]
    print(tweettext)
    client.create_tweet(text=tweettext)

def onerror(es,error):
    print(error)

def onopen(ws):
    print("open")
    ws.send((r))

if __name__ == "__main__":
    ws = websocket.WebSocketApp(
        url,
        on_open=onopen,
        on_message=onmessage,
        on_error=onerror,
    )

    ws.run_forever()