import re

from bs4 import BeautifulSoup
import requests
from news_hub_App.models import newspapers , news_data
from django.db import IntegrityError

def TOI_data(newspaper_object):
    
    url = 'https://timesofindia.indiatimes.com/'
    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
    }

    news_collection = []
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    news_items = soup.find_all('li', class_="iE8sX")

    for news in news_items:
        title_tag = news.find('div', class_="style_change")
        a_tag = news.find('a',class_="border_color")
        img_tag = news.find('img')
        p_tag = news.find('p')
        count= 0
        if title_tag and a_tag:  
            count+=1
            # print(count)
            title = title_tag.get_text(strip=True) if title_tag else None
            href_link = a_tag.get('href') if a_tag else None
            img = (img_tag.get('data-src') or img_tag.get('src')) if img_tag else None
            desc = p_tag.get_text(strip=True) if p_tag else None
            news_collection.append({
                
                "title":title if title else "None" , 
                "link":href_link if href_link else "None",
                "img":img  if img else "None", 
                "desc":desc if desc else "None"
            })
            
    linked_news = soup.find_all("a", class_="col_l_6")
    for news in linked_news:
        title_ = news.find("span").get_text(strip=True) if news.find("span") else None
        link = news.get("href") if news.get("href") else None
        img = news.find("img").get("data-src") or news.find("img").get("src") if news.find("img") else None
        desc = news.find("p").get_text(strip=True) if news.find("p") else None
        # print(title_,link,img,desc)
        news_collection.append(
            {"title": title_ if title_ else "None" , 
             "link": link if link else "None",
             "img": img if img else "None",
             "desc": desc if desc else "None"}
            )
        
    try:
        
        for news in news_collection:
            news_obj = news_data.objects.create(
                **news
            )
            
            news_obj.newspaper.add(newspaper_object)
        
    except Exception as e:
        pass
        
    
def toi():
    newspaper_object , created = newspapers.objects.get_or_create(name = "TOI")
    TOI_data(newspaper_object)

def hindustan_times(newspaper):
    url = "https://www.hindustantimes.com/"
    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
    }
    news_collection = []
    print("called")
    response = requests.get(url , headers=headers)
    soup = BeautifulSoup(response.text ,'html.parser')
    data = soup.find_all("div" , class_="cartHolder")
    for news in data:
        try:

            title = news['data-vars-story-title'] if news['data-vars-story-title'] else None
            link = news['data-weburl'] if news['data-weburl'] else None
            desc = None
            img_tag = news.find("img") 
            if img_tag:
                img = img_tag.get("data-src") or img_tag.get("src")
            else:
                img = None
            
            news_collection.append({
            "title": title if title else "None" , 
             "link": link if link else "None",
             "img": img if img else "None",
             "desc": desc if desc else "None"})
            
            
        except Exception as e:
            pass
    print(len(news_collection))
    try:
        for news in news_collection:
            news_obj = news_data.objects.create(
                **news
            )
            news_obj.newspaper.add(newspaper)
    except IntegrityError as e :
        pass    
    
    
def HI():
    obj , created = newspapers.objects.get_or_create(name ="Hindustan_Times")
    hindustan_times(obj)
    
    
def Bhaskar(newspaper):
  pass  

def DB():
    obj , created = newspapers.objects.get_or_create(name = "Bhaskar")
    Bhaskar(obj)
    

