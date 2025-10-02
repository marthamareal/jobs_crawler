import scrapy
import json
from datetime import datetime
from scrapy_jobs.items import RemoteokJobsItem
from scrapy.selector import Selector
from urllib.parse import urljoin


class RemoteokApiSpider(scrapy.Spider):
    name = "remoteok"
    allowed_domains = ["remoteok.com"]
    start_urls = ["https://remoteok.com/api"]

    def parse(self, response):
        data = json.loads(response.text)
        for job in data[1:]:  # index 0 is metadata
            item = RemoteokJobsItem(
                job_title=job.get("position"),
                company_name=job.get("company"),
                job_description=job.get("description"),
                salary_range=f'{job.get("salary_min")} - {job.get("salary_max")}',
                location=job.get("location"),
                tags=job.get("tags"),
                company_logo=job.get("logo"),
                posting_date=job.get("date"),
                application_link=job.get("apply_url"),
            )
            yield item
