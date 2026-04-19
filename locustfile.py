from locust import HttpUser , task , between 



class WebsiteUser(HttpUser):
    
    @task(5)
    def homepage(self):
        self.client.get("/api/news_data/scrape_data/")